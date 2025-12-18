# PowerPoint Slide Content: Conference Insights

Based on analysis of 199 conference slide/posters.

---

## Slide 1: High Performance Frameworks / Distributed AI Frameworks

**a) Title:** Scaling AI Systems: Frameworks for Multi‑Task and Distributed Learning

**b) Current background and pain point:**
- Modern AI workloads require coordination across heterogeneous tasks and agents, but existing frameworks struggle with scalability, memory overhead, and efficient resource utilization.
- The gap between small‑scale prototypes and production‑grade distributed systems leads to high engineering costs and suboptimal performance.

**c) Key technological clue revealed by insight:**
- **Cluster terms**: data, scaling, scale, generalization, multi, tasks, agent, framework, performance.
- Emerging frameworks (e.g., SiriuS, PeerBench) focus on bootstrapped reasoning, self‑improving multi‑agent systems, and benchmarking platforms that enable seamless scaling.
- There is a clear trend toward **unified frameworks** that integrate data scaling, multi‑task learning, and agent coordination under a single abstraction.

**d) Technical highlights to inspire future business pursuits:**
- **Potential applications**:
  1. **Enterprise AI orchestration platforms** that automate deployment of multi‑agent workflows across cloud/edge.
  2. **Benchmark‑as‑a‑Service** for continuous evaluation of distributed AI systems.
  3. **Lightweight scaling libraries** that reduce the memory footprint of model merging and continual learning.
- **Relevance**: These frameworks lower the barrier to building large‑scale AI solutions, enabling faster iteration and more robust performance in real‑world settings.

**Referenced posters/slides:**
- ****TTRL: Test-Time Reinforcement Learning**** (by - Yuxin Zuo (1,2), Kaiyan Zhang (1), Li Sheng (2), Shang Qu (1,2), Ganqu Cui (2), Xuekai Zhu (1), Haozhan Li (1,2), Yuchen Zhang (1), Zhiyuan Ma (1), Lifan Yuan (1), Ning Ding (1,2†), Bowen Zhou (1,2†).; - Affiliations: Tsinghua University (1), Shanghai AI Lab (2).; - Contributions: Equal contribution (1), Corresponding authors (†).) – `IMG20251203115156.jpg`
- **NaDRO: Leveraging Dual-Reward Strategies for LLMs Training on Noisy Data** (by - Haolong Qian (Tsinghua Shenzhen International Graduate School, Tsinghua University); - Xianliang Yang (Microsoft Research Asia, Microsoft); - Ling Zhang (Microsoft Research Asia, Microsoft); - Lei Song (Microsoft Research Asia, Microsoft); - Jiang Bian (Microsoft Research Asia, Microsoft); - Chun Yuan (Tsinghua Shenzhen International Graduate School, Tsinghua University)) – `IMG20251203121221.jpg`
- **Joint-Embedding vs Reconstruction: Provable Benefits of Latent Space Prediction for Self-Supervised Learning** (by - Hugues Van Assel (Genentech, Brown University); - Mark Ibrahim (Genentech); - Tommaso Biancalani (Genentech); - Aviv Regev (Meta AI, FAIR); - Randall Balestriero (Brown University, Meta AI, FAIR)) – `IMG20251203122115.jpg`
- **The presentation focused on two topics related to neural network theory:** (by - Zheng-An Chen; - Tao Luo (affiliation: Shanghai Jiao Tong University, inferred from email `luotao41@sjtu.edu.cn`)) – `IMG20251203162450.jpg`
- **G-Vendi Score** (by Author names and affiliations are not provided in the OCR text.) – `IMG20251204085723.jpg`
- **KernelBench** - /home/arcyleung/Projects/ocr_summarizer/source_images/IMG20251202151047.jpg
---

## Slide 2: High Performance Model Inference

**a) Title:** Low‑Latency LLM Serving: Overcoming the Inference Bottleneck

**b) Current background and pain point:**
- Deploying large language models in production faces severe latency, overhead, and parallelism challenges.
- Traditional serving stacks are not optimized for dynamic workloads, leading to unpredictable response times and high operational costs.

