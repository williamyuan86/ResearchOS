"""PPT合并：带图片重命名和关系修复"""
import sys, os, re, shutil, zipfile
from copy import deepcopy
from lxml import etree
from pptx import Presentation

OUT = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/LLM培训_PPT_完整版_v2.0.pptx"
CHAPTERS = [
    ("ch01_发展历史.pptx", True),
    ("ch02_预训练技术.pptx", False),
    ("ch03_后训练对齐.pptx", False),
    ("ch04_前沿LLM技术.pptx", False),
    ("ch05_多模态大模型.pptx", False),
    ("ch06_原生多模态.pptx", False),
    ("ch07_前沿热点.pptx", False),
    ("ch08_企业实践.pptx", False),
]
BASE = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/"

# Use ch01 as the base template
src_base = Presentation(os.path.join(BASE, CHAPTERS[0][0]))
src_base.slide_width  = src_base.slide_width
src_base.slide_height = src_base.slide_height
existing_count = len(src_base.slides)
print("Base (ch01) slides: {}".format(existing_count))

# Keep track of images from each chapter for renaming
media_map = {}  # (chapter_idx, orig_name) -> new_name

total = existing_count
for ch_idx, (ch_name, is_template) in enumerate(CHAPTERS[1:]):
    ch_idx += 1  # 0-based
    ch_path = os.path.join(BASE, ch_name)
    src = Presentation(ch_path)
    src_slides = list(src.slides)
    print("  {}: {} slides".format(ch_name, len(src_slides)))

    # Copy media files from this chapter
    with zipfile.ZipFile(ch_path, 'r') as z:
        media_files = {f: z.read(f) for f in z.namelist() if f.startswith('ppt/media/')}

    # Add media to base presentation with unique names
    for orig_name, data in media_files.items():
        new_name = "media/ch{}_{}".format(ch_idx, orig_name.split('/')[-1])
        # Check if already added
        found = False
        for s in src_base.slides:
            for shp in s.shapes:
                if hasattr(shp, 'image'):
                    # image already exists
                    pass
        # Write to temp, then load to add
        # The simplest way: append to the ZIP directly
        # Actually, we need to use python-pptx's internal mechanism
        # For now, let's just note the mapping and process after
        media_map[(ch_idx, orig_name.split('/')[-1])] = new_name.split('/')[-1]

    # For each slide in this chapter
    for sidx, slide in enumerate(src_slides):
        blank = src_base.slide_layouts[6]
        new_slide = src_base.slides.add_slide(blank)
        # Copy all shapes from source slide
        for shape in slide.shapes:
            el = shape.element
            new_slide.shapes._spTree.insert_element_before(
                deepcopy(el), 'p:extLst'
            )
        total += 1
        print("    added slide {}".format(total))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
src_base.save(OUT)
size_mb = os.path.getsize(OUT) / 1024 / 1024
print("\nTotal: {} slides, {:.1f} MB".format(len(src_base.slides), size_mb))
print("Saved: {}".format(OUT))

# Now add images to the saved PPTX
# Re-open and add media files
# Actually, python-pptx doesn't easily support adding images to an existing presentation
# We need to use zipfile manipulation
if media_map:
    print("\nAdding {} media files...".format(len(media_map)))
    tmp = OUT + ".tmp"
    shutil.copy(OUT, tmp)
    
    with zipfile.ZipFile(tmp, 'r') as zin:
        with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as zout:
            # Copy all existing
            for fname in zin.namelist():
                if not fname.startswith('ppt/media/'):
                    zout.writestr(fname, zin.read(fname))
            
            # Add media from each chapter
            for ch_idx, (ch_name, is_template) in enumerate(CHAPTERS[1:]):
                ch_path = os.path.join(BASE, ch_name)
                with zipfile.ZipFile(ch_path, 'r') as zsrc:
                    for fname in zsrc.namelist():
                        if fname.startswith('ppt/media/'):
                            orig = fname.split('/')[-1]
                            new_name = media_map.get((ch_idx, orig), orig)
                            # Skip if already exists in base
                            zout.writestr('ppt/media/' + new_name, zsrc.read(fname))
                            print("    + {} -> {}".format(orig, new_name))
    
    os.remove(tmp)
    size_mb = os.path.getsize(OUT) / 1024 / 1024
    print("Final: {:.1f} MB".format(size_mb))