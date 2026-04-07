"""
PPT合并 v6：直接ZIP操作 + 正确注入图片关系
关键：复制slide XML时，把源slide rels里的图片关系也一并合并进来
"""
import sys, os, re, shutil, zipfile
from lxml import etree
from copy import deepcopy
from pptx import Presentation

OUT   = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/LLM培训_PPT_完整版_v2.0.pptx"
TMP1  = "/tmp/llm_ppt_src.pptx"
TMP2  = "/tmp/llm_ppt_work.pptx"

CHAPTERS = [
    ("ch01_发展历史.pptx",     1),
    ("ch02_预训练技术.pptx",   2),
    ("ch03_后训练对齐.pptx",   3),
    ("ch04_前沿LLM技术.pptx",  4),
    ("ch05_多模态大模型.pptx", 5),
    ("ch06_原生多模态.pptx",   6),
    ("ch07_前沿热点.pptx",     7),
    ("ch08_企业实践.pptx",     8),
]
BASE    = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/"
NS_PKG  = "http://schemas.openxmlformats.org/package/2006/relationships"
NS_PPT  = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

# ── Step 1: 收集所有章节的图片和关系信息 ────────────────────────────
# media_map[(ch_num, orig_name)] = (new_name, bytes)
# rels_map[(ch_num, slide_idx)] = {rId: (type, old_target)}
media_map  = {}
rels_map   = {}  # (ch_num, slide_idx) -> {rId: target_name}
ch_slide_count = {}

