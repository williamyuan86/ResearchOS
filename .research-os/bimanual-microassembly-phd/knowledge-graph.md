# 双臂机器人微装配领域知识图谱

> 研究主题：面向高密度微型装配任务的双臂柔性体精细操作与长视距高可靠执行  
> 构建日期：2026-03-20  
> 最新更新：2026-05-30  
> 数据来源：74篇论文深度分析（+5篇新论文）

---

## 1. 节点清单（按类型分类）

### 1.1 论文节点（Paper）

| 节点ID | 论文标题 | 会议/期刊 | 年份 | 核心主题 |
|--------|----------|-----------|------|----------|
| P1 | Foundational World Models Accurately Detect Bimanual Manipulator Failures | ICRA 2026 | 2026 | 世界模型+异常检测 |
| P2 | Learning Coordinated Bimanual Manipulation Policies using State Diffusion and Inverse Dynamics | ICRA 2025 | 2025 | 状态扩散+逆动力学 |
| P3 | Hierarchical DLO Routing with RL and In-Context Vision-Language Models | - | 2025 | VLM+RL层级规划 |
| P4 | Compliant Residual DAgger (CR-DAgger) | - | 2025 | 残差策略+人在环路 |
| P5 | ALOHA Unleashed: A Simple Recipe for Robot Dexterity | - | 2024 | 扩散策略平台 |
| P6 | Learning Fine-Grained Bimanual Manipulation with ACT | CoRL 2023 | 2023 | 动作分块+Transformer |
| P7 | Multi-Stage Cable Routing through Hierarchical Imitation Learning | T-RO 2024 | 2024 | 分层模仿学习 |
| P8 | HANDLOOM: Learned Tracing of One-Dimensional Objects | ICRA 2024 | 2023 | 柔性体追踪 |
| P9 | Reinforcement Learning for Robotic Insertion of Flexible Cables | - | 2025 | SAM2+VLM零样本 |
| P10 | Taming VR Teleoperation and Learning from Demonstration for Multi-Task Bimanual Table Service | ICRA 2025 | 2025 | VR遥操作+WBCD冠军 |
| P11 | Ag2x2: Robust Agent-Agnostic Visual Representations for Zero-Shot Bimanual Manipulation | IROS 2025 | 2025 | 零样本双臂泛化 |
| P12 | RoboTwin: Dual-Arm Cooperation Benchmark | CVPR 2025 | 2025 | 双臂协作基准 |
| P13 | ManiGaussian++: Hierarchical Gaussian World Model for Bimanual Manipulation | IROS 2025 | 2025 | 高斯世界模型 |
| P14 | DexGarmentLab: Dexterous Garment Manipulation Environment | NeurIPS 2025 | 2025 | 灵巧操作基准 |
| P15 | Bimanual Deformable Bag Manipulation Using Structure-of-Interest Neural Dynamics | - | 2024 | 神经动力学模型 |
| P16 | DemoBot: Efficient Learning of Bimanual Manipulation with Residual RL | arXiv:2601.01651 | 2026 | 残差RL+子目标提取 |
| P17 | ManiGaussian++: General Robotic Bimanual Manipulation with Hierarchical Gaussian World Model | arXiv:2506.19842 | 2025 | 高斯世界模型+双臂 |
| P18 | StARe-VLA: Progressive Stage-Aware Reinforcement for Fine Assembly | arXiv:2512.05107 | 2025 | 渐进式阶段感知RL |
| P19 | SoftMimicGen: A Data Generation System for Scalable Robot Learning in Deformable Object Manipulation | arXiv:2603.25725 | 2026 | 仿真数据生成+柔性体+双臂 |
| P20 | Touch G.O.G.: Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm | arXiv:2603.10609 | 2026 | 触觉传感+单臂布操作 |
| P21 | AnyPos: Automated Task-Agnostic Actions for Bimanual Manipulation | arXiv:2507.12768 | 2025 | 任务无关动作+逆动力学 |
| P22 | GraphGarment: Learning Garment Dynamics for Bimanual Cloth Manipulation Tasks | arXiv:2503.05817 | 2025 | GNN布动态+双臂协调 |
| P30 | BiNoMaP: Learning Category-Level Bimanual Non-Prehensile Manipulation Primitives | arXiv:2509.21256 | 2025 | 双臂非抓取操作；类别级泛化；几何感知后优化；跨本体迁移 |
| P32 | EquiBim: Learning Symmetry-Equivariant Policy for Bimanual Manipulation | arXiv:2603.08541 | 2026 | 双侧等变策略+双臂对称性建模 |
| P33 | Learning to unfold cloth: Scaling up world models to deformable object manipulation | arXiv:2602.16675 | 2026 | 世界模型+布料展开+零样本Sim2Real |
| P34 | Towards Exploratory and Focused Manipulation with Bimanual Active Perception | ICRA 2026 | 2026 | 双臂主动感知+遮挡处理+EFM benchmark |
| P35 | VLBiMan: Vision-Language Anchored One-Shot Demonstration Enables Generalizable Bimanual Robotic Manipulation | ICLR 2026 | 2025 | 单次演示+视觉语言定位+跨构型泛化 |
| P36 | SoftMimicGen: A Data Generation System for Scalable Robot Learning in Deformable Object Manipulation | arXiv:2603.25725 | 2026 | 柔性体仿真数据生成+双臂+多构型 |
| P37 | CRAFT: Video Diffusion for Bimanual Robot Data Generation | arXiv:2604.03552 | 2026 | 视频扩散+双臂Sim2Real+数据增强 |
| P38 | Real-Time Projected Adaptive Control for Closed-Chain Co-Manipulative Continuum Robots | arXiv:2604.04286 | 2026 | 闭环双臂柔性体协同+模型自适应控制 |
| P39 | Adaptive Action Chunking at Inference-time for Vision-Language-Action Models | CVPR 2026 | 2026 | VLA动作分块+推理时自适应+长视距规划 |
| P40 | GRIT: Learning Dexterous Grasping from Sparse Taxonomy Guidance | arXiv:2604.04138 | 2026 | 灵巧抓取+taxonomy引导+少样本+可控生成 |
| P41 | Vision-Language-Guided Neuro-Symbolic Imitation Learning for Data-Efficient Real-World Robot Manipulation | arXiv:2604.03759 | 2026 | VLM+PDDL规划+神经符号+少样本示教+长程操作 |
| P42 | MEM: Multi-Scale Embodied Memory for Vision Language Action Models | arXiv (March 2026) | 2026 | VLA多尺度记忆+长期语义+工作记忆+场景记忆 |
| P43 | World Action Verifier: Self-Improving World Models via Forward-Inverse Asymmetry | arXiv (April 2026) | 2026 | 世界模型自我改进+正向/逆向不对称+策略优化 |
| P44 | Data Analogies Enable Efficient Cross-Embodiment Transfer | arXiv (March 2026) | 2026 | 跨本体双臂数据传输+数据类比+双臂协调 |
| P45 | PGDG: Physically Grounded Data Generation for Robust Bimanual Policy Learning from a Single Demonstration | arXiv (May 2026) | 2026 | 物理仿真数据生成+双臂策略+单次演示+RL恢复行为 |
| P46 | Master Micro Residual Correction (M2-ResiPolicy): Master-Micro Residual Control with Adaptive Tactile Fusion and Force-Mixed Control for Contact-Rich Manipulation | arXiv (Mar 2026) | 2026 | 主-微观残差控制+触觉融合+力混合+精密操作+芯片抓取 |
| P47 | Closed-Loop Sim-to-Real Reinforcement Learning for Deformable Microfiber Shape Control | arXiv (May 2026) | 2026 | 微纤维形变控制+sim2real+双臂夹持+270μm精度+接触式微操作 |
| P48 | Learning Sim-Grounded Policies for Bimanual Rope Manipulation from Human Teleoperation Data | ICRA 2026 Workshop | 2026 | 双臂绳索操作+仿真基础策略+粒子物理状态+遥操作+解结 |
| P49 | Delta6: A Low-Cost, 6-DOF Force-Sensing Flexible End-Effector for Tight Assemblies | arXiv:2604.06150 | 2026 | 低成本6-DOF F/T传感末端执行器+精密装配+抗干扰磁编码 |
| P50 | Physically Grounded Grasp and Grip Planning for a Dexterous Robotic Hand via Language-Guided Perception and Force Maps | arXiv:2604.05697 | 2026 | 力图引导灵巧手抓取规划+非均匀力学特性+阻抗控制 |
| P57 | Task-Aware Bimanual Affordance Prediction via VLM-Guided Semantic-Geometric Reasoning | arXiv:2604.08726 | 2026 | VLM引导双臂affordance预测+语义-几何协同推理+任务感知 |
| P58 | BiPreManip: Learning Affordance-Based Bimanual Preparatory Manipulation through Anticipatory Collaboration | CVPR 2026 | 2026 | 双臂预备操作+affordance推理+预测性协调+长期任务 |
| P59 | RoTri-Diff: A Spatial Robot-Object Triadic Interaction-Guided Diffusion Model for Bimanual Manipulation | ICRA 2026 | 2026 | 机器人-物体三联交互+扩散策略+几何约束+双臂协调 |
| P60 | HSC-VLA: Hierarchical Scene-Clearing for Robust Bimanual Manipulation in Dense Clutter | arXiv:2603.07484 | 2026 | 分层VLA+场景清理+长期任务+密集杂乱场景 |
| P61 | Bi-HIL: Bilateral Control-Based Multimodal Hierarchical Imitation Learning for Long-Horizon Contact-Rich Robotic Manipulation | arXiv:2603.13315 | 2026 | 双边控制+分层模仿学习+子任务进度率+接触丰富操作 |
| P62 | RoCo Challenge: Benchmarking Robotic Collaborative Manipulation for Assembly Towards Industrial Automation | arXiv:2603.15469 | 2026 | 工业装配双臂协作基准；AAAI 2026挑战赛；双臂协调+装配任务评估 |
| P63 | BiAssemble: Learning Collaborative Affordance for Bimanual Geometric Assembly | arXiv:2506.06221 | 2025 | 双臂几何装配协作affordance学习；零件重组+几何感知+双臂协同抓取 |
| P64 | Manual2Skill: Learning to Read Manuals and Acquire Robotic Skills for Furniture Assembly Using Vision-Language Models | arXiv:2502.10090 | 2025 | VLM解读装配说明书；抽象指令→可执行动作；家具装配+指令理解 |
| P65 | You Only Teach Once: Learn One-Shot Bimanual Robotic Manipulation from Video Demonstrations | arXiv:2501.14208 | 2025 | 单次视频演示学习双臂操作；双臂时空协调+高维动作空间；零样本技能迁移 |
| P66 | Learning to Plan & Schedule with Reinforcement-Learned Bimanual Robot Skills | arXiv:2510.25634 | 2025 | 分层RL双臂技能规划与调度；长视距contact-rich操作+并行/顺序协调 |
| P67 | DreamPlan: Efficient Reinforcement Fine-Tuning of Vision-Language Planners via Video World Models | arXiv:2603.16860 | 2026 | VLM微调+视频世界模型；柔性体操作规划；VLM物理接地+长程规划 |
| P72 | CoRMA: Contrastive RMA for Contact-Rich Meta-Adaptation | arXiv:2605.22082 | 2026 | 对比RMA+力主导装配+接触语义推理+within-episode适应 |
| P73 | BiNoMaP: Learning Category-Level Bimanual Non-Prehensile Manipulation Primitives | arXiv:2509.21256 | 2025 | 双臂非抓取操作；类别级泛化；几何感知后优化；跨本体迁移 |
| P74 | ViPRA: Video Prediction for Robot Actions | ICLR 2026 | 2026 | 视频预测+潜动作+流匹配；跨本体迁移；22Hz高频控制；双臂14DoF迁移验证 |

### 1.2 方法节点（Method）

