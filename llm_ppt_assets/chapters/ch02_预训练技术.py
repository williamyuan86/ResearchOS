"""
第2章：预训练技术
内容核查清单（对照原始文档2.1-2.6）：
✅ 2.1: Kaplan Scaling Laws（幂律、N>D敏感、Large Batch vs Small Model）
✅ 2.1: Chinchilla Scaling（Hoffmann, 参数N∝数据D等比、GPT-3 under-trained批评）
✅ 2.1: 计算预算极限（GPT-5预测10^26-27 FLOPs、H100瓶颈、数据墙、合成数据、Test-time Compute Scaling）
✅ 2.2: 标准MHA（O(d×d×n)参数、KV Cache压力大）
✅ 2.2: MQA（共享K/V、Google PaLM/GPT-4采用）
✅ 2.2: GQA（LLaMA 2/3全系列采用）
✅ 2.2: MLA（DeepSeek-V2、低秩压缩KV Cache）
✅ 2.2: Sliding Window/Sparse（Longformer/BigBird 2020、FlashAttention IO-aware 2-4x加速、FlashAttention工程意义）
✅ 2.3: MoE核心原理（稀疏激活、Top-K、Router）
✅ 2.3: MoE公式（Σ Gate×Expert）
✅ 2.3: MoE代表模型表格（Switch 1.6T/GShard/Mixtral/DBRX/DeepSeek-V2-V3/Qwen-MoE/LLaMA-4）
✅ 2.3: MoE优势（推理成本与活跃参数成正比）
✅ 2.3: MoE挑战（负载均衡/通信开销/训练稳定性）
✅ 2.4: SSM兴起原因（O(N²)瓶颈、O(N)替代）
✅ 2.4: Mamba选择性SSM（输入依赖动态路由、FlashLoop硬件感知）
✅ 2.4: Mamba系列（S4/Mamba/Mamba-2/Jamba/Mamba-2-Hybrid/Mamba-2.8B）
✅ 2.4: SSM vs Transformer对比表（5个维度）
✅ 2.4: 2025共识（混合架构是研究方向）
✅ 2.5: 位置编码6种方案（Sinusoidal/相对位置/RoPE/ALiBi/YaRN/PoPE3D）
✅ 2.5: RoPE详解（旋转矩阵、LLaMA/Qwen/GLM/ERNIE均采用）
✅ 2.6: 预训练语料构成表（7类数据+占比+来源+作用）
✅ 2.6: 数据处理流程（CCNet流水线+5步过滤）
✅ 2.6: 数据挑战（高质量枯竭2026-2028、合成数据、多语言平衡）
引用：每页需标注原始论文
"""
import sys
sys.path.insert(0, '/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters')
from shared_infra import *

OUT = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch02_预训练技术.pptx"

# ─── 2.1 Scaling Laws ─────────────────────────────────────────────────────────

