# 每日论文分诊记录 — task-relevant-epiplexity
日期: 2026-05-09

## 候选论文清单

### 1. arXiv:2601.03220 — From Entropy to Epiplexity
- **裁决**: DEEP_READ
- **记分卡**: problem_clear=1 idea_nontrivial=1 baseline_fair=1 extensible=1 总分=4/4
- **来源**: local_llm (浏览器直接访问)
- **一句话理由**: TRE 的理论基石——epiplexity 直接定义"计算受限观察者从数据中能学到的结构化信息"，是 TRE proxy 的核心来源，必须深度掌握
- **关键记忆点**: 
  - Finzi/Qiu/Jiang/Kolter/Wilson 团队（与 TRE 项目关键人物 Yiding Jiang 重叠）
  - 核心主张：epiplexity ≠ entropy，在于排除 time-bounded entropy
  - 提供了估计 epiplexity 的实践方法
  - 已开源：https://github.com/shikaiqiu/epiplexity
  - 与 TRE 关系：理论核心，epiplexity 是 TRE 的 proxy 来源

### 2. arXiv:2410.11820 — Adaptive Data Optimization (ADO)
- **裁决**: DEEP_READ
- **记分卡**: problem_clear=1 idea_nontrivial=1 baseline_fair=1 extensible=1 总分=4/4
- **来源**: local_llm (浏览器直接访问)
- **一句话理由**: 用 scaling laws 做在线数据优化，与 TRE 共享"数据价值不取决于量而取决于可学习结构"的核心理念
- **关键记忆点**:
  - Yiding Jiang 团队（TRE 核心成员）
  - ADO 不需要 proxy model，使用 per-domain scaling laws 估计学习潜力
  - 与 TRE 关系：ADO 是一种数据优化方法，TRE 可以作为其数据选择的新基础

### 3. arXiv:2603.02218 — Self-Play Learnable Information Gain
- **裁决**: DEEP_READ
- **记分卡**: problem_clear=1 idea_nontrivial=1 baseline_fair=1 extensible=1 总分=4/4
- **来源**: local_llm (浏览器直接访问)
- **一句话理由**: 直接研究"自合成数据是否带来可学习信息增益"，是 TRE 在自演化系统中的关键验证
- **关键记忆点**:
  - 提出 Proposer/Solver/Verifier 三元组角色
  - 三个设计：asymmetric co-evolution / capacity growth / proactive information seeking
  - 与 TRE 关系：信息增益测量，自演化系统的数据选择机制

### 4. arXiv:2406.09246 — OpenVLA
- **裁决**: SKIM_ONLY
- **记分卡**: problem_clear=1 idea_nontrivial=0 baseline_fair=1 extensible=1 总分=3/4
- **来源**: local_llm (浏览器直接访问)
- **一句话理由**: 7B VLA 机器人策略模型，包含 LoRA fine-tuning 和量化效率探索，与 TRE 计算效率方向有弱相关
- **关键记忆点**:
  - Stanford/ICRA 团队，7B 参数，开源
  - 970K 机器人演示数据
  - LoRA fine-tuning 支持消费者 GPU
  - 与 TRE 关系：低算力 VLA fine-tuning 是 TRE 的潜在应用场景

### 5. arXiv:2604.03613 — Human-Robot Copilot for Data-Efficient IL
- **裁决**: SKIM_ONLY
- **记分卡**: problem_clear=1 idea_nontrivial=1 baseline_fair=0 extensible=1 总分=3/4
- **来源**: local_llm
- **一句话理由**: 人机协作的模仿学习方法，直接针对数据效率，是 TRE 的下游应用场景之一
- **关键记忆点**: 数据效率 + 人机闭环 + 失败模式定向学习

### 6. arXiv:2408.14037 — Optimizing Data Mixtures for Large Scale IL
- **裁决**: SKIM_ONLY
- **记分卡**: problem_clear=1 idea_nontrivial=1 baseline_fair=1 extensible=1 总分=3/4
- **来源**: local_llm
- **一句话理由**: 数据混合优化，是 ADO 的下游任务，也是 TRE 数据选择的验证场景
- **关键记忆点**: 数据 curation 在大规模模仿学习中的价值

## 汇总
- **DEEP_READ**: 3 篇（2601.03220 / 2410.11820 / 2603.02218）
- **SKIM_ONLY**: 3 篇（2406.09246 / 2604.03613 / 2408.14037）
- **REJECT**: 0 篇
- **去重后全新**: 本批次发现的 6 篇均为新发现（无全局库命中）