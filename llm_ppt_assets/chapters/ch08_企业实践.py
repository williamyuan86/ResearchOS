"""第8章：企业实践建议"""
import sys
sys.path.insert(0, '/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters')
from shared_infra import *

OUT8 = "/home/wyuan/.openclaw/workspace/llm_ppt_assets/chapters/ch08_企业实践.pptx"
prs8 = new_prs()

chapter_divider(prs8, 8, "企业实践建议",
               "落地路径 · 技术选型 · 核心架构 · 技术栈")

# 8.1 企业落地路径
slide = add_slide(prs8, 6); clear_placeholders(slide)
std_header(slide, "8.1  企业落地大模型：五阶段演进",
           "从API调用到领域专用模型的渐进之路",
           "企业LLM落地方法论（综合整理）")
std_bg(slide)
stages = [
    ("阶段一\nAPI调用", "GPT-4o / Claude 3.5\n直接调用API", "零部署，快速见效\n数据安全需考量", "2023-2024主流", BLUE),
    ("阶段二\n开源部署", "LLaMA 3.1 / Qwen-2.5\nDeepSeek-V3", "数据自主可控\n运维成本需投入", "2024-2025主流", NAVY),
    ("阶段三\n领域微调", "SFT / LoRA / QLoRA\n自有数据微调", "领域适应性强\n需高质量标注", "2025-2026主流", ORANGE),
    ("阶段四\nRAG+Agent", "知识库+检索+工具\n当前主流架构", "知识实时更新\n系统工程复杂", "当前主流", GREEN),
    ("阶段五\n专用模型", "医疗/法律/制造\n领域专用大模型", "最高专用性\n最高成本投入", "未来方向", PURPLE),
]
cw = Inches(2.45); gap = Inches(0.2)
for i, row in enumerate(stages):
    name, models, desc, t, c = row[0], row[1], row[2], row[3], row[4]
    x = Inches(0.3 + i*(cw+gap))
    add_rect(slide, x, Inches(1.15), cw, Inches(5.3), WHITE, line_color=c, line_width_pt=1.5)
    add_rect(slide, x, Inches(1.15), cw, Inches(0.75), c)
    add_textbox(slide, x, Inches(1.18), cw, Inches(0.7), name, font_size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_textbox(slide, x+Inches(0.1), Inches(1.98), cw-Inches(0.2), Inches(1.0), models, font_size=10, bold=True, color=NAVY)
    add_textbox(slide, x+Inches(0.1), Inches(3.05), cw-Inches(0.2), Inches(1.5), desc, font_size=10, color=DARK_GRAY)
    add_rect(slide, x, Inches(4.65), cw, Inches(0.5), c)
    add_textbox(slide, x, Inches(4.7), cw, Inches(0.45), t, font_size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    if i < 4:
        add_textbox(slide, x+cw, Inches(3.5), gap, Inches(0.4), "->", font_size=18, bold=True, color=c, align=PP_ALIGN.CENTER)
add_rect(slide, Inches(0.3), Inches(6.6), Inches(12.4), Inches(0.4), LIGHT_BLUE, line_color=NAVY)
add_textbox(slide, Inches(0.4), Inches(6.62), Inches(12.2), Inches(0.38),
            "推荐路径：初期API快速验证 -> 中期开源部署+微调 -> 成熟期RAG+Agent -> 长期领域专用模型",
            font_size=11, bold=True, color=NAVY)

# 8.2 应用场景与技术选型
slide = add_slide(prs8, 6); clear_placeholders(slide)
std_header(slide, "8.2  企业应用场景与技术选型",
           "9大场景 · 推荐模型 · 技术方案",
           "企业LLM落地实践指南")
std_bg(slide)
scenes = [
    ("客服对话", "GPT-4o / Claude 3.5 / Qwen-Max", "API + RAG", "响应速度、成本"),
    ("文档摘要/问答", "GPT-4 / Claude 3 / DeepSeek-V3", "RAG + 向量检索", "准确性、上下文长度"),
    ("代码生成/审查", "GPT-4o / Claude 3.5 Sonnet / DeepSeek-Coder-V2", "API / 本地部署", "代码质量、安全"),
    ("数据分析/BI", "GPT-4o / Claude 3.5", "SQL Agent + Code Interpreter", "准确率、可解释性"),
    ("内容创作", "GPT-4o / Claude 3.5 / Qwen-Max", "Fine-tune + Prompt", "创意性、风格一致性"),
    ("图像理解/分析", "GPT-4o / Claude 3.5 / InternVL", "多模态 RAG", "图像解析精度"),
    ("视频内容理解", "Gemini 1.5 Pro / GPT-4o", "帧提取 + 多模态 RAG", "长视频处理能力"),
    ("Agent 自动化", "GPT-4o / Claude 3.5 / DeepSeek-V3", "Tool Use + Multi-Agent", "任务完成率、稳定性"),
    ("知识图谱构建", "DeepSeek-V3 / GPT-4o", "Entity Extraction + Graph RAG", "准确性、召回率"),
]
ws = [Inches(2.2), Inches(3.5), Inches(2.5), Inches(4.8)]
add_rect(slide, Inches(0), Inches(1.15), W, Inches(0.38), NAVY)
x = Inches(0.3)
for h, w in zip(["应用场景", "推荐模型", "技术方案", "优先考量"], ws):
    add_textbox(slide, x, Inches(1.17), w, Inches(0.35), h, font_size=12, bold=True, color=WHITE); x += w
for i, row in enumerate(scenes):
    rt = Inches(1.57 + i * 0.62)
    bg = WHITE if i % 2 == 0 else LIGHT_GRAY
    add_rect(slide, Inches(0), rt, W, Inches(0.6), bg)
    x = Inches(0.3)
    for val, w in zip(row, ws):
        add_textbox(slide, x, rt+Inches(0.1), w, Inches(0.42), val, font_size=10.5, color=DARK_GRAY); x += w

# 8.3 企业架构
slide = add_slide(prs8, 6); clear_placeholders(slide)
std_header(slide, "8.3  构建企业 LLM 应用：核心架构",
           "用户交互层 / 路由网关 / RAG / Agent / 知识库 / 外部工具 / LLM调用层",
           "企业级LLM架构设计最佳实践")
std_bg(slide)
layers = [
    ("用户交互层", "Web / App / 企业IM / 内部系统", BLUE),
    ("路由与网关层", "负载均衡 / 鉴权 / 限流 / 多模型路由 / 成本控制", NAVY),
    ("RAG Pipeline", "Query改写/扩展 -> 多路召回 -> Reranker -> Context组装", ORANGE),
    ("Agent Orchestrator", "任务分解+规划 -> 工具调用+执行 -> 结果验证+反思", GREEN),
    ("企业知识库", "文档解析（PDF/PPT）-> 向量化 -> 知识图谱（可选）-> 增量更新", PURPLE),
    ("外部工具集成", "搜索引擎API / 代码执行器 / 数据库查询 / API网关", TEAL),
    ("LLM 调用层", "多模型支持 / 降级策略 / 结果融合 / 缓存策略 / 监控日志", RED),
]
cw2 = Inches(12.4); hh = Inches(0.72)
for i, row in enumerate(layers):
    y = Inches(1.2 + i * hh)
    c = row[2]
    add_rect(slide, Inches(0.3), y, cw2, hh, c)
    add_textbox(slide, Inches(0.45), y+Inches(0.08), Inches(2.8), Inches(0.55), row[0], font_size=13, bold=True, color=WHITE)
    add_textbox(slide, Inches(3.4), y+Inches(0.1), Inches(9.0), Inches(0.55), row[1], font_size=11, color=WHITE)
    if i < 6:
        add_textbox(slide, Inches(6.35), y+hh-Inches(0.12), Inches(0.4), Inches(0.3), "V", font_size=14, bold=True, color=c, align=PP_ALIGN.CENTER)

# 8.4 部署注意事项
slide = add_slide(prs8, 6); clear_placeholders(slide)
std_header(slide, "8.4  企业部署：关键注意事项",
           "数据安全 / 合规要求 / 幻觉控制 / 成本控制 / 响应延迟",
           "企业LLM落地运营指南")
std_bg(slide)
notes = [
    ("数据安全", "内部数据不能外传", "本地部署（LLaMA/Qwen/DeepSeek）+ 私有化RAG"),
    ("合规要求", "生成内容需可追溯", "完整日志 + 内容审核 + 审计功能"),
    ("幻觉问题", "企业场景不允许胡说", "RAG增强 + 置信度提示 + 人工审核层"),
    ("成本控制", "API调用成本快速增长", "多级模型路由（简单用小模型，复杂用大模型）"),
    ("响应延迟", "用户体验要求", "异步处理 + 流式输出 + 推理优化"),
    ("模型更新", "知识需保持新鲜", "增量训练 / RAG实时检索 / 版本管理"),
    ("多语言", "中英双语场景", "Qwen / GLM / DeepSeek 系列优化中文"),
    ("稳定性", "生产环境可靠性", "多模型冗余 + 自动降级 + 监控告警"),
]
ws3 = [Inches(2.0), Inches(2.2), Inches(8.8)]
add_rect(slide, Inches(0), Inches(1.15), W, Inches(0.38), NAVY)
x = Inches(0.3)
for h, w in zip(["维度", "注意事项", "建议方案"], ws3):
    add_textbox(slide, x, Inches(1.17), w, Inches(0.35), h, font_size=12, bold=True, color=WHITE); x += w
for i, row in enumerate(notes):
    rt = Inches(1.57 + i * 0.68)
    bg = WHITE if i % 2 == 0 else LIGHT_GRAY
    add_rect(slide, Inches(0), rt, W, Inches(0.65), bg)
    x = Inches(0.3)
    for val, w in zip(row, ws3):
        add_textbox(slide, x, rt+Inches(0.12), w, Inches(0.45), val, font_size=11, color=DARK_GRAY); x += w

# 8.5 推荐技术栈
slide = add_slide(prs8, 6); clear_placeholders(slide)
std_header(slide, "8.5  推荐技术栈",
           "模型推理 / 向量数据库 / 应用框架 / Agent / 数据处理 / 部署运维",
           "企业级LLM技术栈推荐（2025）")
std_bg(slide)
stack = [
    ("模型推理框架", "vLLM（生产级）\nOllama（轻量本地）\nLM Studio\nTriton Inference Server\nSGLang", BLUE),
    ("向量数据库", "Milvus / Qdrant（开源）\nPinecone（商业）\nWeaviate / Chroma\nVector+KG融合趋势", NAVY),
    ("LLM应用框架", "LangChain / LangGraph\nDify（可视化编排）\nLlamaIndex（RAG专用）", ORANGE),
    ("Agent 框架", "AutoGen（微软）\nCrewAI（开源）\nCoze扣子（字节，国内）", GREEN),
    ("数据处理", "Unstructured.io（文档解析）\nPDF解析 / 表格处理\n数据标注工具", PURPLE),
    ("部署运维", "Kubernetes\n监控：LangSmith / PromptLayer\nBrowsePilot", TEAL),
]
cw3 = Inches(4.0); gap3 = Inches(0.3)
for i, row in enumerate(stack):
    col = i % 3
    row_idx = i // 3
    x = Inches(0.3 + col * (cw3 + gap3))
    y = Inches(1.2 + row_idx * 3.05)
    c = row[2]
    add_rect(slide, x, y, cw3, Inches(2.85), WHITE, line_color=c, line_width_pt=1.5)
    add_rect(slide, x, y, cw3, Inches(0.5), c)
    add_textbox(slide, x, y+Inches(0.05), cw3, Inches(0.45), row[0], font_size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_textbox(slide, x+Inches(0.1), y+Inches(0.58), cw3-Inches(0.2), Inches(2.2), row[1], font_size=11, color=DARK_GRAY)

os.makedirs(os.path.dirname(OUT8), exist_ok=True)
prs8.save(OUT8)
print("ch08: {} slides saved".format(len(prs8.slides)))