**c) Key technological clue revealed by insight:**
- **Cluster terms**: llm, latency, serving, overhead, evaluation, parallelism, os.
- Research focuses on **specialized filters** (e.g., LLM‑Filter) that reduce computational load, dynamic batching, and OS‑level optimizations to cut tail latency.
- The shift from single‑model “judges” to **panel‑based evaluation** (jury‑on‑demand) reflects a move toward more reliable, scalable inference quality assurance.

**d) Technical highlights to inspire future business pursuits:**
- **Potential applications**:
  1. **Real‑time inference engines** with adaptive parallelism for fluctuating query volumes.
  2. **Hardware‑aware serving stacks** that co‑design software with emerging accelerators.
  3. **Trust‑through‑diversity** evaluation services that aggregate multiple LLM judges for critical decision‑making.
- **Relevance**: Faster, more predictable inference directly impacts user experience and operational efficiency, opening new markets for AI‑as‑a‑Service.

**Referenced posters/slides:**
Intelligence per watt IMG20251202152400.jpg https://arxiv.org/pdf/2511.07885 
AdamW vs Muon IMG20251202161107.jpg https://neurips.cc/virtual/2025/loc/san-diego/poster/119109
Edge inference IMG20251202152621.jpg 
- ***Intelligence-per-watt – measuring intelligence efficiency*** (by Author names and affiliations are not provided in the slide.) – `IMG20251202152400.jpg`
- ***Studying Local AI Efficiency through Intelligence-Per-Watt*** (by Missing: Author names and affiliations are not provided in the slide.) – `IMG20251202152544.jpg`
- **Findings – Local AI is viable and improving** (by Not explicitly mentioned in the slide.) – `IMG20251202152621.jpg`
- ***One Filters All: A Generalist Filter For State Estimation*** (by Shiqi Liu\, Wenhan Cao\, Chang Liu, Zeyu He, Tianyi Zhang, Yinuo Wang, Shengbo Eben Li; Affiliation: CiDLAB (Tsinghua University, inferred from context).) – `IMG20251203121057.jpg`
---

## Slide 3: Model Reasoning, Coding

**a) Title:** Closing the Generation‑Verification Gap: Advances in AI Reasoning and Code Synthesis

**b) Current background and pain point:**
- AI‑generated code and reasoning outputs often contain subtle errors that are expensive to detect and correct.
- The lack of effective feedback loops between generation and verification limits the reliability of autonomous coding systems.

**c) Key technological clue revealed by insight:**
- **Cluster terms**: reasoning, rl, model, reinforcement, code, feedback, generation, execution, verification, gap.
- Techniques like **weak‑to‑strong verification** (Weaver) and **execution‑aware feedback** (KernelBench) demonstrate that iterative refinement with targeted feedback dramatically improves output quality.
- Reinforcement learning is being repurposed to train models that “reason about reasoning,” enabling more robust multi‑step problem solving.
- RLVR improves sampling efficiency, but no new knowledge can be extracted from base model using RLVR alone. Unless SFT distillation.

**d) Technical highlights to inspire future business pursuits:**
- **Potential applications**:
  1. **AI‑powered code review tools** that integrate compiler and profiler feedback to suggest optimizations.
  2. **Verification‑as‑a‑Service** for regulatory‑critical domains (finance, healthcare).
  3. **Reasoning‑enhanced chatbots** that can explain their own decision processes, increasing trust.
- **Relevance**: As AI‑assisted development becomes mainstream, tools that ensure correctness and explainability will be essential for adoption in high‑stakes industries.

**Referenced posters/slides:**
- **SiriuS** https://arxiv.org/abs/2502.04780
- **OpenVLThinker: Complex Vision-Language Reasoning via Iterative SFT-RL Cycles** (by Yihe Deng, Hritik Bansal, Fan Yin, Nanyun Peng, Wei Wang, Kai-Wei Chang (UCLA)) – `IMG20251203114831.jpg`
- **NoisyGRPO: Incentivizing Multimodal CoT Reasoning via Noise Injection and Bayesian Estimation** (by - Longtian Qiu, Shan Ning, Jiaxuan Sun, Xuming He; - Affiliation: ShanghaiTech University, Shanghai Engineering Research Center of Intelligent Vision and Imaging, Lingang Laboratory) – `IMG20251203115855.jpg`
- **The Surprising Effectiveness of Negative Reinforcement in LLM Reasoning** https://neurips.cc/virtual/2025/loc/san-diego/poster/116793
---

