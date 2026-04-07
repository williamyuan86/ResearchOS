"""
PPT合并 v7：纯ZIP操作，直接重写slides + 正确注入图片关系
策略：
1. 把每个章节的ppt/slides/和ppt/media/提取出来
2. 对每个slide，重写其rels文件（加入图片关系）
3. 更新presentation.xml的slideId列表
4. 全部写入新PPTX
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

# ── Step 1: 收集每个章节的幻灯片和媒体 ──────────────────────────────
# slides_by_ch[ch_num] = [(slideN.xml, slideN.xml.rels, media_files_dict)]
# media_by_ch[ch_num]  = {orig_name: (new_name, bytes)}
slides_by_ch  = {}
media_by_ch   = {}
ch_slide_nums = {}  # ch_num -> [slide indices in this ch]

for ch_name, ch_num in CHAPTERS:
    ch_path = os.path.join(BASE, ch_name)
    with zipfile.ZipFile(ch_path) as z:
        names = z.namelist()
        # Slides (only the actual slide XML files, not layouts)
        slide_files = sorted([f for f in names if re.match(r'ppt/slides/slide\d+\.xml$', f)],
                              key=lambda x: int(re.search(r'\d+', x).group()))
        rels_files  = {int(re.search(r'\d+', re.search(r'slide(\d+)', f).group(1)).group()):
                           f for f in names if re.match(r'ppt/slides/_rels/slide\d+\.xml.rels$', f)}
        
        slides_by_ch[ch_num] = []
        for sf in slide_files:
            si = int(re.search(r'\d+', sf).group())
            rf = rels_files.get(si, None)
            slides_by_ch[ch_num].append((si, sf, rf))
        
        # Media - unique names per chapter
        media_by_ch[ch_num] = {}
        for f in names:
            if f.startswith('ppt/media/') and not f.endswith('/'):
                orig = f.split('/')[-1]
                new  = "mch%d_%s" % (ch_num, orig)
                media_by_ch[ch_num][orig] = (new, z.read(f))

# Build slide index: global_slide_num -> (ch_num, local_slide_idx, slide_xml, rels_xml, media_to_inject)
global_slide_info = {}
gn = 1
for ch_num in range(1, 9):
    for local_si, slide_fname, rels_fname in slides_by_ch[ch_num]:
        with zipfile.ZipFile(os.path.join(BASE, CHAPTERS[ch_num-1][0])) as z:
            slide_xml = z.read(slide_fname)
            rels_xml  = z.read(rels_fname) if rels_fname else b''
            
            # Find which images this slide uses
            tree = etree.fromstring(slide_xml)
            img_rids = {}
            for blip in tree.iter('{%s}blip' % NS_A):
                rid = blip.get('{%s}embed' % NS_REL)
                if rid:
                    img_rids[rid] = True
            
            # Find targets for these rIds in rels
            rels_tree = etree.fromstring(rels_xml)
            rid_to_target = {}
            for rel in rels_tree:
                if rel.get('Id') in img_rids:
                    rid_to_target[rel.get('Id')] = rel.get('Target','').split('/')[-1]
            
            # Images to inject: {orig_name: (new_name, bytes)}
            imgs = {}
            for rid, orig_name in rid_to_target.items():
                if orig_name in media_by_ch[ch_num]:
                    new_name, bytes_img = media_by_ch[ch_num][orig_name]
                    imgs[orig_name] = (new_name, bytes_img)
        
        global_slide_info[gn] = {
            'ch': ch_num,
            'local_si': local_si,
            'slide_xml': slide_xml,
            'rels_xml': rels_xml,
            'img_rids': img_rids,
            'rid_to_target': rid_to_target,
            'imgs': imgs,
        }
        gn += 1

total_slides = gn - 1
print("Total slides:", total_slides)
total_media = sum(len(m) for m in media_by_ch.values())
print("Total media:", total_media)

# ── Step 2: 读取 ch01 的完整结构作为基础模板 ────────────────────────
TEMPLATE = os.path.join(BASE, "ch01_发展历史.pptx")
with zipfile.ZipFile(TEMPLATE) as z:
    template_files = set(z.namelist())
    template_content = {f: z.read(f) for f in z.namelist()}

# ── Step 3: 构建新的 content dict ──────────────────────────────────
new_content = {}

# Copy everything from template EXCEPT slides and their rels
for fname, data in template_content.items():
    if re.match(r'ppt/slides/slide\d+\.xml$', fname):
        continue
    if re.match(r'ppt/slides/_rels/slide\d+\.xml.rels$', fname):
        continue
    new_content[fname] = data

# Add slides and updated rels
for gsn in range(1, total_slides + 1):
    info = global_slide_info[gsn]
    
    # Rewrite slide rels: add missing image relationships
    rels_tree = etree.fromstring(info['rels_xml'])
    
    # Find existing rIds
    existing = {rel.get('Id') for rel in rels_tree}
    next_rid_num = 1
    for rel in rels_tree:
        m = re.search(r'rId(\d+)', rel.get('Id',''))
        if m:
            next_rid_num = max(next_rid_num, int(m.group(1)) + 1)
    
    # Check slide XML for image rIds not in rels
    slide_tree = etree.fromstring(info['slide_xml'])
    for blip in slide_tree.iter('{%s}blip' % NS_A):
        rid = blip.get('{%s}embed' % NS_REL)
        if not rid:
            continue
        if rid in existing:
            continue
        # Need to add this relationship
        orig_target = info['rid_to_target'].get(rid, '')
        orig_name = orig_target.split('/')[-1] if orig_target else ''
        if not orig_name or orig_name not in info['imgs']:
            continue
        
        new_name, img_bytes = info['imgs'][orig_name]
        new_rel = etree.SubElement(rels_tree, '{%s}Relationship' % NS_PKG)
        new_rel.set('Id', rid)
        new_rel.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image')
        new_rel.set('Target', 'media/%s' % new_name)
        existing.add(rid)
        print("  [%d] Added missing rel: %s -> %s" % (gsn, rid, new_name))
    
    # Also update existing image rels to point to new unique names
    for rel in list(rels_tree):
        rtype = rel.get('Type','')
        if 'image' not in rtype.lower():
            continue
        target = rel.get('Target','')
        orig   = target.split('/')[-1]
        key    = (info['ch'], orig)
        if key in [(info['ch'], k) for k in info['imgs']]:
            new_name = info['imgs'].get(orig, (None,))[0]
            if new_name:
                dir_part = '/'.join(target.split('/')[:-1])
                rel.set('Target', '%s/%s' % (dir_part, new_name) if dir_part else new_name)
    
    new_rels_xml = etree.tostring(rels_tree, xml_declaration=True,
                                   encoding='UTF-8', standalone=True)
    
    new_slide_fname = 'ppt/slides/slide%d.xml' % gsn
    new_rels_fname  = 'ppt/slides/_rels/slide%d.xml.rels' % gsn
    
    new_content[new_slide_fname] = info['slide_xml']
    new_content[new_rels_fname]  = new_rels_xml

# Add all media
for ch_num in range(1, 9):
    for orig_name, (new_name, img_bytes) in media_by_ch[ch_num].items():
        path = 'ppt/media/%s' % new_name
        if path not in new_content:
            new_content[path] = img_bytes
            print("  + %s (%dKB)" % (new_name, len(img_bytes)//1024))

# ── Step 4: 更新 presentation.xml 的 sldIdLst ──────────────────────
pres_xml = template_content['ppt/presentation.xml']
pres_tree = etree.fromstring(pres_xml)

NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
sldIdLst = pres_tree.find('.//{%s}sldIdLst' % NS_P)
if sldIdLst is not None:
    # Clear existing slide IDs
    for child in list(sldIdLst):
        sldIdLst.remove(child)
    
    # Find max id
    all_ids = [int(el.get('id',0)) for el in pres_tree.iter() if el.get('id','').isdigit()]
    next_id = max(all_ids) + 1 if all_ids else 256
    
    # Find existing max rId in pres rels
    pres_rels_xml = template_content['ppt/_rels/presentation.xml.rels']
    pres_rels_tree = etree.fromstring(pres_rels_xml)
    rids = []
    for r in pres_rels_tree:
        m = re.search(r'rId(\d+)', r.get('Id','rId0'))
        if m:
            rids.append(int(m.group(1)))
    next_rid = max(rids) + 1 if rids else 1
    
    # Add each slide
    for gsn in range(1, total_slides + 1):
        sid = etree.SubElement(sldIdLst, '{%s}sldId' % NS_P)
        sid.set('id', str(next_id)); next_id += 1
        sid.set('{%s}id' % NS_REL, 'rId%d' % next_rid); next_rid += 1
        
        # Add to pres rels
        new_rel = etree.SubElement(pres_rels_tree, '{%s}Relationship' % NS_PKG)
        new_rel.set('Id', 'rId%d' % (next_rid - 1))
        new_rel.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide')
        new_rel.set('Target', 'slides/slide%d.xml' % gsn)

new_pres_xml     = etree.tostring(pres_tree, xml_declaration=True,
                                   encoding='UTF-8', standalone=True)
new_pres_rels    = etree.tostring(pres_rels_tree, xml_declaration=True,
                                   encoding='UTF-8', standalone=True)
new_content['ppt/presentation.xml']         = new_pres_xml
new_content['ppt/_rels/presentation.xml.rels'] = new_pres_rels

# ── Step 5: 写 PPTX ─────────────────────────────────────────────────
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as zout:
    for fname, data in sorted(new_content.items()):
        zout.writestr(fname, data)

size = os.path.getsize(OUT) / 1024 / 1024
print("\nFinal: %.1f MB -> %s" % (size, OUT))

# Verify
with zipfile.ZipFile(OUT, 'r') as z:
    imgs   = sorted([f for f in z.namelist() if f.startswith('ppt/media/') and not f.endswith('/')])
    slides = sorted([f for f in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$', f)])
    print("Slides: %d, Media: %d" % (len(slides), len(imgs)))
    for img in imgs:
        print("  %s (%dKB)" % (img, len(z.read(img))//1024))
