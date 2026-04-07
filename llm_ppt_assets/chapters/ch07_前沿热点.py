"""第7章：前沿热点"""
import sys
sys.path.insert(0, '/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters')
from shared_infra import *

OUT7 = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch07_前沿热点.pptx"
prs7 = new_prs()

chapter_divider(prs7, 7, "前沿热点与未来方向",
               "推理Scaling · 视频生成 · 世界模型 · 人形机器人 · AI Safety")

# 7.1 推理时计算扩展
slide = add_slide(prs7, 6); clear_placeholders(slide)
std_header(slide, "7.1  Test-Time Compute Scaling",
           "2025-2026年最重要的技术趋势之一",
           "OpenAI 2024 o1; OpenAI 2025 o3; DeepSeek 2025 R1")
std_bg(slide)
add_rect(slide, Inches(0.3), Inches(1.15), Inches(5.9), Inches(2.5), WHITE, line_color=BLUE, line_width_pt=1)
add_rect(slide, Inches(0.3), Inches(1.15), Inches(5.9), Inches(0.42), BLUE)
add_textbox(slide, Inches(0.3), Inches(1.17), Inches(5.9), Inches(0.38), "核心思想", font_size=13, bold=True, color=WHITE)
add_textbox(slide, Inches(0.45), Inches(1.65), Inches(5.6), Inches(0.8),
            "不再只scaling预训练阶段，\n而是同时scaling推理时的计算预算。\n用更长思维链（更多tokens）\n换取更好的答案质量。", font_size=12, color=DARK_GRAY)
add_textbox(slide, Inches(0.45), Inches(2.55), Inches(5.6), Inches(1.0),
            "Scaling定律从预训练延伸到推理阶段。\no1 / o3 / R1 的核心范式：\n推理阶段 = 可动态配置的计算资源。", font_size=11, bold=True, color=NAVY)

add_rect(slide, Inches(6.4), Inches(1.15), Inches(6.6), Inches(2.5), WHITE, line_color=ORANGE, line_width_pt=1)
add_rect(slide, Inches(6.4), Inches(1.15), Inches(6.6), Inches(0.42), ORANGE)
add_textbox(slide, Inches(6.4), Inches(1.17), Inches(6.6), Inches(0.38), "代表模型对比", font_size=13, bold=True, color=WHITE)
comp = [
    ("o1（2024.9）", "数百-数千步推理 | PRM步骤级奖励 | ARC-AGI ~87.5%", BLUE),
    ("o3（2025-2026）", "Extended Thinking Budget | FrontierMath 25.2%", ORANGE),
    ("DeepSeek-R1（2025.1）", "完全开源 | GRPO训练 | AIME 2024: 79.8%", GREEN),
]
for i, row in enumerate(comp):
    name, desc, c = row[0], row[1], row[2]
    add_rect(slide, Inches(6.5), Inches(1.62)+i*Inches(0.65), Inches(2.0), Inches(0.58), c)
    add_textbox(slide, Inches(6.55), Inches(1.65)+i*Inches(0.65), Inches(1.9), Inches(0.55), name, font_size=11, bold=True, color=WHITE)
    add_textbox(slide, Inches(8.55), Inches(1.62)+i*Inches(0.65), Inches(4.4), Inches(0.6), desc, font_size=10, color=DARK_GRAY)

# 7.2 视频生成
slide = add_slide(prs7, 6); clear_placeholders(slide)
std_header(slide, "7.2  视频生成 + LLM",
           "Sora / Runway Gen-3 / 可灵 / 万相 / Veo-2 / Pika 2.0",
           "OpenAI 2024 Sora; Runway 2024 Gen-3; 快手 2024 Kling; 阿里 2025 WanX")
