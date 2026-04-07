"""
第1章：发展历史
内容核查清单（对照原始文档1.1-1.5）：
✅ 1.1: n-gram → NNLM → Word2Vec → RNN/LSTM → Transformer 时间线
✅ 1.2: Transformer架构基础（Q/K/V, Multi-Head, 位置编码, 编码器-解码器）
✅ 1.2: BERT创新（MLM 15%遮盖, NSP, GLUE 11项记录, 预训练-微调范式）
✅ 1.2: GPT系列表格（GPT-1/2/3参数/创新/数据）
✅ 1.2: GPT-3 ICL意义（1750亿参数, 300B tokens, 打破必须微调认知）
✅ 1.2: 竞争格局（T5, Switch Transformer, PaLM, Chinchilla推翻Scaling, InstructGPT, LaMDA）
✅ 1.2: Chinchilla关键转折（70B > GPT-3 175B, 参数与数据等比扩展）
✅ 1.3: ChatGPT/GPT-3.5（RLHF, 对话/上下文/代码/数学）
✅ 1.3: GPT-4（多模态, 图像输入, 人类前10%水平）
✅ 1.3: LLaMA开源（7B-65B, Vicuna/Alpaca/CodeLLaMA羊驼家族）
✅ 1.3: Claude 3/Gemini表格（Claude 3 Opus/Sonnet, Gemini 1.5 Pro/Flash, Mistral, Mixtral）
✅ 1.4: 国产模型表格（ERNIE/GLM/Qwen/DeepSeek/Yi/Abab）
✅ 1.4: DeepSeek意义（极致性价比, MLA+MoE）
✅ 1.5: 发展历史脉络图（时间线）
引用：每页需标注原始论文
"""
import sys
sys.path.insert(0, '/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters')
from shared_infra import *

OUT = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch01_发展历史.pptx"

def ch1_slide_history_line(prs):
    """1.1 历史演进时间线"""
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "1.1  语言模型演进脉络",
               "从统计方法到 Transformer 的范式革命",
               "Devlin et al. 2018; Vaswani et al. 2017; Brown et al. 2020")
    std_bg(slide)

    milestones = [
        ("1990s", "n-gram\n语言模型", "词序列统计共现\n数据稀疏严重，n≤3\n无语义理解能力", LIGHT_GRAY),
        ("2003", "NNLM", "Bengio, 前馈神经网络\n首次将深度学习\n引入语言建模", LIGHT_GRAY),
        ("2013", "Word2Vec", "Mikolov, CBOW/Skip-gram\n大规模无监督\n词向量学习", LIGHT_GRAY),
        ("2014-17", "RNN/LSTM\nSeq2Seq", "序列建模+注意力\n机器翻译突破\n但梯度消失问题", LIGHT_GRAY),
        ("2017", "★ Transformer", "Vaswani et al., Google\nAttention Is All You Need\nNLP 进入新时代", BLUE),
        ("2018+", "预训练时代", "BERT/GPT/ELMo\n预训练+微调范式\nNLP 范式确立", LIGHT_BLUE),
    ]
    bar_top = Inches(4.3)
    add_rect(slide, Inches(0.4), bar_top, Inches(12.5), Inches(0.06), BLUE)
    for i, (year, title, desc, color) in enumerate(milestones):
        x = Inches(0.3 + i * 2.15)
        dot_c = color if color not in [LIGHT_GRAY] else BLUE
        dot = slide.shapes.add_shape(9, x + Inches(0.85), bar_top - Inches(0.08),
                                     Inches(0.22), Inches(0.22))
        dot.fill.solid(); dot.fill.fore_color.rgb = dot_c; dot.line.fill.background()
        ct = bar_top + Inches(0.28)
        add_rect(slide, x, ct, Inches(2.05), Inches(2.7), WHITE,
                 line_color=dot_c, line_width_pt=1)
        add_textbox(slide, x+Inches(0.08), ct+Inches(0.08), Inches(1.9), Inches(0.35),
                    year, font_size=11, bold=True, color=dot_c)
        add_textbox(slide, x+Inches(0.08), ct+Inches(0.42), Inches(1.9), Inches(0.6),
                    title, font_size=12, bold=True, color=NAVY)
        add_textbox(slide, x+Inches(0.08), ct+Inches(1.08), Inches(1.9), Inches(1.5),
                    desc, font_size=10, color=MID_GRAY)