| 节点ID | 方法名称 | 描述 | 关联论文 |
|--------|----------|------|----------|
| M1 | 概率世界模型 (Probabilistic World Model) | 基于Cosmos Tokenizer压缩+VAE变分自编码器+共形预测 | P1 |
| M2 | 状态扩散 (State Diffusion) | 预测未来状态而非直接预测动作 | P2 |
| M3 | 逆动力学模型 (Inverse Dynamics) | 将状态目标转化为具体动作 | P2 |
| M4 | VLM高层规划+RL低层控制 | 层级规划框架，VLM理解指令，RL执行技能 | P3 |
| M5 | 残差策略 (Residual Policy) | 从人类修正数据学习增量补偿 | P4 |
| M6 | 柔性干预接口 (Compliant Interface) | 硬件层面的柔顺介入机制 | P4 |
| M7 | 扩散策略 (Diffusion Policy) | 基于去噪扩散过程的动作生成 | P5, P6, P14 |
| M8 | 动作分块Transformer (ACT) | 预测动作序列块而非单步动作 | P5, P6, P10 |
| M9 | 分层模仿学习 (Hierarchical Imitation Learning) | 高层技能序列选择+低层视觉运动策略 | P7 |
| M10 | 异构自回归追踪 (Heterogeneous Autoregressive Tracing) | 结合自回归机制与异构感知的DLO追踪 | P8 |
| M11 | 视觉近似 (Visual Approximation) | 将任务转换为保留几何信息的视觉任务 | P9 |
| M12 | SAM2分割+VLM提示 | 零样本分割与指令理解 | P9 |
| M13 | VR遥操作接口 | 通过VR头显进行实时遥操作 | P10 |
| M14 | 协调感知视觉表示 (Coordination-Aware Visual Representations) | 联合编码对象状态和手部运动模式 | P11 |
| M15 | Leader-Follower架构 | 双臂协作中区分稳定臂和动作臂 | P13 |
| M16 | 高斯世界模型 (Gaussian World Model) | 用高斯过程建模操作动力学 | P13 |
| M17 | 结构-of-Interest (SOI) 神经动力学 | 从部分点云构建图表示学习潜在动力学 | P15 |
| M18 | MPC控制 | 模型预测控制与潜在动力学集成 | P15 |
| M19 | HALO架构 | 层次化affordance模型+结构感知扩散策略 | P14 |
| M20 | 残差RL子目标策略 (Residual RL with Sub-goal Extraction) | 从噪声演示提取子目标，用RL残差微调 | P16 |
| M21 | 分层高斯世界模型 (Hierarchical Gaussian World Model) | 动态3DGS+高斯过程世界模型+双臂协同 | P17 |
| M22 | 阶段感知RL (Stage-Aware RL) | 渐进式阶段划分+子任务奖励建模的VLA策略 | P18 |
| M23 | 自动化仿真数据生成 (Automated Synthetic Data Generation) | 高保真仿真环境自动生成柔性体操作数据，跨机器人构型迁移 | P19 |
| M24 | 视觉触觉夹持器感知 (Vision-based Tactile Gripper) | 在夹持器内感知柔性体状态，结合VFM backbone | P20 |
| M25 | PC-Net布部件分类 + PE-Net边缘姿态估计 | 布的语义分割和几何定位 | P20 |
| M26 | SD-Net触觉图像合成 | encoder-decoder合成触觉图像减少标注 | P20 |
| M27 | ATARA随机动作收集 (Automated Task-Agnostic Random Actions) | 随机动作探索自动收集双臂数据，比遥操作快30倍 | P21 |
| M28 | 双臂解耦逆动力学估计 (Arm-Decoupled Inverse Dynamics) | 将双臂逆动力学分解为双臂独立建模 | P21 |
| M29 | 方向感知解码器 (Direction-Aware Decoder) | 考虑动作方向性约束的逆动力学解码 | P21 |
| M30 | GNN柔性体动态建模 (GNN-based Deformable Dynamics) | 用图神经网络学习柔性体拓扑结构和动态变化 | P22 |
| M31 | 双侧等变策略约束 (Bilateral Equivariance Constraint) | 将物理双侧对称性形式化为群作用，在观察和动作空间施加等变约束 | P32 |
| M32 | 对称归纳偏置 (Symmetry Inductive Bias) | 将机器人形态和任务的内在对称性作为策略学习的先验知识 | P32 |
| M33 | DreamerV2布料世界模型 (DreamerV2 Cloth World Model) | DreamerV2改进版，增加表面法线输入，适应布料复杂物理 | P33 |
| M34 | 空中布料展开策略 (In-Air Cloth Unfolding) | 利用世界模型在仿真中规划布料展开动作，零样本部署到真实机器人 | P33 |
| M35 | 双臂主动感知策略 (Bimanual Active Perception, BAP) | 一臂主动视觉（移动相机），另一臂操作+力觉，协同完成遮挡环境任务 | P34 |
| M36 | EFM-10基准 (Exploratory and Focused Manipulation Benchmark) | 4类10个任务，覆盖需要主动信息收集的双手操作场景 | P34 |
| M37 | 信息收集+任务完成联合优化 (I+R Joint Optimization) | 同时最大化信息获取和任务奖励，以解决遮挡问题 | P34 |
| M38 | 任务感知分解 (Task-aware Decomposition) | 从单次演示中提取原子技能，分解为不变原语和可调组件 | P35 |
| M39 | 视觉-语言定位 (Vision-Language Grounding) | 通过VLM语义解析和几何可行性约束实现零重训练场景适配 | P35 |
| M40 | 自动化柔性体仿真数据生成 (Automated Deformable Simulation Data Generation) | 高保真仿真环境自动生成柔性体操作数据，覆盖多种物体和操作行为 | P19, P36 |
M41 | CRAFT视频扩散数据生成 (CRAFT Video Diffusion Data Generation) | Canny边缘引导+VDiT视频扩散生成双臂操作视频+动作标签，支持跨视角/物体/构型增强 | P37 |
M42 | 闭环共操作自适应控制 (Closed-Chain Co-Manipulation Adaptive Control) | 投影自适应MPC+闭环链约束，实现双臂连续体机器人协同操作柔性体 | P38 |
M43 | 推理时自适应动作分块 (Inference-time Adaptive Action Chunking) | VLA在推理时动态调整动作块长度，平衡执行效率与任务复杂度 | P39 |
M44 | Taxonomy引导灵巧抓取 (Taxonomy-Guided Dexterous Grasping) | 利用稀疏层次taxonomy结构引导GPT-4V生成多样化可控灵巧抓取策略 | P40 |
M45 | VLM+PDDL神经符号规划 (VLM+PDDL Neuro-Symbolic Planning) | VLM从少量示教分割技能+ASP求解器合成PDDL域，实现长程任务自动规划 | P41 |
M46 | 多尺度VLA记忆 (Multi-Scale VLA Memory) | VLA集成长期语义、工作记忆、场景记忆三尺度记忆，支持长程操作任务 | P42 |
M47 | 世界模型正向/逆向不对称验证 (Forward-Inverse World Model Verification) | 通过正向预测+逆向推理不对称性改进世界模型泛化，实现策略自验证 | P43 |
M48 | 数据类比跨本体迁移 (Data Analogies Cross-Embodiment Transfer) | 建立不同本体间数据类比对应关系，实现双臂操作技能跨机器人构型迁移 | P44 |
| M49 | Delta6低成本6-DOF力/力矩传感 (Delta6 Low-Cost 6-DOF F/T Sensing) | 对向弹簧+磁编码器实现6-DOF F/T感知；全3D打印+零售零件；无标定7%FS精度；序列模型后3.8%FS | P49 |
| M50 | 力图感知抓取规划 (Force-Map-Aware Grasp Planning) | SAM3D 3D重建+Isaac Sim力图计算+几何有效性过滤+力学感知重排序+手指级阻抗控制 | P50 |
| M56 | VLM引导语义-几何affordance推理 (VLM-Guided Semantic-Geometric Affordance Reasoning) | VLM对多视角RGB-D场景进行语义查询，识别任务相关接触区域，同时推断双臂臂间分配 | P57 |
| M57 | 层级化双臂affordance预测 (Hierarchical Bimanual Affordance Prediction) | 三阶段pipeline：3D场景融合→6-DoF grasp候选生成→VLM语义过滤+臂分配 | P57 |
| M58 | 任务感知双臂抓取 (Task-Aware Bimanual Grasping) | 联合建模"哪里接触"和"哪只臂执行"，解决仅靠几何方法无法处理的语义级操作分配问题 | P57 |
| M59 | 双臂预备操作+affordance协同推理 (Bimanual Preparatory Manipulation + Affordance Co-reasoning) | 一臂执行预备操作使另一臂完成目标动作，affordance中心表示实现预测性协调 | P58 |
| M60 | 机器人-物体三联交互约束 (Robot-Object Triadic Interaction Constraints) | 编码双臂与物体间的相对6DoF位姿，建立连续三角形几何约束解决碰撞和不稳定抓取 | P59 |
| M61 | 分层场景清理VLA (Hierarchical Scene-Clearing VLA) | Brain高层理解+生成任务相关mask抑制干扰，Cerebellum低层扩散策略执行双臂操作 | P60 |
| M62 | 子任务进度率+关键帧记忆的分层双边控制 (Subtask Progress Rate + Keyframe Memory for Bilateral Control) | 建模子任务阶段进展+关键帧记忆，实现长期接触丰富操作的稳定分层协调 | P61 |
| M63 | 物理接地数据生成 (Physically Grounded Data Generation, PGDG) | 从单次演示扩展为紧凑数据集，迭代物理采样器+数据集策展器+短视界采样ReLabel | P45 |
| M64 | 主-微残差架构 (Master-Micro Residual Control, M2-ResiPolicy) | 10Hz主引导策略(扩散backbone+触觉驱动自适应融合)+60Hz微残差纠正器(GRU+TCP力反馈)+力混合PBIC执行 | P46 |
| M65 | 简化摩擦仿真+闭环视觉纠正 (Frictionless Sim + Closed-Loop Visual Correction) | 在简化无摩擦仿真中训练RL策略，部署时依赖实时视觉反馈迭代纠正表面接触效应 | P47 |
| M66 | 粒子物理状态演化 (Particle Physical State Evolution, XPBD) | 多视图融合初始DLO 3D粒子状态，经XPBD仿真演化预测后续操作结果 | P48 |

### 1.3 问题节点（Problem）

| 节点ID | 问题名称 | 描述 | 关联论文 |
|--------|----------|------|----------|
| Prob1 | 双臂操作故障检测 | 实时检测双臂机器人执行过程中的异常/失败状态 | P1 |
| Prob2 | 双臂协调动作生成 | 如何生成协调的双臂动作序列 | P2, P13 |
| Prob3 | 柔性体(DLO)长程规划 | 电缆、线束等多步骤柔性体操作 | P3, P7 |
| Prob4 | 接触丰富操作的策略微调 | 接触-rich任务中如何有效利用人类修正 | P4 |
| Prob5 | 低成本平台精细操作 | 在低成本双臂硬件上实现复杂精细操作 | P5, P6 |
| Prob6 | 柔性体状态估计 | 从视觉估计柔性体的形状和拓扑 | P8 |
| Prob7 | 柔性电缆插入 | 将柔性电缆插入连接器的工业任务 | P9 |
| Prob8 | 遥操作vs自主权衡 | 何时使用遥操作，何时自主执行 | P10 |
| Prob9 | 零样本双臂泛化 | 无需任务特定训练即泛化到新任务 | P11 |
| Prob10 | 双臂协作基准评估 | 如何系统评估双臂协作能力 | P12 |
| Prob11 | 柔性袋操作 | 抓取、伸展、折叠柔性袋 | P15 |
| Prob12 | 衣物灵巧操作 | 衣物折叠、悬挂等双臂协调操作 | P14 |
| Prob13 | 长程任务误差累积 | 多步骤任务中误差累积导致失败 | P6, P7 |
| Prob14 | 分布外泛化 | 泛化到新物体、新配置 | P5, P11 |
| Prob15 | 仿真-真实迁移 | 仿真训练的策略到真实机器人部署 | P9, P15 |
| Prob16 | 噪声演示下的双臂精细操作 | 单条噪声示教轨迹下完成双臂长程任务 | P16 |
| Prob17 | 遮挡环境双臂协同 | 严重视觉遮挡下的双臂协调与形变跟踪 | P17 |
| Prob18 | 长程精细装配 | 多阶段、接触富集的长时序装配任务 | P18 |
| Prob19 | 柔性体双臂数据稀缺 | 双臂柔性体操作数据难以大规模采集，成本极高 | P19 |
| Prob20 | 单臂实现双臂布操作 | 用单机械臂达到双臂级布操作效果同时降低硬件复杂度 | P20 |
| Prob21 | 任务特定示教数据依赖 | VLA依赖任务特定人类示教，泛化差，采集成本高 | P21 |
| Prob22 | 布料动态建模 | 布料拓扑结构和动态变化难以精确建模 | P22 |
| Prob23 | 双臂对称性未建模 | 现有方法忽视双臂形态和任务的内在对称性 | P32 |
| Prob24 | 布料世界模型Scaling | 布料操作需要理解复杂物理，但现有世界模型Scaling能力有限 | P33 |
| Prob25 | 视觉遮挡环境双臂操作 | 相机固定在机器人头部时严重遮挡，双臂操作缺乏信息 | P34 |
| Prob26 | 少样本双臂泛化 | 双臂泛化需要大量任务特定人类示教，成本极高 | P35 |
| Prob27 | 柔性体双臂数据稀缺 | 双臂柔性体操作数据难以大规模采集 | P36 |
| Prob28 | 双臂视频数据多样性不足 | 双臂演示数据视觉多样性有限，难以跨视角/物体/构型泛化 | P37 |
| Prob29 | 推理时动作分块长度固定 | 现有方法使用固定长度动作分块，无法自适应复杂场景 | P39 |
| Prob30 | 灵巧抓取可控性低 | 灵巧抓取缺乏高层语义引导，难以精确控制抓取策略 | P40 |
| Prob31 | 长程操作任务分解困难 | 复杂多阶段操作缺乏自动PDDL域合成，难以从少样本示教学习 | P41 |
| Prob32 | VLA缺乏长程记忆 | VLA模型缺乏多尺度记忆机制，无法维护长期任务上下文 | P42 |
| Prob33 | 世界模型对次优动作泛化差 | 现有世界模型依赖最优动作数据，无法对偏离轨迹进行可靠预测 | P43 |
| Prob34 | 跨本体数据不对应 | 不同机器人本体之间数据难以建立有效对应关系，数据迁移效率低 | P44 |
| Prob37 | 精密装配的力感知需求 | 双臂微操作缺乏低成本、高精度、多轴力反馈能力，限制了接触力控制和精密装配 | P49 |
| Prob38 | 灵巧手抓取的物理可行性 | 现有抓取规划将物体表面视为均质，忽视非均匀力学特性，导致精细物体损坏 | P50 |
| Prob45 | 双臂joint affordance定位+臂分配 | 双臂操作中"在哪里交互"与"用哪只臂交互"的联合推理，语义级操作分配问题 | P57 |
| Prob46 | 双臂预备操作协调 | 一臂如何执行有效的预备动作以支持另一臂完成目标动作 | P58 |
| Prob47 | 双臂长期任务规划 | 长期多步骤双臂任务中的时序规划和协调 | P58, P60, P61 |
| Prob48 | 双臂几何协调与碰撞避免 | 双臂操作中的空间协调和臂间碰撞问题 | P59 |
| Prob49 | 密集杂乱环境双臂操作 | 高密度视觉杂乱场景下的双臂操作和抗干扰 | P60 |
| Prob50 | 接触丰富长期操作稳定性 | 接触丰富任务中部分可观测性和子任务转换稳定性 | P61 |
| Prob51 | 单次演示双臂策略泛化 | 接触丰富双臂操作中仅有单条人类演示时如何泛化到分布外状态和扰动 | P45 |
| Prob52 | 精密微操作力反馈融合 | 精密操作中视觉策略缺乏触觉/力反馈导致抓取破损和力控制不稳定 | P46 |
| Prob53 | 微尺度变形体sim2real | 微尺度表面接触效应难以建模，传统仿真到真实迁移效果差 | P47 |
| Prob54 | 双臂DLO操作观察差距 | 视觉策略在双臂绳索操作中受遮挡限制，与物理一致的状态表示之间存在可观测性差距 | P48 |

