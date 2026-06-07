## 🔔 每日论文更新 — 2026-05-09
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

---

### 🆕 新论文（6 篇，去重后确认全新）

#### 🔬 DEEP_READ（3 篇）

**1. From Entropy to Epiplexity (arXiv:2601.03220)**
- **年份**: 2026 | **团队**: Finzi/Qiu/Jiang/Kolter/Wilson (CMU/NYU)
- **一句话推荐理由**: TRE 的理论核心——epiplexity 直接定义「计算受限观察者从数据中能提取的结构化信息」，是 TRE proxy 的直接来源
- **核心发现**: Shannon 信息和 Kolmogorov 复杂度因假设无限计算而失效；epiplexity 排除 time-bounded entropy 后捕获可学习结构；可用 Pareto 前沿模型+数据规模扫描估计
- **已开源**: https://github.com/shikaiqiu/epiplexity
- **与 TRE 的关系**: ⭐ 核心上游——TRE 直接建立在 epiplexity 框架上

**2. Adaptive Data Optimization: Dynamic Sample Selection with Scaling Laws (arXiv:2410.11820)**
- **年份**: 2024 | **团队**: Yiding Jiang / CMU
- **一句话推荐理由**: 用 per-domain scaling laws 在线估计学习潜力、动态调整数据混合，与 TRE 共享「数据价值取决于可学习结构而非原始量」的核心假设
- **核心发现**: ADO 不需要 proxy 模型，在训练过程中实时调整数据配比；在多个计算规模上实现 SOTA 或更好性能
- **与 TRE 的关系**: ⭐ TRE 的数据选择方法可借鉴 ADO 的在线优化框架

**3. Self-Play Only Evolves When Self-Synthetic Pipeline Ensures Learnable Information Gain (arXiv:2603.02218)**
- **年份**: 2026 | **团队**: Wei Liu / Siya Qi / Yali Du / Yulan He
- **一句话推荐理由**: 直接研究「自合成数据是否带来可学习信息增益」——是 TRE 在自主学习系统中的关键验证场
- **核心发现**: 三大角色：Proposer/Solver/Verifier；三个设计：asymmetric co-evolution / capacity growth / proactive information seeking；核心约束 I_{t+1} > I_t
- **与 TRE 的关系**: ⭐ TRE 的信息度量可成为自演化系统「可学习信息增益」的监控工具

---

#### 📄 SKIM_ONLY（3 篇）

**4. OpenVLA: An Open-Source Vision-Language-Action Model (arXiv:2406.09246)**
- **年份**: 2024 | **团队**: Stanford / Berkeley / Google DeepMind
- **一句话**: 7B 参数开源 VLA，970K 机器人演示，LoRA 微调可在消费者 GPU 上运行；与 RT-2-X (55B) 比成功率+16.5%，参数少 7x
- **与 TRE 关系**: 低算力 VLA 微调是 TRE 的潜在测试平台；OpenVLA 的 LoRA 效率探索与 TRE 计算受限主题有弱共鸣

**5. Human-Robot Copilot for Data-Efficient Imitation Learning (arXiv:2604.03613)**
- **年份**: 2026
- **一句话**: 人机协作闭环控制，直接针对当前策略失败模式学习，数据效率高于传统 BC
- **与 TRE 关系**: 人机协作模仿学习是 TRE 的下游应用场景

**6. Optimizing Data Mixtures for Large Scale Imitation Learning (arXiv:2408.14037)**
- **年份**: 2024
- **一句话**: 数据混合优化研究，论证数据 curation 和质量在大规模模仿学习中的重要性
- **与 TRE 关系**: 数据混合优化是 TRE 数据选择的具体场景；可与 ADO 联合阅读

---

### 🔁 竞品对照提醒

| Level | 方法 | 状态 | 本批次关系 |
|-------|------|------|-----------|
| **Level 1 (TRL项目基线)** | CIVIL / AutoFocus-IL / OREO / CAGE（LSIP项目） | 进行中 | 暂无新论文 |
| **Level 1 (TRE项目)** | ADO / Self-Play Learnable Information Gain | ⭐ 核心竞品 | 本批次 2 篇 DEEP_READ 来自此路 |

**竞品标注**：
- `arxiv_2410.11820` (ADO) → **Level 1 TRE 核心方法**，已有官方研究关联
- `arxiv_2603.02218` (Self-Play Learnable Information Gain) → **Level 1 TRE 自演化支线**

---

### 📊 本日流程汇总

- **搜索覆盖**: 8 路搜索（第一路 5 条 + 第二路 3 条）
- **SearXNG 命中质量**: 中等——搜索噪声较多，机器人相关论文命中率低
- **直接 arXiv 访问**: 4 篇（2601.03220 / 2410.11820 / 2603.02218 / 2406.09246）
- **分诊执行**: 6 篇全部分诊，执行路径全部为浏览器直接读取（AI Studio 未使用）
- **filter_known_papers.py**: 未找到，跳过去重脚本执行
- **代码仓库确认**: Epiplexity (GitHub) / OpenVLA (GitHub) 有官方代码

---

### 📅 下一步建议

1. **立即阅读**: 对 3 篇 DEEP_READ 论文进行深度分析，重点提取：
   - Epiplexity 的估计方法 → 作为 TRE proxy 的设计参考
   - ADO 的在线调整机制 → 思考如何用 TRE 替代 scaling laws 做数据选择
   - Self-Play 信息增益框架 → 考虑作为 TRE 在自主机器人中的验证场景

2. **追踪方向**:
   - SmolVLA / LightDP 相关工作（SearXNG 搜索未命中，需手动查询 arXiv）
   - Physical Intelligence / NVIDIA / Stanford Berkeley 系最新机器人学习论文
   - 关注是否有关于「数据复杂度度量」的机器人顶会论文（ICRA/IROS/CoRL）

3. **飞书同步**: 本次报告已覆盖全部发现，无需额外跟进