def ch1_slide_transformer(prs):
    """1.2 Transformer架构基础"""
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "1.2  Transformer 架构基础回顾",
               "Self-Attention / Multi-Head / Positional Encoding / Encoder-Decoder",
               "Vaswani et al., Google, 2017 — Attention Is All You Need")
    std_bg(slide)

    # Left: attention formula
    add_rect(slide, Inches(0.3), Inches(1.15), Inches(5.5), Inches(5.8), WHITE,
             line_color=BLUE, line_width_pt=1)
    add_rect(slide, Inches(0.3), Inches(1.15), Inches(5.5), Inches(0.45), BLUE)
    add_textbox(slide, Inches(0.3), Inches(1.17), Inches(5.5), Inches(0.42),
                "核心：Scaled Dot-Product Attention", font_size=13, bold=True, color=WHITE)
    formula = [
        ("Attention(Q, K, V) = softmax(QK\u1D40 / \u221ad\u2096) V", True, NAVY),
        ("", False, DARK_GRAY),
        ("Q, K, V：Query / Key / Value 三个投影空间", False, DARK_GRAY),
        ("\u221ad\u2096：缩放因子，防止点积过大导致梯度消失", False, DARK_GRAY),
        ("Multi-Head Attention：多头并行学习不同子空间的关联", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("位置编码：Transformer 无序列顺序感知", False, DARK_GRAY),
        ("正弦/余弦位置编码注入绝对位置信息", False, DARK_GRAY),
        ("相对位置编码（Shaw, 2018）改进外推能力", False, DARK_GRAY),
        ("RoPE（Su et al., 2021）：旋转矩阵编码相对位置", False, DARK_GRAY),
        ("  LLaMA / Qwen / GLM 均采用 RoPE", False, MID_GRAY),
        ("", False, DARK_GRAY),
        ("编码器-解码器：", True, NAVY),
        ("Encoder：双向上下文捕获（N 层堆叠）", False, DARK_GRAY),
        ("Decoder：掩码自注意力 + Cross-Attention（看 Encoder）", False, DARK_GRAY),
        ("Decoder 单向生成（自回归），适合语言建模", False, DARK_GRAY),
    ]
    for i, (text, bold, color) in enumerate(formula):
        add_textbox(slide, Inches(0.5), Inches(1.68 + i * 0.28), Inches(5.2), Inches(0.28),
                    text, font_size=11, bold=bold, color=color)

    # Right: key points
    add_rect(slide, Inches(6.0), Inches(1.15), Inches(6.7), Inches(5.8), WHITE,
             line_color=ORANGE, line_width_pt=1)
    add_rect(slide, Inches(6.0), Inches(1.15), Inches(6.7), Inches(0.45), ORANGE)
    add_textbox(slide, Inches(6.0), Inches(1.17), Inches(6.7), Inches(0.42),
                "Transformer 三大核心组件", font_size=13, bold=True, color=WHITE)
    components = [
        ("Multi-Head Attention（多头注意力）",
         "多头独立学习不同子空间\n参数量 O(d\u2096\u00d7d\u2096\u00d7n_heads)\n捕捉多样化语义关联"),
        ("Positional Encoding（位置编码）",
         "绝对位置：正弦/余弦（2017）\n相对位置：RoPE（2021）\n旋转矩阵，无须修改 Attention"),
        ("Encoder-Decoder 结构",
         "Encoder: N 层双向自注意力\nDecoder: 掩码单向 + Cross-Attn\nBERT 仅用 Encoder，GPT 仅用 Decoder"),
    ]
    for i, (name, desc) in enumerate(components):
        ty = Inches(1.68 + i * 1.75)
        add_textbox(slide, Inches(6.15), ty, Inches(6.4), Inches(0.35),
                    f"\u25cf {name}", font_size=12, bold=True, color=NAVY)
        add_textbox(slide, Inches(6.15), ty+Inches(0.35), Inches(6.4), Inches(1.25),
                    desc, font_size=10, color=DARK_GRAY)

def ch1_slide_bert(prs):
    """1.2 BERT创新"""
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "1.2  BERT：预训练 + 微调范式确立",
               "Devlin et al., Google, 2018 — arXiv:1810.04805",
               "Devlin et al., 2018, arXiv:1810.04805")
    std_bg(slide)

    fig = f"{ASSETS}/bert_fig1_pretrain_finetune.png"
    if os.path.exists(fig):
        from PIL import Image as PILImage
        img = PILImage.open(fig); w, h = img.size; ratio = h/w
        tw = Inches(6.0); th = tw*ratio
        if th > Inches(4.8): th = Inches(4.8); tw = th/ratio
        add_image(slide, fig, Inches(0.3), Inches(1.15), width=tw, height=th)
        add_textbox(slide, Inches(0.3), Inches(1.15)+th+Inches(0.04), tw, Inches(0.25),
                    "图1：BERT Figure 1 — 预训练（MLM+NSP）与微调流程示意",
                    font_size=9, color=MID_GRAY, align=PP_ALIGN.CENTER)
        cite_x = Inches(0.3)
    else:
        cite_x = Inches(0.3)

    rx = Inches(6.6)
    add_rect(slide, rx, Inches(1.15), Inches(6.2), Inches(5.8), WHITE,
             line_color=BLUE, line_width_pt=1)
    add_rect(slide, rx, Inches(1.15), Inches(6.2), Inches(0.45), BLUE)
    add_textbox(slide, rx, Inches(1.17), Inches(6.2), Inches(0.42),
                "BERT 两大核心创新", font_size=13, bold=True, color=WHITE)

    pts = [
        ("(1) 掩码语言模型（MLM）", True, NAVY),
        ("随机遮盖 15% 输入词，双向融合上下文预测", False, DARK_GRAY),
        ("vs GPT（单向）：BERT 能同时利用左右信息", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("(2) 下一句预测（NSP）", True, NAVY),
        ("二分类：判断句子B是否为句子A的下一句", False, DARK_GRAY),
        ("增强句子级语义关系理解", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("预训练-微调范式", True, NAVY),
        ("大规模无标注文料预训练", False, DARK_GRAY),
        ("下游任务少量标注数据微调（仅加输出层）", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("GLUE 基准：刷新 11 项任务记录", True, ORANGE),
        ("GLUE score: 80.5%（+7.7% 绝对提升）", False, DARK_GRAY),
        ("SQuAD v1.1 F1: 93.2（+1.5 提升）", False, DARK_GRAY),
        ("SQuAD v2.0 F1: 83.1（+5.1 提升）", False, DARK_GRAY),
    ]
    for i, (text, bold, color) in enumerate(pts):
        add_textbox(slide, rx+Inches(0.15), Inches(1.68)+i*Inches(0.27),
                    Inches(5.9), Inches(0.27),
                    text, font_size=11, bold=bold, color=color)

def ch1_slide_gpt_family(prs):
    """1.2 GPT系列 + ICL"""
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "1.2  GPT 系列：从 GPT-1 到 GPT-3",
               "Brown et al., OpenAI, 2020 — arXiv:2005.14165",
               "Brown et al., 2020, arXiv:2005.14165")
    std_bg(slide)

    # GPT family table
    gpts = [
        ("GPT-1", "2018", "1.17亿", "Decoder-only + 预训练微调", "BookCorpus 4.5GB"),
        ("GPT-2", "2019", "15亿", "Zero-shot 任务迁移，放弃 NSP", "WebText 40GB"),
        ("GPT-3", "2020", "1750亿", "In-Context Learning（ICL）", "300B tokens"),
    ]
    cols = [Inches(0.3), Inches(1.5), Inches(2.4), Inches(3.8), Inches(6.0), Inches(9.5)]
    ws   = [Inches(1.2), Inches(1.0), Inches(1.0), Inches(3.2), Inches(2.2), Inches(3.0)]
    hdrs = ["模型", "时间", "参数", "核心创新", "训练数据", "划时代意义"]
    add_rect(slide, Inches(0), Inches(1.15), W, Inches(0.38), BLUE)
    x = Inches(0.3)
    for h, w in zip(hdrs, ws):
        add_textbox(slide, x, Inches(1.17), w, Inches(0.35),
                    h, font_size=12, bold=True, color=WHITE); x += w
    for i, row in enumerate(gpts):
        rt = Inches(1.57 + i * 0.5)
        bg = WHITE if i % 2 == 0 else LIGHT_GRAY
        add_rect(slide, Inches(0), rt, W, Inches(0.48), bg)
        x = Inches(0.3)
        for val, w in zip(row, ws):
            c = NAVY if i == 2 else DARK_GRAY
            add_textbox(slide, x, rt+Inches(0.07), w, Inches(0.35),
                        val, font_size=11, color=c, bold=(i==2)); x += w

    # GPT-3 significance box
    add_rect(slide, Inches(0.3), Inches(3.1), Inches(12.4), Inches(3.5), WHITE,
             line_color=ORANGE, line_width_pt=1.5)
    add_rect(slide, Inches(0.3), Inches(3.1), Inches(12.4), Inches(0.45), ORANGE)
    add_textbox(slide, Inches(0.3), Inches(3.12), Inches(12.4), Inches(0.42),
                "GPT-3 划时代意义：In-Context Learning（ICL，上下文学习）", font_size=14, bold=True, color=WHITE)
    icl_pts = [
        "给定少量示例（Demonstration），不更新模型参数即可完成新任务",
        "打破了「大模型必须微调」的固有认知，奠定 GPT 系列核心技术路线",
        "1750亿参数，300B tokens 训练，首次证明「规模」带来涌现能力（Emergent Ability）",
        "GPT 系列技术路线：GPT-3 (ICL) → InstructGPT (RLHF) → GPT-4 (多模态) → GPT-4o (原生多模态) → o1 (推理)",
    ]
    for i, pt in enumerate(icl_pts):
        add_textbox(slide, Inches(0.5), Inches(3.65)+i*Inches(0.7), Inches(12.0), Inches(0.65),
                    f"\u25cf {pt}", font_size=13, color=DARK_GRAY)

def ch1_slide_landscape_2021(prs):
    """1.2 竞争格局 2020-2021"""
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "1.2  竞争格局初步形成（2020—2021）",
               "Chinchilla 推翻 GPT-3 Scaling 规律",
               "Hoffmann et al., 2022, arXiv:2203.03385")
    std_bg(slide)

    models = [
        ("T5", "Google", "2019", "110亿", "Text-to-Text 统一框架", BLUE),
        ("Switch Transformer", "Google", "2021", "1.6万亿", "MoE架构，稀疏激活", ORANGE),
        ("PaLM", "Google", "2022", "5400亿", "Pathway 系统，Scaling 验证", PURPLE),
        ("Chinchilla", "DeepMind", "2022", "700亿", "推翻GPT-3 Scaling规律", GREEN),
        ("InstructGPT", "OpenAI", "2022", "1750亿", "RLHF对齐，GPT-3.5基础", NAVY),
        ("LaMDA", "Google", "2021", "1370亿", "对话专用，巨石模型", TEAL),
    ]
    cols_w = [Inches(0.3), Inches(2.0), Inches(1.5), Inches(1.0), Inches(4.5), Inches(8.0)]
    ws_w   = [Inches(1.7), Inches(1.2), Inches(1.0), Inches(1.0), Inches(3.5), Inches(4.5)]
    hdrs_w = ["模型", "机构", "时间", "参数量", "特点", "关键技术"]
    add_rect(slide, Inches(0), Inches(1.15), W, Inches(0.38), BLUE)
    x = Inches(0.3)
    for h, w in zip(hdrs_w, ws_w):
        add_textbox(slide, x, Inches(1.17), w, Inches(0.35),
                    h, font_size=12, bold=True, color=WHITE); x += w
    for i, (name, org, t, size, feat, color) in enumerate(models):
        rt = Inches(1.57 + i * 0.72)
        bg = WHITE if i % 2 == 0 else LIGHT_GRAY
        add_rect(slide, Inches(0), rt, W, Inches(0.7), bg)
        vals = [name, org, t, size, feat, ""]
        x = Inches(0.3)
        for val, w in zip(vals, ws_w):
            c = color if val == name else DARK_GRAY
            b = (val == name)
            add_textbox(slide, x, rt+Inches(0.15), w, Inches(0.4),
                        val, font_size=11, color=c, bold=b); x += w

    # Chinchilla highlight
    add_rect(slide, Inches(0.3), Inches(5.95), Inches(12.4), Inches(1.1), LIGHT_BLUE,
             line_color=BLUE, line_width_pt=1)
    add_textbox(slide, Inches(0.5), Inches(6.0), Inches(12.0), Inches(0.35),
                "⭐ Chinchilla 关键转折（Hoffmann et al., 2022）", font_size=13, bold=True, color=NAVY)
    add_textbox(slide, Inches(0.5), Inches(6.35), Inches(12.0), Inches(0.65),
                "给定 1.4T tokens 计算预算，70B Chinchilla 性能 > GPT-3（175B），仅训练了300B tokens 的 GPT-3 训练不足。"
                "正确 Scaling：参数 N ∝ 数据 D，计算每10x → 参数+1.47x，数据同步+1.47x。",
                font_size=11, color=DARK_GRAY)

def ch1_slide_chatgpt_moment(prs):
    """1.3 ChatGPT时刻"""
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "1.3  ChatGPT 时刻：大模型应用爆发（2022—2023）",
               "OpenAI, 2022.11 — 基于 GPT-3.5 + RLHF",
               "Ouyang et al., 2022, arXiv:2203.02155")
    std_bg(slide)

    items = [
        ("ChatGPT / GPT-3.5\n(2022.11)", ORANGE, [
            "基于 GPT-3.5 + RLHF 对齐",
            "自然流畅的对话能力",
            "多轮上下文理解",
            "代码编写 / 数学推理 / 创意写作",
            "全球引发大模型热潮",
        ]),
        ("GPT-4\n(2023.3)", BLUE, [
            "支持图像输入（视觉能力）",
            "复杂推理、指令遵循大幅提升",
            "幻觉控制显著改善",
            "多项专业考试达到人类前 10%",
            "多模态能力集成",
        ]),
        ("开源浪潮：LLaMA\n(2023.2 起)", GREEN, [
            "Meta: 7B-65B，以小搏大",
            "LLaMA-2（2023.7）开放商用",
            "羊驼家族：Vicuna / Alpaca /",
            "  CodeLLaMA / Guanaco / Koala",
            "学术机构也能参与大模型研究",
        ]),
        ("Claude 3 / Gemini\n(2023.12 起)", PURPLE, [
            "Claude 3 Opus: GPT-4 最强竞品",
            "Claude 3 Sonnet: 速度与能力平衡",
            "Gemini 1.5 Pro: 100万 token",
            "Gemini 1.5 Flash: 轻量快速",
            "Mistral 7B: 开源最强 7B",
        ]),
    ]
    cw = Inches(3.0); gap = Inches(0.27)
    for i, (title, color, pts) in enumerate(items):
        x = Inches(0.3 + i*(cw+gap))
        add_rect(slide, x, Inches(1.15), cw, Inches(6.0), WHITE,
                 line_color=color, line_width_pt=1.5)
        add_rect(slide, x, Inches(1.15), cw, Inches(0.7), color)
        add_textbox(slide, x, Inches(1.18), cw, Inches(0.65),
                    title, font_size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        for j, pt in enumerate(pts):
            add_textbox(slide, x+Inches(0.1), Inches(1.95)+j*Inches(0.9),
                        cw-Inches(0.2), Inches(0.85),
                        f"\u25cf {pt}", font_size=11, color=DARK_GRAY)

def ch1_slide_domestic(prs):
    """1.4 国产大模型"""
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "1.4  国产大模型崛起（2023—2026）",
               "DeepSeek · Qwen · GLM · ERNIE · Yi · MiniMax",
               "DeepSeek, 2024-2025; Alibaba Qwen, 2023-2025; Zhipu AI, 2024")
    std_bg(slide)

    models = [
        ("DeepSeek-V3", "深度求索", "2024.12", "236B活跃21B，MLA+MoE，极致性价比，全面对标GPT-4o", GREEN),
        ("DeepSeek-R1", "深度求索", "2025.1", "推理模型开源，GRPO训练，AIME 2024: 79.8%，引爆推理开源潮", ORANGE),
        ("Qwen-2.5", "阿里", "2025", "覆盖0.5B-72B全尺寸，编程/数学/推理全面优化，中文领先", BLUE),
        ("Qwen-Max", "阿里", "2024+", "超大规模，对标GPT-4", BLUE),
        ("GLM-4", "智谱", "2024.1", "国产开源代表，GLM-4V多模态版本", TEAL),
        ("ERNIE 4.0", "百度", "2024.4", "文心大模型最新版本", PURPLE),
        ("Yi", "零一万物", "2023.11", "双语优化", MID_GRAY),
        ("Abab 6", "MiniMax", "2024", "长上下文优化", MID_GRAY),
    ]
    cols_d = [Inches(0.3), Inches(2.2), Inches(1.5), Inches(1.0), Inches(9.0)]
    ws_d   = [Inches(1.9), Inches(1.4), Inches(1.0), Inches(3.5), Inches(5.0)]
    hdrs_d = ["模型", "机构", "时间", "参数量/系列", "核心特点"]
    add_rect(slide, Inches(0), Inches(1.15), W, Inches(0.38), NAVY)
    x = Inches(0.3)
    for h, w in zip(hdrs_d, ws_d):
        add_textbox(slide, x, Inches(1.17), w, Inches(0.35),
                    h, font_size=12, bold=True, color=WHITE); x += w
    for i, (name, org, t, feat, color) in enumerate(models):
        rt = Inches(1.57 + i * 0.68)
        bg = WHITE if i % 2 == 0 else LIGHT_GRAY
        add_rect(slide, Inches(0), rt, W, Inches(0.65), bg)
        vals = [name, org, t, "", feat]
        x = Inches(0.3)
        for val, w in zip(vals, ws_d):
            c = color if val == name else DARK_GRAY
            b = (val == name)
            add_textbox(slide, x, rt+Inches(0.12), w, Inches(0.42),
                        val, font_size=10.5, color=c, bold=b); x += w

    add_rect(slide, Inches(0.3), Inches(7.0), Inches(12.4), Inches(0.38), LIGHT_BLUE,
             line_color=BLUE, line_width_pt=0.5)
    add_textbox(slide, Inches(0.5), Inches(7.02), Inches(12.0), Inches(0.35),
                "DeepSeek 意义：MLA（多头潜在注意力）+ MoE 架构创新，大幅降低训练和推理成本，被认为是「大模型界的字节跳动」",
                font_size=11, bold=True, color=NAVY)