## Slide 4: Agentic Models, Coding

**a) Title:** Memory‑Augmented Agents: Building Persistent, Scalable Multi‑Agent Systems

**b) Current background and pain point:**
- Today’s LLM‑based agents suffer from short memory spans, high token costs, and difficulty coordinating in long‑running tasks.
- Without a unified memory system, multi‑agent collaborations become brittle and inefficient.

**c) Key technological clue revealed by insight:**
- **Cluster terms**: memory, term, long, systems, challenges, agents, agentic, scalability.
- Graph‑based memory mechanisms (G‑Memory) and constructivist approaches (CAM) provide hierarchical, persistent storage that reduces token overhead and improves context retention.
- **Sequential model merging** enables agents to adapt continuously without full retraining, a key requirement for lifelong learning.

**d) Technical highlights to inspire future business pursuits:**
- **Potential applications**:
  1. **Enterprise knowledge‑graph agents** that maintain corporate memory across departments and projects.
  2. **Personal AI assistants** with lifelong memory of user preferences and past interactions.
  3. **Simulation‑based training environments** where agents learn collaborative strategies through shared memory.
- **Relevance**: Persistent, scalable agent systems will power the next generation of autonomous workflows, from customer support to complex research assistance.

**Referenced posters/slides:**
- ****G-Memory: Tracing Hierarchical Memory for Multi-Agent Systems**** (by Author names and affiliations are not provided in the extracted text.) – `IMG20251203114318.jpg`
- ***Merging on the Fly Without Retraining: A Sequential Approach to Scalable Continual Model Merging*** (by Anke Tang, Enneng Yang, Li Shen, Yong Luo, Han Hu, Lefei Zhang, Bo Du, Dacheng Tao.; Affiliations: Nanyang Technological University (Singapore) + other institutions (e.g., Wuhan University, etc.).) – `IMG20251203122328.jpg`
- **CAM: A Constructivist View of Agentic Memory for LLM-Based Reading Comprehension** (by - Rui Li, Zeyu Zhang, Xiaohe Bo, Zihang Tian, Xu Chen (Renmin University of China); - Quanyu Dai, Zhenhua Dong, Ruiming Tang (Huawei Noah’s Ark Lab)) – `IMG20251204111414.jpg`
- **A-mem: Agentic Memory for LLM Agents** (by Wujiang Xu (Rutgers), Zujie Liang (Rutgers), Kai Mei (Rutgers), Hang Gao (Rutgers), Juntao Tan (Rutgers), Yongfeng Zhang (Rutgers)) – `IMG20251204164703.jpg`
- **Titans: Learning to Memorize at Test Time** (by Ali Behrouz, Peilin Zhong, Vahab Mirrokni; Affiliations not explicitly stated in the provided text.) – `IMG20251204171224.jpg`
---


## Slide 6: Model Trustworthiness, Safety

**a) Title:** Beyond Single Judges: Dynamic Panels for Trustworthy AI Evaluation

**b) Current background and pain point:**
- Evaluating AI outputs for safety, fairness, and accuracy is notoriously difficult; single‑model judges are biased and unreliable.
- The lack of scalable, reproducible evaluation methods hinders regulatory compliance and user trust.

**c) Key technological clue revealed by insight:**
- **Cluster terms**: jury, rag, demand, ai, evaluation, supervised, framework, process.
- The **jury‑on‑demand** paradigm replaces monolithic judges with dynamic panels of LLMs, weighted by their reliability on specific metrics.
- Retrieval‑augmented generation (RAG) is being coupled with rigorous evaluation pipelines to ensure factual consistency.

**d) Technical highlights to inspire future business pursuits:**
- **Potential applications**:
  1. **Compliance‑as‑a‑Service** for regulated industries (finance, healthcare, legal).
  2. **Real‑time content moderation systems** that leverage multi‑model consensus.
  3. **Audit‑trail generators** that document the evaluation process for transparency.
- **Relevance**: As AI regulations tighten, robust evaluation frameworks will become a non‑negotiable requirement for deployment.