### 1.4 数据集节点（Dataset）

| 节点ID | 数据集名称 | 描述 | 关联论文 |
|--------|------------|------|----------|
| D1 | Bimanual Cable Manipulation | 双臂线缆操作数据集（开源，多视角+本体感知+故障标注） | P1 |
| D2 | Push-T | 用于基础方法对比的仿真数据集 | P1 |
| D3 | RLBench | 标准化机器人学习基准环境 | P13 |
| D4 | 3-clip/4-clip DLO routing | 电缆多夹子布线任务场景 | P3 |
| D5 | ALOHA演示数据 | 双臂遥操作收集的高质量演示 | P5, P6, P10 |
| D6 | DLO轨迹数据集 | 30,000模拟+568真实DLO追踪样本 | P8 |
| D7 | FFC插入任务 | 柔性扁平电缆插入仿真环境 | P9 |
| D8 | WBCD比赛任务 | 桌面服务任务（桌布展开、容器对齐等） | P10 |
| D9 | RoboTwin benchmark | CVPR2025双臂协作基准 | P12 |
| D10 | DexGarmentLab | 2500+3D衣物资产的灵巧操作环境 | P14 |
| D11 | 柔性袋操作数据集 | 袋抓取、伸展、折叠任务 | P15 |
| D12 | SoftMimicGen仿真数据集 | 覆盖stuffed animal/rope/tissue/towel的自动化仿真双臂操作数据，4种构型 | P19, P36 |
| D13 | EFM-10 benchmark | ICRA 2026 探索+专注双臂操作基准，4类10个任务 | P34 |
| D14 | BAPData | 双臂主动感知数据集，包含EFM-10任务的双臂协同操作数据 | P34 |
| D15 | VLBiMan评估任务集 | 工具使用+多物体双臂任务，跨构型泛化验证集 | P35 |

### 1.5 指标节点（Metric）

| 节点ID | 指标名称 | 描述 | 关联论文 |
|--------|----------|------|----------|
| Met1 | 故障检测率 (Failure Detection Rate) | 检测出真实故障的比例 | P1 |
| Met2 | 成功率 (Success Rate) | 任务完成比例 | P2, P3, P5, P6, P7, P13, P14 |
| Met3 | 插入夹子数 | DLO routing任务中成功插入的夹子数量 | P3 |
| Met4 | Episode长度 | 任务完成的步数/时间 | P3 |
| Met5 | 零样本泛化准确率 | 新任务上的成功率 | P11 |
| Met6 | 协调性指标 (Coordination) | 双臂动作协调程度 | P12 |
| Met7 | 同步性指标 (Synchronization) | 双臂时序同步程度 | P12 |
| Met8 | 任务完成度 (Task Completion) | 任务完成质量 | P12 |
| Met9 | 策略参数量 | 模型大小，计算效率 | P1 |
| Met10 | 平均插入时间 | 任务执行效率 | P9 |

### 1.6 代码仓库节点（CodeRepo）

| 节点ID | 仓库名称/链接 | 状态 | 关联论文 |
|--------|---------------|------|----------|
| C1 | 未明确开源（Cosmos Tokenizer第三方） | - | P1 |
| C2 | ManiGaussian_Bimanual (GitHub) | 开源 (43 stars) | P13 |
| C3 | ALOHA | 开源 | P5, P6, P10 |
| C4 | DexGarmentLab (GitHub + HuggingFace) | 开源 | P14 |
| C5 | 未明确 | 预计开源 | P3 |
| C6 | 未明确 | - | P9 |
| C7 | ManiGaussian++ (GitHub) | 开源 | P17 |
| C8 | DemoBot | 未明确 | P16 |
| C9 | StARe-VLA | 未明确 | P18 |
| C10 | EquiBim | 未明确 | P32 |
| C11 | Bimanual Active Perception | 未明确 | P34 |
| C12 | VLBiMan | 未明确 | P35 |
| C13 | SoftMimicGen | 预计开源 | P36 |

---

## 2. 关系网络

### 2.1 方法-问题解决关系 (solves)

```
M1 (概率世界模型) -solves-> Prob1 (双臂故障检测)
M2+M3 (状态扩散+逆动力学) -solves-> Prob2 (双臂协调动作生成)
M4 (VLM+RL层级) -solves-> Prob3 (柔性体长程规划)
M5+M6 (残差策略+柔性接口) -solves-> Prob4 (接触丰富操作微调)
M7+M8 (扩散策略+ACT) -solves-> Prob5 (低成本平台精细操作)
M10 (异构自回归) -solves-> Prob6 (柔性体状态估计)
M11+M12 (视觉近似+SAM2/VLM) -solves-> Prob7 (柔性电缆插入)
M13 (VR遥操作) -solves-> Prob8 (遥操作vs自主权衡)
M14 (协调感知表示) -solves-> Prob9 (零样本双臂泛化)
M15+M16 (Leader-Follower+高斯WM) -solves-> Prob2 (双臂协调)
M17+M18 (SOI+神经动力学+MPC) -solves-> Prob11 (柔性袋操作)
M19 (HALO架构) -solves-> Prob12 (衣物灵巧操作)
M20 (残差RL子目标) -solves-> Prob16 (噪声演示双臂精细操作)
M21 (分层高斯WM) -solves-> Prob17 (遮挡环境双臂协同)
M22 (阶段感知RL) -solves-> Prob18 (长程精细装配)
M23 (仿真数据生成) -solves-> Prob19 (柔性体双臂数据稀缺)
M24+M25+M26 (视觉触觉+PC/PE+SD) -solves-> Prob20 (单臂实现双臂布操作)
M27+M28+M29 (ATARA+逆动力学) -solves-> Prob21 (任务特定示教依赖)
M30 (GNN动态建模) -solves-> Prob22 (布料动态建模)
M31+M32 (双侧等变约束+对称归纳偏置) -solves-> Prob23 (双臂对称性未建模)
M33+M34 (DreamerV2布料WM+空中展开) -solves-> Prob24 (布料世界模型Scaling)
M35+M36 (BAP策略+EFM benchmark) -solves-> Prob25 (视觉遮挡环境双臂操作)
M38+M39 (任务感知分解+VLG) -solves-> Prob26 (少样本双臂泛化)
M40 (自动化柔性体仿真数据) -solves-> Prob27 (柔性体双臂数据稀缺)
M41 (CRAFT视频扩散数据生成) -solves-> Prob19 (柔性体双臂数据稀缺), Prob14 (分布外泛化)
M42 (闭环共操作自适应控制) -solves-> Prob2 (双臂协调动作生成), Prob3 (柔性体长程规划)
M43 (推理时自适应动作分块) -solves-> Prob18 (长程精细装配), Prob13 (长程误差累积)
M44 (Taxonomy引导灵巧抓取) -solves-> Prob5 (低成本平台精细操作), Prob14 (分布外泛化)
M45 (VLM+PDDL神经符号规划) -solves-> Prob3 (柔性体长程规划), Prob13 (长程误差累积), Prob18 (长程精细装配)
M46 (多尺度VLA记忆) -solves-> Prob18 (长程精细装配), Prob13 (长程误差累积)
M47 (世界模型正向/逆向不对称验证) -solves-> Prob1 (双臂故障检测), Prob3 (长程规划)
M48 (数据类比跨本体迁移) -solves-> Prob21 (任务特定示教依赖), Prob26 (少样本双臂泛化)
M49 (Delta6低成本6-DOF F/T传感) -solves-> Prob37 (精密装配的力感知需求), Prob5 (低成本平台精细操作)
M63 (PGDG物理接地数据) -solves-> Prob51 (单次演示双臂策略泛化), Prob2 (双臂协调), Prob4 (接触丰富操作微调)
M64 (主-微残差架构) -solves-> Prob52 (精密微操作力反馈融合), Prob4 (接触丰富操作微调), Prob37 (精密装配的力感知需求)
M65 (简化仿真+闭环视觉) -solves-> Prob53 (微尺度变形体sim2real), Prob15 (仿真-真实迁移)
M66 (粒子物理状态演化) -solves-> Prob54 (双臂DLO操作观察差距), Prob6 (柔性体状态估计), Prob3 (柔性体长程规划)
M50 (力图感知抓取规划) -solves-> Prob38 (灵巧手抓取的物理可行性), Prob5 (低成本平台精细操作)
M8+M9 (分层ACT/IL) -solves-> Prob13 (长程误差累积)
M7 (扩散策略) -solves-> Prob14 (分布外泛化)
```

### 2.2 论文-方法使用关系 (uses)

```
P1 -uses-> M1 (概率世界模型), Cosmos Tokenizer, VAE, 共形预测
P2 -uses-> M2 (状态扩散), M3 (逆动力学)
P3 -uses-> M4 (VLM+RL层级), GPT-5
P4 -uses-> M5 (残差策略), M6 (柔性接口), DAgger
P5 -uses-> M7 (扩散策略), M8 (ACT)
P6 -uses-> M8 (ACT), 动作分块
P7 -uses-> M9 (分层模仿学习)
P8 -uses-> M10 (异构自回归追踪)
P9 -uses-> M11 (视觉近似), M12 (SAM2+VLM), SAC, CoDER
P10 -uses-> M8 (ACT), M13 (VR遥操作)
P11 -uses-> M14 (协调感知视觉表示)
P12 -uses-> 标准双臂协作方法
P13 -uses-> M15 (Leader-Follower), M16 (高斯世界模型), Perceiver-Actor²
P14 -uses-> M19 (HALO), M7 (扩散策略)
P15 -uses-> M17 (SOI神经动力学), M18 (MPC), GNN
P16 -uses-> M20 (残差RL子目标), 模仿学习, 强化学习
P17 -uses-> M21 (分层高斯WM), 动态3DGS, Perceiver-Actor
P18 -uses-> M22 (阶段感知RL), VLA, 技能库, 奖励建模
P19 -uses-> M23 (自动化仿真数据生成), 高保真仿真, 跨构型数据迁移
P20 -uses-> M24 (视觉触觉夹持器), M25 (PC-Net+PE-Net), M26 (SD-Net触觉合成), VFM backbone
P21 -uses-> M27 (ATARA随机动作), M28 (双臂解耦逆动力学), M29 (方向感知解码器), 视频条件验证
P22 -uses-> M30 (GNN动态建模), 图神经网络, 隐式物理建模
P32 -uses-> M31 (双侧等变约束), M32 (对称归纳偏置), 群论, 对称变换
P33 -uses-> M33 (DreamerV2布料WM), M34 (空中布料展开), 表面法线输入, 数据增强
P34 -uses-> M35 (BAP策略), M36 (EFM-10), M37 (I+R联合优化), 模仿学习, 力觉传感
P35 -uses-> M38 (任务感知分解), M39 (VLG定位), VLM, 语义解析, 几何可行性约束
P36 -uses-> M40 (自动化柔性体仿真数据), 高保真仿真, Isaac Gym/MuJoCo, 多构型迁移
P37 -uses-> M41 (CRAFT视频扩散), Canny边缘引导, 视频扩散Transformer (VDiT), Sim2Real增强, 动作标签生成
P38 -uses-> M42 (闭环共操作自适应控制), 投影自适应控制, 闭环链约束, 连续体机器人
P39 -uses-> M43 (推理时自适应动作分块), VLA, 自适应时间步, 动作块长度优化
P40 -uses-> M44 (Taxonomy引导), 稀疏层次taxonomy, 灵巧抓取综合, GPT-4V视觉理解
P41 -uses-> M45 (VLM+PDDL神经符号), VLM, Answer Set Programming, PDDL规划域合成, 技能分割
P42 -uses-> M46 (多尺度VLA记忆), 长期语义记忆, 工作记忆, 场景记忆, VLA架构
P43 -uses-> M47 (世界模型验证), 前向世界模型, 逆向世界模型, 不确定性量化, 策略优化
P44 -uses-> M48 (数据类比跨本体), 数据类比, 跨本体对应, 双臂协调损失
P49 -uses-> M49 (Delta6低成本6-DOF F/T传感), 力阻抗控制, 序列模型（MLP/LSTM）, 3D打印制造
P45 -uses-> M63 (PGDG物理接地数据), 物理采样器, 数据集策展器, 短视界采样ReLabel, GR00T微调
P46 -uses-> M64 (主-微残差架构), 扩散策略(DP), 自适应触觉融合, 力混合PBIC执行, M2-ResiPolicy
P47 -uses-> M65 (简化仿真+闭环视觉), PPO, 实时视觉反馈(40Hz), 双夹持器微操作
P48 -uses-> M66 (粒子物理状态演化), ACT, 多视图融合, XPBD仿真, 遥操作
P50 -uses-> M50 (力图感知抓取规划), SAM3D 3D重建, Isaac Sim, 几何有效性过滤, 手指级阻抗控制
P57 -uses-> M56 (VLM引导语义-几何affordance推理), M57 (层级化双臂affordance预测), M58 (任务感知双臂抓取), 多视角RGB-D融合, 6-DoF grasp候选生成
P57 -solves-> Prob45 (双臂joint affordance定位+臂分配)
P57 -extends-> 传统几何affordance预测方法 (从纯几何→语义-几何联合推理；增加臂间分配)
P57 -competes_with-> 仅几何affordance基线, 纯语义分割基线
```

### 累计状态（截至2026-04-15）
- 论文: P1-P57（57篇）
- 方法: M1-M58（58个）
- 问题: Prob1-Prob45（45个）
- 数据集: D1-D19（19个）

*更新日期: 2026-04-15*
*本次更新: +1论文节点（P57 Task-Aware Bimanual Affordance）/ +3方法节点（M56-M58）/ +1问题节点（Prob45）/ +约6条关系*

