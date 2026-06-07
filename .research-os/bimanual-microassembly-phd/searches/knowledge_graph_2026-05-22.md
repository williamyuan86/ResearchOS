# Knowledge Graph Update — 2026-05-22

## Entity Extraction

### D01: Context-Aware Adaptive Shared Control for Magnetically-Driven Bimanual Dexterous Micromanipulation (2603.14388)
- **Method**: Context-Aware Adaptive Shared Control
- **Method Family**: Shared Control / Magnetic Microrobot Control
- **Problem**: Bimanual dexterous micromanipulation in confined environments
- **Dataset**: Custom magnetic actuation platform
- **Metric**: Task success rate, control precision
- **Task**: Magnetically-driven bimanual micromanipulation
- **CodeRepo**: Not specified

### D02: Dexora: Open-source VLA for High-DoF Bimanual Dexterity (2605.18722)
- **Method**: Dexora (VLA model)
- **Method Family**: Vision-Language-Action (VLA) Models
- **Problem**: High-DoF bimanual dexterous manipulation with VLA
- **Dataset**: Custom bimanual dexterous teleoperation dataset
- **Metric**: Task success rate
- **Venue**: ICRA 2026
- **Task**: Bimanual dexterous manipulation with dexterous hands
- **CodeRepo**: Open-source (implied by name)

### D03: BiCoord: Bimanual Manipulation Benchmark (2604.05831)
- **Method**: BiCoord Benchmark Framework
- **Method Family**: Benchmark / Evaluation
- **Problem**: Evaluating long-horizon spatial-temporal coordination in bimanual tasks
- **Metric**: Spatial-temporal coordination metrics, task completion rate
- **Task**: Long-horizon bimanual coordination
- **CodeRepo**: Not specified

### D04: PhysGraph: Graph-Transformer Policies for Bimanual Dexterous Hand-Tool-Object (2603.01436)
- **Method**: PhysGraph (Physically-Grounded Graph-Transformer)
- **Method Family**: Graph Neural Networks / Transformers
- **Problem**: Bimanual hand-tool-object manipulation with physical constraints
- **Task**: Hand-tool-object coordination in bimanual manipulation
- **Metric**: Task success, physical plausibility
- **CodeRepo**: Not specified

### D05: DexImit: Learning Bimanual from Monocular Videos (2602.10105)
- **Method**: DexImit (Imitation Learning from Monocular Video)
- **Method Family**: Imitation Learning / Video-to-Robot Transfer
- **Problem**: Data scarcity for bimanual dexterous manipulation
- **Dataset**: Monocular human demonstration videos
- **Metric**: Task success rate
- **Task**: Bimanual dexterous manipulation from human video
- **CodeRepo**: Not specified

### D06: DECO: Decoupled Multimodal Diffusion Transformer with Tactile Adapter (2602.05513)
- **Method**: DECO (Decoupled Multimodal Diffusion Transformer)
- **Method Family**: Diffusion Models / Multimodal Learning
- **Problem**: Bimanual dexterous manipulation with tactile feedback
- **Dataset**: Custom bimanual manipulation dataset
- **Metric**: Task success rate
- **Task**: Bimanual dexterous manipulation with tactile sensing
- **CodeRepo**: https://baai-humanoid.github.io/DECO-webpage/

### D07: DemoBot: Bimanual Learning from Third-Person Videos (2601.01651)
- **Method**: DemoBot (RL + motion priors from video)
- **Method Family**: Reinforcement Learning / Imitation from Video
- **Problem**: Acquiring bimanual skills from single video demonstration
- **Dataset**: Single RGB-D video demonstration
- **Metric**: Task success rate
- **Task**: Dual-arm multi-finger manipulation from third-person video
- **CodeRepo**: Not specified

### D08: One-Shot Real-World Demonstration Synthesis for Bimanual (2512.09297)
- **Method**: BiDemoSyn (One-shot demonstration synthesis)
- **Method Family**: Demonstration Generation / Data Augmentation
- **Problem**: Scalable data collection for bimanual manipulation
- **Venue**: RSS 2026
- **Metric**: Policy success rate with synthesized data
- **Task**: Bimanual manipulation data augmentation
- **CodeRepo**: https://hnuzhy.github.io/projects/BiDemoSyn/

### D09: DexMan: Bimanual from Human and Generated Videos (2510.08475)
- **Method**: DexMan (Automated human-to-robot video translation)
- **Method Family**: Video-to-Robot Transfer / Imitation Learning
- **Problem**: Bridging human video demonstrations to bimanual robot policies
- **Dataset**: Human demonstration videos + generated robot videos
- **Metric**: Task success rate
- **Task**: Bimanual dexterous manipulation from video
- **CodeRepo**: https://embodiedai-ntu.github.io/dexman/index.html

---

## Relationships

### Problem → Method
- Data scarcity in bimanual → DexImit, DemoBot, DexMan, BiDemoSyn
- Bimanual coordination → BiCoord, PhysGraph
- Micro-manipulation → Context-Aware Shared Control
- Tactile feedback need → DECO

### Method → Method Family
- Dexora, DECO → VLA Models / Diffusion Models
- DexImit, DemoBot, DexMan → Imitation Learning from Video
- PhysGraph → Graph Neural Networks + Transformers
- BiCoord → Benchmark Framework

### Paper → Venue
- Dexora → ICRA 2026
- BiDemoSyn → RSS 2026
- Others → arXiv preprint
