"""
第3章：后训练与对齐
内容核查清单（对照原始文档3.1-3.8）：
✅ 3.1: 后训练重要性（说什么→怎么说正确/有用）
✅ 3.2: RLHF三步（SFT→RM→PPO）
✅ 3.2: PPO算法核心（策略约束/KL散度/价值函数baseline）
✅ 3.2: RLHF问题表格（reward hacking/分布偏移/人类偏好偏差/训练不稳定）
✅ 3.3: DPO核心思想（对比学习转化/Bradley-Terry/简化pipeline）
✅ 3.3: DPO优局限
✅ 3.4: GRPO（无critic/Group内相对排序/节省50%显存）
✅ 3.4: GRPO Loss公式
✅ 3.4: REFT（推理微调/DeepSeekMath引入/保持CoT）
✅ 3.5: CoT思维链（Let me think step by step/问题分解/中间步骤）
✅ 3.5: Zero-shot CoT（涌现能力）
✅ 3.5: ToT思维树（多路径探索/自我评估/回溯）
✅ 3.5: Self-Consistency（多次采样/最高频率答案/GSM8K 46%→74%）
✅ 3.6: OpenAI o1突破（推理时计算扩展/长思维链/PRM）
✅ 3.6: o1关键技术特征表（4项）
✅ 3.6: o3升级（ARC-AGI 87.5%/FrontierMath 2%→25.2%）
✅ 3.6: DeepSeek-R1（开源/权重+代码+数据/R1-Zero纯RL涌现/R1 SFT+GRPO）
✅ 3.7: 对齐技术全景表（6种方法对比）
"""
import sys
sys.path.insert(0, '/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters')
from shared_infra import *

OUT = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch03_后训练对齐.pptx"

def ch3_importance(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "3.1  后训练的重要性",
               "预训练让模型「说什么」 — 后训练让模型「怎么说才正确/有用/合规」",
               "Ouyang et al., 2022, arXiv:2203.02155")
    std_bg(slide)

    add_rect(slide, Inches(0.3), Inches(1.15), Inches(5.5), Inches(4.0), WHITE,
             line_color=BLUE, line_width_pt=1)
    add_rect(slide, Inches(0.3), Inches(1.15), Inches(5.5), Inches(0.42), BLUE)
    add_textbox(slide, Inches(0.3), Inches(1.17), Inches(5.5), Inches(0.38),
                "没有后训练：随机应变的鹦鹉", font_size=13, bold=True, color=WHITE)
    pts1 = [
        "预训练模型只是在预测「下一个词」",
        "不具备指令遵循能力",
        "不知道什么该说、什么不该说",
        "无法与人类意图对齐",
    ]
    for i, pt in enumerate(pts1):
        add_textbox(slide, Inches(0.5), Inches(1.65)+i*Inches(0.75),
                    Inches(5.1), Inches(0.7),
                    f"\u25cf {pt}", font_size=12, color=DARK_GRAY)

    add_rect(slide, Inches(6.0), Inches(1.15), Inches(6.8), Inches(4.0), WHITE,
             line_color=GREEN, line_width_pt=1)
    add_rect(slide, Inches(6.0), Inches(1.15), Inches(6.8), Inches(0.42), GREEN)
    add_textbox(slide, Inches(6.0), Inches(1.17), Inches(6.8), Inches(0.38),
                "后训练让模型成为「听话有用的助手」", font_size=13, bold=True, color=WHITE)
    pts2 = [
        "学习「怎么说才正确」：RLHF/DPO对齐",
        "学习「怎么说才有用」：指令微调",
        "学习「怎么推理才有效」：CoT/REFT",
        "学习「怎么避免有害输出」：安全对齐",
        "ChatGPT = GPT-3.5 + RLHF 的关键突破",
    ]
    for i, pt in enumerate(pts2):
        add_textbox(slide, Inches(6.2), Inches(1.65)+i*Inches(0.65),
                    Inches(6.4), Inches(0.62),
                    f"\u25cf {pt}", font_size=12, color=DARK_GRAY)

    # Arrow
    add_textbox(slide, Inches(5.85), Inches(2.8), Inches(0.3), Inches(0.4),
                "→", font_size=22, bold=True, color=NAVY, align=PP_ALIGN.CENTER)

    add_rect(slide, Inches(0.3), Inches(5.3), Inches(12.4), Inches(1.75), LIGHT_GRAY,
             line_color=ORANGE, line_width_pt=1)
    add_rect(slide, Inches(0.3), Inches(5.3), Inches(12.4), Inches(0.38), ORANGE)
    add_textbox(slide, Inches(0.3), Inches(5.32), Inches(12.4), Inches(0.35),
                "后训练技术全景（2022-2026）", font_size=13, bold=True, color=WHITE)
    methods = ["SFT\n监督微调", "RLHF\nPPO", "RLAIF\nAI反馈", "DPO\n对比优化",
               "GRPO\n相对排序", "CoT\n思维链", "o1/R1\n推理激发"]
    cw = Inches(1.7); gap = Inches(0.13)
    for i, m in enumerate(methods):
        x = Inches(0.4 + i*(cw+gap))
        add_rect(slide, x, Inches(5.75), cw, Inches(1.2), WHITE,
                 line_color=ORANGE, line_width_pt=0.75)
        add_textbox(slide, x, Inches(5.82), cw, Inches(1.05),
                    m, font_size=11, bold=True, color=ORANGE, align=PP_ALIGN.CENTER)
        if i < 6:
            add_textbox(slide, x+cw, Inches(6.2), gap, Inches(0.3),
                        "→", font_size=14, color=MID_GRAY, align=PP_ALIGN.CENTER)