### 2.3 方法-数据集评估关系 (evaluated_on)
```
M1 -evaluated_on-> D1 (Bimanual Cable), D2 (Push-T)
M2+M3 -evaluated_on-> D3 (RLBench任务)
M4 -evaluated_on-> D4 (3-clip/4-clip DLO)
M5 -evaluated_on-> 插入、穿线、折叠、线缆routing任务
M7+M8 -evaluated_on-> D5 (ALOHA演示数据)
M10 -evaluated_on-> D6 (DLO轨迹)
M11 -evaluated_on-> D7 (FFC插入)
M14 -evaluated_on-> 多种novel manipulation任务
M15+M16 -evaluated_on-> D3 (RLBench), 真实机器人9任务
M19 -evaluated_on-> D10 (DexGarmentLab 15任务)
M17 -evaluated_on-> D11 (柔性袋操作)
M23 -evaluated_on-> D12 (SoftMimicGen仿真数据集), 4种机器人构型
M24+M25+M26 -evaluated_on-> 布料展开/抓取真实机器人任务
M28+M29 -evaluated_on-> lift/pick-place/clicking双臂任务
M30 -evaluated_on-> 布料展开/折叠/悬挂双臂任务
M31+M32 -evaluated_on-> RoboTwin双臂平台, 仿真+真实双臂操作
M33+M34 -evaluated_on-> 多种布料类型, 真实机器人空中展开
M35 -evaluated_on-> D14 (BAPData), EFM-10 benchmark
M38+M39 -evaluated_on-> D15 (VLBiMan评估集), 工具使用+多物体任务, 跨构型迁移验证
```

### 2.4 方法扩展关系 (extends)

```
P2 (Coordinated Bimanual) -extends-> P2 (Diffusion Policy思路，扩散对象从动作变为状态)
P5 (ALOHA Unleashed) -extends-> P6 (ALOHA/ACT基础上的工程优化)
P13 (ManiGaussian++) -extends-> ManiGaussian (单臂→双臂扩展)
P14 (DexGarmentLab) -extends-> 单手衣物操作方法 (双臂扩展)
P15 (Deformable Bag) -extends-> 传统DOM方法 (引入SOI新概念)
P16 (DemoBot) -extends-> CR-DAgger (P4) (单臂残差→双臂扩展, 引入子目标提取)
P17 (ManiGaussian++) -extends-> ManiGaussian (P13前作), Perceiver-Actor² (双臂高斯WM)
P18 (StARe-VLA) -extends-> VLA基础模型 (增加阶段感知机制)
P19 (SoftMimicGen) -extends-> 仿真数据生成范式 (从刚体→柔性体+双臂扩展)
P20 (Touch G.O.G.) -extends-> G.O.G.(2401.10702) (单臂夹持器→增加触觉感知)
P21 (AnyPos) -extends-> VLA任务条件范式 (任务特定→任务无关动作解耦)
P22 (GraphGarment) -extends-> GNN动态建模方法 (通用→布操作专用)
P32 (EquiBim) -extends-> 模仿学习策略方法 (引入对称性约束作为归纳偏置)
P33 (Cloth WM Scaling) -extends-> DreamerV2世界模型 (从通用→布料专用，增强表面法线输入)
P34 (Bimanual Active Perception) -extends-> 主动感知方法 (从单臂→双臂，提出双臂协同感知新范式)
P35 (VLBiMan) -extends-> VLA任务条件方法 (单次示教+语义定位实现零重训练泛化)
P36 (SoftMimicGen) -extends-> 仿真数据生成范式 (从刚体→柔性体+双臂多构型)
P49 (Delta6) -extends-> 传统6-DOF F/T传感器 (ATI/robotiq万元方案→百元级3D打印；引入序列模型标定取代人工标定)
P50 (Force-Map Grasp) -extends-> 传统几何抓取规划 (从均质表面假设→非均匀力学感知；增加手指级阻抗控制)
```

### 2.5 竞争关系 (competes_with)

```
P1 (World Models) -competes_with-> 传统统计异常检测方法、分布外检测(OOD)方法
P2 (State Diffusion) -competes_with-> Diffusion Policy (Chi et al.)、端到端BC
P3 (Hierarchical DLO) -competes_with-> Luo et al. (3-clip routing imitation learning)
P4 (CR-DAgger) -competes_with-> 标准DAgger、finetuning、retraining-from-scratch
P5 (ALOHA Unleashed) -competes_with-> ACT、BCO、RT-1/RT-2
P9 (RL for Cable) -competes_with-> 人工示教、传统RL方法 (SAC)
P11 (Ag2x2) -competes_with-> 纯视觉基础模型 (R3M, VIP, MOO)、task-specific训练方法
P13 (ManiGaussian++) -competes_with-> Perceiver-Actor²、ManiGaussian (前作)
```

### 2.6 引用关系 (cites)

```
P1 -cites-> Cosmos Tokenizer (NVIDIA), VAE, 共形预测相关工作
P2 -cites-> Diffusion Policy, BIDeX, 双臂操作相关
P3 -cites-> VLM-PC, SoftGym, IsaacLab, SAC, Luo et al. DLO routing
P4 -cites-> DAgger (Ross et al.), Human-In-the-Loop, Diffusion Policy
P5 -cites-> ACT, BCO, RT-1/RT-2, Mobile ALOHA
P6 -cites-> BC-RNN, BC-Transformer, GMM
P7 -cites-> 分层强化学习, 端到端模仿学习
P8 -cites-> 柔性物体操作相关 (DLO manipulation)
P9 -cites-> SAM2, GPT-4o, R3M, VIP, MVP, DINOv2, CLIP
P10 -cites-> ACT, Open-TeleVision, Diffusion Policy
P11 -cites-> R3M, VIP, MOO, RT系列, OXE
P13 -cites-> ManiGaussian, Perceiver-Actor², Gaussian Splatting
P14 -cites-> FlingBot, ClothFunnel, SoftGym
P15 -cites-> DLOW, Visual Hint, ALOHA, DexCap
P16 -cites-> CR-DAgger (P4), Diffusion Policy, 分层强化学习
P17 -cites-> ManiGaussian, Perceiver-Actor², Gaussian Splatting, 动态场景重建
P18 -cites-> VLA模型 (RT系列, π0), 分层RL, 技能库方法
P32 -cites-> 对称性学习相关, RoboTwin, 扩散策略, ACT/ALOHA
P33 -cites-> DreamerV2, DreamerV3, 布料操作相关, 仿真数据增强方法
P34 -cites-> 主动感知相关, 模仿学习, 力觉传感, RoboTwin
P35 -cites-> VLM, 视觉语言模型, 扩散策略, ACT/ALOHA, 跨构型迁移
P36 -cites-> SoftGym, Isaac Gym, 仿真数据生成, 刚体→柔性体迁移
```

---

## 3. 引用网络分析

### 3.1 枢纽论文（Hub Papers）- 高影响力核心工作

| 论文 | 年份 | 核心贡献 | 被引频次(估计) | 枢纽特征 |
|------|------|----------|----------------|----------|
| ACT/ALOHA (P6) | 2023 | 低成本双臂平台+动作分块Transformer | 高 | 大量后续工作基于ACT/ALOHA扩展 |
| ALOHA Unleashed (P5) | 2024 | 扩散策略+泛化能力提升 | 高 | 已成为双臂精细操作的事实baseline |
| Diffusion Policy (相关) | 2023 | 扩散模型用于机器人操作 | 极高 | 多个论文使用作为方法组件 |

**枢纽特征分析**：
- ACT/ALOHA系列是双臂操作领域的"基础设施"
- 扩散策略成为动作生成的主流范式
- 低成本硬件平台降低了研究门槛，形成正反馈

### 3.2 桥梁论文（Bridge Papers）- 跨领域连接

| 论文 | 连接领域 | 桥梁作用 |
|------|----------|----------|
| Hierarchical DLO (P3) | VLM+RL → 柔性体操作 | 首次将VLM in-context learning用于DLO |
| RL for Cable Insertion (P9) | RL → 柔性体+工业应用 | SAM2/VLM零样本用于柔性插入 |
| Ag2x2 (P11) | 视觉基础模型 → 双臂操作 | agent-agnostic视觉表示连接视觉与操作 |
| ManiGaussian++ (P13) | 世界模型 → 双臂操作 | 高斯世界模型扩展到双臂 |

**桥梁特征分析**：
- VLM/LLM与机器人操作的结合是跨领域热点
- 零样本泛化能力连接视觉基础模型与机器人
- 世界模型方法从单臂向双臂迁移

### 3.3 新星论文（Emerging Papers）- 最近发表且有潜力

| 论文 | 年份 | 潜力分析 |
|------|------|----------|
| Foundational World Models (P1) | 2026 | ICRA 2026最新，故障检测+世界模型结合，实用性强 |
| Hierarchical DLO (P3) | 2025 | VLM+RL新范式，长程规划能力 |
| Ag2x2 (P11) | 2025 | IROS 2025 Oral，零样本泛化有差异化 |
| RoboTwin (P12) | 2025 | CVPR 2025 benchmark，可能成为标准基线 |
| DexGarmentLab (P14) | 2025 | NeurIPS 2025 Spotlight，首个双臂衣物环境 |
| SoftMimicGen (P19) | 2026 | arXiv 2026.03，仿真数据+双臂柔性体，解决数据稀缺瓶颈 |
| Touch G.O.G. (P20) | 2026 | arXiv 2026.03，触觉感知+单臂达双臂效果，微装配传感方案 |
| AnyPos (P21) | 2025 | 任务无关动作范式，30倍数据采集加速，直接服务微装配数据痛点 |

**新星特征分析**：
- 2024-2026年论文占据主导
- VLM/LLM集成、零样本能力是新兴热点
- Benchmark论文开始出现，领域走向成熟

---

## 4. 聚类结果

### 4.1 论文聚类

基于方法论和研究问题，**19篇论文**可分为以下**4个主要聚类**：

#### 聚类A：模仿学习与动作生成（7篇）
**核心方法**：行为克隆、扩散策略、动作分块

| 论文 | 关键方法 |
|------|----------|
| P5 ALOHA Unleashed | 扩散策略平台 |
| P6 ACT/ALOHA | 动作分块Transformer |
| P10 VR Teleoperation | ACT+VR遥操作 |
| P2 Coordinated Bimanual | 状态扩散+逆动力学 |
| P7 Multi-Stage Cable | 分层模仿学习 |
| P14 DexGarmentLab | HALO扩散策略 |
| P21 AnyPos | 任务无关动作+逆动力学 |

**聚类特征**：
- 主流方法范式
- 关注从演示数据学习策略
- 侧重动作生成质量

#### 聚类B：感知与状态估计（5篇）
**核心方法**：视觉追踪、状态重建、感知融合

| 论文 | 关键方法 |
|------|----------|
| P8 HANDLOOM | 异构自回归DLO追踪 |
| P15 Deformable Bag | SOI神经动力学 |
| P11 Ag2x2 | 协调感知视觉表示 |
| P20 Touch G.O.G. | 视觉触觉传感+单臂双臂效果 |
| P22 GraphGarment | GNN布动态建模 |

**聚类特征**：
- 关注"如何理解场景状态"
- 涉及柔性体建模
- 为动作执行提供前提

#### 聚类C：世界模型与规划（3篇）
**核心方法**：世界模型、层级规划、长期预测

| 论文 | 关键方法 |
|------|----------|
| P1 Foundational World Models | 概率世界模型+异常检测 |
| P13 ManiGaussian++ | 高斯世界模型+Leader-Follower |
| P3 Hierarchical DLO | VLM高层规划+RL低层控制 |

**聚类特征**：
- 强调对未来状态的预测
- 层级分解是共同主题
- 与长程任务强相关

#### 聚类D：人机协作与泛化（3篇）
**核心方法**：人在环路、遥操作、零样本泛化

| 论文 | 关键方法 |
|------|----------|
| P4 CR-DAgger | 残差策略+柔性接口 |
| P9 RL for Cable Insertion | SAM2+VLM零样本 |
| P12 RoboTwin | 双臂协作基准 |

**聚类特征**：
- 关注人机交互或自主泛化
- 实用导向
- 工业应用背景

#### 聚类E：数据与仿真生成（1篇）
**核心方法**：合成数据、仿真环境、数据自动化

| 论文 | 关键方法 |
|------|----------|
| P19 SoftMimicGen | 自动化仿真数据生成+跨构型迁移 |

**聚类特征**：
- 解决数据稀缺问题
- 推动数据驱动方法覆盖柔性体
- 新兴方向，与微装配数据瓶颈直接相关

### 4.2 方法-数据集空白地带

通过分析关系网络，识别出以下**空白地带**：

| 空白领域 | 现状 | 机会 |
|----------|------|------|
| **微型装配专用数据集** | 现有数据集多为宏观尺度（cm级） | 构建mm/μm级微装配benchmark |
| **双臂+柔性体+力反馈** | 数据集多纯视觉或单模态 | 引入F/T传感器数据 |
| **长程双臂协作** | 缺乏多步骤双臂序列任务 | 设计复杂装配流程数据集 |
| **零样本双臂+柔性体** | Ag2x2仅视觉，无柔性体 | 扩展到柔性物体零样本操作 |
| **实时故障恢复** | 仅有P1故障检测，无恢复 | 数据集应包含恢复轨迹 |

---

## 5. 研究空白与机会

### 5.1 核心研究空白

#### 空白1：微型尺度物理建模与感知
- **现状**：所有方法处理cm级物体，微装配需要mm/μm级
- **缺口**：
  - 微观力学（表面张力、范德华力）建模
  - 高分辨率视觉/显微视觉
  - 精密力控
- **关联论文**：P3（Hierarchical DLO）提出微型化机会

#### 空白2：双臂+柔性体+力反馈联合建模
- **现状**：柔性体力控研究多为单臂，双臂协调研究多为刚体
- **缺口**：
  - 柔性体双臂协调的动力学
  - 力位混合控制
  - 触觉反馈集成
- **关联论文**：P2（状态扩散）、P9（RL电缆插入）、P15（SOI）

#### 空白3：长程高可靠任务执行
- **现状**：现有方法在5-10步后成功率急剧下降
- **缺口**：
  - 误差累积抑制
  - 主动故障检测与恢复
  - 层级规划+执行监控
- **关联论文**：P1（世界模型异常检测）、P7（分层IL）

#### 空白4：零样本双臂柔性操作
- **现状**：Ag2x2(P11)处理零样本刚体操作，无柔性体
- **缺口**：
  - 柔性体零样本泛化
  - VLM理解柔性体物理特性
  - 跨物体类别迁移