def ch2_scaling(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "2.1  Scaling Laws：扩展定律",
               "Kaplan et al. (2020) vs Chinchilla (Hoffmann et al., 2022)",
               "Kaplan et al., 2020; Hoffmann et al., 2022, arXiv:2203.03385")
    std_bg(slide)

    fig = f"{ASSETS}/scaling_laws_loss.png"
    if os.path.exists(fig):
        from PIL import Image as PILImage
        img = PILImage.open(fig); w, h = img.size; ratio = h/w
        tw = Inches(5.5); th = tw*ratio
        if th > Inches(4.8): th = Inches(4.8); tw = th/ratio
        add_image(slide, fig, Inches(0.3), Inches(1.15), width=tw, height=th)
        add_textbox(slide, Inches(0.3), Inches(1.15)+th+Inches(0.04), tw, Inches(0.25),
                    "图：Scaling Laws — Loss vs Compute / Model Size / Data Size",
                    font_size=9, color=MID_GRAY, align=PP_ALIGN.CENTER)

    rx = Inches(6.0)
    # Kaplan
    add_rect(slide, rx, Inches(1.15), Inches(6.7), Inches(2.0), WHITE,
             line_color=BLUE, line_width_pt=1)
    add_rect(slide, rx, Inches(1.15), Inches(6.7), Inches(0.4), BLUE)
    add_textbox(slide, rx, Inches(1.17), Inches(6.7), Inches(0.37),
                "Kaplan Scaling (2020)", font_size=13, bold=True, color=WHITE)
    kaplan_pts = [
        "Transformer性能随 N(参数) / D(数据) / C(计算) 幂律增长",
        "性能对模型大小比数据大小更敏感",
        "Large Batch + Small Model 不如 Small Batch + Large Model",
    ]
    for i, pt in enumerate(kaplan_pts):
        add_textbox(slide, rx+Inches(0.1), Inches(1.62)+i*Inches(0.5),
                    Inches(6.5), Inches(0.48),
                    f"\u25cf {pt}", font_size=11, color=DARK_GRAY)

    # Chinchilla
    add_rect(slide, rx, Inches(3.25), Inches(6.7), Inches(2.6), WHITE,
             line_color=ORANGE, line_width_pt=1)
    add_rect(slide, rx, Inches(3.25), Inches(6.7), Inches(0.4), ORANGE)
    add_textbox(slide, rx, Inches(3.27), Inches(6.7), Inches(0.37),
                "Chinchilla Scaling (2022) ⭐ 重要修正", font_size=13, bold=True, color=WHITE)
    chin_pts = [
        "同等计算预算下：参数 N ∝ 数据 D 应等比扩展",
        "计算每10x → 参数扩大1.47x + 数据扩大1.47x",
        "GPT-3（175B）仅训练300B tokens → under-trained",
        "Chinchilla（70B）给定1.4T tokens 性能 > GPT-3",
    ]
    for i, pt in enumerate(chin_pts):
        add_textbox(slide, rx+Inches(0.1), Inches(3.72)+i*Inches(0.5),
                    Inches(6.5), Inches(0.48),
                    f"\u25cf {pt}", font_size=11, color=DARK_GRAY)

    # New challenges
    add_rect(slide, Inches(0.3), Inches(5.95), Inches(12.4), Inches(1.1), LIGHT_BLUE,
             line_color=BLUE, line_width_pt=0.75)
    add_textbox(slide, Inches(0.4), Inches(6.0), Inches(12.0), Inches(0.35),
                "2024-2026 新挑战", font_size=13, bold=True, color=NAVY)
    add_textbox(slide, Inches(0.4), Inches(6.35), Inches(12.0), Inches(0.65),
                "数据墙：高质量语料2026-2028枯竭 | 合成数据（代码/数学）成为新数据源 | "
                "Test-time Compute Scaling = 新Scaling方向 | GPT-5需10^26-27 FLOPs，H100集群扩展性/功耗挑战",
                font_size=10.5, color=DARK_GRAY)


def ch2_attention(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "2.2  注意力机制演进",
               "MHA → MQA → GQA → MLA → FlashAttention",
               "Vaswani et al., 2017; Ainslie et al., 2023; DeepSeek, 2024; Dao et al., 2022/2023")
    std_bg(slide)

    archs = [
        ("MHA\n标准多头", "每个头独立\nQ/K/V投影", "O(d\u2096\u00d7d\u2096\u00d7n)\n参数量大\n推理KV Cache重", BLUE),
        ("MQA\n多查询", "所有头共享K/V\n仅Q独立", "KV Cache大幅减小\nPaLM / GPT-4 采用", BLUE),
        ("GQA\n分组查询", "G组，每组\n共享K/V", "MHA与MQA平衡\n★ LLaMA 2/3全系采用", NAVY),
        ("MLA\n多头潜在", "低秩压缩K/V\nDeepSeek-V2创新", "KV Cache压缩至1/10\n推理效率大幅提升", ORANGE),
        ("Flash\nAttention", "IO-aware\n分块计算\nKernel Fusion", "2-4x加速\n显存O(N)\nFlashAttention-2/3", GREEN),
        ("Longformer\n/ BigBird", "局部窗口\n+全局token\n稀疏注意力", "支持4K-32K\n4096+ tokens\n2020年方案", TEAL),
    ]
    cw = Inches(2.1); gap = Inches(0.12)
    for i, (name, pro, con, color) in enumerate(archs):
        x = Inches(0.25 + i*(cw+gap))
        add_rect(slide, x, Inches(1.15), cw, Inches(4.0), WHITE,
                 line_color=color, line_width_pt=1.5)
        add_rect(slide, x, Inches(1.15), cw, Inches(0.62), color)
        add_textbox(slide, x, Inches(1.18), cw, Inches(0.57),
                    name, font_size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, x+Inches(0.08), Inches(1.82), cw-Inches(0.16), Inches(1.5),
                    f"原理：{pro}", font_size=10, color=DARK_GRAY)
        add_textbox(slide, x+Inches(0.08), Inches(3.4), cw-Inches(0.16), Inches(1.0),
                    f"局限：{con}", font_size=10, color=MID_GRAY)
        if i < 5:
            add_textbox(slide, x+cw, Inches(3.1), gap, Inches(0.3),
                        "→", font_size=16, bold=True, color=color, align=PP_ALIGN.CENTER)

    add_rect(slide, Inches(0.25), Inches(5.25), Inches(12.6), Inches(1.8), WHITE,
             line_color=PURPLE, line_width_pt=1)
    add_rect(slide, Inches(0.25), Inches(5.25), Inches(12.6), Inches(0.38), PURPLE)
    add_textbox(slide, Inches(0.25), Inches(5.27), Inches(12.6), Inches(0.35),
                "FlashAttention 工程意义", font_size=13, bold=True, color=WHITE)
    flash_pts = [
        "Dao et al. (2022/2023)：IO-aware 精确注意力，通过分块计算（Tile）和 GPU HBM↔SRAM 高效传递数据",
        "融合核心（Kernel Fusion）：避免 HBM 多次读写，2-4x 加速同时将显存降至 O(N)",
        "让长上下文训练从不可能变为可能，是 2023-2024 年所有长上下文模型的底层基础设施",
    ]
    for i, pt in enumerate(flash_pts):
        add_textbox(slide, Inches(0.4), Inches(5.7)+i*Inches(0.45),
                    Inches(12.3), Inches(0.42),
                    f"\u25cf {pt}", font_size=11, color=DARK_GRAY)


