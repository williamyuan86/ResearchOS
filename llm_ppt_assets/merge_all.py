"""合并所有章节PPT为一个整体文件"""
import sys, os
sys.path.insert(0, '/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters')
from pptx import Presentation
from pptx.util import Inches
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

OUT_MERGED = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/LLM培训_PPT_完整版_v2.0.pptx"
ASSETS = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters"

# 章节顺序
chapters = [
    (1, "ch01_发展历史.pptx", "PART 01  大模型发展历史"),
    (2, "ch02_预训练技术.pptx", "PART 02  预训练技术"),
    (3, "ch03_后训练对齐.pptx", "PART 03  后训练与对齐"),
    (4, "ch04_前沿LLM技术.pptx", "PART 04  前沿LLM技术方向"),
    (5, "ch05_多模态大模型.pptx", "PART 05  多模态大模型技术"),
    (6, "ch06_原生多模态.pptx", "PART 06  原生多模态大模型"),
    (7, "ch07_前沿热点.pptx", "PART 07  前沿热点与未来方向"),
    (8, "ch08_企业实践.pptx", "PART 08  企业实践建议"),
]

# 新建空白16:9 presentation
prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)

total = 0
for ch_num, fname, title in chapters:
    path = os.path.join(ASSETS, fname)
    src = Presentation(path)
    src.slide_width  = Inches(13.33)
    src.slide_height = Inches(7.5)
    n = len(src.slides)
    print("  Chapter {}: {} slides".format(ch_num, n))
    for i, slide in enumerate(src.slides):
        # 用空白布局复制
        blank_layout = src.slide_layouts[6]
        new_slide = prs.slides.add_slide(blank_layout)
        # 复制所有shapes
        for shape in slide.shapes:
            el = shape._element
            new_slide.shapes._spTree.insert_element_before(el, 'p:extLst')
    total += n

os.makedirs(os.path.dirname(OUT_MERGED), exist_ok=True)
prs.save(OUT_MERGED)
size_mb = os.path.getsize(OUT_MERGED) / 1024 / 1024
print("\nMerged: {} slides, {:.1f} MB".format(total, size_mb))
print("Saved: {}".format(OUT_MERGED))