- **关联论文**：P9（SAM2+VLM零样本）、P14（DexGarmentLab）

### 5.2 高价值研究机会

#### 机会1：双臂协同DLO微型化路由 [短平快]
- **基础**：P3 Hierarchical DLO的层级框架
- **扩展**：单臂→双臂、cm级→mm级
- **风险**：低，直接利用已有框架
- **预期产出**：论文+系统原型

#### 机会2：力-视觉-触觉融合的双臂精细操作 [中期]
- **基础**：P9 RL电缆插入 + P14 HALO架构
- **创新**：引入F/T传感器，融合多模态感知
- **风险**：中，传感器集成复杂度
- **预期产出**：可发表在IROS/ICRA

#### 机会3：世界模型驱动的自主故障恢复 [高风险高回报]
- **基础**：P1 Foundational World Models
- **创新**：从检测→恢复，反事实推理生成纠错动作
- **风险**：高，需突破世界模型长程预测能力
- **预期产出**：原创性强，可能开创子方向

#### 机会4：Foundation Model + 双臂微型装配 [高风险高回报]
- **基础**：P3 VLM+RL + P11 零样本泛化
- **创新**：利用VLM理解微型装配任务指令，zero-shot执行
- **风险**：高，微型场景VLM感知可能不足
- **预期产出**：范式级突破潜力

### 5.3 建议研究路线图

```
阶段1 (0-6个月)：基础能力建设
├── 基于P3框架实现双臂DLO routing
├── 采集微型线缆操作数据集
└── 验证层级规划在双臂场景有效性

阶段2 (6-12个月)：核心创新
├── 引入力反馈控制
├── 开发故障检测+恢复机制
└── 提升长程任务成功率到>80%

阶段3 (12-24个月)：前沿探索
├── VLM零样本微型装配
├── 仿真-真实高效迁移
└── 构建微型装配benchmark
```

---

## 6. 总结

本知识图谱覆盖了**22篇**双臂机器人微装配领域的关键论文，形成了以下核心洞见：

1. **领域处于快速发展期**：2023-2026年论文占比100%，新方法新范式不断涌现

2. **技术主线清晰**：
   - 模仿学习（ACT/扩散策略）→ 主流动作生成范式
   - 世界模型 → 长程规划与预测
   - VLM/LLM集成 → 智能规划与零样本泛化
   - 3DGS + 高斯世界模型 → 解决遮挡与柔性体建模的新前沿
   - **合成仿真数据 → 解决柔性体数据稀缺的新方向**（P19 SoftMimicGen）
   - **触觉感知+低成本传感 → 微操作感知新范式**（P20 Touch G.O.G.）

3. **核心空白明确**：微型尺度、双臂+柔性体+力反馈联合、长程可靠执行、零样本柔性操作

4. **研究机会窗口**：建议以"双臂协同DLO微型化"为切入点，中期发展力-视觉融合，后期探索VLM零样本微装配

5. **本轮新增核心机会**：
   - **P19 SoftMimicGen**：双臂柔性体数据瓶颈的直接解法，建议优先整合
   - **P21 AnyPos**：任务无关动作范式大幅降低微装配数据采集成本
   - **P20 Touch G.O.G.**：触觉传感方案可迁移至微型线缆感知

---

*报告生成：Research OS Knowledge Graph Builder*  
*数据来源：22篇论文深度分析（含2026-04-03每日更新3篇 + 2026-04-04每日更新4篇）*
*本次更新：P19 SoftMimicGen, P20 Touch G.O.G., P21 AnyPos, P22 GraphGarment*
*新增节点：P19-P22论文节点(4) + M23-M30方法节点(8) + Prob19-Prob22问题节点(4) + D12数据集(1) = 17个节点*
*新增关系：论文-方法(5) + 方法-问题solves(6) + extends(4) + cites(4) = ~19条关系*

---

*本文件末尾由 2026-04-05 每日更新追加*

---

## 7. 2026-04-05 每日更新

### 7.1 新增论文节点（P23-P48）

| 节点ID | 论文标题 | 会议/期刊 | 年份 | 核心主题 |
|--------|----------|-----------|------|----------|
| P23 | EquiBim: Learning Symmetry-Equivariant Policy for Bimanual Manipulation | arXiv:2603 | 2026 | 双臂对称等变策略 |
| P24 | Bi-HIL: Bilateral Control-Based Multimodal Hierarchical Imitation Learning for Long-Horizon Contact-Rich Robotic Manipulation | arXiv:2603 | 2026 | 双侧控制+层级IL+关键帧记忆 |
| P25 | RoTri-Diff: A Spatial Robot-Object Triadic Interaction-Guided Diffusion Model for Bimanual Manipulation | arXiv:2603 | 2026 | 三元交互扩散模型 |
| P26 | Unified Learning of Temporal Task Structure and Action Timing for Bimanual Robot Manipulation | arXiv:2603 | 2026 | 时序任务结构+动作时序 |
| P27 | PhysGraph: Physically-Grounded Graph-Transformer Policies for Bimanual Dexterous Hand-Tool-Object Manipulation | arXiv:2603 | 2026 | 物理约束图Transformer |
| P28 | Contact Coverage-Guided Exploration for General-Purpose Dexterous Manipulation | arXiv:2603 | 2026 | 接触覆盖引导探索 |
| P34 | Tactile-Conditioned Diffusion Policy for Force-Aware Robotic Manipulation | arXiv:2510 | 2025 | 触觉条件扩散力感知 |
| P38 | TacUMI: A Multi-Modal Universal Manipulation Interface for Contact-Rich Tasks | arXiv:2601 | 2026 | 多模态通用操纵接口 |
| P39 | Hierarchical DLO Routing with RL and In-Context Vision-Language Models | arXiv:2510 | 2025 | VLM情境学习+DLO层级路由 |
| P41 | Reinforcement Learning for Robotic Insertion of Flexible Cables in Industrial Settings | arXiv:2509 | 2025 | 柔性电缆插入RL |
| P46 | Bridging the Simulation-to-Experiment Gap with Generative Models using Adversarial Distribution Alignment | arXiv:2604 | 2026 | sim2real对抗分布对齐 |
| P47 | MEM: Multi-Scale Embodied Memory for Vision Language Action Models | arXiv:2603 | 2026 | 多尺度嵌入式记忆 |
| P48 | World Action Verifier: Self-Improving World Models via Forward-Inverse Asymmetry | arXiv:2604 | 2026 | 世界模型自验证 |

### 7.2 新增方法节点（M31-M43）

| 节点ID | 方法名称 | 描述 | 关联论文 |
|--------|----------|------|----------|
| M31 | 对称等变策略 (Symmetry-Equivariant Policy) | 利用双臂物理对称性作为归纳偏置，减少学习复杂度 | P23 |
| M32 | 双侧控制+子任务级进度率 (Bilateral Control + Subtask Progress Rate) | 双侧控制实现双臂协调，subtask进度率驱动层级IL | P24 |
| M33 | 关键帧记忆 (Keyframe Memory) | 存储关键帧状态用于长程任务重规划 | P24 |
| M34 | 三元交互扩散 (Triadic Interaction-Guided Diffusion) | 将Robot-Object-Environment作为三元组联合建模 | P25 |
| M35 | 时序任务结构学习 (Temporal Task Structure Learning) | 从数据中学习任务阶段划分和动作时序 | P26 |
| M36 | 动作时序预测 (Action Timing Prediction) | 预测双臂动作的时间对齐和同步 | P26 |
| M37 | 物理约束Graph-Transformer (Physically-Grounded Graph-Transformer) | 图Transformer纳入物理先验约束 | P27 |
| M38 | 接触覆盖探索 (Contact Coverage-Guided Exploration) | 用接触覆盖理论引导 dexterous 操作探索 | P28 |
| M39 | 触觉条件扩散策略 (Tactile-Conditioned Diffusion Policy) | 以触觉信号为条件的力感知扩散动作生成 | P34 |
| M40 | 多模态统一操纵接口 (TacUMI) | 视觉+触觉+力+语音多模态任务理解接口 | P38 |
| M41 | VLM情境DLO路由 (VLM In-Context DLO Routing) | VLM in-context learning用于柔性体路由规划 | P39 |
| M42 | 对抗分布对齐 (Adversarial Distribution Alignment) | GAN-style对齐仿真与真实数据分布 | P46 |
| M43 | 前向-反向不对称世界模型 (Forward-Inverse World Model) | 前向预测+反向验证双分支世界模型自验证 | P48 |
| M44 | 多尺度嵌入式记忆 (Multi-Scale Embodied Memory) | 语义记忆+情景记忆双尺度VLA记忆机制 | P47 |

### 7.3 新增问题节点（Prob23-Prob29）

| 节点ID | 问题名称 | 描述 | 关联论文 |
|--------|----------|------|----------|
| Prob23 | 双臂对称性建模 | 如何利用双臂的物理对称性减少协调策略学习复杂度 | P23 |
| Prob24 | 长程接触-rich任务的双侧协调 | 双臂如何通过双侧控制实现接触-rich任务协调 | P24 |
| Prob25 | 三元交互状态表示 | 如何建模"机器人-物体-环境"三元交互关系 | P25 |
| Prob26 | 动作时序同步 | 双臂动作的时间对齐和精确同步 | P26 |
| Prob27 | 物理约束下的图神经网络策略 | 在图网络上施加物理先验约束 | P27 |
| Prob28 | Dexterous探索效率 | 接触-rich dexterous操作中的高效探索 | P28 |
| Prob29 | 触觉-力觉融合的精细操作 | 触觉和力觉信号联合用于精细操作控制 | P34 |

### 7.4 关系更新

**论文-方法关系（新增）：**
```
P23 -uses-> M31 (对称等变策略)
P24 -uses-> M32 (双侧控制+进度率), M33 (关键帧记忆)
P25 -uses-> M34 (三元交互扩散)
P26 -uses-> M35 (时序任务结构), M36 (动作时序预测)
P27 -uses-> M37 (物理约束Graph-Transformer)
P28 -uses-> M38 (接触覆盖探索)
P34 -uses-> M39 (触觉条件扩散策略)
P38 -uses-> M40 (TacUMI多模态接口)
P39 -uses-> M41 (VLM情境DLO路由)
P46 -uses-> M42 (对抗分布对齐)
P47 -uses-> M44 (多尺度嵌入式记忆)
P48 -uses-> M43 (前向-反向世界模型)
```

**方法-问题解决关系（新增）：**
```
M31 (对称等变) -solves-> Prob23 (双臂对称性建模)
M32+M33 (双侧控制+HIL) -solves-> Prob24 (长程接触-rich协调)
M34 (三元交互扩散) -solves-> Prob25 (三元交互状态表示)
M35+M36 (时序+时序) -solves-> Prob26 (动作时序同步) + Prob13 (长程误差累积)
M37 (物理约束GNN) -solves-> Prob27 (物理约束GNN策略)
M38 (接触覆盖探索) -solves-> Prob28 (Dexterous探索效率) + Prob19 (数据稀缺)
M39 (触觉条件扩散) -solves-> Prob29 (触觉-力觉融合)
M40 (TacUMI) -solves-> Prob18 (长程精细装配) + Prob2 (双臂协调)
M41 (VLM情境路由) -solves-> Prob3 (柔性体长程规划) + Prob7 (柔性电缆插入)
M42 (对抗分布对齐) -solves-> Prob15 (仿真-真实迁移)
M44 (多尺度记忆) -solves-> Prob18 (长程装配) + 扩展P1能力
M43 (前向-反向WM) -solves-> Prob1 (故障检测扩展)
```

**方法扩展关系（新增）：**
```
P23 (EquiBim) -extends-> P2 (状态扩散) (对称等变vs端到端扩散)
P24 (Bi-HIL) -extends-> P4 (CR-DAgger) (层级HIL的新路线)
P25 (RoTri-Diff) -extends-> P21 (AnyPos逆动力学) (三元交互vs逆动力学)
P26 (Temporal Structure) -extends-> P3 (Hierarchical DLO) (时序结构学习vs VLM规划)
P34 (Tactile Diffusion) -extends-> P14 (HALO架构) (触觉条件vs视觉条件)
P38 (TacUMI) -extends-> P3 (VLM+RL) (任务理解接口)
P46 (Sim2Real) -extends-> P19 (SoftMimicGen) (分布对齐vs数据生成)
P47 (MEM) -extends-> P1 (世界模型) (多尺度记忆扩展故障检测能力)
P48 (World Action Verifier) -extends-> P1 (共形预测) (自验证vs统计预测)
```

**论文引用关系（新增）：**
```
P23 -cites-> P2 (Diffusion Policy), 对称等变相关工作
P24 -cites-> P4 (CR-DAgger), 分层IL相关
P25 -cites-> P21 (AnyPos), Diffusion Policy
P26 -cites-> P3 (Hierarchical DLO), 时序结构学习
P27 -cites-> P15 (SOI神经动力学), Graph-Transformer
P28 -cites-> Diffusion Policy, RL探索
P34 -cites-> P14 (HALO), 扩散策略
P38 -cites-> VLM+RL, 分层规划
P39 -cites-> P3 (Hierarchical DLO), VLM in-context
P41 -cites-> P9 (RL Cable), SAC, SAM2/VLM
P46 -cites-> Sim2Real, GAN分布对齐
P47 -cites-> P1 (World Models), VLA
P48 -cites-> P1 (World Models), 共形预测
P49 -cites-> 6-DOF F/T传感器相关 (ATI Mini45, Robotiq FT), 力阻抗控制, 序列模型(LSTM/MLP)
P50 -cites-> SAM3D, Isaac Sim, 灵巧手抓取规划相关, 触觉/力觉感知文献
```

### 7.5 本次更新统计

- 新增论文节点：13个（P23-P48，跳号保留给P53+）
- 新增方法节点：14个（M31-M44）
- 新增问题节点：7个（Prob23-Prob29）
- 新增关系：约52条（论文-方法+方法-问题solves+extends+cites）
- 累计论文：22 + 13 = **35篇**
- 2026-04-09更新：+2篇论文（P49 Delta6, P50 Force-Map Grasp）；+2个方法节点（M49, M50）；+2个问题节点（Prob37, Prob38）；+约8条新关系

