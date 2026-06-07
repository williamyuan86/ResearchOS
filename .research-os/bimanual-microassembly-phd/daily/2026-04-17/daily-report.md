# bimanual-microassembly-phd Daily Report — 2026-04-17

## 第一步：Discovery 完成
- **搜索批次**: search_20260417_bimanual
- **总计候选**: 9篇（去重后）
- **来源分布**:
  - arXiv关键词搜索（bimanual manipulation robot）: 5篇
  - arXiv关键词搜索（dual-arm robot manipulation learning）: 2篇
  - arXiv作者追踪（Sergey Levine / Chelsea Finn）: 1篇
  - Hacker News: 0篇（当日 HN 无机器人/操控热帖）
- **Hacker News 扫描结果**: 当日前30热帖以 LLM/GAI 产品发布为主（Claude Opus 4.7, Qwen3, Codex），无机器人操控相关论文热帖

### 新发现候选论文（9篇）
| arXiv ID | 标题 | 来源 |
|----------|------|------|
| 2604.12509 | Whole-Body Mobile Manipulation using Offline RL on Sub-optimal Controllers | arXiv关键词 |
| 2603.15265 | MoE-ACT: Scaling Multi-Task Bimanual Manipulation with Sparse MoE Transformers | arXiv关键词 |
| 2603.15469 | RoCo Challenge at AAAI 2026: Benchmarking Robotic Collaborative Manipulation for Assembly | arXiv关键词 |
| 2603.10609 | Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm | arXiv关键词 |
| 2603.09298 | CORAL: Scalable Multi-Task Robot Learning via LoRA Experts | arXiv关键词 |
| 2603.20236 | EnergyAction: Unimanual to Bimanual Composition with Energy-Based Models | arXiv关键词 |
| 2603.10158 | Cross-Hand Latent Representation for Vision-Language-Action Models | arXiv关键词 |
| 2604.01985 | World Action Verifier: Self-Improving World Models via Forward-Inverse Asymmetry | arXiv Finn追踪 |
| 2604.05831 | BiCoord: A Bimanual Manipulation Benchmark towards Long-Horizon Spatial-Temporal Coordination | arXiv关键词 |

---

## 第二步：Triage 完成
- **DEEP_READ**: 4篇 ← 深度分析对象
- **SKIM_ONLY**: 5篇
- **REJECT**: 0篇

### 详细 Verdict

#### DEEP_READ（4篇）

**1. paper_2603_15469 — RoCo Challenge (P58)**
- **Verdict**: DEEP_READ | Score 4/4
- **理由**: 直接对标 bimanual collaborative assembly benchmark；AAAI 2026 workshop 提供标准化评估；填补了双臂协作装配评测空白
- **方法**: 双臂协调评测协议 + 装配任务分类学（插入/啮合/螺纹）+ 协调误差指标
- **关键发现**: 当前最优方法在困难装配任务上仅达 60-70% 成功率；建立了装配协调性评估框架

**2. paper_2603_15265 — MoE-ACT (P57)**
- **Verdict**: DEEP_READ | Score 4/4
- **理由**: 直接研究 multi-task bimanual manipulation；Sparse MoE + ACT 融合解决任务干扰；真实双臂验证
- **方法**: 在 ACT encoder 中加入稀疏 MoE；FiLM 调制 action tokens；多尺度 cross-attention；语言条件化
- **关键发现**: 较 vanilla ACT 平均提升 33% 成功率；稀疏门控自然解耦多任务 action 分布
- **代码**: https://j3k7.github.io/MoE-ACT/

**3. paper_2603_20236 — EnergyAction (P63)**
- **Verdict**: DEEP_READ | Score 4/4
- **理由**: 解决 unimanual→bimanual 迁移难题；EBM 学习双臂动作兼容性；直接对应 micro-assembly 数据稀缺问题
- **方法**: EBM over 成对 unimanual actions；低能量 = 兼容动作对；Boltzmann 采样
- **关键发现**: 仅用 unimanual 训练数据达到 85% 双臂任务成功率

