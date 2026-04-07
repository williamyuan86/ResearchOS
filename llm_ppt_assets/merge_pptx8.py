"""
PPT合并 v8：完整保留每个章节的slideLayouts，同时重写slides
"""
import sys, os, re, shutil, zipfile
from lxml import etree

OUT   = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/LLM培训_PPT_完整版_v2.0.pptx"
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
BASE   = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/"
NS_PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
NS_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_A   = "http://schemas.openxmlformats.org/drawingml/2006/main"

# ── 收集每个章节的全部内容 ──────────────────────────────────────────
ch_data = {}   # ch_num -> {fname: bytes}
ch_media = {}  # ch_num -> {orig: (new_name, bytes)}
ch_slide_count = {}

for ch_name, ch_num in CHAPTERS:
    ch_path = os.path.join(BASE, ch_name)
    files = {}
    with zipfile.ZipFile(ch_path) as z:
        for fname in z.namelist():
            files[fname] = z.read(fname)
    ch_data[ch_num] = files
    
    # Media
    ch_media[ch_num] = {}
    for f, data in files.items():
        if f.startswith('ppt/media/') and not f.endswith('/'):
            orig = f.split('/')[-1]
            new  = "mch%d_%s" % (ch_num, orig)
            ch_media[ch_num][orig] = (new, data)
    
    n = len([f for f in files if re.match(r'ppt/slides/slide\d+\.xml$', f)])
    ch_slide_count[ch_num] = n

# Build slide index: global -> (ch, local_si, slide_bytes, rels_bytes, imgs_to_add)
cum = [0]
for cn in range(1, 9):
    cum.append(cum[-1] + ch_slide_count[cn])
print("Slide ranges:", cum)

global_info = {}
gn = 1
for ch_num in range(1, 9):
    files = ch_data[ch_num]
    for fname in sorted(files.keys()):
        m = re.match(r'ppt/slides/slide(\d+)\.xml$', fname)
        if not m:
            continue
        local_si = int(m.group(1))
        
        # Get rels
        rels_fname = 'ppt/slides/_rels/slide%d.xml.rels' % local_si
        rels_bytes = files.get(rels_fname, b'')
        
        # Find images used in this slide
        slide_tree = etree.fromstring(files[fname])
        img_rids = {}
        for blip in slide_tree.iter('{%s}blip' % NS_A):
            rid = blip.get('{%s}embed' % NS_REL)
            if rid:
                img_rids[rid] = True
        
        # Map rIds to targets in rels
        rid_to_target = {}
        if rels_bytes:
            rels_tree = etree.fromstring(rels_bytes)
            for rel in rels_tree:
                if rel.get('Id') in img_rids:
                    rid_to_target[rel.get('Id')] = rel.get('Target','').split('/')[-1]
        
        # Determine which images to inject
        imgs = {}
        for rid, orig_name in rid_to_target.items():
            if orig_name in ch_media[ch_num]:
                imgs[orig_name] = ch_media[ch_num][orig_name]
        
        global_info[gn] = {
            'ch': ch_num, 'local_si': local_si,
            'slide_bytes': files[fname],
            'rels_bytes': rels_bytes,
            'imgs': imgs,
        }
        gn += 1

total = gn - 1
print("Total slides:", total)

# ── 用 ch01 作为基础模板 ─────────────────────────────────────────────
template = ch_data[1]
new_content = {}

# Copy all template files EXCEPT slides/rels
for fname, data in template.items():
    if re.match(r'ppt/slides/slide\d+\.xml$', fname): continue
    if re.match(r'ppt/slides/_rels/slide\d+\.xml.rels$', fname): continue
    new_content[fname] = data

# Copy all chapter slideLayouts and slideMasters (needed by their slides)
for ch_num in range(2, 9):
    for fname, data in ch_data[ch_num].items():
        if not fname.startswith('ppt/slideLayouts/') and not fname.startswith('ppt/slideMasters/'):
            continue
        new_content[fname] = data

