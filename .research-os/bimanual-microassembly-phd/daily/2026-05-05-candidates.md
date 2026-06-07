# Daily Discovery — 2026-05-05
# Candidate papers identified from arXiv cs.RO recent submissions

candidates = [
    {
        "id": "C01",
        "title": "MSACT: Multistage Spatial Alignment for Stable Low-Latency Fine Manipulation",
        "authors": "Xianbo Cai, Hideyuki Ichiwara, Masaki Yoshikawa, Tetsuya Ogata",
        "year": 2026,
        "venue": "arXiv cs.RO",
        "arxiv_id": "2605.00475",
        "abstract": "Real-world fine manipulation, particularly in bimanual manipulation, typically requires low-latency control and stable visual localization, while collecting large-scale data is costly and limited demonstrations may lead to localization drift. Existing approaches make different trade-offs: action-chunking policies such as ACT enable low-latency execution and data efficiency but rely on dense visual features without explicit spatial consistency, generative methods such as Diffusion Policy improve expressiveness but can incur iterative sampling latency, vision-language-action and voxel-based methods enhance generalization and geometric grounding but require higher computational cost and system complexity. We introduce a multistage spatial attention module that extracts stable 2D attention points and jointly predicts future attention sequences with a temporal alignment loss. Built upon ACT with a pretrained ResNet visual prior, a multistage attention module extracts task-relevant 2D attention points as a local spatial modality for action prediction. To maintain consistent object tracking, we introduce a self-supervised objective that aligns predicted attention sequences with visual features from future frames, suppressing drift without keypoint annotations and improving stability of the vision-to-action mapping under limited data. Experiments on simulated and real-world fine manipulation tasks, conducted on the ALOHA bimanual platform, evaluate task success, attention drift, inference latency, and robustness to visual disturbances. Results indicate improvements in localization stability and task performance while maintaining low-latency inference under the tested conditions.",
        "relevance_notes": "Directly on ALOHA bimanual platform with fine manipulation. Multistage spatial attention for stable low-latency control. Key paper for bimanual micro-assembly."
    },
    {
        "id": "C02",
        "title": "A Model-based Visual Contact Localization and Force Sensing System for Compliant Robotic Grippers",
        "authors": "Kaiwen Zuo, Shuyuan Yang, Zonghe Chua",
        "year": 2026,
        "venue": "IEEE Robotics and Automation Letters",
        "arxiv_id": "2605.00307",
        "abstract": "Grasp force estimation can help prevent robots from damaging delicate objects during manipulation and improve learning-based robotic control. Integrating force sensing into deformable grippers negotiates trade-offs in cost, complexity, mechanical robustness, and performance. With the growing integration of RGB-D wrist cameras into robotic systems for control purposes, camera-based techniques are a promising solution for indirect visual force estimation. Current approaches mostly utilize end-to-end deep learning, which can be brittle when generalizing to new scenarios, while existing model-based approaches are unsuited to grasping and modern grasper geometries. To address these challenges, we developed a model-based visual force sensing approach integrating an iterative contact localization with generalization to unseen objects. The system extracts structural key points from wrist camera RGB-D images of deforming fin-ray-shaped soft grippers, and uses these key points to define parameters of an inverse finite element analysis simulation in Simulation Open Framework Architecture. The iterative contact localization sub-system utilizes a deep learning-based online 3D reconstruction and pose estimation pipeline to dynamically update contact location, and is robust to visual occlusion and unseen objects. Our system demonstrated an average root mean square error of 0.23 N and normalized root mean square deviation of 2.11% during the load phase, and 0.48 N and 4.34% over the entire grasping process when interacting with different objects under various conditions, showcasing its potential for real-time model-based indirect force sensing of soft grippers.",
        "relevance_notes": "Model-based visual force sensing for soft grippers. Contact localization. Directly relevant to micro-assembly force feedback and contact-rich manipulation."
    },
    {
        "id": "C03",
        "title": "Affordance Agent Harness: Verification-Gated Skill Orchestration",
        "authors": "Haojian Huang, Jiahao Shi, Yinchuan Li, Yingcong Chen",
        "year": 2026,
        "venue": "arXiv cs.RO",
        "arxiv_id": "2605.00663",
        "abstract": "Affordance grounding requires identifying where and how an agent should interact in open-world scenes, where actionable regions are often small, occluded, reflective, and visually ambiguous. Recent systems combine multiple skills (e.g., detection, segmentation, interaction-imagination), yet most orchestrate them with fixed pipelines that are poorly matched to per-instance difficulty, offer limited targeted recovery from intermediate errors, and fail to reuse experience from recurring objects. We propose Affordance Agent Harness, a closed-loop runtime that unifies heterogeneous skills with an evidence store and cost control, retrieves episodic memories to provide priors for recurring categories, and employs a Router to adaptively select and parameterize skills. An affordance-specific Verifier then gates commitments using self-consistency, cross-scale stability, and evidence sufficiency, triggering targeted retries before a final judge fuses accumulated evidence and trajectories into the prediction. Experiments on multiple affordance benchmarks and difficulty-controlled subsets show a stronger accuracy-cost Pareto frontier than fixed-pipeline baselines.",
        "relevance_notes": "Affordance grounding, multi-skill orchestration, verification-gated. Indirectly relevant for micro-assembly task decomposition and affordance-based task planning."
    },
    {
        "id": "C04",
        "title": "Global Sampling-Based Trajectory Optimization for Contact-Rich Manipulation via KernelSOS",
        "authors": "Zhongqi Wei, Frederike Dümbgen",
        "year": 2026,
        "venue": "arXiv cs.RO",
        "arxiv_id": "2604.27175",
        "abstract": "We study global sampling-based trajectory optimization for contact-rich manipulation tasks, using KernelSOS (Kernel-based Sum-of-Squares relaxation). The method handles contact dynamics with friction cones and unilateral constraints via semidefinite relaxation of infinite-dimensional optimization.",
        "relevance_notes": "Contact-rich manipulation trajectory optimization. Relevant for assembly with contacts, insertion tasks."
    },
    {
        "id": "C05",
        "title": "Learning Tactile-Aware Quadrupedal Loco-Manipulation Policies",
        "authors": "Pokuang Zhou, Yuhao Zhou, Quan Luu, et al.",
        "year": 2026,
        "venue": "arXiv cs.RO",
        "arxiv_id": "2604.27224",
        "abstract": "Learning tactile-aware policies for quadrupedal loco-manipulation — combining legged locomotion with manipulative skills using tactile sensing.",
        "relevance_notes": "Tactile-aware but quadruped/legged focus, not bimanual manipulation. Not directly relevant to micro-assembly."
    },
    {
        "id": "C06",
        "title": "FreeOcc: Training-Free Embodied Open-Vocabulary Occupancy Prediction",
        "authors": "Zeyu Jiang, Changqing Zhou, Xingxing Zuo, Changhao Chen",
        "year": 2026,
        "venue": "RSS 2026",
        "arxiv_id": "2604.28115",
        "abstract": "Training-free embodied open-vocabulary 3D occupancy prediction from vision inputs. RSS 2026.",
        "relevance_notes": "Scene understanding, occupancy prediction. RSS 2026 but not direct manipulation methodology."
    },
    {
        "id": "C07",
        "title": "FlexiTac: A Low-Cost, Open-Source, Scalable Tactile Sensing Solution for Robotic Systems",
        "authors": "Binghao Huang, Yunzhu Li",
        "year": 2026,
        "venue": "arXiv cs.RO",
        "arxiv_id": "2604.28156",
        "abstract": "FlexiTac: low-cost, open-source, scalable tactile sensing for robotic manipulation. GelSight-style tactile sensor with scalable manufacturing.",
        "relevance_notes": "Tactile sensing hardware. Relevant for micro-assembly contact detection and force feedback. Open-source."
    },
    {
        "id": "C08",
        "title": "MotuBrain: An Advanced World Action Model for Robot Control",
        "authors": "MotuBrain Team, Chendong Xiang, Fan Bao, et al.",
        "year": 2026,
        "venue": "arXiv cs.RO",
        "arxiv_id": "2604.27792",
        "abstract": "An advanced world action model for robot control — predicting future states and actions for manipulation control.",
        "relevance_notes": "World action model for robot control. Related to manipulation policy learning methodology."
    },
    {
        "id": "C09",
        "title": "DOT-Sim: Differentiable Optical Tactile Simulation with Precise Real-to-Sim Physical Calibration",
        "authors": "Yang You, Won Kyung Do, Aiden Swann, Rika Antonova, Monroe Kennedy, Leonidas Guibas",
        "year": 2026,
        "venue": "ICRA 2026",
        "arxiv_id": "2604.27367",
        "abstract": "Differentiable optical tactile simulation with precise real-to-sim calibration for soft grippers. ICRA 2026. Enables gradient-based tactile sensor optimization and sim-to-real transfer for contact-rich manipulation.",
        "relevance_notes": "Differentiable tactile simulation, ICRA 2026, sim-to-real calibration. Highly relevant for micro-assembly tactile sensing and sim-to-real transfer."
    },
    {
        "id": "C10",
        "title": "LaST-R1: Reinforcing Action via Adaptive Physical Latent Reasoning for VLA Models",
        "authors": "Hao Chen, Jiaming Liu, Zhonghao Yan, et al.",
        "year": 2026,
        "venue": "arXiv cs.RO",
        "arxiv_id": "2604.28192",
        "abstract": "Physical latent reasoning for VLA models, adaptive action reinforcement for robotic manipulation.",
        "relevance_notes": "VLA with physical latent reasoning. Methodologically related to VLA-based manipulation."
    },
    {
        "id": "C11",
        "title": "E2 DT: Efficient and Effective Decision Transformer with Experience-Aware Sampling for Robotic Manipulation",
        "authors": "Kaiyan Zhao, Borong Zhang, Yiming Wang, et al.",
        "year": 2026,
        "venue": "ICRA 2026",
        "arxiv_id": "2605.00159",
        "abstract": "Decision Transformer with experience-aware sampling for efficient robotic manipulation. ICRA 2026.",
        "relevance_notes": "DT-based manipulation, efficiency. Related methodology."
    },
    {
        "id": "C12",
        "title": "GS-Playground: A High-Throughput Photorealistic Simulator for Vision-Informed Robot Learning",
        "authors": "Yufei Jia, Heng Zhang, et al.",
        "year": 2026,
        "venue": "RSS 2026",
        "arxiv_id": "2604.25459",
        "abstract": "High-throughput photorealistic simulator for vision-informed robot learning. RSS 2026.",
        "relevance_notes": "Robot simulation, photorealistic. Relevant for micro-assembly simulation environment."
    },
    {
        "id": "C13",
        "title": "Learning while Deploying: Fleet-Scale Reinforcement Learning for Generalist Robot Policies",
        "authors": "Yi Wang, Xinchen Li, et al.",
        "year": 2026,
        "venue": "arXiv cs.RO",
        "arxiv_id": "2605.00416",
        "abstract": "Large-scale RL for generalist robot policies deployed across a fleet. Industrial-scale manipulation.",
        "relevance_notes": "Fleet-scale RL. Methodologically related to policy learning for manipulation."
    },
    {
        "id": "C14",
        "title": "Recovering Hidden Reward in Diffusion-Based Policies",
        "authors": "Yanbiao Ji, Qiuchang Li, et al.",
        "year": 2026,
        "venue": "ICML 2026",
        "arxiv_id": "2605.00623",
        "abstract": "Recovering hidden rewards from diffusion-based robot policies for better RL training. ICML 2026.",
        "relevance_notes": "Diffusion policy reward learning. Related methodology for manipulation policy."
    },
    {
        "id": "C15",
        "title": "Embodied Interpretability: Linking Causal Understanding to Generalization in Vision-Language-Action Models",
        "authors": "Hanxin Zhang, Mingshuo Xu, et al.",
        "year": 2026,
        "venue": "ICML 2026",
        "arxiv_id": "2605.00321",
        "abstract": "Causal interpretability for VLAs, linking causal understanding to generalization. ICML 2026.",
        "relevance_notes": "VLA interpretability. Methodological interest for VLA-based manipulation."
    },
]
