"""
PPT合并 + 图片修复
1. 用 python-pptx 复制所有幻灯片
2. 用 zipfile 直接注入各章节的图片文件
3. 修复 slide rels 中的图片引用
"""
import sys, os, re, shutil, zipfile
from copy import deepcopy
from lxml import etree
from pptx import Presentation
from pptx.oxml.ns import qn

OUT = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/LLM培训_PPT_完整版_v2.0.pptx"
TMP = "/tmp/llm_merge_work.pptx"

CHAPTERS = [
    ("ch01_发展历史.pptx",     1, True),
    ("ch02_预训练技术.pptx",   2, False),
    ("ch03_后训练对齐.pptx",   3, False),
    ("ch04_前沿LLM技术.pptx",  4, False),
    ("ch05_多模态大模型.pptx", 5, False),
    ("ch06_原生多模态.pptx",   6, False),
    ("ch07_前沿热点.pptx",     7, False),
    ("ch08_企业实践.pptx",     8, False),
]
BASE = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/"

# ── Step 1: 用 python-pptx 合并所有幻灯片 ──────────────────────────
src_main = Presentation(os.path.join(BASE, CHAPTERS[0][0]))
existing = len(src_main.slides)
print("Base slides:", existing)

for ch_name, ch_num, is_template in CHAPTERS[1:]:
    ch_path = os.path.join(BASE, ch_name)
    src = Presentation(ch_path)
    slides = list(src.slides)
    print(f"  + {ch_name}: {len(slides)} slides")
    for slide in slides:
        blank = src_main.slide_layouts[6]
        new_slide = src_main.slides.add_slide(blank)
        for shape in slide.shapes:
            el = shape.element
            new_slide.shapes._spTree.insert_element_before(
                deepcopy(el), 'p:extLst'
            )

src_main.save(TMP)
total = len(src_main.slides)
print(f"\nMerged slides: {total}")
shutil.copy(TMP, OUT)

# ── Step 2: 收集所有章节的图片 ─────────────────────────────────────
# {(chapter_num, orig_basename): (new_basename, bytes)}
all_media = {}
for ch_name, ch_num, _ in CHAPTERS:
    ch_path = os.path.join(BASE, ch_name)
    with zipfile.ZipFile(ch_path, 'r') as z:
        for fname in z.namelist():
            if fname.startswith('ppt/media/') and not fname.endswith('/'):
                orig = fname.split('/')[-1]  # e.g. image1.png
                new  = f"img_ch{ch_num}_{orig}"  # e.g. img_ch1_image1.png
                all_media[(ch_num, orig)] = (new, z.read(fname))
                print(f"  collected: ch{ch_num}/{orig} -> {new} ({len(z.read(fname))//1024}KB)")

print(f"\nTotal media: {len(all_media)} files")

# ── Step 3: 更新合并 PPTX 中的关系引用 ──────────────────────────────
# For each chapter, we need to update the rId->Target mappings in the slide rels files.
# The copied slide XML still has rIds pointing to old targets.
# Strategy: rebuild rels for each slide, mapping old targets to new ones.

# Build a mapping of what each slide's rels originally pointed to
# (chapter_num, slide_idx, old_rId) -> old_target_name
# We need to update these in the merged file.

NS_PKG_REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS_PPT_REL  = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL_NS = {
    "pkg": NS_PKG_REL,
    "ppt": NS_PPT_REL,
}

# Read the merged PPTX (tmp)
with zipfile.ZipFile(TMP, 'r') as zin:
    merged_files = {f: zin.read(f) for f in zin.namelist()}
    all_names = set(merged_files.keys())

# Parse and fix presentation.xml.rels
pres_rels_path = 'ppt/_rels/presentation.xml.rels'
pres_rels_tree = etree.fromstring(merged_files[pres_rels_path])

# For each slide in the merged file, find its rels and update image refs
slide_re = re.compile(r'ppt/slides/slide(\d+)\.xml')
slide_rels_re = re.compile(r'ppt/slides/_rels/slide(\d+)\.xml.rels')

new_merged = {}
updated_slides = set()
media_added = set()

for fname, data in merged_files.items():
    if fname.startswith('ppt/slides/') and fname.endswith('.xml') and '/_rels/' not in fname:
        # It's a slide XML
        m = slide_re.match(fname)
        if not m:
            continue
        slide_num = int(m.group(1))
        
        # Find corresponding rels file
        rels_fname = f'ppt/slides/_rels/slide{slide_num}.xml.rels'
        if rels_fname not in merged_files:
            new_merged[fname] = data
            continue
        
        # Determine which chapter this slide came from
        # Slides 1-12: ch01; 13-19: ch02; 20-26: ch03; 27-34: ch04; etc.
        cum = [0]
        for cn, name, _ in CHAPTERS:
            with zipfile.ZipFile(os.path.join(BASE, name), 'r') as z:
                n = len([f for f in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml', f)])
            cum.append(cum[-1] + n)
        
        src_ch = None
        for i, (cn, _, _) in enumerate(CHAPTERS):
            if cum[i] < slide_num <= cum[i+1]:
                src_ch = cn
                break
        
        if src_ch is None:
            # First N slides from ch01
            src_ch = 1 if slide_num <= cum[1] else None
        
        # Parse rels
        rels_tree = etree.fromstring(merged_files[rels_fname])
        changed = False
        
        for rel in rels_tree:
            target = rel.get('Target', '')
            ttype  = rel.get('Type', '')
            rId    = rel.get('Id', '')
            
            # Only process image relationships
            if 'image' not in ttype.lower():
                continue
            
            # target might be like "image1.png" or "../media/image1.png"
            orig_name = target.split('/')[-1]
            
            # Look up the new name
            key = (src_ch, orig_name)
            if key in all_media:
                new_name, img_bytes = all_media[key]
                # Update the relationship target
                if '../media/' in target:
                    new_target = f'../media/{new_name}'
                else:
                    new_target = new_name
                rel.set('Target', new_target)
                changed = True
                
                # Add image to merged file if not already added
                if new_name not in media_added:
                    new_merged[f'ppt/media/{new_name}'] = img_bytes
                    media_added.add(new_name)
                    print(f"  + injected: {new_name} ({len(img_bytes)//1024}KB)")
        
        if changed:
            new_rels = etree.tostring(rels_tree, xml_declaration=True,
                                        encoding='UTF-8', standalone=True)
            new_merged[rels_fname] = new_rels
            updated_slides.add(slide_num)
    
    elif fname not in new_merged:
        new_merged[fname] = data

print(f"\nUpdated slides: {len(updated_slides)}")
print(f"Total media injected: {len(media_added)}")

# ── Step 4: 写回合并 PPTX ─────────────────────────────────────────
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as zout:
    for fname, data in new_merged.items():
        zout.writestr(fname, data)

# Also write remaining files from tmp not in new_merged
with zipfile.ZipFile(TMP, 'r') as zin:
    with zipfile.ZipFile(OUT, 'a', zipfile.ZIP_DEFLATED) as zout:
        for fname in zin.namelist():
            if fname not in new_merged:
                zout.writestr(fname, zin.read(fname))

size_mb = os.path.getsize(OUT) / 1024 / 1024
print(f"\nFinal: {size_mb:.1f} MB -> {OUT}")

# Verify images
with zipfile.ZipFile(OUT, 'r') as z:
    imgs = sorted([f for f in z.namelist() if f.startswith('ppt/media/')])
    print(f"Images in final: {len(imgs)}")
    for img in imgs:
        print(f"  {img} ({len(z.read(img))//1024}KB)")
