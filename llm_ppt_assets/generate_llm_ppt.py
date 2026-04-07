#!/usr/bin/env python3
"""
LLM Training PPT Generator
Professional academic style with original paper figures
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import os
from PIL import Image

# ─── Color Palette (Academic Professional) ───────────────────────────────────
NAVY       = RGBColor(0x1A, 0x35, 0x6E)   # Deep navy header
BLUE       = RGBColor(0x1E, 0x5A, 0x9E)   # Medium blue accent  
LIGHT_BLUE = RGBColor(0xD6, 0xE4, 0xF0)   # Light blue tint
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
DARK_GRAY  = RGBColor(0x1F, 0x29, 0x37)   # Near black for body
MID_GRAY   = RGBColor(0x4A, 0x4A, 0x4A)   # Secondary text
LIGHT_GRAY = RGBColor(0xF5, 0xF5, 0xF5)   # Background of content slides
ORANGE     = RGBColor(0xE0, 0x7A, 0x21)   # Highlight accent
GREEN      = RGBColor(0x21, 0x8A, 0x5C)   # Success/model accent

# ─── Slide Dimensions (16:9) ──────────────────────────────────────────────────
W = Inches(13.33)
H = Inches(7.5)

# ─── Paths ───────────────────────────────────────────────────────────────────
ASSETS = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/figures/extracted"
OUT = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/LLM培训_PPT_v1.0.pptx"

# ─── Helpers ─────────────────────────────────────────────────────────────────

def new_prs():
    prs = Presentation()
    prs.slide_width  = W
    prs.slide_height = H
    return prs


def add_slide(prs, layout_idx=6):
    layout = prs.slide_layouts[layout_idx]
    return prs.slides.add_slide(layout)


def clear_placeholders(slide):
    """Remove default placeholder content."""
    for ph in slide.placeholders:
        sp = ph._element
        sp.getparent().remove(sp)


def add_rect(slide, left, top, width, height, fill_color, line_color=None, line_width=None):
    from pptx.util import Pt
    from pptx.dml.color import RGBColor
    shape = slide.shapes.add_shape(
        1,  # MSO_SHAPE_TYPE.RECTANGLE
        left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
        if line_width:
            shape.line.width = line_width
    else:
        shape.line.fill.background()
    return shape


def add_textbox(slide, left, top, width, height, text, font_size=14,
                bold=False, color=DARK_GRAY, align=PP_ALIGN.LEFT,
                word_wrap=True, font_name="Microsoft YaHei"):
    from pptx.util import Pt
    txb = slide.shapes.add_textbox(left, top, width, height)
    tf = txb.text_frame
    tf.word_wrap = word_wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font_name
    return txb


def add_image(slide, img_path, left, top, width=None, height=None):
    if width and height:
        slide.shapes.add_picture(img_path, left, top, width, height)
    elif width:
        slide.shapes.add_picture(img_path, left, top, width=width)
    elif height:
        slide.shapes.add_picture(img_path, left, top, height=height)
    else:
        slide.shapes.add_picture(img_path, left, top)


def section_header_bar(slide, title, subtitle=None):
    """Dark navy header bar at top of slide."""
    bar = add_rect(slide, Inches(0), Inches(0), W, Inches(1.1), NAVY)
    add_textbox(slide, Inches(0.4), Inches(0.15), Inches(12), Inches(0.7),
                title, font_size=28, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
    if subtitle:
        add_textbox(slide, Inches(0.4), Inches(0.72), Inches(12), Inches(0.35),
                    subtitle, font_size=14, bold=False, color=LIGHT_BLUE, align=PP_ALIGN.LEFT)


def content_bg(slide):
    """Light gray content background."""
    add_rect(slide, Inches(0), Inches(1.1), W, H - Inches(1.1), LIGHT_GRAY)


def figure_caption(slide, text, left, top, width):
    """Add a figure caption in small italic text."""
    add_textbox(slide, left, top, width, Inches(0.3),
                text, font_size=10, bold=False, color=MID_GRAY, align=PP_ALIGN.CENTER)


def bullet_item(slide, left, top, width, items, font_size=14, line_spacing=1.5):
    """Add bullet items in a text frame."""
    from pptx.util import Pt
    from pptx.oxml.ns import qn
    from lxml import etree
    txb = slide.shapes.add_textbox(left, top, width, Inches(5))
    tf = txb.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.space_before = Pt(4)
        run = p.add_run()
        run.text = ("• " if isinstance(item, str) else item[0])
        run.font.size = Pt(font_size)
        run.font.color.rgb = DARK_GRAY
        run.font.name = "Microsoft YaHei"
        if isinstance(item, tuple) and len(item) > 1:
            if item[1]:  # bold
                run.font.bold = True
                run.font.color.rgb = NAVY
        if isinstance(item, str):
            rest_run = p.add_run()
            rest_run.text = item
            rest_run.font.size = Pt(font_size)
            rest_run.font.color.rgb = DARK_GRAY
            rest_run.font.name = "Microsoft YaHei"
        elif isinstance(item, tuple):
            rest_run = p.add_run()
            rest_run.text = item[0][1:] if item[0].startswith('•') else item[1]
            rest_run.font.size = Pt(font_size)
            rest_run.font.color.rgb = DARK_GRAY
            rest_run.font.name = "Microsoft YaHei"
    return txb


# ─── SLIDE BUILDERS ──────────────────────────────────────────────────────────

def slide_cover(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)

    # Full dark background
    add_rect(slide, 0, 0, W, H, NAVY)

    # Accent stripe
    add_rect(slide, 0, Inches(4.8), W, Inches(0.08), ORANGE)

    # Title
    add_textbox(slide, Inches(0.8), Inches(1.8), Inches(11.5), Inches(1.2),
                "大语言模型（LLM）技术培训", font_size=42, bold=True,
                color=WHITE, align=PP_ALIGN.CENTER)

    # Subtitle
    add_textbox(slide, Inches(0.8), Inches(3.0), Inches(11.5), Inches(0.8),
                "发展历史 · 前沿技术 · 原生多模态", font_size=22, bold=False,
                color=LIGHT_BLUE, align=PP_ALIGN.CENTER)

    # Meta info
    add_textbox(slide, Inches(0.8), Inches(5.0), Inches(11.5), Inches(0.6),
                "2026年4月  |  Hinton 整理", font_size=16, bold=False,
                color=RGBColor(0xAA, 0xBB, 0xDD), align=PP_ALIGN.CENTER)

    # Decorative: small labels at bottom
    add_textbox(slide, Inches(0.5), Inches(6.5), Inches(3), Inches(0.4),
                "内容覆盖：2018—2026年前沿技术", font_size=11, color=MID_GRAY)


def slide_toc(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "目录 Contents", "本次培训内容概览")
    content_bg(slide)

    sections = [
        ("01", "大模型发展历史", "统计语言模型 → Transformer → BERT → GPT → ChatGPT → 开源浪潮"),
        ("02", "预训练技术", "Scaling Laws · 注意力机制演进 · MoE · 状态空间模型"),
        ("03", "后训练与对齐", "RLHF · DPO · GRPO · 思维链 · 推理时计算扩展"),
        ("04", "前沿 LLM 技术方向", "长上下文 · 高效推理 · RAG · Tool Use · Agent · 开源生态"),
        ("05", "多模态大模型", "CLIP · 视觉-语言连接器 · 主要多模态模型"),
        ("06", "原生多模态大模型", "Flamingo · GPT-4o · Gemini · 具身智能"),
        ("07", "前沿热点与未来", "推理Scaling · 视频生成 · 世界模型 · 人形机器人"),
        ("08", "企业实践建议", "落地路径 · 技术选型 · 架构设计 · 推荐技术栈"),
    ]

    for i, (num, title, desc) in enumerate(sections):
        row = i // 2
        col = i % 2
        left = Inches(0.5 + col * 6.4)
        top  = Inches(1.35 + row * 1.45)

        # Number box
        add_rect(slide, left, top + Inches(0.05), Inches(0.55), Inches(0.55), BLUE)
        add_textbox(slide, left, top + Inches(0.05), Inches(0.55), Inches(0.55),
                    num, font_size=18, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

        # Title + desc
        add_textbox(slide, left + Inches(0.65), top, Inches(5.5), Inches(0.45),
                    title, font_size=16, bold=True, color=NAVY)
        add_textbox(slide, left + Inches(0.65), top + Inches(0.45), Inches(5.5), Inches(0.45),
                    desc, font_size=11, bold=False, color=MID_GRAY)


# ─── SECTION DIVIDER ──────────────────────────────────────────────────────────

def slide_section(prs, num, title, subtitle=""):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    add_rect(slide, 0, 0, W, H, NAVY)
    add_rect(slide, 0, Inches(3.5), W, Inches(0.06), ORANGE)

    add_textbox(slide, Inches(0.8), Inches(2.0), Inches(11.5), Inches(0.9),
                f"PART {num:02d}", font_size=18, bold=True,
                color=ORANGE, align=PP_ALIGN.LEFT)
    add_textbox(slide, Inches(0.8), Inches(2.7), Inches(11.5), Inches(1.2),
                title, font_size=40, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
    if subtitle:
        add_textbox(slide, Inches(0.8), Inches(3.8), Inches(11.5), Inches(0.6),
                    subtitle, font_size=18, bold=False, color=LIGHT_BLUE, align=PP_ALIGN.LEFT)


# ─── CONTENT SLIDES ───────────────────────────────────────────────────────────

def slide_history_evolution(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "1.1  语言模型演进脉络", "从统计方法到 Transformer 的范式革命")
    content_bg(slide)

    # Timeline
    milestones = [
        ("1990s", "n-gram 语言模型", "基于词序列统计共现\n数据稀疏严重，n≤3", LIGHT_GRAY),
        ("2003", "NNLM\n神经网络语言模型", "Bengio, 首次将深度学习\n引入语言建模", LIGHT_GRAY),
        ("2013", "Word2Vec", "Mikolov, CBOW/Skip-gram\n大规模词向量学习", LIGHT_GRAY),
        ("2014-17", "RNN/LSTM\nSeq2Seq", "序列建模 + 注意力机制\n机器翻译突破", LIGHT_GRAY),
        ("2017", "★ Transformer", "Vaswani et al., Google\nAttention Is All You Need", BLUE),
        ("2018+", "预训练时代", "BERT/GPT/ELMo\n预训练 + 微调范式", LIGHT_BLUE),
    ]

    # Draw timeline bar
    bar_top = Inches(4.4)
    add_rect(slide, Inches(0.5), bar_top, Inches(12.3), Inches(0.06), BLUE)

    for i, (year, title, desc, color) in enumerate(milestones):
        x = Inches(0.4 + i * 2.1)
        # Dot
        dot = slide.shapes.add_shape(9, x + Inches(0.85), bar_top - Inches(0.08), Inches(0.22), Inches(0.22))
        dot.fill.solid()
        dot.fill.fore_color.rgb = color if color != LIGHT_GRAY else BLUE
        dot.line.fill.background()

        # Card
        card_top = bar_top + Inches(0.3)
        add_rect(slide, x, card_top, Inches(2.0), Inches(2.5), WHITE,
                 line_color=LIGHT_BLUE, line_width=Pt(0.5))

        add_textbox(slide, x + Inches(0.08), card_top + Inches(0.08), Inches(1.8), Inches(0.35),
                    year, font_size=11, bold=True, color=BLUE)
        add_textbox(slide, x + Inches(0.08), card_top + Inches(0.4), Inches(1.8), Inches(0.55),
                    title, font_size=12, bold=True, color=NAVY)
        add_textbox(slide, x + Inches(0.08), card_top + Inches(1.0), Inches(1.8), Inches(1.3),
                    desc, font_size=10, color=MID_GRAY)


def slide_bert(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "1.2  BERT：预训练 + 微调范式确立", "Devlin et al., Google, 2018 — arXiv:1810.04805")
    content_bg(slide)

    # Figure from paper (BERT Figure 1)
    fig_path = f"{ASSETS}/bert_fig1_pretrain_finetune.png"
    if os.path.exists(fig_path):
        # Place on left
        img = Image.open(fig_path)
        w, h = img.size
        ratio = h/w
        target_w = Inches(6.5)
        target_h = target_w * ratio
        if target_h > Inches(4.8):
            target_h = Inches(4.8)
            target_w = target_h / ratio
        add_image(slide, fig_path, Inches(0.3), Inches(1.3), width=target_w, height=target_h)
        figure_caption(slide, "图：BERT Figure 1 — 预训练与微调流程示意",
                      Inches(0.3), Inches(1.3) + target_h + Inches(0.05), target_w)

    # Right side: key points
    right = Inches(6.9)
    points = [
        ("• 核心创新：掩码语言模型（MLM）", True),
        "  随机遮盖15%输入词，双向融合上下文",
        ("• 下一句预测（NSP）任务", True),
        "  增强句子级语义关系理解",
        ("• 预训练-微调范式", True),
        "  大规模无标注文料预训练 + 下游任务微调",
        ("• GLUE 基准刷新11项任务记录", True),
        "  开启 NLP 领域的预训练时代",
    ]
    bullet_item(slide, right, Inches(1.35), Inches(5.8), points, font_size=13)


def slide_gpt_icl(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "1.3  GPT-3：In-Context Learning", "Brown et al., OpenAI, 2020 — arXiv:2005.14165 · 1750亿参数")
    content_bg(slide)

    # GPT-3 few-shot figure
    fig_path = f"{ASSETS}/gpt3_fig_fewshot.png"
    if os.path.exists(fig_path):
        img = Image.open(fig_path)
        w, h = img.size
        ratio = h/w
        target_w = Inches(6.0)
        target_h = target_w * ratio
        if target_h > Inches(4.5):
            target_h = Inches(4.5)
            target_w = target_h / ratio
        add_image(slide, fig_path, Inches(0.3), Inches(1.3), width=target_w, height=target_h)
        figure_caption(slide, "图：GPT-3 Figure 2.1 — Zero-shot / One-shot / Few-shot 对比",
                      Inches(0.3), Inches(1.3) + target_h + Inches(0.05), target_w)

    right = Inches(6.5)
    points = [
        ("• In-Context Learning（ICL，上下文学习）", True),
        "  给定少量示例（Demonstration），不更新参数即可完成任务",
        ("• 1750亿参数，训练300B tokens", True),
        "  首次证明【规模】可以带来涌现能力",
        ("• 划时代意义：打破大模型必须微调的认知", True),
        "  模型可在推理时通过Prompt灵活适应新任务",
        ("• GPT 系列技术路线的起点", True),
        "  GPT-3 → ChatGPT → GPT-4 → GPT-4o → o1",
    ]
    bullet_item(slide, right, Inches(1.35), Inches(6.2), points, font_size=13)


def slide_rlhf(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "1.4  InstructGPT：RLHF 三步对齐", "Ouyang et al., OpenAI, 2022 — arXiv:2203.02155")
    content_bg(slide)

    # InstructGPT Figure 2
    fig_path = f"{ASSETS}/instructgpt_fig_rlhf.png"
    if os.path.exists(fig_path):
        img = Image.open(fig_path)
        w, h = img.size
        ratio = h/w
        target_w = Inches(6.2)
        target_h = target_w * ratio
        if target_h > Inches(5.0):
            target_h = Inches(5.0)
            target_w = target_h / ratio
        add_image(slide, fig_path, Inches(0.3), Inches(1.25), width=target_w, height=target_h)
        figure_caption(slide, "图：InstructGPT Figure 2 — RLHF 三步流程（SFT → RM → PPO）",
                      Inches(0.3), Inches(1.25) + target_h + Inches(0.05), target_w)

    right = Inches(6.6)
    points = [
        ("• Step 1：监督微调（SFT）", True),
        "  人工标注高质量问答对，微调GPT-3",
        ("• Step 2：奖励模型（RM）训练", True),
        "  学习预测「哪个回答更好」（排序任务）",
        ("• Step 3：PPO 强化学习优化", True),
        "  最大化reward同时保持不过度偏离SFT",
        ("• 1.3B InstructGPT > 175B GPT-3", True),
        "  参数效率提升100倍，对齐质量是关键",
        ("• ChatGPT 的技术基础", True),
        "  RLHF = 让模型「学会怎么说才正确」", 
    ]
    bullet_item(slide, right, Inches(1.35), Inches(6.0), points, font_size=12.5)


def slide_landscape(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "1.5  LLM 竞争格局（2020—2026）", "模型规模、开源生态与国产崛起")
    content_bg(slide)

    # Model comparison table (as boxes)
    models = [
        ("GPT-3 (2020)", "OpenAI", "175B", "ICL，1750亿参数", "闭源"),
        ("PaLM (2022)", "Google", "5400B", "Pathway系统，Scaling验证", "闭源"),
        ("Chinchilla (2022)", "DeepMind", "70B", "推翻GPT-3 Scaling规律", "闭源"),
        ("GPT-4 (2023)", "OpenAI", "未公开~1T", "多模态，复杂推理", "闭源"),
        ("LLaMA (2023)", "Meta", "7B-65B", "开源先驱，催生羊驼家族", "开源"),
        ("Claude 3 (2024)", "Anthropic", "未公开", "推理能力突出", "闭源"),
        ("DeepSeek-V3 (2024)", "深度求索", "236B", "MLA+MoE，极致性价比", "开源"),
        ("Qwen-2.5 (2025)", "阿里", "0.5B-72B", "中文领先，全尺寸覆盖", "开源"),
        ("LLaMA 4 (2025)", "Meta", "MoE架构", "稀疏激活，新一代架构", "开源"),
        ("o1 / o3 (2024-25)", "OpenAI", "未公开", "推理时计算扩展，AGI级推理", "闭源"),
    ]

    # Table header
    cols = [Inches(0.3), Inches(2.3), Inches(2.9), Inches(3.8), Inches(4.5)]
    widths = [Inches(2.0), Inches(1.8), Inches(0.8), Inches(3.0), Inches(1.2)]
    headers = ["模型", "机构", "规模", "核心特点", "性质"]
    hdr_top = Inches(1.3)
    add_rect(slide, Inches(0), hdr_top, W, Inches(0.4), BLUE)
    x = Inches(0.3)
    for hdr, w in zip(headers, widths):
        add_textbox(slide, x, hdr_top + Inches(0.05), w, Inches(0.35),
                    hdr, font_size=12, bold=True, color=WHITE)
        x += w

    for i, (name, org, size, feat, kind) in enumerate(models):
        row_top = Inches(1.75 + i * 0.48)
        bg = WHITE if i % 2 == 0 else LIGHT_GRAY
        add_rect(slide, Inches(0), row_top, W, Inches(0.47), bg)
        x = Inches(0.3)
        vals = [name, org, size, feat, kind]
        for val, w in zip(vals, widths):
            col = ORANGE if val in ["开源"] else (GREEN if "闭源" in val else DARK_GRAY)
            add_textbox(slide, x, row_top + Inches(0.07), w, Inches(0.35),
                        val, font_size=11, color=NAVY if "GPT" in val or "LLaMA" in val or "DeepSeek" in val or "Qwen" in val else DARK_GRAY)
            x += w


def slide_scaling(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "2.1  Scaling Laws：扩展定律", "Kaplan et al. (2020) vs Chinchilla (Hoffmann et al., 2022)")
    content_bg(slide)

    fig_path = f"{ASSETS}/scaling_laws_loss.png"
    if os.path.exists(fig_path):
        img = Image.open(fig_path)
        w, h = img.size
        ratio = h/w
        target_w = Inches(5.8)
        target_h = target_w * ratio
        if target_h > Inches(4.8):
            target_h = Inches(4.8)
            target_w = target_h / ratio
        add_image(slide, fig_path, Inches(0.3), Inches(1.3), width=target_w, height=target_h)
        figure_caption(slide, "图：Scaling Laws — Loss vs Compute / Model Size / Data Size",
                      Inches(0.3), Inches(1.3) + target_h + Inches(0.05), target_w)

    right = Inches(6.2)
    add_textbox(slide, right, Inches(1.35), Inches(6.5), Inches(0.4),
                "Kaplan Scaling (2020)", font_size=15, bold=True, color=NAVY)
    points1 = [
        "• Transformer性能随N、D、C的幂律增长",
        "• 性能对模型大小比数据大小更敏感",
        "• Large Batch + Small Model 效率不如逆",
    ]
    bullet_item(slide, right, Inches(1.8), Inches(6.3), points1, font_size=12)

    add_textbox(slide, right, Inches(3.3), Inches(6.5), Inches(0.4),
                "Chinchilla Scaling (2022) ⭐ 重要修正", font_size=15, bold=True, color=BLUE)
    points2 = [
        "• 同等计算预算下，参数N ∝ 数据D 应等比扩展",
        "• GPT-3（175B）仅训练300B tokens → 训练不足",
        "• 正确 Scaling：每10x计算 → 参数量×1.47x",
        "  + 训练tokens×1.47x",
    ]
    bullet_item(slide, right, Inches(3.75), Inches(6.3), points2, font_size=12)

    add_textbox(slide, right, Inches(5.7), Inches(6.5), Inches(0.4),
                "2024-2025 新挑战：数据墙 · 合成数据 · 推理时Scaling",
                font_size=12, bold=True, color=ORANGE)


def slide_attention_evolution(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "2.2  注意力机制演进", "MHA → MQA → GQA → MLA → FlashAttention")
    content_bg(slide)

    archs = [
        ("MHA\nMulti-Head", "标准多头注意力\n每个头独立Q/K/V", "参数量大\n推理KV Cache重", BLUE),
        ("MQA\nMulti-Query", "所有头共享K/V\n仅Q独立", "KV Cache大幅减小\nGoogle PaLM采用", BLUE),
        ("GQA\nGrouped-Query", "分组共享K/V\nMQA与MHA之间", "平衡效果与效率\n★ LLaMA 2/3全系列采用", NAVY),
        ("MLA\nMulti-Head Latent", "低秩压缩K/V\nDeepSeek-V2创新", "KV Cache压缩至1/10\n推理效率大幅提升", ORANGE),
        ("FlashAttention", "IO-aware分块计算\nDAO et al., 2022", "2-4x加速\nO(N)显存降低", GREEN),
    ]

    card_w = Inches(2.3)
    gap = Inches(0.2)
    start_x = Inches(0.3)

    for i, (name, pro, con, color) in enumerate(archs):
        x = start_x + i * (card_w + gap)
        # Card background
        add_rect(slide, x, Inches(1.35), card_w, Inches(4.5), WHITE,
                 line_color=color, line_width=Pt(1.5))
        # Color header
        add_rect(slide, x, Inches(1.35), card_w, Inches(0.65), color)
        add_textbox(slide, x + Inches(0.1), Inches(1.4), card_w - Inches(0.2), Inches(0.6),
                    name, font_size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

        add_textbox(slide, x + Inches(0.1), Inches(2.1), card_w - Inches(0.2), Inches(1.5),
                    pro, font_size=11, color=DARK_GRAY)
        add_textbox(slide, x + Inches(0.1), Inches(3.7), card_w - Inches(0.2), Inches(1.0),
                    f"局限：{con}", font_size=10, color=MID_GRAY)


def slide_moe(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "2.3  混合专家架构 MoE", "Sparse Activation：每个Token仅激活部分专家")
    content_bg(slide)

    # MoE schematic (text-based diagram)
    # Draw simplified MoE diagram using shapes
    # Router box
    add_rect(slide, Inches(0.4), Inches(2.8), Inches(2.0), Inches(1.2), BLUE)
    add_textbox(slide, Inches(0.4), Inches(2.85), Inches(2.0), Inches(0.4),
                "Router", font_size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_textbox(slide, Inches(0.4), Inches(3.2), Inches(2.0), Inches(0.7),
                "Top-K(Softmax(W·x))\n选择K个专家", font_size=10, color=LIGHT_BLUE, align=PP_ALIGN.CENTER)

    # Expert blocks
    colors_expert = [ORANGE, GREEN, BLUE, RGBColor(0x9B, 0x59, 0xB6)]
    for i in range(4):
        ex = Inches(3.0 + i * 1.5)
        ey = Inches(2.4)
        add_rect(slide, ex, ey, Inches(1.3), Inches(2.0), colors_expert[i])
        add_textbox(slide, ex, ey + Inches(0.7), Inches(1.3), Inches(0.5),
                    f"Expert {i+1}", font_size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, ex, ey + Inches(1.2), Inches(1.3), Inches(0.7),
                    "FFN\n(全连接层)", font_size=9, color=WHITE, align=PP_ALIGN.CENTER)

    # Arrows from router to experts (simplified as lines)
    for i in range(4):
        add_textbox(slide, Inches(2.45 + i * 1.5), Inches(3.35), Inches(0.55), Inches(0.3),
                    "→", font_size=18, bold=True, color=colors_expert[i], align=PP_ALIGN.CENTER)

    # Output
    add_rect(slide, Inches(9.2), Inches(2.7), Inches(2.5), Inches(1.4), NAVY)
    add_textbox(slide, Inches(9.2), Inches(2.85), Inches(2.5), Inches(0.4),
                "Σᵢ Gateᵢ·Expertᵢ", font_size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_textbox(slide, Inches(9.2), Inches(3.25), Inches(2.5), Inches(0.7),
                "加权求和输出\n（稀疏激活）", font_size=10, color=LIGHT_BLUE, align=PP_ALIGN.CENTER)

    # Model table
    moe_models = [
        ("Switch Transformer", "Google", "1.6T总 / ~12B活跃", "2048专家, Top-1"),
        ("Mixtral 8x7B", "Mistral", "46.7B总 / 12.9B活跃", "8专家, Top-2, 开源"),
        ("DeepSeek-V2", "深度求索", "236B总 / 21B活跃", "8专家, Top-2, MLA创新"),
        ("Qwen-2.5-MoE", "阿里", "~200B总 / ~20B活跃", "极致推理性价比"),
    ]
    cols = [Inches(0.3), Inches(2.5), Inches(4.8), Inches(6.5)]
    ws  = [Inches(2.2), Inches(1.6), Inches(2.0), Inches(3.5)]
    hdrs = ["模型", "机构", "参数量", "架构特点"]
    add_rect(slide, Inches(0), Inches(4.9), W, Inches(0.38), BLUE)
    x = Inches(0.3)
    for h, w in zip(hdrs, ws):
        add_textbox(slide, x, Inches(4.92), w, Inches(0.35), h, font_size=12, bold=True, color=WHITE)
        x += w
    for i, row in enumerate(moe_models):
        rt = Inches(5.32 + i * 0.45)
        bg = WHITE if i % 2 == 0 else LIGHT_GRAY
        add_rect(slide, Inches(0), rt, W, Inches(0.44), bg)
        x = Inches(0.3)
        for val, w in zip(row, ws):
            add_textbox(slide, x, rt + Inches(0.07), w, Inches(0.35), val,
                       font_size=11, color=NAVY)
            x += w


def slide_mamba(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "2.4  状态空间模型：Mamba", "Gu & Tri Dao, 2023 — 选择性SSM，O(N) 线性复杂度")
    content_bg(slide)

    fig_path = f"{ASSETS}/mamba_fig_selective_ssm.png"
    if os.path.exists(fig_path):
        img = Image.open(fig_path)
        w, h = img.size
        ratio = h/w
        target_w = Inches(6.0)
        target_h = target_w * ratio
        if target_h > Inches(4.5):
            target_h = Inches(4.5)
            target_w = target_h / ratio
        add_image(slide, fig_path, Inches(0.3), Inches(1.3), width=target_w, height=target_h)
        figure_caption(slide, "图：Mamba — 选择性状态空间机制与硬件感知算法（FlashLoop）",
                      Inches(0.3), Inches(1.3) + target_h + Inches(0.05), target_w)

    right = Inches(6.5)
    points = [
        ("• 核心创新：选择性状态空间机制", True),
        "  输入依赖的动态路由，选择性传递信息",
        ("• 硬件感知算法（FlashLoop）", True),
        "  GPU HBM↔SRAM 高效数据传递",
        ("• vs Transformer：O(N) vs O(N²)", True),
        "  长序列上计算和显存优势显著",
        ("• SSM vs Transformer 对比", True),
        "  SSM：局部建模强，Transformer：全局建模强",
        ("• 混合架构是当前趋势", True),
        "  Jamba（Mamba+Transformer）= 两者优势结合",
    ]
    bullet_item(slide, right, Inches(1.35), Inches(6.3), points, font_size=12.5)


def slide_posttraining_overview(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "3  后训练：对齐与推理能力激发", "让模型「学会怎么说才正确、怎么推理才有效」")
    content_bg(slide)

    # Flow: SFT → Alignment Methods → Reasoning
    steps = [
        ("SFT\n监督微调", "在高质量标注数据上\n微调预训练模型\n建立基础指令遵循", BLUE),
        ("RLHF\n人类反馈强化学习", "PPO算法\nKL散度约束\n reward hacking问题", NAVY),
        ("DPO / GRPO\n直接偏好优化", "DPO：对比学习式优化\nGRPO：群体相对排序\nDeepSeek-R1核心", ORANGE),
        ("CoT / o1\n推理能力激发", "Chain-of-Thought\nTest-time Compute\n扩展推理计算", GREEN),
    ]

    card_w = Inches(2.85)
    gap = Inches(0.25)
    for i, (title, desc, color) in enumerate(steps):
        x = Inches(0.35 + i * (card_w + gap))
        add_rect(slide, x, Inches(1.5), card_w, Inches(4.2), WHITE,
                 line_color=color, line_width=Pt(1.5))
        add_rect(slide, x, Inches(1.5), card_w, Inches(0.8), color)
        add_textbox(slide, x, Inches(1.55), card_w, Inches(0.7),
                    title, font_size=15, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, x + Inches(0.15), Inches(2.4), card_w - Inches(0.3), Inches(3.0),
                    desc, font_size=12, color=DARK_GRAY)

        # Arrow
        if i < 3:
            add_textbox(slide, x + card_w, Inches(3.4), gap, Inches(0.4),
                        "→", font_size=20, bold=True, color=color, align=PP_ALIGN.CENTER)

    add_textbox(slide, Inches(0.35), Inches(5.9), Inches(12.5), Inches(0.5),
                "预训练决定模型「能说什么」—— 后训练决定模型「说得对不对、有没有用、合不合规」",
                font_size=13, bold=True, color=NAVY, align=PP_ALIGN.CENTER)


def slide_dpo_grpo(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "3.2  DPO 与 GRPO：高效对齐方法", "Direct Preference Optimization / Group Relative Policy Optimization")
    content_bg(slide)

    # Two column layout
    # Left: DPO
    add_rect(slide, Inches(0.3), Inches(1.35), Inches(5.9), Inches(5.5), WHITE,
             line_color=BLUE, line_width=Pt(1))
    add_rect(slide, Inches(0.3), Inches(1.35), Inches(5.9), Inches(0.55), BLUE)
    add_textbox(slide, Inches(0.3), Inches(1.38), Inches(5.9), Inches(0.5),
                "DPO — Direct Preference Optimization (2023.11)", font_size=13, bold=True, color=WHITE)
    dpo_points = [
        "• 将 RL 问题转化为对比学习",
        "• 无需单独训练奖励模型（RM）",
        "• 损失函数 = Bradley-Terry 模型变体",
        "• 训练更稳定，pipeline 更简单",
        "• 代表工作：Llama 2, Zephyr",
        "",
        "局限：",
        "• 复杂推理任务上易过度拟合偏好",
        "• 不适合需要探索的复杂任务",
    ]
    bullet_item(slide, Inches(0.5), Inches(2.0), Inches(5.5), dpo_points, font_size=12)

    # Right: GRPO
    add_rect(slide, Inches(6.6), Inches(1.35), Inches(5.9), Inches(5.5), WHITE,
             line_color=ORANGE, line_width=Pt(1))
    add_rect(slide, Inches(6.6), Inches(1.35), Inches(5.9), Inches(0.55), ORANGE)
    add_textbox(slide, Inches(6.6), Inches(1.38), Inches(5.9), Inches(0.5),
                "GRPO — Group Relative Policy Optimization (DeepSeek-R1)", font_size=13, bold=True, color=WHITE)
    grpo_points = [
        "• DeepSeek 在 R1 训练中提出",
        "• 无需 critic network（价值网络）",
        "• Group 内相对排序替代绝对价值估计",
        "• 比 PPO 节省约 50% 显存和计算量",
        "",
        "GRPO Loss：",
        "  E[log π_θ(a|y) · R(a,y)]",
        "  其中 R(a,y) = 相对奖励（group-normalized）",
        "• R1-Zero：纯 RL，无需 SFT，涌现推理能力",
    ]
    bullet_item(slide, Inches(6.8), Inches(2.0), Inches(5.5), grpo_points, font_size=12)


def slide_o1_deepseekr1(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "3.3  推理能力突破：o1 / o3 与 DeepSeek-R1", "Test-Time Compute Scaling：推理时计算扩展")
    content_bg(slide)

    # o1 column
    add_rect(slide, Inches(0.3), Inches(1.35), Inches(5.9), Inches(5.5), WHITE,
             line_color=BLUE, line_width=Pt(1))
    add_rect(slide, Inches(0.3), Inches(1.35), Inches(5.9), Inches(0.55), BLUE)
    add_textbox(slide, Inches(0.3), Inches(1.38), Inches(5.9), Inches(0.5),
                "OpenAI o1 / o3（2024.9 — 2025）", font_size=13, bold=True, color=WHITE)
    o1_points = [
        "★ 核心思想：推理阶段动态分配更多计算",
        "  用更长思维链换取更好答案质量",
        "",
        "o1（2024.9）关键技术：",
        "• 长思维链（数百~数千步推理过程）",
        "• Process Reward Model（PRM）奖励每步质量",
        "• 推理时强化学习（类似 PPO 目标）",
        "",
        "o3（2025-2026）突破：",
        "• ARC-AGI：87.5%（接近人类水平）",
        "• FrontierMath：2% → 25.2%",
        "• Extended Thinking Budget（可配置推理预算）",
    ]
    bullet_item(slide, Inches(0.5), Inches(2.0), Inches(5.5), o1_points, font_size=12)

    # R1 column
    add_rect(slide, Inches(6.6), Inches(1.35), Inches(5.9), Inches(5.5), WHITE,
             line_color=ORANGE, line_width=Pt(1))
    add_rect(slide, Inches(6.6), Inches(1.35), Inches(5.9), Inches(0.55), ORANGE)
    add_textbox(slide, Inches(6.6), Inches(1.38), Inches(5.9), Inches(0.5),
                "DeepSeek-R1（2025.1，开源）", font_size=13, bold=True, color=WHITE)
    r1_points = [
        "★ o1 的开源对标产品：",
        "  完全开源（权重+训练代码+数据）",
        "",
        "• R1-Zero：纯 RL，不经过 SFT",
        "  证明「纯 RL」也能涌现推理能力",
        "• R1：SFT + GRPO，效果更稳定",
        "• 在 AIME 2024 数学：79.8%",
        "• LiveCodeBench：代码能力与 o1 持平",
        "",
        "意义：",
        "• 推理模型「开源平权」",
        "• 中小团队也能用顶级推理模型",
    ]
    bullet_item(slide, Inches(6.8), Inches(2.0), Inches(5.5), r1_points, font_size=12)


def slide_rag(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "4.3  RAG：检索增强生成", "Retrieval-Augmented Generation — 解决知识更新与幻觉问题")
    content_bg(slide)

    # RAG pipeline diagram (text-based)
    pipeline_items = [
        ("用户查询", "Query 改写/扩展\n(HyDE, Multi-Query)", BLUE),
        ("检索引擎", "向量数据库\nMilvus / Pinecone / Qdrant\n+ BM25 混合检索", NAVY),
        ("Reranker", "Cross-Encoder\n重排 Top-K 结果\n提升精度", BLUE),
        ("LLM 生成", "融合上下文\n+ 引用来源\n生成最终回答", GREEN),
    ]
    box_w = Inches(2.6)
    for i, (title, content, color) in enumerate(pipeline_items):
        x = Inches(0.5 + i * (box_w + Inches(0.35)))
        add_rect(slide, x, Inches(1.5), box_w, Inches(2.2), WHITE,
                 line_color=color, line_width=Pt(1.5))
        add_rect(slide, x, Inches(1.5), box_w, Inches(0.5), color)
        add_textbox(slide, x, Inches(1.52), box_w, Inches(0.45),
                    title, font_size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, x + Inches(0.1), Inches(2.05), box_w - Inches(0.2), Inches(1.5),
                    content, font_size=11, color=DARK_GRAY, align=PP_ALIGN.CENTER)
        if i < 3:
            add_textbox(slide, x + box_w + Inches(0.02), Inches(2.4), Inches(0.32), Inches(0.4),
                        "→", font_size=18, bold=True, color=color, align=PP_ALIGN.CENTER)

    # Three RAG types
    add_textbox(slide, Inches(0.4), Inches(3.9), Inches(12.5), Inches(0.4),
                "RAG 三大流派", font_size=14, bold=True, color=NAVY)
    rag_types = [
        ("Naive RAG", "简单检索 + 直接拼接\n基础 pipeline，实现简单", LIGHT_GRAY),
        ("Advanced RAG", "检索前优化 + 检索后重排\nQuery改写·HyDE·多路召回", LIGHT_BLUE),
        ("Modular RAG", "模块化组合\n搜索引擎+知识图谱+多模态RAG\n最灵活·最强大", WHITE),
    ]
    for i, (name, desc, bg) in enumerate(rag_types):
        x = Inches(0.4 + i * Inches(4.2))
        add_rect(slide, x, Inches(4.35), Inches(3.9), Inches(2.4), bg,
                 line_color=BLUE, line_width=Pt(0.5))
        add_textbox(slide, x + Inches(0.1), Inches(4.45), Inches(3.7), Inches(0.45),
                    name, font_size=13, bold=True, color=NAVY)
        add_textbox(slide, x + Inches(0.1), Inches(4.95), Inches(3.7), Inches(1.6),
                    desc, font_size=11, color=DARK_GRAY)


def slide_agent(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "4.4  LLM Agent：智能体系统", "Agent = LLM（大脑）+ Memory + Tools + Planning")
    content_bg(slide)

    # Agent components
    components = [
        ("LLM\n大脑", "推理·决策\n知识理解\n任务规划", BLUE),
        ("Memory\n记忆", "短期：上下文窗口\n长期：向量数据库\n经验回放", NAVY),
        ("Tools\n工具", "搜索·代码执行\nAPI调用·文件处理\n多模态工具", ORANGE),
        ("Planning\n规划", "CoT/ToT/GoT\n自我反思\n子目标分解", GREEN),
    ]
    card_w = Inches(2.9)
    for i, (name, content, color) in enumerate(components):
        x = Inches(0.4 + i * (card_w + Inches(0.22)))
        add_rect(slide, x, Inches(1.4), card_w, Inches(2.0), color)
        add_textbox(slide, x, Inches(1.45), card_w, Inches(0.65),
                    name, font_size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, x + Inches(0.1), Inches(2.15), card_w - Inches(0.2), Inches(1.1),
                    content, font_size=11, color=WHITE, align=PP_ALIGN.CENTER)

    # ReAct flow
    add_textbox(slide, Inches(0.4), Inches(3.6), Inches(12.5), Inches(0.4),
                "ReAct 范式（Reasoning + Acting）", font_size=14, bold=True, color=NAVY)
    react_steps = ["问题", "Thought\n(思考)", "Action\n(行动)", "Observation\n(观察)", "..."]
    for i, step in enumerate(react_steps):
        color = BLUE if i % 2 == 0 else NAVY
        add_rect(slide, Inches(0.5 + i * 2.3), Inches(4.05), Inches(2.0), Inches(0.7), color)
        add_textbox(slide, Inches(0.5 + i * 2.3), Inches(4.1), Inches(2.0), Inches(0.6),
                    step, font_size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        if i < 4:
            add_textbox(slide, Inches(2.52 + i * 2.3), Inches(4.2), Inches(0.3), Inches(0.4),
                        "→", font_size=16, bold=True, color=color, align=PP_ALIGN.CENTER)

    # Agent platforms
    add_textbox(slide, Inches(0.4), Inches(4.9), Inches(12.5), Inches(0.35),
                "主流 Agent 框架", font_size=13, bold=True, color=NAVY)
    platforms = "AutoGen（微软） · CrewAI（开源社区） · LangChain/LangGraph · Dify（可视化编排） · Coze 扣子（字节）"
    add_textbox(slide, Inches(0.4), Inches(5.3), Inches(12.5), Inches(0.5),
                platforms, font_size=12, color=DARK_GRAY)


def slide_clip(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "5.1  CLIP：多模态预训练基石", "Radford et al., OpenAI, 2021 — arXiv:2103.00020 · 对比语言-图像预训练")
    content_bg(slide)

    fig_path = f"{ASSETS}/clip_fig1_architecture.png"
    if os.path.exists(fig_path):
        img = Image.open(fig_path)
        w, h = img.size
        ratio = h/w
        target_w = Inches(6.5)
        target_h = target_w * ratio
        if target_h > Inches(5.0):
            target_h = Inches(5.0)
            target_w = target_h / ratio
        add_image(slide, fig_path, Inches(0.3), Inches(1.3), width=target_w, height=target_h)
        figure_caption(slide, "图：CLIP Figure 1 — 双塔架构（Image Encoder + Text Encoder），对比学习训练",
                      Inches(0.3), Inches(1.3) + target_h + Inches(0.05), target_w)

    right = Inches(7.0)
    points = [
        ("• 双塔架构（Dual-Encoder）", True),
        "  Image Encoder + Text Encoder 并行处理",
        ("• 对比学习训练目标", True),
        "  配对图像-文本：内积相似度最大化",
        "  非配对：内积相似度最小化",
        ("• 4亿图文对训练，zero-shot 图像分类", True),
        "  无需在特定数据集上微调",
        ("• 开启多模态大模型时代", True),
        "  GPT-4V、Gemini、Qwen-VL 等均借鉴CLIP",
        ("• CLIP 评分过滤 = 多模态数据质量保证", True),
        "  RAG、多模态预训练的数据基础", 
    ]
    bullet_item(slide, right, Inches(1.35), Inches(5.8), points, font_size=12)


def slide_llava(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "5.2  LLaVA：开源多模态先驱", "Liu et al., MSRA, 2023 — arXiv:2304.08485")
    content_bg(slide)

    fig_path = f"{ASSETS}/llava_fig_arch.png"
    if os.path.exists(fig_path):
        img = Image.open(fig_path)
        w, h = img.size
        ratio = h/w
        target_w = Inches(6.5)
        target_h = target_w * ratio
        if target_h > Inches(5.0):
            target_h = Inches(5.0)
            target_w = target_h / ratio
        add_image(slide, fig_path, Inches(0.3), Inches(1.3), width=target_w, height=target_h)
        figure_caption(slide, "图：LLaVA Figure 1 — 视觉编码器（CLIP ViT）→ 投影层 → LLM（LLaMA）",
                      Inches(0.3), Inches(1.3) + target_h + Inches(0.05), target_w)

    right = Inches(7.0)
    points = [
        ("• 嫁接式多模态架构代表", True),
        "  CLIP ViT-L（视觉编码器）→ 投影层 → LLaMA",
        ("• 训练策略：两阶段", True),
        "  Stage 1：冻住 CLIP 和 LLaMA，只训投影层",
        "  Stage 2：指令微调",
        ("• LLaVA-1.5（2023.9）：引入 MLP 投影", True),
        "  引入 MRC（Multi-Resolution Cap.）处理高分辨率",
        ("• LLaVA-1.6：多图输入 + 超高分辨率", True),
        "  支持 4K 分辨率图像",
        ("• 开源影响力最大，推动多模态民主化", True),
        "  催生 MiniGPT-4, CogVLM, Qwen-VL 等国产模型", 
    ]
    bullet_item(slide, right, Inches(1.35), Inches(5.8), points, font_size=12)


def slide_flamingo(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "6.1  Flamingo：原生多模态先驱", "Alayrac et al., DeepMind, 2022 — arXiv:2204.14198")
    content_bg(slide)

    fig_path = f"{ASSETS}/flamingo_fig_arch.png"
    if os.path.exists(fig_path):
        img = Image.open(fig_path)
        w, h = img.size
        ratio = h/w
        target_w = Inches(6.0)
        target_h = target_w * ratio
        if target_h > Inches(5.0):
            target_h = Inches(5.0)
            target_w = target_h / ratio
        add_image(slide, fig_path, Inches(0.3), Inches(1.3), width=target_w, height=target_h)
        figure_caption(slide, "图：Flamingo — 视觉编码器 + Perceiver Resampler + 冻结 LM + GATED ATTENTION",
                      Inches(0.3), Inches(1.3) + target_h + Inches(0.05), target_w)

    right = Inches(6.5)
    points = [
        ("• 原生多模态的先驱工作", True),
        "  从预训练阶段就联合训练多模态数据",
        ("• 核心创新：GATED ATTENTION SILENT BLOCKS", True),
        "  在 LM 中插入跨模态注意力层",
        "  训练初期冻结 LM，逐步解冻",
        ("• 视觉编码器：预训练 ResNet + Perceiver Resampler", True),
        "  压缩视觉 token 数量",
        ("• 训练数据：MT3（MassiveText3）", True),
        "  网页文本 + 图像-文本交错 + YouTube 视频",
        ("• 证明了原生多模态训练的可行性", True),
        "  Few-shot 多模态理解，无需微调", 
    ]
    bullet_item(slide, right, Inches(1.35), Inches(6.3), points, font_size=12)


def slide_gpt4o_gemini(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "6.2  GPT-4o vs Gemini：原生多模态巅峰对决", "2024 — 端到端多模态推理的两种路线")
    content_bg(slide)

    # GPT-4o column
    add_rect(slide, Inches(0.3), Inches(1.35), Inches(5.9), Inches(5.5), WHITE,
             line_color=BLUE, line_width=Pt(1.5))
    add_rect(slide, Inches(0.3), Inches(1.35), Inches(5.9), Inches(0.55), BLUE)
    add_textbox(slide, Inches(0.3), Inches(1.38), Inches(5.9), Inches(0.5),
                "GPT-4o（OpenAI, 2024.5）⭐", font_size=14, bold=True, color=WHITE)
    o_points = [
        '"o" = Omni（全能力）',
        "• 端到端多模态：文本+视觉+音频统一建模",
        "• 不再分编码器→连接器→LLM",
        "  所有模态在统一 Transformer 内联合处理",
        "• 音频能力：ASR+TTS 端到端化",
        "• 延迟降至 320ms 以内",
        "  接近人类对话响应速度",
        "• 情感保留：停顿、重音、情绪均被理解",
        "• 推理时计算扩展（o1/o3）叠加",
    ]
    bullet_item(slide, Inches(0.5), Inches(2.0), Inches(5.5), o_points, font_size=12)

    # Gemini column
    add_rect(slide, Inches(6.6), Inches(1.35), Inches(5.9), Inches(5.5), WHITE,
             line_color=ORANGE, line_width=Pt(1.5))
    add_rect(slide, Inches(6.6), Inches(1.35), Inches(5.9), Inches(0.55), ORANGE)
    add_textbox(slide, Inches(6.6), Inches(1.38), Inches(5.9), Inches(0.5),
                "Gemini 1.0/1.5（Google, 2023.12）", font_size=14, bold=True, color=WHITE)
    g_points = [
        "• 联合预训练：文本+图像+视频+音频",
        "• 多模态 tokenizer：统一表示所有模态",
        "• Gemini 1.5 Pro：★ 100万 token 上下文",
        "  Sparse Interpolation 技术",
        "  1M tokens 上下文仍能精确检索",
        "• Gemini 2.0 Flash（2024.12）：速度翻倍",
        "• 原生支持 YouTube 视频直接处理",
        "• 多模态 Function Calling",
        "• Gemini 2.5（2025）：推理能力全面增强",
    ]
    bullet_item(slide, Inches(6.8), Inches(2.0), Inches(5.5), g_points, font_size=12)


def slide_frontier_hotspots(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "7  前沿热点与未来方向（2025—2026）", "推理Scaling · 视频生成 · 世界模型 · 具身智能 · AI Safety")
    content_bg(slide)

    hotspots = [
        ("🤖 推理时\n计算扩展", "o1/o3/R1：Test-time Compute Scaling\nScaling 定律从预训练延伸到推理",
         BLUE),
        ("🎬 视频生成\n+ LLM", "Sora / Veo-2 / 可灵 / WanX\n文本/图像 → 视频，端到端生成",
         NAVY),
        ("🌍 世界模型", "物理世界模拟与常识推理\nGAIA-1 / LVM / VideoPoet",
         ORANGE),
        ("🦾 具身智能", "VLA（视觉-语言-动作）\nFigure 01/02 · Tesla Optimus · 宇树H1",
         GREEN),
        ("🔬 科学智能", "AlphaFold-3 · GNoME · AlphaProof\nAI for Science 全面突破",
         RGBColor(0x8E, 0x44, 0xAD)),
        ("🛡️ AI Safety", "可解释性 · Constitutional AI\nScalable Oversight · Truthfulness",
         RGBColor(0xC0, 0x39, 0x2B)),
    ]

    for i, (title, desc, color) in enumerate(hotspots):
        row = i // 3
        col = i % 3
        x = Inches(0.3 + col * Inches(4.25))
        top = Inches(1.4 + row * Inches(2.8))

        add_rect(slide, x, top, Inches(4.0), Inches(2.5), WHITE,
                 line_color=color, line_width=Pt(1.5))
        add_rect(slide, x, top, Inches(4.0), Inches(0.65), color)
        add_textbox(slide, x + Inches(0.1), top + Inches(0.05), Inches(3.8), Inches(0.6),
                    title, font_size=13, bold=True, color=WHITE)
        add_textbox(slide, x + Inches(0.15), top + Inches(0.75), Inches(3.7), Inches(1.6),
                    desc, font_size=11, color=DARK_GRAY)


def slide_enterprise_path(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "8.1  企业落地路径：五阶段演进", "从 API 调用到领域专用模型的渐进之路")
    content_bg(slide)

    stages = [
        ("阶段一\nAPI调用", "GPT-4o / Claude 3.5\n直接调用", "零部署，快速见效\n数据安全需考量", BLUE),
        ("阶段二\n开源部署", "LLaMA 3.1 / Qwen-2.5\nDeepSeek-V3", "数据自主可控\n运维成本需投入", NAVY),
        ("阶段三\n领域微调", "SFT / LoRA / QLoRA\n自有数据微调", "领域适应性强\n需高质量标注", ORANGE),
        ("阶段四\nRAG+Agent", "知识库+检索+工具\n（当前主流）", "知识实时更新\n系统性复杂", GREEN),
        ("阶段五\n专用模型", "医疗/法律/制造\n领域专用大模型", "最高专用性\n最高成本投入", RGBColor(0x8E, 0x44, 0xAD)),
    ]

    for i, (title, models, desc, color) in enumerate(stages):
        x = Inches(0.25 + i * Inches(2.55))
        add_rect(slide, x, Inches(1.4), Inches(2.4), Inches(4.8), WHITE,
                 line_color=color, line_width=Pt(1.5))
        add_rect(slide, x, Inches(1.4), Inches(2.4), Inches(0.75), color)
        add_textbox(slide, x, Inches(1.42), Inches(2.4), Inches(0.7),
                    title, font_size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, x + Inches(0.1), Inches(2.2), Inches(2.2), Inches(1.5),
                    models, font_size=11, bold=True, color=NAVY)
        add_textbox(slide, x + Inches(0.1), Inches(3.7), Inches(2.2), Inches(2.2),
                    desc, font_size=10, color=DARK_GRAY)
        if i < 4:
            add_textbox(slide, x + Inches(2.4), Inches(3.6), Inches(0.15), Inches(0.4),
                        "→", font_size=16, bold=True, color=color, align=PP_ALIGN.CENTER)

    # Timeline arrow
    add_rect(slide, Inches(0.25), Inches(6.35), Inches(12.55), Inches(0.06), BLUE)
    add_textbox(slide, Inches(0.3), Inches(6.4), Inches(12.5), Inches(0.35),
                "2023主流 → 2024主流 → 2025主流 → 当前主流 → 未来方向",
                font_size=11, color=MID_GRAY, align=PP_ALIGN.CENTER)


def slide_tech_stack(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    section_header_bar(slide, "8.2  推荐技术栈", "企业 LLM 应用的核心工具链")
    content_bg(slide)

    stack = [
        ("模型推理", "vLLM · Ollama · LM Studio\nTriton Inference Server · SGLang", BLUE),
        ("向量数据库", "Milvus / Qdrant（开源）\nPinecone / Weaviate（商业）", NAVY),
        ("LLM应用框架", "LangChain / LangGraph\nDify（可视化编排）· Coze（字节）", ORANGE),
        ("Agent 框架", "AutoGen（微软）\nCrewAI · LlamaIndex", GREEN),
        ("数据处理", "Unstructured.io（文档解析）\nLlamaIndex（RAG专用）", RGBColor(0x8E, 0x44, 0xAD)),
        ("部署运维", "Kubernetes\n监控：LangSmith · PromptLayer", RGBColor(0x16, 0x6D, 0x8A)),
    ]

    card_w = Inches(3.9)
    for i, (cat, tools, color) in enumerate(stack):
        row = i // 3
        col = i % 3
        x = Inches(0.3 + col * (card_w + Inches(0.3)))
        top = Inches(1.4 + row * Inches(2.8))

        add_rect(slide, x, top, card_w, Inches(2.5), WHITE,
                 line_color=color, line_width=Pt(1.5))
        add_rect(slide, x, top, card_w, Inches(0.5), color)
        add_textbox(slide, x + Inches(0.1), top + Inches(0.08), card_w - Inches(0.2), Inches(0.4),
                    cat, font_size=13, bold=True, color=WHITE)
        add_textbox(slide, x + Inches(0.15), top + Inches(0.6), card_w - Inches(0.3), Inches(1.7),
                    tools, font_size=12, color=DARK_GRAY)


def slide_summary(prs):
    slide = add_slide(prs, 6)
    clear_placeholders(slide)
    add_rect(slide, 0, 0, W, H, NAVY)
    add_rect(slide, 0, Inches(4.5), W, Inches(0.06), ORANGE)

    add_textbox(slide, Inches(0.8), Inches(1.2), Inches(11.5), Inches(0.8),
                "总结：LLM 技术的六大关键趋势", font_size=28, bold=True,
                color=WHITE, align=PP_ALIGN.LEFT)

    trends = [
        "① Scaling 已触及数据墙 — 合成数据 + 推理时计算扩展是新的Scaling方向",
        "② 开源正在追赶闭源 — DeepSeek-R1 / Qwen-2.5 在关键任务上已持平GPT-4",
        "③ 原生多模态成主流 — GPT-4o / Gemini 代表端到端多模态方向",
        "④ 推理能力成为新战场 — o1/o3/R1 将「思考过程」变为可计算资源",
        "⑤ Agent 是落地关键 — RAG + Tool Use + Multi-Agent 组合是主流架构",
        "⑥ 企业落地从 API 向私有化演进 — 数据安全 + 领域微调是核心竞争力",
    ]

    for i, t in enumerate(trends):
        add_textbox(slide, Inches(0.8), Inches(2.2 + i * 0.6), Inches(11.5), Inches(0.55),
                    t, font_size=15, bold=False, color=LIGHT_BLUE)

    add_textbox(slide, Inches(0.8), Inches(5.8), Inches(11.5), Inches(0.5),
                "掌握趋势，持续学习，大模型时代机遇与挑战并存。",
                font_size=14, bold=True, color=ORANGE)


# ─── MAIN ─────────────────────────────────────────────────────────────────────

def main():
    prs = new_prs()

    # Section 0: Cover
    slide_cover(prs)

    # Section 1: TOC
    slide_toc(prs)

    # Section 1: History
    slide_section(prs, 1, "大模型发展历史", "从统计语言模型到 ChatGPT 时代")
    slide_history_evolution(prs)
    slide_bert(prs)
    slide_gpt_icl(prs)
    slide_rlhf(prs)
    slide_landscape(prs)

    # Section 2: Pretraining
    slide_section(prs, 2, "预训练技术", "Scaling Laws · 注意力演进 · MoE · 状态空间模型")
    slide_scaling(prs)
    slide_attention_evolution(prs)
    slide_moe(prs)
    slide_mamba(prs)

    # Section 3: Post-training
    slide_section(prs, 3, "后训练与对齐", "RLHF · DPO · GRPO · 推理能力激发")
    slide_posttraining_overview(prs)
    slide_dpo_grpo(prs)
    slide_o1_deepseekr1(prs)

    # Section 4: Frontier
    slide_section(prs, 4, "前沿 LLM 技术方向", "长上下文 · 高效推理 · RAG · Agent")
    slide_rag(prs)
    slide_agent(prs)

    # Section 5: Multimodal
    slide_section(prs, 5, "多模态大模型", "CLIP · 视觉连接器 · 主要多模态模型")
    slide_clip(prs)
    slide_llava(prs)

    # Section 6: Native Multimodal
    slide_section(prs, 6, "原生多模态大模型", "Flamingo · GPT-4o · Gemini · 具身智能")
    slide_flamingo(prs)
    slide_gpt4o_gemini(prs)

    # Section 7: Hotspots
    slide_section(prs, 7, "前沿热点与未来", "推理Scaling · 视频生成 · 世界模型 · 人形机器人")
    slide_frontier_hotspots(prs)

    # Section 8: Enterprise
    slide_section(prs, 8, "企业实践建议", "落地路径 · 技术选型 · 架构设计")
    slide_enterprise_path(prs)
    slide_tech_stack(prs)

    # Summary
    slide_summary(prs)

    # Save
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    prs.save(OUT)
    print(f"✅ PPT saved to: {OUT}")
    print(f"   Total slides: {len(prs.slides)}")


if __name__ == "__main__":
    main()