### 7.6 新增核心机会分析

**P23 EquiBim — 双臂对称性建模** [高优先级]
- 核心洞察：利用双臂天然对称性作为归纳偏置，大幅减少协调策略搜索空间
- 对微装配的意义：位移约束（等变性）直接对应双臂相对位姿建模
- 与P2路线不同，是新的归纳偏置路线

**P25 RoTri-Diff — 三元交互扩散** [高优先级]
- 核心洞察：Robot-Object-Environment三元组联合建模
- 对微装配的意义：手-线缆-夹具的三元关系是微装配的核心结构

**P48 World Action Verifier — 世界模型自验证** [高优先级]
- 核心洞察：Forward-Inverse双分支世界模型，实现自我验证
- 对微装配的意义：与P1(故障检测)形成"检测→验证"链条，提升可靠性

**P46 Bridging Sim2Real Gap — 对抗分布对齐** [高优先级]
- 核心洞察：GAN-style仿真-真实分布对齐
- 对微装配的意义：P19(数据生成)+P46(分布对齐)=完整sim2real pipeline

**P34 Tactile-Conditioned Diffusion — 触觉条件扩散** [中优先级]
- 核心洞察：触觉信号作为扩散条件，实现力感知动作生成
- 对微装配的意义：触觉+力控是毫米级精密操作的关键

---

*本节追加：2026-04-05T06:00+08:00*

---

## 8. 2026-04-14 每日更新

### 8.1 新增论文节点（Paper）

| 节点ID | 论文标题 | 会议/期刊 | 年份 | 核心主题 |
|--------|----------|-----------|------|----------|
| P51 | BiCoord: A Bimanual Manipulation Benchmark towards Long-Horizon Spatial-Temporal Coordination | arXiv:2604 | 2026 | 双臂协调基准；长时序时空协调；双臂协作评估 |
| P52 | EnergyAction: Unimanual to Bimanual Composition with Energy-Based Models | arXiv:2603 | 2026 | 能量模型；单臂→双臂迁移；双臂协调策略组合 |
| P53 | Cross-Hand Latent Representation for Vision-Language-Action Models | arXiv:2603 | 2026 | 跨手潜在表示；多模态感知；灵巧操作VLA |
| P54 | How to Peel with a Knife: Aligning Fine-Grained Manipulation with Human Preference | arXiv:2603 | 2026 | 精细操作；力敏感控制；人类偏好对齐；接触富集任务 |

### 8.2 新增方法节点（Method）

| 节点ID | 方法名称 | 描述 | 关联论文 |
|--------|----------|------|----------|
| M51 | 双臂长时序协调基准 (BiCoord Benchmark) | 评估双臂操作长时序协调能力的标准化基准 | P51 |
| M52 | 能量模型双臂组合 (Energy-Based Bimanual Composition) | 用能量模型从单臂策略组合生成双臂协调策略 | P52 |
| M53 | 跨手潜在表示 (Cross-Hand Latent Representation) | 融合多模态感知（视觉+声音+语言）的跨手协调表示 | P53 |
| M54 | 精细操作偏好对齐 (Fine-Grained Manipulation Preference Alignment) | 将人类对精细操作的偏好（力/速度/轨迹质量）融入策略训练 | P54 |
| M55 | 力-视觉融合精细控制 (Force-Vision Fusion Fine Control) | 结合力反馈和视觉的精细操作控制策略 | P54 |

### 8.3 新增问题节点（Problem）

| 节点ID | 问题名称 | 描述 | 关联论文 |
|--------|----------|------|----------|
| Prob39 | 双臂长时序协调评估 | 如何系统评估双臂机器人在长时序任务中的协调能力 | P51 |
| Prob40 | 单臂到双臂的策略迁移 | 如何将单臂操作策略高效迁移到双臂协调场景 | P52 |
| Prob41 | 精细操作的人类偏好对齐 | 如何量化并对齐人类对精细操作质量的主观偏好 | P54 |

### 8.4 关系更新

**论文-方法关系（新增）：**
```
P51 -uses-> M51 (双臂长时序协调基准)
P52 -uses-> M52 (能量模型双臂组合)
P53 -uses-> M53 (跨手潜在表示)
P54 -uses-> M54 (精细操作偏好对齐), M55 (力-视觉融合)
```

**方法-问题解决关系（新增）：**
```
M51 (BiCoord基准) -solves-> Prob39 (双臂长时序协调评估)
M52 (能量模型组合) -solves-> Prob40 (单臂到双臂迁移), Prob2 (双臂协调)
M53 (跨手潜在表示) -solves-> Prob41相关 (多模态精细操作)
M54+M55 (偏好对齐+力-视觉) -solves-> Prob4 (接触丰富操作), Prob5 (低成本平台精细操作)
```

**方法扩展关系（新增）：**
```
P51 (BiCoord) -extends-> P12 (RoboTwin), P51相关基准方法
P52 (EnergyAction) -extends-> P21 (AnyPos逆动力学) (能量模型vs逆动力学组合)
P53 (Cross-Hand) -extends-> P42 (MEM VLA), P53 (VLA+多模态表示)
P54 (How to Peel) -extends-> P4 (CR-DAgger) (人类偏好对齐vs残差修正)
```

**论文引用关系（新增）：**
```
P51 -cites-> P12 (RoboTwin), 双臂协调相关
P52 -cites-> P21 (AnyPos), 能量模型相关
P53 -cites-> P42 (MEM), VLA, 多模态感知
P54 -cites-> P4 (CR-DAgger), 力控相关, 人类偏好对齐
```

### 8.5 本次更新统计

- 新增论文节点：4个（P51-P54）
- 新增方法节点：5个（M51-M55）
- 新增问题节点：3个（Prob39-Prob41）
- 新增关系：约16条（论文-方法+方法-问题solves+extends+cites）

### 8.6 新增核心机会分析

**P51 BiCoord — 双臂长时序协调基准** [高优先级]
- 核心洞察：首个专门评估双臂操作长时序协调能力的标准化基准
- 对微装配的意义：可直接用于评估双臂微装配方法的长程可靠性

**P52 EnergyAction — 单臂→双臂能量模型组合** [高优先级]
- 核心洞察：用能量模型优雅地组合单臂策略生成双臂协调策略
- 对微装配的意义：可借鉴从单臂示教到双臂执行的迁移学习路线

**P54 How to Peel with a Knife — 精细操作偏好对齐** [高优先级]
- 核心洞察：精细操作（如削皮）具有"隐式成功标准"，需要人类偏好对齐
- 对微装配的意义：微装配操作（如插线、折弯）的质量标准同样是隐式的，偏好对齐是解决思路

---

*本节追加：2026-04-14T06:00+08:00*

---

## 6. 新增节点（2026-04-06 更新）

### 6.1 新增论文节点（Paper）

| 节点ID | 论文标题 | 会议/期刊 | 年份 | 核心主题 |
|--------|----------|-----------|------|----------|
| P23 | PhysGraph: Physically-Grounded Graph-Transformer Policies for Bimanual Dexterous Hand-Tool-Object Manipulation | arXiv:2603.01436 | 2026 | 物理接地图Transformer；手-工具-物体建模；多手零样本迁移 |
| P24 | Fabrica: Dual-Arm Assembly of General Multi-Part Objects via Integrated Planning and Learning | CoRL 2025 | 2025 | 分层规划+RL；多部件双臂装配；零样本sim-to-real（80%成功率） |
| P25 | H-RDT: Human Manipulation Enhanced Bimanual Robotic Manipulation | arXiv:2507.23523 | 2025 | 人类视频→双臂扩散Transformer；2B参数；CVPR 2025 RoboTwin冠军 |
| P26 | DynamicVLA: A Vision-Language-Action Model for Dynamic Object Manipulation | arXiv:2601.22153 | 2026 | 动态物体VLA；连续推理；DOM benchmark（200K合成+2K真机） |
| P27 | BiDemoSyn: One-Shot Real-World Demonstration Synthesis for Scalable Bimanual Manipulation | arXiv:2512.09297 | 2025 | 单次演示→数千可行双臂演示；零样本跨本体迁移 |
| P28 | Scaling World Model for Hierarchical Manipulation Policies | arXiv:2602.10983 | 2026 | 世界模型+VLA分层规划；视觉子目标VISTA；OOD 14%→69% |
| P29 | DexImit: Learning Bimanual Dexterous Manipulation from Monocular Human Videos | arXiv:2602.10105 | 2026 | 人类视频→机器人数据；四阶段生成管道；工具使用/长程/精细操作 |
| P30 | BiNoMaP: Learning Category-Level Bimanual Non-Prehensile Manipulation Primitives | arXiv:2509.21256 | 2025 | 双臂非抓取操作；类别级泛化；几何感知后优化；跨本体迁移 |
| P31 | Ctrl-World: A Controllable Generative World Model for Robot Manipulation | arXiv:2510.10125 | 2025 | 可控世界模型；多视角预测；策略评估+改进；44.7%成功率提升 |

### 6.2 新增方法节点（Method）

| 节点ID | 方法名称 | 描述 | 关联论文 |
|--------|----------|------|----------|
| M31 | 物理接地偏置生成器 (Physically-Grounded Bias Generator) | 注入结构先验（关节距离/接触状态/几何邻近/解剖属性）到注意力机制 | P23 |
| M32 | 每链接分词 (Per-Link Tokenization) | 将系统表示为运动图，每链接独立分词 | P23 |
| M33 | 多层分层规划器 (Multi-Level Hierarchical Planner) | 优先级/序列/抓取/运动规划+夹具生成 | P24 |
| M34 | 残差动作引导RL (Residual Action-Guided RL) | 等变+残差动作引导的轻量RL框架 | P24 |
| M35 | 人类视频预训练两阶段范式 (Two-Stage Human Video Pretraining) |  ego人类视频大规模预训练→机器人跨本体微调 | P25 |
| M36 | 模块化动作编码器/解码器 (Modular Action Encoders/Decoders) | H-RDT中双臂动作的模块化解码设计 | P25 |
| M37 | 连续推理 (Continuous Inference) | 推理与执行重叠以降低延迟 | P26 |
| M38 | 潜在感知动作流 (Latent-aware Action Streaming) | 强制动作执行的时序对齐 | P26 |
| M39 | 协调块分解 (Coordination Block Decomposition) | 将任务分解为不变协调块+可变物体调整 | P27 |
| M40 | 视觉引导轨迹对齐 (Vision-Guided Trajectory Alignment) | 视觉引导的轨迹适应 | P27 |
| M41 | 视觉子目标任务分解 VISTA (Visual subgoal TAsk decomposition) | 世界模型合成视觉子目标图像指导VLA | P28 |
| M42 | 四阶段人类视频生成管道 (Four-Stage Human Video Pipeline) | 重建→子任务分解→机器人轨迹合成→数据增强 | P29 |
| M43 | 几何感知后优化 (Geometry-Aware Post-Optimization) | 从视频轨迹优化为可执行操作基元 | P30 |
| M44 | 姿态条件记忆检索 (Pose-Conditioned Memory Retrieval) | 长程一致性机制 | P31 |

### 6.3 新增问题节点（Problem）

| 节点ID | 问题名称 | 描述 | 关联论文 |
|--------|----------|------|----------|
| Prob23 | 单视频→双臂RL数据稀缺 | 单条人类视频如何转化为双臂RL可行数据 | P27, P29 |
| Prob24 | 动态物体VLA泛化 | VLA在动态物体操作中的泛化能力不足 | P26 |
| Prob25 | 双臂装配零样本迁移 | 规划+学习融合方法能否零样本迁移到新几何 | P24 |
| Prob26 | 类别级非抓取操作泛化 | 双臂非抓取操作如何泛化到同类新物体 | P30 |

### 6.4 新增数据集节点（Dataset）

| 节点ID | 数据集名称 | 描述 | 关联论文 |
|--------|------------|------|----------|
| D13 | Dynamic Object Manipulation (DOM) Benchmark | 200K合成+2K真机；2.8K场景；206物体 | P26 |
| D14 | BiDemoSyn合成数据 | 单次演示→数千可行双臂演示 | P27 |

### 6.5 新增关系

#### 论文-方法使用关系 (uses)
```
P23 -uses-> M31 (物理接地偏置), M32 (每链接分词), 图Transformer
P24 -uses-> M33 (多层分层规划), M34 (残差动作引导RL), RL
P25 -uses-> M35 (人类视频两阶段预训练), M36 (模块化解码), 流匹配
P26 -uses-> M37 (连续推理), M38 (潜在感知动作流), 卷积视觉编码器
P27 -uses-> M39 (协调块分解), M40 (视觉引导对齐), 轨迹优化
P28 -uses-> M41 (VISTA), 世界模型, VLA
P29 -uses-> M42 (四阶段视频管道), 3D手物重建, 子任务分解
P30 -uses-> M43 (几何感知后优化), 操作基元参数化
P31 -uses-> M44 (姿态条件记忆检索), 多视角世界模型
```

#### 方法-问题解决关系 (solves)
```
M31+M32 (PhysGraph) -solves-> Prob23 (单视频→双臂数据)
M33+M34 (Fabrica) -solves-> Prob25 (双臂装配零样本迁移)
M35+M36 (H-RDT) -solves-> Prob23 (单视频→双臂数据)
M37+M38 (DynamicVLA) -solves-> Prob24 (动态物体VLA泛化)
M39+M40 (BiDemoSyn) -solves-> Prob23 (单视频→双臂数据)
M41 (Scaling WM) -solves-> Prob14 (分布外泛化)
M43 (BiNoMaP) -solves-> Prob26 (类别级非抓取泛化)
```

