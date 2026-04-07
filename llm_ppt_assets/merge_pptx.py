"""
PPT合并：使用python-pptx底层XML直接复制
"""
import zipfile, os, re, shutil
from lxml import etree
from copy import deepcopy
from pptx import Presentation

OUT = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/LLM培训_PPT_完整版_v2.0.pptx"
CHAPTERS = [
    "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch01_发展历史.pptx",
    "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch02_预训练技术.pptx",
    "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch03_后训练对齐.pptx",
    "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch04_前沿LLM技术.pptx",
    "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch05_多模态大模型.pptx",
    "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch06_原生多模态.pptx",
    "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch07_前沿热点.pptx",
    "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch08_企业实践.pptx",
]

TEMPLATE = CHAPTERS[0]
TMP = "/tmp/llm_merged_build.pptx"
shutil.copy(TEMPLATE, TMP)

# Open template
with zipfile.ZipFile(TEMPLATE, 'r') as z:
    template_files = set(z.namelist())
    template_media = {f: z.read(f) for f in z.namelist() if f.startswith('ppt/media/')}
    pres_xml = z.read('ppt/presentation.xml')
    pres_rels = z.read('ppt/_rels/presentation.xml.rels')
    ct_xml = z.read('[Content_Types].xml')

# Parse presentation.xml to find slide ID pool
pres_tree = etree.fromstring(pres_xml)
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
sldIdLst = pres_tree.find('.//{%s}sldIdLst' % NS_P)
existing_slds = list(sldIdLst)
existing_ids = [int(s.get('id', 0)) for s in existing_slds]
max_id = max(existing_ids) if existing_ids else 0
base_slide_count = len(existing_slds)

pres_rels_tree = etree.fromstring(pres_rels)
existing_rels = list(pres_rels_tree)

# Find max rId in pres_rels
rId_pat = re.compile(r'Id="(rId\d+)"')
rId_nums = [int(re.search(r'\d+', r.get('Id','')).group()) for r in existing_rels if re.search(r'rId\d+', r.get('Id',''))]
max_rId = max(rId_nums) if rId_nums else 0

# Media already in template
all_media = dict(template_media)
# Count slides in template
template_slide_re = re.compile(r'ppt/slides/slide(\d+)\.xml')
template_slides = sorted([int(m.group(1)) for m in (template_slide_re.match(f) for f in template_files) if m])
print("Template slides: {} (max {})".format(len(template_slides), max(template_slides)))

# New content dict
new_content = dict(template_media)
new_files = set(template_files)  # files already in template

# Copy from template's presentation.xml
new_pres_xml = pres_xml
new_pres_rels_xml = pres_rels

# Process chapters
cur_slide_num = max(template_slides) + 1 if template_slides else 1
cur_rId = max_rId + 1

# Reload pres_rels tree from original (not yet modified)
pres_rels_tree = etree.fromstring(pres_rels)

# Now add slides from all chapters (skip ch01 template itself)
for ch_idx, ch_path in enumerate(CHAPTERS):
    print("\nChapter {}: {}".format(ch_idx+1, os.path.basename(ch_path)))

    with zipfile.ZipFile(ch_path, 'r') as z:
        ch_files = z.namelist()

    # Find slides in this chapter
    ch_slides = sorted([int(re.search(r'\d+', f).group()) for f in ch_files if re.match(r'ppt/slides/slide\d+\.xml', f)])
    print("  Slides: {}".format(ch_slides))

    with zipfile.ZipFile(ch_path, 'r') as z:
        for sld_num in ch_slides:
            # Skip first slide of chapter 1 (it's the template's slide 1, which is the cover)
            if ch_idx == 0 and sld_num == 1:
                print("  Skipping ch01 slide 1 (cover already in template)")
                # Just use the template as-is
                cur_slide_num += 1
                continue

            sld_path = 'ppt/slides/slide{}.xml'.format(sld_num)
            rels_path = 'ppt/slides/_rels/slide{}.xml.rels'.format(sld_num)

            with zipfile.ZipFile(ch_path, 'r') as z:
                sld_xml = z.read(sld_path)
                sld_rels = z.read(rels_path) if rels_path in z.namelist() else b''

            # Copy any new media from this slide
            if sld_rels:
                rels_tree = etree.fromstring(sld_rels)
                for rel in rels_tree:
                    target = rel.get('Target', '')
                    if '../media/' in target or target.startswith('media/'):
                        media_name = target.split('/')[-1]
                        if media_name not in all_media:
                            with zipfile.ZipFile(ch_path, 'r') as z:
                                all_media[media_name] = z.read('ppt/media/' + media_name)
                            print("    +media: {}".format(media_name))

            new_slide_path = 'ppt/slides/slide{}.xml'.format(cur_slide_num)
            new_rels_path = 'ppt/slides/_rels/slide{}.xml.rels'.format(cur_slide_num)

            # Update relationship IDs in slide XML
            sld_tree = etree.fromstring(sld_xml)
            new_rId = 'rId{}'.format(cur_rId)

            # Add to presentation.xml sldIdLst
            sldId = etree.SubElement(sldIdLst, '{%s}sldId' % NS_P)
            sldId.set('id', str(max_id + cur_slide_num))
            sldId.set('{%s}id' % NS_R, new_rId)

            # Add to presentation.xml.rels
            new_rel = etree.SubElement(pres_rels_tree, '{%s}Relationship' % "http://schemas.openxmlformats.org/package/2006/relationships")
            new_rel.set('Id', new_rId)
            new_rel.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide')
            new_rel.set('Target', 'slides/slide{}.xml'.format(cur_slide_num))

            new_content[new_slide_path] = sld_xml
            new_content[new_rels_path] = sld_rels
            new_files.add(new_slide_path)
            new_files.add(new_rels_path)

            print("    slide{} -> new slide{} (rId={})".format(sld_num, cur_slide_num, new_rId))
            cur_slide_num += 1
            cur_rId += 1

# Write updated presentation.xml and rels
new_pres_xml = etree.tostring(pres_tree, xml_declaration=True, encoding='UTF-8', standalone=True)
new_pres_rels_xml = etree.tostring(pres_rels_tree, xml_declaration=True, encoding='UTF-8', standalone=True)
new_content['ppt/presentation.xml'] = new_pres_xml
new_content['ppt/_rels/presentation.xml.rels'] = new_pres_rels_xml

# Add media files
for media_name, data in all_media.items():
    path = 'ppt/media/' + media_name
    if path not in new_files:
        new_content[path] = data

# Update [Content_Types].xml to register slide content type if needed
ct_tree = etree.fromstring(ct_xml)
ct_ns = "http://schemas.openxmlformats.org/package/2006/content-types"
for ct in ct_tree.findall('{%s}Override' % ct_ns):
    if 'slides/slide' in ct.get('PartName', ''):
        pass  # already registered

# Write final pptx
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as zout:
    # Write all new content
    for fname, data in new_content.items():
        zout.writestr(fname, data)
    # Also copy any remaining files from template not in new_content
    with zipfile.ZipFile(TEMPLATE, 'r') as zin:
        for fname in zin.namelist():
            if fname not in new_content:
                zout.writestr(fname, zin.read(fname))

size_mb = os.path.getsize(OUT) / 1024 / 1024
print("\nMerged: {} files, {:.1f} MB".format(len(new_files), size_mb))
print("Saved: {}".format(OUT))