std_bg(slide)
video = [
    ("Sora", "OpenAI", "2024.2", "物理世界模拟，1分钟视频", "文本/图像 -> 视频，端到端生成"),
    ("Runway Gen-3", "Runway", "2024.6", "影视级生成质量", "长视频，高保真"),
    ("Kling（可灵）", "快手", "2024.6", "国产视频生成，支持3D人脸", "国产头部产品"),
    ("Veo-2", "Google", "2024.12", "超长视频生成，物理一致性", "对标Sora"),
    ("WanX（万相）", "阿里", "2025", "国产开源视频生成", "开源可商用"),
    ("Pika 2.0", "Pika", "2024.12", "局部编辑，风格控制", "交互式视频生成"),
    ("Pixverse V4", "Pixverse", "2025", "国产头部视频生成", "多场景覆盖"),
]
ws = [Inches(2.2), Inches(1.8), Inches(1.2), Inches(2.5), Inches(5.3)]
add_rect(slide, Inches(0), Inches(1.15), W, Inches(0.38), NAVY)
x = Inches(0.3)
for h, w in zip(["模型", "机构", "时间", "特点", "描述"], ws):
    add_textbox(slide, x, Inches(1.17), w, Inches(0.35), h, font_size=12, bold=True, color=WHITE); x += w
for i, row in enumerate(video):
    rt = Inches(1.57 + i * 0.78)
    bg = WHITE if i % 2 == 0 else LIGHT_GRAY
    add_rect(slide, Inches(0), rt, W, Inches(0.75), bg)
    x = Inches(0.3)
    for val, w in zip(row, ws):
        add_textbox(slide, x, rt+Inches(0.15), w, Inches(0.5), val, font_size=11, color=DARK_GRAY); x += w

# 7.3 世界模型 + 具身
slide = add_slide(prs7, 6); clear_placeholders(slide)
std_header(slide, "7.3  世界模型与人形机器人",
           "物理世界模拟 / 具身智能 / 科学智能",
           "DeepMind 2024 AlphaFold-3; Google 2024 GNoME; Figure AI 2024; Tesla 2024")
std_bg(slide)
wm = [
    ("物理模拟", "MatterSim, GNoME", "材料科学、分子模拟，200万新稳定材料"),
    ("游戏世界模型", "GAIA-1, UniSim", "自动驾驶场景生成，真实物理仿真"),
    ("视频世界模型", "LVM, VideoPoet", "生成符合物理规律的视频内容"),
    ("常识物理推理", "PhysLLM, Calibrated AI", "测试模型的物理理解能力"),
]
ws2 = [Inches(2.2), Inches(2.5), Inches(8.3)]
add_rect(slide, Inches(0.3), Inches(1.15), Inches(12.4), Inches(0.38), BLUE)
x = Inches(0.4)
for h, w in zip(["方向", "代表工作", "描述"], ws2):
    add_textbox(slide, x, Inches(1.17), w, Inches(0.35), h, font_size=11, bold=True, color=WHITE); x += w
for i, row in enumerate(wm):
    rt = Inches(1.57 + i * 0.78)
    bg = WHITE if i % 2 == 0 else LIGHT_GRAY
    add_rect(slide, Inches(0.3), rt, Inches(12.4), Inches(0.75), bg)
    x = Inches(0.4)
    for val, w in zip(row, ws2):
        add_textbox(slide, x, rt+Inches(0.15), w, Inches(0.5), val, font_size=11, color=DARK_GRAY); x += w

robots = [
    ("Figure-01", "2024.1", "首个OpenAI驱动的人形机器人"),
    ("Tesla Optimus", "2024", "马斯克的通用人形机器人"),
    ("宇树 H1", "2024", "国产高性能人形机器人"),
    ("Figure 02", "2024.8", "多模态感知+对话"),
    ("智元机器人", "2024", "国产具身智能"),
    ("星尘智能 S1", "2025", "国产对标Figure的产品"),
]
add_rect(slide, Inches(0.3), Inches(5.05), Inches(12.4), Inches(0.38), ORANGE)
add_textbox(slide, Inches(0.3), Inches(5.07), Inches(12.4), Inches(0.35),
            "具身智能与人形机器人（2024-2026）", font_size=13, bold=True, color=WHITE)
