"""PPT合并：使用python-pptx slide.part机制"""
import sys, os, re, shutil, zipfile
from pptx import Presentation
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from copy import deepcopy
from lxml import etree

OUT = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/LLM培训_PPT_完整版_v2.0.pptx"
CHAPTERS = [
    ("ch01_发展历史.pptx", True),   # (filename, is_template)
    ("ch02_预训练技术.pptx", False),
    ("ch03_后训练对齐.pptx", False),
    ("ch04_前沿LLM技术.pptx", False),
    ("ch05_多模态大模型.pptx", False),
    ("ch06_原生多模态.pptx", False),
    ("ch07_前沿热点.pptx", False),
    ("ch08_企业实践.pptx", False),
]
BASE = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/"

# Use ch01 as the base
src_base = Presentation(os.path.join(BASE, CHAPTERS[0][0]))
src_base.slide_width  = src_base.slide_width
src_base.slide_height = src_base.slide_height

# Count existing slides in base
existing_count = len(src_base.slides)
print("Base (ch01) slides: {}".format(existing_count))

# For each chapter, add its slides
total = existing_count
for ch_name, is_template in CHAPTERS[1:]:
    ch_path = os.path.join(BASE, ch_name)
    src = Presentation(ch_path)
    src_slides = list(src.slides)
    print("  {}: {} slides".format(ch_name, len(src_slides)))
    for sidx, slide in enumerate(src_slides):
        # Use the blank layout of destination prs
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