# Copy all media (unique names)
all_media_added = set()
for ch_num in range(1, 9):
    for orig_name, (new_name, img_bytes) in ch_media[ch_num].items():
        path = 'ppt/media/' + new_name
        if path not in all_media_added:
            new_content[path] = img_bytes
            all_media_added.add(path)
            print("  + %s (%dKB)" % (new_name, len(img_bytes)//1024))

# ── 添加所有幻灯片 ──────────────────────────────────────────────────
for gsn in range(1, total + 1):
    info = global_info[gsn]
    ch   = info['ch']
    
    slide_tree = etree.fromstring(info['slide_bytes'])
    rels_tree  = etree.fromstring(info['rels_bytes'])
    
    existing_rids = {rel.get('Id') for rel in rels_tree}
    
    # Fix/update image relationships
    for rel in list(rels_tree):
        rtype = rel.get('Type','')
        if 'image' not in rtype.lower():
            continue
        target = rel.get('Target','')
        orig   = target.split('/')[-1]
        key    = (ch, orig)
        if key in [(ch, k) for k in info['imgs']]:
            new_name = info['imgs'].get(orig, (None,))[0]
            if new_name:
                rel.set('Target', 'media/%s' % new_name)
    
    # Add missing image relationships (rId exists in blip but not in rels)
    for blip in slide_tree.iter('{%s}blip' % NS_A):
        rid = blip.get('{%s}embed' % NS_REL)
        if not rid or rid in existing_rids:
            continue
        # Find what this rid should point to in original rels
        orig_target = ''
        if info['rels_bytes']:
            rt = etree.fromstring(info['rels_bytes'])
            for rel in rt:
                if rel.get('Id') == rid:
                    orig_target = rel.get('Target','')
                    break
        orig_name = orig_target.split('/')[-1] if orig_target else ''
        key = (ch, orig_name)
        if key in [(ch, k) for k in info['imgs']]:
            new_name, img_bytes = info['imgs'][orig_name]
            new_rel = etree.SubElement(rels_tree, '{%s}Relationship' % NS_PKG)
            new_rel.set('Id', rid)
            new_rel.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image')
            new_rel.set('Target', 'media/%s' % new_name)
            existing_rids.add(rid)
            path = 'ppt/media/%s' % new_name
            if path not in all_media_added:
                new_content[path] = img_bytes
                all_media_added.add(path)
                print("  + [missing rel] %s" % new_name)
    
    new_slide_fname = 'ppt/slides/slide%d.xml' % gsn
    new_rels_fname  = 'ppt/slides/_rels/slide%d.xml.rels' % gsn
    new_content[new_slide_fname] = info['slide_bytes']
    new_content[new_rels_fname]  = etree.tostring(rels_tree, xml_declaration=True,
                                                    encoding='UTF-8', standalone=True)

# ── 更新 presentation.xml ───────────────────────────────────────────
pres_tree = etree.fromstring(new_content['ppt/presentation.xml'])
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
sldIdLst = pres_tree.find('.//{%s}sldIdLst' % NS_P)
if sldIdLst is not None:
    for child in list(sldIdLst): sldIdLst.remove(child)

# Get max existing id
all_ids = []
for el in pres_tree.iter():
    for k, v in el.attrib.items():
        if v.isdigit(): all_ids.append(int(v))
next_id = max(all_ids) + 1 if all_ids else 256

# Get max rId from pres rels
pres_rels_tree = etree.fromstring(new_content['ppt/_rels/presentation.xml.rels'])
next_rid = 1
for rel in pres_rels_tree:
    m = re.search(r'rId(\d+)', rel.get('Id','rId0'))
    if m: next_rid = max(next_rid, int(m.group(1)) + 1)

for gsn in range(1, total + 1):
    sid = etree.SubElement(sldIdLst, '{%s}sldId' % NS_P)
    sid.set('id', str(next_id)); next_id += 1
    rrid = 'rId%d' % next_rid
    sid.set('{%s}id' % NS_REL, rrid); next_rid += 1
    
    new_rel = etree.SubElement(pres_rels_tree, '{%s}Relationship' % NS_PKG)
    new_rel.set('Id', rrid)
    new_rel.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide')
    new_rel.set('Target', 'slides/slide%d.xml' % gsn)

new_content['ppt/presentation.xml'] = etree.tostring(pres_tree, xml_declaration=True,
                                                      encoding='UTF-8', standalone=True)
new_content['ppt/_rels/presentation.xml.rels'] = etree.tostring(pres_rels_tree,
                                                                  xml_declaration=True,
                                                                  encoding='UTF-8', standalone=True)

# ── 写文件 ──────────────────────────────────────────────────────────
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as zout:
    for fname, data in sorted(new_content.items()):
        zout.writestr(fname, data)

size = os.path.getsize(OUT) / 1024 / 1024
print("\nFinal: %.1f MB" % size)

with zipfile.ZipFile(OUT) as z:
    imgs   = sorted([f for f in z.namelist() if f.startswith('ppt/media/') and not f.endswith('/')])
    slides = sorted([f for f in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$', f)])
    print("Slides: %d, Media: %d" % (len(slides), len(imgs)))
    for img in imgs:
        print("  %s (%dKB)" % (img, len(z.read(img))//1024))