#### 扩展关系 (extends)
```
P23 (PhysGraph) -extends-> ManipTrans (手-工具建模), 图神经网络方法
P24 (Fabrica) -extends-> 分层规划+RL方法 (双臂装配)
P25 (H-RDT) -extends-> RDT (扩散Transformer), 跨本体学习
P26 (DynamicVLA) -extends-> VLA基础模型 (动态物体扩展)
P27 (BiDemoSyn) -extends-> 演示合成范式 (双臂接触-rich)
P28 (Scaling WM) -extends-> 世界模型+VLA (分层扩展)
P30 (BiNoMaP) -extends-> 非抓取操作方法 (类别级扩展)
```

### 6.6 新增聚类

#### 聚类F：视频→双臂策略（4篇）
**核心方法**：人类视频预训练、跨本体迁移

| 论文 | 关键方法 |
|------|----------|
| P25 H-RDT | 人类视频→双臂扩散Transformer |
| P27 BiDemoSyn | 单次演示→数千可行双臂 |
| P29 DexImit | 四阶段人类视频→机器人数据 |
| P16 DemoBot | RGB-D视频→RL策略（已有） |

**聚类特征**：
- 解决双臂操作数据稀缺
- 从人类视频迁移到机器人
- 跨本体泛化是核心挑战

#### 聚类G：结构化策略表示（3篇）
**核心方法**：图结构、物理先验、层级分解

| 论文 | 关键方法 |
|------|----------|
| P23 PhysGraph | 物理接地图Transformer |
| P28 Scaling WM | 世界模型分层规划 |
| P31 Ctrl-World | 可控世界模型 |

**聚类特征**：
- 结构化归纳偏置
- 世界模型+策略学习结合
- OOD泛化能力

---

*更新日期: 2026-04-06*
*本次更新: +9论文节点 / +14方法节点 / +4问题节点 / +2数据集节点 / +约40条关系*

---

## 更新记录：2026-04-10

### 新增论文节点

| 节点ID | 论文标题 | 会议/期刊 | 年份 | 核心主题 |
|--------|----------|-----------|------|----------|
| P51 | BiCoord: A Bimanual Manipulation Benchmark towards Long-Horizon Spatial-Temporal Coordination | arXiv:2604.05831 | 2026 | 长视距紧密双臂协调基准+协调度量体系 |
| P52 | TAMEn: Tactile-Aware Manipulation Engine for Closed-Loop Data Collection in Contact-Rich Tasks | arXiv:2604.07335 | 2026 | 触觉感知+contact-rich双臂+双模态采集+金字塔数据 |
| P53 | PVI: Plug-in Visual Injection for Vision-Language-Action Models | arXiv:2603.12772 | 2026 | VLA时序特征注入+V-JEPA2+双臂布料折叠 |

### 新增方法节点

| 节点ID | 方法名称 | 描述 | 关联论文 |
|--------|----------|------|----------|
| M44 | BiCoord协调度量体系 | 评估双臂协调的时序/空间/时空三个维度度量 | P51 |
| M45 | 连续跨臂依赖任务设计 | 需要持续跨臂依赖和动态角色交换的任务设计方法 | P51 |
| M46 | Cross-morphology wearable tactile interface | 跨形态可穿戴触觉接口，适配多种夹爪 | P52 |
| M47 | 双模态采集pipeline | precision mode(动捕) + portable mode(VR+触觉恢复) | P52 |
| M48 | Visuo-tactile pyramid data regime | 触觉预训练+任务演示+人在环路恢复数据的金字塔结构 | P52 |
| M49 | Plug-in Visual Injection (PVI) | 零初始化残差路径，向VLA注入时序视觉特征 | P53 |
| M50 | V-JEPA2时序视频特征 | V-JEPA2时序视频编码器注入VLA | P53 |

### 新增问题节点

| 节点ID | 问题描述 | 领域 |
|--------|----------|------|
| Prob28 | 长视距紧密双臂协调未系统评估 | 双臂协调 |
| Prob29 | 跨臂时空耦合未量化建模 | 双臂协调 |
| Prob30 | Contact-rich双臂演示replayability低（缺乏在线可行性检查） | 数据采集 |
| Prob31 | Visuo-tactile数据稀缺导致policy泛化差 | 数据采集 |
| Prob32 | VLA时序动作信息未充分探索 | VLA建模 |
| Prob33 | 多阶段任务需要状态跟踪和双臂协调 | 长视距规划 |

### 新增数据集节点

| 节点ID | 数据集名称 | 规模 | 领域 | 合成 |
|--------|------------|------|------|------|
| D16 | BiCoord benchmark tasks | 中等 | 双臂协调 | 是 |
| D17 | Multi-subgoal bimanual scenarios | 中等 | 双臂协调 | 是 |
| D18 | Contact-rich bimanual task suite (TAMEn) | 大型 | 双臂精细操作 | 部分 |
| D19 | Long-horizon bimanual cloth folding (PVI) | 中等 | 柔性体+双臂 | 否 |

### 新增关键关系

#### 解决关系 (solves)
```
P51 (BiCoord) -solves-> Prob28 (长视距紧密协调未评估)
P51 (BiCoord) -solves-> Prob29 (时空耦合未量化)
P52 (TAMEn) -solves-> Prob30 (演示replayability低)
P52 (TAMEn) -solves-> Prob31 (触觉数据稀缺)
P53 (PVI) -solves-> Prob32 (VLA时序信息缺失)
P53 (PVI) -solves-> Prob33 (多阶段协调)
```

#### 使用关系 (uses)
```
P51 -uses-> M44 (协调度量体系)
P51 -uses-> M45 (连续跨臂依赖任务)
P52 -uses-> M46 (cross-morphology接口)
P52 -uses-> M47 (双模态采集)
P52 -uses-> M48 (金字塔数据体系)
P53 -uses-> M49 (PVI模块)
P53 -uses-> M50 (V-JEPA2时序特征)
```

#### 评估关系 (evaluated_on)
```
M44 -evaluated_on-> D16
M46 -evaluated_on-> D18
M49 -evaluated_on-> D19
```

#### 竞争关系 (competes_with)
```
P51 (BiCoord) -competes_with-> DP, RDT, Pi0, OpenVLA-OFT (主流策略在长视距任务上表现差)
P52 (TAMEn) -competes_with-> no-tactile基线方法
P53 (PVI) -competes_with-> DINOv2静态特征基线, base VLA policy
```

### 累计状态（截至2026-05-09）
- 论文: P1-P67（67篇）
- 方法: M1-M50（50个）
- 问题: Prob1-Prob33（33个）
- 数据集: D1-D19（19个）

*更新日期: 2026-04-10*
*本次更新: +3论文节点 / +7方法节点 / +5问题节点 / +3数据集节点 / +约20条关系*

---

## 📅 2026-05-09 更新 — 每日论文更新 (+3篇新论文)

### 新增论文节点

| 节点ID | 论文标题 | 会议/期刊 | 年份 | 核心主题 |
|--------|----------|-----------|------|----------|
| P68 | Task-Aware Bimanual Affordance Prediction via VLM-Guided Semantic-Geometric Reasoning | arXiv:2604.08726 | 2026 | VLM引导affordance预测+双臂协调+语义几何推理 |
| P69 | OmniUMI: Towards Physically Grounded Robot Learning via Human-Aligned Multimodal Interaction | arXiv:2604.10647 | 2026 | UMI遥操作+数据收集+多模态交互学习 |
| P70 | CRAFT: Video Diffusion for Bimanual Robot Data Generation | arXiv:2604.03552 | 2026 | 视频扩散+双臂数据生成+Sim2Real |

### 新增方法节点

| 节点ID | 方法名称 | 描述 | 关联论文 |
|--------|----------|------|----------|
| M51 | VLM-Guided Affordance Prediction | VLM引导双臂affordance预测，语义与几何协同推理 | P68 |
| M52 | Semantic-Geometric Reasoning | 语义-几何双重推理路径，任务感知的双臂协调 | P68 |
| M53 | OmniUMI Teleoperation Framework | 物理接地的人体对齐多模态交互框架，高效遥操作数据收集 | P69 |
| M54 | Human-Aligned Multimodal Interaction | 人体对齐多模态信号采集，统一视觉/触觉/动捕模态 | P69 |
| M55 | Video Diffusion Data Generation | 视频扩散模型生成逼真双臂机器人操作数据 | P70 |
| M56 | Bimanual Data Augmentation via Diffusion | 扩散模型驱动的双臂操作数据增强与域随机化 | P70 |

### 新增问题节点

| 节点ID | 问题描述 |
|--------|----------|
| Prob34 | 双臂操作数据稀缺与长尾场景覆盖不足 |
| Prob35 | 遥操作数据收集效率与物理接地质量 tradeoff |

### 新增关键关系

```
P68 -uses-> M51 (VLM引导affordance预测)
P68 -uses-> M52 (语义-几何协同推理)
P68 -addresses-> Prob3 (双臂协调感知)
P69 -uses-> M53 (OmniUMI遥操作框架)
P69 -uses-> M54 (人体对齐多模态交互)
P69 -addresses-> Prob35 (遥操作数据收集效率)
P70 -uses-> M55 (视频扩散数据生成)
P70 -uses-> M56 (双臂数据增强)
P70 -addresses-> Prob34 (数据稀缺)
P69 -competes_with-> P52 (TAMEn的数据收集效率对比)
P70 -competes_with-> P19 (SoftMimicGen的仿真数据生成对比)
```

### 更新后累计状态（截至2026-05-09）
- 论文: P1-P70（70篇）
- 方法: M1-M56（56个）
- 问题: Prob1-Prob35（35个）
- 数据集: D1-D19（19个）

*更新日期: 2026-05-09*
*本次更新: +3论文节点 / +6方法节点 / +2问题节点 / +10条关系*

## P71 — CoFreeVLA: Collision-Free Dual-Arm Surgical Assistive Robot
- **arXiv ID**: 2603.02553
- **Year**: 2026 (submitted 2026-03-03)
- **Venue**: arXiv cs.RO
- **Method**: Vision-Language-Action (VLA) model + Risk Estimation Module for collision-free dual-arm navigation
- **Key Innovation**: Pre-trained with model-based collision labels; calibrated on real robot rollouts
- **Task**: Robotic scrub nurse for surgical instrument delivery
- **Platform**: PiPER dual-arm robot
- **Results**: Reduces self-collisions, improves success rates vs RDT and APEX
- **Relevance**: ⭐⭐⭐ (碰撞避免技术可迁移，双臂安全部署方法论)
- **Safety Note**: 医疗手术领域，非精密微装配尺度，但碰撞避免技术有参考价值
- **Assets**: paper_arxiv_2603_02553.json

---

## 🔔 新增论文节点 (2026-05-13)

### N01 - RDT-1B: A Diffusion Foundation Model for Bimanual Manipulation

| 属性 | 值 |
|------|-----|
| 节点ID | P45 |
| 年份 | 2025 |
| 会议 | ICLR 2025 |
| arXiv | 2410.07864 |
| 作者 | Tongjie Justin et al. |
| 机构 | Tsinghua + NVIDIA |
| 核心贡献 | 10页 conference paper；首个1B参数双臂操作扩散基础模型 |

**方法体系**:
- Diffusion Transformer (DiT) 架构 + 物理可解释统一动作空间 (Physically Interpretable Unified Action Space)
- 异构多模态输入（视觉、语言、 proprioception）的统一建模
- 非线性与高频机器人数据的处理

**数据与规模**:
- 最大规模多机器人预训练数据集
- 6K+ episodes 多任务双臂微调数据集
- 支持跨机器人知识迁移

**关键指标**:
- 零样本泛化到未见过的物体和场景
- 1~5 条演示即可学习新技能
- 复杂灵巧任务有效处理

**数据集**: ALOHA, Dobb-E, RH20T 等多机器人数据统一

**代码**: https://github.com/rdt-robotics/rdt

**对微装配的意义**:
- foundation model 范式可迁移到 micro-assembly
- 统一动作空间设计可解决双臂协调中的姿态多样性问题
- 零样本泛化能力对未见零件的装配有直接价值

**与现有图谱关系**:
- extends ALOHA Unleashed (P5) / ACT (P6)
- 与 ManiGaussian++ (P13) 同属于 foundation model for manipulation 方向
- 竞争: pi0 (Physical Intelligence); RDT focus on bimanual-specific architecture

---

### N05 - VTouch++: A Multimodal Dataset with Vision-Based Tactile Enhancement for Bimanual Manipulation

| 属性 | 值 |
|------|-----|
| 节点ID | P46 |
| 年份 | 2026 |
| 会议 | arXiv cs.RO |
| arXiv | 2604.20444 |
| 作者 | Qianxi Hua et al. |
| 核心贡献 | 首个大规模视觉-触觉融合双臂数据集 |

**方法体系**:
- Vision-based tactile sensing（基于视觉的触觉传感）
- Matrix-style task design（矩阵式任务设计）
- Automated data collection pipeline

**数据集规模**:
- 多机器人、多策略、多任务 cross-modal evaluation
- real-world scenarios with demand-driven coverage

**关键指标**:
- Cross-modal retrieval 评估
- Real-robot evaluation（跨机器人泛化）
- 跨策略泛化能力验证

**对微装配的意义**:
- 触觉数据对精密插入任务（如 peg-in-hole）至关重要
- Matrix-style task design 可直接迁移到 micro-assembly 任务体系
- Cross-modal retrieval 能力可用于装配状态估计

**与现有图谱关系**:
- relates to 3D-ViTac (P20/Touch G.O.G.) 同属 tactile-based manipulation
- 不同于布操作数据集 (P22 GraphGarment, P19 SoftMimicGen) 的柔性体方向
- 与 V-CAGE 互补：V-CAGE 侧重生成，VTouch++ 侧重感知

---

### N06 - DexImit: Learning Bimanual Dexterous Manipulation from Human Demonstrations

| 属性 | 值 |
|------|-----|
| 节点ID | P47 |
| 年份 | 2026 |
| 会议 | arXiv cs.RO |
| arXiv | 2602.10105 |
| 核心贡献 | 数据稀缺问题下从人类示教学习双臂灵巧操作 |

**核心问题**: 数据稀缺限制双臂灵巧操作的泛化能力

**方法**: 从人类演示中高效学习；主要解决数据效率和数据多样性

**任务类型**: 涉及双臂协同、灵巧手操作、接触丰富任务