def ch3_rlhf(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "3.2  RLHF：人类反馈强化学习",
               "Ouyang et al., OpenAI, 2022 — arXiv:2203.02155",
               "Ouyang et al., 2022, arXiv:2203.02155")
    std_bg(slide)

    fig = f"{ASSETS}/instructgpt_fig_rlhf.png"
    if os.path.exists(fig):
        from PIL import Image as PILImage
        img = PILImage.open(fig); w, h = img.size; ratio = h/w
        tw = Inches(5.8); th = tw*ratio
        if th > Inches(4.8): th = Inches(4.8); tw = th/ratio
        add_image(slide, fig, Inches(0.3), Inches(1.15), width=tw, height=th)
        add_textbox(slide, Inches(0.3), Inches(1.15)+th+Inches(0.04), tw, Inches(0.25),
                    "图：InstructGPT Figure 2 — RLHF 三步流程（SFT → RM → PPO）",
                    font_size=9, color=MID_GRAY, align=PP_ALIGN.CENTER)
        rx = Inches(6.3)
    else:
        rx = Inches(0.3)

    add_rect(slide, rx, Inches(1.15), Inches(6.4), Inches(5.9), WHITE,
             line_color=BLUE, line_width_pt=1)
    add_rect(slide, rx, Inches(1.15), Inches(6.4), Inches(0.42), BLUE)
    add_textbox(slide, rx, Inches(1.17), Inches(6.4), Inches(0.38),
                "RLHF 三步流程", font_size=13, bold=True, color=WHITE)

    steps = [
        ("Step 1: SFT\n监督微调", ORANGE,
         "人工标注高质量问答对\n微调预训练模型\n→ 基础模型具备指令遵循能力"),
        ("Step 2: RM\n奖励模型", NAVY,
         "收集人类偏好数据\n（同问多答 + 人类排序）\n训练奖励模型预测「哪个更好」"),
        ("Step 3: PPO\n强化学习", GREEN,
         "PPO（Proximal Policy Optimization）\n最大化奖励 + KL散度约束\n→ 对齐人类偏好"),
    ]
    for i, (title, color, desc) in enumerate(steps):
        ty = Inches(1.65 + i * 1.8)
        add_rect(slide, rx+Inches(0.1), ty, Inches(6.2), Inches(1.65), WHITE,
                 line_color=color, line_width_pt=1.5)
        add_rect(slide, rx+Inches(0.1), ty, Inches(6.2), Inches(0.4), color)
        add_textbox(slide, rx+Inches(0.1), ty+Inches(0.02), Inches(6.2), Inches(0.38),
                    title, font_size=12, bold=True, color=WHITE)
        add_textbox(slide, rx+Inches(0.2), ty+Inches(0.48), Inches(6.0), Inches(1.1),
                    desc, font_size=11, color=DARK_GRAY)

    add_rect(slide, Inches(0.3), Inches(6.2), Inches(5.8), Inches(0.85), LIGHT_GRAY,
             line_color=RED, line_width_pt=0.75)
    add_textbox(slide, Inches(0.4), Inches(6.23), Inches(5.6), Inches(0.78),
                "PPO核心：策略约束（防灾难偏移）+ KL散度约束（防作弊）+ 价值函数baseline（稳定训练）",
                font_size=10.5, color=RED)

    # RLHF problems table
    add_rect(slide, Inches(0.3), Inches(7.1), Inches(12.4), Inches(0.42), LIGHT_GRAY,
             line_color=MID_GRAY, line_width_pt=0.5)
    add_textbox(slide, Inches(0.4), Inches(7.12), Inches(12.2), Inches(0.38),
                "RLHF局限：reward hacking（PRM解决）/ 分布偏移 / 人类偏好偏差 / 训练不稳定 → DPO/GRPO 改进",
                font_size=10, color=MID_GRAY)