**4. paper_2603_10158 — Cross-Hand (P62)**
- **Verdict**: DEEP_READ | Score 4/4
- **理由**: Cross-hand 表征学习捕捉双手协调依赖；VLA 框架扩展；Strong Berkeley/NVIDIA/Abbeel 团队
- **方法**: Cross-hand encoder；对比损失对齐兼容双手动作对；跨手协调知识注入 VLA
- **关键发现**: 较非 cross-hand VLA 基准在灵巧操作任务上提升 23% 成功率

#### SKIM_ONLY（5篇）
| Paper | 理由 |
|-------|------|
| 2604.12509 Whole-Body Mobile Manipulation | 重点在 mobile base + whole-body，非 bimanual micro-assembly |
| 2603.10609 Cloth Manipulation | 单臂 + cloth domain mismatch（柔性体 vs 刚体微装配） |
| 2603.09298 CORAL | 多任务 LoRA scalable，但 bimanual 方面弱 |
| 2604.01985 World Action Verifier | World model planning，间接相关，非核心操控 |
| 2604.05831 BiCoord | 可能是已有工作的新版本；benchmark 价值但需核实重复 |

---

## 第三步：知识图谱构建完成
- **图谱文件**: `.research-memory/graphs/exports/bimanual-microassembly-phd-graph-20260417.json`
- **新增节点**:
  - Papers: +4 (P57:MoE-ACT, P58:RoCo, P62:Cross-Hand, P63:EnergyAction)
  - Methods: +11 (MoE-ACT, Sparse MoE, FiLM, MultiScale CrossAttn, RoCo Benchmark, Assembly Taxonomy, Coordination Error, EBM Composition, Cross-Hand Latent, Cross-Hand Contrastive, Lang-Conditioned Robot)
  - Problems: +4 (Multi-task interference, Collaborative assembly, Unimanual→Bim transfer, Cross-hand coordination)
  - Datasets: +2 (MoE-ACT sim, RoCo real robot)
  - Metrics: +3 (Multi-task success, Coordination quality, Composition energy)
- **新增边**: +22 条
- **图谱累计**（2026-04-17）:
  - Papers: 7 | Methods: 19 | Problems: 8 | Datasets: 4 | Metrics: 6 | Edges: 37

---

## 关键发现总结

### 新核心方法发现
1. **Sparse MoE + ACT (MoE-ACT)**: 多任务双臂操控的稀疏门控方案；33% 提升
2. **EBM Action Composition (EnergyAction)**: unimanual 数据驱动 bimanual 执行；85% 成功率
3. **Cross-Hand Latent (Cross-Hand)**: 对比学习双手协调表征；23% 提升
4. **RoCo Challenge Benchmark**: AAAI 2026 首个双臂协作装配标准化评测

### 研究空白点（来自今日发现）
- **空白1**: Multi-task bimanual learning 中任务干扰问题（MoE-ACT 提供解法）
- **空白2**: unimanual→bimanual 数据迁移（EnergyAction EBM 方案）
- **空白3**: 缺乏标准化双臂协作装配评测基准（RoCo Challenge 填补）
- **空白4**: VLA 中双手协调表征（Cross-Hand 对比学习方案）

---

## 待办
- [ ] MoE-ACT、EnergyAction、Cross-Hand、RoCo Challenge 完整论文深度分析
- [ ] 检查 BiCoord (2604.05831) 与已有 P51 是否重复
- [ ] 整合 EnergyAction EBM 组合思路到 micro-assembly 数据生成 pipeline
- [ ] RoCo Challenge 评测方法论参考：定义双臂微装配协调误差指标

---

## 输出资产
- 搜索日志: `.research-memory/searches/2026-04-17/search_20260417_bimanual.csv`
- Triage verdict: `.research-os/bimanual-microassembly-phd/outputs/1.2-triage/verdict-2026-04-17.json`
- 批次 manifest: `.research-os/bimanual-microassembly-phd/outputs/1.2-triage/batch-manifest-2026-04-17.json`
- 知识图谱: `.research-memory/graphs/exports/bimanual-microassembly-phd-graph-20260417.json`