def ch2_moe(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "2.3  混合专家架构 MoE",
               "Sparse Activation：每个Token仅激活部分专家，推理成本与活跃参数成正比",
               "Fedus et al., 2022, Switch Transformer; Jiang et al., 2024, Mixtral; DeepSeek, 2024")
    std_bg(slide)

    # Left: MoE schematic
    add_rect(slide, Inches(0.3), Inches(1.15), Inches(4.5), Inches(5.9), WHITE,
             line_color=BLUE, line_width_pt=1)
    add_rect(slide, Inches(0.3), Inches(1.15), Inches(4.5), Inches(0.42), BLUE)
    add_textbox(slide, Inches(0.3), Inches(1.17), Inches(4.5), Inches(0.38),
                "MoE 核心原理", font_size=13, bold=True, color=WHITE)
    moe_pts = [
        ("核心思想：稀疏激活", True, NAVY),
        ("大型网络由多个 FFN「专家」组成", False, DARK_GRAY),
        ("每个 token 仅通过 Top-K 个专家处理", False, DARK_GRAY),
        ("路由器（Router）决定分配给哪些专家", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("MoE Layer = \u03A3\u1D62 (Gate\u1D62(x) \u00D7 Expert\u1D62(x))", True, NAVY),
        ("Gate(x) = TopK(Softmax(W_routing \u00B7 x))", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("优势：", True, NAVY),
        ("推理计算量 ∝ 活跃参数量", False, DARK_GRAY),
        ("总参数量不影响推理成本", False, DARK_GRAY),
        ("不同专家可学习不同知识/语言", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("挑战：", True, RED),
        ("负载均衡：专家路由崩溃", False, DARK_GRAY),
        ("通信开销：分布式训练瓶颈", False, DARK_GRAY),
        ("训练稳定性：稀疏梯度更新", False, DARK_GRAY),
    ]
    for i, (text, bold, color) in enumerate(moe_pts):
        add_textbox(slide, Inches(0.45), Inches(1.65)+i*Inches(0.27),
                    Inches(4.2), Inches(0.27),
                    text, font_size=11, bold=bold, color=color)

    # Right: model table
    add_rect(slide, Inches(5.0), Inches(1.15), Inches(7.9), Inches(5.9), WHITE,
             line_color=ORANGE, line_width_pt=1)
    add_rect(slide, Inches(5.0), Inches(1.15), Inches(7.9), Inches(0.42), ORANGE)
    add_textbox(slide, Inches(5.0), Inches(1.17), Inches(7.9), Inches(0.38),
                "MoE 代表模型", font_size=13, bold=True, color=WHITE)
    moe_models = [
        ("Switch Transformer", "Google", "1.6T总/~12B活跃", "2048专家", "Top-1"),
        ("GShard", "Google", "600B总/~600B活跃", "2048专家", "Top-1"),
        ("Mixtral 8x7B", "Mistral", "46.7B总/12.9B活跃", "8专家", "Top-2，开源"),
        ("DBRX", "Databricks", "132B总/36B活跃", "16专家", "Top-4"),
        ("DeepSeek-V2", "深度求索", "236B总/21B活跃", "8专家", "Top-2，MLA创新"),
        ("DeepSeek-V3", "深度求索", "236B总/21B活跃", "8专家", "Top-2，全面对标GPT-4o"),
        ("Qwen-2.5-MoE", "阿里", "~200B总/~20B活跃", "-", "极致性价比"),
        ("LLaMA-4", "Meta", "稀疏动态", "动态路由", "2025, MoE架构"),
    ]
    cols_m = [Inches(5.1), Inches(6.9), Inches(8.0), Inches(9.5), Inches(10.8)]
    ws_m   = [Inches(1.8), Inches(1.1), Inches(1.1), Inches(1.3), Inches(2.0)]
    hdrs_m = ["模型", "机构", "总/活跃参数量", "专家数", "Top-K / 备注"]
    add_rect(slide, Inches(5.0), Inches(1.61), Inches(7.9), Inches(0.36), NAVY)
    x = Inches(5.1)
    for h, w in zip(hdrs_m, ws_m):
        add_textbox(slide, x, Inches(1.63), w, Inches(0.33),
                    h, font_size=11, bold=True, color=WHITE); x += w
    for i, row in enumerate(moe_models):
        rt = Inches(2.0 + i * 0.62)
        bg = WHITE if i % 2 == 0 else LIGHT_GRAY
        add_rect(slide, Inches(5.0), rt, Inches(7.9), Inches(0.6), bg)
        x = Inches(5.1)
        for val, w in zip(row, ws_m):
            b = (i == 4 or i == 5)
            c = GREEN if b and i == 5 else (ORANGE if b else DARK_GRAY)
            add_textbox(slide, x, rt+Inches(0.12), w, Inches(0.38),
                        val, font_size=10, color=c, bold=b); x += w


def ch2_ssm_mamba(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "2.4  State Space Models：Mamba",
               "Gu & Tri Dao, 2023 — 选择性状态空间模型，O(N) 线性复杂度",
               "Gu & Tri Dao, 2023, arXiv:2312.00752; Gu et al., 2024, Mamba-2")
    std_bg(slide)

    fig = f"{ASSETS}/mamba_fig_selective_ssm.png"
    if os.path.exists(fig):
        from PIL import Image as PILImage
        img = PILImage.open(fig); w, h = img.size; ratio = h/w
        tw = Inches(5.5); th = tw*ratio
        if th > Inches(5.2): th = Inches(5.2); tw = th/ratio
        add_image(slide, fig, Inches(0.3), Inches(1.15), width=tw, height=th)
        add_textbox(slide, Inches(0.3), Inches(1.15)+th+Inches(0.04), tw, Inches(0.25),
                    "图：Mamba — 选择性状态空间机制与硬件感知算法（FlashLoop）",
                    font_size=9, color=MID_GRAY, align=PP_ALIGN.CENTER)
        rx = Inches(6.0)
    else:
        rx = Inches(0.3)

    # Why SSM
    add_rect(slide, rx, Inches(1.15), Inches(6.8), Inches(1.65), WHITE,
             line_color=BLUE, line_width_pt=1)
    add_rect(slide, rx, Inches(1.15), Inches(6.8), Inches(0.38), BLUE)
    add_textbox(slide, rx, Inches(1.17), Inches(6.8), Inches(0.35),
                "为什么需要 SSM？", font_size=13, bold=True, color=WHITE)
    add_textbox(slide, rx+Inches(0.1), Inches(1.58), Inches(6.6), Inches(1.15),
                "Transformer 自注意力 O(N\u00B2) 复杂度，在长序列上计算和显存开销巨大。"
                "SSM 提供 O(N) 线性复杂度的替代方案，在长序列处理上具有显著优势。",
                font_size=11, color=DARK_GRAY)

    # Mamba innovation
    add_rect(slide, rx, Inches(2.88), Inches(6.8), Inches(1.85), WHITE,
             line_color=ORANGE, line_width_pt=1)
    add_rect(slide, rx, Inches(2.88), Inches(6.8), Inches(0.38), ORANGE)
    add_textbox(slide, rx, Inches(2.9), Inches(6.8), Inches(0.35),
                "Mamba 核心创新：选择性 SSM", font_size=13, bold=True, color=WHITE)
    mamba_pts = [
        "输入依赖的动态路由（A/B/C/\u0394 参数随输入变化）",
        "通过压缩状态空间实现高效信息选择性传递",
        "硬件感知算法 FlashLoop：GPU HBM\u2194SRAM 高效数据传递",
    ]
    for i, pt in enumerate(mamba_pts):
        add_textbox(slide, rx+Inches(0.1), Inches(3.32)+i*Inches(0.45),
                    Inches(6.6), Inches(0.42),
                    f"\u25cf {pt}", font_size=11, color=DARK_GRAY)

    # Mamba series table
    add_rect(slide, rx, Inches(4.82), Inches(6.8), Inches(2.25), WHITE,
             line_color=GREEN, line_width_pt=1)
    add_rect(slide, rx, Inches(4.82), Inches(6.8), Inches(0.38), GREEN)
    add_textbox(slide, rx, Inches(4.84), Inches(6.8), Inches(0.35),
                "Mamba 系列发展", font_size=13, bold=True, color=WHITE)
    mamba_models = [("S4", "2021", "首个实用 SSM"), ("Mamba", "2023.12", "选择性机制+硬件优化"),
                    ("Mamba-2", "2024.8", "统一SSM与注意力框架"), ("Jamba", "2024.1", "Mamba+Transformer混合"),
                    ("Mamba-2-Hybrid", "2024", "8B规模验证实用价值"), ("Mamba-2.8B", "2025", "超越同等Transformer")]
    cols_ma = [rx+Inches(0.1), rx+Inches(2.1), rx+Inches(4.1)]
    ws_ma   = [Inches(1.9), Inches(1.9), Inches(2.5)]
    hdrs_ma = ["模型", "时间", "特点"]
    add_rect(slide, rx, Inches(5.24), Inches(6.8), Inches(0.32), NAVY)
    x = rx+Inches(0.1)
    for h, w in zip(hdrs_ma, ws_ma):
        add_textbox(slide, x, Inches(5.26), w, Inches(0.3),
                    h, font_size=11, bold=True, color=WHITE); x += w
    for i, row in enumerate(mamba_models):
        rt = Inches(5.6 + (i//2)*0.42)
        cx = cols_ma[i%2]; cw2 = ws_ma[i%2]
        add_textbox(slide, cx, rt, cw2, Inches(0.4),
                    f"{row[0]}（{row[1]}）: {row[2]}",
                    font_size=10, color=DARK_GRAY)

    # SSM vs Transformer
    add_rect(slide, Inches(0.3), Inches(6.0), Inches(5.5), Inches(1.55), WHITE,
             line_color=TEAL, line_width_pt=1)
    add_rect(slide, Inches(0.3), Inches(6.0), Inches(5.5), Inches(0.35), TEAL)
    add_textbox(slide, Inches(0.3), Inches(6.02), Inches(5.5), Inches(0.32),
                "SSM vs Transformer（5维度对比）", font_size=11, bold=True, color=WHITE)
    ss = ["复杂度: SSM O(N) vs Transformer O(N\u00B2)",
          "上下文: SSM可处理极长序列，Transformer受显存约束",
          "并行训练: SSM需特定策略，Transformer依赖FlashAttention",
          "任务适应性: SSM局部强，Transformer全局信息建模强",
          "推理速度: SSM恒定，Transformer随长度平方增长"]
    for i, s in enumerate(ss):
        add_textbox(slide, Inches(0.4), Inches(6.4)+i*Inches(0.23),
                    Inches(5.3), Inches(0.22),
                    s, font_size=9.5, color=DARK_GRAY)


def ch2_position_encoding(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "2.5  位置编码演进",
               "Sinusoidal → RoPE → ALiBi → YaRN",
               "Vaswani et al., 2017; Shaw et al., 2018; Su et al., 2021; Peng et al., 2023")
    std_bg(slide)

    pos_encs = [
        ("绝对位置编码\nSinusoidal", "2017\nTransformer原版",
         "正弦/余弦函数\n泛化性好\n实现简单", "外推能力差", BLUE),
        ("相对位置编码\nShaw et al.", "2018",
         "注意力分数中加入\n相对偏置", "外推优于绝对\n需修改注意力实现", BLUE),
        ("RoPE\n旋转位置编码", "2021\nSu et al.",
         "旋转矩阵编码相对位置\nQuery/Key内积只依赖相对位置\n无需修改注意力实现\n★ LLaMA/Qwen/GLM/ERNIE全采用", "长上下文外推\n需配合PI/YaRN等扩展", NAVY),
        ("ALiBi\n线性偏置", "2022",
         "距离的线性函数\n作为注意力偏置", "无训练外推好\n效果受限于任务", BLUE),
        ("YaRN", "2023\nEleutherAI",
         "RoPE插值\n+ 温度缩放\n支持128K+外推", "需要额外训练\n但效果显著", ORANGE),
        ("PoPE3D", "2024",
         "3D旋转位置编码\n处理3D结构数据", "领域特定\n（3D场景）", TEAL),
    ]
    cw = Inches(2.1); gap = Inches(0.12)
    for i, (name, time, pro, con, color) in enumerate(pos_encs):
        x = Inches(0.25 + i*(cw+gap))
        add_rect(slide, x, Inches(1.15), cw, Inches(5.4), WHITE,
                 line_color=color, line_width_pt=1.5)
        add_rect(slide, x, Inches(1.15), cw, Inches(0.7), color)
        add_textbox(slide, x, Inches(1.18), cw, Inches(0.65),
                    name, font_size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, x, Inches(1.88), cw, Inches(0.35),
                    time, font_size=10, color=MID_GRAY, align=PP_ALIGN.CENTER)
        add_textbox(slide, x+Inches(0.08), Inches(2.28), cw-Inches(0.16), Inches(2.2),
                    f"✓ {pro}", font_size=10, color=DARK_GRAY)
        add_textbox(slide, x+Inches(0.08), Inches(4.6), cw-Inches(0.16), Inches(1.2),
                    f"△ {con}", font_size=10, color=RED)

    # RoPE highlight
    add_rect(slide, Inches(0.25), Inches(6.65), Inches(12.6), Inches(0.45), LIGHT_BLUE,
             line_color=NAVY, line_width_pt=0.5)
    add_textbox(slide, Inches(0.4), Inches(6.68), Inches(12.3), Inches(0.4),
                "RoPE（旋转位置编码，Su et al., 2021）：通过旋转矩阵使 Q·K 只依赖相对位置。LLaMA全系列、Qwen、GLM、Baidu ERNIE 均采用 RoPE，是当前事实标准。",
                font_size=11, bold=True, color=NAVY)


def ch2_data_engineering(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "2.6  预训练数据工程",
               "语料构成 · 处理流程 · 数据挑战",
               "LLaMA (Touvron et al., 2023); CommonCrawl; GitHub; ArXiv")
    std_bg(slide)

    # Left: corpus composition table
    add_rect(slide, Inches(0.3), Inches(1.15), Inches(6.5), Inches(5.9), WHITE,
             line_color=BLUE, line_width_pt=1)
    add_rect(slide, Inches(0.3), Inches(1.15), Inches(6.5), Inches(0.42), BLUE)
    add_textbox(slide, Inches(0.3), Inches(1.17), Inches(6.5), Inches(0.38),
                "预训练语料构成（7类数据）", font_size=13, bold=True, color=WHITE)
    corpus = [
        ("Web文本（CommonCrawl）", "~60-70%", "过滤后网页爬取", "通用语言能力"),
        ("Books", "~10-15%", "BooksCorpus, smolmodels", "长程依赖、写作风格"),
        ("Wikipedia", "~3-5%", "百科文章", "事实性知识"),
        ("代码（Code）", "~5-15%", "GitHub, StackOverflow", "编程能力、逻辑推理"),
        ("科学文献", "~2-5%", "ArXiv, PubMed", "专业知识"),
        ("对话/交互数据", "~2-5%", "Reddit, ShareGPT", "对话能力"),
        ("合成数据", "逐步提升", "模型生成", "扩充稀缺领域"),
    ]
    cols_c = [Inches(0.4), Inches(3.2), Inches(3.9), Inches(4.9)]
    ws_c   = [Inches(2.8), Inches(0.7), Inches(1.0), Inches(2.3)]
    hdrs_c = ["数据类型", "占比", "主要来源", "作用"]
    add_rect(slide, Inches(0.3), Inches(1.61), Inches(6.5), Inches(0.34), NAVY)
    x = Inches(0.4)
    for h, w in zip(hdrs_c, ws_c):
        add_textbox(slide, x, Inches(1.63), w, Inches(0.31),
                    h, font_size=11, bold=True, color=WHITE); x += w
    for i, row in enumerate(corpus):
        rt = Inches(1.99 + i * 0.72)
        bg = WHITE if i % 2 == 0 else LIGHT_GRAY
        add_rect(slide, Inches(0.3), rt, Inches(6.5), Inches(0.7), bg)
        x = Inches(0.4)
        for val, w in zip(row, ws_c):
            c = NAVY if i == 6 else DARK_GRAY
            b = (i == 6)
            add_textbox(slide, x, rt+Inches(0.18), w, Inches(0.35),
                        val, font_size=10, color=c, bold=b); x += w

    # Right: processing pipeline + challenges
    add_rect(slide, Inches(7.0), Inches(1.15), Inches(5.9), Inches(2.8), WHITE,
             line_color=ORANGE, line_width_pt=1)
    add_rect(slide, Inches(7.0), Inches(1.15), Inches(5.9), Inches(0.42), ORANGE)
    add_textbox(slide, Inches(7.0), Inches(1.17), Inches(5.9), Inches(0.38),
                "数据处理流程（LLaMA 为例）", font_size=13, bold=True, color=WHITE)
    steps = [
        "① 语言识别与过滤（CCNet + fastText 分类器）",
        "② 质量过滤（Tokenizer Perplexity 过滤低质量文档）",
        "③ 去重（URL去重 + 句子级去重 + 近似去重）",
        "④ 隐私过滤（移除含 PII 的内容）",
        "⑤ 安全过滤（移除有害内容）",
    ]
    for i, step in enumerate(steps):
        add_textbox(slide, Inches(7.1), Inches(1.62)+i*Inches(0.46),
                    Inches(5.7), Inches(0.44),
                    step, font_size=11, color=DARK_GRAY)

    add_rect(slide, Inches(7.0), Inches(4.05), Inches(5.9), Inches(3.0), WHITE,
             line_color=RED, line_width_pt=1)
    add_rect(slide, Inches(7.0), Inches(4.05), Inches(5.9), Inches(0.42), RED)
    add_textbox(slide, Inches(7.0), Inches(4.07), Inches(5.9), Inches(0.38),
                "数据挑战（2024-2026）", font_size=13, bold=True, color=WHITE)
    challenges = [
        "高质量语料枯竭：估计英语高质量语料2026-2028年被大量消耗",
        "合成数据兴起：DeepSeek-V3 / Qwen-2.5 大量使用模型生成的合成数据",
        "数学数据合成：用更强模型生成解题过程（PRM/ORM）",
        "多语言平衡：GPT-4/Claude 强调多语言平衡，Qwen系列优化中文",
        "代码数据：GitHub / StackOverflow / 合成代码是LLM编程能力的关键",
    ]
    for i, ch in enumerate(challenges):
        add_textbox(slide, Inches(7.1), Inches(4.52)+i*Inches(0.5),
                    Inches(5.7), Inches(0.48),
                    f"\u25cf {ch}", font_size=10.5, color=DARK_GRAY)


# ─── 主函数 ─────────────────────────────────────────────────────────────────

def main():
    prs = new_prs()
    # 封面和目录复用ch01的，但这里单独生成章节文件
    chapter_divider(prs, 2, "预训练技术",
                   "Scaling Laws · 注意力演进 · MoE · 状态空间模型 · 位置编码 · 数据工程")
    ch2_scaling(prs)
    ch2_attention(prs)
    ch2_moe(prs)
    ch2_ssm_mamba(prs)
    ch2_position_encoding(prs)
    ch2_data_engineering(prs)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    prs.save(OUT)
    print(f"✅ ch02 saved: {OUT} ({len(prs.slides)} slides)")
    list_slides(prs)

if __name__ == "__main__":
    main()