**Referenced posters/slides:**
- **Checking?!** (by Author names and affiliations are not visible on the slide.) – `IMG20251203164050.jpg`
- **Jury-on-Demand Training: The Model Space** (by Author names and affiliations are not provided in the slide.) – `IMG20251203165910.jpg`
- **Jury-on-Demand Inference: Reliability-Weighted Scoring** (by Missing (no author names or affiliations provided in the slide/OCR).) – `IMG20251203170248.jpg`
- **Jury-on-Demand Results: Evaluation Protocol** (by Author names and affiliations are not visible on the slide.) – `IMG20251203170547.jpg`
- ***Jury-on-Demand vs. Baselines Results*** (by Author names and affiliations are not visible in the slide.) – `IMG20251203170952.jpg`

- ***Juries, Not Judges! Industry-Scale Evaluation of Trustworthy AI via Dynamic LLM Panels*** (by - Presenter: Freddy Lecue; - Joint Work With: Xiaochuan Li, Ke Wang, Shubham Choudhary, Girija Gouda, Yaqun Wang, Joel Vaughan, Linwei Hu; - Affiliations: Not explicitly stated, but the Wells Fargo logo suggests affiliation with Wells Fargo (note: the slide states views do not reflect affiliated institutions).) – `IMG20251203163319.jpg`
- ***The Art of Checking: Are We There Yet?*** (by Author names and affiliations are not visible on the slide.) – `IMG20251203164401.jpg`
- **LLM Jury-on-Demand: Framework Overview** (by Author names and affiliations are not visible on the slide.) – `IMG20251203165030.jpg`
- **Jury-on-Demand Learning: Summarization Datasets** (by Not explicitly mentioned in the slide.) – `IMG20251203165247.jpg`
---

## Slide 7: Fine‑Tuning & Model Merging

**a) Title:** Model Merging: Agile AI Development

**b) Current background and pain point:**
- Fine‑tuning large models for new tasks is expensive and slow; merging multiple fine‑tuned models without retraining remains an open challenge.
- Existing merging techniques are ad‑hoc and lack theoretical grounding, leading to unpredictable performance.

**c) Key technological clue revealed by insight:**
- **Cluster terms**: model, training, fine, task, merging, tuning, parameters, regret.
- **Task‑vector arithmetic** provides a unified framework that connects simple averaging, Fisher merging, and RegMean, enabling operations like “forgetting” and “task analogies.”
- This algebraic perspective turns model merging into a composable, interpretable operation.

**d) Technical highlights to inspire future business pursuits:**
- **Potential applications**:
  1. **Model‑composition platforms** that allow users to mix‑and‑match expert modules for custom applications.
  2. **Continual‑learning suites** that seamlessly integrate new knowledge while preserving old skills.
  3. **IP‑protection tools** that merge proprietary models without exposing raw parameters.
- **Relevance**: Faster, more flexible model adaptation reduces time‑to‑market for AI products and enables personalized AI at scale.

**Referenced posters/slides:**
- **Connecting simple averaging, Fisher merging, and RegMean** (by Tom et al. (affiliation not specified in the slide).) – `IMG20251202101734.jpg`
- ***Task vectors provide an alternative way of merging...*** (by From “Editing Models with Task Arithmetic” by Ibarco et al. (affiliation not specified in the slide).) – `IMG20251202101804.jpg`
- **Missing (slide does not display a title).** (by Missing (slide does not list authors or affiliations).) – `IMG20251202101916.jpg`
- **Do task vectors work because fine-tuning is inherently linear?** (by Ortiz-Jimenez et al. (from the paper Task Arithmetic in the Tangent Space: Improved Editing of Pre-Trained Models).) – `IMG20251202102104.jpg`
- ***Task Arithmetic in the Tangent Space: Improved Editing of Pre-Trained Models*** (by Ortiz-Jimenez et al. (affiliations not visible in the slide).) – `IMG20251202102221.jpg`
---

## Next Steps

- **Visuals**: Each slide should include a simple chart showing the proportion of images belonging to the topic, a timeline of when the topic appeared, and a word‑cloud of key terms.
- **Data sources**: Reference the underlying analysis (`analysis_results.json`) and the sample presentation titles for credibility.
- **Call to action**: Encourage the audience to explore the full report (`conference_summary.md`) and consider partnerships or internal R&D in the highlighted areas.