def ch1_slide_timeline(prs):
    """1.5 发展历史脉络图"""
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "1.5  LLM 发展历史脉络图",
               "2017 Transformer → 2026 原生多模态 + Agent 主战场",
               "综合整理自 Vaswani 2017, Devlin 2018, Brown 2020, Ouyang 2022, OpenAI 2023-2024, DeepMind 2022, Google 2023")
    std_bg(slide)

    timeline = [
        ("1990s-2013", "统计语言模型\nn-gram / Word2Vec", LIGHT_GRAY),
        ("2013-2017", "深度学习NLP\nRNN/LSTM/Seq2Seq\n+ Attention", LIGHT_GRAY),
        ("2017", "★ Transformer\nAttention Is All You Need\nNLP 进入新时代", BLUE),
        ("2018", "BERT\n预训练+微调范式\nGLUE 11项记录", BLUE),
        ("2019-20", "GPT-2 (15B)\nGPT-3 (175B)\nIn-Context Learning", BLUE),
        ("2021", "Chinchilla\n推翻Scaling规律\nPaLM 5400亿", ORANGE),
        ("2022", "InstructGPT\nRLHF对齐\nChatGPT引爆", ORANGE),
        ("2023", "GPT-4多模态\nLLaMA开源\nClaude3/Gemini", GREEN),
        ("2024", "Llama3/Mixtral\nDeepSeek-V2\nGemini 1.5 Pro\n100万上下文", GREEN),
        ("2025-26", "DeepSeek-V3/R1\nQwen-2.5\no1/o3推理\n原生多模态爆发\nAgent+Reasoning\n成为主战场", PURPLE),
    ]
    # Draw timeline line
    add_rect(slide, Inches(0.3), Inches(6.8), Inches(12.5), Inches(0.07), NAVY)
    for i, (year, content, color) in enumerate(timeline):
        x = Inches(0.2 + i * Inches(1.27))
        dot = slide.shapes.add_shape(9, x+Inches(0.5), Inches(6.72),
                                     Inches(0.22), Inches(0.22))
        dot.fill.solid(); dot.fill.fore_color.rgb = color; dot.line.fill.background()
        add_rect(slide, x, Inches(1.15), Inches(1.2), Inches(5.45), WHITE,
                 line_color=color, line_width_pt=1)
        add_rect(slide, x, Inches(1.15), Inches(1.2), Inches(0.38), color)
        add_textbox(slide, x, Inches(1.17), Inches(1.2), Inches(0.35),
                    year, font_size=9, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, x+Inches(0.05), Inches(1.57), Inches(1.1), Inches(4.9),
                    content, font_size=9, color=DARK_GRAY, align=PP_ALIGN.CENTER)


# ─── 主函数 ─────────────────────────────────────────────────────────────────

def main():
    prs = new_prs()
    cover_slide(prs)
    toc_slide(prs)
    chapter_divider(prs, 1, "大模型发展历史", "从统计语言模型到 ChatGPT 时代")
    ch1_slide_history_line(prs)
    ch1_slide_transformer(prs)
    ch1_slide_bert(prs)
    ch1_slide_gpt_family(prs)
    ch1_slide_landscape_2021(prs)
    ch1_slide_chatgpt_moment(prs)
    ch1_slide_domestic(prs)
    ch1_slide_timeline(prs)
    summary_slide(prs)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    prs.save(OUT)
    print(f"✅ ch01 saved: {OUT} ({len(prs.slides)} slides)")
    list_slides(prs)

if __name__ == "__main__":
    main()
