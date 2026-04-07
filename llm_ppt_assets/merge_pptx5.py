"""
PPT合并：直接操作 ZIP XML，完美处理图片关系
"""
import sys, os, re, shutil, zipfile
from lxml import etree
from copy import deepcopy
from pptx import Presentation

OUT = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/LLM培训_PPT_完整版_v2.0.pptx"
TMP_MERGE = "/tmp/llm_ppt_merge_work.pptx"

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
BASE = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/"
NS_PKG  = "http://schemas.openxmlformats.org/package/2006/relationships"
NS_PPT  = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

# ── Step 1: python-pptx 复制所有幻灯片 ───────────────────────────
src = Presentation(os.path.join(BASE, CHAPTERS[0][0]))
print(f"Base (ch01): {len(src.slides)} slides")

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

src.save(TMP_MERGE)
print(f"\nMerged slide count: {len(src.slides)}")

# ── Step 2: 收集各章节图片 {(ch_num, orig_name): (new_name, bytes)} ──────
media_map = {}  # (ch_num, orig) -> (new_name, bytes)
for ch_name, ch_num in CHAPTERS:
    with zipfile.ZipFile(os.path.join(BASE, ch_name)) as z:
        for f in z.namelist():
            if f.startswith('ppt/media/') and not f.endswith('/'):
                orig = f.split('/')[-1]
                new  = f"mch{ch_num}_{orig}"
                media_map[(ch_num, orig)] = (new, z.read(f))

print(f"Total images collected: {len(media_map)}")
for k, (n, b) in media_map.items():
    print(f"  ch{k[0]}/{k[1]} -> {n} ({len(b)//1024}KB)")

# ── Step 3: 读取合并后的 ZIP ───────────────────────────────────────
with zipfile.ZipFile(TMP_MERGE, 'r') as z:
    all_files = z.namelist()
    zip_content = {f: z.read(f) for f in all_files}

# ── Step 4: 找出哪些 slide 来自哪个章节 ─────────────────────────────
# ch01: slides 1-12; ch02: 13-19; ch03: 20-26; ch04: 27-34; ch05: 35-42; ch06: 43-47; ch07: 48-52; ch08: 53-58
cum = [0]
for ch_name, ch_num in CHAPTERS:
    with zipfile.ZipFile(os.path.join(BASE, ch_name)) as z:
        n = len([f for f in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml', f)])
    cum.append(cum[-1] + n)
print(f"Slide ranges: {cum}")  # [0, 12, 19, 26, 34, 42, 47, 52, 58]

# cum[i] = slides before chapter i (1-indexed)
# slides (cum[i-1]+1) to cum[i] belong to chapter i
def which_chapter(slide_num):
    for i, (cn, _) in enumerate(CHAPTERS):
        if cum[i] < slide_num <= cum[i+1]:
            return cn
    return None

# ── Step 5: 更新所有 slide rels 文件 ───────────────────────────────
slide_re    = re.compile(r'ppt/slides/slide(\d+)\.xml')
rels_re     = re.compile(r'ppt/slides/_rels/slide(\d+)\.xml.rels')
new_zip     = {}
media_injected = set()

for fname, data in zip_content.items():
    m = rels_re.match(fname)
    if m:
        slide_num = int(m.group(1))
        ch_num    = which_chapter(slide_num)
        if ch_num is None:
            new_zip[fname] = data
            continue

        tree = etree.fromstring(data)
        changed = False
        for rel in list(tree):
            rtype = rel.get('Type','')
            if 'image' not in rtype.lower():
                continue
            target = rel.get('Target','')
            orig   = target.split('/')[-1]
            key    = (ch_num, orig)
            if key in media_map:
                new_name, img_bytes = media_map[key]
                # Fix target
                dir_part = '/'.join(target.split('/')[:-1])
                new_target = f'{dir_part}/{new_name}' if dir_part else new_name
                rel.set('Target', new_target)
                changed = True
                # Inject image bytes if new
                if new_name not in media_injected:
                    new_zip[f'ppt/media/{new_name}'] = img_bytes
                    media_injected.add(new_name)
                    print(f"  + {new_name} ({len(img_bytes)//1024}KB)")
        
        new_data = etree.tostring(tree, xml_declaration=True,
                                  encoding='UTF-8', standalone=True)
        new_zip[fname] = new_data
        continue

    # presentation.xml.rels: add slide relationships
    if fname == 'ppt/_rels/presentation.xml.rels':
        tree = etree.fromstring(data)
        # Find max Id
        all_ids = [int(re.search(r'\d+', r.get('Id','rId0')).group())
                   for r in tree if re.search(r'rId\d+', r.get('Id',''))]
        next_id = max(all_ids) + 1 if all_ids else 1

        # Add missing slide relationships
        # Find which slides are already referenced
        existing_targets = {r.get('Target','') for r in tree}
        cum_ids = [0]
        for cn, _ in enumerate(CHAPTERS, 1):
            with zipfile.ZipFile(os.path.join(BASE, CHAPTERS[cn-1][0])) as z:
                n = len([f for f in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml', f)])
            cum_ids.append(cum_ids[-1] + n)

        slide_re_in_dest = re.compile(r'ppt/slides/slide(\d+)\.xml')
        for sfname in sorted(new_zip.keys()):
            m = slide_re_in_dest.match(sfname)
            if not m:
                continue
            snum = int(m.group(1))
            target_path = f'slides/slide{snum}.xml'
            if target_path in existing_targets:
                continue
            # Add relationship
            rid = f'rId{next_id}'
            next_id += 1
            new_rel = etree.SubElement(tree, f'{{{NS_PKG}}}Relationship')
            new_rel.set('Id', rid)
            new_rel.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide')
            new_rel.set('Target', target_path)

        new_data = etree.tostring(tree, xml_declaration=True,
                                  encoding='UTF-8', standalone=True)
        new_zip[fname] = new_data
        print(f"Updated presentation.xml.rels (added {next_id-1} slide refs)")
        continue

    # For [Content_Types].xml - ensure slide content type registered
    if fname == '[Content_Types].xml':
        ct_tree = etree.fromstring(data)
        ct_ns = "http://schemas.openxmlformats.org/package/2006/content-types"
        # Ensure /ppt/slides/slide.xml Override exists
        override_uris = {el.get('PartName','') for el in ct_tree
                         if el.tag.endswith('}Override')}
        # Add one override per new slide (slides are already in template so this is fine)
        new_zip[fname] = data
        continue

    if fname not in new_zip:
        new_zip[fname] = data

# ── Step 6: 写最终 PPTX ───────────────────────────────────────────
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as zout:
    for fname, data in new_zip.items():
        zout.writestr(fname, data)
    # Also copy remaining files from tmp not yet added
    with zipfile.ZipFile(TMP_MERGE, 'r') as zin:
        for fname in zin.namelist():
            if fname not in new_zip:
                zout.writestr(fname, zin.read(fname))

size = os.path.getsize(OUT) / 1024 / 1024
print(f"\nFinal: {size:.1f} MB -> {OUT}")

# Verify
with zipfile.ZipFile(OUT, 'r') as z:
    imgs = sorted([f for f in z.namelist() if f.startswith('ppt/media/')])
    slides = sorted([f for f in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml', f)])
    print(f"Slides: {len(slides)}, Images: {len(imgs)}")
    for img in imgs:
        print(f"  {img} ({len(z.read(img))//1024}KB)")