**对微装配的意义**:
- 数据稀缺是 micro-assembly 的核心瓶颈，DexImit 的方法可借鉴
- 与 ALOHA 体系 (P5, P6) 不同：DexImit 专注于从有限演示中泛化，而非大量数据收集
- 涉及从人类到机器人技能迁移，与 ManipTrans (P17) 方向交叉

**与现有图谱关系**:
- 与 ManipTrans (P17) 竞争：同为 human-to-robot skill transfer
- 与 ALOHA/ACT 体系 (P5, P6) 同源但针对数据稀缺场景
- 比 DECO/DECO-50 数据集更聚焦算法层面而非数据集

---

## 方法分类学补充

```
扩散策略家族 (Diffusion Policy Family)
├── Diffusion Transformer (RDT-1B) ← NEW P45
│   ├── 统一动作空间 (Physical Interpretable)
│   └── 跨机器人迁移 (foundation model)
├── Video Diffusion (CRAFT, P37)
└── Flow Matching (pi0, pi0.5, pi0.7)

触觉感知家族 (Tactile Sensing Family)
├── Vision-based Tactile (VTouch++) ← NEW P46
│   ├── Cross-modal retrieval
│   └── Matrix-style task design
├── 3D-ViTac (P20)
└── GelSight-based (Touch G.O.G.)

数据稀缺高效学习家族 (Data-Efficient Learning Family)
├── DexImit ← NEW P47
│   ├── 从人类演示泛化
│   └── 数据稀缺问题
├── Residual Learning (ManipTrans, P17)
└── One-shot (VLBiMan, P35)
```

---

## 双臂微装配研究空白矩阵 (更新)

| 方法/任务 | 柔性布操作 | 硬性零件插入 | 微小零件装配 | 几何拼合 | 触觉反馈利用 |
|-----------|-----------|------------|------------|---------|------------|
| **RDT-1B** (P45) | ✓ | ? | ? | ? | ✗ |
| **VTouch++** (P46) | ? | ? | ? | ? | ✓✓ |
| **DexImit** (P47) | ? | ? | ? | ? | ? |
| 现有方法 | 大量(布/绳) | 有限 | 极少 | BiAssemble | 有限 |

**关键空白**: RDT-1B 在微小精密装配上未被验证；VTouch++ 的触觉数据可能最适合 peg-in-hole 类任务；DexImit 的少样本学习对真实 micro-assembly 有很高价值。

---

_更新日期: 2026-05-13 | 新增节点: P45 (RDT-1B), P46 (VTouch++), P47 (DexImit)_

---

## 🔔 新增论文节点 (2026-05-20)

### N04 — Dexora: Open-source VLA for High-DoF Bimanual Dexterity
- **arXiv ID**: 2605.18722
- **Year**: 2026 (submitted 2026-05-18)
- **Venue**: ICRA 2026
- **Method**: Vision-Language-Action (VLA) diffusion-transformer policy trained on hybrid teleoperation data (exoskeleton + Apple Vision Pro hand tracking)
- **Key Innovation**: First open-source VLA for native dual-arm dual-hand (high-DoF) manipulation; data-quality-aware training with offline discriminator for clip-level weighting
- **Task**: Basic (pick-place, open drawer) and dexterous (in-hand rotation, cable threading, cloth folding) benchmarks
- **Platform**: Custom dual-arm dual-hand robot + MuJoCo digital twin
- **Data**: 100K simulated trajectories (6.5M frames) + 10K real teleoperated episodes (2.92M frames)
- **Results**: 66.7% avg dexterous success (vs 51.7% baselines), 90% on basic tasks; robust OOD and cross-embodiment generalization
- **Relevance**: ⭐⭐⭐⭐⭐ (首个面向双臂双高自由度灵巧手的开源VLA系统，遥操作方式和双臂基准测试与微装配任务高度相关)
- **Assets**: paper_arxiv_2605_18722.json

### N05 — Learning Sim-Grounded Policies for Bimanual Rope Manipulation from Human Teleoperation Data
- **arXiv ID**: 2605.16043
- **Year**: 2026 (submitted 2026-05-15)
- **Venue**: ICRA 2026 Workshop (Beyond Teleoperation)
- **Method**: Action Chunking with Transformers (ACT); compares egocentric visual vs state-based (DLO 3D particle state via XPBD simulation) policies
- **Key Innovation**: Identifies the observability gap between pixel-based (egocentric RGB) and physics-consistent state-based policies; state-based achieves 30.8% L1 error reduction
- **Task**: Bimanual knot-untangling of deformable linear objects (ropes/cables)
- **Platform**: Bimanual robot with wrist-mounted cameras
- **Data**: Human teleoperation dataset for DLO knot-untangling
- **Results**: State-based policy outperforms visual by 30.8% L1 error reduction in initial grasp prediction; demonstrates observation space as key bottleneck
- **Relevance**: ⭐⭐⭐⭐⭐ (直接针对双臂DLO操作，绳/缆类变形体遥操作与微装配中的线缆处理共享相同的state representation挑战)
- **Assets**: paper_arxiv_2605_16043.json

### N06 — From a Single Demonstration to a General Policy for Contact-Rich Manipulation
- **arXiv ID**: 2605.17601
- **Year**: 2026 (submitted 2026-05-17)
- **Venue**: arXiv cs.RO
- **Method**: Learning from Demonstration (LfD) using environmental constraints as inductive bias; 4-stage pipeline: constraint primitive abstraction → self-guided exploration → human correction → online compliant recovery
- **Key Innovation**: Represents demonstrations as sequences of environmental constraint types rather than exact trajectories; separates task-general structure from instance-specific details
- **Task**: 7 real-world multi-stage contact-rich manipulation tasks (90%+ success rate)
- **Platform**: Robot arm + parallel-jaw gripper
- **Results**: >90% success on 7 real-world multi-stage contact-rich tasks; generalizes across object poses, local geometries, and unmodeled contact dynamics
- **Relevance**: ⭐⭐⭐⭐ (接触丰富操作中的约束引导范式对微装配中精密力控插入任务极具参考价值；单次演示泛化能力对减少遥操作数据需求有重要意义)
- **Assets**: paper_arxiv_2605_17601.json

---

## 🔔 新增论文节点 (2026-05-23)

### N07 — Prompt-to-Product: Generative Assembly via Bimanual Manipulation
- **arXiv ID**: 2508.21063
- **Year**: 2025 (submitted 2025-08-28)
- **Venue**: arXiv cs.RO (cs.RO, cs.AI)
- **Method**: Automated pipeline combining LLM-driven LEGO brick design with bimanual robotic assembly; natural language to physical product
- **Key Innovation**: End-to-end automation from user prompt to physical assembly product; integrates generative design with bimanual construction
- **Task**: LEGO brick assembly structures from natural language prompts
- **Platform**: Dual-arm robot system
- **Data**: Comprehensive user study
- **Results**: Significantly lowers barrier and reduces manual effort in creating assembly products from imaginative ideas
- **Relevance**: ⭐⭐⭐⭐ (将自然语言直接转换为双臂物理装配的端到端流水线，展示了双臂系统在结构化可变装配中的潜力；虽然 LEGO 不等于微装配，但其 "从设计到组装" 的全自动范式高度相关)
- **Authors**: Ruixuan Liu, Philip Huang, Ava Pun, Kangle Deng, Shobhit Aggarwal, Kevin Tang, Michelle Liu, Deva Ramanan, Jun-Yan Zhu, Jiaoyang Li, Changliu Liu

### N08 — BiDemoSyn: One-Shot Real-World Demonstration Synthesis for Scalable Bimanual Manipulation
- **arXiv ID**: 2512.09297
- **Year**: 2025 (submitted 2025-12-09, v1; v3 2026-04-27)
- **Venue**: **RSS 2026**
- **Method**: BiDemoSyn framework: decompose tasks into invariant coordination blocks + variable adjustments → vision-guided alignment + lightweight trajectory optimization → generate thousands of diverse demonstrations from a single real-world example
- **Key Innovation**: First one-shot bimanual demonstration synthesis that bridges sim-to-real gaps without simulation; zero-shot cross-embodiment transfer via object-centric observations and simplified 6-DoF end-effector representation
- **Task**: Six dual-arm tasks including contact-rich bimanual manipulation
- **Platform**: Multiple robotic platforms (cross-embodiment)
- **Data**: Synthesized from one real-world demo → thousands of diverse demos in hours
- **Results**: Significantly outperforms recent strong baselines; zero-shot cross-embodiment transfer; extends to few-shot for improved diversity
- **Relevance**: ⭐⭐⭐⭐⭐ (直接解决 bimanual micro-assembly 的核心瓶颈——高质量演示数据稀缺；RSS 2026 顶会论文；跨本体零样本迁移对实物微装配平台具重要借鉴意义)
- **Authors**: Project page: hnuzhy.github.io/projects/BiDemoSyn/

### N09 — ManiDP: Manipulability-Aware Diffusion Policy for Posture-Dependent Bimanual Manipulation
- **arXiv ID**: 2510.23016
- **Year**: 2025 (submitted 2025-10-27)
- **Venue**: **IROS 2025** (accepted and published)
- **Method**: Manipulability-Aware Diffusion Policy (ManiDP): extracts bimanual manipulability from demonstrations → Riemannian-based probabilistic posture encoding → conditional diffusion for task-compatible bimanual motion
- **Key Innovation**: First to integrate posture-dependent task features (manipulability) into bimanual diffusion policy; addresses the overlooked aspect of dual-arm configuration optimization
- **Task**: Six real-world bimanual tasks (dexterous manipulation)
- **Platform**: Bimanual robot
- **Data**: Expert demonstrations
- **Results**: 39.33% increase in average success rate; 0.45 improvement in task compatibility over baselines
- **Relevance**: ⭐⭐⭐⭐⭐ (直接面向双臂任务中的姿态依赖特性，39.33%成功率提升非常显著；IROS 2025 正式论文；ManiDP 的核心思想——可操作性感知——对 micro-assembly 中双臂协调控制高度相关)
- **Authors**: Zhuo Li, Junjia Liu, Dianxi Li, Tao Teng, Miao Li, Sylvain Calinon, Darwin Caldwell, Fei Chen

### N10 — AnyBimanual: Transferring Unimanual Policy for General Bimanual Manipulation
- **arXiv ID**: 2412.06779
- **Year**: 2024 (submitted 2024-12-09)
- **Venue**: arXiv cs.RO (cs.RO, cs.AI)
- **Method**: Plug-and-play method: skill manager dynamically schedules skill representations from pre-trained unimanual policy + visual aligner generates soft masks to bridge observation discrepancy between unimanual and bimanual systems
- **Key Innovation**: Leverages abundant unimanual data/policies for bimanual tasks via skill transfer + observation alignment; no need for large-scale bimanual data collection
- **Task**: 12 simulated RLBench2 tasks + 9 real-world bimanual tasks
- **Platform**: Bimanual robot; language-conditioned
- **Data**: Few bimanual demonstrations + pre-trained unimanual policy
- **Results**: 12.67% improvement over previous methods on RLBench2; 84.62% avg success on real-world tasks
- **Relevance**: ⭐⭐⭐⭐⭐ (巧妙利用已有的单臂策略迁移到双臂任务，解决了双臂数据稀缺这一核心瓶颈；对微装配领域具有直接参考价值——若能够利用已有的大量单臂微操作数据来辅助双臂微装配)
- **Authors**: Project page: anybimanual.github.io

### N11 — VLM-SFD: VLM-Assisted Siamese Flow Diffusion for Dual-Arm Cooperative Manipulation
- **arXiv ID**: 2506.13428
- **Year**: 2025 (submitted 2025-06-19, v2)
- **Venue**: **IEEE RA-L**
- **Method**: VLM-SFD: Siamese Flow Diffusion Network (SFDNet) with dual-encoder-decoder architecture → shared latent space embedding → diffusion-based conditioning with task instructions → two-stream motion flows → VLM-driven dynamic task assignment for each arm
- **Key Innovation**: Combines Siamese architecture for dual-object representation with VLM for online arm-task assignment; one-shot generalization from few demonstrations
- **Task**: Dual-arm assembly, tool use, bimanual grasping
- **Platform**: Bimanual robot
- **Data**: Minimal human demonstrations
- **Results**: Generalizes to diverse manipulation tasks with high efficiency and adaptability
- **Relevance**: ⭐⭐⭐⭐ (Siamese flow + VLM 用于双臂协作的巧妙组合，特别是 VLM 动态分配双臂任务的技术对 micro-assembly 中任务分配策略有借鉴价值；IEEE RA-L 期刊论文)
- **Authors**: Project website: sites.google.com/view/vlm-sfd/


---

## 2026-06-02 日更知识图谱增量

新增 DEEP_READ 论文节点：
- P75 / paper_arxiv_2503_02881 — Reactive Diffusion Policy: Slow-Fast Visual-Tactile Policy Learning for Contact-Rich Manipulation（RSS 2025, arXiv:2503.02881, citations≈129）
  - 方法：Reactive Diffusion Policy / Slow-Fast Visual-Tactile Hierarchy；TactAR AR tactile teleoperation
  - 任务：contact-rich fine manipulation / microassembly；闭环触觉反馈控制
  - 指标：contact-rich task success
- P76 / paper_arxiv_2502_20382 — Physics-Driven Data Generation for Contact-Rich Manipulation via Trajectory Optimization（RSS 2025, arXiv:2502.20382, citations≈25）
  - 方法：physics-driven contact-rich data generation；cross-embodiment kinematic retargeting
  - 数据集：PhysicsGen generated contact-rich trajectories
  - 任务：bimanual contact-rich cross-embodiment transfer
- P77 / paper_arxiv_2410_24164 — π₀: A Vision-Language-Action Flow Model for General Robot Control（RSS 2025, arXiv:2410.24164, citations≈1976）
  - 方法：VLA flow matching policy；generalist robot foundation policy
  - 数据：large heterogeneous robot data including dual-arm platforms
  - 任务：general robot control incl. dual-arm manipulation and box assembly

去重确认：BiNoMaP（arXiv:2509.21256）已存在于 `paper_arxiv_2509_21256.json`，本轮不重复新增。