for ch_name, ch_num in CHAPTERS:
    ch_path = os.path.join(BASE, ch_name)
    with zipfile.ZipFile(ch_path) as z:
        # Media
        for f in z.namelist():
            if f.startswith('ppt/media/') and not f.endswith('/'):
                orig = f.split('/')[-1]
                new  = f"mch{ch_num}_{orig}"
                media_map[(ch_num, orig)] = (new, z.read(f))
        # Rels for each slide
        for f in z.namelist():
            m = re.match(r'ppt/slides/_rels/slide(\d+)\.xml.rels', f)
            if m:
                si = int(m.group(1))
                tree = etree.fromstring(z.read(f))
                rels_map[(ch_num, si)] = {}
                for rel in tree:
                    rels_map[(ch_num, si)][rel.get('Id')] = rel.get('Target')

    with zipfile.ZipFile(ch_path) as z:
        n = len([f for f in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$', f)])
    ch_slide_count[ch_num] = n

print("Media collected:", len(media_map))
for k, (n, b) in media_map.items():
    print(f"  {k} -> {n} ({len(b)//1024}KB)")
print("Slide counts:", ch_slide_count)

# ── Step 2: 用 python-pptx 合并所有幻灯片 ───────────────────────────
src = Presentation(os.path.join(BASE, CHAPTERS[0][0]))
print(f"\nBase ch01: {len(src.slides)} slides")

for ch_name, ch_num in CHAPTERS[1:]:
    ch_path = os.path.join(BASE, ch_name)
    ps = Presentation(ch_path)
    n = len(ps.slides)
    print(f"  + {ch_name}: {n} slides")
    for slide in ps.slides:
        blank = src.slide_layouts[6]
        ns = src.slides.add_slide(blank)
        spTree = ns._element.spTree
        for sh in slide.shapes:
            el = sh.element
            spTree.insert_element_before(deepcopy(el), 'p:extLst')

src.save(TMP1)
print(f"Merged: {len(src.slides)} slides")

# ── Step 3: 读取 TMP1 内容 ─────────────────────────────────────────
with zipfile.ZipFile(TMP1, 'r') as z:
    all_names = z.namelist()
    content   = {f: z.read(f) for f in all_names}

# ── Step 4: 建立 slide_idx -> chapter 映射 ─────────────────────────
# ch01: slides 1-12; ch02: 13-19; ch03: 20-26; ch04: 27-34; ch05: 35-42; ch06: 43-47; ch07: 48-52; ch08: 53-58
cum = [0]
for cn in range(1, 9):
    cum.append(cum[-1] + ch_slide_count[cn])
print("Slide ranges:", cum)

def which_ch(slide_num):
    for i, cn in enumerate(range(1, 9), 1):
        if cum[i-1] < slide_num <= cum[i]:
            return cn
    return None

# ── Step 5: 收集图片 rId 引用，建立需要注入的关系 ───────────────────
# For each slide's rels file, we need to:
# 1. Find image references
# 2. Map old targets to new unique names
# 3. Add the image relationship to the rels (if not already there)
# 4. Inject the image bytes

slide_re = re.compile(r'ppt/slides/slide(\d+)\.xml$')
rels_re  = re.compile(r'ppt/slides/_rels/slide(\d+)\.xml.rels$')

new_content  = {}  # filename -> bytes
injected_imgs = set()
updated_rels  = set()

for fname, data in content.items():
    rm = rels_re.match(fname)
    if rm:
        slide_num = int(rm.group(1))
        ch = which_ch(slide_num)
        tree = etree.fromstring(data)
        
        # Find existing rIds in this rels file
        existing_rids = {rel.get('Id') for rel in tree}
        next_rid = 1
        for r in tree:
            m = re.search(r'(\d+)$', r.get('Id','rId0'))
            if m:
                next_rid = max(next_rid, int(m.group(1)) + 1)

        changed = False
        for rel in list(tree):
            ttype   = rel.get('Type','')
            if 'image' not in ttype.lower():
                continue
            target = rel.get('Target','')
            orig   = target.split('/')[-1]
            key    = (ch, orig)
            if key not in media_map:
                continue
            
            new_name, img_bytes = media_map[key]
            # Update target
            dir_part = '/'.join(target.split('/')[:-1])
            new_target = f'{dir_part}/{new_name}' if dir_part else new_name
            rel.set('Target', new_target)
            changed = True
            
            # Inject image bytes if new
            if new_name not in injected_imgs:
                new_content[f'ppt/media/{new_name}'] = img_bytes
                injected_imgs.add(new_name)
                print(f"  + {new_name} ({len(img_bytes)//1024}KB)")

        # If this rels file has images but doesn't have their relationships yet,
        # we need to add them. But wait - if the rels already has rId for the image,
        # we just updated the target. If not, we need to add a new relationship.
        # Actually, the slide XML has blips with r:embed="rIdX", and the rels maps rIdX to the image.
        # If the rels file doesn't have the rId for the image, the blip will be broken.
        # Let's check: does the slide XML from the source have image blips with rIds
        # that are NOT in the rels? YES! That's the core issue.
        
        # Find image blip rIds in the slide XML
        slide_fname = f'ppt/slides/slide{slide_num}.xml'
        if slide_fname in content:
            slide_tree = etree.fromstring(content[slide_fname])
            img_rids = set()
            for blip in slide_tree.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}blip'):
                rid = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                if rid:
                    img_rids.add(rid)
            
            # Add missing image relationships
            for rid in img_rids:
                if rid in existing_rids:
                    continue  # already handled
                # This rId is used in slide but not in rels - need to add it
                orig_target = rels_map.get((ch, slide_num), {}).get(rid, '')
                if not orig_target:
                    continue
                orig_name = orig_target.split('/')[-1]
                key = (ch, orig_name)
                if key not in media_map:
                    continue
                new_name, img_bytes = media_map[key]
                dir_part = '/'.join(orig_target.split('/')[:-1])
                new_target = f'{dir_part}/{new_name}' if dir_part else new_name
                
                new_rel = etree.SubElement(tree, f'{{{NS_PKG}}}Relationship')
                new_rel.set('Id', rid)
                new_rel.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships}image')
                new_rel.set('Target', new_target)
                existing_rids.add(rid)
                changed = True
                
                if new_name not in injected_imgs:
                    new_content[f'ppt/media/{new_name}'] = img_bytes
                    injected_imgs.add(new_name)
                    print(f"  + [NEW REL] {new_name} ({len(img_bytes)//1024}KB)")

        new_content[fname] = etree.tostring(tree, xml_declaration=True,
                                            encoding='UTF-8', standalone=True)
        updated_rels.add(fname)
        continue

    if fname not in new_content:
        new_content[fname] = data

print(f"\nUpdated rels: {len(updated_rels)}, Injected images: {len(injected_imgs)}")

# ── Step 6: 写最终 PPTX ─────────────────────────────────────────────
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as zout:
    for fname, data in new_content.items():
        zout.writestr(fname, data)
    # Copy remaining from TMP1 not yet added
    with zipfile.ZipFile(TMP1, 'r') as zin:
        for fname in zin.namelist():
            if fname not in new_content:
                zout.writestr(fname, zin.read(fname))

size = os.path.getsize(OUT) / 1024 / 1024
print(f"\nFinal: {size:.1f} MB -> {OUT}")

# Verify
with zipfile.ZipFile(OUT, 'r') as z:
    imgs  = sorted([f for f in z.namelist() if f.startswith('ppt/media/') and not f.endswith('/')])
    slides = sorted([f for f in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$', f)])
    print(f"Slides: {len(slides)}, Media: {len(imgs)}")
    for img in imgs:
        print(f"  {img} ({len(z.read(img))//1024}KB)")
