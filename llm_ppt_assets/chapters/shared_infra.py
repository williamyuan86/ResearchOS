"""
LLM培训PPT — 共享基础设施
包含：配色方案、布局常量、共用绘制函数
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

# ─── 配色方案（学院专业风格） ─────────────────────────────────────────────────
NAVY        = RGBColor(0x1A, 0x35, 0x6E)
BLUE        = RGBColor(0x1E, 0x5A, 0x9E)
LIGHT_BLUE  = RGBColor(0xD6, 0xE4, 0xF0)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
DARK_GRAY   = RGBColor(0x1F, 0x29, 0x37)
MID_GRAY    = RGBColor(0x4A, 0x4A, 0x4A)
LIGHT_GRAY  = RGBColor(0xF5, 0xF5, 0xF5)
ORANGE      = RGBColor(0xE0, 0x7A, 0x21)
GREEN       = RGBColor(0x21, 0x8A, 0x5C)
PURPLE      = RGBColor(0x8E, 0x44, 0xAD)
DARK_GREEN  = RGBColor(0x16, 0x6D, 0x8A)
RED         = RGBColor(0xC0, 0x39, 0x2B)
TEAL        = RGBColor(0x00, 0x8B, 0x8B)

W  = Inches(13.33)
H  = Inches(7.5)
ASSETS = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/figures/extracted"

# ─── 基础 Presentation ─────────────────────────────────────────────────────────

def new_prs():
    prs = Presentation()
    prs.slide_width  = W
    prs.slide_height = H
    return prs

def add_slide(prs, layout_idx=6):
    return prs.slides.add_slide(prs.slide_layouts[layout_idx])

def clear_placeholders(slide):
    for ph in slide.placeholders:
        sp = ph._element
        sp.getparent().remove(sp)

# ─── 基础形状 ─────────────────────────────────────────────────────────────────

def add_rect(slide, left, top, width, height, fill_color,
             line_color=None, line_width_pt=0.75):
    shape = slide.shapes.add_shape(1, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(line_width_pt)
    else:
        shape.line.fill.background()
    return shape

def add_textbox(slide, left, top, width, height, text,
                font_size=13, bold=False, italic=False,
                color=DARK_GRAY, align=PP_ALIGN.LEFT,
                word_wrap=True, font_name="Microsoft YaHei"):
    txb = slide.shapes.add_textbox(left, top, width, height)
    tf  = txb.text_frame
    tf.word_wrap = word_wrap
    p    = tf.paragraphs[0]
    p.alignment = align
    run          = p.add_run()
    run.text     = text
    run.font.size = Pt(font_size)
    run.font.bold   = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name  = font_name
    return txb

def add_image(slide, img_path, left, top, width=None, height=None):
    from PIL import Image as PILImage
    if not os.path.exists(img_path):
        return None
    img = PILImage.open(img_path)
    w, h = img.size
    ratio = h / w
    if width and height:
        slide.shapes.add_picture(img_path, left, top, width, height)
    elif width:
        slide.shapes.add_picture(img_path, left, top, width=width)
    elif height:
        slide.shapes.add_picture(img_path, left, top, height=height)
    else:
        slide.shapes.add_picture(img_path, left, top)
    return (w, h)

def add_image_auto(slide, img_path, left, top, max_width, max_height):
    """智能缩放图片，保持宽高比，不超过max_width/max_height"""
    from PIL import Image as PILImage
    if not os.path.exists(img_path):
        return None
    img = PILImage.open(img_path)
    w, h = img.size
    ratio = h / w
    # 先按宽度
    target_w = min(max_width, Inches(w * 150 / 72))  # 默认150dpi
    target_h = target_w * ratio
    if target_h > max_height:
        target_h = max_height
        target_w = max_height / ratio
    slide.shapes.add_picture(img_path, left, top, width=target_w, height=target_h)
    return (w, h)

# ─── 标准页面布局 ─────────────────────────────────────────────────────────────

def std_header(slide, title, subtitle=None, cite_text=None):
    """深蓝顶部导航栏 + 标题"""
    add_rect(slide, 0, 0, W, Inches(1.0), NAVY)
    add_textbox(slide, Inches(0.4), Inches(0.12), Inches(10), Inches(0.6),
                title, font_size=26, bold=True, color=WHITE)
    if subtitle:
        add_textbox(slide, Inches(0.4), Inches(0.65), Inches(10), Inches(0.3),
                    subtitle, font_size=11, color=LIGHT_BLUE)
    if cite_text:
        add_textbox(slide, Inches(0.3), H - Inches(0.28), Inches(12.7), Inches(0.25),
                    cite_text, font_size=8, color=MID_GRAY, align=PP_ALIGN.RIGHT)
    # 内容区背景
    add_rect(slide, 0, Inches(1.0), W, H - Inches(1.0), LIGHT_GRAY)

def std_cite(slide, cite_text):
    """右下角引用（小字）"""
    add_textbox(slide, Inches(0.3), H - Inches(0.28), Inches(12.7), Inches(0.25),
                cite_text, font_size=8, color=MID_GRAY, align=PP_ALIGN.RIGHT)

def std_bg(slide):
    """标准内容背景"""
    add_rect(slide, 0, Inches(1.0), W, H - Inches(1.0), LIGHT_GRAY)

# ─── 章节分隔页 ──────────────────────────────────────────────────────────────

def chapter_divider(prs, num, title, subtitle=""):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    add_rect(slide, 0, 0, W, H, NAVY)
    add_rect(slide, 0, Inches(3.6), W, Inches(0.06), ORANGE)
    add_textbox(slide, Inches(0.8), Inches(1.8), Inches(11.5), Inches(0.8),
                f"PART {num:02d}", font_size=16, bold=True,
                color=ORANGE, align=PP_ALIGN.LEFT)
    add_textbox(slide, Inches(0.8), Inches(2.5), Inches(11.5), Inches(1.1),
                title, font_size=38, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
    if subtitle:
        add_textbox(slide, Inches(0.8), Inches(3.9), Inches(11.5), Inches(0.6),
                    subtitle, font_size=17, color=LIGHT_BLUE, align=PP_ALIGN.LEFT)
    return slide

# ─── 封面 ─────────────────────────────────────────────────────────────────────

def cover_slide(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    add_rect(slide, 0, 0, W, H, NAVY)
    add_rect(slide, 0, Inches(5.0), W, Inches(0.08), ORANGE)
    add_textbox(slide, Inches(0.8), Inches(1.5), Inches(11.5), Inches(1.4),
                "大语言模型（LLM）技术培训", font_size=44, bold=True,
                color=WHITE, align=PP_ALIGN.CENTER)
    add_textbox(slide, Inches(0.8), Inches(3.0), Inches(11.5), Inches(0.8),
                "发展历史 · 前沿技术 · 原生多模态", font_size=22,
                color=LIGHT_BLUE, align=PP_ALIGN.CENTER)
    add_textbox(slide, Inches(0.8), Inches(3.8), Inches(11.5), Inches(0.5),
                "Hinton 整理 | 2026年4月", font_size=15,
                color=RGBColor(0xAA, 0xBB, 0xDD), align=PP_ALIGN.CENTER)
    add_textbox(slide, Inches(0.5), Inches(6.6), Inches(12.3), Inches(0.4),
                "覆盖范围：2018—2026年前沿技术 | 内容源自原始论文", font_size=10,
                color=MID_GRAY, align=PP_ALIGN.CENTER)
    return slide

# ─── 目录页 ───────────────────────────────────────────────────────────────────

def toc_slide(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    std_header(slide, "目录 Contents", "本次培训内容概览（8章）")
    std_bg(slide)

    sections = [
        ("01", "大模型发展历史",    "统计语言模型→Transformer→BERT→GPT→ChatGPT→开源浪潮→国产崛起"),
        ("02", "预训练技术",        "Scaling Laws · 注意力演进 · MoE · 状态空间模型 · 位置编码 · 数据工程"),
        ("03", "后训练与对齐",      "RLHF · DPO · GRPO · 思维链 · o1/o3推理突破 · 对齐全景"),
        ("04", "前沿 LLM 技术方向",  "长上下文 · 高效推理 · RAG · Tool Use · Agent · 开源生态"),
        ("05", "多模态大模型技术",   "CLIP · 视觉连接器 · GPT-4V vs Gemini · 预训练数据"),
        ("06", "原生多模态大模型",   "Flamingo · GPT-4o · Gemini · IDEFICS · 具身智能 · GUI Agent"),
        ("07", "前沿热点与未来方向", "推理Scaling · 视频生成 · 世界模型 · 人形机器人 · AI Safety"),
        ("08", "企业实践建议",       "落地五阶段路径 · 场景选型 · 核心架构 · 技术栈"),
    ]
    for i, (num, title, desc) in enumerate(sections):
        row = i // 2
        col = i % 2
        lx  = Inches(0.4 + col * 6.4)
        ty  = Inches(1.25 + row * 1.45)
        add_rect(slide, lx, ty + Inches(0.05), Inches(0.52), Inches(0.52), BLUE)
        add_textbox(slide, lx, ty + Inches(0.05), Inches(0.52), Inches(0.52),
                    num, font_size=17, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, lx + Inches(0.62), ty, Inches(5.6), Inches(0.4),
                    title, font_size=15, bold=True, color=NAVY)
        add_textbox(slide, lx + Inches(0.62), ty + Inches(0.42), Inches(5.6), Inches(0.4),
                    desc, font_size=10, color=MID_GRAY)
    return slide

# ─── 总结页 ───────────────────────────────────────────────────────────────────

def summary_slide(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    add_rect(slide, 0, 0, W, H, NAVY)
    add_rect(slide, 0, Inches(4.6), W, Inches(0.06), ORANGE)
    add_textbox(slide, Inches(0.8), Inches(1.1), Inches(11.5), Inches(0.9),
                "总结：LLM 技术的六大关键趋势", font_size=28, bold=True,
                color=WHITE, align=PP_ALIGN.LEFT)
    trends = [
        "① Scaling 已触及数据墙 — 合成数据 + 推理时计算扩展是新的 Scaling 方向",
        "② 开源正在追赶闭源 — DeepSeek-R1 / Qwen-2.5 在关键任务上已持平 GPT-4",
        "③ 原生多模态成主流 — GPT-4o / Gemini 代表端到端多模态方向",
        "④ 推理能力成为新战场 — o1 / o3 / R1 将「思考过程」变为可计算资源",
        "⑤ Agent 是落地关键 — RAG + Tool Use + Multi-Agent 组合是主流架构",
        "⑥ 企业落地从 API 向私有化演进 — 数据安全 + 领域微调是核心竞争力",
    ]
    for i, t in enumerate(trends):
        add_textbox(slide, Inches(0.8), Inches(2.1 + i * 0.62), Inches(11.5), Inches(0.58),
                    t, font_size=14, color=LIGHT_BLUE)
    add_textbox(slide, Inches(0.8), Inches(5.9), Inches(11.5), Inches(0.5),
                "掌握趋势，持续学习，大模型时代机遇与挑战并存。",
                font_size=14, bold=True, color=ORANGE)
    std_cite(slide, "Hinton | 2026年4月 | LLM技术培训")
    return slide

# ─── 核查工具：打印页面清单 ───────────────────────────────────────────────────

def list_slides(prs):
    for i, slide in enumerate(prs.slides):
        texts = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                t = shape.text_frame.text[:40].replace('\n', ' ')
                if t.strip():
                    texts.append(t)
        print(f"  Slide {i+1}: {texts[0] if texts else '(no text)'}")