for i, row in enumerate(robots):
    col = i % 3
    row_idx = i // 3
    x = Inches(0.4 + col * 4.2)
    y = Inches(5.52 + row_idx * 1.0)
    add_rect(slide, x, y, Inches(4.0), Inches(0.9), WHITE, line_color=ORANGE, line_width_pt=1)
    add_textbox(slide, x+Inches(0.1), y+Inches(0.05), Inches(3.8), Inches(0.4), row[0]+"（"+row[1]+"）", font_size=12, bold=True, color=ORANGE)
    add_textbox(slide, x+Inches(0.1), y+Inches(0.48), Inches(3.8), Inches(0.4), row[2], font_size=10, color=DARK_GRAY)

# 7.4 AI Safety + 科学智能
slide = add_slide(prs7, 6); clear_placeholders(slide)
std_header(slide, "7.4  AI Safety 与 科学智能",
           "可解释性 / Constitutional AI / AlphaFold-3 / GNoME",
           "Anthropic 2022 CAI; Google DeepMind 2024 AlphaFold-3; MIT 2024 GNoME")
std_bg(slide)
safety = [
    ("可解释性", "Transformer Circuits, Activation Patching", "理解模型内部工作机制，定位事实存储位置"),
    ("Constitutional AI", "用AI自身作为对齐的监督者", "Anthropic 2022: 可规模化的对齐方法"),
    ("Scalable Oversight", "AI超越人类能力后仍能有效监督", "AI Debate, Recursive Reward Modeling"),
    ("Truthfulness", "减少幻觉，提高事实准确性", "RARR, SelfCheckGPT"),
    ("Llama Guard", "Meta开源内容安全过滤", "LLM输出内容安全检测"),
]
add_rect(slide, Inches(0.3), Inches(1.15), Inches(6.2), Inches(0.38), RED)
add_textbox(slide, Inches(0.3), Inches(1.17), Inches(6.2), Inches(0.35), "AI Safety 与对齐", font_size=13, bold=True, color=WHITE)
for i, row in enumerate(safety):
    y = Inches(1.6 + i * 1.12)
    add_textbox(slide, Inches(0.45), y, Inches(2.0), Inches(0.38), "["+row[0]+"]", font_size=11, bold=True, color=RED)
    add_textbox(slide, Inches(0.45), y+Inches(0.4), Inches(2.8), Inches(0.38), row[1], font_size=10, color=DARK_GRAY)
    add_textbox(slide, Inches(3.3), y+Inches(0.4), Inches(3.2), Inches(0.38), row[2], font_size=10, color=MID_GRAY)

science = [
    ("蛋白质结构预测", "AlphaFold-3", "预测蛋白质+配体复合物结构"),
    ("材料发现", "GNoME（Google）", "200万新稳定材料的发现"),
    ("数学推理", "AlphaProof (Google)", "形式化数学证明系统"),
    ("化学/药物发现", "ChemLLM, MolGPT", "分子设计与药物筛选"),
    ("气候建模", "ClimaX", "气候预测增强"),
    ("天文发现", "LLM for Astronomy", "宇宙学数据分析"),
]
add_rect(slide, Inches(6.7), Inches(1.15), Inches(6.3), Inches(0.38), PURPLE)
x = Inches(6.8)
for h, w in zip(["领域", "代表成果", "描述"], [Inches(2.0), Inches(2.5), Inches(3.5)]):
    add_textbox(slide, x, Inches(1.17), w, Inches(0.35), h, font_size=11, bold=True, color=WHITE); x += w
for i, row in enumerate(science):
    rt = Inches(1.57 + i * 0.92)
    bg = WHITE if i % 2 == 0 else LIGHT_GRAY
    add_rect(slide, Inches(6.7), rt, Inches(6.3), Inches(0.89), bg)
    x = Inches(6.8)
    for val, w in zip(row, [Inches(2.0), Inches(2.5), Inches(3.5)]):
        add_textbox(slide, x, rt+Inches(0.18), w, Inches(0.55), val, font_size=10.5, color=DARK_GRAY); x += w

os.makedirs(os.path.dirname(OUT7), exist_ok=True)
prs7.save(OUT7)
print("ch07: {} slides saved".format(len(prs7.slides)))