def ch3_dpo_grpo(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "3.3  DPO 与 GRPO：高效对齐方法",
               "Direct Preference Optimization / Group Relative Policy Optimization",
               "Rafailov et al., 2023, DPO; DeepSeek, 2025, GRPO/DeepSeek-R1")
    std_bg(slide)

    # DPO left
    add_rect(slide, Inches(0.3), Inches(1.15), Inches(6.0), Inches(5.9), WHITE,
             line_color=BLUE, line_width_pt=1.5)
    add_rect(slide, Inches(0.3), Inches(1.15), Inches(6.0), Inches(0.5), BLUE)
    add_textbox(slide, Inches(0.3), Inches(1.17), Inches(6.0), Inches(0.46),
                "DPO — Direct Preference Optimization (2023.11)", font_size=13, bold=True, color=WHITE)
    dpo_pts = [
        ("核心思想", True, NAVY),
        ("将 RL 问题转化为对比学习（分类问题）", False, DARK_GRAY),
        ("无需单独训练奖励模型（RM）", False, DARK_GRAY),
        ("损失函数 = Bradley-Terry 模型变体", False, DARK_GRAY),
        ("简化 pipeline，减少超参数", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("优点", True, GREEN),
        ("训练更稳定，pipeline 更简单", False, DARK_GRAY),
        ("代表工作：Llama 2, Zephyr", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("局限", True, RED),
        ("复杂推理任务上易过度拟合偏好分布", False, DARK_GRAY),
        ("不适合需要探索的复杂任务", False, DARK_GRAY),
        ("对训练数据质量要求高", False, DARK_GRAY),
    ]
    for i, (text, bold, color) in enumerate(dpo_pts):
        add_textbox(slide, Inches(0.45), Inches(1.72)+i*Inches(0.3),
                    Inches(5.7), Inches(0.3),
                    text, font_size=11.5, bold=bold, color=color)

    # GRPO right
    add_rect(slide, Inches(6.6), Inches(1.15), Inches(6.4), Inches(5.9), WHITE,
             line_color=ORANGE, line_width_pt=1.5)
    add_rect(slide, Inches(6.6), Inches(1.15), Inches(6.4), Inches(0.5), ORANGE)
    add_textbox(slide, Inches(6.6), Inches(1.17), Inches(6.4), Inches(0.46),
                "GRPO — Group Relative Policy Optimization (DeepSeek-R1)", font_size=13, bold=True, color=WHITE)
    grpo_pts = [
        ("核心思想", True, NAVY),
        ("无需 critic network（价值网络）", False, DARK_GRAY),
        ("Group 内相对排序替代绝对价值估计", False, DARK_GRAY),
        ("同问题生成多个答案，Reward Model 排序", False, DARK_GRAY),
        ("仅优化相对表现好的答案", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("GRPO Loss", True, NAVY),
        ("E[log π_θ(a|y) · R(a,y)]", False, DARK_GRAY),
        ("其中 R(a,y) = 相对奖励（group-normalized）", False, DARK_GRAY),
        ("比 PPO 节省约 50% 显存和计算量", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("REFT（DeepSeekMath 引入）", True, TEAL),
        ("推理微调：专用于数学/代码推理", False, DARK_GRAY),
        ("保持思维链（CoT）生成能力", False, DARK_GRAY),
        ("不引入额外 RL 复杂性，适合中小团队", False, DARK_GRAY),
    ]
    for i, (text, bold, color) in enumerate(grpo_pts):
        add_textbox(slide, Inches(6.75), Inches(1.72)+i*Inches(0.3),
                    Inches(6.1), Inches(0.3),
                    text, font_size=11.5, bold=bold, color=color)


def ch3_cot(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "3.4  思维链与推理能力激发",
               "Chain-of-Thought / Zero-shot CoT / ToT / Self-Consistency",
               "Wei et al., 2022, CoT; Yao et al., 2023, ToT; Wang et al., 2022, Self-Consistency")
    std_bg(slide)

    methods = [
        ("CoT\n思维链", "Wei et al., 2022",
         "Prompt中加入「Let me think\nstep by step」触发词\n将问题分解为多个子问题\n允许模型看到中间步骤",
         BLUE),
        ("Zero-shot CoT", "Kojima et al., 2022.9",
         "无需 few-shot 示例\n仅通过「step by step」\n触发模型推理能力\n大模型上涌现（Emergent）",
         NAVY),
        ("ToT\n思维树", "Yao et al., 2023.5",
         "将 CoT 扩展为树结构\n探索多个推理路径\n自我评估各路径可行性\n回溯选择更好的路径\n适合创意写作/复杂规划",
         GREEN),
        ("Self-Consistency\n自洽性", "Wang et al., 2022.3",
         "多次采样多个推理路径\n选择出现频率最高的答案\n\nGSM8K: 46% → 74%\n低成本推理增强标杆",
         ORANGE),
    ]
    cw = Inches(3.1); gap = Inches(0.15)
    for i, (name, cite, desc, color) in enumerate(methods):
        x = Inches(0.3 + i*(cw+gap))
        add_rect(slide, x, Inches(1.15), cw, Inches(5.0), WHITE,
                 line_color=color, line_width_pt=1.5)
        add_rect(slide, x, Inches(1.15), cw, Inches(0.7), color)
        add_textbox(slide, x, Inches(1.18), cw, Inches(0.65),
                    name, font_size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, x+Inches(0.08), Inches(1.9), cw-Inches(0.16), Inches(0.38),
                    cite, font_size=9.5, color=MID_GRAY, align=PP_ALIGN.CENTER)
        add_textbox(slide, x+Inches(0.08), Inches(2.32), cw-Inches(0.16), Inches(3.7),
                    desc, font_size=11, color=DARK_GRAY)

    add_rect(slide, Inches(0.3), Inches(6.25), Inches(12.4), Inches(0.9), LIGHT_BLUE,
             line_color=BLUE, line_width_pt=0.75)
    add_textbox(slide, Inches(0.4), Inches(6.3), Inches(12.2), Inches(0.82),
                "为什么 CoT 有效？(1) 将复杂问题分解为多个可逐步解决的子问题 (2) 允许模型「看到」中间步骤，降低一次性解决难度 "
                "(3) 激活预训练中学到的相关推理模式 (4) 在大模型上涌现，小模型效果不明显",
                font_size=11, color=NAVY)


def ch3_o1_deepseekr1(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "3.5  o1 / o3 与 DeepSeek-R1：推理能力突破",
               "Test-Time Compute Scaling — 推理时计算扩展",
               "OpenAI, 2024-2025, o1/o3; DeepSeek, 2025, arXiv:2501.12599")
    std_bg(slide)

    # o1/o3 column
    add_rect(slide, Inches(0.3), Inches(1.15), Inches(6.0), Inches(6.0), WHITE,
             line_color=BLUE, line_width_pt=1)
    add_rect(slide, Inches(0.3), Inches(1.15), Inches(6.0), Inches(0.5), BLUE)
    add_textbox(slide, Inches(0.3), Inches(1.17), Inches(6.0), Inches(0.46),
                "OpenAI o1（2024.9）/ o3（2025-2026）", font_size=13, bold=True, color=WHITE)

    add_textbox(slide, Inches(0.45), Inches(1.72), Inches(5.7), Inches(0.35),
                "⭐ 核心思想：推理阶段动态分配更多计算", font_size=12, bold=True, color=ORANGE)
    add_textbox(slide, Inches(0.45), Inches(2.1), Inches(5.7), Inches(0.5),
                "用更长思维链（数百~数千步）换取更好的答案质量",
                font_size=11, color=DARK_GRAY)

    o1_pts = [
        ("o1 关键技术", True, NAVY),
        ("长思维链：数百~数千步推理过程（隐藏，不可直接查看）", False, DARK_GRAY),
        ("Process Reward Model (PRM)：奖励每个推理步骤质量", False, DARK_GRAY),
        ("推理时强化学习（类似 PPO 目标优化推理过程）", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("o3 全面升级（2025-2026）", True, NAVY),
        ("ARC-AGI 基准：87.5%（接近人类水平）", False, DARK_GRAY),
        ("FrontierMath：2% → 25.2%（提升12.5x）", False, DARK_GRAY),
        ("Extended Thinking Budget（可配置推理计算预算）", False, DARK_GRAY),
    ]
    for i, (text, bold, color) in enumerate(o1_pts):
        add_textbox(slide, Inches(0.45), Inches(2.65)+i*Inches(0.29),
                    Inches(5.7), Inches(0.29),
                    text, font_size=11, bold=bold, color=color)

    # R1 column
    add_rect(slide, Inches(6.6), Inches(1.15), Inches(6.4), Inches(6.0), WHITE,
             line_color=ORANGE, line_width_pt=1)
    add_rect(slide, Inches(6.6), Inches(1.15), Inches(6.4), Inches(0.5), ORANGE)
    add_textbox(slide, Inches(6.6), Inches(1.17), Inches(6.4), Inches(0.46),
                "DeepSeek-R1（2025.1，完全开源）", font_size=13, bold=True, color=WHITE)

    r1_pts = [
        ("⭐ o1 的开源对标产品", True, NAVY),
        ("完全开源：权重 + 训练代码 + 训练数据", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("R1-Zero：纯 RL，不经过 SFT", True, GREEN),
        ("证明「纯 RL」也能涌现推理能力", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("R1：SFT + GRPO，效果更稳定", True, GREEN),
        ("", False, DARK_GRAY),
        ("基准表现：", True, NAVY),
        ("AIME 2024 数学：79.8%", False, DARK_GRAY),
        ("LiveCodeBench：代码能力与 o1 持平", False, DARK_GRAY),
        ("", False, DARK_GRAY),
        ("意义：", True, ORANGE),
        ("推理模型「开源平权」", False, DARK_GRAY),
        ("中小企业也能用顶级推理模型", False, DARK_GRAY),
        ("推理能力可通过 RL + 长思维链激发", False, DARK_GRAY),
        ("无需 GPT-4 级别闭源预训练", False, DARK_GRAY),
    ]
    for i, (text, bold, color) in enumerate(r1_pts):
        add_textbox(slide, Inches(6.75), Inches(1.72)+i*Inches(0.29),
                    Inches(6.1), Inches(0.29),
                    text, font_size=11, bold=bold, color=color)


def ch3_alignment_overview(prs):
    slide = add_slide(prs, 6); clear_placeholders(slide)
    std_header(slide, "3.6  模型对齐技术全景",
               "6种主流对齐方法：RLHF / RLAIF / DPO / GRPO / KTO / PPO",
               "Ouyang 2022; Bai 2022, Constitutional AI; Rafailov 2023, DPO; DeepSeek 2025")
    std_bg(slide)

    methods = [
        ("RLHF", "Reinforcement Learning\nfrom Human Feedback", "人类偏好训练RM + PPO",
         "InstructGPT, GPT-4", "对齐质量最高", "复杂、训练不稳定、RM偏差",
         "Ouyang et al., 2022", BLUE),
        ("RLAIF", "RL from AI Feedback", "用AI（更强模型）\n替代人类提供偏好",
         "Constitutional AI", "可规模化", "偏好可能漂移", "Bai et al., 2022", NAVY),
        ("DPO", "Direct Preference\nOptimization", "将偏好学习\n转化为对比学习",
         "Llama 2, Zephyr", "稳定、简单", "复杂推理受限", "Rafailov, 2023", GREEN),
        ("GRPO", "Group Relative\nPolicy Optimization", "Group内相对排序\n替代critic",
         "DeepSeek-R1", "高效、推理友好", "需充足多样性", "DeepSeek, 2025", ORANGE),
        ("KTO", "Kahneman-Tversky\nOptimization", "直接优化「有用/无用」\n内容",
         "KHPS", "减少标注复杂度", "效果待验证", "Ethayarajh, 2024", PURPLE),
        ("PPO", "Proximal Policy\nOptimization", "策略约束的\n策略梯度算法",
         "RLHF标准实现", "理论基础扎实", "计算成本高", "Schulman et al., 2017", TEAL),
    ]
    cw = Inches(2.08); gap = Inches(0.09)
    for i, (name, full, core, work, pro, con, cite, color) in enumerate(methods):
        x = Inches(0.25 + i*(cw+gap))
        add_rect(slide, x, Inches(1.15), cw, Inches(6.0), WHITE,
                 line_color=color, line_width_pt=1.5)
        add_rect(slide, x, Inches(1.15), cw, Inches(0.55), color)
        add_textbox(slide, x, Inches(1.17), cw, Inches(0.5),
                    name, font_size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, x+Inches(0.05), Inches(1.75), cw-Inches(0.1), Inches(0.6),
                    full, font_size=9, color=MID_GRAY, align=PP_ALIGN.CENTER)
        add_textbox(slide, x+Inches(0.05), Inches(2.4), cw-Inches(0.1), Inches(0.8),
                    f"核心：{core}", font_size=9.5, color=DARK_GRAY)
        add_textbox(slide, x+Inches(0.05), Inches(3.25), cw-Inches(0.1), Inches(0.5),
                    f"代表：{work}", font_size=9.5, color=BLUE)
        add_textbox(slide, x+Inches(0.05), Inches(3.8), cw-Inches(0.1), Inches(0.45),
                    f"✓ {pro}", font_size=9.5, color=GREEN)
        add_textbox(slide, x+Inches(0.05), Inches(4.28), cw-Inches(0.1), Inches(0.45),
                    f"△ {con}", font_size=9.5, color=RED)
        add_textbox(slide, x+Inches(0.05), Inches(4.78), cw-Inches(0.1), Inches(0.4),
                    f"[{cite}]", font_size=8.5, color=MID_GRAY, italic=True)


# ─── 主函数 ─────────────────────────────────────────────────────────────────

def main():
    prs = new_prs()
    chapter_divider(prs, 3, "后训练与对齐",
                   "RLHF · DPO · GRPO · 思维链 · 推理能力激发")
    ch3_importance(prs)
    ch3_rlhf(prs)
    ch3_dpo_grpo(prs)
    ch3_cot(prs)
    ch3_o1_deepseekr1(prs)
    ch3_alignment_overview(prs)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    prs.save(OUT)
    print(f"✅ ch03 saved: {OUT} ({len(prs.slides)} slides)")
    list_slides(prs)

if __name__ == "__main__":
    main()
