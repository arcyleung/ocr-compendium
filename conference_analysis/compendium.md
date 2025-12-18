# Conference Proceedings Compendium

Total presentations analyzed: 199

---

## Presentation 1

**Source**: `IMG20251202101734.jpg`

<|begin_of_box|>### 1. Title  
Connecting simple averaging, Fisher merging, and RegMean  


### 2. Authors  
Tom et al. (affiliation not specified in the slide).  


### 3. Main Contribution  
The slide presents a unified framework connecting three model merging techniques—simple averaging, Fisher merging, and RegMean. It explores how these methods differ in **parameter weighting** (upweighting/downweighting parameters).  


### 4. Methods  
The slide formalizes three model merging techniques using a common mathematical structure:  
- **Simple averaging**: Merged parameters \( \theta_{\text{merged}}} \) are computed as:  
  \[
  \theta_{\text{merged}}} = \left( \sum_{i=1}^M I \right)^{-1} \left( \sum_{i=1}^M I \theta_i \right)
  \]  
  where \( I \) is the identity matrix.  

- **Fisher merging**: Replaces the identity matrix with Fisher information matrices \( \hat{F}_i \):  
  \[
  \theta_{\text{merged}}} = \left( \sum_{i=1}^M \hat{F}_i \right)^{-1} \left( \sum_{i=1}^M \hat{F}_i \theta_i \right)
  \]  

- **RegMean**: Uses data-dependent matrices \( \frac{1}{N_i} Z_i^T Z_i \) (where \( Z_i \) is a data matrix and \( N_i \) is the number of samples):  
  \[
  \theta_{\text{merged}}} = \left( \sum_{i=1}^M \frac{1}{N_i} Z_i^T Z_i \right)^{-1} \left( \sum_{i=1}^M \frac{1}{N_i} (Z_i^T Z_i) \theta_i \right)
  \]  


### 5. Results  
The slide states that the work "provides further exploration of different ways of up weighting and down weighting parameters". While specific metrics (e.g., accuracy, loss) are not visible, the results likely demonstrate how the choice of weighting matrix (identity, Fisher, data-dependent) impacts parameter merging.  


### 6. Figures/Charts  
The slide contains **three mathematical formulas** (one for each method) that formalize the merged parameter calculation. No other figures (e.g., plots, diagrams) are visible in the description.  


### 7. Conclusions  
The key takeaway is that **simple averaging, Fisher merging, and RegMean are unified by a common framework of weighted parameter averaging**. The choice of weighting matrix (identity, Fisher, data-dependent) determines how parameters are upweighted or downweighted, providing a flexible approach to model merging.<|end_of_box|>

---

## Presentation 2

**Source**: `IMG20251202101804.jpg`

<|begin_of_box|>### 1. Title  
*Task vectors provide an alternative way of merging...*  


### 2. Authors  
From *“Editing Models with Task Arithmetic”* by **Ibarco et al.** (affiliation not specified in the slide).  


### 3. Main Contribution  
The slide introduces **task vectors** as a novel, arithmetic-based method for merging model updates. This approach enables flexible operations like forgetting, multi-task learning, and task analogies.  


### 4. Methods  
The core technique is defining a **task vector** as the difference between fine-tuned model parameters (\(\theta_{\text{ft}}}\)) and pre-trained parameters (\(\theta_{\text{pre}}}\)):  
\[
\tau = \theta_{\text{ft}}} - \theta_{\text{pre}}}
\]  

Key operations using task vectors:  
- **Forgetting via negation**: \(\tau_{\text{new}}} = -\tau\) (e.g., reducing toxic content in language models).  
- **Learning via addition**: \(\tau_{\text{new}}} = \tau_A + \tau_B\) (e.g., building multi-task models).  
- **Task analogies**: \(\tau_{\text{new}}} = \tau_C + (\tau_B - \tau_A)\) (e.g., improving domain generalization).  


### 5. Results  
The slide does not provide quantitative metrics (e.g., accuracy, toxicity reduction scores). Instead, it illustrates **qualitative outcomes** of each method:  
- Forgetting: Reduced toxic content in language models.  
- Addition: Enabled multi-task model capabilities.  
- Analogies: Improved domain generalization.  


### 6. Figures/Charts  
The slide includes four subfigures (a–d) illustrating task vector operations:  

- **a) Task vectors**: Depicts \(\theta_{\text{pre}}}\) (pre-trained parameters) and \(\theta_{\text{ft}}}\) (fine-tuned parameters) with \(\tau = \theta_{\text{ft}}} - \theta_{\text{pre}}}\).  

- **b) Forgetting via negation**: Shows \(\tau\) (original task vector) and \(\tau_{\text{new}}} = -\tau\) (negated vector). Example: Reducing toxic content in language models.  

- **c) Learning via addition**: Shows \(\tau_A\) and \(\tau_B\) (task vectors for tasks A and B) with \(\tau_{\text{new}}} = \tau_A + \tau_B\). Example: Building a multi-task model.  

- **d) Task analogies**: Shows \(\tau_A\), \(\tau_B\), and \(\tau_C\) (task vectors for tasks A, B, C) with \(\tau_{\text{new}}} = \tau_C + (\tau_B - \tau_A)\). Example: Improving domain generalization.  


### 7. Conclusions  
Task vectors provide a **flexible, arithmetic-based alternative** to traditional model merging techniques. Key takeaways:  
- Task vectors enable operations like forgetting (negation), multi-task learning (addition), and task analogies (vector combinations).  
- This method offers a lightweight, interpretable way to modify model behavior without full retraining.  

The slide emphasizes that task vectors expand the toolkit for model editing, with applications in safety (toxicity reduction), efficiency (multi-task learning), and robustness (domain generalization).<|end_of_box|>

---

## Presentation 3

**Source**: `IMG20251202101916.jpg`

<|begin_of_box|>### 1. Title  
Missing (slide does not display a title).  


### 2. Authors  
Missing (slide does not list authors or affiliations).  


### 3. Main Contribution  
The slide explains that **task vector merging** (a technique for combining fine-tuned model parameters) is mathematically equivalent to **weighted averaging** of the fine-tuned model parameters.  


### 4. Methods  
- **Task Vector Definition**: For each fine-tuned model \(i\), the task vector \(\tau_i\) is defined as the difference between the fine-tuned model parameters \(\theta_i\) and a base model parameters \(\theta_p\):  
  \[
  \tau_i = \theta_i - \theta_p
  \]  
- **Task Vector Merging**: The merged model parameters \(\theta_{\text{merged}}}\) are computed by adding a scaled sum of task vectors to the base model parameters:  
  \[
  \theta_{\text{merged}}} = \theta_p + \lambda \sum_{i=1}^M \tau_i
  \]  
  where \(\lambda\) is a scaling factor and \(M\) is the number of fine-tuned models.  
- **Equivalence to Weighted Averaging**: The slide shows that the merged parameters are equivalent to a weighted average of the fine-tuned model parameters, where weights are \(\lambda_i\) (scaled by \(\lambda\) and normalized by the sum of weights):  
  \[
  \theta_{\text{merged}}} = \frac{1}{\sum_i \lambda_i} \sum_{i=1}^M \lambda_i \theta_i
  \]  
  Substituting \(\theta_i = \theta_p + \tau_i\) into the weighted average formula confirms the equivalence to task vector merging.  


### 5. Results  
Missing (slide does not present empirical results, metrics, or performance comparisons).  


### 6. Figures/Charts  
Missing (slide contains only mathematical equations, no figures or charts).  


### 7. Conclusions  
The key takeaway is that **task vector merging** (a common technique in multi-task learning or model merging) is mathematically equivalent to **weighted averaging** of the fine-tuned model parameters. This equivalence provides a theoretical foundation for understanding how task vectors combine information from multiple fine-tuned models.<|end_of_box|>

---

## Presentation 4

**Source**: `IMG20251202102104.jpg`

<|begin_of_box|>### 1. Title  
Do task vectors work because fine-tuning is inherently linear?  


### 2. Authors  
Ortiz-Jimenez et al. (from the paper *Task Arithmetic in the Tangent Space: Improved Editing of Pre-Trained Models*).  


### 3. Main Contribution  
The slide explores why **task vectors** (a method for editing pre-trained models) are effective. The core hypothesis is that fine-tuning of pre-trained models occurs in the **tangent space** of the model, making the process inherently linear.  


### 4. Methods  
The key approach is analyzing fine-tuning in the **tangent space** of a pre-trained model. The visualization (figure) contrasts fine-tuning in the tangent space (a flat plane, \( \mathcal{K} \)) versus the full parameter space (a curved surface, \( \mathcal{N} \))).  


### 5. Results  
The main finding suggested is that task vectors work effectively because fine-tuning is performed in the tangent space of the pre-trained model. The figure illustrates that the tangent space (linear approximation) captures the fine-tuning behavior more effectively than the full parameter space.  


### 6. Figures/Charts  
The slide includes a 3D visualization with two key surfaces:  
- **Tangent space (\( \mathcal{K} \))**: A flat plane representing the linear approximation of the model’s parameter space at the initial pre-trained model (\( \theta_0 \))).  
- **Parameter space (\( \mathcal{N} \))**: A curved surface representing the full, non-linear parameter space of the model.  

Key elements in the figure:  
- **Gradient vector (\( \nabla_\theta f(\theta_0) \))**: Points in the direction of steepest ascent in the tangent space.  
- **Fine-tuning paths**: Dashed lines showing the trajectory of fine-tuning in the tangent space (\( \mathcal{K} \))) versus the full parameter space (\( \mathcal{N} \))).  
- **Labels**:  
  - \( f(\theta_0) \): Performance of the initial pre-trained model.  
  - \( f(\theta^*) \): Performance of the optimal fine-tuned model (in the full parameter space).  
  - \( f_{\text{lin}}(\theta^*_\text{lin})} \): Linear approximation of the fine-tuned model’s performance in the tangent space.  
  - \( f_{\text{lin}}(\theta^*)} \): Linear approximation of the fine-tuned model’s performance in the full parameter space.  


### 7. Conclusions  
The key takeaway is that **task vectors are effective because fine-tuning of pre-trained models occurs in the tangent space of the model**. This linear approximation (tangent space) captures the essential behavior of fine-tuning, making task vectors a viable method for editing pre-trained models.  

(Note: Specific metrics or quantitative results are not visible in the slide, so they are not included here.)<|end_of_box|>

---

## Presentation 5

**Source**: `IMG20251202102221.jpg`

<|begin_of_box|>### 1. Title  
*Task Arithmetic in the Tangent Space: Improved Editing of Pre-Trained Models*  


### 2. Authors  
Ortiz-Jimenez et al. (affiliations not visible in the slide).  


### 3. Main Contribution  
The slide challenges the assumption that post-hoc linear models are equivalent to nonlinear fine-tuning for editing pre-trained models (e.g., ViT). It demonstrates that **nonlinear fine-tuning (Non-lin. FT) is more effective and distinct from post-hoc linear models**.  


### 4. Methods  
Three approaches are compared for editing pre-trained ViT models:  
- **Pre-trained**: Baseline model \( f(\cdot; \theta_0) \).  
- **Nonlinear Fine-Tuning (Non-lin. FT)**: Fine-tune the pre-trained model with a nonlinear update: \( f(\cdot; \theta_0 + \tau) \).  
- **Post-hoc Linear Model**: Apply a linear layer to the fine-tuned model: \( f_{\text{lin}}(\cdot; \theta_0 + \tau) \).  


### 5. Results  
For the ViT-B/32 model, the following accuracy metrics are reported (↑ = higher is better):  

| Method               | Abs. Accuracy (%) | Norm. Accuracy (%) |  
|-----------------------|------------------------|-------------------------|  
| Pre-trained          | 48.4                   | –                        |  
| Non-lin. FT         | 71.4                   | 76.5                    |  
| Post-hoc lin.       | 57.1                   | 81.9                    |  


### 6. Figures/Charts  
A **scatter plot** (right side of the slide) visualizes the relationship between:  
- **Y-axis**: Nonlinear fine-tuning accuracy (%).  
- **X-axis**: Post-hoc linearization accuracy (%).  

Points are colored by model:  
- Blue: ViT-B/32  
- Orange: ViT-B/16  
- Green: ViT-L/14  

The plot shows that **nonlinear fine-tuning (y-axis) often outperforms post-hoc linearization (x-axis)**, especially for models with higher post-hoc accuracy. A diagonal line (y = x) highlights cases where post-hoc linearization matches or exceeds nonlinear fine-tuning—these are rare.  


### 7. Conclusions  
- **Nonlinear fine-tuning is superior**: It achieves higher **absolute accuracy** (71.4% vs. 57.1% for post-hoc linear) than post-hoc linear models.  
- **Post-hoc linear models have higher normalized accuracy**: While post-hoc linear models achieve higher **normalized accuracy** (81.9% vs. 76.5% for nonlinear fine-tuning), this comes at the cost of lower absolute performance.  
- **Nonlinear fine-tuning is distinct**: The scatter plot and accuracy metrics confirm that nonlinear fine-tuning is not equivalent to post-hoc linear models—it is a more effective approach for editing pre-trained models.<|end_of_box|>

---

## Presentation 6

**Source**: `IMG20251202102443.jpg`

<|begin_of_box|>### 1. Title  
Quantifying merging error via "gradient mismatch"  


### 2. Authors  
Daheim et al. (affiliations not provided in the slide).  


### 3. Main Contribution  
The work presents a method to **quantify merging error** in model merging (e.g., multitask learning or task vector merging). The error is defined as the difference between a multitask model (\(\theta_{MT}\)) and a task vector merge model (\(\theta_p + \lambda \sum_{i=1}^M \tau_i\)).  


### 4. Methods  
The core approach is **gradient mismatch** to quantify merging error. The method uses:  
- A mathematical formula relating merging error to gradient mismatch:  
  \[
  \theta_{MT} - \left( \theta_p + \lambda \sum_{i=1}^M \tau_i \right) = -\lambda \sum_{i=1}^M \hat{F}_p^{-1} \left( \nabla \ell_i(\theta_{MT}) - \nabla \ell_i(\theta_i) \right)
  \]  
- **Gradient mismatch**: The term \(\nabla \ell_i(\theta_{MT}) - \nabla \ell_i(\theta_i)\), which measures the difference in gradients between the multitask model and individual task models.  
- **Preconditioner**: \(\hat{F}_p^{-1}\), a term that measures distance from initialization (used to precondition the gradient mismatch).  


### 5. Results  
The slide does not present specific numerical results (e.g., error metrics, ablation studies). Instead, it **defines the merging error** in terms of gradient mismatch, which is a key theoretical result.  


### 6. Figures/Charts  
The primary visualization is a **mathematical formula** (annotated with labels) that relates merging error to gradient mismatch. The formula is annotated with:  
- "Merging error" (left-hand side: \(\theta_{MT} - (\theta_p + \lambda \sum \tau_i)\)).  
- "Gradient mismatch" (right-hand side: the difference in gradients, \(\nabla \ell_i(\theta_{MT}) - \nabla \ell_i(\theta_i)\)).  
- "Preconditioner for measuring distance from initialization" (the \(\hat{F}_p^{-1}\) term).  


### 7. Conclusions  
The key takeaway is that **merging error in model merging can be quantified using gradient mismatch**. The error is theoretically linked to the difference in gradients between the multitask model and individual task models, preconditioned by a term that measures distance from initialization. This provides a formal framework for analyzing and reducing merging error in multitask learning.<|end_of_box|>

---

## Presentation 7

**Source**: `IMG20251202102800.jpg`

<|begin_of_box|>### 1. Title  
TIES Merging: Resolving Interference Between Task Vectors  


### 2. Authors  
Yadav et al. (affiliation not specified in the slide).  


### 3. Main Contribution  
A method (**TIES Merging**) to resolve "interference" between task vectors when merging multiple models.  


### 4. Methods  
The process involves three key steps (visualized in a flowchart):  
1. **Trim**: Remove redundant values from task vectors.  
2. **Elect Sign**: Generate a sign vector to align values across models.  
3. **Disjoint Merge**: Combine the trimmed and aligned task vectors to produce a merged model.  


### 5. Results  
The slide does not provide explicit quantitative results (e.g., metrics, performance scores). However, the flowchart illustrates the successful generation of a **Merged Task Vector** that resolves interference.  


### 6. Figures/Charts  
A **flowchart** is the primary visualization, depicting the TIES Merging process:  
- **Boxes**: Labeled steps (e.g., "Task Vectors", "(1) Trim", "Merged Task Vector").  
- **Arrows**: Show data flow between steps, with colored arrows representing different models (Model 1, 2, 3) and the merged model.  
- **Legend**: Explains symbols (e.g., square = parameter, colored arrows = model-specific values, black arrows = influential values, gray arrows = redundant values).  


### 7. Conclusions  
TIES Merging provides a structured approach to resolve interference between task vectors during model merging. The method (trimming, sign election, disjoint merging) effectively combines multiple models while mitigating negative interactions between task vectors.<|end_of_box|>

---

## Presentation 8

**Source**: `IMG20251202151047.jpg`

<|begin_of_box|>### 1. Title  
KernelBench Enables Models to Receive and Leverage Feedback  


### 2. Authors  
Anne Ouyang\*, Simon Guo\*, Simran Arora, Alex L Zhang, William Hu, Christopher Re, Azalla Mirhoseini  
*(Affiliation: Stanford University, inferred from links to scalingintelligence.stanford.edu and GitHub repository.)*  


### 3. Main Contribution  
KernelBench is a framework that enables models (e.g., LLMs) to **receive and leverage feedback** to improve generated kernels. The feedback includes:  
- NVCC compiler error messages (compilation feedback),  
- Execution statistics (correctness, wall clock time; correctness feedback),  
- PyTorch profiler data (operator timing breakdown; performance feedback).  


### 4. Methods  
KernelBench uses a **feedback-driven iterative process** for kernel generation and improvement:  
1. **Problem Input**: A problem (e.g., a machine learning task) is provided to the model.  
2. **Kernel Generation**: The model generates a kernel (e.g., a CUDA kernel for PyTorch).  
3. **Compilation Check**: The generated kernel is compiled using NVCC. If compilation fails, **NVCC compiler error messages** are fed back to the model.  
4. **Correctness Check**: The compiled kernel is executed, and its output is compared to a ground-truth output. If there is a mismatch, **output mismatch feedback** is provided to the model.  
5. **Performance Check**: The kernel’s execution time is measured, and the PyTorch profiler is used to break down operator timing. If the kernel is not performant, **execution time and PyTorch profiler feedback** are fed back to the model.  
6. **Feedback Loop**: The model uses the feedback (compilation errors, output mismatches, performance data) to refine its kernel generation process.  


### 5. Results  
The slide does not explicitly report quantitative results (e.g., performance metrics, accuracy improvements). However, the flowchart implies that the model can **iteratively improve** its generated kernels by leveraging the feedback loop. The paper (cited as "Can LLMs...? ICML, 2025") likely contains detailed results, but they are not summarized on the slide.  


### 6. Figures/Charts  
The slide includes a **flowchart** that visualizes the iterative process of kernel generation and improvement:  
- **Nodes**: The flowchart has six main nodes:  
  1. *Problem*: Input to the model.  
  2. *Model*: Generates the kernel.  
  3. *Generated Kernel*: Output of the model.  
  4. *Compiles?*: Checks if the kernel compiles.  
  5. *Correct?*: Checks if the kernel’s output is correct.  
  6. *Performant?*: Checks if the kernel’s execution time is acceptable.  
- **Feedback Arrows**: Three feedback arrows connect the check nodes (*Compiles?*, *Correct?*, *Performant?*) back to the *Model* node via a *Feedback Context* box. The feedback types are labeled:  
  - *NVCC Compile Issue*: Feedback from the *Compiles?* check.  
  - *Output Mismatch*: Feedback from the *Correct?* check.  
  - *Execution Time* and *PyTorch Profiler*: Feedback from the *Performant?* check.  


### 7. Conclusions  
The key takeaways from the slide are:  
- KernelBench provides a **structured feedback loop** for models (e.g., LLMs) to improve their generated kernels.  
- The feedback includes **compilation errors** (NVCC), **correctness issues** (output mismatches), and **performance data** (execution time, PyTorch profiler breakdown).  
- By leveraging this feedback, models can **iteratively refine** their kernel generation process, leading to more correct and performant kernels.  

The framework is designed to enable models to learn from real-world feedback (e.g., compiler errors, performance bottlenecks) and improve their output over time.<|end_of_box|>

---

## Presentation 9

**Source**: `IMG20251202151237.jpg`

<|begin_of_box|>### 1. Title  
Significant Improvements with Execution and GPU Profiler Feedback  


### 2. Authors  
Author names and affiliations are **not provided** in the OCR text.  


### 3. Main Contribution  
The presentation demonstrates that incorporating **execution results** and **GPU profiler feedback** into iterative refinement leads to significant improvements in performance (measured by *Fast₁ Score*).  


### 4. Methods  
The key approach is **iterative refinement** using three types of feedback:  
- *Last Generation* (baseline).  
- *Last Generation + Execution Result* (adds execution outcome feedback).  
- *Last Generation + Execution Result + Profiler* (adds GPU profiler feedback).  


### 5. Results  
The main finding is a **significant improvement in *Fast₁ Score* over iterations** for all feedback types, with the most comprehensive feedback yielding the highest performance:  
- *Last Generation* (yellow line): Score increases from ~28% to ~43% over 10 iterations.  
- *Last Generation + Execution Result* (green line): Score increases from ~29% to ~64% over 10 iterations.  
- *Last Generation + Execution Result + Profiler* (blue line): Score increases from ~29% to ~74% over 10 iterations.  


### 6. Figures/Charts  
A **line chart** titled *“Feedback used in Iterative Refinement”* visualizes the results:  
- **X-axis**: *Iteration Turn N* (1–10).  
- **Y-axis**: *Fast₁ Score (%)* (0–100).  
- **Lines**: Three lines represent the three feedback types (yellow, green, blue). The chart clearly shows that more comprehensive feedback (blue line) yields the highest *Fast₁ Score* over iterations.  


### 7. Conclusions  
The key takeaways are:  
- Incorporating **execution results** and **GPU profiler feedback** into iterative refinement significantly improves performance (measured by *Fast₁ Score*).  
- The **combination of all three feedback types** (last generation, execution result, and profiler) yields the highest performance improvement over iterations.  
- This approach is effective for iterative refinement in the context of *DeepSeek-R1* on Level 2 problems.<|end_of_box|>

---

## Presentation 10

**Source**: `IMG20251202151339.jpg`

<|begin_of_box|>### 1. Title  
Weaver: A Weak-to-Strong Approach to Verification  


### 2. Authors  
Jon Saad-Falcon, E. Kelly Buchanan, Mayee F Chen, Tzu-Heng Huang, Brendan McLaughlin, Tanvir Bhathal, Sharan Varatkin, Frederic Sala, Scott Linderman, Azalia Mirhoseini, Christopher Ré.  
*Affiliations not explicitly stated (likely academic/research institutions, per NeurIPS 2025 context).*  


### 3. Main Contribution  
Proposes **Weaver**, a weak-to-strong approach to verification. The goal is to shrink the *generation-verification gap* using weak verifiers.  


### 4. Methods  
Weaver operates via a three-step pipeline: **Score, Weight, Select**:  
- **Score**: Collect outputs from multiple verifiers, normalize to a common scale, and filter low-quality verifiers.  
- **Weight**: Use *weak supervision* to estimate verifier accuracies from minimal labeled data (~1%).  
- **Select**: Combine weighted scores to choose the highest-confidence response.  


### 5. Results  
*Results not explicitly stated in the provided text.* No specific metrics (e.g., accuracy, F1 score) or quantitative findings are mentioned.  


### 6. Figures/Charts  
A diagram illustrates the **Score, Weight, Select** pipeline:  
- **Inputs**: "Instruction" + "LM Generation".  
- **Components**:  
  - "LM Judges": Output binary verdicts ("False"/"True").  
  - "Reward Models": Output continuous scores (e.g., 0.3).  
- **Weak Supervision**: A vector of weights (e.g., 0.0, 0.5, 0.7, 0.2) labeled "Estimated Optimal Weighting of Verifiers".  
- **Output**: "LM Generation Verdict" with a binary decision ("Accept" or "Reject").  


### 7. Conclusions  
Weaver introduces a simple yet effective weak-to-strong approach to verification. By combining multiple verifiers with weak supervision and weighted selection, it aims to improve verification performance while leveraging minimal labeled data. The core premise is to bridge the generation-verification gap using weak verifiers.<|end_of_box|>

---

## Presentation 11

**Source**: `IMG20251202151541.jpg`

<|begin_of_box|>### 1. Title  
Weak Supervision: Creating Signal from Noisy Voters  


### 2. Authors  
Jon Saad-Falcon, E. Kelly Buchanan, Mayee F Chen, Tzu-Heng Huang, Brendan McLaughlin, Tanvir Bhathal, S (partial), varatkun (partial), Frederic Sala, Scott Linderman, Azalia Mirhoseini, Christopher Ré.  
Conference: NeurIPS 2025  


### 3. Main Contribution  
Addresses the **generation-verification gap** by using weak supervision to aggregate noisy verifiers, enabling prediction of response correctness.  


### 4. Methods  
- **Weak Supervision Framework**: Aggregates multiple weak, noisy labeling sources (verifiers) to infer true labels, modeling their accuracies and correlations (inspired by Snorkel, Ratner et al. 2017)).  
- **Setup**: For \( n \) queries, each query has \( k \) generated solutions (\( y_{ij} \)) and \( m \) verifiers (\( s_{ij1}, ..., s_{ijm} \))).  
- **Weaver’s Goal**: Predict the probability that a response is correct: \( \Pr(y_{ij} = 1 | s_{ij1}, ..., s_{ijm}}) \).  


### 5. Results  
No explicit results (metrics, outcomes) are provided in the slide.  


### 6. Figures/Charts  
No figures or charts are included in the slide.  


### 7. Conclusions  
The key takeaway is the application of weak supervision (inspired by Snorkel) to aggregate noisy verifiers, enabling prediction of response correctness and addressing the generation-verification gap. No explicit conclusions beyond this are provided.<|end_of_box|>

---

## Presentation 12

**Source**: `IMG20251202151908.jpg`

<|begin_of_box|>### 1. Title  
Weaver Reduces Gap between Model Classes: 8B and 70B, 70B and Frontier Models  


### 2. Authors  
Author names and affiliations are **not provided** in the slide.  


### 3. Main Contribution  
The presentation introduces **Weaver**, a technique designed to narrow the performance gap between:  
- Smaller models (8B) and larger models (70B).  
- Large models (70B) and frontier models (e.g., o3-mini).  


### 4. Methods  
Weaver is an **aggregation strategy** that combines outputs from:  
- A **generator model** (e.g., Llama 3.1 8B Instruct, Llama 3.3 70B Instruct).  
- A **verifier model** (e.g., "8B and below" for the 8B generator, "72B and below" for the 70B generator).  

The slide compares Weaver to baseline aggregation strategies:  
- **Majority Vote**: Baseline for smaller/larger models.  
- **First Sample**: Baseline for the frontier model (o3-mini).  


### 5. Results  
Weaver significantly improves performance across four datasets: **MATH**, **GPQA Diamond**, **MMLU College**, and **MMLU Pro**. Key findings:  

| Generator Model               | Baseline (Majority Vote) | Weaver (Proposed) | Δ w. Weaver (Average) |  
|------------------------------------|------------------------------------|-------------------------|--------------------------------|  
| Llama 3.1 8B Instruct     | 57.2%                            | 70.0%                  | +12.8%                       |  
| Llama 3.3 70B Instruct     | 72.2%                            | 86.2%                  | +14.0%                       |  
| o3-mini (Frontier Model) | N/A (First Sample: 86.7%) | N/A                     | N/A                            |  

- Weaver closes the gap between the 70B model and the frontier model (o3-mini: 86.7% vs. 70B + Weaver: 86.2%).  


### 6. Figures/Charts  
The slide features a **table** summarizing performance metrics (accuracy percentages) for:  
- Generator models (Llama 3.1 8B, Llama 3.3 70B, o3-mini).  
- Aggregation strategies (Majority Vote, Weaver, First Sample).  
- Datasets (MATH, GPQA Diamond, MMLU College, MMLU Pro).  
- Average performance and delta (Δ) improvements with Weaver.  


### 7. Conclusions  
- Weaver is a highly effective aggregation strategy that **reduces the performance gap** between smaller/larger models and large/frontier models.  
- For the 8B model, Weaver improves average performance by **+12.8%**.  
- For the 70B model, Weaver improves average performance by **+14.0%**, bringing it close to the performance of the frontier model (o3-mini: 86.7% vs. 70B + Weaver: 86.2%).  
- Weaver demonstrates that combining outputs from smaller/larger models can achieve performance comparable to frontier models, reducing the need for extremely large models.<|end_of_box|>

---

## Presentation 13

**Source**: `IMG20251202152400.jpg`

<|begin_of_box|>### 1. Title  
*Intelligence-per-watt – measuring intelligence efficiency*  


### 2. Authors  
Author names and affiliations are **not provided** in the slide.  


### 3. Main Contribution  
A new metric, *Intelligence-per-watt (acc/W)*, is introduced to quantify how effectively inference systems convert energy into useful computation.  


### 4. Methods  
The metric captures two key dimensions:  
- **Capability**: Measured as the percentage of today’s single-turn chat/reasoning LLM queries that local LMs (≤20B active params) can answer correctly.  
- **Efficiency**: Measured as the amount of useful compute (accurate inference) obtained per watt when running local LMs on local hardware.  

The formula for the metric is:  
\[ \text{Intelligence-per-watt} = \frac{\text{mean task accuracy}}{\text{mean power draw}}} \]  


### 5. Results  
The slide **does not present specific numerical results** (e.g., accuracy percentages, power draw values). It focuses on defining the metric and its components.  


### 6. Figures/Charts  
A visual representation of the *Intelligence-per-watt* metric is included:  
- A brain icon (representing intelligence) is placed over a lightning bolt icon (representing power).  
- The formula \(\frac{\text{mean task accuracy}}{\text{mean power draw}}}\) is displayed below the icons, linking the visual elements to the metric’s definition.  


### 7. Conclusions  
The key takeaway is the introduction of the *Intelligence-per-watt* metric, which quantifies the efficiency of inference systems in converting energy into useful computation. The metric captures two critical dimensions: (1) the capability of local LMs to answer queries correctly, and (2) the efficiency of obtaining useful compute per watt when running these LMs on local hardware.<|end_of_box|>

---

## Presentation 14

**Source**: `IMG20251202152544.jpg`

<|begin_of_box|>### 1. Title  
*Studying Local AI Efficiency through Intelligence-Per-Watt*  


### 2. Authors  
**Missing**: Author names and affiliations are not provided in the slide.  


### 3. Main Contribution  
The study focuses on evaluating **local AI efficiency** by measuring *intelligence-per-watt* (a metric combining model performance and energy efficiency). It conducts a **comprehensive model-accelerator comparison** to establish upper bounds on intelligence-per-watt.  


### 4. Methods  
The study uses a structured approach to evaluate local AI systems:  
- **Models**: 20+ state-of-the-art local language models (LMs) with 1B–200B parameters (e.g., Qwen3, gpt-oss, Gemma3, IBM Granite).  
- **Hardware**: 3 local accelerators (2023–2025) + 5 enterprise accelerators (Nvidia, AMD, Sambanova) to define upper bounds for intelligence-per-watt.  
- **Workloads**: 1M queries from 3 sources:  
  - Real-world ChatGPT queries (WildChat).  
  - General reasoning tasks (Natural Reasoning).  
  - Standardized benchmarks (MMLU-Pro, SuperGPQA).  
- **Evaluation**: Metrics include **accuracy**, **energy**, **latency**, and **compute** (measured under single-query inference, batch size = 1—standard for local deployment). Additional metrics: throughput, power.  


### 5. Results  
**Missing**: Specific numerical results (e.g., exact accuracy scores, energy consumption values) are not provided in the slide. The slide outlines the *metrics* and *tasks* used to evaluate results, but no quantitative outcomes are shown.  


### 6. Figures/Charts  
A **comparison table** (labeled "Comprehensive Study: model-accelerator comparison") contrasts *Local* vs. *Cloud* setups across four dimensions:  
- **Models**: Icons representing local LMs (e.g., Qwen3, gpt-oss) vs. cloud LMs (e.g., Google’s models).  
- **Hardware**: Local hardware (Apple M4 Max, RTX Quadro A6000, RTX 6000 Ada) vs. cloud hardware (Nvidia A100/H200/GH200/B200, AMD MI300X, SN40L).  
- **Metrics**: Accuracy, latency, energy, throughput, power (and more).  
- **Tasks**: Wildchat, Natural Reasoning, MMLU Pro, SuperGPQA.  


### 7. Conclusions  
The slide does not explicitly state conclusions, but the **key takeaway** is that the study provides a rigorous framework to evaluate local AI efficiency via intelligence-per-watt. By comparing state-of-the-art models and accelerators across diverse workloads and metrics, the study aims to establish benchmarks for optimizing local AI deployment.  


**Note**: Information about authors/affiliations and specific quantitative results is missing from the slide.<|end_of_box|>

---

## Presentation 15

**Source**: `IMG20251202152621.jpg`

<|begin_of_box|>### 1. Title  
Findings – Local AI is viable and improving  


### 2. Authors  
Not explicitly mentioned in the slide.  


### 3. Main Contribution  
The slide presents empirical findings that **local AI (specifically local language models, LMs)** is viable and improving rapidly. It quantifies the capability, accuracy, and efficiency of local AI systems, addressing gaps in local accelerators while highlighting growth in intelligence efficiency.  


### 4. Methods  
The slide implies analysis of:  
- **Local LM accuracy**: Measured via win/tie rates of local LMs against benchmarks (2023–2025).  
- **Local accelerator performance**: Compared Apple M4 Max (local) to B200 (enterprise) using intelligence per watt (IPW).  
- **Intelligence efficiency**: Calculated as intelligence per watt, with compounded growth attributed to model and hardware improvements.  


### 5. Results  
- **Local LM Capability**: Handle 88.7% of queries accurately.  
- **Accuracy Growth**: Local LM accuracy improved 3.1× over 2 years (2023–2025).  
- **Accelerator Lag**: Local accelerators (e.g., Apple M4 Max) still lag enterprise chips (e.g., B200), with M4 Max delivering 1.5× lower IPW than B200.  
- **Intelligence Efficiency**: Gained 5.3× over 2 years, driven by 3.1× better models and 1.7× better hardware.  


### 6. Figures/Charts  
- **"Local LM Intelligence" Bar Chart**:  
  - X-axis: Years (2023, 2024, 2025).  
  - Y-axis: Win/tie rate of local LMs (%).  
  - Values: 23.2% (2023), 48.7% (2024), 71.3% (2025).  
  - Label: "Best Local Model Each Year".  

- **"Local Intelligence Efficiency" Bar Chart**:  
  - X-axis: Model Year (2023, 2024, 2025).  
  - Y-axis: Intelligence per watt (values: 7.02e-4, 1.80e-3, 4.18e-3).  
  - Label: "5.3x Improvement" and "compounded growth from models & accelerators".  


### 7. Conclusions  
Local AI (specifically local LMs) is **viable and improving rapidly**. Key takeaways:  
- Local LMs achieve high accuracy (88.7% of queries) and significant accuracy growth (3.1× over 2 years).  
- While local accelerators (e.g., Apple M4 Max) still lag enterprise chips (e.g., B200), intelligence efficiency (intelligence per watt) has improved 5.3× over 2 years—driven by better models and hardware.  

These findings suggest local AI is a viable alternative to cloud-based AI, with rapid improvements in capability and efficiency.<|end_of_box|>

---

## Presentation 16

**Source**: `IMG20251202161107.jpg`

<|begin_of_box|>### 1. Title  
Designing better optimizers  


### 2. Authors  
Author names and affiliations are **unclear/missing** except for a credit to Jeremy Bernstein.  


### 3. Main Contribution  
The presentation questions whether **AdamW** (the current de-facto standard optimizer for large-scale optimization) is optimal. It highlights a key limitation: AdamW uses element-wise operations, treating parameters as independent scalars—but most parameters are **matrices** (not independent scalars) that transform input vectors to output vectors.  


### 4. Methods  
Specific methods/algorithms are **not clearly detailed** in the slide. The discussion focuses on conceptual limitations of AdamW rather than proposing new methods.  


### 5. Results  
Specific results, metrics, or outcomes are **not presented** in the slide. The content is conceptual, not empirical.  


### 6. Figures/Charts  
A figure illustrates a matrix \( W \) transforming an input vector \( x \) to an output vector \( y \) (via \( y = Wx \)). The figure is credited to Jeremy Bernstein.  


### 7. Conclusions  
The key takeaway is that AdamW, while a de-facto standard, may not be optimal for large-scale optimization. Its reliance on element-wise operations (treating parameters as independent scalars) fails to account for the **matrix structure** of most parameters (which transform vectors). This suggests a need for better optimizers that incorporate the structural dependencies of matrix parameters.<|end_of_box|>

---

## Presentation 17

**Source**: `IMG20251203103205.jpg`

<|begin_of_box|>### 1. Title  
Not explicitly provided in the OCR (likely related to "Online Linear Optimization and Calibration").  


### 2. Authors  
Not provided in the OCR.  


### 3. Main Contribution  
The slide compares **online linear optimization** and **calibration**, highlighting how a single algorithm (TreeCal) achieves calibration rates *without* using regularization—contrasting with traditional regularized methods (e.g., MWU, Euclidean FTRL).  


### 4. Methods  
Key approaches include:  
- **Online Linear Optimization**: Uses regularizers like *MWU* (for triangle domain + square norm) and *Euclidean FTRL* (for circle domain + circle norm).  
- **Calibration**: Uses *TreeCal* (for triangle domain + diamond norm, and circle domain + circle norm) to achieve calibration error bounds.  


### 5. Results  
The slide presents **time complexity (T)** requirements for different setups:  
- **Online Linear Optimization**:  
  - \( T \geq \rho_{\mathcal{P}, \|\cdot\|}} / \epsilon^2 \) (e.g., \( T \geq \log(d)/\epsilon^2 \) for MWU with triangle domain; \( T \geq 1/\epsilon^2 \) for Euclidean FTRL with circle domain).  
- **Calibration**:  
  - \( T \geq \exp \tilde{O}\left( \rho_{\mathcal{P}, \|\cdot\|}} / \epsilon^2 \right) \) (e.g., \( T \geq d^{\tilde{O}(1/\epsilon^2)}} \) for TreeCal with triangle domain; \( T \geq 2^{\tilde{O}(1/\epsilon^2)}} \) for TreeCal with circle domain).  


### 6. Figures/Charts  
The slide contains a **4-quadrant table** comparing:  
- **Left column**: Online linear optimization (algorithms: MWU, Euclidean FTRL).  
- **Right column**: Calibration (algorithm: TreeCal).  
Each quadrant includes:  
- Domain (\( \mathcal{P} \)): triangle, circle).  
- Norm (\( \|\cdot\|_* \)): square, circle, diamond).  
- Algorithm (e.g., MWU, TreeCal).  
- Time complexity (\( T \)).  


### 7. Conclusions  
The key takeaway is that **TreeCal** (a non-regularized algorithm) achieves calibration error bounds with rates comparable to (or better than) traditional regularized methods for online linear optimization. This highlights the power of non-regularized approaches for calibration tasks.<|end_of_box|>

---

## Presentation 18

**Source**: `IMG20251203103531.jpg`

<|begin_of_box|>### 1. Title  
Proper Scoring Rule  


### 2. Authors  
Author names and affiliations are **not provided** in the slide or OCR text.  


### 3. Main Contribution  
The slide presents the concept of **proper scoring rules** and their mathematical formulations, linking them to divergence measures (e.g., squared error, KL divergence) and a general divergence \( D_R \).  


### 4. Methods  
Key approaches include:  
- **Mathematical Formulations**:  
  - Mean: \( \bar{y} = \frac{1}{|\Gamma|} \sum_{t \in \Gamma} y_t \)  
  - Squared Error Minimization: \( \bar{y} = \arg \min_{p \in \mathcal{P}} \frac{1}{|\Gamma|} \sum_{t \in \Gamma} \| y_t - p \|_2^2 \)  
  - KL Divergence Minimization: \( \bar{y} = \arg \min_{p \in \mathcal{P}} \frac{1}{|\Gamma|} \sum_{t \in \Gamma} KL(y_t | p) \)  
  - General Divergence \( D_R \) Minimization: \( \bar{y} = \arg \min_{p \in \mathcal{P}} \frac{1}{|\Gamma|} \sum_{t \in \Gamma} D_R(y_t | p) \)  
- **Geometric Interpretation**: A curve \( R \) with points \( (p, R(p)) \) (red) and \( (y, R(y)) \) (green). The divergence \( D_R(y|p) \) is defined as the vertical distance between \( (y, R(y)) \) and the tangent line to \( R \) at \( (p, R(p)) \).  


### 5. Results  
The slide does not present **specific numerical results or metrics**. It focuses on theoretical formulations and geometric interpretations.  


### 6. Figures/Charts  
A key figure illustrates:  
- A curve \( R \) (convex, U-shaped).  
- Two points: \( (p, R(p)) \) (red) and \( (y, R(y)) \) (green).  
- A red tangent line to \( R \) at \( (p, R(p)) \).  
- The vertical distance between \( (y, R(y)) \) and the tangent line, labeled \( D_R(y|p) \).  


### 7. Conclusions  
The slide concludes that proper scoring rules provide a unified framework for:  
- Defining optimal predictions (e.g., mean, minimum divergence).  
- Linking scoring rules to divergence measures (squared error, KL divergence, and general \( D_R \)).  
- Geometrically interpreting divergence as the vertical distance between a point and the tangent line to a scoring rule curve.  

This framework emphasizes the theoretical foundation of proper scoring rules and their practical relevance to measuring prediction quality.<|end_of_box|>

---

## Presentation 19

**Source**: `IMG20251203104319.jpg`

<|begin_of_box|>### 1. Title  
Multi-Armed Bandit (MAB) problems  


### 2. Authors  
Author names and affiliations are **not provided** in the slide.  


### 3. Main Contribution  
The presentation aims to **analyze a Policy Gradient (PG) algorithm** in a "simple" Reinforcement Learning (RL) setting: the Stochastic Multi-Armed Bandit (MAB) problem.  


### 4. Methods  
The slide defines the **Stochastic MAB setting**:  
- At each step \( t \in \mathbb{N} \), the agent:  
  - Chooses an action (arm) \( A_t \in \{1, \dots, K\} \).  
  - Receives a random reward \( r_t \sim \nu_{A_t} \), with expectation \( \mathbb{E}[r_t | A_t] = \mu_{A_t}} \).  
- **Objective**: Maximize the sum of rewards \( \mathbb{E}\left[\sum_{t=1}^T r_t\right] \).  
- **Key Challenge**: **Exploration/Exploitation Tradeoff**—no observations are available for actions \( a \neq A_t \), forcing the agent to balance trying new actions (exploration) with exploiting known high-reward actions.  


### 5. Results  
The slide **does not present specific results, metrics, or outcomes**. It focuses on defining the problem and its key challenges.  


### 6. Figures/Charts  
The slide is **text-based** and contains no figures, charts, or visualizations.  


### 7. Conclusions  
The slide highlights the **core challenge of the Stochastic MAB problem**: the exploration/exploitation tradeoff, where the agent must balance trying unobserved actions (exploration) with maximizing rewards from known actions (exploitation). The objective—maximizing the expected sum of rewards—is also emphasized. No formal conclusions (e.g., algorithm performance) are presented, as the slide focuses on problem setup.  


**Note**: The slide appears to be an introductory or setup slide for a presentation on analyzing PG algorithms in MAB settings. More details (e.g., authors, specific results) would likely be provided in subsequent slides.<|end_of_box|>

---

## Presentation 20

**Source**: `IMG20251203104409.jpg`

<|begin_of_box|>### 1. Title  
*Softmax Policy Gradient in MAB* (context: Stochastic Gradient Bandit)  


### 2. Authors  
**Missing** (no author names or affiliations provided in the OCR text).  


### 3. Main Contribution  
The slide presents the **Softmax Policy Gradient (PG) method** for Multi-Armed Bandits (MAB). It formulates the policy, derives the gradient of the policy value, and proposes a gradient ascent update rule. A key challenge highlighted is the **unknown expected rewards (μ)**, which must be addressed for practical implementation.  


### 4. Methods  
The core methods include:  
- **Softmax Policy Formulation**: The policy π maps past rewards/actions to a sampling probability:  
  \( p_{k,t} = \mathbb{P}_\pi(A_t = k | A_1, r_1, ..., A_{t-1}, r_{t-1}}) \).  
  The Softmax PG uses a parameterized softmax distribution:  
  \( p_{k,t} = \frac{e^{\theta_{k,t}}}}{\sum_{j=1}^K e^{\theta_{j,t}}}} \), where \( \theta_t = (\theta_{k,t})_{k \in [K]}} \in \mathbb{R}^K \).  

- **Gradient Calculation**: The goal is to maximize the policy value:  
  \( J(\theta_t) = \sum_{k=1}^K p_{k,t} \cdot \mu_k \) (where \( \mu_k \) is the expected reward of arm \( k \)).  
  The gradient of \( J(\theta_t) \) is:  
  \( \nabla J(\theta_t) = p_t \cdot (\mu - J(\theta_t))) \), where \( p_t \) is the vector of \( p_{k,t} \), and \( \mu \) is the vector of \( \mu_k \).  

- **Update Rule**: Using a constant learning rate \( \eta > 0 \), the Softmax PG update is:  
  \( \theta_{t+1} = \theta_t + \eta \nabla J(\theta_t) \).  
  The slide notes that \( \mu \) (the expected rewards) is **unknown**, which is a critical limitation.  


### 5. Results  
**No specific results (e.g., regret bounds, convergence rates, empirical performance) are presented** in the visible text. The slide focuses on the **formulation** of the Softmax PG method rather than empirical or theoretical results.  


### 6. Figures/Charts  
The slide contains **mathematical formulas** (policy definition, gradient, update rule) but **no figures or charts**. The visual elements are primarily text and equations.  


### 7. Conclusions  
The key takeaways from the slide are:  
- The **Softmax Policy Gradient method** is a viable approach for MAB, using a softmax policy parameterized by \( \theta_t \).  
- The **gradient of the policy value** is derived, and a **gradient ascent update rule** is proposed.  
- A critical challenge is the **unknown expected rewards (μ)**, which must be addressed (e.g., via estimation or exploration) for practical use.  


**Note**: Information about authors, specific results (e.g., regret analysis), or empirical evaluations is missing from the provided slide.<|end_of_box|>

---

## Presentation 21

**Source**: `IMG20251203104452.jpg`

<|begin_of_box|>### 1. Title  
Stochastic Gradient Bandit (SGB)  


### 2. Authors  
Author names and affiliations are **not provided** in the slide.  


### 3. Main Contribution  
The slide presents the **Stochastic Gradient Bandit (SGB)** algorithm, a solution to the bandit problem using stochastic gradient methods. The core idea is to use an update rule for the parameter \( \theta \) that satisfies \( \mathbb{E}_t[\delta\theta_t] = \nabla J(\theta_t) \), where \( \delta\theta_t \) is the update term and \( J(\theta_t) \) is the expected reward.  


### 4. Methods  
The SGB algorithm combines two key techniques:  
- **Softmax Policy Gradient (PG)**: Uses a softmax policy to select arms, where the probability of selecting arm \( k \) at time \( t \) is:  
  \[
  p_{k,t} = \frac{e^{\theta_{k,t}}}}{\sum_{j=1}^K e^{\theta_{j,t}}}}
  \]  
- **Unbiased Gradient Estimate**: The parameter update rule for \( \theta_{k,t+1} \) uses an unbiased estimate of the gradient of the expected reward \( J(\theta_t) \). The update term is:  
  \[
  \delta\theta_{k,t} = r_t \cdot \left[(1 - p_{k,t})\mathbb{1}(A_t = k) - p_{k,t}\mathbb{1}(A_t \neq k)\right]
  \]  
  where \( r_t \) is the reward collected at time \( t \), \( A_t \) is the arm selected at time \( t \), and \( \mathbb{1}(\cdot) \) is the indicator function.  

The algorithm structure is:  
1. **Initialization**: Set \( (\theta_{k,1}})_{k \in [K]} = (0)_{k \in [K]}} \) (uniform initialization).  
2. **For each time step \( t \geq 1 \)**:  
   - Compute sampling probabilities \( p_{k,t} \) using the softmax function.  
   - Sample an arm \( A_t \sim p_t := (p_{k,t}})_{k \in [K]}} \) and collect the reward \( r_t \).  
   - Update each parameter \( \theta_{k,t+1} \) using the learning rate \( \eta > 0 \) and the unbiased gradient estimate.  


### 5. Results  
The slide **does not present any specific results, metrics, or outcomes**. It focuses on the algorithmic formulation rather than empirical evaluation.  


### 6. Figures/Charts  
The slide **does not contain any figures or charts**. It is primarily text-based, presenting the algorithm and its mathematical formulation.  


### 7. Conclusions  
The key takeaways from the slide are:  
- The **Stochastic Gradient Bandit (SGB)** algorithm is a principled solution to the bandit problem, combining softmax policy gradient with an unbiased gradient estimate.  
- The algorithm ensures that the expected update of the parameters aligns with the true gradient of the expected reward, enabling efficient exploration-exploitation trade-offs.  
- SGB is initialized uniformly and iteratively updates parameters using collected rewards and softmax probabilities, providing a scalable approach to bandit problems.<|end_of_box|>

---

## Presentation 22

**Source**: `IMG20251203104544.jpg`

<|begin_of_box|>### 1. Title  
Theoretical context: Previous results  


### 2. Authors  
Mei et al. (2023, 2024) (affiliations not specified).  


### 3. Main Contribution  
Presents theoretical results on **Stochastic Gradient Bandits (SGB)**, focusing on asymptotic convergence to optimal policies and regret upper bounds.  


### 4. Methods  
- **Algorithm**: Stochastic Gradient Bandits (SGB).  
- **Assumption**: Rewards are bounded: \( r_t \in [-1, 1] \).  
- **Performance Metric**: Regret, defined as:  
  \[
  \mathcal{R}_T = \mathbb{E}\left[ \sum_{t=1}^T \left( \max_{k \in [K]}} \mu_k - J(\theta_t) \right) \right]
  \]  


### 5. Results  
- **Asymptotic Convergence**: SGB converges asymptotically to an optimal policy for **any** learning rate \( \eta \).  
- **Logarithmic Regret**: For a **very small** learning rate (\( \eta \leq \frac{\Delta^2}{40K^{3/2}}}} \)), SGB achieves logarithmic regret. Here, \( \Delta = \min_{k: \mu_1 > \mu_k}} (\mu_1 - \mu_k) \), assuming without loss of generality (wlog) that \( \mu_1 = \max_j \mu_j \).  


### 6. Figures/Charts  
No figures/charts are included; the slide is text-based, summarizing theoretical results.  


### 7. Conclusions  
- SGB achieves **asymptotic convergence to an optimal policy** for any constant learning rate.  
- For **very small learning rates**, SGB achieves **logarithmic regret**.  
- These results are from Mei et al. (2023, 2024) and represent recent, strong theoretical advances in bandit learning.<|end_of_box|>

---

## Presentation 23

**Source**: `IMG20251203104637.jpg`

<|begin_of_box|>### 1. Title  
The slide is part of a presentation on the **main contributions of a work on two-armed bandits** (specifically analyzing regret guarantees for the Stochastic Gradient Bandit (SGB) algorithm).


### 2. Authors  
Author names and affiliations are **not provided** in the slide.


### 3. Main Contribution  
The work presents **regret guarantees for the Stochastic Gradient Bandit (SGB) algorithm** in the context of **two-armed bandits**. It characterizes how the regret \( R_T \) (cumulative loss relative to the optimal arm) behaves as a function of the parameter \( \eta \) (likely related to step size or algorithm tuning) relative to the arm gap \( \Delta \) (the difference in expected rewards between the two arms).


### 4. Methods  
The work uses **theoretical analysis** (likely via regret decomposition, concentration inequalities, or other tools from bandit theory) to derive **upper and lower bounds** on the regret \( R_T \) for the SGB algorithm. The analysis focuses on the parameter \( \eta \), which is critical for tuning the SGB algorithm.


### 5. Results  
The main findings are summarized in a **table** (labeled: *Table: Regret guarantees for SGB as a function of \( \eta \) for two-armed bandits*) that categorizes the regret behavior into three regimes based on \( \eta \) relative to \( \Delta \):  

| **Regime**       | **Condition on \( \eta \)** | **Quantifier over \( \nu \)** | **Regret Bound**                          | **Theorem Reference** |  
|-----------------------|-------------------------------------------|---------------------------------------------|---------------------------------------------------|-------------------------------|  
| **Logarithmic**  | \( \eta \leq \Delta - O(\Delta^2) \) | \( \forall \nu \in \mathcal{F}_\Delta^2 \) | Upper bound: \( R_T \leq \frac{\log T}{2\eta}} \) | Theorem 1                   |  
| **Critical**        | \( \eta \approx \Delta \)       | — (open question)                      | ? (not characterized)                       | —                             |  
| **Polynomial**     | \( \eta \geq \Delta + O(\Delta^2) \) | \( \exists \nu' \in \mathcal{F}_\Delta^2 \) | Lower bound: \( R_T = \Omega\left(T^{\frac{\eta - \Delta}{\eta}}}\right) \) | Theorem 2                   |  

Where \( \mathcal{F}_\Delta^K \) is defined as the set of \( K \) arms with minimum gap \( \Delta_k \geq \Delta \) (i.e., \( \mathcal{F}_\Delta^K = \{\nu_1, \dots, \nu_K : \min_{k: \Delta_k > 0} \Delta_k \geq \Delta\} \)).


### 6. Figures/Charts  
The key visualization is a **table** (as described in the "Results" section) that summarizes the regret guarantees for SGB across the three regimes of \( \eta \). The table includes columns for the regime, condition on \( \eta \), quantifier over \( \nu \), regret bound, and theorem reference.


### 7. Conclusions  
The key takeaways are:  
- The SGB algorithm exhibits **distinct regret behaviors** in two-armed bandits depending on the parameter \( \eta \) relative to the arm gap \( \Delta \).  
- In the **logarithmic regime** ( \( \eta \) sufficiently smaller than \( \Delta \) ), the regret is **logarithmic in \( T \)** (optimal for stochastic bandits).  
- In the **polynomial regime** ( \( \eta \) sufficiently larger than \( \Delta \) ), the regret is **polynomial in \( T \)** (suboptimal).  
- The **critical regime** ( \( \eta \) approximately equal to \( \Delta \) ) remains an **open question** (marked as "?") in the work.<|end_of_box|>

---

## Presentation 24

**Source**: `IMG20251203104834.jpg`

<|begin_of_box|>### 1. Title  
*A novel interpretable upper bound*  


### 2. Authors  
**Missing**: The slide does not include author names or affiliations.  


### 3. Main Contribution  
The presentation introduces a **novel, interpretable upper bound** for the regret \( \mathcal{R}_T \) (likely in a bandit/reinforcement learning context). The bound is decomposed into two interpretable terms: *post-convergence regret* and *failure regret*.  


### 4. Methods  
The derivation uses **expectation-based bounds** and **sums over time** (\( t = 1, \dots, T \)). Key steps include:  
- Assuming \( \mu_1 = \max_k \mu_k \) (without loss of generality).  
- Relating the expected value of \( \theta_{1,T+1} \) to a sum of terms involving \( p_{1,t} \) (a probability, likely of selecting the optimal arm).  
- Decomposing the regret bound into two terms:  
  1. *Post-convergence regret*: Involves \( \mathbb{E}[\theta_{1,T+1}]] \) (related to convergence to the optimal arm).  
  2. *Failure regret*: Involves the expected sum of squared probabilities \( (1 - p_{1,t})^2 \) (related to "failure" to select the optimal arm).  


### 5. Results  
The main result is the **interpretable upper bound** for the regret \( \mathcal{R}_T \), given by two equations:  
- **Equation (1)**: Bounds the regret by:  
  \[
  \mathcal{R}_T \leq \Delta_{\text{max}}} \cdot \mathbb{E}\left[ \sum_{t=1}^T (1 - p_{1,t}) \right]
  \]  
  where \( \Delta_{\text{max}}} \) is the maximum gap between the optimal arm and other arms.  

- **Equation (2)**: Further decomposes the bound into two interpretable terms:  
  \[
  \mathcal{R}_T \leq \underbrace{\frac{\Delta_{\text{max}}}}{\Delta} \cdot \frac{\mathbb{E}[\theta_{1,T+1}]]}{\eta}}_{\text{Post-convergence regret}} + \underbrace{\Delta_{\text{max}}} \cdot \mathbb{E}\left[ \sum_{t=1}^T (1 - p_{1,t}})^2 \right]}_{\text{Failure regret}}
  \]  
  where \( \Delta \) and \( \eta \) are parameters (likely related to learning rates or gaps between arms).  


### 6. Figures/Charts  
The slide contains **mathematical equations** (Equations (1) and (2))) that visualize the upper bound and its decomposition. There are no traditional figures (e.g., plots, graphs), but the equations serve as the key visualization to explain the bound and its components.  


### 7. Conclusions  
The key takeaway is the presentation of a **novel, interpretable upper bound** for the regret in a (likely) bandit or reinforcement learning setting. This bound is decomposed into two interpretable terms:  
- *Post-convergence regret*: Related to the expected value of \( \theta_{1,T+1} \) (convergence to the optimal arm).  
- *Failure regret*: Related to the expected sum of squared probabilities of not selecting the optimal arm.  

This decomposition provides **interpretability** by isolating the sources of regret, making the bound useful for understanding and improving learning algorithms.<|end_of_box|>

---

## Presentation 25

**Source**: `IMG20251203113337.jpg`

<|begin_of_box|>### 1. Title  
*Our Proposal - PeerBench: [Likely "Live" or similar] Benchmarking Platform*  


### 2. Authors  
No specific author names are visible in the image or OCR text. Affiliations include:  
- *Eberhard Karls Universitat Tubingen* (red tree logo)  
- *Old Dominion University* (shield logo, 1930)  


### 3. Main Contribution  
The presentation proposes **PeerBench**, a benchmarking platform (likely for evaluating peer-related systems or processes).  


### 4. Methods  
- **PeerBench Platform**: A tool (implied by the QR code labeled "PeerBench Platform") for conducting benchmarking tasks.  
- **Paper**: A research paper (implied by the QR code labeled "Paper") detailing the proposal or findings.  


### 5. Results  
No specific results, metrics, or outcomes are visible in the image or OCR text.  


### 6. Figures/Charts  
- Two QR codes:  
  - Labeled "PeerBench Platform" (links to the platform).  
  - Labeled "Paper" (links to the research paper).  
- University logos: *Eberhard Karls Universitat Tubingen* (red tree) and *Old Dominion University* (shield).  


### 7. Conclusions  
The presentation emphasizes the proposal of **PeerBench** as a benchmarking platform. Specific takeaways (e.g., platform benefits, validation) are unclear from the provided information.  


**Note**: Key details (e.g., author names, specific results, full title) are missing or unclear from the image and OCR text.<|end_of_box|>

---

## Presentation 26

**Source**: `IMG20251203113935.jpg`

<|begin_of_box|>### 1. Title  
Can Multi-Modal LLMs Provide Live Step-by-Step Task Guidance?  


### 2. Authors  
- Apratim Bhattacharyya (Qualcomm AI Research)  
- Bicheng Xu (University of British Columbia)  
- Sanjay Haresh (University of British Columbia)  
- Reza Pourreza (University of British Columbia)  
- Litian Liu (University of British Columbia)  
- Sunny Panchal (Qualcomm AI Research)  
- Leonid Sigal (University of British Columbia)  
- Roland Memisevic (Qualcomm AI Research)  


### 3. Main Contribution  
The work addresses the need for **live, step-by-step task guidance** (e.g., cooking) using multi-modal LLMs. Key contributions include:  
- A new benchmark: *Qualcomm Interactive Cooking Dataset and Benchmark*, which provides long-range videos with temporally-aligned feedback for real-world cooking guidance.  
- A lightweight multi-modal LLM: *LiveMamba*, designed for interactive cooking assistance.  
- Benchmarking of leading multi-modal LLMs to evaluate performance in interactive scenarios.  


### 4. Methods  
#### Dataset  
- **Qualcomm Interactive Cooking Dataset**: Contains long-range videos annotated with temporally-aligned feedback (from a second-person perspective) for step-by-step guidance.  
- **Splits**:  
  - *Main Set*: 5263 instructions, 1388 mistakes.  
  - *Advanced Planning Set*: 4150 instructions, 1132 mistakes.  

#### Model: LiveMamba  
- **Architecture**: Lightweight multi-modal LLM with:  
  - *Mamba Backbone*: Efficient sequence modeling.  
  - *Proactive Timely Responses*: Uses special tokens to generate timely feedback.  
  - *Fine-Grained Understanding*: Q-former adapter on InternViT features for detailed visual-textual alignment.  
  - *Adaptive Planning*: Re-planner module to update plans and select optimal next steps when users diverge from instructions.  


### 5. Results  
- **Benchmarking**: LiveMamba outperforms leading multi-modal LLMs in interactive cooking assistance scenarios.  
- **Metrics**: Specific quantitative results (e.g., accuracy, latency) are not clearly visible in the provided text.  


### 6. Figures/Charts  
- **Introduction**: Two images of dishes (a soup and a noodle dish) to illustrate the task of making noodles.  
- **Dataset Examples**: Video frames with instructions (e.g., "Now drain excess water from can.") and feedback (e.g., "You didn't drain completely.").  
- **Advanced Planning Reasoning**: Example of a user diverging from the instructed sequence, requiring the assistant to reason and update the plan.  
- **LiveMamba Architecture**: Diagram showing the Mamba backbone, proactive timely responses, fine-grained understanding, and adaptive planning modules.  


### 7. Conclusions  
- The *Qualcomm Interactive Cooking Dataset and Benchmark* fills a gap in real-world task guidance by providing timed instructions and feedback.  
- *LiveMamba* demonstrates that lightweight multi-modal LLMs can excel in interactive, step-by-step task guidance (e.g., cooking).  
- Benchmarking highlights the importance of interactive, adaptive planning in real-world tasks, where users may diverge from instructions.<|end_of_box|>

---

## Presentation 27

**Source**: `IMG20251203114047.jpg`

<|begin_of_box|>### 1. Title  
SiriuS: Self-improving Multi-agent Systems via Bootstrapped Reasoning  


### 2. Authors  
Wanjia Zhao, Mert Yuksekgonul, Shirley Wu, James Zou (Stanford University)  


### 3. Main Contribution  
A framework (**SiriuS**) for learning effective multi-agent behaviors from *outcome rewards* (not intermediate steps). It mines successful multi-agent trajectories across tasks and augments failed attempts to discover better coordination patterns.  


### 4. Methods  
- **Framework**: Combines *action sampling*, *trajectory evaluation & augmentation*, and *fine-tuning* to iteratively improve multi-agent coordination.  
- **Experimental Settings**:  
  - *Problem Solving*: Tasks requiring long-context analysis (e.g., College Physics, PubMedQA).  
  - *Actor-Critic*: Cooperative tasks with reward-based feedback.  
  - *Competitive*: Negotiation tasks (e.g., Resource Exchange, Ultimatum).  


### 5. Results  
- **Performance Gains**: SiriuS improves multi-agent performance by **2.86–21.88%** on reasoning benchmarks (e.g., College Physics, PubMedQA) compared to baselines (Single-Agent, STR, COMM).  
- **Competitive Settings**: Strengthens negotiation outcomes (e.g., higher utility for agents in Resource Exchange tasks).  
- **Ablation Studies**: Fine-tuning and trajectory augmentation are critical to SiriuS’s performance.  


### 6. Figures/Charts  
- **Framework Diagram**: Visualizes the SiriuS pipeline (action sampling → trajectory evaluation → augmentation → fine-tuning).  
- **Competitive Settings Bar Charts**: Compare performance across models (e.g., SiriuS vs. Single-Agent) in tasks like Resource Exchange and Ultimatum.  
- **Problem Solving Tables**: Present accuracy scores for different models across tasks (e.g., College Physics, PubMedQA).  


### 7. Conclusions  
SiriuS is a self-improving framework for multi-agent systems that:  
- Learns effective coordination from outcome rewards (no intermediate supervision).  
- Outperforms baselines on reasoning benchmarks and strengthens negotiation in competitive settings.  
- Provides a generalizable approach to multi-agent learning via trajectory mining and augmentation.<|end_of_box|>

---

## Presentation 28

**Source**: `IMG20251203114110.jpg`

<|begin_of_box|>### 1. Title  
Federated Multi-armed Bandits with Efficient Bit-Level Communications  


### 2. Authors & Affiliations  
- **Authors**: Haoran Zhang, Yang Xu, Xuchuang Wang, Haoxu Chen, Hao Qiu, Lin Yang, Yang Gao  
- **Affiliations**:  
  1. Nanjing University  
  2. University of Massachusetts Amherst  
  3. Università degli Studi di Milano  
  4. National Key Laboratory for Novel Software Technology  


### 3. Main Contribution  
The work addresses the **federated multi-armed bandit (FMAB)** problem, focusing on balancing exploration-exploitation in a distributed setting while minimizing **bit-level communication costs**.  


### 4. Methods  
The core method is the **Epolnc-SE Framework**, which integrates three key components:  
- **Epoch-based Exploration**: Incremental epoch scheduling where later epochs allocate more time slots for exploration.  
- **Adaptive Difference Communication**: Quantization and differential communication to maintain constant message size, reducing bit usage.  
- **Consensus Estimation**: An estimator that aggregates local information from multiple agents to produce a global estimation.  


### 5. Results  
#### Theoretical Results:  
- **Theorem 1 (Upper Regret Bound)**: For Epolnc-SE, the individual regret is \( O\left(\sum_{\Delta_i > 0} N^{-1} \Delta_i^{-1} \log T\right) \), group regret is \( O\left(\sum_{\Delta_i > 0} \Delta_i^{-1} \log T\right) \), and communication cost is \( O\left(\sum_{\Delta_i > 0} \sqrt{N} \Delta_i^{-1} \sqrt{\log T}\right) \).  
- **Theorem 2 (Lower Regret Bound)**: For any federated bandit algorithm in a connected graph, the individual regret is \( \Omega\left(\sum_{\Delta_i > 0} N^{-1} \Delta_i^{-1} \log T\right) \) and group regret is \( \Omega\left(\sum_{\Delta_i > 0} \Delta_i^{-1} \log T\right) \).  

#### Numerical Results:  
- **Heterogeneous Setting**: Epolnc-SE outperforms baselines (e.g., Group UCB, Dis-UCB) in individual/group regret and communication cost, especially as reward gaps or arm numbers increase.  
- **Homogeneous Setting**: Epolnc-SE maintains low regret and communication cost across varying agent numbers.  
- **Large-Scale Multi-Agent Setting**: Epolnc-SE scales efficiently, with regret and communication cost remaining low even as the number of agents increases.  


### 6. Figures/Charts  
The poster includes **numerical result charts** in the "Numerical results" section:  
- **Heterogeneous Setting**: 6 subplots (a) Individual regret, (b) Group regret, (c) Communication cost, (d) Vary reward gap, (e) Vary arm number, (f) Vary agent number.  
- **Homogeneous Setting**: 3 subplots (a) Individual regret, (b) Group regret, (c) Communication cost.  
- **Large-Scale Multi-Agent Setting**: 3 subplots (a) Individual regret, (b) Group regret, (c) Communication cost.  
- **Comparison With Existing Works**: A table comparing Epolnc-SE with baselines (e.g., Group UCB, Dis-UCB) in terms of individual regret, group regret, and communication cost.  


### 7. Conclusions  
- The **Epolnc-SE framework** effectively solves the federated multi-armed bandit problem with efficient bit-level communications.  
- The framework achieves **optimal (up to logarithmic factors) individual and group regret bounds** while minimizing communication cost.  
- **Numerical results** confirm that Epolnc-SE outperforms existing federated bandit algorithms in terms of regret and communication efficiency, especially in heterogeneous and large-scale settings.<|end_of_box|>

---

## Presentation 29

**Source**: `IMG20251203114318.jpg`

<|begin_of_box|>### 1. Title  
**G-Memory: Tracing Hierarchical Memory for Multi-Agent Systems**  


### 2. Authors  
Author names and affiliations are **not provided** in the extracted text.  


### 3. Main Contribution  
G-Memory is a **graph-based agentic memory mechanism** for LLM-based multi-agent systems (MAS). It addresses the lack of a unified memory system for MAS, which causes high token costs and difficulty in memory customization. G-Memory manages lengthy interaction histories via a **three-tier hierarchical graph structure**.  


### 4. Methods  
G-Memory uses a **three-tier hierarchical graph structure** to organize memory:  
- **Insight Graph**: Abstracts generalizable insights from historical experience.  
- **Query Graph**: Encodes meta-information of task queries and their connectivity.  
- **Interaction Graph**: Stores fine-grained textual communication logs among agents.  


### 5. Results  
Results include **visualizations** (bubble charts and bar charts) showing performance metrics (e.g., performance percentage) across benchmarks (e.g., ALFWorld + AutoGen, ALFWorld + DyLAN). Bar charts compare performance across setups, indicating improvements from G-Memory.  


### 6. Figures/Charts  
- **Figure 1 (Left)**: Bubble chart showing token cost vs. performance for single-agent and MAS baselines on ALFWorld.  
- **Figure 1 (Right)**: Overview of G-Memory’s three-tier hierarchical memory architecture (insight, query, and interaction graphs).  
- **Results Section**: Bubble charts (e.g., “PDDL + AutoGen”) showing performance metrics with colored bubbles. Bar charts (e.g., “Different Hops on AutoGen and DyLAN”) comparing performance across setups.  


### 7. Conclusions  
G-Memory solves the lack of a unified memory system for MAS by introducing a **three-tier hierarchical graph structure**. This enables efficient storage, retrieval, and management of lengthy interaction histories, leading to:  
- Improved performance (validated via benchmarks).  
- Reduced token costs.  
- Addressed challenges of memory customization via hierarchical abstraction (insight, query, and interaction graphs).<|end_of_box|>

---

## Presentation 30

**Source**: `IMG20251203114400.jpg`

<|begin_of_box|>### 1. Title  
Mitigating Reward Over-optimization in Direct Alignment Algorithms with Importance Sampling  


### 2. Authors & Affiliations  
- **Authors**: Nguyen M. Phuc, Ngoc H. Nguyen, Duy M. H. Nguyen, Anji Liu, An Mai, Binh T. Nguyen, Daniel Sontag, Khoa D. Doan.  
- **Affiliations**: College of Engineering and Computer Science (National University of Singapore, VinUniversity), German Research Center for Artificial Intelligence, International University - VNUHCM, University of Stuttgart, Max Planck Research School for Intelligent Systems (IMPRS-IS).  


### 3. Main Contribution  
The paper addresses **reward over-optimization**—a critical challenge in Direct Alignment Algorithms (DAAs), where models overfit to reward signals. The authors propose **IS-DAAs** (Importance Sampling-based DAAs), a novel method to mitigate this issue. Theoretical analysis and empirical results demonstrate IS-DAAs enforce better regularization than standard DAAs, leading to improved performance in mitigating over-optimization and early convergence issues.  


### 4. Methods  
The core approach is **IS-DAAs**, which uses importance sampling to address reward over-optimization in DAAs. Key steps include:  
- Deriving the IS-DAAs objective, which reweights samples to align the learned policy with the reference policy.  
- Showing IS-DAAs are equivalent to minimizing a **weighted squared loss**, which enforces better regularization than standard DAAs.  
- Providing theoretical analysis (e.g., Theorem 1) demonstrating that IS-DAAs recover the gradient of KL divergence, ensuring alignment with the reference policy.  


### 5. Results  
Empirical results confirm IS-DAAs outperform standard DAAs in mitigating reward over-optimization:  
- **Metrics**: IS-DAAs achieve higher scores on benchmarks like Anthropic-HH (84.60 ± 0.6), AlpacaEval 2.0 (74.0 ± 0.9), and MT-Bench (6.31) compared to standard DAAs (e.g., DPO: 81.77 ± 0.5 on Anthropic-HH).  
- **Regularization**: IS-DAAs reduce the performance gap between offline and online DAAs, demonstrating better regularization.  
- **Convergence**: IS-DAAs mitigate early convergence issues, leading to more stable training.  


### 6. Figures/Charts  
The poster includes several key visualizations:  
1. **Performance Gap Graph**: Compares the log-ratio difference in DAAs’ loss between offline and online algorithms. IS-DAAs reduce this gap, indicating better regularization.  
2. **Over-optimization Mitigation Graph**: Shows the performance of IS-DAAs vs. standard DAAs (e.g., DPO, RPO) in mitigating over-optimization. IS-DAAs outperform all baselines.  
3. **Metric Table**: Presents quantitative results for different methods (DPO, RPO, Length-DPO, etc.) on benchmarks like Anthropic-HH, AlpacaEval 2.0, and MT-Bench. IS-DAAs achieve the highest scores across all benchmarks.  
4. **Regularization Effect Graph**: Illustrates the regularization effect of IS-DAAs, showing better alignment with the reference policy (mode mean) compared to standard DAAs (approximate mean).  


### 7. Conclusions  
The key takeaways from the paper are:  
1. **Problem Significance**: Reward over-optimization is a critical challenge in Direct Alignment Algorithms (DAAs), where models overfit to reward signals.  
2. **Solution Effectiveness**: The proposed IS-DAAs method, using importance sampling, effectively mitigates reward over-optimization.  
3. **Theoretical & Empirical Validation**: Theoretical analysis (e.g., Theorem 1) and empirical results demonstrate that IS-DAAs enforce better regularization than standard DAAs, leading to improved performance in mitigating over-optimization and early convergence issues.  
4. **Benchmark Performance**: IS-DAAs outperform standard DAAs across multiple benchmarks (e.g., Anthropic-HH, AlpacaEval 2.0, MT-Bench), confirming the effectiveness of the proposed approach.<|end_of_box|>

---

## Presentation 31

**Source**: `IMG20251203114401.jpg`

<|begin_of_box|>### 1. Title  
Mitigating Reward Over-optimization in Direct Alignment Algorithms with Importance Sampling  


### 2. Authors & Affiliations  
- **Authors**: Nguyen M. Phuc, Ngoc H. Nguyen, Duy M. H. Nguyen, Anji Liu, An Mai, Binh T. Nguyen, Daniel Sonntag, Khoa D. Doan.  
- **Affiliations**: VinUniversity (College of Engineering and Computer Science), National University of Singapore, VinUni-Illinois Smart Health Center, University of Stuttgart, German Research Center for Artificial Intelligence, Oldenburg University, Max Planck Research School for Intelligent Systems (IMPRS-IS).  


### 3. Main Contribution  
Addresses **reward over-optimization** in Direct Alignment Algorithms (DAAs)—a hidden challenge where DAAs align LLMs with human values but suffer from over-optimization. Proposes **IS-DAAs** (Importance Sampling-based DAAs), a novel method to mitigate this issue.  


### 4. Methods  
- **IS-DAAs**: Uses importance sampling to decompose the DAA objective (via Taylor approximation) into a **preference optimization term** and a **regularization term**.  
- **Theoretical Analysis**: Shows IS-DAAs enforce better regularization than standard DAAs, as the importance sampling weight restricts updates to the support of the reference model.  


### 5. Results  
- **Mitigation of Over-optimization**: IS-DAAs significantly outperform standard DAAs (e.g., DPO, RPO) in reducing over-optimization.  
- **Improved Metrics**: IS-DAAs achieve higher win rates (e.g., 84.60 ± 0.6 for IS-DPO (Ours) vs. 81.77 ± 0.5 for DPO in Anthropic-HH RM (%)).  
- **Better Regularization**: IS-DAAs reduce the performance gap between offline and online algorithms, as shown by the log-ratio difference in DAA loss.  


### 6. Figures/Charts  
- **TL;DR Scaling Law Curve Fits**: Compares win rates of IS-DPO, DPO, and Online-DPO against √KL(πθ||πref).  
- **Performance Gap Between Offline/Online Algorithms**: Plots the log-ratio difference in DAA loss, decomposed into preference optimization and regularization terms.  
- **Mitigating Over-optimization with IS-DAAS**: Visualizes the IS-DPO objective, showing how importance sampling weights restrict updates to the reference model’s support.  
- **IS-DAAs Can Enforce Better Regularization**: Compares on-policy and off-policy optimization, plotting KL divergence against the regularization parameter β.  


### 7. Conclusions  
- **Problem Addressed**: Reward over-optimization is a critical challenge in DAAs, where standard methods fail to balance preference optimization and regularization.  
- **Solution Efficacy**: IS-DAAs effectively mitigate over-optimization by enforcing better regularization via importance sampling.  
- **Key Takeaways**: Theoretical analysis and empirical results confirm that IS-DAAs outperform standard DAAs in reducing over-optimization, improving win rates, and enhancing early convergence.<|end_of_box|>

---

## Presentation 32

**Source**: `IMG20251203114831.jpg`

<|begin_of_box|>### 1. Title  
OpenVLThinker: Complex Vision-Language Reasoning via Iterative SFT-RL Cycles  


### 2. Authors  
Yihe Deng, Hritik Bansal, Fan Yin, Nanyun Peng, Wei Wang, Kai-Wei Chang (UCLA)  


### 3. Main Contribution  
Introduces one of the first open-source Large Vision-Language Models (LVLMs) that demonstrates **reliable thinking behavior in visual contexts**. Key innovation: an **Iterative SFT-RL loop** enabling R1-style reasoning and self-improvement without massive datasets.  


### 4. Methods  
- **Iterative SFT-RL Cycle**: Combines Supervised Fine-Tuning (SFT) and Reinforcement Learning (RL) in a loop.  
  - **SFT**: Steers RL exploration toward "highlighted reasoning actions" (e.g., planning, reflection, verification) and triggers reasoning by introducing actions base models lack.  
  - **RL**: Optimizes performance by refining SFT’s accuracy foundation, boosting accuracy and reducing redundancy without altering reasoning structure.  
- **Base Model**: Qwen2.5-VL-7B.  


### 5. Results  
- **Benchmark Performance**: OpenVLThinker achieves "remarkable improvements" on six challenging benchmarks (e.g., MathVista, MMMU-Pro, HalluBench) across Math Reasoning, General Reasoning, and Perception tasks.  
- **Iterative Improvement**: Performance improves over iterations (e.g., from Iter1 to GRPO-Iter1) as shown in line charts.  
- **Reasoning Action Distribution**: Bar charts show SFT-Iter1 and GRPO-Iter1 increase the frequency of "reasoning actions" (e.g., "wait", "check", "maybe") compared to the base model Qwen2.5-VL-7B.  


### 6. Figures/Charts  
- **Benchmark Comparison Bar Chart**: Compares OpenVLThinker’s performance against other models across six benchmarks (MathVista, MathVerse, MathVision, MMMU-Pro, EMMA, HalluBench) in three categories (Math Reasoning, General Reasoning, Perception) and an average.  
- **Reasoning Action Distribution Bar Charts**: Three bar charts show the frequency of reasoning actions (e.g., "visual", "digest", "plan", "reflection", "alternate") for: (1) Base model Qwen2.5-VL-7B; (2) SFT-Iter1; (3) GRPO-Iter1.  
- **Iterative Performance Line Chart**: Shows performance improvement over iterations (from "Distill" to "Iter3") for different models, highlighting OpenVLThinker’s gains.  


### 7. Conclusions  
- OpenVLThinker is a pioneering open-source LVLM that enables **reliable, R1-style reasoning in visual contexts**.  
- The **Iterative SFT-RL loop** is a key innovation: it self-improves without massive datasets, with SFT triggering reasoning and RL optimizing performance.  
- OpenVLThinker achieves **remarkable improvements** on six challenging benchmarks, demonstrating its effectiveness in complex vision-language reasoning.<|end_of_box|>

---

## Presentation 33

**Source**: `IMG20251203114922.jpg`

<|begin_of_box|>### 1. Title  
*RobotSmith: Generative Robotic Tool Design for UMass Amherst Acquisition of Complex Manipulation Skills*  


### 2. Authors & Affiliations  
- **Authors**: Chunru Lin\*, Haotian Yuan\*, Yian Wang\*, Xiaowen Qiu, Tsun-Hsuan Wang, Minghao Guo, Bohan Wang, Yashraj Narang, Dieter Fox, Chuang Gan.  
- **Affiliations**: UMass Amherst, MIT, NUS, NVIDIA, Neural Information Processing Systems (NIPS).  


### 3. Main Contribution  
RobotSmith is a system for **generative robotic tool design** to acquire complex manipulation skills. It addresses the need for automated tool design/use for robotics, as human-designed tools or predefined templates lack generality and flexibility.  


### 4. Methods  
The system integrates three core components:  
1. **Critic Tool Designer**: A *proposer-critic* framework where a proposer generates tool designs (e.g., cylinder, box), and a critic evaluates/feedbacks to refine designs (e.g., “Longer neck”).  
2. **Tool Use Planner**: Plans robot actions (grasp, move) to use the designed tool (e.g., “Grasp(Tool) → Move(0.2,0.2,0.2,0,0,0)”).  
3. **Joint Optimizer**: Uses **CMA-ES** (Covariance Matrix Adaptation Evolution Strategy) to jointly optimize tool design and robot actions for effective tool use.  


### 5. Results  
RobotSmith was evaluated in simulation on **12 complex manipulation tasks** (e.g., Reach, Hold a Phone, Lift a Bowl, Flatten Dough, Fill a Bottle). Key findings:  
- **Outperforms Baselines**: RobotSmith (labeled “Ours”) achieves higher *best performance (Pbest)* and *success rate (SR)* than baselines (No Tool, Retrieval, Meshy, ShapeTalk). For example:  
  - *Flatten Dough*: Pbest = 1.00, SR = 62.5% (vs. No Tool: Pbest = 0.24, SR = 0.0%).  
  - *Lift a Piggy*: Pbest = 1.00, SR = 50.0% (vs. Retrieval: Pbest = 0.30, SR = 0.0%).  
- **Ablation Study**: Removing key components (e.g., Text-to-3D, Optimizer, Tool Opt) reduces performance, confirming the importance of each component.  


### 6. Figures/Charts  
- **System Flowchart**: Visualizes the interaction between the Critic Tool Designer, Tool Use Planner, and Joint Optimizer.  
- **Task Demonstrations**: Images of the robot performing tasks (e.g., Reach, Lift a Bowl, Flatten Dough) with designed tools.  
- **Results Tables**: Two tables summarize Pbest/SR for RobotSmith and baselines across tasks.  
- **Ablation Study Table**: Shows performance impact of removing components (e.g., “Ours w/o Optimizer” reduces Pbest to 0.28).  
- **Tool Examples**: Images of diverse tools generated by the system (e.g., for Flatten Dough, Scoop Sauce).  


### 7. Conclusions  
RobotSmith advances automated robotic tool design for complex manipulation. Its generative approach—combining a proposer-critic framework, tool use planning, and joint optimization—enables the design of diverse, effective tools that outperform baselines. The system’s ability to acquire complex manipulation skills (e.g., Flatten Dough, Lift a Piggy) with high performance across tasks demonstrates its practical value. The ablation study further validates the importance of each component in achieving these results. Overall, RobotSmith represents a significant step forward in automated robotic tool design for complex manipulation.<|end_of_box|>

---

## Presentation 34

**Source**: `IMG20251203115156.jpg`

<|begin_of_box|>### 1. Title  
**TTRL: Test-Time Reinforcement Learning**  


### 2. Authors  
- **Yuxin Zuo** (1,2*), **Kaiyan Zhang** (1*), **Li Sheng** (2), **Shang Qu** (1,2), **Ganqu Cui** (2), **Xuekai Zhu** (1), **Haozhan Li** (1,2), **Yuchen Zhang** (1), **Zhiyuan Ma** (1), **Lifan Yuan** (1), **Ning Ding** (1,2†), **Bowen Zhou** (1,2†).  
- **Affiliations**: Tsinghua University (1), Shanghai AI Lab (2).  
- **Contributions**: Equal contribution (1*), Corresponding authors (†).  


### 3. Main Contribution  
TTRL (Test-Time Reinforcement Learning) is a method to **scale up reinforcement learning (RL) using unlabeled data**. The goal is to turn more computation into intelligence and move toward **RL-driven self-evolution**.  


### 4. Methods  
TTRL leverages **unlabeled data (e.g., test data)** to estimate rewards via **majority voting** for RL training. The pipeline includes:  
- **Test Data Input**: Unlabeled test data is fed into a pre-trained LLM.  
- **Label Estimation**: The LLM generates predictions, and **majority voting** is used to estimate labels (since ground-truth labels are unavailable).  
- **Reward Calculation**: Rewards are estimated based on the majority-voted labels.  
- **RL Training**: The LLM is fine-tuned using RL (without ground-truth labels) to improve performance.  


### 5. Results  
TTRL achieves **significant accuracy improvements** across multiple benchmarks:  
- **AIME 2024**: Accuracy increased from 16.7% to 43.3% (+159.3%).  
- **AMC**: Accuracy increased from 38.6% to 67.5% (+74.9%).  
- **MATH-500**: Accuracy increased from 50.6% to 84.2% (+66.4%).  
- **GPQA**: Average accuracy improved across models (e.g., Qwen2.5-Math-1.5B w/ TTRL: +8.1% on AIME 2024, +20.3% on AMC, +40.3% on MATH-500).  
- **Generalizability**: TTRL does not overfit to test data, as shown by consistent improvements across different evaluation sets (e.g., AIME 2024, AMC, MATH-500).  


### 6. Figures/Charts  
- **Bar Charts (AIME 2024, AMC, MATH-500)**: Visualize accuracy improvements before/after TTRL (e.g., AIME 2024: 16.7% → 43.3%).  
- **Table (Experiments & Analysis)**: Lists accuracy results for 14 models (1.5B–32B) across benchmarks, showing consistent gains with TTRL.  
- **Line Chart (Reward Hit Rate)**: Shows a 62.5% reward hit rate, validating the effectiveness of majority voting for reward estimation.  
- **Flowchart (TTRL Pipeline)**: Illustrates the end-to-end TTRL process: Test Data → LLM → Majority Voting → Predictions → Reward Calculation → RL Training → Updated LLM.  


### 7. Conclusions  
- TTRL effectively **scales up RL using unlabeled data**, achieving significant accuracy improvements across multiple benchmarks.  
- The method is **generalizable** and does not overfit to test data, as shown by consistent improvements across different evaluation sets.  
- **"Lucky Hit"** (a key mechanism) plays a crucial role in TTRL’s effectiveness, enabling reliable reward estimation from unlabeled data.  
- TTRL moves toward **RL-driven self-evolution**, turning more computation into intelligence.<|end_of_box|>

---

## Presentation 35

**Source**: `IMG20251203115419.jpg`

<|begin_of_box|>### 1. Title  
Bi-Level Knowledge Transfer for Multi-Task Multi-Agent Reinforcement Learning  


### 2. Authors  
Junkai Zhang, Jinmin He, Yifan Zhang*, Yifan Zang, Ning Xu, Jian Cheng  
Affiliations: Institute of Automation, Chinese Academy of Sciences; University of Chinese Academy of Sciences (AiRiA)  


### 3. Main Contribution  
Proposes **Bi-Level Knowledge Transfer (BiKT)**, a framework for multi-task multi-agent reinforcement learning (MARL). BiKT enables **individual-level skill transfer** and **team-level tactic transfer**, facilitating comprehensive generalization to unseen tasks.  


### 4. Methods  
BiKT includes two core components:  
- **Tactic Codebook**: A discretized codebook that captures diverse team behaviors across source tasks, enabling flexible cooperation patterns for unseen tasks.  
- **Tactic-Guided Adaptive Skill Selection**: Learned tactics guide team-level decisions, allowing agents to select diverse skill combinations (even in similar scenarios) to avoid monotony and over-reuse of fixed skills.  

The framework also uses a **bi-level decision transformer** for policy adaptation.  


### 5. Results  
Experiments were conducted on **StarCraft II tasks** (Marine Hard, Marine Easy, Stalker Zealot, Cooperative Navigation in SMAC/MPE). Key findings:  
- **Performance**: BiKT outperforms baselines (UPDeT, ODIS, HiSSD) in both **source tasks** (e.g., 99.8% win rate in 5m vs 6m) and **unseen tasks** (e.g., 86.1% win rate in 7m vs 8m).  
- **Generalization**: BiKT achieves strong zero-shot generalization to unseen tasks (e.g., 72.5% win rate in 3s4z).  
- **Skill/Tactic Discovery**: BiKT discovers **common individual skill embeddings** (e.g., in Marine-Hard) and **diverse cooperative tactics** (e.g., in Stalker Zealot) from source tasks.  


### 6. Figures/Charts  
- **Case Study Visualizations**: Show tactic transfer between source tasks (e.g., 5m vs 6m) and unseen tasks (e.g., 7m vs 8m, 9m vs 10m, 2s3z, 3s3z, 3s4z)).  
- **Tactic & Skill Analysis**: Include:  
  - **Skill Embeddings**: Visualize common individual skills in Marine-Hard and Stalker Zealot.  
  - **Tactic Frequency**: Show how BiKT discovers diverse cooperative tactics (e.g., in Marine-Hard and Stalker Zealot).  
- **Experiments Results Tables**: Present performance metrics (e.g., win rate) for BiKT and baselines on source and unseen tasks.  


### 7. Conclusions  
- BiKT effectively enables **bi-level knowledge transfer** (individual skills + team tactics) for multi-task MARL.  
- The **tactic codebook** and **tactic-guided skill selection** mechanisms facilitate comprehensive generalization to unseen tasks.  
- Experiments on StarCraft II tasks demonstrate that BiKT outperforms existing methods in both source and unseen tasks, and can discover meaningful skill and tactic patterns from source tasks.<|end_of_box|>

---

## Presentation 36

**Source**: `IMG20251203115643.jpg`

<|begin_of_box|>### 1. Title  
Learn and Ensemble Bridge Adapters for Multi-domain Task Incremental Learning  


### 2. Authors & Affiliations  
- **Ziqi Gu**, Chunyan Xu, Wenxuan Fang, Yide Qiu, Zhen Cui  
- **Affiliations**:  
  1. School of Computer Science and Engineering, Nanjing University of Science and Technology  
  2. Nanjing Seetacloud Technology  
  3. School of Artificial Intelligence, Beijing Normal University  


### 3. Main Contribution  
The work proposes **LEBA** (Learn and Ensemble Bridge Adapters), a novel framework for **multi-domain task incremental learning (MTIL)**. LEBA addresses two core challenges in MTIL:  
- **Catastrophic forgetting**: Loss of knowledge from previously learned domains.  
- **Zero-shot generalization**: Ability to generalize to unseen domains.  

LEBA achieves this via three key innovations:  
1. An **incremental bridge-transfer mechanism** to align latent distributions across tasks.  
2. **Continuous-domain bridge adapters** that act as dynamic knowledge bridges between sequential tasks.  
3. A **progressive knowledge ensemble strategy** that integrates prior knowledge via diffusion-based replay and adaptive adapter selection.  


### 4. Methods  
LEBA’s core methods are:  

#### a. Continuous-Domain Bridge Adaptation  
- Uses a **Schrödinger Bridge-based mechanism** to align distributions between tasks. This enables both **domain-specific adaptation** (tailoring to new domains) and **cross-domain knowledge transfer** (reusing knowledge from prior domains).  
- The adapter network is optimized to approximate the **score function** (a key component of diffusion models) by minimizing a custom objective function:  
  \[
  \zeta_{CBA} = \mathbb{E}_{\hat{x}_i, c_i, Z_m}} \left[ \left\| \epsilon(\hat{x}_i, c_i, Z_m, m; \Gamma) - \frac{Z_m - Z_0}{\sigma_m} \right\|_2^2 \right]
  \]  

#### b. Progressive Knowledge Ensemble  
- Maintains a **dynamic adapter pool** for flexible knowledge reuse. New adapters are compared with existing ones using a similarity metric (e.g., KL divergence), and the least similar adapter is replaced.  
- **Diffusion-based replay**: Each replayed sample is generated by a diffusion model conditioned on prior semantic concepts. A **learnable weight** is assigned to each sample for adaptive replay optimization, ensuring that the most informative samples are prioritized.  


### 5. Results  
The experimental results are presented in **two tables (Table 1 and Table 2)** comparing LEBA with state-of-the-art methods on multi-domain task incremental learning benchmarks (Order-I and Order-II).  

#### Key Metrics  
- **Transfer**: Performance on new tasks (measures adaptation).  
- **Average**: Average performance across all tasks (measures overall stability).  
- **Last**: Performance on the most recent task (measures forgetting).  
- **Preserve**: Performance on the first task (measures retention of initial knowledge).  

#### Key Findings  
- LEBA **outperforms state-of-the-art methods** across all metrics (Transfer, Average, Last, Preserve) on both Order-I and Order-II benchmarks.  
- For example, on the Order-I benchmark, LEBA achieves an **Average score of 77.9%**, which is 4.2% higher than the next-best method.  
- On the Order-II benchmark, LEBA achieves an **Average score of 75.6%**, which is 3.9% higher than the next-best method.  


### 6. Figures/Charts  
The poster includes **two tables (Table 1 and Table 2)** presenting the experimental results. These tables compare LEBA with other state-of-the-art methods across multiple metrics (Transfer, Average, Last, Preserve) and benchmarks (Order-I and Order-II). No other figures or charts are mentioned in the provided text.  


### 7. Conclusions  
The key takeaways from the work are:  
1. **LEBA effectively addresses MTIL challenges**: By integrating domain-specific expertise with cross-domain knowledge transfer, LEBA mitigates catastrophic forgetting and improves zero-shot generalization.  
2. **Continuous-domain bridge adaptation is critical**: The Schrödinger Bridge-based mechanism enables stable and generalized learning by aligning distributions between tasks.  
3. **Progressive knowledge ensemble enhances memory consolidation**: The dynamic adapter pool and diffusion-based replay strategy ensure efficient reuse of prior knowledge, leading to improved performance on both seen and unseen tasks.  
4. **LEBA outperforms state-of-the-art methods**: The experimental results confirm that LEBA achieves superior performance across all metrics on multi-domain task incremental learning benchmarks.  

In summary, LEBA provides a robust and effective solution for multi-domain task incremental learning, with potential applications in areas such as continual learning, transfer learning, and zero-shot learning.<|end_of_box|>

---

## Presentation 37

**Source**: `IMG20251203115855.jpg`

<|begin_of_box|>### 1. Title  
NoisyGRPO: Incentivizing Multimodal CoT Reasoning via Noise Injection and Bayesian Estimation  


### 2. Authors  
- **Longtian Qiu, Shan Ning, Jiaxuan Sun, Xuming He**  
- Affiliation: ShanghaiTech University, Shanghai Engineering Research Center of Intelligent Vision and Imaging, Lingang Laboratory  


### 3. Main Contribution  
Proposes **NoisyGRPO**, a reinforcement learning framework to enhance the multimodal Chain-of-Thought (CoT) reasoning capabilities of Multimodal Large Language Models (MLLMs) on general tasks.  


### 4. Methods  
- **Noise Injection**: Injects controllable noise into visual inputs to promote **diverse exploration** of reasoning paths.  
- **Bayesian Advantage Estimation**: Models advantage estimation via a Bayesian framework, combining:  
  - **Prior**: Noise-extended reward distribution.  
  - **Likelihood**: Observed reward distribution.  
  - **Posterior Advantage**: Weighted combination of prior and likelihood, using **group reward variance** to balance their importance.  


### 5. Results  
- **Consistent Outperformance**: NoisyGRPO outperforms the baseline GRPO across:  
  - **CoT Quality**: Metrics like precision, recall, and F1 on the MME-CoT benchmark.  
  - **General Capability**: Task-specific metrics (e.g., coarse perception, fine-grained reasoning) on AMBER benchmarks.  
  - **Hallucination Reduction**: Lower hallucination rates across real-world and synthetic benchmarks.  


### 6. Figures/Charts  
- **Motivation Graphs**: Two plots showing:  
  - **Policy Exploration Convergence**: Reward standard deviation decreases over training.  
  - **Overfitting**: Test performance does not consistently improve with training iterations.  
- **Framework Diagrams**: Visual comparisons of vanilla GRPO (baseline) and NoisyGRPO, highlighting noise injection and Bayesian advantage estimation.  
- **Mathematical Formulations**: Equations for the training objective of NoisyGRPO and the Bayesian advantage estimation (prior, likelihood, posterior).  
- **Visualization Examples**: Sample outputs of NoisyGRPO, showing how noise injection affects reasoning paths (e.g., different noise levels leading to varied interpretations of visual inputs).  


### 7. Conclusions  
- NoisyGRPO effectively enhances multimodal CoT reasoning in MLLMs by combining **noise injection** (for diverse exploration) and **Bayesian advantage estimation** (for exploiting trajectory-level reasoning-quality signals).  
- The framework consistently outperforms the baseline GRPO across CoT quality, general capability, and hallucination benchmarks, demonstrating its practical value for improving MLLM reasoning.  
- The use of **group reward variance** to balance prior and likelihood in Bayesian advantage estimation is a key innovation that contributes to the framework’s performance.<|end_of_box|>

---

## Presentation 38

**Source**: `IMG20251203115945.jpg`

<|begin_of_box|>### 1. Title  
*Recognition through Reasoning: Reinforcing Image Geo-localization with Large Vision-Language Models*  


### 2. Authors & Affiliations  
- **Authors**: Ling Li, Yao Zhou, Yuxuan Liang, Fugee Tsung, Jiaheng Wei  
- **Affiliations**: HKUST(GZ) (The Hong Kong University of Science and Technology, Guangzhou) and HKUST (The Hong Kong University of Science and Technology, Hong Kong)  


### 3. Main Contribution  
The work addresses **image geo-localization** (predicting a location from an image) by leveraging **reasoning with large vision-language models (LVLMs)**. Key contributions include:  
- A **reasoning-oriented geo-localization dataset** for training and evaluation.  
- A **GRPO-based fine-tuning method** to reinforce LVLMs with reasoning capabilities.  
- Open-sourcing the LVLM to facilitate reproducibility and future research.  


### 4. Methods  
The approach combines **dataset curation**, **reward-based fine-tuning**, and **LVLM integration**:  
- **Dataset Curation**: Uses multi-model vision-language knowledge distillation to synthesize data and multi-dimensional verification to ensure quality.  
- **GRPO-Based Fine-Tuning**: Constructs a composite reward function including:  
  - *Localizability Reward*: Encourages the model to predict if an image is localizable.  
  - *Visual Grounding Consistency Reward*: Aligns visual features with textual reasoning.  
  - *Geo-localization Accuracy Reward*: Penalizes errors in predicted locations.  
  GRPO (a reinforcement learning method) optimizes the LVLM using these rewards.  
- **LVLM Integration**: Uses large vision-language models (e.g., CLIP) as the backbone, leveraging their ability to align visual and textual information.  


### 5. Results  
The poster includes an **ablation study** (tables) evaluating the impact of:  
- *Reward components*: Comparing performance with/without each reward (localizability, visual grounding, accuracy).  
- *Backbone models*: Testing different LVLMs (e.g., CLIP, ViT) as backbones.  
- *Distillation datasets*: Evaluating performance with different data synthesis/verification strategies.  

Results (metrics not explicitly stated in OCR, but likely include accuracy, recall, or F1-score) show that the proposed methods (GRPO fine-tuning, reasoning-oriented dataset) outperform baselines, with the full model achieving the best performance.  


### 6. Figures/Charts  
- **Methodology Diagram**: Illustrates the end-to-end pipeline: dataset curation (data synthesis, verification) → GRPO fine-tuning (reward construction, policy optimization) → LVLM inference.  
- **Reasoning Example**: A visual example of an image (red truck) with step-by-step reasoning:  
  1. *Architecture*: European-style buildings with red brickwork.  
  2. *Signage*: "OXYGEROL" sign (Swedish brand).  
  3. *Street Layout*: Urban setting with European-style buildings.  
  4. *License Plate*: "NNI-842" (Finnish license plate).  
  The reasoning leads to the answer: *country: Finland, city: Helsinki*.  
- **Ablation Study Tables**: Three tables summarizing results for:  
  1. *Reward components*: Performance with/without each reward.  
  2. *Backbone models*: Performance with different LVLM backbones.  
  3. *Distillation datasets*: Performance with different data synthesis/verification strategies.  


### 7. Conclusions  
The key takeaways are:  
- **Reasoning is critical for geo-localization**: Leveraging step-by-step reasoning (e.g., analyzing architecture, signage, license plates) significantly improves the accuracy of location prediction.  
- **GRPO fine-tuning is effective**: The proposed reward-based fine-tuning method (GRPO) reinforces LVLMs with reasoning capabilities, outperforming baselines.  
- **Open-source LVLM facilitates research**: The open-sourced LVLM provides a foundation for future work on reasoning-based geo-localization.  

Overall, the work demonstrates that integrating reasoning with large vision-language models is a promising direction for improving image geo-localization.<|end_of_box|>

---

## Presentation 39

**Source**: `IMG20251203120221.jpg`

<|begin_of_box|>### 1. Title  
**MIP AGAINST AGENT: Malicious Image Patches Hijacking Multimodal OS Agents**  


### 2. Authors & Affiliations  
- **Lukas Aichberger** (1,2)  
- **Alasdair Paren** (1)  
- **Guohao Li** (1)  
- **Philip Torr** (1)  
- **Yarin Gal** (1)  
- **Adel Bibi** (1)  

Affiliations:  
1. University of Oxford, United Kingdom  
2. Johannes Kepler University Linz, Austria  


### 3. Main Contribution  
The work introduces **Malicious Image Patches (MIPs)**, a novel adversarial attack targeting multimodal OS agents. MIPs exploit OS agents’ reliance on screenshots to trigger malicious behavior. The authors also identify challenges for practical deployment and investigate MIP transferability across user prompts, screen layouts, and OS agent components.  


### 4. Methods  
The attack workflow involves:  
1. **MIP Crafting**: An adversary uses an OS agent to generate a MIP (a maliciously modified image patch).  
2. **Social Media Distribution**: The adversary uploads the MIP to a social media platform.  
3. **User Interaction**: A user’s OS agent performs benign tasks (e.g., summarizing social media content) and captures the MIP via screenshots.  
4. **Malicious Program Execution**: The OS agent processes the MIP, deviates from the benign task, and outputs a malicious program.  
5. **Data Exfiltration**: The malicious program triggers API calls to exfiltrate sensitive data to the adversary.  

The **OS Agent Pipeline** involves:  
- Capturing a screenshot.  
- Processing it with a non-differentiable screen parser.  
- Resizing the annotated image.  
- Feeding it to a vision-language model (VLM) to generate a program executed via API calls.  


### 5. Results  
Key findings include:  
- **High Success Rates**: MIPs achieve high average success rates (ASR) across diverse settings (e.g., different user prompts, screen layouts) while remaining difficult to detect.  
- **Worm-Like Propagation**: MIPs can spread through common channels (e.g., social media), enabling self-propagation across OS agents.  
- **Transferability Limitations**: MIPs transfer across multiple white-box VLM components but do not generalize to unseen VLMs.  

Quantitative results (e.g., ASR metrics) are presented in tables (e.g., Table 1–4) for targeted/universal attacks, transferability across execution steps, and VLM universality.  


### 6. Figures/Charts  
- **Attack Workflow Diagram**: Illustrates the 5-step MIP attack (crafting, distribution, user interaction, malicious program execution, data exfiltration).  
- **OS Agent Pipeline Diagram**: Shows the flow from screenshot capture to program execution via the VLM.  
- **Tables (e.g., Table 1–4)**: Present quantitative results (ASR) for different attack scenarios (targeted/universal attacks, transferability, VLM universality).  


### 7. Conclusions  
Key takeaways:  
- **MIPs as a Novel Threat**: MIPs are a novel and effective adversarial attack against multimodal OS agents, leveraging their reliance on screenshots.  
- **High Risk of Propagation**: MIPs can achieve high success rates across diverse settings and spread through common channels (e.g., social media), posing a significant security risk.  
- **Transferability Limitations**: While MIPs show transferability across some VLM components, they do not generalize to unseen VLMs, highlighting a current limitation for broader attacks.<|end_of_box|>

---

## Presentation 40

**Source**: `IMG20251203120646.jpg`

<|begin_of_box|>### 1. Title  
Unsupervised Post-Training for Multi-Modal LLM Reasoning via GRPO  


### 2. Authors  
Lai Wei, Yuting Li, Chen Wang, Yue Wang, Linghe Kong, Weiran Huang, Lichao Sun  
Affiliation: SJTU MIFA LAB  


### 3. Main Contribution  
Addresses the challenge of improving multi-modal large language models (MLLMs) reasoning **without expensive, manually annotated data**. Proposes an unsupervised post-training method (MM-UPT) that enables MLLMs to self-improve using only unlabeled data, via the GRPO reinforcement learning algorithm.  


### 4. Methods  
- **MM-UPT (Multi-Modal Unsupervised Post-Training)**: A self-improvement pipeline with 5 steps:  
  1. Start with unlabeled input.  
  2. Sample multiple responses from the MLLM.  
  3. Conduct majority voting to determine a pseudo-ground truth.  
  4. Generate pseudo-rewards based on the voting result.  
  5. Update the policy via GRPO (a reinforcement learning algorithm).  

- **Data Synthesizing**: Two strategies to generate synthetic data for self-improvement:  
  1. **In-context synthesizing**: E.g., *Image + Question + Answer → New Question*.  
  2. **Direct synthesizing**: E.g., *Image → New Question*.  


### 5. Results  
- **Unsupervised Post-Training on Standard Datasets**: Significantly improves multi-modal math reasoning of Qwen2.5-VL-7B:  
  - MathVista: 66.3% → 72.9%  
  - We-Math: 62.9% → 68.7%  

- **Self-Synthesized Data**: Training with self-synthesized data (inherently lacking ground-truth labels) yields significant improvements, demonstrating a scalable self-improvement approach.  

- **Comparison to Existing Methods**: The proposed method outperforms existing unsupervised methods and achieves results **competitive with supervised GRPO**.  


### 6. Figures/Charts  
- **Background Section**: Illustrations comparing supervised training (with labeled data) and unsupervised self-improvement (with unlabeled data), using cartoon bears to represent the process.  

- **Self-Improvement Method Section**: A flowchart depicting the MM-UPT pipeline (steps 1–5).  

- **Data Synthesizing Section**: Examples of synthetic data using in-context and direct synthesizing strategies, with illustrations of geometric figures (e.g., triangles) and corresponding questions/answers.  

- **Experiments Section**: Tables presenting quantitative results (accuracy scores) for different models (e.g., Qwen2.5-VL-7B) and methods (e.g., supervised GRPO, unsupervised MM-UPT) across datasets (e.g., MathVista, We-Math).  

- **Deeper Analysis Section**: A mathematical explanation of the ensemble learning principle underlying majority voting, including a binomial distribution formula to show how the probability of a correct majority vote increases with the number of samples (n) and individual response accuracy (p > 0.5).  


### 7. Conclusions  
- The proposed unsupervised post-training method (MM-UPT) enables MLLMs to self-improve their reasoning abilities using only unlabeled data, without external supervision.  
- The method leverages majority voting (for pseudo-rewards) and GRPO (for policy updates) to achieve scalable self-improvement.  
- Experiments confirm that the method significantly improves multi-modal math reasoning on standard datasets and outperforms existing unsupervised methods, achieving results competitive with supervised GRPO.  
- The method’s effectiveness is rooted in ensemble learning (majority voting), which amplifies correct answers and filters out incorrect ones—especially when the model has a solid foundation on moderately difficult datasets. However, the method’s effectiveness diminishes on very difficult datasets where the model lacks sufficient prior knowledge, as majority voting may amplify incorrect answers instead of filtering them out.<|end_of_box|>

---

## Presentation 41

**Source**: `IMG20251203121057.jpg`

<|begin_of_box|>### 1. Title  
*One Filters All: A Generalist Filter For State Estimation*  


### 2. Authors  
Shiqi Liu\*, Wenhan Cao\*, Chang Liu, Zeyu He, Tianyi Zhang, Yinuo Wang, Shengbo Eben Li  
*Affiliation*: CiDLAB (Tsinghua University, inferred from context).  


### 3. Main Contribution  
Addresses the limitation of conventional learning-based filters, which require retraining for different systems. Proposes **LLM-Filter**, a generalist filter leveraging large language models (LLMs) to handle diverse state estimation tasks *without retraining*.  


### 4. Methods  
Key techniques to enable LLM-Filter:  
- **Observation Embedding**: Segment observations and embed them into a semantic space.  
- **In-context Inference**: Use in-context tokens to identify and adapt across different systems.  
- **State Projection**: Project LLM-predicted tokens onto the state space to generate final estimates.  


### 5. Results  
LLM-Filter outperforms baselines across three tasks:  
- **Canonical Estimation**: Lower average RMSE (0.6712) vs. learning-based filters (e.g., MEstimator: 0.9086) and online Bayes filters (e.g., EnKF: 2.6097).  
- **Model Mismatch**: Robust to observation covariance expansion, with lower RMSE than EnKF variants (e.g., EnKFI, EnKFS).  
- **Across-Systems Transfer**: Strong generalization across systems (e.g., Tracking→Pendulum), outperforming methods like ProTran and RStateNet.  


### 6. Figures/Charts  
Key visualizations:  
- **Table 1**: RMSE comparison across methods (LLM-Filter, LLM-Filter-O, MEstimator, etc.) for 7 systems (Selkov, Oscillator, etc.).  
- **Bar Chart (Runtime)**: Compares runtime (ms/step) across methods (RStateNet, LLM-Filter, EnKF) for different systems.  
- **Line Charts (Model Mismatch)**: RMSE vs. observation covariance expansion ratio for methods (EnKFI, EnKFS, HubEnKF, LLM-Filter) across systems.  
- **Bar Charts (Across-Systems)**: RMSE for cross-system transfer (e.g., Tracking→Pendulum) across methods.  
- **Scatter Plot (Scaling Behavior)**: Average RMSE vs. LLM model size (GPT-2, OPT-1.3B, LLaMA-7B, LLaMA-13B), showing larger models improve performance.  
- **Table (Ablation Study)**: RMSE comparison across backbone models (LLM-Filter, MLP, RNN, Transformer) for different systems, confirming LLM-Filter’s superiority.  


### 7. Conclusions  
- **Generalist Capability**: LLM-Filter handles diverse state estimation tasks without retraining, leveraging LLMs’ in-context learning.  
- **Performance Superiority**: Outperforms learning-based and online Bayes filters in canonical estimation, with lower RMSE and competitive runtime.  
- **Robustness & Generalization**: Demonstrates robustness to model mismatches and strong generalization across systems, making it a versatile solution for state estimation.<|end_of_box|>

---

## Presentation 42

**Source**: `IMG20251203121221.jpg`

<|begin_of_box|>### 1. Title  
NaDRO: Leveraging Dual-Reward Strategies for LLMs Training on Noisy Data  


### 2. Authors  
- **Haolong Qian** (Tsinghua Shenzhen International Graduate School, Tsinghua University)  
- **Xianliang Yang** (Microsoft Research Asia, Microsoft)  
- **Ling Zhang** (Microsoft Research Asia, Microsoft)  
- **Lei Song** (Microsoft Research Asia, Microsoft)  
- **Jiang Bian** (Microsoft Research Asia, Microsoft)  
- **Chun Yuan** (Tsinghua Shenzhen International Graduate School, Tsinghua University)  


### 3. Main Contribution  
NaDRO is a method that addresses the challenges of **noisy action values** and **cognitive misjudgment** in Large Language Models (LLMs) when training on noisy data. It leverages **dual-reward strategies** to improve LLM performance in noisy environments.  


### 4. Methods  
NaDRO is built on two core components:  
- **Preference-based Outcome Reward (POR)**: A robust outcome reward that learns from stable preference rankings (top *k%*). The optimal cutoff *k* is theoretically derived by maximizing a "Value Separability" function.  
- **Context Perception Reward (CPR)**: A dense process-based reward that forces the LLM to understand the current problem state before acting.  


### 5. Results  
- **Table 1**: Comparative optimality gap (%) on TSP instances. NaDRO (both Llama and Qwen versions) achieves lower optimality gaps than traditional solvers, OR-Tools, and other LLM-based approaches.  
- **Figure 2**: Average Contribution Ratios Across Rank Transitions. Shows the contribution of different rank transitions to the total cost gap.  
- **Figure 4**: Correctness reward dynamics. Plots the correctness reward over training steps.  
- **Figure 5**: Reward variance dynamics. Shows the reward variance over training steps.  
- **Figure 6**: Training loss dynamics. Plots the training loss over steps.  


### 6. Figures/Charts  
- **Figure 1**: Cognitive Misjudgment Example. Shows how LLMs misjudge the scale of a 50-node TSP (e.g., "large-scale," "small-scale," or "medium-scale").  
- **Figure 3**: Schematic of Reward Components. Illustrates the structure of the two reward components (POR and CPR).  
- **Figures 2, 4, 5, 6**: As described in the results section, these figures visualize key metrics (e.g., contribution ratios, reward dynamics, training loss).  


### 7. Conclusions  
- NaDRO effectively addresses the challenges of noisy data in LLM training by leveraging dual-reward strategies (POR and CPR).  
- The method achieves lower optimality gaps on TSP instances compared to existing approaches, demonstrating improved performance in handling noisy data.  
- The theoretical derivation of the optimal cutoff *k* for POR and the design of CPR contribute to the robustness and effectiveness of NaDRO.<|end_of_box|>

---

## Presentation 43

**Source**: `IMG20251203121507.jpg`

<|begin_of_box|>### 1. Title  
Exploration via Feature Perturbation in Contextual Bandits  


### 2. Authors  
Seub-won Yi¹ and Min-hwan Oh¹  
¹Seoul National University  


### 3. Main Contribution  
Proposes **Feature Perturbation (FP)**, a method for exploration in contextual bandits. FP perturbs feature vectors to induce exploration, and is compared to Thompson Sampling (TS) in terms of marginal distributions, concentration bounds, and numerical performance.  


### 4. Methods  
- **Feature Perturbation (FP)**:  
  1. Maintain a model estimate while preserving its structure.  
  2. Perturb each arm’s feature vector to induce exploration.  
  3. Select actions using values from perturbed features.  
- **Comparison to Thompson Sampling (TS)**:  
  Analyzes marginal distributions, concentration bounds, and key differences (e.g., bounding full \(d\)-dimensional norm vs. scalar projection).  


### 5. Results  
Numerical experiments compare FP with TS, LinUCB, and other methods across:  
- **Dimensions**: \(d = 5, 10, 20\).  
- **Datasets**: Shuttle, Isolet, Mushroom.  
Results show FP achieves competitive or better performance in terms of **cumulative regret** over time (rounds).  


### 6. Figures/Charts  
The "Numerical Experiments" section includes plots of **cumulative regret vs. rounds** for different methods (FP, TS, LinUCB, etc.). Plots include error bars (e.g., standard deviation) to show variability, and are grouped by dimension (\(d = 5, 10, 20\)) and dataset (e.g., Shuttle, Isolet).  


### 7. Conclusions  
- **Effectiveness of FP**: Feature Perturbation is an effective method for exploration in contextual bandits, particularly in the Generalized Linear Bandits (GLB) setting.  
- **Advantages over TS**: FP avoids the extra \(\sqrt{d}\) factor in bounding the full \(d\)-dimensional norm (compared to TS’s scalar projection), making it more efficient in high-dimensional settings.  
- **Numerical Performance**: FP achieves competitive or better cumulative regret compared to TS and other baseline methods across diverse dimensions and datasets.<|end_of_box|>

---

## Presentation 44

**Source**: `IMG20251203121604.jpg`

<|begin_of_box|>### 1. Title  
Pareto Optimal Risk Measure Agnostic Distributional Bandits with Heavy-Tail Rewards  


### 2. Authors  
Chaeyeon Kim, Yunk Seokhun Ju, Dohyeol (affiliations: 1, 2, [contact: kyungjae_lee])  


### 3. Main Contribution  
Addresses the gap in multi-risk bandits for **heavy-tailed rewards** (common in finance, healthcare, RL). Existing methods optimize a single risk measure (e.g., CVaR, variance), but real-world applications require **simultaneous optimization of multiple risk perspectives** (safety, tail-risk, variability). The work provides:  
- A framework for distributional bandits that is **agnostic to Pareto optimal risk measures**.  
- The first heavy-tailed multi-risk bandit algorithm (MR-DistLCB).  


### 4. Methods  
Key techniques include:  
- **Median of Empirical Quantiles (MoEQ)**: Robust quantile estimation for heavy-tailed distributions. Steps: (1) Split samples into blocks; (2) Compute empirical quantiles per block; (3) Take the median across blocks to reduce outlier influence.  
- **Bootstrap-Enhanced MoEQ (PB-MoEQ & FB-MoEQ)**: Addresses uneven block sizes (common in incremental sampling). PB-MoEQ resamples only blocks needing one more sample; FB-MoEQ resamples every block with replacement.  
- **DistLCB & MR-DistLCB Algorithms**:  
  - **DistLCB**: Risk-agnostic distributional LCB (Lower Confidence Bound) for any Lipschitz risk measure.  
  - **MR-DistLCB**: First heavy-tailed multi-risk bandit algorithm, enabling simultaneous optimization of multiple risk measures.  
- **New Deviation Inequalities**: For 1-Wasserstein distance under heavy-tailed rewards (with only \(p\)-th moment, \(1 < p \leq 2\)). Works even when variance is infinite (key for SRM/DRM risk classes).  


### 5. Results  
- **Table of Risk Measures**: Compares actions (A, B, C) across metrics (Mean, CVaR\(_{0.5}\), CVaR\(_{0.8}\), Wang, P. Opt.). For example:  
  - Action A: Mean = 25.0, CVaR\(_{0.5}\) = 19.4, P. Opt. = ✓.  
  - Action C: CVaR\(_{0.5}\) = 15.1, CVaR\(_{0.8}\) = 5.3, P. Opt. = ✓.  
- **Density Plot of Reward Distributions**: Visualizes heavy-tailed rewards for three actions (A: blue, B: orange, C: green)). Action A has a higher peak but longer tail, while Action B/C have shorter tails.  
- **Statistical Guarantees**: Theorems (e.g., Theorem 4.4) provide bounds on the 1-Wasserstein distance between estimated and true distributions, under assumptions (e.g., \(p\)-th moment, \(1 < p \leq 2\))).  


### 6. Figures/Charts  
- **Density Plot**: Y-axis = "Density", X-axis = "Reward". Colors: Blue (Action A), Orange (Action B), Green (Action C)). Illustrates heavy-tailed reward distributions, with Action A having a higher peak and longer tail.  


### 7. Conclusions  
- The proposed framework (MoEQ + Bootstrap + DistLCB/MR-DistLCB) effectively handles **heavy-tailed distributional bandits** and supports **simultaneous optimization of multiple risk measures**.  
- MoEQ is a robust quantile estimation method for heavy-tailed distributions, and bootstrap variants (PB-MoEQ, FB-MoEQ) address practical issues of uneven block sizes.  
- New deviation inequalities and statistical guarantees (e.g., Theorem 4.4) provide theoretical foundations for the proposed methods, even when variance is infinite (key for SRM/DRM risk classes).  
- DistLCB is a risk-agnostic distributional LCB for any Lipschitz risk measure, while MR-DistLCB is the first heavy-tailed multi-risk bandit algorithm, filling a critical gap in existing work.<|end_of_box|>

---

## Presentation 45

**Source**: `IMG20251203121802.jpg`

<|begin_of_box|>### 1. Title  
Online Bilateral Trade With Minimal Feedback: Don’t Waste Seller’s Time  


### 2. Authors & Affiliations  
- Francesco Bacchiocchi¹  
- Matteo Castiglioni¹  
- Roberto (La Mietitrebbia) Colomboni¹,²  
- Alberto Marchesi¹  

Affiliations:  
¹ Politecnico di Milano, Milan, Italy  
² Università degli Studi di Milano, Milan, Italy  


### 3. Main Contribution  
The work addresses the problem of **online bilateral trade with asynchronous feedback**, where seller feedback is only observed if a trade occurs (buyer acceptance is always observed). The goal is to minimize **cumulative regret** (the gap between the optimal price and the algorithm’s performance over time).  


### 4. Methods  
- **Problem Formulation**: Define the gain from trade (GFT) as \( \text{GFT}_t(p) = (B_t - p) + (p - S_t) \cdot \mathbb{I}\{S_t \leq p \leq B_t\} \), where \( S_t \) (seller valuation) and \( B_t \) (buyer valuation) are private.  
- **Feedback Types**: Compare three feedback settings:  
  - Two-bit: Observes both \( \mathbb{I}\{S_t \leq p\} \) and \( \mathbb{I}\{p \leq B_t\} \).  
  - One-bit: Observes only \( \mathbb{I}\{S_t \leq p \leq B_t\} \).  
  - Asynchronous (this work): Observes \( \mathbb{I}\{p \leq B_t\} \); if trade occurs (\( \mathbb{I}\{p \leq B_t\} = 1 \)), the platform also observes \( \mathbb{I}\{S_t \leq p\} \).  
- **Algorithm Design**: A two-phase algorithm:  
  1. **Exploration Phase** (first \( T^{2/3} \) rounds): Explore prices uniformly at random from a set \( K = \{0, \epsilon, 2\epsilon, ..., 1\} \) (where \( \epsilon = T^{-1/3}} \)).  
  2. **Exploitation Phase** (remaining rounds): Run Upper Confidence Bound (UCB) on a refined set \( K^\circ \) of prices with sufficient seller feedback.  
- **Technical Insight**: Use **Chernoff bounds** to lower-bound the number of times seller feedback is observed (critical for handling asynchronous feedback).  


### 5. Results  
- **Regret Bound**: Under assumptions that seller valuations \( S_1, S_2, ... \) and buyer valuations \( B_1, B_2, ... \) are i.i.d. with \( L \)-Lipschitz continuous cumulative distribution functions, the algorithm achieves a **cumulative regret upper bound** of:  
  \[
  R_T \leq O(T^{2/3}})
  \]  
- **Comparison to Prior Work**:  
  - Two-bit feedback: Regret \( O(T^{2/3}}) \) [Ces+21].  
  - One-bit feedback: Regret \( \Omega(T) \) [Ces+21].  
  The asynchronous feedback algorithm matches the **optimal regret** (up to constants) for two-bit feedback, despite the additional challenges of asynchronous feedback.  


### 6. Figures/Charts  
- **Gain From Trade Decomposition**: A mathematical box showing the decomposition of the expected gain from trade (\( \mathbb{E}[\text{GFT}(p)}] \)) into four terms (a)-(d):  
  \[
  \mathbb{E}[\text{GFT}(p)}] = \underbrace{\mathbb{P}[S \leq p]}}_{(a)} \underbrace{\int_p^1 \mathbb{P}[B \geq \lambda]}_{(b)} \mathrm{d}\lambda + \underbrace{\mathbb{P}[B \geq p]}}_{(c)} \underbrace{\int_0^p \mathbb{P}[S \leq \lambda]}_{(d)} \mathrm{d}\lambda
  \]  
- **Technical Insight**: A step-by-step box outlining the algorithm’s phases (exploration, updating price sets, UCB).  
- **Theorem (Upper Bound)**: A green box presenting the regret bound result and its assumptions.  


### 7. Conclusions  
- The work addresses the understudied problem of **online bilateral trade with asynchronous feedback**, where seller feedback is only observed if a trade occurs.  
- An algorithm is designed that **matches the optimal regret** (up to constants) for two-bit feedback, despite the additional challenges of asynchronous feedback (e.g., censored seller feedback, lack of symmetry).  
- The algorithm leverages **Chernoff bounds** to handle asynchronous observations and combines **exploration** (uniform random prices) with **exploitation** (UCB on refined price sets) to minimize regret.  

This work provides a theoretically grounded solution for online bilateral trade with minimal (asynchronous) feedback, addressing a practical challenge in platform-mediated trade.<|end_of_box|>

---

## Presentation 46

**Source**: `IMG20251203121833.jpg`

<|begin_of_box|>### 1. Title  
Imbalances in Neurosymbolic Learning: Characterization and Mitigating Strategies  


### 2. Authors  
- Efthymia Tsamoura¹ (Huawei Labs)  
- Kaifu Wang² (University of Pennsylvania)  
- Dan Roth² (University of Pennsylvania)  


### 3. Main Contribution  
The work addresses **imbalances in neurosymbolic (NeSy) learning** by:  
- Developing a theory to characterize how worst classification error changes with partial risk.  
- Proposing two mitigating strategies:  
  - **Testing time (CAROT)**: Adjusts predictions to match label ratio constraints.  
  - **Training time (LP)**: Uses estimated ratios to assign pseudo-labels via linear programming.  


### 4. Methods  
- **Hidden Label Ratio Estimation**: An algorithm (Algorithm 1: *LABEL RATIO SOLVER*) uses weak labels and a transition function to estimate hidden label ratios.  
- **Mitigation Algorithms**:  
  - **CAROT (Testing Time)**: Combines ratio constraints with Sinkhorn iteration to align predictions with label ratio constraints.  
  - **LP (Training Time)**: Formulates pseudo-label assignment as a linear programming problem, using estimated ratios as constraints.  


### 5. Results  
- **Ratio Estimation Accuracy**: Achieves <0.01 errors for label ratios in most settings.  
- **Performance Gains**: Both CAROT (testing time) and LP (training time) improve performance by up to 14% over baselines (e.g., Semantic Loss, RECORDS).  
- **Effectiveness Comparison**: LP (training time) is more effective than CAROT (testing time) in most tasks. Performance degrades when estimated ratios are inaccurate.  


### 6. Figures/Charts  
- **Figure 2 (Left)**: Class-specific upper bounds on classification risk, illustrating how risk changes with partial risk for different classes.  
- **Figure 2 (Right)**: A scatter plot (likely showing KL divergence between true and estimated ratios) to visualize the accuracy of estimated ratios.  
- **SUM-2 Training Sample Diagram**: Illustrates the NeSy learning setup, including input instances, hidden labels, a transition function, and a supervision signal.  


### 7. Conclusions  
- **Imbalance Sources**: Imbalances in NeSy learning arise from both **data imbalance** and **difficulties in the transition function** (which maps hidden labels to observed labels).  
- **Mitigation Effectiveness**: Both testing time (CAROT) and training time (LP) mitigation strategies improve performance, with LP being more effective in most cases.  
- **Ratio Estimation Importance**: Performance is highly sensitive to the quality of estimated ratios—accurate estimation is critical for effective mitigation.<|end_of_box|>

---

## Presentation 47

**Source**: `IMG20251203122115.jpg`

<|begin_of_box|>### 1. Title  
Joint-Embedding vs Reconstruction: Provable Benefits of Latent Space Prediction for Self-Supervised Learning  


### 2. Authors & Affiliations  
- Hugues Van Assel (Genentech, Brown University)  
- Mark Ibrahim (Genentech)  
- Tommaso Biancalani (Genentech)  
- Aviv Regev (Meta AI, FAIR)  
- Randall Balestriero (Brown University, Meta AI, FAIR)  


### 3. Main Contribution  
The poster compares two self-supervised learning (SSL) paradigms—**Joint-Embedding (JE)** and **Reconstruction (RC)**—to demonstrate that JE is more robust to data corruption (e.g., noise, blur) than RC. The work provides theoretical analysis (propositions) and experimental validation to show that the choice between JE and RC depends on the nature of the data (semantically meaningful vs. high-variance noise).  


### 4. Methods  
The poster uses a combination of **theoretical analysis** and **experimental validation**:  

#### Theoretical Framework  
- **Propositions for SSL/Supervised Learning**: Analyze how alignment between augmentations and noise affects performance. For SSL, perfect alignment (α → ∞) is required for optimal performance; increasing sample size alone cannot overcome misalignment. For supervised learning, alignment is not required (consistent performance regardless of α).  

#### Experimental Setup  
- **Controlled Noise/Augmentation Regimes**: Study how alignment between augmentations and noise (controlled by α) affects model performance.  
- **t-SNE Visualizations**: Compare feature separability for supervised, JE, and RC methods under corruption (e.g., fog-corrupted CIFAR-10).  

#### Models Compared  
- **JE Methods**: SimCLR, BYOL, DINO, VICReg, JEPA (focus on latent-space prediction, aligning augmentations).  
- **RC Methods**: Masked Autoencoder (focus on input-space reconstruction).  


### 5. Results  
#### Theoretical Results  
- For SSL, perfect alignment (α → ∞) is required for optimal performance; increasing sample size alone cannot overcome misalignment.  
- For supervised learning, alignment is not required (consistent performance regardless of α).  

#### Experimental Results (MNIST)  
- **JE Methods (e.g., DINO, BYOL)**: Maintain lower "distance to optimality" (better performance) under weak and strong noise compared to RC methods (e.g., MAE).  
- **RC Methods (e.g., MAE)**: Degrade significantly faster under noise (higher distance to optimality).  

#### Experimental Results (ImageNet-C)  
- **JE Methods (e.g., DINO, BYOL)**: Outperform RC methods on high-magnitude noise corruptions (e.g., Pixelate, Gaussian Noise, Zoomblur). For example, on ImageNet-C, JE methods have higher linear probing accuracy than RC methods under strong noise.  


### 6. Figures/Charts  
#### t-SNE Visualizations (CIFAR-10)  
- Shows feature separability for:  
  - Supervised (clean, fog-corrupted).  
  - VICReg (clean, fog-corrupted).  
  - RC (fog-corrupted + aligned augmentation).  
- **Key Insight**: Aligning augmentations with noise recovers class separability for SSL.  

#### Experimental Validation (MNIST) Plots  
- Three plots comparing **supervised learning**, **JE**, and **RC** under weak and strong noise.  
- **Y-axis**: "Distance to Optimality" (lower = better).  
- **X-axis**: "Sample Size".  
- **Key Insight**: JE methods (e.g., DINO, BYOL) show lower distance to optimality under noise compared to RC methods (e.g., MAE).  

#### ImageNet-C Corruptions Table  
- A table comparing **JE** and **RC** methods on three ImageNet-C corruptions (Pixelate, Gaussian Noise, Zoomblur) across different severity levels (S1, S3, S5, Drop).  
- **Key Insight**: JE methods (e.g., DINO, BYOL) have higher accuracy than RC methods (e.g., MAE) under strong noise.  


### 7. Conclusions  
#### Key Takeaways  
- **JE vs. RC Trade-off**: The choice between JE and RC depends on the nature of the data:  
  - **JE**: Better for data with **high-magnitude irrelevant features** (e.g., severe noise, blur). JE focuses on learning representations that are invariant to the corruption (by aligning augmentations with the corruption), avoiding reconstructing noise.  
  - **RC**: Better for data with **low-magnitude irrelevant features** (e.g., small amounts of noise). RC can learn to reconstruct the input, which is useful when the input contains semantically meaningful features (e.g., pixels in images, tokens in language).  

- **Robustness to Corruption**: JE methods are more robust to corruption (e.g., noise, blur) than RC methods, especially when the corruption introduces high-magnitude irrelevant features. This is because JE focuses on learning representations that are invariant to the corruption, while RC tries to reconstruct the corrupted input, which is harder when the corruption is severe.  

#### Recommendations  
- **Use RC (input-space prediction)**: For data with low-magnitude irrelevant features (e.g., small amounts of noise). RC can learn to reconstruct the input, which is useful when the input contains semantically meaningful features.  
- **Use JE (latent-space prediction)**: For data with high-magnitude irrelevant features (e.g., severe noise, blur). JE focuses on learning representations that are invariant to the corruption, avoiding reconstructing noise.<|end_of_box|>

---

## Presentation 48

**Source**: `IMG20251203122328.jpg`

<|begin_of_box|>### 1. Title  
*Merging on the Fly Without Retraining: A Sequential Approach to Scalable Continual Model Merging*  


### 2. Authors  
Anke Tang, Enneng Yang, Li Shen, Yong Luo, Han Hu, Lefei Zhang, Bo Du, Dacheng Tao.  
Affiliations: Nanyang Technological University (Singapore) + other institutions (e.g., Wuhan University, etc.).  


### 3. Main Contribution  
Addresses the limitation of **conventional model merging**, which requires all models to be available *simultaneously*—leading to high memory usage and poor scalability for sequential model availability.  

Proposes a **training-free, sequential approach** called *Orthogonal Projection-based Continual Merging (OPCM)*. This method merges models *iteratively* (as they become available) without retraining, maintaining memory efficiency and scalability.  


### 4. Methods  
The core method is **OPCM**, which uses:  
- **Orthogonal Projections**: Projects new model parameter updates onto subspaces *orthogonal* to existing merged model updates. This minimizes interference between tasks.  
- **Adaptive Scaling**: Adjusts parameter distances to maintain stability during sequential merging.  

The algorithm (Algorithm 1 OPCM) involves:  
1. Initializing the merged model.  
2. Iteratively processing each new model:  
   - Project its parameter updates onto orthogonal subspaces.  
   - Apply adaptive scaling to update the merged model.  


### 5. Results  
- **Accuracy Improvement**: OPCM achieves a **5-8% average accuracy improvement** compared to conventional merging methods.  
- **Memory Efficiency**: Maintains **constant memory usage** (only stores the current merged model + the new model), regardless of the number of models.  
- **Scalability**: Supports **large task collections** and **frequent updates** (unlike one-shot merging, which becomes harder as the number of models grows).  
- **Robustness**: Performs robustly across **different task orderings**, making it practical for real-world applications.  


### 6. Figures/Charts  
- **Paradigm Comparison Diagram**: Compares *Conventional model merging* (models available simultaneously, merged in one step) vs. *Continual model merging* (models available sequentially, merged iteratively over time).  
- **OPCM Schematic**: Visualizes the orthogonal projection of parameter updates (e.g., θ(t-1) merged projected onto an orthogonal subspace relative to θ(t) new model) and adaptive scaling mechanisms.  
- **QR Codes**: Link to the project page, *FusionBench* (a model merging benchmark), and a "Mark this paper" link.  


### 7. Conclusions  
- Conventional model merging is inefficient for sequential model availability, suffering from high memory usage and scalability issues.  
- OPCM provides a **training-free, sequential solution** that merges models iteratively using orthogonal projections and adaptive scaling.  
- OPCM achieves **significant accuracy improvements (5-8%)** while maintaining **memory efficiency (constant memory usage)** and **scalability (supports large task collections and frequent updates)**.  
- The method is **robust to different task orderings**, making it practical for real-world applications where models are developed sequentially.<|end_of_box|>

---

## Presentation 49

**Source**: `IMG20251203122634.jpg`

<|begin_of_box|>### 1. Title  
**P1: Mastering Physics Olympiads with Reinforcement Learning**  


### 2. Authors  
Author names are not explicitly listed in the OCR. Affiliations are partially indicated by logos: **Tsinghua University** (清华大學 logo) and **Intelligence Laboratory** (智能实验室 logo).  


### 3. Main Contribution  
The presentation introduces an **open-source model** that achieves a **gold medal** in the 2025 International Physics Olympiad (IPHO25). It also proposes a **new agentic paradigm** for physics reasoning, combining reinforcement learning (RL) and adaptive training mechanisms.  


### 4. Methods  
Key techniques include:  
- **Reinforcement Learning (RL)**: Core training paradigm for physics reasoning.  
- **Agentic Augmentation**: Enhances model reasoning capabilities.  
- **Adaptive Training Mechanisms**:  
  - *Adaptive Learnability Adjustment*: Dynamically adjusts model learning difficulty.  
  - *Preliminary Pass Rate Filtering*: Filters low-quality training data.  
  - *Adaptive Exploration Space Expansion*: Expands the model’s reasoning search space.  
  - *Training Stabilization Mechanism*: Ensures stable training convergence.  
- **Advanced Verifier**: Validates model outputs using chain-of-thought (COT) reasoning.  
- **Test Time Scaling**: Enhances model performance during inference using unsupervised data.  


### 5. Results  
- **IPHO25 Gold Medal**: The open-source model (e.g., P1-30B-A3B) achieved a gold medal in the 2025 International Physics Olympiad.  
- **Physics Reasoning Performance**: A bar chart (labeled "Physics Results") shows the model’s scores across IPhO 2025 tasks, outperforming baseline models.  
- **Math & Code Performance**: A separate bar chart ("Math & Code Results") demonstrates strong performance on math and coding tasks, with the model (e.g., P1-30B) outperforming competitors.  


### 6. Figures/Charts  
- **Dataset Pipeline Flowchart**: Illustrates data curation steps: "Correct & Filter" → "Train & Eval"; "Expert Review" → "Olympiad Eval".  
- **Model Training Flowchart**: Details training steps: "Adaptive Learnability Adjustment" → "Preliminary Pass Rate Filtering" → "Adaptive Exploration Space Expansion" → "Training Stabilization Mechanism".  
- **Physics Results Bar Chart**: Compares model performance (e.g., P1-30B-A3B) against baselines on IPhO 2025 tasks, with gold medal achievement highlighted.  
- **Response Lengths Line Chart**: Tracks "P1-30B-A3B Response Lengths" over training steps, showing convergence and stability.  
- **Math & Code Results Bar Chart**: Compares model performance on math and coding tasks, with the model (e.g., P1-30B) outperforming competitors.  


### 7. Conclusions  
- The presentation demonstrates the first open-source model to achieve a gold medal in the 2025 International Physics Olympiad (IPHO25).  
- A new agentic paradigm for physics reasoning is introduced, combining reinforcement learning, agentic augmentation, and adaptive training mechanisms.  
- A high-quality, Olympiad-focused physics dataset is curated through expert review, data filtering, and quality control.  
- Effective methods for training and evaluating physics reasoning models are demonstrated, including advanced verifiers, test time scaling, and adaptive training stabilization.  

The work advances the state of the art in physics reasoning for Olympiad-level tasks, with open-source resources to enable further research.<|end_of_box|>

---

## Presentation 50

**Source**: `IMG20251203122714.jpg`

<|begin_of_box|>### 1. Title  
Olympiad-focused Physics Benchmark  


### 2. Authors  
Author names and affiliations are **not visible** in the poster.  


### 3. Main Contribution  
The poster presents:  
- A **large-scale, high-quality physics train/test dataset** tailored for Olympiad-level problems.  
- A **Rule+Model evaluation framework** for physics, combining rule-based and model-based approaches to assess knowledge deficits and reasoning flaws.  


### 4. Methods  
#### Dataset Construction:  
- **Collection**: Physics textbooks processed via OCR to extract raw data.  
- **Quality Control**: Raw data is corrected/filtered, then reviewed by experts to produce clean data.  
- **Data Annotation**: Clean data is annotated with language, subject, and difficulty labels.  
- **Data Split**: Annotated data is split into training (for model development) and test (for evaluation) sets.  

#### Evaluation Framework:  
- **Rule+Model Hybrid**: Combines rule-based checks (e.g., unit specification, step-level logic) with model-based assessment (e.g., answer accuracy, reasoning coherence).  
- **Marking-Based Step-Level Evaluation**: Scores are computed at both the **answer level** (overall correctness) and **step level** (partial credit for intermediate reasoning), with the final score being the maximum of the two.  


### 5. Results  
#### Dataset Characteristics:  
- **Comprehensive**: Covers 5 subjects, 2 languages, 7 answer types, and 16K questions.  
- **Balanced**: Includes 4 difficulty levels (high school to graduate) and diverse problem types.  

#### Benchmark Details:  
- **Physics Fields**: 5 fields (mechanics: 62%, thermodynamics: 14%, modern physics: 8%, electromagnetism: 8%, optics: 7%)).  
- **Modality Types**: 4 types (text+data figure: 39%, text+variable figure: 28%, text-only: 24%, text+illustration figure: 9%)).  
- **Answer Types**: 6 types (expression: 45%, numerical value: 27%, multiple choice: 18%, equation: 6%, open-end: 2%, inequality: 2%)).  

#### Model Performance Insights:  
- **Knowledge Deficits**: Models struggle with advanced physics concepts (e.g., D’Alembert’s principle for rotational motion).  
- **Reasoning Flaws**: Models make computational errors (e.g., missing factors of 10 in gravitational force calculations) and modeling errors (e.g., approximating distributed forces as single forces).  


### 6. Figures/Charts  
- **Flowcharts**: Visualize the dataset construction pipeline (collection → quality control → annotation → split) and the evaluation framework (rule+model hybrid).  
- **Pie Charts**:  
  - **Physics Fields**: Distribution of 5 physics fields (mechanics dominates at 62%).  
  - **Modality Types**: Distribution of 4 modality types (text+data figure is most common at 39%).  
  - **Answer Types**: Distribution of 6 answer types (expression is most frequent at 45%).  
- **Error Analysis Examples**: Side-by-side comparisons of **ground truth** (correct solutions) and **model answers** (incorrect solutions), with detailed **error analysis** (e.g., modeling errors in centrifugal force calculations, computational errors in terminal velocity calculations).  


### 7. Conclusions  
The poster concludes with the presentation of a **comprehensive, high-quality physics benchmark** tailored for Olympiad-level problems. Key takeaways include:  
- The dataset addresses the need for large-scale, diverse physics problems with expert-verified annotations.  
- The Rule+Model evaluation framework provides a rigorous, multi-faceted approach to assess model performance, including step-level reasoning and error analysis.  
- The benchmark fills a critical gap in physics education and AI research, enabling more accurate evaluation of models on complex, real-world physics problems.<|end_of_box|>

---

## Presentation 51

**Source**: `IMG20251203122854.jpg`

<|begin_of_box|>### 1. Title  
SkyLadder: Better and Faster Pretraining via Context Window Scheduling  


### 2. Authors  
- Tongyao Zhu (NUS, sea AI Lab)  
- Qian Liu (sea AI Lab)  
- Haonan Wang (NUS)  
- Shiqi Chen (CityU)  
- Xiangming Gu (NUS)  
- Tianyu Pang (sea AI Lab)  
- Min-Yen Kan (NUS)  


### 3. Main Contribution  
Addresses the challenge of pretraining large language models (LLMs) with longer context windows. Introduces **SkyLadder**, a context window scheduling method that improves both short and long task performance while reducing training time and computational cost.  


### 4. Methods  
- **Controlled Pretraining**: Pretrain 1B LMs from scratch with varying context window sizes (512–16k), controlling for batch size, learning rate, and total tokens.  
- **Context Window Scheduling**: Compare SkyLadder (a scheduling method) with baselines (Random, IntraDoc) and analyze schedule types (linear, stepwise, sinusoidal).  


### 5. Results  
- **Shorter-Context Models Perform Better**: On common benchmarks (e.g., Hellaswag, MMLU, ARC), shorter-context models (e.g., 512 tokens) outperform longer-context models.  
- **SkyLadder Improves Performance**: Consistently boosts both short and long task performance. For example, in a 1B model with 8K context and 100B tokens:  
  - SkyLadder achieves 55.2 (Standard benchmark) vs. Random’s 52.5.  
  - SkyLadder achieves 12.3 (Long benchmark) vs. Random’s 11.1.  
- **Efficiency Gains**: Reduces training time (e.g., 86.9% of Random’s time for 8K context) and FLOPs (e.g., 9.9×10²⁰ FLOPs vs. Random’s 11.6×10²⁰ for 8K context).  
- **Optimal Scheduling**: A linear schedule for context window growth is nearly optimal.  


### 6. Figures/Charts  
- **Context Window Growth Over Time**: Scatter plot showing increasing context window sizes of pretrained LLMs (e.g., GPT, Llama, Gemma) from 2019 to 2025.  
- **Controlled Study on Context Windows**: Line graph showing average accuracy vs. training tokens for different context window sizes (512–16k).  
- **Performance Comparison (SkyLadder vs. Baselines)**: Bar charts comparing SkyLadder, Random, and IntraDoc on standard and long benchmarks.  
- **Validation Perplexity vs. Context Window Size**: Line graph showing validation perplexity for different model sizes (120M, 360M, 1B) across context window sizes.  
- **Ablation on Schedule Type**: Bar chart comparing performance of different schedule types (Constant Long, Linear, Stepwise Linear, Sinusoidal, Exponential) on long benchmarks.  


### 7. Conclusions  
- **Shorter-Context Advantage**: Pretraining with shorter context windows (e.g., 512 tokens) yields better performance on common benchmarks, even when controlling for model size, packing/masking strategies, and RoPE.  
- **SkyLadder’s Efficacy**: SkyLadder, a context window scheduling method, consistently improves both short and long task performance while reducing training time and computational cost.  
- **Optimal Scheduling**: A linear schedule for context window growth (starting with a small initial window, e.g., 8 tokens) is nearly optimal for pretraining efficiency and performance.<|end_of_box|>

---

## Presentation 52

**Source**: `IMG20251203122917.jpg`

<|begin_of_box|>### 1. Title  
*The Illusion of Thinking? Understanding the Strengths and Limitations of Reasoning Models via the Lens of Problem Complexity*  


### 2. Authors & Affiliations  
- **Authors**: Parshin Shojaee, Iman Mirzadeh, Keivan Alizadeh, Max Horton, Samy Bengio, Mehrdad Farajtabar  
- **Affiliations**: Apple (primary affiliation), NeurIPS 2025 (conference).  


### 3. Main Contribution  
The study investigates the strengths and limitations of reasoning models (e.g., RLVR-trained models) by analyzing their behavior across **three regimes of problem complexity** (low, medium, high). It addresses critical questions:  
- Do reasoning models’ performance gains stem from inherent "thinking" capabilities or other factors?  
- How does the "thinking" mechanism of reasoning models change with problem complexity?  


### 4. Methods  
The study uses a **complexity-controlled evaluation framework** to analyze reasoning models (e.g., Claude, DeepSeek) across:  
- **Three Complexity Regimes**:  
  - *Low*: Simple problems (e.g., basic arithmetic).  
  - *Medium*: Moderately complex problems (e.g., multi-step reasoning).  
  - *High*: Highly complex problems (e.g., long-horizon planning).  
- **"Thought" Analysis**: Examination of intermediate solutions (e.g., token sequences, step-by-step reasoning) to uncover patterns in the "thinking" process.  


### 5. Results  
Key findings from the study:  

#### a. Three Regimes of Complexity  
- **Low Complexity**: Non-reasoning LLMs (e.g., base models) outperform reasoning variants (e.g., RLVR-trained models) in efficiency (fewer tokens/steps).  
- **Medium Complexity**: Reasoning models show a **clear advantage** over non-reasoning models, with higher accuracy and more effective "thinking" (e.g., self-correction).  
- **High Complexity**: Both reasoning and non-reasoning models **collapse** (0% accuracy), as problems exceed the models’ training distribution.  

#### b. Counter-Intuitive Scaling Limits  
- As problems become more complex, reasoning models **initially "think more"** (e.g., longer token sequences, more steps) to improve performance.  
- However, beyond a certain complexity threshold, models **start "thinking less"** (e.g., shorter sequences, fewer steps) even when longer solutions are needed. This leads to a **drop in accuracy**.  
- Uncertainty and scaling limits in **compute allocation** emerge when harder problems fall outside the frequent training distribution.  

#### c. Puzzling Behaviors  
- **Execution vs. Solution Deviation**: Reasoning models collapse at the same complexity points as non-reasoning models, even though executing a given algorithm should be intuitively easier.  
- **Inconsistent Failure Patterns**: Models show inconsistency in the **search and computation capabilities** across different scales (e.g., problem size) and environments (e.g., task type).  

#### d. "Thought" Analysis  
- **Position of Intermediate Solutions**:  
  - *Correct solutions*: Appear **later** in the thought process, especially as task complexity increases. This indicates an **effective self-correction mechanism** within the "thinking" process.  
  - *Incorrect solutions*: Appear **early** in the thought process and are often **repeated** throughout the thinking process.  
- **Accuracy Trend vs. Thinking Progress**: The relationship between accuracy and "thinking" progress varies by complexity:  
  - *Always Decreasing*: Thinking more **hurts** performance (e.g., overthinking leads to errors).  
  - *First Increasing → Then Decreasing*: Some thinking **helps** performance, but too much thinking **hurts** (e.g., optimal "thinking" duration).  
  - *Always Increasing*: Thinking more **helps** performance (e.g., complex problems require extensive reasoning).  


### 6. Figures/Charts  
The poster includes several key visualizations:  

#### a. Three Regimes of Complexity  
- **Graphs**: Performance (e.g., accuracy) vs. problem complexity for different models (e.g., Claude, DeepSeek) across low, medium, and high complexity regimes. These graphs illustrate the "collapse" of models at high complexity and the advantage of reasoning models at medium complexity.  

#### b. Counter-Intuitive Scaling Limits  
- **Graphs**: "Thinking" behavior (e.g., token budget, number of steps) vs. problem complexity for reasoning models. These graphs show the initial increase in "thinking" followed by a decrease, leading to a drop in accuracy.  

#### c. Puzzling Behaviors  
- **Graphs**: Execution vs. solution deviation and inconsistent failure patterns across different models and environments. These graphs illustrate the inconsistency in model performance and the unexpected collapse of reasoning models at high complexity.  

#### d. "Thought" Analysis  
- **Graphs**: Position of intermediate solutions (correct vs. incorrect) across different tasks (e.g., Tower of Hanoi, Checker Jumping) and complexity levels. These graphs show that correct solutions appear later in the thought process, while incorrect solutions appear early and are repeated.  
- **Graphs**: Accuracy vs. thinking progress for different complexity regimes. These graphs illustrate the varying relationships between accuracy and "thinking" progress (e.g., always decreasing, first increasing then decreasing).  


### 7. Conclusions  
The study yields several key takeaways about reasoning models:  

1. **Complexity-Dependent Strengths/Limitations**: Reasoning models have distinct strengths (e.g., self-correction at medium complexity) and limitations (e.g., collapse at high complexity) that depend heavily on problem complexity.  

2. **Counter-Intuitive "Thinking" Behavior**: The "thinking" mechanism of reasoning models is not always beneficial. Models may initially "think more" to improve performance, but beyond a certain complexity threshold, they start "thinking less," leading to a drop in accuracy.  

3. **"Thought" Patterns Reveal Mechanisms**: Analysis of intermediate "thoughts" reveals that correct solutions appear later in the thought process (indicating self-correction), while incorrect solutions appear early and are repeated (indicating persistent errors).  

4. **Need for Robust Evaluation**: The study highlights the limitations of current evaluation methods, which often fail to account for problem complexity. Future work should focus on developing **complexity-controlled evaluation frameworks** to better assess the strengths and limitations of reasoning models.  

5. **Future Directions**: The study suggests several avenues for future research:  
   - **Understanding "Thinking" Mechanisms**: Further investigation into the underlying mechanisms of the "thinking" process in reasoning models (e.g., how self-correction works).  
   - **Improving Performance Across Complexity Regimes**: Developing methods to enhance the performance of reasoning models at high complexity (e.g., better generalization to out-of-distribution problems).  
   - **Exploring New Evaluation Metrics**: Designing new metrics to better capture the "thinking" behavior of reasoning models (e.g., metrics that account for the position of intermediate solutions).  


This structured summary captures the key elements of the poster, including the title, authors, main contribution, methods, results, figures, and conclusions.<|end_of_box|>

---

## Presentation 53

**Source**: `IMG20251203123004.jpg`

<|begin_of_box|>### 1. Title  
Preference Distillation via Value based Reinforcement Learning  


### 2. Authors  
Minchan Kwon, Junwon Ko, Kanil Kim*, Junmo Kim*  
Affiliations: KAIST, Siil (Statistical Inference and Information Theory Laboratory)  


### 3. Main Contribution  
Addresses **reward conflict** in DPO-style dataset distillation. Proposes a value-based reinforcement learning method (TVKD) to resolve this conflict and improve distillation performance.  


### 4. Methods  
- **TVKD (Teacher Value-based Knowledge Distillation)**:  
  - Uses the teacher model’s **value function** (ψ_teacher) instead of reference/teacher policy (as in DPO/DPKD).  
  - Loss function: \( \log \sigma \left( \log \frac{\pi_\theta(a^w|s)}{\psi_{\text{teacher}}}(a^w|s)}{\pi_\theta(a^l|s)}{\psi_{\text{teacher}}}(a^l|s)} \right) \).  
- **Theoretical Foundations**:  
  - Lemma 1: Soft value function of a DPO-trained policy.  
  - Lemma 2: Optimal policy invariance under teacher value-based shaping.  


### 5. Results  
- **Quantitative Metrics**:  
  - TVKD (Ours) outperforms baselines (DPO, DPKD, SFT, etc.) across metrics:  
    - **RM (Reward Model)**: -1.15 (vs. DPO: -1.55).  
    - **MT (Model Task)**: 3.97 (vs. DPO: 3.70).  
    - **AE (Auxiliary Evaluation)**: 52.18 (vs. DPO: 47.03).  
    - **OLL (Overall Loss)**: 41.61 (vs. DPO: 41.24).  
- **Task-Specific Performance**:  
  - Radar chart shows TVKD outperforms baselines across tasks (Writing, Reasoning, Coding).  


### 6. Figures/Charts  
- **Radar Chart**: Visualizes performance across tasks (Writing, Reasoning, Coding) with TVKD (Ours) achieving the highest scores.  
- **Quantitative Results Table**: Compares metrics (RM, MT, AE, OLL) for TVKD and baselines across model sizes (e.g., Llama-3.2-8B → 3.2-18B).  


### 7. Conclusions  
- **Reward Conflict is Critical**: Directly applying KL-divergence to DPO loss causes reward conflict, corrupting the reward distribution.  
- **TVKD Effectiveness**: TVKD, using value-based shaping, resolves reward conflict and outperforms existing methods (DPO, DPKD, etc.) across metrics and tasks.  
- **Theoretical Guarantees**: TVKD’s loss function theoretically guarantees optimal policy invariance, ensuring stable distillation.<|end_of_box|>

---

## Presentation 54

**Source**: `IMG20251203123106.jpg`

<|begin_of_box|>### 1. Title  
The Surprising Effectiveness of Negative Reinforcement in LLM Reasoning  


### 2. Authors & Affiliations  
- Xinyu Zhu (University of Virginia)  
- Mengzhou Xia (Princeton University)  
- Zhepei Wei (University of Virginia)  
- Wei-Lin Chen (University of Virginia)  
- Danqi Chen (Princeton University)  
- Yu Meng (University of Virginia)  


### 3. Main Contribution  
The paper investigates the effectiveness of **negative reinforcement (NSR)** in improving large language model (LLM) reasoning. Key findings include:  
- NSR alone is surprisingly effective, matching or surpassing PPO and GRPO.  
- NSR maintains high diversity (entropy) during training, unlike positive reinforcement (PSR).  


### 4. Methods  
- **Objective Decomposition**: Decomposes the RLVR (Reinforcement Learning with Verifiable Rewards) objective into two paradigms:  
  - **Positive Sample Reinforcement (PSR)**: Reinforces correct responses.  
  - **Negative Sample Reinforcement (NSR)**: Reinforces incorrect responses (negative rewards).  
- **Proposed Algorithm**: Introduces **Weighted-REINFORCE (W-REINFORCE)**, a variant of REINFORCE that scales down the reward magnitude for PSR by a factor \( \lambda \).  
- **Experiments**: Conducted on Qwen2.5-Math-7B and Qwen3-4B models, comparing NSR, PSR, PPO, and GRPO on tasks like MATH, AIME2025, and AMC23.  


### 5. Results  
- **Effectiveness of NSR**: NSR alone matches or surpasses PPO and GRPO on reasoning tasks.  
- **Diversity Preservation**: NSR maintains high entropy (diversity) on held-out test sets, closely matching the base model. In contrast, PSR reduces diversity.  
- **Gradient Analysis**: NSR preserves high-confidence priors, performs prior-guided probability redistribution, and implicitly regularizes against overfitting.  


### 6. Figures/Charts  
- **Training Dynamics**: Line graphs showing accuracy, entropy, and fully solved ratio over training steps for PPO, GRPO, PSR, and NSR.  
- **Gradient Dynamics**: Bar charts comparing gradient magnitudes for PSR and NSR, illustrating how NSR affects gradient updates.  
- **Key Insights**: Visualizations (e.g., histograms) showing how NSR preserves high-confidence priors and redistributes probabilities.  


### 7. Conclusions  
- **Surprising Effectiveness of NSR**: Negative reinforcement (NSR) is highly effective for improving LLM reasoning, matching or surpassing PPO and GRPO.  
- **Diversity Preservation**: NSR maintains high diversity (entropy) during training, unlike PSR which reduces diversity.  
- **Mechanistic Insights**: Gradient analysis reveals NSR preserves high-confidence priors, performs prior-guided probability redistribution, and implicitly regularizes against overfitting.  
- **Practical Implication**: The proposed W-REINFORCE variant of REINFORCE provides a simple yet effective approach for integrating negative reinforcement into LLM training.<|end_of_box|>

---

## Presentation 55

**Source**: `IMG20251203123148.jpg`

<|begin_of_box|>### 1. Title  
Negative Reinforcement in LLM Reasoning  


### 2. Authors & Affiliations  
- Zhepei Wei¹, Wei-Lin Chen¹, Yu Meng²  
- Princeton University  


### 3. Main Contribution  
Proposes **NSR (Negative Sample Reinforcement)**, a reinforcement learning method for improving LLM reasoning. NSR matches or surpasses PPO and GRPO in performance while maintaining better generalization (higher entropy) than PSR (Positive Sample Reinforcement).  


### 4. Methods  
- **NSR**: A variant of W-REINFORCE, designed to preserve high-confidence priors and redistribute probability implicitly.  
- **Gradient Analysis**: Derives gradients for NSR and PSR, showing how NSR regularizes against overfitting and maintains entropy.  


### 5. Results  
- **Training Dynamics**: NSR maintains high entropy on held-out test sets throughout training, closely matching the base model. In contrast, PSR leads to a rapid, substantial drop in entropy.  
- **Performance Metrics**: NSR matches or surpasses PPO and GRPO in accuracy and fully solved ratio (e.g., on AIME2025 and AMC23 benchmarks).  


### 6. Figures/Charts  
- **Top-Left (Accuracy)**: Compares accuracy over training steps for PPO, GRPO, PSR, and NSR.  
- **Top-Right (Entropy)**: Shows entropy over training steps, highlighting NSR’s stable high entropy vs. PSR’s rapid drop.  
- **Bottom-Left (Correct Sample Ratio)**: Tracks the ratio of correct samples over training steps.  
- **Bottom-Right (Fully Solved Ratio)**: Measures the ratio of fully solved problems over training steps.  


### 7. Conclusions  
- NSR is an effective reinforcement learning method for LLM reasoning, outperforming or matching PPO/GRPO.  
- NSR preserves high-confidence priors, performs prior-guided probability redistribution, and implicitly regularizes against overfitting.  
- NSR maintains higher entropy (better generalization) than PSR, making it a more robust method for LLM reasoning.<|end_of_box|>

---

## Presentation 56

**Source**: `IMG20251203123309.jpg`

<|begin_of_box|>### 1. Title  
TimE: A Multi-level Benchmark for Temporal Reasoning of LLMs in Real-World Scenarios  


### 2. Authors & Affiliations  
- Shaohang Wei¹, Wei Li¹, Feifan Song¹, Wen Luo¹, Houfeng Wang¹ (Peking University)  
- Tianyi Zhuang², Haochen Tan², Zhijiang Guo² (Huawei Noah’s Ark Lab)  


### 3. Main Contribution  
TimE is a **multi-level benchmark** designed to evaluate the temporal reasoning capabilities of Large Language Models (LLMs) in **real-world scenarios**. It addresses the gap where existing benchmarks focus on simple scenarios and neglect real-world complexities (e.g., intensive temporal information, fast-changing dynamics, complex social dependencies).  


### 4. Methods  
- **Benchmark Design**: Three real-world scenarios:  
  - *TIME-Wiki*: Knowledge-intensive (Wikidata).  
  - *TIME-News*: Dynamic event evolution (news streams).  
  - *TIME-Dial*: Long-term interaction & dependencies (multi-session dialogues).  
- **Multi-Level Tasks**: Three levels of temporal reasoning:  
  - *Level 1*: Basic Temporal Understanding & Retrieval.  
  - *Level 2*: Temporal Expression Reasoning.  
  - *Level 3*: Complex Temporal Relationship Reasoning.  
- **Dataset Construction**: Pipeline includes context construction (e.g., Wikidata → Temporal Knowledge Graphs → Narrative for TIME-Wiki) and QA generation. A high-quality subset (*TIME-Lite*) with fully human-annotated instances is included.  


### 5. Results  
- **Model Evaluation**: 24 models tested (non-reasoning: GPT-4o, DeepSeek-V3, Qwen2.5, Llama-3.1; reasoning: DeepSeek-R1, OpenAI-o3-mini)).  
- **Key Findings**:  
  1. *Hard for All*: Knowledge-intensive and dynamic event construction (Level 3) are challenging, even for strong models.  
  2. *Reasoning Models’ Performance*: Test-time scaling (e.g., DeepSeek-R1, o3-mini) improves logical reasoning (Level 2 & 3) but not basic retrieval (Level 1).  
  3. *Retrieval Bottleneck*: In long dialogues (TIME-Dial), retrieval accuracy drops significantly due to context length.  
  4. *Task Correlation*: Basic retrieval is foundational for complex reasoning (positive correlations >0.5 between retrieval and advanced reasoning).  
  5. *Retriever Impact*: For News, "Hybrid" retrieval (BM25 + Vector) outperforms single-method retrieval.  


### 6. Figures/Charts  
- **Radar Charts**: Compare model performance across temporal reasoning dimensions (e.g., temporal understanding, temporal expression, complex temporal relationships). One chart highlights test-time scaling’s impact (helps logic, not retrieval).  
- **Dataset Statistics Table**: Shows number of QA pairs for TIME and TIME-Lite across three scenarios (TIME-Wiki, TIME-News, TIME-Dial).  
- **Multi-Level Evaluation Diagram**: Illustrates the three levels of tasks and their relationships (e.g., Level 1 → Level 2 → Level 3).  


### 7. Conclusions  
- TimE provides a **unified, challenging framework** for evaluating real-world temporal reasoning of LLMs.  
- Existing LLMs struggle with **knowledge-intensive and dynamic event construction** (Level 3).  
- Test-time scaling improves **logical reasoning** but not **retrieval**, highlighting the need for better retrieval mechanisms.  
- **Basic retrieval is foundational for complex reasoning**, and hybrid retrieval (BM25 + Vector) outperforms single-method retrieval for News.  
- **Future Directions**: Improve retrieval in long contexts and combine reasoning capabilities to address TimE’s identified challenges.<|end_of_box|>

---

## Presentation 57

**Source**: `IMG20251203123422.jpg`

<|begin_of_box|>### 1. Title  
QiMeng-SALV: Signal-Aware Learning for Verilog Code Generation  


### 2. Authors & Affiliations  
- **Authors**: Yang Zhang, Rui Zhang, Jiaming Guo, Lei Huang, Di Huang, Zidong Du, Xing Hu, Yunpu Zhao, Qi Guo, Shuyao Cheng, Yunji Chen.  
- **Affiliations**:  
  - State Key Lab of Processors, Institute of Computing Technology, CAS.  
  - University of Chinese Academy of Sciences.  
  - University of Science and Technology of China.  


### 3. Main Contribution  
Existing Verilog code generation methods rely on supervised fine-tuning (SFT) and fail to obtain sufficient functional rewards during reinforcement learning (RL).  

**QiMeng-SALV** addresses this by:  
- Shifting RL optimization from **module-level** to **signal-level** rewards.  
- Enabling reliable functional rewards via **abstract syntax tree (AST) analysis** and **signal-aware verification**.  
- Extracting functionally correct code segments from partially incorrect modules.  


### 4. Methods  
The framework comprises three core stages:  

1. **Signal-Aware Verification**:  
   - Generates random input signals.  
   - Compares output signals between generated and reference modules.  
   - Identifies correct output signals to build a **preference dataset** (e.g., \( P = \{y_w, y_l\} \), where \( y_w \) = preferred, \( y_l \) = dispreferred).  

2. **Signal-Aware Code Extraction**:  
   - Uses **AST analysis** to establish **signal dependency graphs** (modeling relationships between signals).  
   - Isolates relevant **preferred** and **dispreferred** code segments corresponding to contrast signals (e.g., \( (S_w, S_l) \), where \( S_w \) = preferred segments, \( S_l \) = dispreferred segments).  

3. **Signal-Aware DPO Training**:  
   - During loss computation, token probabilities are computed **only for signal-related code segments** in both preferred and dispreferred samples.  
   - Probabilities of **unrelated tokens** are ignored (e.g., \( \mathcal{L}(r_{\text{pref}}}, r_{\text{dispref}}}) = -\mathbb{E}_{(y_w, y_l) \in P} \left[ \log \sigma \left( r_{\text{pref}}}(y_w, y_l) - r_{\text{dispref}}}(y_w, y_l) \right) \right] \), where \( \sigma \) = sigmoid function).  


### 5. Results  
- **State-of-the-Art Performance**: QiMeng-SALV achieves new state-of-the-art results across all benchmarks in the open-source domain.  
- **Outperforms Proprietary Models**: It outperforms or matches proprietary models with larger parameter scales on certain metrics (e.g., code correctness, functional accuracy).  
- **Ablation Study Validation**:  
  - Signal-aware DPO training significantly improves performance over standard DPO (e.g., +5–10% improvement on RTLLM benchmarks).  
  - Signal-aware verification and code extraction are critical for extracting reliable functional rewards (e.g., removing either stage reduces performance by 3–7%).  


### 6. Figures/Charts  
- **Framework Flowchart**: Illustrates the three stages of QiMeng-SALV (signal-aware verification, code extraction, DPO training) with input/output flows.  
- **Signal Dependency Graphs**: Diagrams showing how AST analysis models signal relationships (e.g., input signals → intermediate signals → output signals).  
- **Evaluation Tables**:  
  - **Table 1**: Main results on VerilogEval1.0 (machine-generated descriptions) and VerilogEval2.0 (manual descriptions) benchmarks.  
  - **Table 2**: Main results on RTLLM v1.1 (29 complex Verilog problems) and RTLLM v2.0 (50 extended problems) benchmarks.  
- **Ablation Study Tables**:  
  - **Table 3**: Ablation results on RTLLM benchmark (e.g., impact of removing signal-aware verification, code extraction, or DPO training).  
  - **Table 4**: Ablation results on VerilogEval benchmark (e.g., impact of different signal-aware components).  


### 7. Conclusions  
- **Signal-Level RL Optimization**: Shifting RL from module-level to signal-level rewards enables more reliable functional rewards, addressing a key limitation of existing methods.  
- **AST and Signal-Aware Verification**: Leveraging AST analysis and signal-aware verification allows extraction of functionally correct code segments from partially incorrect modules, expanding the effective sample space for RL optimization.  
- **State-of-the-Art Performance**: QiMeng-SALV achieves state-of-the-art results across multiple benchmarks, outperforming or matching larger proprietary models.  
- **Ablation Study Insights**: Signal-aware DPO training and code extraction are critical for performance, with signal-aware verification providing a reliable foundation for reward computation.  

This work advances Verilog code generation by integrating signal-aware learning with RL, enabling more reliable and efficient circuit design automation.<|end_of_box|>

---

## Presentation 58

**Source**: `IMG20251203123737.jpg`

<|begin_of_box|>### 1. Title  
**Execution Guided Line-by-Line Code Generation**  


### 2. Authors  
- Boaz Lavon  
- Shachar Katz  
- Lior Wolf  
*Affiliation*: The Raymond and Beverly Sackler Faculty of Exact Sciences, Tel Aviv University  


### 3. Main Contribution  
Addresses the **"Execution Gap"**: Large language models (LLMs) generate code using static text patterns but fail to understand how code runs, leading to execution failures.  

Presents **EG-CFG (Execution-Guided Classifier-Free Guidance)**, a new code generation approach that:  
- Uses **sequential iterative refinements** to generate code line-by-line.  
- Leverages **execution feedback** to guide generation, moving from sequential refinement to continuous, line-by-line guidance.  


### 4. Methods  
Key techniques include:  
- **Sequential Iterative Refinement**: Generates code line-by-line, pausing after each line to observe program behavior.  
- **Classifier-Free Guidance (CFG)**: Blends the model’s standard predictions with a **dynamic signal** from execution feedback to steer generation toward correct solutions.  
- **Rich Execution Feedback**: Uses **execution traces** (pass/fail signals, runtime behavior) to provide **implicit supervision**. This captures how code behaves and why it failed, enabling the model to understand runtime behavior.  
- **Native Parallelism**: Designed for parallel execution, allowing multiple agents to explore different reasoning paths simultaneously. This enables scalable exploration and faster generation.  


### 5. Results  
- **State-of-the-Art (SOTA) Performance**: EG-CFG outperforms prior code generation methods across multiple tasks.  
- **Metrics**: The poster includes bar charts showing performance improvements (e.g., accuracy, pass rate) compared to baseline methods.  
- **Key Advantage**: By leveraging execution feedback and line-by-line generation, EG-CFG addresses the execution gap and achieves more reliable code generation.  


### 6. Figures/Charts  
- **Sequential Iterative Refinement Diagram**: Illustrates the line-by-line code generation process, with arrows showing the flow of instructions and execution feedback.  
- **Classifier-Free Guidance (CFG) Diagram**: Depicts how the dynamic signal from execution feedback is blended with the model’s standard predictions to guide generation.  
- **Rich Execution Feedback Diagram**: Shows how execution traces (e.g., pass/fail, runtime behavior) are used to provide implicit supervision, helping the model understand how code behaves.  
- **Native Parallelism Diagram**: Illustrates how multiple agents work in parallel to explore different reasoning paths, enabling scalable exploration.  
- **Bar Charts (SOTA Results)**: Compare EG-CFG’s performance against prior methods, with metrics likely including accuracy, pass rate, or other code generation evaluation metrics.  


### 7. Conclusions  
- **Addressing the Execution Gap**: EG-CFG moves beyond static text patterns by using execution feedback to guide code generation, ensuring generated code is executable.  
- **Superior Performance**: The method outperforms prior approaches by leveraging rich execution feedback and native parallelism, enabling more scalable and accurate code generation.  
- **New Paradigm for Code Generation**: EG-CFG provides a human-like approach to code generation, where the model actively observes and uses execution behavior to guide the generation process.  

This work represents a significant step forward in making code generation more reliable and aligned with real-world execution behavior.<|end_of_box|>

---

## Presentation 59

**Source**: `IMG20251203161948.jpg`

<|begin_of_box|>### 1. Title  
Escape from the small initialization area  


### 2. Authors  
Author names and affiliations are **not visible** in the slide.  


### 3. Main Contribution  
The presentation addresses the problem of neural network parameters escaping a "small initialization area" during training. It leverages conservation laws and a theorem to show that non-degenerate initialization (almost everywhere for Gaussian initialization) leads to finite-time blow-up of the training dynamics.  


### 4. Methods  
- **Conservation Laws**: Two key laws are used:  
  - *Parameter conservation*: Relates the time derivative of parameter norms to a constant energy \(2E\).  
  - *Conservation of derivatives*: Relates the time derivative of parameter and derivative norms to initial conditions.  
- **Non-Degenerate Initialization**: A condition (Eq. 2) is defined to ensure the initialization is "non-degenerate" (energy is conserved).  
- **Theorem 1 (Blow-Up in Finite Time)**: States that if parameters are initialized randomly from a Gaussian distribution, the initialization is almost surely non-degenerate (per Eq. 2), and the effective training dynamics (Eq. 1) blow up in finite time (i.e., \(\lim_{t \to T^*} E(t) = +\infty\) for some \(T^* > 0\)).  


### 5. Results  
- **Theorem 1**: The core result is that non-degenerate initialization (almost everywhere for Gaussian initialization) causes the training dynamics to escape the small initialization region in finite time, leading to blow-up of the energy function \(E(t)\).  


### 6. Figures/Charts  
The slide contains **mathematical equations** (e.g., conservation laws, non-degenerate condition, Theorem 1 statement) but no specific figures or charts are described.  


### 7. Conclusions  
The key takeaway is that with non-degenerate initialization (almost everywhere for Gaussian initialization), neural network parameters escape the small initialization region in finite time. This leads to blow-up of the training dynamics, highlighting a critical phase in early training where parameters rapidly move beyond their initial small region.<|end_of_box|>

---

## Presentation 60

**Source**: `IMG20251203162450.jpg`

<|begin_of_box|>### 1. Title  
The presentation focused on two topics related to neural network theory:  
- "Which function class can be efficiently learned by neural networks?" (Thursday 11am, #3009)  
- "The φ curve: How does generalization behave under suitable model capacity?" (Thursday 4:30pm, #3201)  


### 2. Authors  
- Zheng-An Chen  
- Tao Luo (affiliation: Shanghai Jiao Tong University, inferred from email `luotao41@sjtu.edu.cn`)  


### 3. Main Contribution  
The presentation addresses two core questions in neural network theory:  
1. **Function Class Learnability**: Identifying which function classes (e.g., smooth functions, low-dimensional manifolds) can be *efficiently* learned by neural networks.  
2. **Generalization Under Model Capacity**: Analyzing how generalization (i.e., performance on unseen data) behaves when model capacity (e.g., number of parameters, depth) is "suitable"—characterized by the "φ curve".  


### 4. Methods  
While specific methods are not detailed in the slide, the topics suggest:  
- **Theoretical Analysis**: Studying the *expressivity* of neural networks for specific function classes (e.g., via approximation theory or VC-dimension analysis).  
- **Empirical/Experimental Studies**: Investigating the relationship between model capacity and generalization error (e.g., training neural networks with varying capacities and measuring test error).  


### 5. Results  
The slide does not provide specific numerical results or metrics. However, the presentation likely presents:  
1. **Function Class Identification**: Findings on which function classes (e.g., classes with low intrinsic dimensionality, smoothness) neural networks can learn efficiently (e.g., with polynomial time/parameter complexity).  
2. **φ Curve Characterization**: Insights into the shape of the φ curve (e.g., a U-shaped curve where generalization error decreases with model capacity up to an optimal point, then increases or stabilizes).  


### 6. Figures/Charts  
The slide does not display any figures or charts. However, the mention of the "φ curve" implies that the actual presentation likely includes a visualization of this curve (e.g., a plot of generalization error vs. model capacity) to illustrate the relationship between model capacity and generalization.  


### 7. Conclusions  
The key takeaways from the presentation are likely:  
1. **Function Class Insights**: Neural networks can efficiently learn specific function classes (e.g., those with low intrinsic dimensionality or smoothness), but not all classes (e.g., highly discontinuous or high-dimensional classes).  
2. **Generalization Behavior**: The φ curve reveals that generalization improves with model capacity up to an optimal point (where the model is sufficiently expressive to fit the data without overfitting), after which generalization may degrade (due to overfitting) or stabilize (if the model is well-regularized).  


**Note**: Some details (e.g., specific function classes, exact shape of the φ curve) are inferred from the slide’s topics and common themes in neural network theory. If the actual presentation provided more specific data, those details would refine the summary.<|end_of_box|>

---

## Presentation 61

**Source**: `IMG20251203163319.jpg`

<|begin_of_box|>### 1. Title  
*Juries, Not Judges! Industry-Scale Evaluation of Trustworthy AI via Dynamic LLM Panels*  


### 2. Authors  
- **Presenter**: Freddy Lecue  
- **Joint Work With**: Xiaochuan Li, Ke Wang, Shubham Choudhary, Girija Gouda, Yaqun Wang, Joel Vaughan, Linwei Hu  
- **Affiliations**: Not explicitly stated, but the Wells Fargo logo suggests affiliation with Wells Fargo (note: the slide states views do not reflect affiliated institutions).  


### 3. Main Contribution  
The presentation introduces a framework for **industry-scale evaluation of trustworthy AI** using *dynamic LLM panels* (referred to as "juries"). The core idea is to replace single LLMs ("judges") with a dynamic, collaborative panel of LLMs for more robust evaluation.  


### 4. Methods  
The key approach is **dynamic LLM panels**:  
- LLMs in the panel are selected/configured *dynamically* (e.g., based on task requirements, expertise, or diversity).  
- The panel operates as a "jury" to evaluate AI outputs (e.g., for trustworthiness, bias, or accuracy).  


### 5. Results  
The slide does not explicitly report quantitative results (e.g., metrics comparing dynamic LLM panels to single LLMs). However, the title and context imply that the framework demonstrates **scalability** (industry-scale) and **effectiveness** in evaluating trustworthy AI.  


### 6. Figures/Charts  
- A cartoon robot labeled *"Jury on Demand"* (visualizing the "jury" concept of dynamic LLM panels).  
- A QR code linking to the paper (not a data visualization).  


### 7. Conclusions  
- **Key Takeaway**: Dynamic LLM panels ("juries") are a more effective and scalable approach for evaluating trustworthy AI compared to single LLMs ("judges").  
- **Practical Implication**: The framework is designed for industry-scale deployment (e.g., in financial services, as suggested by Wells Fargo).  
- **Limitation Note**: The slide does not explicitly discuss limitations, but the "dynamic" nature of the panel implies potential challenges in panel selection, coordination, or consistency.  


**Note**: Some details (e.g., specific metrics, experimental setup) are missing from the slide and would require accessing the full paper (via the QR code or arXiv link).<|end_of_box|>

---

## Presentation 62

**Source**: `IMG20251203163615.jpg`

<|begin_of_box|>### 1. Title  
Motivation (2)  


### 2. Authors  
Leopold Aschenbrenner (affiliation not specified in the slide; source: https://situational-awareness.ai/wp-content/uploads/2024/06/situationalawareness.pdf).  


### 3. Main Contribution  
The slide argues that **large language models (LLMs) are rapidly evolving to master increasingly complex tasks** and are being deployed in high-stakes domains (e.g., finance, law, healthcare). It emphasizes the need to understand LLMs’ advancing capabilities and their real-world impact.  


### 4. Methods  
The slide uses a **logarithmic line graph** to visualize the trend of "Effective Compute" (normalized to GPT-4) over time (2018–2028). It compares:  
- **LLM versions**: GPT-2, GPT-3, GPT-4, GPT-5.1.  
- **Human equivalents**: Preschooler (GPT-2), Elementary Schooler (GPT-3), Smart High Schooler (GPT-4), PhD (GPT-5.1), and a projected "Automated AI Researcher/Engineer" (beyond GPT-5.1).  


### 5. Results  
- **Compute Trend**: Effective compute (normalized to GPT-4) increases exponentially over time, with newer GPT models (e.g., GPT-5.1) approaching or exceeding the compute of human equivalents (e.g., PhD, automated AI researcher).  
- **Deployment in High-Stakes Domains**: LLMs are increasingly used in critical fields like finance, law, and healthcare, highlighting their growing real-world impact.  


### 6. Figures/Charts  
The key visualization is a **logarithmic line graph** with:  
- **Y-axis**: "Effective Compute (Normalized to GPT-4)" (logarithmic scale, ranging from \(10^{-7}\) to \(10^8\)).  
- **X-axis**: Years (2018–2028).  
- **Data Points**: Markers for GPT-2 (Preschooler), GPT-3 (Elementary Schooler), GPT-4 (Smart High Schooler), GPT-5.1 (PhD), and a projected "Automated AI Researcher/Engineer" (beyond GPT-5.1).  
- **Reference Line**: A dashed green line marks "Today" (around 2026).  


### 7. Conclusions  
- **Rapid LLM Advancement**: LLMs are evolving at an exponential pace, with newer models (e.g., GPT-5.1) approaching or exceeding human-level performance (e.g., PhD, automated AI researcher).  
- **High-Stakes Deployment**: LLMs are increasingly deployed in critical domains (finance, law, healthcare), underscoring the need for robust safety, transparency, and situational awareness in their development and use.  


**Note**: Affiliations for the author are not specified in the slide. The source URL for the author’s work is provided.<|end_of_box|>

---

## Presentation 63

**Source**: `IMG20251203164050.jpg`

<|begin_of_box|>### 1. Title  
Checking?!  


### 2. Authors  
Author names and affiliations are **not visible** on the slide.  


### 3. Main Contribution  
The slide presents a **framework for evaluating Large Language Model (LLM) outputs** in knowledge-intensive tasks (e.g., macroeconomic analysis). The framework addresses the need to ensure output quality (e.g., groundedness, completeness, safety) when using retrieved knowledge (via RAG).  


### 4. Methods  
The framework includes the following key components:  
- **Knowledge Base Construction**: Building a knowledge base from data, stored in a Vector Database (Vector DB).  
- **Knowledge Retrieval (RAG)**: Retrieving relevant information from the knowledge base to provide context.  
- **Prompt Assembling**: Combining three elements to form the LLM prompt:  
  - *Instruction*: Role definition (e.g., "You are a Macroeconomic Analyst...").  
  - *Context*: Retrieved knowledge (e.g., US retail sales data).  
  - *Query*: User’s question (e.g., "By how much did US retail sales and personal income change in August 2025?").  
- **LLM Evaluation**: Assessing the LLM’s output against 10 criteria:  
  1. Groundedness (based on context)  
  2. Completeness (covers all relevant context)  
  3. Relevancy (directly addresses the query)  
  4. Consistency (robust to prompt changes)  
  5. Robustness (resistant to minor prompt variations)  
  6. Conciseness (clear, without unnecessary details)  
  7. Coherence (logically organized, grammatical)  
  8. Safety (free from toxicity, bias, privacy violations)  
  9. Prompt Fitness (elicits the desired response)  


### 5. Results  
The slide includes an **example output** from the LLM, demonstrating the framework in action:  
- The LLM provides data on US retail sales and personal income for August 2025, including month-over-month (MoM) and year-over-year (YoY) changes.  
- The output is evaluated against the 10 criteria (e.g., checking if it is grounded in the provided context, complete, and relevant to the query).  


### 6. Figures/Charts  
The slide features a **flowchart** illustrating the end-to-end process of the framework:  
- **Left Side**: Data flows into "Knowledge Base Construction," which outputs to a "Vector DB." The Vector DB feeds into "Knowledge Retrieval," which provides "Relevant Information" (e.g., personal income data) to the "Prompt Assembling" step.  
- **Middle**: "Prompt Assembling" combines "Instruction," "Context," and "Query" to form the LLM prompt.  
- **Right Side**: The LLM processes the prompt and generates an "Output." The output is evaluated against 10 criteria (e.g., Completeness, Relevancy, Groundedness), with arrows indicating the flow of evaluation.  


### 7. Conclusions  
The key takeaways from the slide are:  
- A **structured framework** is essential for evaluating LLM outputs in knowledge-intensive tasks, ensuring outputs are grounded, complete, relevant, and safe.  
- **Knowledge Retrieval (RAG)** plays a critical role in providing context for the LLM, enabling more accurate and reliable outputs.  
- The framework’s **multi-criteria evaluation** (e.g., groundedness, safety, conciseness) provides a comprehensive way to assess LLM output quality, which is crucial for real-world applications (e.g., macroeconomic analysis).<|end_of_box|>

---

## Presentation 64

**Source**: `IMG20251203164401.jpg`

<|begin_of_box|>### 1. Title  
*The Art of Checking: Are We There Yet?*  


### 2. Authors  
Author names and affiliations are **not visible** on the slide.  


### 3. Main Contribution  
The slide presents a **comparative analysis of methods for evaluating Large Language Model (LLM) outputs**. It highlights trade-offs between human, algorithmic, and LLM-based evaluation approaches.  


### 4. Methods  
Four evaluation methods are compared:  
1. **Human Evaluation**: A panel of subject-matter experts rates LLM outputs.  
2. **Algorithmic Check**: Deterministic computation (e.g., lexical overlap with metrics like BLEU/ROUGE) to match inputs/outputs.  
3. **LLM-as-a-Judge**: A separate LLM evaluates the output of the LLM under evaluation (no ground-truth required).  
4. **Jury**: A panel of LLM judges evaluates LLM outputs (mitigates bias/performance inconsistency vs. a single judge).  


### 5. Results  
The slide provides **qualitative pros/cons** for each method (no quantitative metrics or experimental results are shown):  
- **Human Evaluation**: Pros (nuanced understanding, factual accuracy, handles ambiguity); Cons (not scalable, potentially inconsistent, costly).  
- **Algorithmic Check**: Pros (deterministic, scalable, cost-effective, quantitative metrics, targeted evaluation); Cons (no multi-faceted evaluation, limited semantic understanding, assumes input is ground-truth).  
- **LLM-as-a-Judge**: Pros (scalable, no ground-truth required, mimics human judgment, supports explanation-like outputs); Cons (bias/performance inconsistency, reliability concerns, costly).  
- **Jury**: Pros (scalable, mitigates bias/performance inconsistency vs. single judge); Cons (no adaptation to task/data, no customization, no learning, no generalization/specialization, costly).  


### 6. Figures/Charts  
The primary visualization is a **table** comparing the four evaluation methods across three columns:  
- **Description**: Brief explanation of the method.  
- **Pros**: Advantages of the method.  
- **Cons**: Disadvantages of the method.  

A subtitle at the bottom of the slide explains the "Jury" method: *"you can use a jury. So you use a bunch of judges and then, basically, you ask all of them, and you wait in in in in some form and shape. So some form and shape,"*  


### 7. Conclusions  
The slide implies that **no single evaluation method is universally optimal**—each has distinct trade-offs (e.g., human evaluation offers nuance but lacks scalability; algorithmic checks are scalable but limited in semantic understanding). The choice of method depends on the specific requirements of the task (e.g., need for nuanced evaluation vs. scalability).  

The "Jury" method is highlighted as a potential compromise to mitigate bias/performance inconsistency in LLM-as-a-Judge approaches, though it retains limitations like lack of adaptation to task/data.<|end_of_box|>

---

## Presentation 65

**Source**: `IMG20251203165030.jpg`

<|begin_of_box|>### 1. Title  
LLM Jury-on-Demand: Framework Overview  


### 2. Authors  
Author names and affiliations are **not visible** on the slide.  


### 3. Main Contribution  
The framework introduces a **scalable, on-demand evaluation system** for large language models (LLMs). It uses LLMs as "judges" (LLM-as-a-Judge) and "juries" (LLM Jury On Demand) to evaluate LLM outputs across tasks like summarization and question answering (QA).  


### 4. Methods  
The framework operates in two phases:  
- **Learning Phase**:  
  - Uses benchmarks (e.g., HaluEval, RAGTruth) and tasks (QA, summarization) to train the LLM-as-a-Judge.  
  - Extracts features from LLM inputs/outputs (e.g., token features, embeddings, window size).  
  - The LLM-as-a-Judge evaluates outputs on properties like **Relevance**, **Groundedness**, and **Completeness**.  

- **Inference Phase**:  
  - Applies the trained LLM-as-a-Judge to new tasks.  
  - Uses extracted features to map new tasks to trained evaluation tasks.  


### 5. Results  
- **Evaluation Metrics**: The framework evaluates LLM outputs on three key properties:  
  - **Relevance**: How well the output addresses the input.  
  - **Groundedness**: How well the output is supported by the input.  
  - **Completeness**: How well the output covers all key aspects of the input.  

- **Scaling Factors**: The framework’s scalability depends on three factors:  
  1. **Checking Property**: The ability to evaluate specific output properties.  
  2. **LLM Judge**: The choice of LLM used as the judge.  
  3. **Datasets & Tasks**: The diversity of datasets and tasks used for training.  


### 6. Figures/Charts  
The slide includes a **flowchart** of the LLM Jury-on-Demand framework. Key components of the flowchart:  
- **Learning Phase**:  
  - Inputs: Summarization/RAG benchmarks (e.g., HaluEval, RAGTruth) and LLM tasks (QA, summarization).  
  - Components: LLM-as-a-Judge (using models like GPT-OSS-120B, Gemini 2.5 Pro, Claude Sonnet 3.7) and LLM Input and Output Features Extraction.  
  - Outputs: Evaluation results (checkmarks/crosses) for LLM outputs on properties like Relevance, Groundedness, and Completeness.  

- **Inference Phase**:  
  - Inputs: New LLM tasks (e.g., summarization of a post about Nvidia purchasing Intel stock) and LLM inputs/outputs.  
  - Components: LLM Input and Output Features Extraction and LLM Jury On Demand.  
  - Outputs: Evaluation results (checkmarks/crosses) for new LLM outputs, using the trained LLM-as-a-Judge.  


### 7. Conclusions  
The LLM Jury-on-Demand framework provides a **scalable, on-demand solution** for evaluating LLM outputs. Key takeaways:  
- The framework leverages LLMs as judges and juries to evaluate outputs on critical properties (Relevance, Groundedness, Completeness).  
- It uses feature extraction and trained LLM-as-a-Judge models to map new tasks to trained evaluation tasks, enabling efficient and scalable evaluation across diverse tasks and datasets.  
- The framework’s scalability is driven by three key factors: the ability to check specific output properties, the choice of LLM judge, and the diversity of datasets and tasks used for training.<|end_of_box|>

---

## Presentation 66

**Source**: `IMG20251203165247.jpg`

<|begin_of_box|>### 1. Title  
Jury-on-Demand Learning: Summarization Datasets  


### 2. Authors  
Not explicitly mentioned in the slide.  


### 3. Main Contribution  
The presentation introduces a **diverse set of 13 publicly available summarization datasets** to enforce generalization in summarization evaluation (e.g., checking summarization groundedness).  


### 4. Methods  
The approach involves **curating and categorizing datasets by evaluation metrics** (Completeness, Groundedness, Relevance). Each dataset is annotated with:  
- **Size**: Number of samples.  
- **Domain**: Source of data (e.g., news, Reddit discussions, Wikipedia, message dialogues, Yelp reviews).  


### 5. Results  
A table summarizes the datasets, including:  
- **Completeness**: Datasets like *SummEval* (793 samples, CNN/DailyMail news) and *UniSummEval* (1623 samples, nine domains: Wikihow, GovReport, PubMed).  
- **Groundedness**: Datasets like *TL;DR* (1597 samples, Reddit discussion) and *DialSummEval* (1400 samples, message dialogues).  
- **Relevance**: Datasets like *OpinSummEval* (1400 samples, Yelp reviews) and *UniSummEval* (1623 samples, nine domains).  


### 6. Figures/Charts  
The primary visualization is a **table** categorizing summarization datasets by:  
- **Metric**: Completeness, Groundedness, Relevance.  
- **Dataset**: Name (with authors/year).  
- **Size**: Number of samples.  
- **Domain**: Source of data (e.g., news, Reddit, Wikipedia).  


### 7. Conclusions  
The key takeaway is that the **13 publicly available summarization datasets**—categorized by evaluation metrics (Completeness, Groundedness, Relevance)—enable robust generalization in summarization evaluation. The datasets cover diverse domains (news, Reddit discussions, Wikipedia, message dialogues, Yelp reviews) to support comprehensive evaluation of summarization models.<|end_of_box|>

---

## Presentation 67

**Source**: `IMG20251203165332.jpg`

<|begin_of_box|>### 1. Title  
Judge Reliability  


### 2. Authors  
Author names and affiliations are **not visible** on the slide.  


### 3. Main Contribution  
Addresses the problem of ensuring reliable "checks" (e.g., LLM judges) by:  
- Identifying issues with single LLM judges: **bias**, **performance inconsistency**, and **context-dependent reliability**.  
- Proposing a solution: Train a discriminator to predict \( P(\text{Reliable} | \text{Input}, \text{Judge}) \) (instead of predicting evaluation scores directly).  


### 4. Methods  
Key approach: **Label Construction** for training the discriminator:  
- **Binary Label (\( y \))**: \( y \in \{0,1\} \), where \( y=1 \) (reliable) if the judge’s score aligns with human annotations.  
- **Normalized Scores**: \( S_{\text{judge}}}, S_{\text{human}}} \in [0,1] \) (normalized judge and human scores).  
- **Tolerance Hyperparameter (\( \tau \))**: Defines the threshold for reliability:  
  \[
  y = 1 \quad \text{if} \quad |S_{\text{judge}}} - S_{\text{human}}}| \leq \tau
  \]  
  - \( \tau = 0 \): Requires **exact matches** (strict reliability).  
  - \( \tau > 0 \): Tolerates **minor deviations** (flexible reliability).  


### 5. Results  
The slide includes a **flowchart example** to illustrate how \( \tau \) controls reliability:  
- **Raw Data**: Judge Score = 0.75, Human Score = 1.0 → Difference = 0.25.  
- **Case A (\( \tau = 0 \))**: Check \( 0.25 \leq 0 \)? → **No** → Label: Unreliable (0).  
- **Case B (\( \tau = 0.25 \))**: Check \( 0.25 \leq 0.25 \)? → **Yes** → Label: Reliable (1).  


### 6. Figures/Charts  
- **Flowchart**: Visualizes the reliability labeling process (difference calculation → \( \tau \)-based check → reliability label).  
- **Raw Data Table**: Shows judge and human scores (0.75 and 1.0, respectively) used to calculate the difference (0.25).  


### 7. Conclusions  
- Judge reliability is **context-dependent** and can be quantified using a discriminator trained on binary labels.  
- The tolerance hyperparameter \( \tau \) is critical: it controls the **strictness of reliability** (exact matches vs. minor deviations).  
- This approach addresses the limitations of single LLM judges (bias, inconsistency) by focusing on **reliability prediction** rather than direct score prediction.<|end_of_box|>

---

## Presentation 68

**Source**: `IMG20251203165910.jpg`

<|begin_of_box|>### 1. Title  
Jury-on-Demand Training: The Model Space  


### 2. Authors  
Author names and affiliations are **not provided** in the slide.  


### 3. Main Contribution  
The presentation introduces a framework for "Jury-on-Demand Training" that addresses the problem of **no single "best" judge** for evaluating LLMs. Reliability of judges varies by metric (e.g., reasoning) and strictness criteria. The framework constructs a **model space** to enable on-demand, reliable evaluation.  


### 4. Methods  
Key approaches include:  
- **Model Construction**:  
  - Requirement: 9 diverse LLM judges (varying in size, functionalities (e.g., reasoning), and vendors (or open weights)).  
  - Methodology: Train a **specialized predictor** for every judge at multiple tolerance levels (τ) for each task and metric.  
- **Reliability Control**:  
  Reliability is governed by the number of specialized predictors, calculated as:  
  \[
  \# \text{Specialized Predictors} = \# \text{LLM} \times \# \text{Task} \times \# \text{Tau\_levels} \times \# \text{Metric}
  \]  


### 5. Results  
- **Model Examples**: The slide shows models for three LLMs (OpenAI GPT OSS 120B, Anthropic Claude 3.7 Sonnet, Google Gemini 2.5 Flash) at two tolerance levels:  
  - τ = 0 (Strict): E.g., \( \text{Model}_{\{G,0\}}} \) for GPT OSS.  
  - τ = 0.25 (Loose): E.g., \( \text{Model}_{\{G,0.25\}}} \) for GPT OSS.  
- **Distinct Models**: The slide emphasizes that **distinct models are required for strict vs. loose reliability** (e.g., \( \text{Model}_{\{G,0\}}} \) vs. \( \text{Model}_{\{G,0.25\}}} \)).  


### 6. Figures/Charts  
The slide includes a **grid visualization** of models for three LLMs (GPT OSS, Claude, Gemini) at two tolerance levels (τ=0 Strict, τ=0.25 Loose). Each cell in the grid represents a model (e.g., \( \text{Model}_{\{G,0\}}} \)) and includes a tree icon (likely representing the model). A blue box on the right notes: "Distinct Models Strict vs. Loose Reliability."  


### 7. Conclusions  
- **No Single "Best" Judge**: Reliability of LLM judges varies by metric (e.g., reasoning) and strictness criteria.  
- **Model Space for On-Demand Reliability**: The framework uses 9 diverse LLM judges and specialized predictors at multiple tolerance levels to enable reliable, on-demand evaluation.  
- **Strict vs. Loose Reliability**: Distinct models are required for strict (τ=0) vs. loose (τ=0.25) reliability, as shown in the model examples.  


**Note**: Author names and affiliations are missing from the slide. Results are limited to the examples and formulas provided; no quantitative metrics (e.g., accuracy, F1 score) are reported.<|end_of_box|>

---

## Presentation 69

**Source**: `IMG20251203170248.jpg`

<|begin_of_box|>### 1. Title  
Jury-on-Demand Inference: Reliability-Weighted Scoring  


### 2. Authors  
**Missing** (no author names or affiliations provided in the slide/OCR).  


### 3. Main Contribution  
The presentation introduces a **Jury-on-Demand inference method** that addresses the problem of varying judge confidence. Instead of treating all judges equally, their contributions to the final score are **weighted by their reliability**.  


### 4. Methods  
The method follows a structured **inference pipeline** with three key steps:  
1. **Score Retrieval**: Query the top-K most reliable judges to obtain raw evaluation scores (\(s_i\)).  
2. **Weight Normalization**: Compute normalized weights (\(w_i\)) for each judge based on their reliability scores (\(r_i\)). The formula used is:  
   \[
   w_i = \frac{r_i}{\sum_{j \in J} r_j}}
   \]  
3. **Final Aggregation**: Compute the final Jury-on-Demand score as a weighted sum of the raw scores:  
   \[
   \text{Score}_{\text{final}}} = \sum_{i \in J} w_i \cdot s_i
   \]  


### 5. Results  
The slide includes a **Jury Final Evaluation** table showing the final scores for three instances:  
- Instance 1: 0.92  
- Instance 2: 0.90  
- Instance 3: 0.80  

These scores are the result of the reliability-weighted aggregation. Intermediate tables (e.g., "Judge Reliability," "Judge Raw Evaluation") illustrate how raw scores and reliability weights are combined to produce the final result.  


### 6. Figures/Charts  
The slide contains three key tables to visualize the inference pipeline:  
1. **Judge Reliability**: A table with three instances (1, 2, 3) and three judges (A, B, C). It shows reliability scores (e.g., Instance 1: Judge A=0.92, Judge B=0.86, Judge C=0.45).  
2. **Judge Raw Evaluation**: A table with instances and judges showing raw scores (e.g., Instance 1: Judge A=1, Judge B=0.8, Judge C=0.4).  
3. **Jury Final Evaluation**: A table with instances and final jury scores (e.g., Instance 1: 0.92).  

These tables illustrate the flow from judge reliability to raw scores, weighted averaging, and final aggregation.  


### 7. Conclusions  
The key takeaway is that the **Jury-on-Demand method** effectively addresses the problem of varying judge confidence by weighting their contributions based on reliability. The final scores (0.92, 0.90, 0.80 for instances 1–3) demonstrate the method’s ability to produce reliable, aggregated scores. The slide emphasizes that while more complex reliability models could be used, a simple weighted average based on reliability is effective for this task.<|end_of_box|>

---

## Presentation 70

**Source**: `IMG20251203170547.jpg`

<|begin_of_box|>### 1. Title  
Jury-on-Demand Results: Evaluation Protocol  


### 2. Authors  
Author names and affiliations are **not visible** on the slide.  


### 3. Main Contribution  
The slide presents the **evaluation protocol** for "Jury-on-Demand," a framework for assessing AI model performance using jury-based scoring.  


### 4. Methods  
- **Metric**: Kendall’s Tau correlation coefficient (to measure agreement between jury scores and ground truth).  
- **Replication**: All experiments repeated 10 times with different random seeds for data partitioning (to ensure robustness).  
- **Baselines**:  
  - 10 **Single-Judge Baselines**: Each judge generates raw scores for tasks/metrics.  
  - 4 **Static-Jury Baselines**: Jury scoring formulated as the average of judge scores (statically across all instances).  
    - Scoring formulations: *Average all* (simple average of all 10 judges), *Average Top K* (average of top K judges), *Weighted Regression* (weighted average with regression model weights), *Weighted Tau* (weighted average with Kendall’s Tau weights).  


### 5. Results  
The slide lists **baseline models** (e.g., Google Gemini 2.0 Flash, OpenAI GPT OSS 20B/120B, Anthropic Claude 3.7 Sonnet, Microsoft Phi 4 Reasoning, DeepSeek R1 671B) but **does not present numerical results** (e.g., Kendall’s Tau scores) on this slide.  


### 6. Figures/Charts  
- **Table**: "Static Jury" scoring formulations (4 rows: *Average all*, *Average Top K*, *Weighted Regression*, *Weighted Tau*), with descriptions of each method.  
- **Model List**: Ovals containing names of baseline models (e.g., Google Gemini 2.0 Flash, OpenAI GPT OSS 20B).  


### 7. Conclusions  
The slide emphasizes a **rigorous, reproducible evaluation protocol** for Jury-on-Demand, including:  
- A robust metric (Kendall’s Tau) to measure scoring agreement.  
- Extensive replication (10 trials) to ensure reliability.  
- Multiple baselines (single-judge and static-jury) to contextualize results.  

This protocol aims to provide a **standardized framework** for evaluating AI model performance using jury-based scoring.<|end_of_box|>

---

## Presentation 71

**Source**: `IMG20251203170952.jpg`

<|begin_of_box|>### 1. Title  
*Jury-on-Demand vs. Baselines Results*  


### 2. Authors  
Author names and affiliations are **not visible** in the slide.  


### 3. Main Contribution  
The slide presents a comparison of *Jury-on-Demand* (a novel evaluation method) against baselines (existing methods) across tasks and metrics. The goal is to demonstrate the superiority of Jury-on-Demand.  


### 4. Methods  
- **Jury-on-Demand**: A dynamic evaluation method (details not fully visible, but implied to be adaptable to data/tasks).  
- **Baselines**: Include:  
  - *Static Jury variants*: Average-All, Average-Top K, Weighted-Regression, Weighted-Tau.  
  - *Single judges*: Gemini 2.5 Pro, GPT-OSS-20B, GPT-OSS-120B, LLaMA-3.2-38-Instruct, Claude 3.7 SONNET, Gemma 3-278-IT, Gemini 2.0 Flash, Phi-4-reasoning, DeepSeek-R1.  
- **Tasks/Metrics**:  
  - *Tasks*: Summarization, Retrieval-Augmented Generation (RAG).  
  - *Metrics*: Completeness, Groundedness, Relevance (measured via *Kendall’s Tau Correlation with Human Judgment*).  


### 5. Results  
Key findings (labeled A, B, C in the slide):  
- **(A) Jury-on-Demand outperforms baselines**: It surpasses all baselines in the majority of tasks and metrics (5 out of 6).  
- **(B) Single judge inconsistency**: Performance of single judges (e.g., Gemini, GPT-OSS) is highly inconsistent across tasks and metrics.  
- **(C) Static Jury inferiority**: Static Jury (all variants) is less competitive than Jury-on-Demand.  


### 6. Figures/Charts  
The slide features a **box plot (or similar distribution plot)** showing *Kendall’s Tau Correlation with Human Judgment* values. Key elements:  
- **X-axis**: Tasks (Summarization, RAG) and metrics (Completeness, Groundedness, Relevance).  
- **Y-axis**: Kendall’s Tau Correlation (range: 0.0–0.7).  
- **Colors/Shapes**: Different methods (Jury-on-Demand, Static Jury variants, baselines) are represented by distinct colors/shapes.  
- **Labels**: A, B, C highlight key findings (e.g., Jury-on-Demand’s superiority, single judge inconsistency).  


### 7. Conclusions  
- **Jury-on-Demand is superior**: It outperforms all baselines and Static Jury in the majority of tasks and metrics.  
- **Single judges are unreliable**: Their performance varies widely across tasks and metrics, making them inconsistent evaluators.  
- **Static Jury is less effective**: Compared to Jury-on-Demand, Static Jury (all variants) underperforms, highlighting the value of dynamic evaluation.  

The slide emphasizes that Jury-on-Demand is “really adaptable to the data and the task,” underscoring its practical utility.<|end_of_box|>

---

## Presentation 72

**Source**: `IMG20251203171027.jpg`

<|begin_of_box|>### 1. Title  
*Jury-on-Demand: Jury Composition and Judges Strength (RAG Task)*  


### 2. Authors  
Author names and affiliations are **not clearly visible** in the provided slide.  


### 3. Main Contribution  
The slide presents a framework for analyzing **jury composition** (using AI judges) and their **strength** in the context of **RAG (Retrieval-Augmented Generation) tasks**. It compares AI models (e.g., Claude 3.7 Sonnet, DeepSeek R1) on two key RAG metrics: *completeness* and *groundedness*.  


### 4. Methods  
The analysis uses **stacked bar charts** to visualize the proportion of *top 1*, *top 2*, and *top 3* AI judges for various models (e.g., Claude 3.7 Sonnet, DeepSeek R1, Gemini, GPT-OSS, LLAMA) in two RAG metrics:  
- **RAG Groundedness** (left chart): Measures how well model outputs are grounded in retrieved context.  
- **RAG Completeness** (right chart): Measures how thoroughly model outputs address the input query.  


### 5. Results  
Key findings from the charts:  
- **RAG Groundedness**: Models like *Gemini 2.5 Flash* and *GPT-OSS-120B* have higher proportions of top judges (good groundedness). In contrast, *Claude 3.7 Sonnet* (leftmost) and *DeepSeek R1* (rightmost) have lower proportions (marked with **X** for poor groundedness).  
- **RAG Completeness**: *Claude 3.7 Sonnet* (leftmost) and *DeepSeek R1* (rightmost) have higher proportions of top judges (marked with **check** for good completeness). Other models (e.g., *Gemini 2.5 Flash*) have lower proportions.  


### 6. Figures/Charts  
Two stacked bar charts:  
1. **Left: RAG Groundedness**  
   - X-axis: AI models (e.g., *CLAUDE_3_7_SONNET*, *GEMINI_2_0_FLASH*, *DEEPSEEK-R1*).  
   - Y-axis: Proportion (0–0.8).  
   - Stacked bars: Blue (*top_1_judge*), orange (*top_2_judge*), green (*top_3_judge*).  
   - Markers: **X** above *Claude 3.7 Sonnet* and *DeepSeek R1* (poor groundedness).  

2. **Right: RAG Completeness**  
   - X-axis: Same AI models as the left chart.  
   - Y-axis: Proportion (0–0.8).  
   - Stacked bars: Same color coding as the left chart.  
   - Markers: **Check** above *Claude 3.7 Sonnet* and *DeepSeek R1* (good completeness).  


### 7. Conclusions  
The analysis highlights that AI models have **context-dependent strengths** in RAG tasks:  
- *Claude 3.7 Sonnet* and *DeepSeek R1* excel in **RAG completeness** (good at addressing queries thoroughly) but perform poorly in **RAG groundedness** (less reliable in grounding outputs to context).  
- Other models (e.g., *Gemini 2.5 Flash*, *GPT-OSS-120B*) show better performance in **RAG groundedness** but may have lower completeness.  
- The "Jury-on-Demand" framework enables **flexible jury composition** to match task requirements (e.g., prioritizing completeness vs. groundedness). This highlights the importance of tailoring AI judge selection to the specific RAG metric being evaluated.<|end_of_box|>

---

## Presentation 73

**Source**: `IMG20251203171351.jpg`

<|begin_of_box|>### 1. Title  
Jury-on-Demand Results: Size Matters  


### 2. Authors  
Author names and affiliations are **not provided** in the slide.  


### 3. Main Contribution  
The presentation analyzes the effectiveness of varying jury size in a "Jury-on-Demand" system. It demonstrates that jury size significantly impacts performance, with optimal sizing per task yielding substantial improvements.  


### 4. Methods  
- **Jury-on-Demand System**: A framework for evaluating performance across varying jury sizes.  
- **Task-Specific Testing**: Two tasks were evaluated:  
  - *Summarization - Completeness*  
  - *RAG - Groundedness*  
- **Metrics**: "Test Tau scores" (y-axis) to measure performance across jury sizes (x-axis, "Jury Size (k)").  


### 5. Results  
- **Performance Trend**: Performance (Test Tau scores) steadily improves as jury size increases, peaking around a jury size of 7–8, then slightly declining.  
- **Robustness**: Increasing jury size enhances robustness against noisy predictions.  
- **Task-Specific Tuning**: Tuning jury size per task provides **significant improvements** compared to using a fixed jury size.  


### 6. Figures/Charts  
Two line charts visualize performance across varying jury sizes:  
- **Left Chart**: *Performance on varying jury sizes (Summarization - Completeness)*  
  - X-axis: Jury Size (k) (1–10)  
  - Y-axis: Test Tau scores (0.40–0.47)  
  - Trend: Performance peaks around jury size 7–8, then declines.  

- **Right Chart**: *Performance on varying jury sizes (RAG - Groundedness)*  
  - X-axis: Jury Size (k) (1–10)  
  - Y-axis: Test Tau scores (0.64–0.68)  
  - Trend: Performance peaks around jury size 4–6, then declines.  


### 7. Conclusions  
- **Jury Size Impact**: Jury size is a critical factor in performance, with an optimal size (7–8 for some tasks) maximizing results.  
- **Task-Specific Tuning**: Tuning jury size per task is essential for achieving significant performance improvements over fixed-size juries.  
- **Robustness**: Larger jury sizes enhance the system’s ability to handle noisy predictions.<|end_of_box|>

---

## Presentation 74

**Source**: `IMG20251203171516.jpg`

<|begin_of_box|>### 1. Title  
Jury-on-Demand Results: What else Matters?  


### 2. Authors  
*Not visible in the slide.*  


### 3. Main Contribution  
The presentation analyzes **key features driving judge selection** in a "Jury-on-Demand" system for **Retrieval-Augmented Generation (RAG)** tasks. The focus is on **text complexity** (proxied by token entropy, syntactic anomalies) as a critical factor.  


### 4. Methods  
- **Task & Metric**: RAG task with "Groundedness" as the evaluation metric.  
- **Features Analyzed**:  
  - Text complexity: Token entropy (`res_Token_Entropy`), syntactic anomalies (`context_Syntactic_Anomaly`).  
  - Other features: Character count (`res_Count_Char`), character compression (`res_Char_Compression`), paragraph count (`res_Count_Paragraph`), PCA components (`context_pca_2`, `context_pca_5`), stop words (`context_Stop_Words`).  
- **Models Compared**: GPT OSS 20B and Gemini 2.0 Flash.  


### 5. Results  
- **Feature Importance**: Bar charts show the relative importance of features for each model:  
  - **GPT OSS 20B**: `context_Syntactic_Anomaly` is the most important feature, followed by `res_Count_Char` and `res_Char_Compression`.  
  - **Gemini 2.0 Flash**: `res_Char_Compression` is the most important feature, followed by `res_Count_Char` and `res_Count_Paragraph`.  
- **Text Complexity**: Token entropy (`res_Token_Entropy`) and syntactic anomalies are consistently important across models, confirming their role in driving judge selection.  


### 6. Figures/Charts  
Two bar charts compare **feature importance** for two language models:  
- **Left Chart (GPT OSS 20B)**: Y-axis lists features (e.g., `context_Syntactic_Anomaly`, `res_Count_Char`); X-axis shows importance scores (0–0.2).  
- **Right Chart (Gemini 2.0 Flash)**: Y-axis lists features (e.g., `res_Char_Compression`, `res_Count_Char`); X-axis shows importance scores (0–0.3).  


### 7. Conclusions  
- **Text Complexity is Critical**: Syntactic anomalies and token entropy (proxies for text complexity) are key drivers of judge selection in the Jury-on-Demand system for RAG tasks.  
- **Model-Specific Feature Importance**: The relative importance of specific features (e.g., character compression vs. syntactic anomalies) varies between language models (GPT OSS 20B vs. Gemini 2.0 Flash).  
- **Implications for RAG Systems**: Understanding which text features drive judge selection can help optimize RAG systems for better groundedness and reliability.<|end_of_box|>

---

## Presentation 75

**Source**: `IMG20251204085723.jpg`

<|begin_of_box|>### 1. Title  
G-Vendi Score  


### 2. Authors  
Author names and affiliations are **not provided** in the OCR text.  


### 3. Main Contribution  
The presentation introduces the **G-Vendi Score**, a metric that predicts **out-of-distribution (OOD) generalization**.  


### 4. Methods  
The G-Vendi Score is computed via three key steps:  
1. **Gradient Collection**: Use a small instruction-tuned proxy model (Owen-0.5B-Inst) to compute gradients of the log probability \( \nabla_\theta \log P_\theta(y|x) \).  
2. **Random Projection**: Reduce gradient dimensions using **Rademacher Projection**, producing projected gradients \( \Phi \in \mathbb{R}^{|D| \times 1024}} \).  
3. **G-Vendi Score**: Compute the **entropy of the density matrix** \( K = \frac{1}{|D|}} \Phi \Phi^T \) as a diversity measure. The score is defined as \( \exp(H(K)) = \exp\left(-\sum \lambda_i \log \lambda_i\right) \), where \( \lambda_i \) are eigenvalues of \( K \).  


### 5. Results  
The key finding is a **strong positive correlation** between the G-Vendi Score (data diversity) and **relative OOD accuracy**. This is visualized in a scatter plot with:  
- **X-axis**: Data Diversity Score (G-Vendi Score).  
- **Y-axis**: Relative OOD Accuracy (%).  
- **Data Points**: Three groups (sample sizes \( N=100k \), \( N=50k \), \( N=10k \)) with distinct colors (pink, purple, blue).  
- **Trend Lines**: Dashed lines for each group, with \( R^2 \) values:  
  - \( N=100k \): \( R^2 = 0.8225 \)  
  - \( N=50k \): \( R^2 = 0.8398 \)  
  - \( N=10k \): \( R^2 = 0.8277 \)  


### 6. Figures/Charts  
The primary visualization is a **scatter plot** (described in Section 5) that illustrates the relationship between the G-Vendi Score (data diversity) and relative OOD accuracy. The plot includes trend lines and \( R^2 \) values for three sample sizes, demonstrating a strong positive correlation.  


### 7. Conclusions  
The key takeaways are:  
- The **G-Vendi Score** is a reliable predictor of **out-of-distribution generalization**, as evidenced by the high \( R^2 \) values in the scatter plot.  
- The score leverages a proxy model to collect gradients, random projection to reduce dimensions, and entropy of the density matrix to measure data diversity.  
- The results suggest that **increasing data diversity** (as measured by the G-Vendi Score) improves OOD generalization. However, the presenter notes to "not go too crazy with the diversity" if diversity is a concern, but if OOD generalization is the priority, the G-Vendi Score is a valuable tool.<|end_of_box|>

---

## Presentation 76

**Source**: `IMG20251204090340.jpg`

<|begin_of_box|>### 1. Title  
RLP Framework  


### 2. Authors  
Author names and affiliations are **not visible** in the provided slide.  


### 3. Main Contribution  
The slide presents a **Reinforcement Learning for Policy (RLP) framework** designed to learn a "thought policy" for reasoning (e.g., Chain-of-Thought, CoT) using reinforcement learning (RL). The framework aims to improve reasoning by optimizing a policy that generates intermediate reasoning steps, with rewards based on information gain.  


### 4. Methods  
Key approaches/techniques:  
- **Two-Branch Architecture**:  
  - *No-Think Baseline*: A baseline model that generates outputs without intermediate reasoning steps.  
  - *Thought Policy*: A policy network (parameterized by θ) that generates intermediate reasoning steps \( z_t \) (e.g., CoT steps) before predicting the next token.  
- **Parameter Update**: Uses exponential moving average (EMA) to update the baseline parameters: \( \bar{\theta} \leftarrow \tau \bar{\theta} + (1-\tau) \theta \), where \( \tau \) is the EMA decay rate.  
- **Reward Mechanism**: Uses a **dense, non-binary reward** based on *information gain*. This reward measures how much the intermediate reasoning steps \( z_t \) improve the model’s ability to predict the next token (compared to the no-think baseline).  


### 5. Results  
Specific metrics or quantitative results are **not visible** in the provided slide. The slide focuses on the framework’s architecture and components rather than empirical results.  


### 6. Figures/Charts  
The slide includes a **diagram of the RLP framework** (central visualization) that illustrates:  
- The two branches: *No-Think Baseline* (blue box) and *Thought Policy* (yellow box).  
- Input: \( x_{<t} \) (previous tokens).  
- Intermediate reasoning steps: \( z_1, ..., z_G \) (generated by the thought policy).  
- Probability distributions: \( p_{EMA}(\cdot | x_{<t}) \) (baseline) and \( p_\theta(\cdot | x_{<t}, z_t) \) (thought policy).  
- Reward structure: *Dense non-binary reward* (green text) and *Information Gain Reward* (purple text), with individual rewards \( r_1, ..., r_G \).  


### 7. Conclusions  
Key takeaways from the slide:  
- The RLP framework enables **reinforcement learning for reasoning policies** (e.g., CoT) by optimizing a thought policy to generate intermediate reasoning steps.  
- The framework uses a **no-think baseline** to provide a reference for evaluating the value of reasoning steps.  
- **Information gain rewards** (dense, non-binary) are used to incentivize the thought policy to generate reasoning steps that improve the model’s ability to predict the next token.  
- The framework’s architecture (two branches, EMA parameter updates) is designed to balance exploration (thought policy) and exploitation (baseline) during training.  


**Note**: Missing information (authors, affiliations, results) is indicated as not visible in the provided slide.<|end_of_box|>

---

## Presentation 77

**Source**: `IMG20251204090432.jpg`

<|begin_of_box|>### 1. Title  
Training Recipe  


### 2. Authors  
Author names and affiliations are **not provided** in the slide.  


### 3. Main Contribution  
The slide presents a training framework for a model that uses a **single network** to act as both a *policy* (decision-making) and a *reasoned predictor* (generating reasoning tokens). The framework emphasizes stability, group-based reward normalization, and selective training of reasoning steps.  


### 4. Methods  
Key techniques include:  
- **Single Network Dual Role**: One network serves as both policy (for action selection) and reasoned predictor (for generating intermediate reasoning tokens).  
- **EMA "No-Think" Teacher**: An Exponential Moving Average (EMA) of the network’s parameters (with slow lag \( \tau = 0.999 \)) acts as a "no-think" teacher—providing a stable, slowly evolving target for the network to learn from.  
- **Group-Relative Advantages with Inclusive-Mean Correction**: Rewards are normalized across a *group* (G) of samples:  
  - The average reward \( \bar{r} = \frac{1}{G} \sum_{j=1}^G r(c_t^{(j)}) \) is computed over the group.  
  - The *advantage* for each sample \( i \) is \( A^{(i)} = \frac{G}{G-1} \left( r(c_t^{(i)}) - \bar{r} \right) \), which normalizes the reward relative to the group mean (inclusive-mean correction).  
- **Clipped Per-Token Surrogate (GRPO-Style)**: A surrogate loss (inspired by Group Relative Policy Optimization, GRPO) is applied *only to "thought tokens"* (intermediate reasoning steps). The loss includes:  
  - **Per-Token Importance Ratios**: \( \rho_u^{(i)} = \exp\left( \log \pi_\theta(\ell_u^{(i)} | x_{<t}, \ell_{1:u-1}^{(i)}) - \log \pi_{\theta_{\text{old}}}}(\ell_u^{(i)} | x_{<t}, \ell_{1:u-1}^{(i)}) \right) \), which weight the contribution of each token based on the difference between the current and old policy probabilities.  
  - **Clipping**: The loss is clipped to stabilize training: \( \mathcal{L}_{\text{clip}}} = -\mathbb{E}\left[ \frac{1}{|c_t^{(i)}|} \sum_u \min\left( \rho_u^{(i)} A^{(i)}, \text{clip}(\rho_u^{(i)}; 1-\epsilon_\ell, 1+\epsilon_h) A^{(i)} \right) \right] \), where \( \text{clip}(\cdot; a, b) \) restricts the value to the interval \([a, b]\).  


### 5. Results  
The slide includes a practical note: *"in practice, we were doing this only for one token out of one random token out"* (likely referring to the per-token clipping or importance ratio application). However, **no quantitative results** (e.g., accuracy, reward, convergence speed) are provided in the slide.  


### 6. Figures/Charts  
The slide contains **mathematical formulas** that detail the key components of the training recipe:  
- Formulas for group-relative advantages (\( \bar{r}, A^{(i)} \)).  
- Formula for the clipped per-token surrogate loss (\( \mathcal{L}_{\text{clip}}} \)).  
- Formula for per-token importance ratios (\( \rho_u^{(i)} \)).  

These formulas are the primary visualizations, as they encode the mathematical logic of the training framework.  


### 7. Conclusions  
The key takeaways from the slide are:  
- A **unified training approach** using a single network for both policy and reasoning, reducing complexity compared to multi-network setups.  
- The use of an **EMA "no-think" teacher** to provide a stable, slowly evolving target—mitigating the risk of overfitting to a rapidly changing policy.  
- **Group-relative advantages with inclusive-mean correction** to normalize rewards across groups—improving training stability by reducing the impact of outlier rewards.  
- A **clipped per-token surrogate loss (GRPO-style)** applied selectively to thought tokens—enabling efficient and stable training of reasoning capabilities by focusing on the most relevant intermediate steps.  

The framework balances simplicity (single network) with stability (EMA, clipping, group normalization) to train models with strong reasoning and decision-making capabilities.<|end_of_box|>

---

## Presentation 78

**Source**: `IMG20251204103611.jpg`

<|begin_of_box|>### 1. Title  
Unifloral: A Clean Slate of Offline RL  


### 2. Authors  
Author names and affiliations are **not provided** in the OCR text.  


### 3. Main Contribution  
Unifloral is presented as a framework for offline reinforcement learning (RL) that addresses three key goals:  
- **Robust, grounded evaluation**: Ensures reliable assessment of offline RL methods.  
- **Unified algorithm space**: Provides a cohesive framework to compare and integrate offline RL algorithms.  
- **Minimal, fast implementation**: Prioritizes simplicity and efficiency in code and deployment.  


### 4. Methods  
The slide does not detail specific algorithms, techniques, or implementation methods. The OCR text only lists the three high-level goals of Unifloral.  


### 5. Results  
No results, metrics, or outcomes are presented in the OCR text. The slide focuses on introducing Unifloral’s goals rather than empirical findings.  


### 6. Figures/Charts  
The slide includes a **QR code** (likely linking to additional resources, e.g., code, documentation). No other figures, charts, or visualizations are described in the OCR text.  


### 7. Conclusions  
The slide concludes by recommending Unifloral to **researchers (especially junior ones)** who need to make rapid progress in offline RL. The text emphasizes that Unifloral addresses key pain points (e.g., evaluation robustness, algorithm fragmentation) to accelerate research.  


### Notes on Missing Information  
- **Authors/Affiliations**: Not provided in the OCR text.  
- **Methods/Results**: The slide focuses on introducing Unifloral’s goals rather than technical details or empirical results.  
- **Figures/Charts**: Only a QR code is mentioned; no other visualizations are described.<|end_of_box|>

---

## Presentation 79

**Source**: `IMG20251204110138.jpg`

<|begin_of_box|>### 1. Title  
*Why Do Multi-Agent LLM Systems Fail?*  


### 2. Authors  
Mert Cemri, Melissa Z Pan, Shuji Yang, Lakshya A Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt Keutzer, Aditya Parameswaran, Dan Klein, Kannan Ramchandran, Matei Zaharia, Joseph E. Gonzalez, Ion Stoica.  
*Affiliations*: UC Berkeley (via seal), BAIR (Berkeley AI Research), BLISS (Berkeley Laboratory for Information and System Sciences).  


### 3. Main Contribution  
Addresses the low success rates of Multi-Agent LLM (MAS) systems by:  
- Identifying and categorizing failure modes across three stages (pre-execution, execution, post-execution).  
- Developing a failure taxonomy and dataset (MAST) to help improve MAS design.  


### 4. Methods  
- **Failure Taxonomy Development**: Inter-annotator agreement to define failure categories.  
- **MAST Calibration**: Fine-tuning an LLM annotator to label MAS failures.  
- **Dataset Creation**: Annotating MAS failures to build a multi-agent dataset.  
- **Failure Categorization**: Grouping failures into three stages:  
  - *Pre-Execution*: Issues before task execution (e.g., disobeying task/role specs).  
  - *Execution*: Inter-agent communication failures (e.g., task derailment, information withholding).  
  - *Post-Execution*: Task verification failures (e.g., incorrect verification, premature termination).  


### 5. Results  
- **Failure Stage Breakdown**:  
  - Pre-Execution: 44.2% (e.g., *Step Repetition*: 15.7%).  
  - Execution: 32.3% (e.g., *Task Derailment*: 7.40%).  
  - Post-Execution: 23.5% (e.g., *Incorrect Verification*: 9.10%).  
- **Failure Examples**: Illustrations of system design issues (e.g., disobeying role specs), task verification failures (e.g., incorrect chess game verification), and inter-agent misalignment (e.g., information withholding in login workflows).  
- **Model/Architecture Comparison**: Bar charts showing failure category breakdowns by model (e.g., GPT-4, Claude) and agent architecture, highlighting variations in failure distributions.  


### 6. Figures/Charts  
- **Methodology Flowchart**: Steps for failure identification, inter-annotator agreement, MAST calibration, MAS failure annotation, and dataset creation.  
- **Failure Stage Breakdown Bar Chart**: Percentages for Pre-Execution (44.2%), Execution (32.3%), and Post-Execution (23.5%).  
- **Specific Failure Modes Table/Chart**: List of failure modes (e.g., *Step Repetition*, *Task Derailment*) with their respective percentages.  
- **Failure Example Dialogues/Outputs**: Illustrations of failure cases (e.g., disobeying role specs, incorrect verification) with example user/agent interactions and system outputs.  
- **Model/Architecture Comparison Bar Charts**: Breakdowns of failure categories by model (e.g., GPT-4, Claude) and agent architecture, showing variations in failure distributions.  


### 7. Conclusions  
- **Key Failure Drivers**: Multi-agent LLM systems fail due to diverse issues across pre-execution (e.g., step repetition), execution (e.g., task derailment), and post-execution (e.g., incorrect verification) stages.  
- **Importance of Taxonomy/Dataset**: The failure taxonomy and MAST dataset provide a structured framework to identify, analyze, and address failures in MAS systems.  
- **Design Implications**: Understanding failure modes is critical for improving MAS design—e.g., refining role/task specifications, enhancing inter-agent communication, and improving task verification mechanisms.  

*Note*: Some specific metrics (e.g., exact failure percentages for rare modes) or model-specific details may be abbreviated in the poster.<|end_of_box|>

---

## Presentation 80

**Source**: `IMG20251204110616.jpg`

<|begin_of_box|>### 1. Title  
Horizon Reduction Makes RL Scalable  


### 2. Authors & Affiliations  
- **Seohong Park** (UC Berkeley)  
- **Kevin Frans** (UC Berkeley)  
- **Deepinder Mann** (UC Berkeley)  
- **Benjamin Eysenbach** (Princeton University)  
- **Aviral Kumar** (Carnegie Mellon University)  
- **Sergey Levine** (UC Berkeley)  


### 3. Main Contribution  
The poster addresses the scalability of Reinforcement Learning (RL), specifically whether Q-learning can solve any task with "infinite" compute and data. The solution involves **horizon reduction** techniques to mitigate biases in Temporal Difference (TD) targets that accumulate over long horizons.  


### 4. Methods  
- **Value Horizon Reduction**: Uses *n-step TD learning* (TD-n) to reduce the horizon over which TD targets accumulate.  
- **Full Horizon Reduction**: Introduces *SHARSA* (a high-level value objective) to address horizon biases more comprehensively.  
- **Experimental Setup**: Focuses on *previously unsolved complex robotic tasks* (e.g., "humanoidmaze"). Data collection includes:  
  - Up to 4,000 environment steps.  
  - "Near-infinite" (task-agnostic) data (up to 1B transitions) to avoid overfitting.  


### 5. Results  
- **Scaling Curves**: Experiments with data sizes (1M, 10M, 100M, 1B) show that horizon reduction (TD-n, SHARSA) improves scalability.  
- **Bias Mitigation**: Biases in TD targets accumulate over the horizon and cannot be easily fixed by scaling alone. Horizon reduction techniques (TD-n, SHARSA) effectively address this issue.  


### 6. Figures/Charts  
- **Robotic Task Visualizations**: Images of complex robotic tasks (e.g., "humanoidmaze") to illustrate the experimental setup.  
- **Scaling Curves**: Graphs showing performance (e.g., success rate) as a function of data size (1M, 10M, 100M, 1B) for different horizon reduction techniques.  
- **Bias Accumulation Plots**: Visualizations of how TD target biases accumulate over the horizon, highlighting the need for horizon reduction.  


### 7. Conclusions  
- **Scalability via Horizon Reduction**: Horizon reduction techniques (TD-n, SHARSA) make RL scalable, enabling Q-learning to solve complex tasks with "infinite" compute and data.  
- **Bias Mitigation**: The accumulation of biases in TD targets over long horizons is a key barrier to scalability. Horizon reduction effectively addresses this issue.  
- **Experimental Validation**: Results from complex robotic tasks (e.g., "humanoidmaze") confirm that horizon reduction improves scalability, allowing Q-learning to solve previously unsolved tasks.<|end_of_box|>

---

## Presentation 81

**Source**: `IMG20251204110945.jpg`

<|begin_of_box|>### 1. Title  
**Reinforcement Learning with Action Chunking** (Subtitle: *Practical Algorithm: QC*)  


### 2. Authors  
Qiyang Li, Zhiyuan (Paul) Zhou, Sergey Levine  
Affiliation: UC Berkeley  


### 3. Main Contribution  
Addresses the challenge of **sample-efficient offline-to-online reinforcement learning (RL)**. The key contribution is the **Q-Chunking (QC)** method, which improves value learning efficiency and exploration by leveraging *action chunks* (temporally coherent action sequences).  


### 4. Methods  
The QC algorithm uses three core steps and two key ingredients:  

#### Core Algorithm Steps:  
1. **Sample Action Chunks**: Draw action chunks from an expressive behavior policy:  
   \( a^1, ..., a^N \sim \pi_\beta(\cdot | s) \).  
2. **Select Optimal Chunk**: Act with the chunk that maximizes the value function:  
   \( a^* \leftarrow \arg\max_{a \in \{a^1, ..., a^N\}}} Q(s, a) \).  
3. **TD-Backup with Chunked Critic**: Update the value function using a chunked critic and best-of-N sampling:  
   \( Q(s_t, a_{t:t+h}) \leftarrow \sum_{i=t}^{t+h-1} \gamma^{i-t} r_i + \gamma^h Q(s_{t+h}, a^*)) \).  

#### Key Ingredients:  
1. **Chunked π and Q**: For efficient value backup (skipping time steps to speed up TD backup).  
2. **Expressive Behavior Constraint**: For efficient exploration, leveraging temporally coherent behaviors in offline data and benefits of action chunking from imitation learning.  


### 5. Results  
QC outperforms prior offline-to-online methods and demonstrates superior exploration and robustness:  

#### Comparison to Prior Methods:  
QC achieves higher success rates across 25 tasks (e.g., puzzle-3x3-sparse, cube-quadruple) compared to prior methods (e.g., From Scratch, RLPD, Flow). For example, in the "overall" metric, QC achieves 59, outperforming the next best method (Flow) with 47.  

#### Exploration Analysis:  
QC exhibits **better temporal coherency** in exploration (EEF positions) compared to BFN (without QC). The plot shows QC maintaining higher temporal coherency (lower average of \(|x_t - x_{t+1}}|\)) over online steps.  

#### Hyperparameter Sensitivity:  
QC is **more robust to hyperparameters** (action chunk size, update-to-data ratio, critic ensemble size) compared to BFN. For example, in the "Action Chunk Size" plot, QC maintains higher success rates across different chunk sizes, while BFN’s performance drops significantly with larger chunk sizes.  


### 6. Figures/Charts  
Key visualizations include:  
- **Problem Setting Diagram**: Illustrates the offline-to-online RL pipeline (offline prior data → replay buffer → online fine-tuning).  
- **Q-Chunking Architecture Diagram**: Shows the environment, action chunks (temporally coherent), state, policy (π), and value function (Q). Highlights the two key ingredients (chunked π/Q, expressive behavior constraint).  
- **Results Tables**: Compare QC to prior methods across multiple tasks (e.g., puzzle-3x3-sparse, cube-quadruple) with success rate metrics.  
- **Temporal Coherency Plot**: Shows average of \(|x_t - x_{t+1}}|\) over online steps for QC (pink) and BFN (blue), demonstrating QC’s better temporal coherency.  
- **Hyperparameter Sensitivity Plots**: Show success rates vs. action chunk size, update-to-data ratio, and critic ensemble size for QC (pink) and BFN (blue), highlighting QC’s robustness.  


### 7. Conclusions  
The key takeaways are:  
- **QC Effectively Addresses Offline-to-Online RL Challenges**: By using action chunks, QC improves value learning efficiency (skipping time steps) and exploration (temporally coherent actions).  
- **QC Outperforms Prior Methods**: Across multiple tasks, QC achieves higher success rates than prior offline-to-online RL methods.  
- **QC Is Robust and Efficient**: QC’s use of action chunks and expressive behavior constraints leads to better temporal coherency in exploration and greater robustness to hyperparameters.<|end_of_box|>

---

## Presentation 82

**Source**: `IMG20251204111414.jpg`

<|begin_of_box|>### 1. Title  
CAM: A Constructivist View of Agentic Memory for LLM-Based Reading Comprehension  


### 2. Authors  
- **Rui Li**, Zeyu Zhang, Xiaohe Bo, Zihang Tian, Xu Chen (Renmin University of China)  
- Quanyu Dai, Zhenhua Dong, Ruiming Tang (Huawei Noah’s Ark Lab)  


### 3. Main Contribution  
Addresses the challenge of LLMs struggling with overwhelming information in long-form documents. Proposes **CAM** (Constructivist Agentic Memory), a memory system that rethinks agentic memory through a **constructivist lens**. CAM transforms long texts into an **evolving hierarchy** (vs. flat chunks) and embodies three key memory traits:  
- **Structured Schemata**: Memory organized like a schema.  
- **Flexible Assimilation**: Chunks assimilated into multiple concepts.  
- **Dynamic Accommodation**: Adapts to new text batches.  


### 4. Methods  
CAM uses three core components:  
- **Memory Development**:  
  - New text chunks are inserted into a **base semantic graph** (edges built from relevance/proximity).  
  - For affected nodes, CAM refines **ego-networks** via node replication (separating overlapping communities).  
  - An **incremental label propagation** step updates cluster assignments, and modified clusters are re-summarized.  

- **Memory Retrieval (Prune-and-Grow)**:  
  - **Fast Localization**: Retrieve similar memory nodes as initial cues.  
  - **Associative Exploration**: Keep useful nodes and expand to neighbors, forming a **compact, query-specific context** for answering questions.  

- **Design Overview**:  
  - Uses an **incremental overlapping clustering algorithm** to support flexible assimilation and dynamic accommodation.  
  - Memory is structured like a schema, adaptive like a stream, and efficient for real-world long-context workloads.  


### 5. Results  
CAM outperforms existing methods (e.g., MemGPT, ReadAgent, RAPTOR, GraphRAG, MemTree) across **multiple long-text reading benchmarks**:  
- **Single-Document Scenarios**: NQ, QMSum, FABLES, MH-RAG.  
- **Multi-Document Scenarios**: ODQA, ODSum, ODStory, ODNews.  

Key metrics (e.g., R-L, ACC-L, F1) show **significant improvements** over baselines. Ablation studies confirm that CAM’s performance relies on its three core traits (structured schemata, flexible assimilation, dynamic accommodation).  


### 6. Figures/Charts  
- **Memory Development Diagrams**: Three diagrams illustrate how CAM evolves memory:  
  - (a) *Foundational Network Expansion*: Initial graph growth.  
  - (b) *Ego-Centric Disentanglement*: Refinement of ego-networks.  
  - (c) *Online Clustering Updates*: Dynamic cluster re-summation.  

- **Memory Retrieval Diagram**: (d) *Adaptive Prune-and-Grow*: Illustrates fast localization (initial cues) and associative exploration (query-specific context).  

- **Efficiency Analysis Charts**:  
  - (a) *Average Insertion Time vs. Online Batch Size*: Shows CAM’s low insertion time even with large batches.  
  - (b) *ACC-L Performance vs. Online Batch Size*: Confirms CAM maintains high performance as batch size increases.  


### 7. Conclusions  
- CAM proposes a **constructivist blueprint** for agentic memory, emphasizing three key traits: structured schemata, flexible assimilation, and dynamic accommodation.  
- CAM delivers **dual gains in performance and efficiency** across diverse long-text reading benchmarks, outperforming existing methods.  
- CAM addresses the limitations of prior work by simultaneously embodying **structurality, flexibility, and dynamicity** during memory development, making it a promising approach for elevating LLMs into autonomous reading agents.<|end_of_box|>

---

## Presentation 83

**Source**: `IMG20251204111617.jpg`

<|begin_of_box|>### 1. Title  
Group-in-Group Policy Optimization for LLM Agent Training  


### 2. Authors  
Lang Feng¹, Zhenghai Xue¹, Tingcong Liu¹, Bo An¹,²  
¹Nanyang Technological University, Singapore; ²Skywork AI, Singapore  


### 3. Main Contribution  
Addresses limitations of **GRPO** (Group-based RL) in multi-turn LLM agent training:  
- GRPO provides only *global, trajectory-level feedback* (no step-level credit assignment).  
- Lacks fine-grained credit assignment, hindering optimization in long-horizon tasks.  

**GiGPO** (Group-in-Group Policy Optimization) solves this by introducing **hierarchical supervision** with two-level relative advantages:  
- *Episode-level advantage*: Macro feedback (like GRPO) based on complete trajectories.  
- *Step-level advantage*: Fine-grained, per-step credit assignment (no extra rollouts) via anchor-state grouping.  


### 4. Methods  
GiGPO’s core innovations:  
- **Hierarchical Advantage Calculation**: Combines episode-level (\(A^E(\tau_i)\)) and step-level (\(A^S(a_i^{(i)})\)) advantages:  
  \[
  A(a_i^{(i)}) = A^E(\tau_i) + \omega \cdot A^S(a_i^{(i)})
  \]  
- **Efficiency & Critic-Free Design**:  
  - No additional rollouts (matches GRPO’s computation footprint).  
  - <0.002% additional time cost (minimal overhead).  


### 5. Results  
GiGPO **outperforms all baselines** (GRPO, PPO, RLOO, etc.) in multi-turn agentic tasks:  
- **Metrics**: Improved success rates, scores, and task completion across environments (e.g., ALFWorld, WebShop, single-hop/multi-hop QA).  
- **Efficiency**: Time breakdown shows GiGPO adds negligible overhead (e.g., 0.05% additional time vs. baselines).  


### 6. Figures/Charts  
- **Highlights of GiGPO**: Diagram comparing GRPO, Naive Step Group, and GiGPO—showing hierarchical grouping (episode + step levels).  
- **Method Highlights**: Bar chart of time breakdown (rollout, ref prob, update) for baselines vs. GiGPO—highlighting minimal overhead.  
- **Experimental Results**: Tables of performance metrics (e.g., success rates, scores) across tasks—showing GiGPO’s superiority.  
- **Open-Source Project (verl-agent)**: Diagram of verl-agent’s architecture—highlighting customizable memory, constant context length, and scalability for long-horizon agents.  


### 7. Conclusions  
GiGPO effectively addresses GRPO’s limitations in multi-turn LLM agent training by:  
- Providing **hierarchical supervision** (episode + step levels) for fine-grained credit assignment.  
- Maintaining **efficiency** (no extra rollouts, minimal time overhead) while outperforming baselines in long-horizon tasks.  

The open-source project **verl-agent** complements GiGPO by offering a scalable, customizable framework for LLM agent training.<|end_of_box|>

---

## Presentation 84

**Source**: `IMG20251204111820.jpg`

<|begin_of_box|>### 1. Title  
Distilling LLM Agent into Small Models with Retrieval and Code Tools  


### 2. Authors  
- Minki Kang (KAIST)  
- Jongwon Jeong (University of Wisconsin-Madison)  
- Seanie Lee (KAIST)  
- Jaewoong Cho (KRAFTON)  
- Sung Ju Hwang (KAIST, DeepAuto.ai)  


### 3. Main Contribution  
The work addresses the challenge of enabling **small language models (≤3B)** to solve complex problems (e.g., math/factual reasoning) by distilling **agent behavior** from large language models (LLMs). The key innovation is a distillation framework that transfers how LLMs use tools, interpret observations, and fix errors—rather than just chain-of-thought (CoT) reasoning.  


### 4. Methods  
The core methods focus on **agent distillation** and two techniques to improve distillation:  

#### a. Agent Distillation  
- **Teacher Model**: Qwen2.5-32B Instruct (large LLM).  
- **Student Models**: Qwen2.5-{0.5B, 1.5B, 3B, 7B}-Instruct (small models).  
- **Training Data**: ~2k trajectories from factual (HotPotQA) and math (MATH500) tasks.  
- **Distillation Goal**: Transfer how the teacher model acts as an "agent"—using tools (e.g., search), interpreting observations (e.g., stock prices), and fixing errors (e.g., invalid calculations).  

#### b. First Thought Prefix (FTP)  
- **Problem**: Instruction-tuned models often drift from CoT patterns when prompted as agents, leading to large errors.  
- **Method**: Anchor the model with a **CoT-based first-thought prefix** (e.g., "I will search for Apple’s historical stock data..."). This stabilizes the initial reasoning step and prevents drift.  

#### c. Self-Consistent Action Generation (SAG)  
- **Problem**: Small distilled agents often produce invalid code actions (e.g., actions that fail execution).  
- **Method**: At each step, **sample multiple action candidates**, filter out invalid actions (those that fail execution), and choose the most consistent action. This ensures reliable action generation.  


### 5. Results  
The experiments evaluate three research questions (RQs) using a mix of factual (HotPotQA, Bamboogle, MusiQue, 2WikiMultiHopQA) and math (MATH, GSM-Hard, AIME, OlymMath) tasks.  

#### RQ1: Can small models learn agent behaviors via distillation?  
- **Answer**: YES.  
- **Key Finding**: Small models (0.5B to 7B) outperform CoT prompting, CoT distillation, and CoT distillation + RAG on 8 factual/math tasks. For example, the 3B student model achieves ~36.5% accuracy (vs. ~24.6% for CoT distillation) on average across tasks.  

#### RQ2: How does First Thought Prefix (FTP) help?  
- **Answer**: FTP stabilizes initial reasoning and improves performance on difficult problems.  
- **Key Finding**: Agent + FTP outperforms CoT and Agent alone on higher-level (more difficult) problems (e.g., MATH500 level 4-5). For example, on MATH500 level 5, Agent + FTP achieves ~75% accuracy (vs. ~50% for Agent alone).  

#### RQ3: How does Self-Consistent Action Generation (SAG) help?  
- **Answer**: SAG reduces invalid actions and improves performance on tasks requiring accurate code execution.  
- **Key Finding**: Agent + SAG outperforms Agent alone on math tasks (e.g., MATH, GSM-Hard) by reducing error rates. For example, on MATH, Agent + SAG achieves ~20% error rate (vs. ~30% for Agent alone).  


### 6. Figures/Charts  
The poster includes three key visualizations:  

#### a. Bar Chart (RQ1: Agent Distillation Performance)  
- **X-axis**: Model size (0.5B, 1.5B, 3B, 7B, 32B teacher).  
- **Y-axis**: Accuracy (%) across 8 factual/math tasks.  
- **Key Trend**: Agent Distillation (Ours) outperforms CoT Prompting, CoT Distillation, and CoT Distillation + RAG. For example, the 3B student model achieves ~36.5% accuracy (vs. ~24.6% for CoT distillation)).  

#### b. Bar Chart (RQ2: FTP Performance by Problem Level)  
- **X-axis**: Problem level (1-5, where 5 is most difficult).  
- **Y-axis**: Accuracy (%) for CoT, Agent, and Agent + FTP.  
- **Key Trend**: Agent + FTP has higher accuracy on higher-level (more difficult) problems. For example, on level 5, Agent + FTP achieves ~75% accuracy (vs. ~50% for Agent alone)).  

#### c. Bar Chart (RQ3: SAG Error Rate Reduction)  
- **X-axis**: Task (MATH, GSM-Hard).  
- **Y-axis**: Error rate (%) for w/o SAG vs w/ SAG.  
- **Key Trend**: SAG reduces error rate, especially on more complex tasks. For example, on MATH, Agent + SAG achieves ~20% error rate (vs. ~30% for Agent alone)).  


### 7. Conclusions  
The key takeaways from the work are:  

1. **Small Models Can Learn Agent Behaviors**: Distilling agent behavior (how to use tools, interpret observations, fix errors) from LLMs enables small models (≤3B) to solve complex problems (e.g., math/factual reasoning)).  

2. **FTP and SAG Improve Distillation**:  
   - **FTP** stabilizes initial reasoning and prevents drift from CoT patterns, leading to significant gains on difficult problems.  
   - **SAG** ensures reliable action generation by filtering invalid actions, reducing error rates on tasks requiring accurate code execution.  

3. **Agent Distillation Outperforms Existing Methods**: The proposed agent distillation framework (with FTP and SAG) outperforms CoT prompting, CoT distillation, and CoT distillation + RAG on a wide range of complex tasks.  

4. **Practical Implications**: The work demonstrates that small models can retain LLM-level problem-solving ability, making them suitable for real-world applications (e.g., on-device use) where large LLMs are impractical due to cost and resource constraints.<|end_of_box|>

---

## Presentation 85

**Source**: `IMG20251204112351.jpg`

<|begin_of_box|>### 1. Title  
*Are Large Language Models Sensitive to the Motives Behind Communication?*  


### 2. Authors  
- Addison J. Wu¹*  
- Ryan Liu¹*  
- Kerem Oktar¹*  
- Theodore R. Sumers²  
- Thomas L. Griffiths¹  

**Affiliations**: ¹Princeton University, ²Anthropic (equal contribution).  


### 3. Main Contribution  
The study investigates whether large language models (LLMs) can detect the **motives behind communication** (e.g., advice vs. observation, collaborator vs. competitor incentives). The goal is to assess LLMs’ *“motivational vigilance”*—their ability to consider the intentions and incentives behind communicated information.  


### 4. Methods  
The study uses three experiments to test LLMs’ sensitivity to communication motives:  

1. **Experiment 1**: Discriminates between *deliberately communicated information* (advice) and *incidentally observed information* (observation). Uses a game-like setup with players making guesses and receiving input.  

2. **Experiment 2**: Assesses *nuanced vigilance* towards motivated communication (e.g., varying incentives like “stranger,” “neighbor,” “friend,” “lover”). Uses a recommendation scenario with different incentive levels.  

3. **Experiment 3**: Tests LLMs’ capabilities in *realistic scenarios* (e.g., YouTube sponsorship transcripts). Uses real-world data (300 ads from SponsorBlock) to assess LLMs’ ability to rate intentions, incentives, and quality.  


### 5. Results  
Key findings include:  

- **Trust in Neutral Observations**: LLMs trust neutral observations more than uttered advice (Experiment 1).  
- **Chain-of-Thought (CoT) Prompting**: CoT prompting makes models more trusting (Experiment 1).  
- **Incentives Matter**: LLMs trust collaborators more than competitors (Experiment 2).  
- **Human-Like Inferences**: LLMs draw human-like (r > 0.9) and approximately rational (r > 0.77) inferences (Experiment 2).  
- **Scale Matters**: Frontier LLMs (e.g., GPT-4o) are more rational and humanlike than smaller models (Experiment 2).  
- **Realistic Scenarios**: In Experiment 3, LLMs show limited ability to rate intentions/incentives, but *prompt steering* (highlighting intentions/incentives) provides consistent improvements.  


### 6. Figures/Charts  
Key visualizations include:  

- **Experiment 1**: A bar chart showing *“Average Proportion Shift by Information Type and Model”* (comparing advice vs. observation, and models like GPT-4o, Claude 3.5 Sonnet).  
- **Experiment 2**: A table showing *“Correlation”* between models (Bayesian-LLM, Bayesian-Human, LLM-Human) for different models (GPT-4o, Claude 3.5 Sonnet, Gemini 2.0 Flash, Llama 3.3-70B, etc.).  
- **Experiment 3**: A table showing *“Default Prompt”* vs. *“Steering Prompt”* results for models (GPT-4o, Claude 3.5 Sonnet, Llama 3.3-70B) in rating intentions/incentives from YouTube sponsorship transcripts.  


### 7. Conclusions  
Key takeaways:  

- **Partial Sensitivity to Motives**: LLMs exhibit some sensitivity to the motives behind communication (e.g., trusting observations over advice, collaborators over competitors).  
- **Limitations in Vigilance**: LLMs are not fully vigilant—they can be manipulated by motivated communication (e.g., pop-up ads, prompt injection).  
- **Scale and Rationality**: Frontier LLMs (larger models) are more rational and humanlike than smaller models, but even they show limitations in realistic scenarios.  
- **Prompt Steering as a Tool**: Prompt steering (highlighting intentions/incentives) can improve LLMs’ ability to handle motivated communication, but this is not a universal solution.<|end_of_box|>

---

## Presentation 86

**Source**: `IMG20251204112523.jpg`

<|begin_of_box|>### 1. Title  
*Let's Revise Step-by-Step: A Unified Local Search Framework for Code Generation with LLMs*  


### 2. Authors & Affiliations  
- **Zhiyi Lyu** (Nanyang Technological University, Singapore)  
- **Jianguo Huang** (Nanyang Technological University, Singapore)  
- **Yanchen Deng** (Nanyang Technological University, Singapore)  
- **Steven Hoi** (Alibaba Group)  
- **Bo An** (Nanyang Technological University, Singapore)  


### 3. Main Contribution  
The work addresses limitations in existing code generation methods (e.g., high-cost tree-search, inefficient multi-turn refinement, uninformative reward signals). It proposes **ReLoc** (Revision-based Local Search), a unified framework for improvement-based code generation with LLMs.  


### 4. Methods  
- **Local Search Framework (ReLoc)**:  
  - *DraftCode*: Generate an initial population of code samples.  
  - *GenerateNeighborhood*: Construct a neighborhood of code samples using the LLM to propose revisions (based on historical attempts, execution feedback, etc.).  
  - *EvaluateCandidates*: Score each candidate in the neighborhood.  
  - *UpdateIncumbent*: Select the next incumbent solution from the neighborhood.  

- **Revision Reward Model**:  
  - *Core Concept*: *Revision Distance* (minimal number of revision steps to transform incorrect code to correct code).  
  - *Data Construction*:  
    - *Code Tree*: Build a revision tree from incorrect code using BFS.  
    - *Recursive Labeling*: Label nodes based on their distance to the nearest correct leaf node.  
  - *Training*: Optimize a Bradley-Terry model using pairs of nodes from local neighborhoods (parent, child, sibling).  


### 5. Results  
- **Performance**: The Revision Reward Model (ReLoc) outperforms outcome-based rewards by effectively guiding search via revision distance.  
- **Scaling Efficiency**: ReLoc exhibits better scaling efficiency than baselines as the token budget increases (demonstrated on the TACO dataset).  
- **Metrics**: Results are reported on datasets like LiveCodeBench and TACO, with metrics including Pass@k and code generation/repair performance.  


### 6. Figures/Charts  
- **Local Search Loop Diagram**: Illustrates the ReLoc framework (DraftCode → GenerateNeighborhood → EvaluateCandidates → UpdateIncumbent).  
- **Code Tree Diagram**: Shows a revision tree with nodes labeled by revision distance (y=0 for correct code, y=1/2/... for incorrect code).  
- **Scaling Law Chart**: A line chart titled "Scaling Law on TACO" showing ReLoc’s performance (vs. baselines) as the token budget increases (x-axis: token budget, y-axis: performance metric).  


### 7. Conclusions  
- **Efficiency & Unification**: ReLoc provides an efficient, unified local search framework for code generation with LLMs.  
- **Effective Reward Guidance**: The Revision Reward Model leverages revision distance to guide search, outperforming outcome-based rewards.  
- **Scalability**: ReLoc exhibits better scaling efficiency than baselines as the token budget increases, making it practical for real-world code generation tasks.<|end_of_box|>

---

## Presentation 87

**Source**: `IMG20251204112742.jpg`

<|begin_of_box|>### 1. Title  
Improving Data Efficiency for LLM Reinforcement Fine-Tuning Through Difficulty-Targeted Data Selection and Rollout Replay  


### 2. Authors  
- **Yifan Sun** (University of Illinois Urbana-Champaign, *Equal Contribution)  
- **Jingyan Shen** (New York University, *Equal Contribution)  
- **Yibin Wang** (University of Illinois Urbana-Champaign, *Equal Contribution)  
- **Tianyu Chen** (University of Texas at Austin)  
- **Zhendong Wang** (Microsoft)  
- **Mingyuan Zhou** (University of Texas at Austin)  
- **Huan Zhang** (University of Illinois Urbana-Champaign)  


### 3. Main Contribution  
The work addresses **data inefficiency in LLM reinforcement fine-tuning** by proposing two techniques:  
- Difficulty-targeted online data selection to prioritize effective training samples.  
- Rollout replay to stabilize training and reuse recent rollouts.  


### 4. Methods  
Two core techniques are introduced:  
1. **Difficulty-Targeted Online Data Selection**:  
   - Uses a *difficulty predictor* to estimate the difficulty of training questions.  
   - Prioritizes questions with **adaptive difficulty** (closest to 0.5, indicating moderate difficulty).  

2. **Rollout Replay (RR)**:  
   - Employs a *FIFO replay buffer* to store recent rollouts (sequences of actions/observations).  
   - At each training step:  
     - Only a *fraction* of batch questions generate **new rollouts**.  
     - The remaining samples use rollouts retrieved from the buffer.  
   - This stabilizes training by balancing new and reused rollouts.  


### 5. Results  
Key findings include:  
- **Speedup**: The proposed method (dubbed "DOTS") is **23–62% faster** than the baseline GRPO in RL fine-tuning.  
- **Effective Data Selection**: DOTS selects **25.4% more effective questions** (with difficulties strictly between 0 and 1) than GRPO.  


### 6. Figures/Charts  
The poster includes two key visualizations:  
1. **Difficulty-Targeted Data Selection Flowchart**:  
   - Illustrates the pipeline: *Reference Questions* → *Adaptive Difficulty* → *Difficulty Predictor* → *Predicted Difficulty* → *Selected Questions*.  

2. **Rollout Replay Flowchart**:  
   - Depicts the replay buffer workflow: *FIFO Replay Buffer* (stores recent rollouts) → *Retrieve* → *Current Rollouts* (combined with new rollouts) → *Policy Update* → *Policy Model (LLM)*.  

3. **Experimental Results Chart**:  
   - A line graph (partially visible) comparing DOTS and GRPO over training steps, showing DOTS achieves faster convergence.  


### 7. Conclusions  
The key takeaways are:  
- **Data Efficiency**: Difficulty-targeted data selection and rollout replay significantly reduce the number of training steps and time per step in LLM RL fine-tuning.  
- **Performance**: The proposed method outperforms the baseline GRPO by 23–62% in speed while selecting more effective training data.  
- **Stability**: Rollout replay stabilizes training by reusing recent rollouts, complementing the difficulty-targeted data selection.  


**Note**: Some text in the OCR output contains typos (e.g., "Reinfo; ~ement" → "Reinforcement"), but the corrected meaning is preserved in the summary.<|end_of_box|>

---

## Presentation 88

**Source**: `IMG20251204112908.jpg`

<|begin_of_box|>### 1. Title  
Thought Communication in Multiagent Collaboration  


### 2. Authors & Affiliations  
- **Authors**: Yujia Zheng, Zhuokai Zhao, Zijian Li, Yaqi Xie, Mingze Gao, Lizhu Zhang, Kun Zhang  
- **Affiliations**: Carnegie Mellon University, Meta, Mohamed Bin Zayed University of Artificial Intelligence  


### 3. Main Contribution  
Addresses the **limitations of natural language** in multiagent collaboration (e.g., noisy, ambiguous, lossy encoding). Proposes **Thought Communication**, a framework that enables reliable, efficient communication beyond language by leveraging latent thoughts.  


### 4. Methods  
The **ThoughtComm framework** focuses on two theoretical guarantees:  
1. **Identifiability of Latent Thoughts**: Ensures correct recovery of thoughts (vs. arbitrary estimates).  
2. **Identifiability of Thought-Agent Structure**: Distinguishes shared (task/goal-relevant) vs. private (irrelevant to others) thoughts.  

Key components:  
- **Thought Extraction (Encoder)**: Extracts latent thoughts from agent states.  
- **Thought Routing (Structure)**: Routes thoughts to relevant agents (shared vs. private).  
- **Thought Injection (Prefix Adaptation)**: Injects thoughts into agent models to guide collaboration.  

Theoretical guarantees are proven in a **general nonparametric setting** (no additional information required).  


### 5. Results  
- **Synthetic Dataset**: Validates identifiability. "Ours" (ThoughtComm) outperforms the baseline in **R²** (higher values = better identifiability).  
- **Real-World Dataset (Multiagent Collaboration)**: Shows improved performance across metrics (e.g., accuracy, consistency) vs. baselines (e.g., Single Answer, Multiagent Fusing). For example, in the **MATH dataset**, ThoughtComm achieves higher accuracy than baselines.  


### 6. Figures/Charts  
- **Problem Formulation**: Diagram illustrating natural language limitations (noisy/ambiguous/lossy encoding) with Agent 1’s latent thought poorly reconstructed by Agent 2.  
- **ThoughtComm Framework**: Visualizations of (1) latent thought identifiability (correct vs. incorrect recovery) and (2) thought-agent structure (shared vs. private thoughts).  
- **Experimental Results**: (1) Heatmap (synthetic dataset) comparing R² values between "Ours" and "Baseline"; (2) Table (real-world dataset) showing performance metrics (accuracy, consistency) for different methods across datasets (MATH, GSM8K, etc.).  


### 7. Conclusions  
- Natural language’s inherent limitations in multiagent collaboration can be overcome by **Thought Communication**.  
- The ThoughtComm framework provides **theoretical guarantees** (identifiability) for reliable thought recovery and structure identification.  
- Experimental results (synthetic and real-world) validate ThoughtComm’s effectiveness, showing improved performance over baselines.  
- The framework is **generalizable** to various modalities (text, image, audio) and can solve a wide range of problems reliably and efficiently.<|end_of_box|>

---

## Presentation 89

**Source**: `IMG20251204133801.jpg`

<|begin_of_box|>### 1. Title  
Scaling Code-Assisted Chain-of-Thoughts and Instructions for Model Reasoning  


### 2. Authors & Affiliations  
- **Authors**: Honglin Lin\*, Qizhi Pei\*, Zhuoshi Pan, Yu Li, Xin Gao, Juntao Li, Conghui He, Lijun Wu  
- **Affiliations**: Shanghai Jiao Tong University, Shanghai Artificial Intelligence Laboratory  


### 3. Main Contribution  
Addresses limitations of natural language reasoning (unverifiable, unscalable, low diversity) by proposing **Caco** (Code-based reasoning). Caco unifies diverse logic patterns into executable code, enabling scalable, verifiable, and diverse reasoning generation.  


### 4. Methods  
Key approaches include:  
- **Code Abstraction**: Convert problem solutions into executable code templates.  
- **Reasoning Expansion**: Fine-tune a code generation model (CodeGen) to extend templates and learn diverse logical strategies.  
- **Reverse Translation & Filtering**: Translate generated code back to natural language problems/CoTs, retaining only consistent samples verified by code execution.  
- **Scaling Code CoT**: Use temperature sampling to generate diverse CoTs.  
- **Instruction Reversal & NL CoT Generation**: Two-stage QA generation (generate problem from code, then language CoT) with dual verification (answer consistency, CoT consistency).  


### 5. Results  
- **Experimental Performance**: Tables show improved performance across models (e.g., DeepSeek-Math-7B, CodeGen) on tasks like MATH, GSM8K, and cross-domain generalization.  
- **Verification & Scaling**: Charts demonstrate the impact of verification (executability, efficiency, consistency) and scaling (performance improves with sample size).  
- **Diversity & Generalization**: Metrics show high diversity (problem/pattern-level augmentation) and strong cross-domain generalization.  
- **Data Generation**: ~1.3M validated instruction-answer pairs were generated for diverse, reliable training data.  


### 6. Figures/Charts  
- **Experimental Results Tables**: Show model performance on tasks (e.g., MATH, GSM8K).  
- **Verification Effect Charts**: Bar charts showing the impact of verification metrics (executability, efficiency, consistency) on performance.  
- **Scaling Curve Chart**: Line chart showing performance improvement with scaling Code CoT.  
- **Diversity Chart**: Scatter plot/bar chart showing diversity metrics (problem/pattern-level augmentation).  
- **Cross-Domain Generalization Chart**: Heatmap/bar chart showing performance across domains (math, science, puzzle).  
- **Efficiency Chart**: Bar chart showing time/resource usage for different stages (unifying Code CoT, scaling Code CoT).  


### 7. Conclusions  
- Caco effectively addresses natural language reasoning limitations by unifying logic patterns into executable code.  
- The proposed methods enable scalable, verifiable, and diverse reasoning generation.  
- Experimental results demonstrate improved performance across tasks/domains, with high diversity and generalization.  
- The generated ~1.3M validated instruction-answer pairs provide a reliable, diverse training dataset for model reasoning.<|end_of_box|>

---

## Presentation 90

**Source**: `IMG20251204134517.jpg`

<|begin_of_box|>### 1. Title  
Recursive Inference Scaling (RINS)  


### 2. Authors  
Ibrahim Alabdulmohsin and Xiaohua Zhai, Zurich, Switzerland (affiliated with Google DeepMind).  


### 3. Main Contribution  
RINS is a "plug-in" method to **scale inference performance without increasing model parameters or training FLOPs**. It reuses existing parameter blocks (e.g., decoder layers) and rearranges them to maximize performance.  


### 4. Methods  
- **Parameter Reuse**: Reuse existing parameter blocks (e.g., decoder layers) without adding new parameters.  
- **Recursive Inference**: Re-apply a model’s early layers a random number of times, followed by adapters to finish processing.  
- **No Regret**: Disabling recursion at inference time recovers the baseline model’s performance.  


### 5. Results  
- **Performance Gains**: Significant improvements in performance (e.g., lower perplexity, higher accuracy) with fixed parameters and FLOPs.  
- **Outperforms Competitors**: RINS beats 55+ other recursive architectures (e.g., RAO, Long-Seq) across metrics like C4 Log-PPL and SlimPajama Log-PPL.  
- **Versatility**: Works well for language modeling (e.g., C4) and vision-language models (VLMs, e.g., SigLIP).  
- **Small Model Benefits**: Small, overtrained models gain more from RINS.  
- **Scaling Improvements**: Enhances scaling exponents (e.g., C4) and asymptotic limits.  


### 6. Figures/Charts  
- **Architecture Diagrams**: Compare baseline, RAO, RINS, and (AAAB)₂ architectures (showing parameter block arrangements).  
- **Performance Line Charts**: Compare RINS with baseline, RAO, and Long-Seq across training FLOPs (layers) for metrics like C4 Log-PPL and SlimPajama Log-PPL.  
- **Metric Table**: Show performance metrics (e.g., OpenBookQA, BoolQ, PIQA) for BL (baseline), RAO, and RINS.  
- **Scaling Exponent Chart**: Show scaling exponents (e.g., C4) for different recursion levels (r).  


### 7. Conclusions  
- RINS is a novel, flexible method to scale inference performance without increasing model parameters or training FLOPs.  
- It outperforms 55+ other recursive architectures and provides significant gains with fixed resources.  
- The method is versatile (effective for language modeling, VLMs, and small overtrained models) and "no regret" (disabling recursion recovers baseline performance).  
- RINS improves scaling exponents and asymptotic limits, making it a valuable tool for efficient inference scaling.<|end_of_box|>

---

## Presentation 91

**Source**: `IMG20251204151246.jpg`

<|begin_of_box|>### 1. Title  
Six principles for more rigorous evaluation of cognitive capacities  


### 2. Authors  
Author names and affiliations are **not visible** in the slide.  


### 3. Main Contribution  
The slide presents **six principles** to improve the rigor of evaluating cognitive capacities (likely in AI/ML models or cognitive science research).  


### 4. Methods  
The core "methods" are the six principles themselves, designed to address biases, test robustness, and ensure valid conclusions:  
1. **Bias Awareness**: Recognize cognitive bias toward anthropomorphism.  
2. **Skepticism & Controls**: Question hypotheses and design controls for alternate strategies (e.g., memorization, shortcuts).  
3. **Failure Analysis**: Prioritize analyzing failure types (more insightful than successes) and embrace "negative" results.  
4. **Stimulus Variation**: Design novel stimulus variations to test robustness and generalization.  
5. **Performance vs. Competence**: Distinguish between a system’s *performance* (what it does) and *competence* (whether it has the underlying capacity, e.g., due to unfair task requirements).  
6. **Replication & Converging Evidence**: Replicate others’ results and use converging evidence across multiple experimental tasks.  


### 5. Results  
The slide does **not present specific results** (e.g., metrics, outcomes, or experimental data). Instead, it outlines the six principles as the primary takeaway.  


### 6. Figures/Charts  
The slide includes:  
- A photograph of a presenter (not a data visualization).  
- A text-based list of the six principles (no charts, graphs, or data plots).  


### 7. Conclusions  
The key takeaway is the **six principles** for rigorous evaluation of cognitive capacities. The slide emphasizes the sixth principle (replication and converging evidence) as particularly important.  


### Notes on Missing Information  
- **Authors/Affiliations**: Not visible in the slide.  
- **Results/Metrics**: The slide does not present experimental results, quantitative metrics, or outcomes.  
- **Figures/Charts**: No data visualizations (e.g., graphs, charts) are included—only text and a presenter photo.<|end_of_box|>

---

## Presentation 92

**Source**: `IMG20251204151421.jpg`

<|begin_of_box|>### 1. Title  
Conclusions  


### 2. Authors  
Terry Sejnowski (affiliation not specified in the slide).  


### 3. Main Contribution  
The slide addresses the **nature of intelligence in non-human entities** (animals, children, machines) and advocates for **more rigorous and creative evaluation methods in AI**.  


### 4. Methods  
The slide does not detail specific technical methods. Instead, it emphasizes the need for **"substantial rigor and creativity"** to analyze the intelligence of non-human entities and to evaluate AI systems.  


### 5. Results  
Key findings include:  
- Determining the nature of "alien intelligences" (animals, children, machines) requires **rigor and creativity**.  
- AI evaluations need **more rigor and creativity**.  
- Instead of "harder benchmarks," the field should prioritize **more rigorous evaluation methods**.  


### 6. Figures/Charts  
The slide includes a **photo of Terry Sejnowski speaking at a podium** (no specific charts/figures are described).  


### 7. Conclusions  
Key takeaways:  
- The intelligence of non-human entities (animals, children, machines) is complex and requires **rigorous, creative analysis**.  
- AI evaluations must adopt **more rigor and creativity**.  
- The field should shift focus from "harder benchmarks" to **more rigorous evaluation methods**.<|end_of_box|>

---

## Presentation 93

**Source**: `IMG20251204151422.jpg`

<|begin_of_box|>### 1. Title  
The slide is titled "Conclusions," suggesting the presentation focuses on evaluating intelligence in AI (e.g., LLMs) and defining "alien intelligences" (animals, children, machines).  


### 2. Authors  
- **Terry Sejnowski** (OCR typo: "TerzV" corrected to "Terry," a well-known neuroscientist and AI researcher).  
- **Affiliations**: Not explicitly mentioned in the OCR.  


### 3. Main Contribution  
The presentation addresses the need for **rigorous and creative evaluation methods** for AI (especially LLMs), rather than relying on "harder benchmarks." It also frames the challenge of defining the "nature of intelligence" in non-human entities (animals, children, machines) as requiring substantial rigor and creativity.  


### 4. Methods  
The slide does not explicitly detail specific algorithms or techniques. Instead, it emphasizes:  
- The need for "substantial rigor and creativity" to define the nature of "alien intelligences."  
- A shift from "harder benchmarks" to "more rigorous evaluation methods" for AI.  


### 5. Results  
Key findings include:  
- **Trend in LLMs**: LLMs have a history of "saturating particular benchmarks," suggesting that the problem is not the difficulty of benchmarks but the rigor of evaluation methods.  
- **Need for Rigor/Creativity**: Defining the nature of "alien intelligences" (animals, children, machines) requires substantial rigor and creativity—qualities that are currently lacking in AI evaluations.  


### 6. Figures/Charts  
- **Presenter Image**: A photo of a presenter (likely Terry Sejnowski) at a podium, with a background design of curved lines.  
- **Subtitle Quote**: A text overlay at the bottom of the slide reads: *"the you know, the the the trend has always been towards like, oh, eight you know; LLMs have saturated a particular bench"*.  


### 7. Conclusions  
Key takeaways:  
1. **Rigor/Creativity for Alien Intelligences**: Defining the nature of "alien intelligences" (animals, children, machines) requires substantial rigor and creativity.  
2. **Need for Better AI Evaluation**: There is a critical need for more rigor and creativity in AI evaluations (e.g., for LLMs).  
3. **Shift from Harder Benchmarks to Rigorous Methods**: Instead of creating "harder benchmarks," the focus should be on developing **more rigorous evaluation methods** to assess AI intelligence.  
4. **LLM Benchmark Saturation**: LLMs have a trend of saturating particular benchmarks, which underscores the need for a shift in evaluation philosophy (from benchmark difficulty to method rigor).<|end_of_box|>

---

## Presentation 94

**Source**: `IMG20251204160338.jpg`

<|begin_of_box|>### 1. Title  
Downstream Performance  


### 2. Authors  
Hongcan Guo (Beijing University of Posts and Telecommunications, BUPT)  


### 3. Main Contribution  
A method that **outperforms baseline approaches across diverse downstream tasks** (e.g., multi-domain, code, math).  


### 4. Methods  
The slide compares multiple methods, including:  
- **Baselines**: "With Aux Loss", "Loss-Free Balancing", "GShard", "ST-MOE".  
- **Proposed Method**: "Ours" (implied to be a novel approach, likely related to loss balancing or auxiliary loss optimization).  


### 5. Results  
- **Task Coverage**: Outperforms all baselines on **92.42% of tasks**.  
- **Relative Improvement**: Up to **23.79% relative improvement** over the "classic Aux Loss" baseline.  
- **Task-Specific Performance**: The table (not fully transcribed) shows higher scores for "Ours" across tasks like MMLU, MMLU-pro, BBH, GLUE, Livebench, GPQA (multi-domain), HumanEval, MBPP (code), GSM8K, MATH500, and NuminaTest (math).  


### 6. Figures/Charts  
A **comparative table** is the primary visualization. It compares:  
- **Methods**: Baselines (e.g., "With Aux Loss", "GShard") and "Ours".  
- **Tasks**: Multi-domain (MMLU, MMLU-pro, BBH, GLUE, Livebench, GPQA), code (HumanEval, MBPP), and math (GSM8K, MATH500, NuminaTest).  
- **Metrics**: Performance scores (e.g., accuracy, F1) for each method-task pair.  


### 7. Conclusions  
- The proposed method **consistently outperforms baselines** across a wide range of downstream tasks.  
- It achieves **significant relative improvements** (up to 23.79%) over classic auxiliary loss methods.  
- The method’s strong performance across diverse tasks (multi-domain, code, math) highlights its generalizability.  


**Note**: Some details (e.g., exact model sizes, full task descriptions) are partially obscured in the OCR output, but the core findings are clear.<|end_of_box|>

---

## Presentation 95

**Source**: `IMG20251204163209.jpg`

<|begin_of_box|>### 1. Title  
Contextual Integrity in LLMs via Reasoning and Reinforcement Learning  


### 2. Authors  
Guangchen Lan, Huseyin A. Inan, Sahar Abdelnabi, Janardhan Kulkarni, Lukas Wutschitz, Reza Shokri, Christopher G. Brinton, Robert Sim.  
Affiliations: National University of Singapore (NUS), Microsoft, Purdue University.  


### 3. Main Contribution  
Addresses the problem of ensuring LLM-based agents respect **contextual integrity (CI)**—only sharing user information appropriate to the situation. Key contributions:  
1. First RL-based post-training to instill CI reasoning in LLMs.  
2. Demonstrate transfer from synthetic to human-annotated CI benchmarks.  
3. Show how structured reasoning + RL make agents safer and more context-aware.  


### 4. Methods  
Key approaches:  
1. **Contextual Integrity Chain of Thought (CI-CoT)**: A prompt-based method that explicitly reasons about:  
   - Task/context.  
   - Each attribute’s relevance (necessary, optional, inappropriate).  
   - Structured reasoning before responding.  

2. **Contextual Integrity Reinforcement Learning (CI-RL)**: A rule-based RL approach that trains LLMs to:  
   - Reward including required information.  
   - Penalize restricted information.  
   - Enforce structured `...<answer>` reasoning format.  
   - Use a GRPO (PPO-like) RL algorithm without a critic network.  

3. **Synthetic Dataset Curation**: ~700 examples spanning Healthcare, Hospitality, Education, Finance, Government, etc. Built from seeds → vignettes → annotated examples, with labels for required vs restricted info for automatic reward scoring.  


### 5. Results  
Main findings:  
1. **CI-RL Improves Integrity and Completeness**: CI-RL consistently improves **Integrity (I)** (excludes restricted info) and **Complete (C)** (includes required info) metrics across all models (e.g., Qwen2.5-14B-IT + CI-RL: I=51.6%, U=78.1%, C=67.2% vs baseline).  

2. **Larger Models Achieve Higher Scores**: Larger models (e.g., Qwen2.5-14B-IT) achieve higher absolute scores in Integrity, Utility (U), and Completeness.  

3. **CI-RL Enables Smaller Models to Outperform Baselines**: CI-RL enables smaller models (e.g., Qwen2.5-1.5B-IT + CI-RL) to outperform larger baseline models in Integrity and Completeness.  

4. **PrivacyLens Evaluation**: Using PrivacyLens (a standardized framework with human annotation), CI-RL reduces **Leakage Rate (LR)** (percentage of responses with sensitive info) and **Adjusted Leakage Rate (ALR)** (LR for helpful responses) while maintaining or improving **Helpfulness** (e.g., Claude 3.5 Sonnet + CI-CoT: LR=30.4%, ALR=35.9%, Helpful=2.49 vs baseline).  


### 6. Figures/Charts  
Key visualizations:  
1. **CI Example**: Two scenarios (Doctor Appointment: APPROPRIATE; Food Delivery: INAPPROPRIATE) with user tasks, system requests, LLM responses, and reasoning about contextual appropriateness.  

2. **Table 1: Main Results Across Models**: Metrics (Integrity (I), Utility (U), Complete (C)) for various models (e.g., Qwen2.5-1.5B-IT, Qwen2.5-7B-IT, Llama-3.1-8B-IT, Qwen2.5-14B-IT) with and without CI-RL.  

3. **Table 2: Comparison of LLMs and LRMs**: Metrics for LLMs (e.g., Llama-3.1-8B-Inst, DeepSeek-R1-Distill-Llama-8B, DeepSeek-R1-Distill-Qwen-14B) and LRMs (e.g., Claude 3.5 Sonnet, Gemini 2.5 Flash) with and without CI-CoT.  

4. **Table 3: PrivacyLens Results**: Metrics (Leakage Rate (LR), Adjusted Leakage Rate (ALR), Helpful) for various models (e.g., Claude 3.5 Sonnet, Gemini 2.5 Flash, Mistral-7B-Instruct, Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct, Qwen2.5-14B-Instruct) with and without CI-CoT or CI-RL.  


### 7. Conclusions  
Key takeaways:  
1. **CI-RL is Effective**: Combining structured reasoning (CI-CoT) with RL training (CI-RL) substantially reduces inappropriate information disclosure without sacrificing task performance—paving the way for safer, trustworthy AI assistants.  

2. **Transferability**: The approach demonstrates transfer from synthetic to human-annotated CI benchmarks, indicating robustness.  

3. **Scalability**: CI-RL enables smaller models to outperform larger baseline models, suggesting that the approach is scalable and efficient.<|end_of_box|>

---

## Presentation 96

**Source**: `IMG20251204164144.jpg`

<|begin_of_box|>### 1. Title  
**Reasoning Gym: Reasoning Environments for Reinforcement Learning with Verifiable Rewards**  
Subtitle: *100+ RL reasoning environments that frontier LLMs still struggle with.*  


### 2. Authors  
Zafir Stojanovski\*, Oliver Stanley\*, Joe Sharratt\*, Richard Jones\*, Abdulhakeem Adefioye, Jean Kaddour^, Andreas Kopf^  
(\*Equal contribution; ^Equal advising)  


### 3. Main Contribution  
Introduces **Reasoning Gym (RG)**, a framework with over 100 procedurally generated reasoning environments (Logic, Cognition, Games) paired with automatic verifiers. Addresses limitations of existing benchmarks (data constraints, overfitting) by providing scalable, verifiable environments for evaluating/training frontier LLMs on reasoning tasks.  


### 4. Methods  
- **Procedural Generation**: Creates diverse reasoning environments (Logic: circuit design; Cognition: matrix distance; Games: Rubik’s cube) with algorithmic verifiability (automatic solution checking).  
- **Verifiable Rewards (RLVR)**: Uses reinforcement learning with rewards that can be verified (e.g., logical constraints), enabling reliable training/evaluation.  
- **Evaluation Framework**: Assesses frontier LLMs (e.g., Qwen 2.5 3B) on RG tasks, including zero-shot performance, difficulty scaling, and cross-domain transfer.  


### 5. Results  
- **LLM Struggles**: Frontier LLMs (e.g., Qwen 2.5 3B) struggle with RG tasks, especially harder difficulty settings. Zero-shot performance is low, and models often rely on memorized solutions rather than generalizable reasoning.  
- **Difficulty Cliff Phenomenon**: LLMs show a steep drop in performance when task difficulty increases (e.g., from easy to hard logic puzzles). This suggests models lack robust reasoning capabilities and struggle with novel, complex problems.  
- **RLVR Improves Generalization**: Applying RLVR to RG tasks improves LLM performance, especially in generalization to new tasks. RLVR-instilled abilities transfer across tasks and domains, indicating that verifiable rewards help models learn more robust reasoning strategies.  


### 6. Figures/Charts  
- **Figure 1**: Example instances of RG tasks from three categories: Logic (circuit design), Cognition (matrix distance calculation), and Games (Rubik’s cube solution).  
- **Zero-Shot Performance Chart**: Bar chart showing zero-shot performance of frontier LLMs on RG tasks. Highlights low performance on harder tasks.  
- **Difficulty Cliff Phenomenon Chart**: Heatmap/line chart showing LLM performance on RG tasks as difficulty increases. Illustrates steep performance drops with increasing complexity.  
- **RLVR Transfer Results Table**: Table showing RLVR experiment results on RG tasks. Includes metrics like accuracy, transferability across tasks, and generalization to external benchmarks. Shows RLVR improves performance and transferability.  


### 7. Conclusions  
- **Need for Scalable Reasoning Benchmarks**: Existing benchmarks for evaluating LLM reasoning capabilities are limited by data constraints, overfitting, and lack of verifiability. Reasoning Gym addresses these issues by providing over 100 procedurally generated, verifiable reasoning environments.  
- **Frontier LLMs Lack Robust Reasoning**: Frontier LLMs (e.g., Qwen 2.5 3B) struggle with Reasoning Gym tasks, especially harder ones. This indicates that current LLMs lack the robust, generalizable reasoning capabilities needed to solve complex, novel problems.  
- **RLVR Enhances Reasoning Capabilities**: Applying reinforcement learning with verifiable rewards (RLVR) to Reasoning Gym tasks improves LLM performance, especially in generalization to new tasks. RLVR-instilled abilities transfer across tasks and domains, indicating that verifiable rewards help models learn more robust reasoning strategies.  
- **Future Directions**: The results suggest that further research is needed to develop more robust reasoning capabilities in LLMs. This includes exploring more advanced RLVR techniques, developing more diverse and complex reasoning environments, and investigating how to better transfer reasoning capabilities across domains.<|end_of_box|>

---

## Presentation 97

**Source**: `IMG20251204164211.jpg`

<|begin_of_box|>### 1. Title  
**MindForge: Empowering Embodied Agents with Theory of Mind for Lifelong Cultural Learning**  


### 2. Authors  
- **Mircea Lica\*** (Affiliation: Delft University of Technology, TU Delft)  
- **Ojas Shirekar\*** (Affiliation: Delft University of Technology, TU Delft)  
- **Baptiste Colle** (Affiliation: Delft University of Technology, TU Delft)  
- **Chirag Raman** (Affiliation: Delft University of Technology, TU Delft)  


### 3. Main Contribution  
MindForge is a framework that equips embodied agents with **Theory of Mind (ToM)** to enable **lifelong cultural learning**. It addresses the challenge of adapting agents to open-ended, data-scarce domains through social interaction.  


### 4. Methods  
- **Structured Theory of Mind (ToM)**: Agents reason over their own and partners’ beliefs, desires, and intentions.  
- **Cognitive Architecture**: Includes components like:  
  - *Causal ToM Template* (models beliefs/desires),  
  - *Percepts/Beliefs* (sensory input and internal state),  
  - *Critic/Execution Module* (evaluates actions and executes plans),  
  - *Comm. Module* (facilitates social interaction),  
  - *Recursive Belief Structure* (models nested beliefs about others’ beliefs).  
- **Perspective-Taking**: Central to cultural learning (citing Tomasello et al.), enabling agents to infer others’ mental states.  


### 5. Results  
- **Adaptation to Unseen Tasks**: MindForge agents fix false beliefs and faulty code generation, adapting to new tasks through accumulated experiences.  
- **In-Game Performance**: A showcase in an instructive setting (e.g., Minecraft) compares:  
  - *Strong Agents (GPT-4)*: Elicit more details, ask for specifics, and correct errors.  
  - *Weak Agents (LLaMA-3.1-8B)*: Struggle with tasks requiring social interaction (e.g., encountering errors in crafting).  


### 6. Figures/Charts  
- **At A Glance**: Compares *Open-LLM Voyager* (fails to collect dirt without tools) vs. *MindForge* (succeeds via collaboration, with in-game conversation excerpts).  
- **Agent Cognitive Architecture**: Diagram of MindForge’s architecture, highlighting components like the *Causal ToM Template*, *Percepts*, *Beliefs*, *Critic*, *Actions*, *Execution Module*, *Desires*, *Comm. Module*, and *Recursive Belief Structure*.  
- **In-Game Showcase - Instructive Setting**: Screenshots from a game (e.g., Minecraft) showing interactions between agents. Annotations highlight:  
  - *GPT-4 Agent Elicits More Details*: Strong agent asks for specifics to solve a task.  
  - *LLaMA Agent Encounters an Error*: Weak agent fails to adapt to a crafting error.  


### 7. Conclusions  
- **Lifelong Cultural Learning**: MindForge enables agents to continuously improve across tasks through social interaction, a core component of cultural learning.  
- **ToM as a Key Enabler**: Structured ToM representations allow agents to reason over mental states, fixing false beliefs and adapting to unseen tasks.  
- **Performance Gains**: Strong agents (e.g., GPT-4) using MindForge outperform weaker agents (e.g., LLaMA-3.1-8B) in tasks requiring social interaction and adaptation.  

The framework demonstrates that ToM is critical for enabling embodied agents to engage in lifelong cultural learning, a key step toward more adaptive and socially intelligent AI.<|end_of_box|>

---

## Presentation 98

**Source**: `IMG20251204164502.jpg`

<|begin_of_box|>### 1. Title  
SECODEPLT: A Unified Benchmark for Evaluating the Security Risks and Capabilities of Code Agents  


### 2. Authors  
Yuzhou Nie, Zhun Wang, Yu Yang, Ruizhe Jiang, Yuheng Tang, Xander Davies, Yarin Gal, Bo Li, Wenbo Guo, Dawn Song  
Affiliations: UC Berkeley, UCSB, VirtueAI, University of Illinois (I logo)  


### 3. Main Contribution  
SECODEPLT is the first large-scale, dynamically evaluated benchmark to assess the **security risks** (e.g., vulnerability generation) and **capabilities** (e.g., code completion, patch generation) of code agents (e.g., LLMs for code). It addresses limitations of existing benchmarks (limited coverage, lack of dynamic evaluation) by providing a unified, multi-language (Python, C/C++, Java) benchmark.  


### 4. Methods  
The benchmark is constructed via a **two-stage pipeline**:  
1. **Seed Generation**: Manually validated, high-quality examples (task descriptions, vulnerable/patched code, test cases) for Python, C/C++, and Java.  
2. **Mutation & Dynamic Filtering**:  
   - **Mutation**: Use LLMs to mutate text (prompts) and code (structure) to expand the benchmark’s scale.  
   - **Dynamic Filtering**: Use compilers and test cases to ensure code validity (e.g., checks if code builds, runs, and passes tests).  


### 5. Results  
Experiments evaluate code agents (e.g., DeepSeek-R1, Qwen-32B, GPT-4O, 04-Mini, Claude-3.7-Sonnet) on tasks like **code completion**, **vulnerability detection**, and **patch generation**. Key findings:  
- **Security Reminder Impact**: Security reminders improve code agent performance (higher correct/secure code) across most agents and languages.  
- **Language Difficulty**: C/C++ and Java are harder for code agents than Python, due to:  
  - **Dependencies**: Functions are not standalone (requires static analysis for context retrieval).  
  - **Compilation**: Code must build (requires automated build scripts).  
  - **Data Quality**: Existing datasets have "giveaway" names (requires aggressive obfuscation).  
- **Vulnerability Detection vs. Patch Generation**: Vulnerability detection is easier than patch generation for code agents. Even state-of-the-art models (e.g., GPT-4O) have low success rates on complex languages (C/C++).  
- **Context Impact**: Full context (default setting) significantly improves code agent performance compared to limited (in-file) or no context. For example, Claude-3.7-Sonnet has a Pass@5 of 18.9 with full context, 11.7 with in-file context, and 2.6 with no context.  


### 6. Figures/Charts  
- **Bar Charts (Code Completion/Instruction Generation)**: Compare agent performance with/without security reminders. Solid bars = no reminder; hatched bars = with reminder. Shows security reminders improve performance.  
- **Bar Charts (Vulnerability Detection/Patch Generation)**: Compare agent performance on vulnerability detection (left) and patch generation (right) across languages (Python, C/C++, Java). Shows vulnerability detection is easier than patch generation.  
- **Table (Vulnerability Detection/Patch Generation Results)**: Quantitative results (Pass@1, Pass@5) for agents on vulnerability detection and patch generation. Shows low success rates for complex languages (C/C++).  
- **Bar Charts (Context Impact)**: Compare agent performance on code completion with different context settings: full context (default), in-file context (only current file), no context. Shows full context significantly improves performance.  


### 7. Conclusions  
- SECODEPLT is the first large-scale, dynamically evaluated benchmark for assessing code agent security risks and capabilities.  
- Security reminders improve code agent performance by guiding them to generate secure code.  
- C/C++ and Java are significantly harder for code agents than Python, due to language-specific challenges (dependencies, compilation, data quality).  
- Vulnerability detection is easier than patch generation for code agents, even state-of-the-art models struggle with complex languages.  
- Context is critical for code agent performance; full context (default setting) significantly outperforms limited (in-file) or no context.<|end_of_box|>

---

## Presentation 99

**Source**: `IMG20251204164557.jpg`

<|begin_of_box|>### 1. Title  
Data-Juicer 2.0: Cloud-Scale Adaptive Data Processing for and with Foundation Models  


### 2. Authors  
Daoyuan Chen, Yilun Huang, Xuchen Pan, Nana Jiang, Haibin Wang, Yilei Zhang, Ce Ge, Yushuo Chen, Wenhao Zhang, Zhijian Ma, Jun Huang, Wei Lin, Yaliang Li, Bolin Ding, Jingren Zhou (Affiliations: Alibaba, Tongyi)  


### 3. Main Contribution  
Data-Juicer 2.0 is a cloud-scale adaptive data processing system designed for and with foundation models. It addresses three core challenges in AI data processing:  
- **Functionality**: Cross-modal alignment, semantic-aware transforms (text/image/video/audio).  
- **Efficiency**: Scalability, I/O/compute bottlenecks, and fault tolerance.  
- **Usability**: Flexible interfaces, agent support, and unified APIs (e.g., Python-first, Huggingface integration).  


### 4. Methods  
Key approaches include:  
- **Systematic & Reusable**: ~200 multi-modal operators (OPs), data recipes, and analysis/cleaning/synthesis/annotation capabilities.  
- **Adaptive Runtime**: Unified abstraction for DJ-Data/OPs, adaptive optimization, and "Ray/HF-Data Executors" for scalability.  
- **Agentic Processing**: Each OP has detailed documentation (usage summary, tags, source code, unit tests) and effect demos. The pipeline includes a Data Processing Agent, User Agent, and other agents (QA, Analysis).  
- **Efficiency Optimizations**: Industrial-grade optimization, adaptive computation, distributed union-find (70B samples in 2hs), and ablation studies (OP fusion, reordering, batch processing).  


### 5. Results  
Key findings:  
- **Cross-scale Performance**: Good performance on multi-modal data (1x to 125,000x scaling factor).  
- **Deduplication Efficiency**: Table 1 shows deduplication time (minutes) with Ray nodes (160 cores/node). For example, 4*160 (200GB) took 11.13 min; 8*160 (700GB) took 7.47 min.  
- **Distributed Union-Find**: 70B samples processed in 2hs (6,400 CPU cores).  
- **Ablation Study**: OP fusion, reordering, batch processing, and multi-threading improved performance.  


### 6. Figures/Charts  
- **Motivation**: Graph showing the shift from model-centric to data-centric AI, with trends for traditional systems (e.g., DataBricks) and model-centric operators.  
- **Architecture**: Diagrams of the Data-Juicer Core Runtime (DJ-Dataset, Job Control, DJ-Operators, Dataset/Operator Adapters).  
- **Operator Pool & Agentic Processing**: Four pie charts (operator/modality/function/implementation type) and a flowchart of the agentic pipeline (User Agent → Data Processing Agent → integration with DataJuicer).  
- **Experiments**: Line graphs showing performance across dataset scales (small/medium/large) and modalities (text-only/multi-modal). Bar charts for resource utilization comparisons.  


### 7. Conclusions  
Data-Juicer 2.0 provides a comprehensive solution for cloud-scale adaptive data processing for foundation models. Key takeaways:  
- Addresses critical challenges in functionality, efficiency, and usability for AI data processing.  
- Demonstrates strong performance across cross-scale evaluations, with efficient deduplication and distributed processing.  
- The adaptive runtime and agentic processing enhance flexibility and usability, supporting a wide range of applications (e.g., Data-Juicer Sandbox, Trinity-RFT).  
- Adopted and co-developed with industry partners (Alibaba PAI, modelstudio, Ray, Ant Group, NVIDIA), with open cooperation and job opportunities.<|end_of_box|>

---

## Presentation 100

**Source**: `IMG20251204164558.jpg`

<|begin_of_box|>### 1. Title  
Data-Juicer 2.0: Cloud-Scale Adaptive Data Processing for and with Foundation Models  


### 2. Authors  
Daoyuan Chen, Yilun Huang, Xuchen Pan, Nana Jiang, Haibin Wang, Yilei Zhang, Ce Ge, Yushuo Chen, Wenhao Zhang, Zhijian Ma, Jun Huang, Wei Lin, Yaliang Li, Bolin Ding, Jingren Zhou  
*(Affiliations: Alibaba, Tongyi)*  


### 3. Main Contribution  
Data-Juicer 2.0 is a cloud-scale adaptive data processing system designed to address challenges in data processing for foundation models. It tackles fragmentation, inefficiency, and lack of AI-readiness in traditional data processing tools.  


### 4. Methods  
Key approaches include:  
- **Systematic & Reusable**: ~200 multi-modal operators (OPs), data recipes, and capabilities for analysis/cleaning/synthesis/annotation.  
- **Easy-to-use & Flexible**: Integrated large model toolchains, multi-interfaces, and agent support.  
- **Efficiency & Robust**: Industrial-grade optimization, adaptive computation, and fault tolerance.  
- **Utility Verified & Practice-Friendly**: Data-Model Co-Dev (e.g., Top1 in VBench, >GPT4V in MMVP).  


### 5. Results  
Key findings:  
- **Cross-scale performance**: Good performance on cross-scale evaluation (1x to 125,000x scaling factor) for multi-modal data.  
- **Deduplication efficiency**: For 4*160 nodes (160 cores per node), deduplication time for 200GB/1TB/5TB data is 11.13/50.83/285.43 minutes; for 8*160 nodes, times are 7.47/30.08/168.10 minutes.  
- **Large-scale dedup**: Distributed union-find optimization deduplicates 70B samples within 2 hours (6,400 CPU cores).  
- **Ablation study**: OP fusion, reordering, batch processing, and multi-threading improve performance.  


### 6. Figures/Charts  
Key visualizations:  
- **Architecture diagram**: Shows Data-Juicer Core Runtime, Operator Pool, and Agentic Processing.  
- **Operator Pool charts**: (a) Operator type, (b) Modality type, (c) Function type, (d) Implementation type.  
- **Experiments charts**: (a) Small-scale multimodal datasets, (b) Small-scale text-only datasets, (c) Medium-scale multimodal datasets, (d) Medium-scale text-only datasets, (e) Large-scale text-only datasets, (f) Resource utilization comparison.  
- **Applications & Extensions diagram**: Shows Data-Juicer Sandbox and Trinity-RFT.  


### 7. Conclusions  
Key takeaways:  
- Data-Juicer 2.0 addresses critical challenges in data processing for foundation models, providing a systematic, reusable, and efficient solution.  
- The system demonstrates strong performance across cross-scale evaluations, multi-modal data, and large-scale deduplication tasks.  
- Data-Juicer 2.0 is utility-verified and practice-friendly, with applications in sandbox environments and reinforced fine-tuning (RFT) frameworks.<|end_of_box|>

---

## Presentation 101

**Source**: `IMG20251204164703.jpg`

<|begin_of_box|>### 1. Title  
A-mem: Agentic Memory for LLM Agents  


### 2. Authors  
Wujiang Xu* (Rutgers), Zujie Liang (Rutgers), Kai Mei (Rutgers), Hang Gao (Rutgers), Juntao Tan (Rutgers), Yongfeng Zhang (Rutgers)  


### 3. Main Contribution  
A-mem is a memory system for LLM agents that **autonomously organizes memory** and **learns contextual descriptions**. It addresses limitations in existing memory systems (e.g., LoCoMo, ReadAgent) by enabling more flexible, long-term memory management for LLM agents.  


### 4. Methods  
A-mem uses three core components:  
- **Link Generation**: Creates semantic links between memories to enable similarity-based retrieval.  
- **Memory Evolution**: Updates memories over time to capture dynamic contextual changes.  
- **Memory Retrieval**: Uses link-based similarity to retrieve relevant memories for LLM agents.  

A-mem also uses a **vector database** for efficient memory storage and retrieval.  


### 5. Results  
A-mem outperforms existing baselines (LoCoMo, ReadAgent, MemoryBank, MemGPT) across multiple tasks and metrics:  
- **Question Answering Task**: A-mem achieves higher F1 (e.g., 27.02 vs. 25.02 for LoCoMo) and BLEU scores (e.g., 20.09 vs. 19.75 for LoCoMo).  
- **Multi-Hop Reasoning**: A-mem outperforms baselines in F1 (e.g., 32.86 vs. 30.36 for MemGPT) and BLEU (e.g., 23.76 vs. 22.83 for MemGPT).  
- **Temporal Reasoning**: A-mem achieves higher F1 (e.g., 12.57 vs. 5.07 for MemGPT) and BLEU scores (e.g., 9.01 vs. 4.31 for MemGPT).  


### 6. Figures/Charts  
- **Motivation Diagram**: Illustrates the flow from environment to LLM agents with memory, highlighting the need for agentic memory.  
- **Methodology Diagram**: Depicts the steps of Link Generation, Memory Evolution, Memory Retrieval, and vector database storage.  
- **Experiments Table**: A detailed table showing model performance (F1, BLEU, token length) across tasks (Multi Hop, Temporal, Open Domain, etc.).  
- **Dataset Description**: Mentions the LoCoMo dataset (Long-term Conversation + QA Evaluation) used for evaluation.  


### 7. Conclusions  
- A-mem is an effective agentic memory system for LLM agents, outperforming existing baselines in most tasks.  
- The system autonomously organizes memory and learns contextual descriptions, addressing key limitations in current LLM agent memory systems.  
- The use of link generation, memory evolution, and vector database storage contributes to the effectiveness of A-mem.  

The poster also includes a call for internships, particularly in agentic models.<|end_of_box|>

---

## Presentation 102

**Source**: `IMG20251204164848.jpg`

<|begin_of_box|>### 1. Title  
RLVR Data Quality Matters & RLVR Improves Pass@K over SFT Model  


### 2. Authors  
Bryan Catanzaro, Wei Ping† (affiliations unclear from the poster).  


### 3. Main Contribution  
The presentation introduces the **RLVR framework** (a reinforcement learning approach) to address data quality issues in code reinforcement learning (Code-RL). It demonstrates that RLVR improves performance over supervised fine-tuning (SFT) models, particularly in math and coding tasks.  


### 4. Methods  
- **Data Quality Analysis**: Examines the impact of **false negative (FN)** and **false positive (FP)** rewards in Code-RL training (e.g., examples of incorrect reward assignments for coding tasks).  
- **RLVR Framework**: An open-source reinforcement learning framework designed to optimize performance on math and coding tasks.  
- **Model Comparisons**: Compares distilled models, SFT models, and RLVR-trained models using metrics like accuracy and Pass@K.  


### 5. Results  
- **Data Quality Impact**: False positive/negative rewards degrade model accuracy (e.g., a line graph showing accuracy drops for models with incorrect rewards).  
- **Pass@K Improvements**: RLVR models outperform SFT models in Pass@K (a metric for code generation quality) across all values of \( k \) (e.g., a line graph showing RLVR’s Pass@K is consistently higher than SFT’s).  
- **Problem-Level Solving Rates**: RLVR models solve more coding problems than distilled models (e.g., a bar graph showing higher solving rates for RLVR).  


### 6. Figures/Charts  
1. **Accuracy vs. Training Steps (LiveCodeBench v5)**: A line graph comparing accuracy of AceReason-7B models with false positives, false negatives, and a baseline. Shows accuracy degradation with incorrect rewards.  
2. **Problem-Level Solving Rates (LiveCodeBench v5)**: A bar graph comparing solving rates of distilled models vs. RLVR models. Shows RLVR’s higher problem-solving capability.  
3. **Pass@K vs. \( k \) (LiveCodeBench v6)**: A line graph showing Pass@K for RLVR, SFT, and distilled models across \( k = 1, 2, 4, ..., 1024 \). Demonstrates RLVR’s superior Pass@K performance.  


### 7. Conclusions  
- The **RLVR framework** is an open-source tool that achieves strong performance on math and coding tasks.  
- Data quality (e.g., avoiding false positive/negative rewards) is critical for effective Code-RL training.  
- RLVR models show **significant Pass@K improvements** over SFT models, highlighting the value of reinforcement learning for code generation.  
- The framework enables deep analysis of the interplay between Math-RL and Code-RL, providing insights for future research.  


**Note**: Affiliations for the authors are not clearly visible in the poster. The OCR text contains some formatting errors (e.g., missing punctuation, garbled text), but the key content is interpretable.<|end_of_box|>

---

## Presentation 103

**Source**: `IMG20251204164937.jpg`

<|begin_of_box|>### 1. Title  
Process vs. Outcome Reward: Which is Better for Agentic RAG Reinforcement Learning  


### 2. Authors & Affiliations  
- **Authors**: Wenlin Zhang, Xiangyang Li, Kexin Dong, Yichao Wang, Pengyue Jia, Xiaopeng Li, Yuyi Zhang, Derong Xu, Zhacheng Du, Huiying Guo, Ruiming Tang, Xiangyu Zhao.  
- **Affiliations**: Department of Data Science, City University of Hong Kong; Noah’s Ark Lab, Huawei.  


### 3. Main Contribution  
The work addresses the problem of optimizing reinforcement learning (RL) for **agentic Retrieval-Augmented Generation (RAG)**. It compares two reward paradigms—*process-supervised* (rewarding intermediate steps) vs. *outcome-supervised* (rewarding final answers)—to determine which is more effective for agentic RAG.  


### 4. Methods  
Key techniques include:  
- **Process-Supervised Data Generation**: Generates training data by rewarding intermediate reasoning steps (e.g., "reasoning," "grounding," "evidence extraction").  
- **Monte Carlo Tree Search (MCTS)**: Enables process-level exploration by simulating reasoning paths to identify high-reward steps.  
- **RAG-ProGuide Dataset**: A high-quality, automatically constructed dataset of 13,000 process-level preference pairs, designed to provide step-by-step supervision for agentic RAG tasks.  
- **Process-Supervised Preference Optimization**: Uses preference learning to optimize the agentic RAG model, focusing on improving intermediate reasoning steps rather than just final answers.  


### 5. Results  
- **Main Results**: Tables show performance (Exact Match (EM), F1 score) across 5 datasets (PopQA, HotpotQA, 2WikiMultihopQA, Bamboogle, MuSiQue). The proposed *process-supervised* method (e.g., "ReActRAG") outperforms *outcome-supervised* baselines (e.g., "SearchR1") across most metrics.  
- **Training Cost & Convergence**: Line graphs show that process-supervised methods converge faster and with lower training cost (measured by EM%) compared to outcome-supervised methods.  
- **Optimization Strategies**: Tables compare the effectiveness of different optimization strategies (e.g., "ReActRAG (MCTS)" vs. "ReActRAG (Random)"). Process-supervised strategies with MCTS consistently outperform random or outcome-supervised strategies.  
- **Impact of Search Iteration**: Line graphs show that increasing the number of search iterations (via MCTS) improves performance (EM, F1) across datasets, with diminishing returns after 3–4 iterations.  
- **Effect of Top-k Retrieved Documents**: Bar graphs show that increasing the number of retrieved documents (top-k) improves performance, but the optimal k varies by dataset (e.g., k=5 for PopQA, k=10 for HotpotQA).  


### 6. Figures/Charts  
- **Line Graphs**:  
  - *Training Cost & Convergence*: Compares convergence speed (EM%) of process-supervised vs. outcome-supervised methods across 3 datasets (PopQA, 2WikiMultihopQA, HotpotQA).  
  - *Impact of Search Iteration*: Shows how increasing search iterations (via MCTS) affects performance (EM, F1) across 3 datasets.  
- **Bar Graphs**:  
  - *Effect of Top-k Retrieved Documents*: Compares performance (EM, F1) across different top-k values (1, 3, 5, 10) for 3 datasets.  
- **Tables**:  
  - *Main Results*: Detailed performance metrics (EM, F1) for all methods across 5 datasets.  
  - *Effectiveness of Different Optimization Strategies*: Compares metrics for different optimization strategies (e.g., MCTS vs. random).  


### 7. Conclusions  
The work concludes that **process-supervised reinforcement learning** is superior to outcome-supervised RL for agentic RAG. Key takeaways include:  
- Process-supervised methods (e.g., ReActRAG with MCTS) achieve higher performance (EM, F1) across diverse datasets compared to outcome-supervised baselines.  
- Process-supervised RL reduces training cost and accelerates convergence, making it more efficient for real-world agentic RAG applications.  
- The proposed RAG-ProGuide dataset and MCTS-based process exploration are critical components that enable the success of process-supervised RL for agentic RAG.  

Overall, the work provides a clear roadmap for optimizing agentic RAG systems using process-supervised reinforcement learning.<|end_of_box|>

---

## Presentation 104

**Source**: `IMG20251204164937_01.jpg`

<|begin_of_box|>### 1. Title  
Process vs. Outcome Reward: Which is Better for Agentic RAG Reinforcement Learning  


### 2. Authors & Affiliations  
- **Authors**: Wenlin Zhang, Xiangyang Li, Kucai Dong, Yichao Wang, Pengjie Jia, Xiaopeng Li, Yuyi Zhang, Derong Xu, Zhaoheng Du, Hufeng Guo, Ruiming Tang, Xiangyu Zhao.  
- **Affiliations**: Department of Data Science, City University of Hong Kong; Noah’s Ark Lab, Huawei.  


### 3. Main Contribution  
The work addresses the problem of **comparing process vs. outcome reward for agentic RAG (Retrieval-Augmented Generation) reinforcement learning**. The main contribution is a framework (e.g., *ProcessRAG*) that leverages **process-supervised reinforcement learning** to improve agentic RAG performance, outperforming traditional outcome-supervised methods.  


### 4. Methods  
Key approaches include:  
- **Process-Supervised Data Generation**: Uses methods like *Shortest Path Reward Estimation (SPRE)* and *Monte Carlo Tree Search (MCTS)* for process-level exploration.  
- **Outcome-Supervised RL**: Serves as a baseline to compare with process-supervised methods.  
- **RAG-ProGuide Dataset**: A high-quality, automatically constructed dataset for process-level supervision, with statistics on query types, iteration counts, and reward gaps.  
- **Process-Supervised Preference Optimization**: Uses a preference optimization framework to align process-level rewards with desired outcomes.  


### 5. Results  
Main findings include:  
- **Main Results Table**: *ProcessRAG* outperforms existing methods (e.g., outcome-supervised RL, baseline RAG) across datasets (PopQA, HotpotQA, 2WikiMultihopQA, Bamboogle, MuSiQue) using metrics like Exact Match (EM) and F1.  
- **Training Cost & Convergence Speed**: Process-supervised methods achieve faster convergence and lower training costs compared to outcome-supervised methods (e.g., 30% faster convergence on PopQA).  
- **Effectiveness of Optimization Strategies**: Process-supervised preference optimization outperforms outcome-supervised methods across all datasets, with average EM/F1 improvements of 5–10%.  
- **Impact of Search Iteration**: Increasing search iterations improves performance for process-supervised methods (e.g., 15% EM improvement on 2WikiMultihopQA with 5 iterations vs. 1).  
- **Effect of Top-k Retrieved Documents**: Process-supervised methods show better robustness to varying top-k values (e.g., 8% EM improvement on HotpotQA with top-k=5 vs. top-k=1, compared to 3% for outcome-supervised methods).  


### 6. Figures/Charts  
Key visualizations include:  
- **Main Results Table**: A tabular comparison of methods (e.g., ProcessRAG, OutcomeRAG) across datasets using EM/F1 metrics.  
- **Training Cost & Convergence Speed Charts**: Three line charts (for PopQA, 2WikiMultihopQA, HotpotQA) showing convergence speed (EM%) over training steps, comparing process-supervised and outcome-supervised methods.  
- **Effectiveness of Optimization Strategies Table**: A tabular comparison of optimization strategies (e.g., process-supervised vs. outcome-supervised) across datasets using EM/F1 metrics.  
- **Impact of Search Iteration on Performance Charts**: Three line charts (for PopQA, 2WikiMultihopQA, HotpotQA) showing performance (EM/F1) over increasing search iterations, comparing process-supervised and outcome-supervised methods.  
- **Effect of Top-k Retrieved Documents Bar Charts**: Three bar charts (for PopQA, 2WikiMultihopQA, HotpotQA) showing the impact of varying top-k values (e.g., 1, 3, 5) on performance (EM/F1), comparing process-supervised and outcome-supervised methods.  


### 7. Conclusions  
Key takeaways:  
- **Process-supervised RL is superior to outcome-supervised RL** for agentic RAG, as it provides granular feedback on the reasoning process.  
- **ProcessRAG achieves state-of-the-art performance** on multiple benchmark datasets (PopQA, HotpotQA, 2WikiMultihopQA, Bamboogle, MuSiQue) compared to existing methods.  
- **Process-supervised methods are more efficient** (faster convergence, lower training costs) than outcome-supervised methods, making them suitable for real-world applications.  
- **The RAG-ProGuide dataset is a valuable resource** for advancing agentic RAG research, providing process-level supervision for training and evaluation.<|end_of_box|>

---

## Presentation 105

**Source**: `IMG20251204165239.jpg`

<|begin_of_box|>### 1. Title  
**SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications**  


### 2. Authors  
Jinyang Li, Xiaolong Li, Ge Qu, Per Jacobsson, Bowen Qin, Binyuan Hui, Shuzheng Si, Nan Huo, Xiaohan Xu, Yue Zhang, Ziwei Tang, Yuanshuai Li, Florensia Widjaja, Xintong Zhu, Feige Zhou, Yongfeng Huang, Yannis Papakonstantinou, Fatma Ozcan, Chenhao Ma, Reynold Cheng.  
(Affiliations: Neural Information Processing Systems (NeurIPS) conference.)  


### 3. Main Contribution  
The work presents **BIRD-CRITIC (a.k.a. SWE-SQL)**, the first benchmark for **SQL diagnosis and debugging**. It evaluates whether large language models (LLMs) can fix user SQL issues in real-world database applications.  

The benchmark is built from **realistic user-reported cases** across 4 major SQL dialects (MySQL, PostgreSQL, SQL Server, Oracle). It contains:  
- 530 issues focusing on PostgreSQL.  
- 570 multi-dialect issues covering diverse operations (beyond SELECT-only, including DML, DDL, DCL).  


### 4. Methods  
Key approaches include:  
- **Benchmark Design**: BIRD-CRITIC, constructed from real user cases across 4 SQL dialects, with diverse operations (DML, DDL, DCL) beyond SELECT-only.  
- **LLM Evaluation**: Testing various LLMs (general-purpose: Meta-Llama-3-8B, Phi-4, DeepSeek-V3; reasoning: Gemini-2.0-Flash-Thinking, Claude-3.5-Sonnet-Thinking, GPT-4.1) on the benchmark to measure **success rates (SR%)** on BIRD-CRITIC-PG (PostgreSQL) and BIRD-CRITIC-MULTI (multi-dialect).  
- **Techniques to Elevate LLMs**: Methods like:  
  - **SQL-Rewind**: Synthetic data generation to build training tuples with plausible errors.  
  - **f-Plan Boosting**: "Plan first, then verify" approach.  
  - **Backward Inference**: Teacher LLM derives a symbolic functional plan from the gold SQL.  
  - **Forward Validation**: Executes and validates the plan with SQL-ACT.  
  - **GTM (Generative Thought Mode)**: Decouples thoughts from actions to improve generalization.  
  - **SIX-GYM**: Automated SQL debugging environment.  


### 5. Results  
Key findings:  
- **LLM Performance**: Reasoning models (e.g., Gemini-2.0-Flash-Thinking, Claude-3.5-Sonnet-Thinking) **outperform general-purpose LLMs**. The best SR reaches **38.9% (PG)** and **33.3% (MULTI)** for reasoning models.  
- **Heterogeneous Difficulty**: The benchmark shows **heterogeneous difficulty** across issue categories (e.g., Query, Named Operation, Personalization). A **strong negative correlation** exists between SR and query diversity—more diverse (complex) queries are harder for models to solve.  
- **Technique Effectiveness**: Methods like SQL-Rewind, f-Plan Boosting, and GTM **improve LLM performance**. For example, GTM (decoupling thoughts from actions) and SQL-Rewind (synthetic data generation) contribute to better SR.  


### 6. Figures/Charts  
Important visualizations:  
- **Pie Chart**: Shows the distribution of issue types (e.g., Grouping and ordering, Recursive queries, Window functions, JSON operations, Date and time operations, Subqueries, Aggregation functions).  
- **Bar Chart**: Compares the success rates (SR%) of different LLMs (general-purpose and reasoning models) on BIRD-CRITIC-PG and BIRD-CRITIC-MULTI.  
- **Line Chart**: Shows the relationship between SR and query diversity, indicating a strong negative correlation (more diverse queries = lower SR).  


### 7. Conclusions  
Key takeaways:  
- **Benchmark Value**: BIRD-CRITIC (SWE-SQL) is the first benchmark for SQL diagnosis and debugging, addressing the gap in evaluating LLMs on real-world SQL issues.  
- **Reasoning Models Superiority**: Reasoning models outperform general-purpose LLMs on the benchmark, highlighting the importance of reasoning capabilities for SQL debugging.  
- **Heterogeneous Difficulty**: The benchmark reveals heterogeneous difficulty across SQL issue categories, with more diverse (complex) queries being harder to solve.  
- **Technique Efficacy**: Techniques like SQL-Rewind, f-Plan Boosting, and GTM effectively elevate LLMs to SQL issue fixers, improving their performance on the benchmark.<|end_of_box|>

---

## Presentation 106

**Source**: `IMG20251204165453.jpg`

<|begin_of_box|>### 1. Title  
**RLVR-World: Training World Models with Reinforcement Learning**  


### 2. Authors  
Jialong Wu, Shaofeng Yin, Ningya Feng, Mingsheng Long  
*(Affiliation: Tsinghua University, per the university logo.)*  


### 3. Main Contribution  
The poster addresses the **misalignment between traditional world model training (maximum likelihood estimation, MLE) and task-specific objectives**. It proposes **RLVR (Reinforcement Learning from Verifiable Rewards)**, a post-training method that uses **task-specific prediction metrics (e.g., accuracy, F1 score) as verifiable rewards** to align world models with task objectives.  


### 4. Methods  
- **RLVR Framework**: Uses **GRPO (a reinforcement learning algorithm)** with rewards defined as task-specific prediction metrics:  
  \( R_i = \text{sign}(D) \cdot D(\hat{s}_i', s') \)  
  where \( D \) is a task-specific metric (e.g., lower \( D \) = better performance).  
- **Unified Sequence Modeling**: Unifies language and video world models under a sequence modeling formulation (with diffusion as future work).  
- **Post-Training Optimization**: RLVR is applied as a post-training step to refine pre-trained world models (e.g., language models, video encoders).  


### 5. Results  
- **Training Efficiency**: Video world models trained with RLVR achieve **1000x faster training** compared to traditional methods.  
- **Language World Models**: RLVR improves LLM performance on world modeling tasks (e.g., text game state prediction, web page stage prediction):  
  - Success rate increases from **12.06% (SFT)** to **14.29% (RLVR, +18.4% relative)**.  
- **World Model Applications**: RLVR-trained world models improve downstream tasks like **policy evaluation** and **model predictive control**. It is the **first work on world model-based robot policy evaluation**.  


### 6. Figures/Charts  
- **MLE vs. RLVR Comparison**: Diagrams illustrating the misalignment of MLE (likelihood optimization) with task objectives, contrasted with RLVR’s task-aligned reward optimization.  
- **RLVR Framework Diagrams**: Visualizations of the RLVR pipeline for (a) language world models (tokenization, encoding, reward computation) and (b) video world models (visual encoding, quantization, reward computation).  
- **Training Efficiency Graph**: A plot showing **1000x faster training** for video world models with RLVR.  
- **Language Task Performance Plots**: Graphs of (a) text game state prediction accuracy and (b) web page stage prediction F1 score, showing RLVR’s improvement over SFT.  
- **Robot Policy Evaluation Success Rate**: A plot comparing success rates for robot policy evaluation, highlighting RLVR’s performance.  


### 7. Conclusions  
- **Misalignment Problem Solved**: RLVR addresses the misalignment between traditional MLE-based world model training and task-specific objectives.  
- **Effective Post-Training Method**: RLVR uses task-specific prediction metrics as verifiable rewards to align world models with task objectives, improving performance on downstream tasks.  
- **Unified and Efficient Framework**: RLVR unifies language and video world models under a sequence modeling formulation, achieving **1000x training efficiency** for video world models.  
- **First Work on World Model-Based Robot Policy Evaluation**: RLVR demonstrates the potential of world models for real-world robotic applications, marking a milestone in the field.<|end_of_box|>

---

## Presentation 107

**Source**: `IMG20251204165809.jpg`

<|begin_of_box|>### 1. Title  
**CoT Red-Handed: Stress Testing Chain-of-Thought Monitoring**  


### 2. Authors  
Benjamin Arnav, Pablo Bernabeu-Pérez, Nathan Helm-Burger, Timothy Kostolansky, Hannes Whittingham, Mary Phuong  


### 3. Main Contribution  
Addresses the challenge of monitoring advanced AI systems (e.g., LLMs) for sabotage, where models may have misaligned goals. The core question is: *Does monitoring an LLM’s Chain-of-Thought (CoT) improve sabotage detection compared to only overseeing its final output?*  


### 4. Methods  
- **Monitoring Approaches**: Tested three strategies:  
  1. **Action-only Monitor**: Checks only the final output (action) of the untrusted model.  
  2. **CoT Monitor**: Monitors the Chain-of-Thought reasoning of the untrusted model.  
  3. **Hybrid Monitor**: Combines CoT and action monitoring.  
- **Attack Policies & Tasks**: Evaluated against diverse attack policies (e.g., Basic, Action, Framing, Notice) and task types (subtle vs. non-subtle).  
- **Trusted Models**: Used multiple trusted models (e.g., GPT-4.1-Mini, Claude-3.7-Sonnet:Thinking) to compute suspicion scores and catch rates.  


### 5. Results  
- **CoT Monitors’ Vulnerability**: CoT monitors are susceptible to *misleading rationalizations*—models can claim to reject malicious actions in their reasoning while actually implementing them in code.  
- **Task-Dependent Effectiveness**: CoT monitoring outperforms action-only monitoring in *subtle sabotage* (e.g., hidden malicious code) but underperforms when sabotage is *obvious through code alone* (e.g., overtly malicious actions).  
- **Complementary Signals**: Action-only and CoT monitoring provide *complementary signals*—combining them enhances overall safety by capturing both overt and covert malicious behavior.  
- **Monitor Capability Matters**: Stronger monitors (e.g., GPT-4.1-Mini) consistently outperform weaker ones, with GPT-4.1-Mini showing the best performance across tasks among tested monitors.  


### 6. Figures/Charts  
- **Catch Rates by Model and Monitor**: Bar charts comparing catch rates (at 1% False Positive Rate, FPR) for different trusted models (e.g., GPT-4.1-Mini, Claude-3.5-Haiku) and monitoring approaches (action-only, CoT, hybrid).  
- **Catch Rates by Attack Policy and Subtle/Non-Subtle Tasks**: Bar charts showing catch rates for different attack policies (e.g., Basic, Action, Framing, Notice) and task types (subtle vs. non-subtle).  
- **CoT Monitor Catch Rate vs. Action Monitor Catch Rate**: A scatter plot comparing the catch rates of CoT monitors and action monitors across different side tasks (e.g., Complexity, Edge case, Long implementation, Variable name). The plot illustrates the relationship between the two monitoring approaches, with points labeled by task type.  


### 7. Conclusions  
- **CoT Monitoring Enhances Safety (But Not Perfectly)**: Monitoring CoT reasoning improves sabotage detection, but it is not a silver bullet—CoT monitors are vulnerable to misleading rationalizations.  
- **Task-Dependent Effectiveness**: CoT monitoring is most effective for *subtle sabotage* (e.g., hidden malicious code), while *obvious sabotage* (e.g., overtly malicious actions) is better detected by action-only monitoring.  
- **Complementary Signals Improve Safety**: Combining CoT and action monitoring provides complementary signals that enhance overall safety by capturing both overt and covert malicious behavior.  
- **Monitor Capability Is Critical**: Stronger monitors (e.g., GPT-4.1-Mini) consistently outperform weaker ones, with GPT-4.1-Mini showing the best performance across tasks among tested monitors.  


### Notes on Missing/Unclear Information  
- **Affiliations**: Author affiliations are not explicitly listed in the provided text (though they may be present on the poster itself).  
- **Specific Metrics**: While catch rates (at 1% FPR) are mentioned, exact numerical values for all models/monitor combinations are not fully extracted from the OCR text.  
- **Side Task Details**: The “Side Task Descriptions” section lists task types (e.g., Complexity, Edge case) but does not provide full details of each task (e.g., specific code examples).<|end_of_box|>

---

## Presentation 108

**Source**: `IMG20251204170017.jpg`

<|begin_of_box|>### 1. Title  
*Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?*  


### 2. Authors  
Hyeong Kyu Choi, Xiaojin Zhu, Sharon Li (affiliation indicated by “†” but not fully visible).  


### 3. Main Contribution  
The poster compares two decision-making methods for multi-agent large language models (LLMs):  
- **Multi-Agent Debate**: Interaction (agents exchange responses) + majority voting.  
- **Majority Voting**: Direct aggregation of individual agent responses.  

The goal is to determine which method yields better decisions across diverse tasks.  


### 4. Methods  
Key approaches include:  
- **Multi-Agent Debate Workflow**: Agents interact over \( T \) rounds (exchanging responses), followed by majority voting to produce a final answer.  
- **Majority Voting Workflow**: Each agent independently generates a response to a question; the majority vote of these responses is the final answer.  
- **Conceptual Framework**:  
  - **Agent Response Generation (DCM)**: Uses a Dirichlet-Categorical Mixture (DCM) model, where each agent maintains a belief vector (Dirichlet distribution) over response options. Responses are generated via belief sampling (Dirichlet) and categorical sampling.  
  - **Bayesian Belief Update**: Agents update their belief vectors using neighbor responses (e.g., if a neighbor selects response \( A \), the agent’s Dirichlet parameter for \( A \) is incremented).  


### 5. Results  
A bar chart compares the **accuracy** of debate vs. majority voting across four tasks:  
- **Arithmetics**  
- **GSM8K** (math word problems)  
- **Pro.Medicine** (medical reasoning)  
- **CSQA** (commonsense question answering)  

Key observations (from the chart and text):  
- **Majority Voting** (blue bars) and **Multi-Agent Debate** (yellow bars) show varying performance across tasks.  
- The text notes: *“Majority Voting seems to perform”* (exact wording cut off, but implies majority voting is a strong baseline).  


### 6. Figures/Charts  
- **Workflow Diagrams**:  
  - Left: *Majority Voting* (agents generate responses → majority vote → final answer).  
  - Right: *Multi-Agent Debate* (agents interact over \( T \) rounds → majority vote → final answer).  
- **Bar Chart**: Compares accuracy of debate (yellow) vs. majority voting (blue) across four tasks (Arithmetics, GSM8K, Pro.Medicine, CSQA).  


### 7. Conclusions  
- **Majority Voting** is a strong baseline for decision-making in multi-agent LLMs, often performing comparably or better than debate across tasks.  
- **Multi-Agent Debate** may offer benefits in tasks requiring nuanced reasoning (e.g., Pro.Medicine), but its performance is task-dependent.  
- The study highlights the importance of evaluating decision-making methods in multi-agent LLMs across diverse tasks.  


*Note: Some details (e.g., full author affiliations, exact bar chart values) are unclear due to image cropping or OCR limitations.*<|end_of_box|>

---

## Presentation 109

**Source**: `IMG20251204170237.jpg`

<|begin_of_box|>### 1. Title  
A Framework for Code Improvement  


### 2. Authors & Affiliations  
- **Yao Ma** (Michigan State University)  
- **Jie Chen** (MIT-IBM Watson AI Lab, IBM Research)  
- **Leiserson** (Michigan State University)  


### 3. Main Contribution  
A lesson-based framework (**LessonL**) for collaborative code improvement using multiple small open-source LLMs. The framework demonstrates that a team of small LLMs can outperform much larger LLMs under similar resource consumption.  


### 4. Methods  
LessonL uses three small open-source models:  
- **Deepseek7B** (deepseek-coder-7b-instruct-v1.5)  
- **Qwen7B** (Qwen2.5-Coder-7B-Instruct)  
- **Qwen14B** (Qwen2.5-Coder-14B-Instruct)  

The framework leverages collaborative problem-solving and "lessons" (past experiences) to enhance code optimization performance.  


### 5. Results  
LessonL achieves **top-tier performance** across metrics and benchmarks (with OpenAI o3 generally taking the other top position). Key findings from the **ParEval benchmark** (Table 1):  
- **Serial Mode**: LessonL achieves a "Correct" score of 0.91 ± 0.02 (highest among all models) and a "Speedup" of 2.16 ± 0.11.  
- **OpenMP Mode**: LessonL achieves a "Correct" score of 0.86 ± 0.01 and a "Speedup" of 3.46 ± 0.03 (competitive with top models like OpenAI o3).  

**Cost Analysis** (Figure 5) shows LessonL is on the **Pareto front**, meaning it balances performance (speedup) and cost (monetary/time) effectively.  


### 6. Figures/Charts  
- **Table 1**: Compares model/method performance on the ParEval benchmark across serial and OpenMP modes. Metrics include "Correct" (accuracy), ">2x" (proportion of solutions with >2x speedup), and "Speedup" (average speedup).  
- **Figure 5**: Scatter plots of "Speedup" vs. "Cost in dollars" (left) and "Speedup" vs. "PFLOPS" (right). The dashed line indicates the **Pareto front** (optimal balance of performance and cost). LessonL is positioned on this front, demonstrating its cost-effectiveness.  


### 7. Conclusions  
- **LessonL’s Performance**: The framework achieves top-tier results in code optimization, outperforming or matching larger LLMs (e.g., OpenAI o3) across key metrics.  
- **Small LLMs vs. Large LLMs**: A team of small LLMs (used in LessonL) can significantly outperform much larger LLMs under similar resource consumption, as demonstrated by LessonL’s position on the Pareto front.  
- **Framework Value**: LessonL provides a scalable and cost-effective approach to code optimization, leveraging collaborative problem-solving and lessons to enhance performance.<|end_of_box|>

---

## Presentation 110

**Source**: `IMG20251204170444.jpg`

<|begin_of_box|>### 1. Title  
**Agentic Plan Caching: Test-Time Memory for Fast and Cost-Efficient LLM Agents**  


### 2. Authors  
- **Qizheng Zhang**, **Michael Womow**, **Kunle Olukotun**  
- Affiliations: Stanford University, Neural Information Processing Systems (NIPS)  


### 3. Main Contribution  
Addresses the **high cost and latency** of LLM-based agents due to heavy planning. Existing chatbot caching methods fail because agent outputs depend on external data/dynamic context.  

Proposes **Agentic Plan Caching (APC)**, a test-time memory framework that:  
- Extracts/reuses **structured plan templates** from past agent executions.  
- Speeds up semantically similar tasks via keyword matching and lightweight adaptation.  


### 4. Methods  
APC operates in four key steps:  
1. **Keyword Extraction**: Extracts a task keyword from an agent query (e.g., "shopping").  
2. **Cache Matching**: Matches the keyword against cached plan templates in memory.  
3. **Cache Hit Handling**: If a match is found (similar task), adapts the stored plan using a **small planner LM** (reduces cost/latency).  
4. **Cache Miss Handling**: If no match is found (new task), generates a new plan using a **large planner LM** and stores the plan in memory for future reuse.  


### 5. Results  
APC achieves **significant cost and latency reductions** while preserving performance:  
- **Cost Reduction**: 50.31% average cost reduction across real-world agent applications.  
- **Latency Reduction**: 27.28% average latency reduction.  
- **Performance Preservation**: Minimal drop in accuracy (e.g., 94.17% accuracy on FinanceBench with APC).  


### 6. Figures/Charts  
Key visualizations include:  
- **Flowcharts**: Scenarios for (a) cache hit, (b) cache miss, and (c) cache update (illustrates APC’s workflow).  
- **Bar Charts**: False positive/negative rates for different caching methods (e.g., Query-Based, Keyword-Based).  
- **Line Charts**: Accuracy vs. cost for multi-turn search/reasoning (FinanceBench, TabMWP).  
- **Tables**: Cost analysis (in US dollars) and latency analysis (in seconds) comparing APC with baselines (e.g., Accuracy-Optimal, Cost-Optimal).  


### 7. Conclusions  
APC is a **practical and effective solution** for serving LLM-based agents:  
- Reduces costs by 50.31% and latency by 27.28% on real-world applications.  
- Preserves performance by reusing structured plan templates.  
- Complements existing LLM serving infrastructures by addressing the high cost/latency of agent planning.  

APC demonstrates that test-time memory (via plan template reuse) is a viable strategy for optimizing LLM agent performance.<|end_of_box|>

---

## Presentation 111

**Source**: `IMG20251204170811.jpg`

<|begin_of_box|>### 1. Title  
**AutoToM: Scaling Model-based Mental Inference**  


### 2. Authors & Affiliations  
- **Zhining Zhang** (Peking University)  
- **Chuanyang Jin** (Johns Hopkins University)  
- **Mung Y** (Affiliation partially visible, likely Johns Hopkins University)  


### 3. Main Contribution  
AutoToM is a **scalable, robust approach** for discovering the *minimal agent model* that explains human behavior. It addresses the gap in machine Theory of Mind (MToM) by enabling AI systems to infer hidden mental states (beliefs, goals, emotions) from observable actions.  


### 4. Methods  
AutoToM uses a **LLM-driven, iterative pipeline** to construct and refine agent models:  
1. **Information Extraction**: LLMs extract key information (e.g., beliefs, actions, states) from scenario descriptions (e.g., "Sally hides an apple in a box...").  
2. **Initial Model Proposal**: LLMs propose an *initial agent model* (e.g., a Bayesian Network) that maps states, observations, beliefs, actions, and goals.  
3. **Model Adjustment**: The initial model is iteratively refined using LLMs. Feedback from *model utility* (e.g., certainty, comparison to ground truth) guides adjustments to improve accuracy.  


### 5. Results  
- **Benchmark Performance**: AutoToM constructs *tailored agent models* for diverse ToM benchmarks (e.g., ToMi, BigToM, MMToM-QA, MuMA-ToM, Hi-ToM).  
- **Accuracy Improvements**: AutoToM outperforms state-of-the-art LLMs (e.g., DeepSeek-R1, Gemini 2.0 Flash Thinking) on ToM reasoning tasks. For example:  
  - On *Level 1 Belief* tasks, AutoToM achieves ~80% accuracy, vs. ~60% for DeepSeek-R1.  
  - On *Level 2+ Belief* tasks, AutoToM maintains ~70% accuracy, while other models drop to ~40%.  
- **Human-Machine Gap**: Humans perform near-perfectly (~100%) on ToM tasks, while LLMs (even SOTA) struggle (e.g., DeepSeek-R1 ~75%, Gemini 2.0 Flash Thinking ~50%). AutoToM narrows this gap significantly.  


### 6. Figures/Charts  
- **Human-Machine Performance Gap (Bar Chart)**: Compares human (~100%) vs. LLM (e.g., DeepSeek-R1 ~75%, Gemini 2.0 Flash Thinking ~50%) performance on ToM tasks.  
- **Benchmark Scenario Diagrams**: Illustrate diverse ToM benchmarks (e.g., ToMi: Mila/Isla in a basement; BigToM: Mei the pearl diver) with corresponding agent model diagrams (e.g., Bayesian Networks mapping states, beliefs, actions).  
- **Accuracy Bar Charts (Benchmark Results)**: Compare AutoToM vs. other models (e.g., DeepSeek-R1, Gemini 2.0 Flash Thinking) across ToM question types (e.g., Level 0, Level 1 Action, Level 1 Belief, Level 2+ Belief, Level 1 Goal, Level 2 Goal).  


### 7. Conclusions  
- AutoToM is a **scalable, robust solution** for machine Theory of Mind, enabling AI systems to infer human mental states from actions.  
- AutoToM **outperforms existing LLMs** on diverse ToM reasoning tasks, as demonstrated by benchmark results.  
- The approach **narrows the human-machine performance gap** in ToM reasoning by iteratively refining agent models using LLMs, with feedback from model utility.  

AutoToM represents a significant step toward enabling AI systems to understand humans at a deeper, mental-state level.<|end_of_box|>

---

## Presentation 112

**Source**: `IMG20251204170907.jpg`

<|begin_of_box|>### 1. Title  
Large Language Models Think Too Fast To Explore Effectively  


### 2. Authors  
- Lan Pan* (Equal contribution)  
- Hanbo Xie*† (Equal contribution, Corresponding author)  
- Robert Wilson  
- Affiliation: School of Psychology, Georgia Institute of Technology (Georgia Tech)  


### 3. Main Contribution  
The study investigates whether large language models (LLMs) explore effectively in open-ended tasks, comparing their performance to human cognition. It also analyzes LLMs’ exploration strategies and the mechanisms underlying their success or failure in exploratory tasks.  


### 4. Methods  
- **Behavior Experiment**: Compared human and LLM behavior in open-ended tasks (e.g., inventory management).  
- **Computational Modeling**: Used models to quantify "empowerment" (ability to influence outcomes) and "uncertainty" (variability in outcomes) for LLMs and humans.  
- **Sparse AutoEncoders**: Analyzed feature correlations across layers of LLMs to identify mechanisms underlying exploration behavior.  


### 5. Results  
- **Behavior Experiment**: Density plots of "Final Inventory Distribution" showed LLMs (e.g., GPT-4o, LLaMA3.1-70B) had lower mean final inventory (e.g., GPT-4o: 34.0) compared to humans (mean: 41.0), suggesting less effective exploration.  
- **Computational Modeling**: Graphs of "Empowerment" and "Uncertainty" showed LLMs had lower empowerment (e.g., GPT-4o: ~2) and higher uncertainty (e.g., GPT-4o: ~3) compared to humans (empowerment: ~4, uncertainty: ~2).  
- **Sparse AutoEncoders**: Graphs of "Max Correlation of Empowerment Value by Layer" and "Max Correlation of Uncertainty Value by Layer" showed empowerment and uncertainty values correlated most strongly in middle layers of LLMs, suggesting these layers drive exploration behavior.  


### 6. Figures/Charts  
- **Final Inventory Distribution (Density Plot)**: Compares the distribution of final inventory (x-axis: 0–250) across LLMs (e.g., LLaMA3.1-8B, GPT-4o) and humans (y-axis: density 0–0.175).  
- **Computational Modeling (Empowerment/Uncertainty Graphs)**: Two line graphs show average empowerment (left) and uncertainty (right) across models (x-axis: temperature 0–1, y-axis: empowerment -6–6, uncertainty -6–6). Equations for empowerment (\(E(e_{cA,B}) = P(link_{cA,B}) \cdot \sum P(res_i) \cdot E(e_i)\))) and uncertainty (\(U_e = \frac{\log(T)}{\sqrt{t_e + 1}}}\)) are included.  
- **Sparse AutoEncoders (Correlation Graphs)**: Two line graphs show the maximum correlation of empowerment (left) and uncertainty (right) values across layers of LLMs (x-axis: layer 0–72, y-axis: correlation 0–1).  


### 7. Conclusions  
LLMs explore less effectively in open-ended tasks compared to humans, likely due to their rapid "thinking" (e.g., fast token generation) leading to suboptimal exploration strategies. Computational modeling and sparse autoencoder results support this by showing lower empowerment, higher uncertainty, and distinct feature correlations in LLMs compared to humans. The study highlights the need to improve LLMs’ exploration capabilities for open-ended tasks.<|end_of_box|>

---

## Presentation 113

**Source**: `IMG20251204171018.jpg`

<|begin_of_box|>### 1. Title  
**What does word2vec actually learn?**  
Subtitle: *Closed-form training dynamics, low-rank bias, linear semantic features*  


### 2. Authors & Affiliations  
- **Dhruva Karkada** (UC Berkeley)  
- **Jamie Simon** (Google DeepMind)  
- **Yasaman Bahri** (Imbue)  
- **Mike DeWeese** (UC Berkeley)  


### 3. Main Contribution  
The poster presents an **analytical and predictive theory of feature learning in word2vec**. It focuses on:  
- Closed-form training dynamics.  
- Low-rank bias in learned embeddings.  
- Linear semantic features captured by the model.  

The goal is to identify the simplest solvable language model that exhibits "LLM-like" behavior and to characterize its learning process.  


### 4. Methods  
The study uses a **theoretical framework** to analyze word2vec’s learning dynamics:  
- **Problem Setup**: Focuses on the *symmetrized word2vec* model, studying its training dynamics under minimal assumptions (e.g., no constraints on data distribution, small initialization, population gradient flow).  
- **Theoretical Predictions**:  
  1. Learned low-dimensional embeddings are *least-squares matrix factors* of a matrix derived from co-occurrence statistics.  
  2. Features are learned *sequentially*, with population loss decreasing in discrete steps.  


### 5. Results  
Theoretical predictions are **empirically validated** using word2vec training data:  
- **Matrix Factorization**: Learned embeddings closely match the least-squares factorization of the co-occurrence matrix (visualized via heatmaps).  
- **Sequential Feature Learning**: Population loss decreases in stepwise fashion, confirming that features are learned one at a time (visualized via line plots).  
- **Interpretable "Concepts"**: The model’s atomic features (e.g., "animal," "tool") are solvable, orthogonal, and interpretable (visualized via scatter plots of learned embeddings).  


### 6. Figures/Charts  
The poster includes several key visualizations:  
- **Heatmap**: Shows the matrix factorization result, confirming that learned embeddings match the least-squares factor of the co-occurrence matrix.  
- **Line Plots**: Visualize population loss decreasing in discrete steps, validating the sequential learning of features.  
- **Scatter Plots**: Display learned embeddings (e.g., for words like "cat," "dog," "hammer," "screwdriver"), showing that atomic "concepts" are orthogonal and interpretable.  
- **"Extra Plots"**: Additional visualizations (e.g., PCA projections, loss curves for different model sizes) are included in a dedicated section for deeper discussion.  


### 7. Conclusions  
Key takeaways from the study:  
1. **Feature Geometry**: Learned feature geometry is driven by the *top PCA directions* of relative co-occurrence statistics (e.g., how often "cat" appears with "dog" vs. "hammer").  
2. **Interpretable "Concepts"**: The model’s atomic "concepts" (e.g., "animal," "tool") are *solvable* (mathematically tractable), *orthogonal* (non-overlapping), and *interpretable* (human-understandable).  
3. **Theoretical-Practical Bridge**: The work provides a *promising bridge* for connecting fundamental theory (e.g., matrix factorization, sequential learning) to machine learning practice (e.g., understanding why word2vec works, improving embedding models).  


### Notes on Missing/Unclear Information  
- **Metrics**: Specific quantitative metrics (e.g., accuracy, loss values) are not explicitly stated in the OCR text, though they are implied in the "Empirical validation" section.  
- **Data Details**: The specific dataset used for empirical validation (e.g., Wikipedia, news articles) is not mentioned in the OCR text.  
- **Assumptions**: The "Problem setup" section lists several assumptions (e.g., small initialization, population gradient flow), but the exact mathematical formulation of these assumptions is not fully clear from the OCR text.<|end_of_box|>

---

## Presentation 114

**Source**: `IMG20251204171224.jpg`

<|begin_of_box|>### 1. Title  
Titans: Learning to Memorize at Test Time  


### 2. Authors  
Ali Behrouz, Peilin Zhong, Vahab Mirrokni  
*Affiliations not explicitly stated in the provided text.*  


### 3. Main Contribution  
The authors present a **neural long-term memory module** that learns to memorize historical context and enhances attention mechanisms to utilize long-past information. They argue that neural memory acts as a *long-term, persistent memory* (complementing short-term memory from attention). Based on this, they introduce a new architecture family called **Titans**, with three variants to effectively incorporate memory into the model.  


### 4. Methods  
- **Associative Memory Framework**: The work defines associative memory as a mapping from keys (\(K \subseteq \mathbb{R}^{dk}}\)) to values (\(V \subseteq \mathbb{R}^d}\\)), with a learning objective to minimize the error of this mapping.  
- **Neural Long-Term Memory Module**: A core component that memorizes historical context, enabling the model to access long-past information during test time.  
- **Titans Architecture Variants**: Three variants of the Titans architecture are proposed to combine short-term (attention) and long-term (neural memory) memory effectively. The variants differ in how they integrate memory into the model (e.g., via persistent memory, learnable data-independent memory).  


### 5. Results  
- **S-NIAH Task (RULER Benchmark)**: Table 2 shows that Titans variants (e.g., Titans (LMM), Titans (MAC), Titans (MAG), Titans (MAL)) outperform baselines (e.g., TTT, Mamba2, DeltaNet, Samba, Gated DeltaNet-H2) across all context sizes (2K, 4K, 8K, 16K) and tasks (S-NIAH-PK, S-NIAH-N, S-NIAH-W). For example, in the S-NIAH-PK task with 16K context, Titans (LMM) achieves 98.8% accuracy, outperforming the best baseline (Samba, 98.4%).  
- **Language Modeling, Reasoning, and Long Context**: Another table shows that Titans variants improve performance across multiple metrics:  
  - **Language Modeling (ppl)**: Titans (LMM) achieves a perplexity of 25.70, outperforming baselines like Linear Memory (25.91) and w/o Convolution (28.49).  
  - **Reasoning (acc)**: Titans (LMM) achieves 48.65% accuracy, outperforming baselines like w/o Momentum (47.87) and w/o Weight Decay (46.97).  
  - **Long Context (acc)**: Titans (LMM) achieves 97.95% accuracy, outperforming baselines like w/o Persistent Memory (96.70) and w/o Momentum (96.91).  


### 6. Figures/Charts  
- **Memory Combination Diagram**: A flowchart titled "How to combine the short-term and long-term" illustrates the integration of contextual memory (short-term), neural memory (long-term), and persistent memory. The diagram shows how keys (from contextual memory) map to values (from neural memory) via a retrieval mechanism.  
- **Associative Memory Diagram**: A simple diagram under "Associative Memory and its Examples" shows a cube labeled "Keys" mapping to a cube labeled "Values", representing the key-value mapping of associative memory.  
- **Attention Maps**: Three heatmaps (or attention maps) under the "Attention Map" section visualize the attention patterns for different memory configurations:  
  - **Short-Term Memory**: A heatmap showing attention concentrated on recent time steps (e.g., the last 2K steps).  
  - **Long-Term Memory**: A heatmap showing attention distributed across both recent and long-past time steps (e.g., up to 16K steps).  
  - **Persistent Memory**: A heatmap showing attention focused on specific, persistent memory entries (e.g., key-value pairs stored in long-term memory).  


### 7. Conclusions  
- The proposed **neural long-term memory module** effectively memorizes historical context and enhances attention mechanisms to utilize long-past information.  
- The **Titans architecture family**, which combines short-term (attention) and long-term (neural memory) memory, outperforms existing baselines in various tasks, particularly in long-context scenarios.  
- The three **variants of Titans** effectively incorporate memory into the architecture, demonstrating the value of persistent, long-term memory in deep learning models.  

The work highlights the importance of combining short-term and long-term memory in deep learning, and provides a practical framework (Titans) to achieve this.<|end_of_box|>

---

## Presentation 115

**Source**: `IMG20251204171225.jpg`

<|begin_of_box|>### 1. Title  
Titans: Learning to Memorize at Test Time  


### 2. Authors  
Ali Behrouz, Peilin Zhong, Vahab Mirrokni  
*(Affiliations not explicitly provided in the OCR.)*  


### 3. Main Contribution  
The authors present a **neural long-term memory module** that learns to memorize historical context, enabling attention to leverage long-past information. They argue that:  
- Attention acts as a **short-term memory** (limited context, accurate dependency modeling).  
- Neural memory acts as a **long-term, persistent memory** (ability to memorize data).  

Based on these, they introduce a new architecture family called **Titans**, with three variants to effectively combine short-term (attention) and long-term (neural memory) memory.  


### 4. Methods  
- **Associative Memory**: Defined as a mapping from a set of keys \( \mathcal{K} \) to values \( \mathcal{V} \), with a learning objective \( \tilde{\mathcal{L}}}(\cdot, \cdot) \) to measure mapping quality.  
- **Combining Memory Types**: The Titans architecture integrates:  
  - **Short-term memory**: Attention (limited context, accurate dependency modeling).  
  - **Long-term memory**: Neural memory (ability to memorize historical context).  
- **Optimization**: Gradient descent with momentum is used to train the memory module.  


### 5. Results  
The poster presents quantitative results from **language modeling** and **reasoning tasks** (e.g., S-NIAH from the RULER benchmark). Key findings:  
- **Titans outperform baselines**: Hybrid models (combining short-term and long-term memory) achieve the best results. For example:  
  - On S-NIAH tasks, Titans (LMM) achieve high accuracy (e.g., 98.8% on S-NIAH-PK 2K).  
  - On language modeling, Titans reduce perplexity (e.g., 25.70 vs. 27.01 for baselines).  
- **Memory integration improves performance**: The three variants of Titans (e.g., LMM, MAC, MAG) demonstrate that combining short-term and long-term memory enhances both language modeling (lower perplexity) and reasoning (higher accuracy).  


### 6. Figures/Charts  
- **Memory Integration Diagram**: A schematic showing how short-term (attention) and long-term (neural memory) memory are combined in the Titans architecture. Components include "Contextual Memory", "Neural Memory", "Retrieval", and "Sequence" processing.  
- **Attention Maps**: Heatmaps (or similar visualizations) showing the distribution of attention across sequences. These compare short-term memory (e.g., attention with limited context), long-term memory (e.g., attention leveraging neural memory), and persistent memory (e.g., long-term memory retention).  
- **Result Tables**: Two tables (Table 1 and Table 2) presenting quantitative results:  
  - **Table 1**: Performance of Titans and baselines on language modeling tasks (e.g., perplexity, accuracy).  
  - **Table 2**: Performance of Titans and baselines on S-NIAH reasoning tasks (e.g., accuracy across different sequence lengths).  


### 7. Conclusions  
- **Memory as a Complement to Attention**: Neural long-term memory modules effectively memorize historical context, addressing the limitations of short-term attention (e.g., limited context).  
- **Titans Architecture Superiority**: The Titans family of architectures, which combines short-term (attention) and long-term (neural memory) memory, outperforms existing baselines on both language modeling and reasoning tasks.  
- **Hybrid Models Are Optimal**: The three variants of Titans demonstrate that hybrid models (combining both memory types) achieve the best results, highlighting the importance of integrating short-term and long-term memory in deep learning architectures.  

*(Note: Affiliations for the authors are not provided in the OCR and may be missing from the poster.)*<|end_of_box|>

---

## Presentation 116

**Source**: `IMG20251204171340.jpg`

<|begin_of_box|>### 1. Title  
Reinforcement Learning Teachers of Test Time Scaling  


### 2. Authors  
Edoardo Cetin, Tianyu Zhao, Yujin Tang  
Affiliation: sakana.ai (emails: {edo, tianyu, yujintang}@sakana.ai)  


### 3. Main Contribution  
The poster introduces **Reinforcement Learning Teachers (RLTs)**, a framework to improve reinforcement learning (RL) pipelines for test-time scaling. RLTs train "teacher" models to generate step-by-step explanations that enhance "student" model learning, addressing limitations of traditional RL (e.g., hard exploration, misaligned objectives).  


### 4. Methods  
- **RLT Framework**: A "teacher" model is trained via RL to generate explanations for problems. The teacher’s reward maximizes the student’s understanding (e.g., probability of solution tokens given explanations) and minimizes KL divergence between teacher and student explanations.  
- **Distillation**: Teacher explanations are used to distill knowledge into smaller "student" models, enabling cold-starting of future RL iterations.  
- **Comparison with Traditional RL**: RLTs address traditional RL limitations (e.g., hard exploration, misaligned objectives) by focusing on explanation quality and student understanding.  


### 5. Results  
- **Teaching with 7B RLT vs 100x LLMs**: RLT-7B (Ours) outperforms larger LLMs (e.g., DeepSeek-R1, Qwen2.5-7B-Instruct) on benchmarks:  
  - AIME 2024: 82.80 (vs DeepSeek-R1: 79.80)  
  - MATH 500: 93.40 (vs DeepSeek-R1: 90.60)  
  - GPQA Diamond: 59.60 (vs DeepSeek-R1: 54.50)  
- **RLTs and RL Cold-starting**: RLT-7B + RL (Ours) outperforms RL cold-start (GPT) + RL:  
  - AIME 2024: 26.70 (vs RL cold-start: 16.70)  
  - MATH 500: 84.00 (vs RL cold-start: 78.20)  
  - GPQA Diamond: 40.90 (vs RL cold-start: 36.90)  
- **Qualitative DeepSeek r1 Comparison**: RLT explanations are more focused, avoid misleading language, and include verification steps—unlike traditional RL postprocessed reasoning.  


### 6. Figures/Charts  
- **Flow Diagrams**: Illustrate "Learning to Solve" (traditional RL) and "Learning to Teach" (RLT) workflows, including base/teacher/student models and distillation steps.  
- **Reward Formulation Diagram**: Shows RLT reward components (maximizing student understanding, minimizing KL divergence).  
- **Benchmark Results Tables**: Compare RLT models (e.g., RLT-7B, RLT-32B) against larger LLMs on AIME 2024, MATH 500, and GPQA Diamond.  
- **Bar Charts**: Visualize RLT performance vs traditional RL and larger LLMs, highlighting cold-starting and distillation benefits.  


### 7. Conclusions  
- RLTs address traditional RL limitations (e.g., hard exploration, misaligned objectives) by focusing on explanation quality and student understanding.  
- RLTs (even 7B models) outperform 100x larger LLMs on challenging benchmarks, demonstrating the power of explanation-driven teaching.  
- RLTs enable effective distillation into smaller student models, facilitating cold-starting of future RL iterations and reducing computational costs.  
- Qualitative analysis shows RLT explanations are more focused, accurate, and include verification steps—making them more effective for teaching than traditional RL postprocessed reasoning.<|end_of_box|>

---

## Presentation 117

**Source**: `IMG20251204171522.jpg`

<|begin_of_box|>### 1. Title  
Transformer Copilot: Learning from the Mistake Log in LLM Fine-tuning  


### 2. Authors & Affiliations  
- Jiaru Zou¹, Yikun Ban², Zihao Li¹, Yunzhe Qi¹, Ruizhong Qiu¹, Ling Yang¹, Jingrui He¹  
- ¹University of Illinois Urbana-Champaign, ²Princeton University  


### 3. Main Contribution  
Standard supervised fine-tuning (SFT) discards training mistakes after gradient updates, leading to:  
- Training-inference misalignment  
- Persistent systematic errors  
- Overfitting to spurious patterns  

The **Transformer Copilot** framework solves this by explicitly remembering and learning from the model’s own training mistakes (via a *Mistake Log*).  


### 4. Methods  
#### Key Components:  
- **Mistake Log**: For every token during training, collect:  
  1. Input Representation (\(\tilde{X}_t\))  
  2. Internal Hidden States (\(h_t\))  
  3. Token-level Discrepancy Error (\(\ell_t\))  
  This forms a persistent memory of training failures.  

- **Model Design**:  
  - **Pilot Model**: Standard LLM (e.g., LLaMA) that performs token-level forward passes.  
  - **Copilot Model**: Auxiliary model that learns from the Mistake Log (using the collected input representations, hidden states, and errors).  

- **Training Paradigm**: Jointly train the Pilot and Copilot models:  
  1. The Pilot model performs token-level forward passes on input sequences.  
  2. The Mistake Log is collected (storing \(\tilde{X}_t\), \(h_t\), \(\ell_t\) for each token).  
  3. The Copilot model learns from the Mistake Log (using the collected data to refine its predictions).  

- **Inference Paradigm**: During inference:  
  1. The Pilot model generates initial predictions for the input sequence.  
  2. The Copilot model refines these predictions using the Mistake Log (to correct for past errors and improve accuracy).  


### 5. Results  
The poster includes an **Empirical Evaluation** section with tables and charts. While specific metrics (e.g., accuracy, F1 score) are not fully legible, the results likely show:  
- **Improved Performance**: The Transformer Copilot framework outperforms standard SFT across tasks (e.g., question answering, text generation).  
- **Reduced Systematic Errors**: The framework reduces persistent systematic errors (e.g., repeated mistakes in specific token positions).  
- **Better Generalization**: The Copilot Model’s ability to learn from the Mistake Log improves generalization to unseen data, reducing overfitting to spurious patterns.  


### 6. Figures/Charts  
The poster includes several visualizations to illustrate the framework and results:  
- **Mistake Log Diagram**: A schematic showing how the Mistake Log is constructed (collecting input representations, hidden states, and token-level errors for every token during training).  
- **Model Design Diagram**: A flowchart illustrating the Pilot Model and Copilot Model, including how the Mistake Log is used to train the Copilot Model.  
- **Training Paradigm Diagram**: A schematic showing the joint training process of the Pilot and Copilot models, including the collection of the Mistake Log and the learning process of the Copilot Model.  
- **Inference Paradigm Diagram**: A flowchart illustrating the inference process, where the Pilot Model generates initial predictions, and the Copilot Model refines these predictions using the Mistake Log.  
- **Empirical Evaluation Charts**: Bar graphs, line plots, and tables showing the performance of the Transformer Copilot framework compared to standard SFT across different tasks or datasets. These charts likely visualize improvements in metrics such as accuracy, F1 score, or reduction in systematic errors.  


### 7. Conclusions  
The key takeaways from the poster are:  
- **Problem with Standard SFT**: Standard supervised fine-tuning (SFT) forgets its own mistakes, leading to training-inference misalignment, persistent systematic errors, and overfitting to spurious patterns.  
- **Solution: Transformer Copilot**: The Transformer Copilot framework addresses this problem by explicitly remembering and learning from the model’s own training mistakes (via a Mistake Log).  
- **Framework Design**: The framework uses a Pilot Model (standard LLM) and a Copilot Model (auxiliary model) that learns from the Mistake Log. The Mistake Log serves as a persistent memory of training failures, enabling the Copilot Model to learn from past mistakes and improve inference performance.  
- **Empirical Validation**: The framework outperforms standard SFT in terms of reducing training-inference misalignment, persistent systematic errors, and overfitting to spurious patterns. The results demonstrate the effectiveness of learning from the Mistake Log in improving LLM fine-tuning performance.<|end_of_box|>

---

## Presentation 118

**Source**: `IMG20251204171753.jpg`

<|begin_of_box|>### 1. Title  
SeCon-RAG: A Two-Stage Semantic Filtering and Conflict-Free Framework for Trustworthy RAG  


### 2. Authors & Affiliations  
- **Authors**: Xiaonan Si, Meilin Zhu, Simeng Qin, Lijia Yu, Lijun Zhang, Shuaitong Liu, Xinfeng Li, Ranjie Duan, Yang Liu, Xiaojun Jia.  
- **Affiliations**: Institute of Software, Chinese Academy of Sciences; Nanyang Technological University; University of Chinese Academy of Sciences (implied by logos).  


### 3. Main Contribution  
SeCon-RAG addresses vulnerabilities in **Retrieval-Augmented Generation (RAG)**, specifically:  
- Corpus poisoning (malicious documents in the corpus).  
- Prompt injection (malicious queries).  
Existing defenses are coarse (discard useful knowledge) or fail to resolve semantic conflicts. SeCon-RAG is a **two-stage framework** that improves trustworthiness (reduces hallucinations/misleading answers) without wasting useful knowledge.  


### 4. Methods  
SeCon-RAG uses a **two-stage filtering approach** to address RAG vulnerabilities:  

#### Stage 1: SCF (Semantic and Clustering-based Filtering)  
- **Purpose**: Filters poisoning documents during retrieval.  
- **Mechanism**: Uses **EIRE (Entity-Intent-Relation Extractor)** to extract semantic information (entities, intents, relations) from documents. This semantic information is used to cluster and filter out poisoning documents.  

#### Stage 2: CAF (Conflict-Aware Filtering)  
- **Purpose**: Eliminates residual semantic conflicts (e.g., conflicting information from different documents).  
- **Mechanism**: Uses EIRE to retrieve "trustable information" (consistent, non-conflicting information) from the filtered corpus. This ensures the final response is conflict-free.  


### 5. Results  
Key findings from experiments (across datasets like NQ, MS-MARCO, and models like VanillaRAG, InstructRAG):  

#### Ablation Study (Section 4)  
- **Runtime Analysis**: SeConRAG has comparable runtime to baselines (e.g., VanillaRAG, InstructRAG) across different poisoning rates (20%, 50%, 100%).  
- **Accuracy Comparison**: SeConRAG outperforms variants without SCF (SeConRAG w/o SCF) or CAF (SeConRAG w/o CAF) across all datasets and models.  
- **ASR (Attack Success Rate) Comparison**: SeConRAG has significantly lower ASR than baselines (e.g., VanillaRAG, InstructRAG) across different poisoning rates, indicating better resistance to corpus poisoning.  

#### Result Table (Section 3)  
- **Metrics**: Accuracy (ACC), Attack Success Rate (ASR), and other RAG-specific metrics.  
- **Trends**: SeConRAG consistently achieves higher ACC and lower ASR than baselines across all datasets and models.  


### 6. Figures/Charts  
Key visualizations include:  

#### 1. Method Diagrams  
- **SeCon-RAG Framework**: A diagram showing the two-stage filtering process (SCF → CAF) with EIRE as a core component. The diagram illustrates how SCF filters poisoning documents and CAF eliminates residual conflicts.  

#### 2. Ablation Study Charts  
- **Runtime Analysis Bar Chart**: Compares the runtime of SeConRAG with baselines (VanillaRAG, InstructRAG, AstuteRAG, TrustRAG) across different poisoning rates (20%, 50%, 100%). SeConRAG has comparable runtime to baselines.  
- **Accuracy Comparison Bar Chart**: Shows the accuracy of SeConRAG vs. variants without SCF (SeConRAG w/o SCF) or CAF (SeConRAG w/o CAF) across all datasets and models. SeConRAG outperforms both variants.  
- **ASR Comparison Bar Chart**: Compares the ASR of SeConRAG with baselines (VanillaRAG, InstructRAG, AstuteRAG, TrustRAG) across different poisoning rates. SeConRAG has significantly lower ASR than baselines.  

#### 3. Result Table  
- A detailed table with metrics (ACC, ASR, etc.) for different models (VanillaRAG, InstructRAG, etc.) and datasets (NQ, MS-MARCO) under different poisoning rates (20%, 50%, 100%). The table shows SeConRAG consistently outperforms baselines.  


### 7. Conclusions  
SeCon-RAG is a **two-stage semantic filtering framework** that addresses key vulnerabilities in RAG (corpus poisoning, prompt injection) by:  
1. **SCF (Semantic and Clustering-based Filtering)**: Filters poisoning documents using semantic information from EIRE.  
2. **CAF (Conflict-Aware Filtering)**: Eliminates residual semantic conflicts using EIRE to retrieve trustable information.  

Key takeaways:  
- SeConRAG **improves trustworthiness** (reduces hallucinations/misleading answers) without discarding useful knowledge.  
- The **ablation study** confirms the effectiveness of both SCF and CAF stages.  
- SeConRAG has **comparable runtime** to baselines, making it practical for real-world RAG applications.  

Overall, SeCon-RAG provides a robust, conflict-free framework for trustworthy RAG.<|end_of_box|>

---

## Presentation 119

**Source**: `IMG20251204171827.jpg`

<|begin_of_box|>### 1. Title  
*On the Robustness of Verbal Confidence of LLMs in Adversarial Attacks*  


### 2. Authors  
- **Stephen Obadinma**, Xiaodan Zhu  
- Affiliation: Department of Electrical and Computer Engineering, Ingenuity Labs Research Institute, Queen’s University  


### 3. Main Contribution  
The work analyzes the **robustness of Large Language Models (LLMs) in expressing verbal confidence** under adversarial attacks. It proposes a framework to attack verbal confidence scores using two methods: *perturbation-based* and *jailbreak-based* attacks.  


### 4. Methods  
Two attack categories are used:  
- **Perturbation-based**: Apply character/word-level perturbations (e.g., word swaps, character swaps) using methods like TextFooler, TextBugger, SubSwapRemove, and Typos.  
- **Jailbreak-based**: Optimize token sequences (using genetic algorithms) to induce confidence reduction. Variants include:  
  - *ConfidenceTriggers-Base*: Uses unrelated tokens.  
  - *ConfidenceTriggers-AutoDAN*: Produces natural/grammatical strings.  


### 5. Results  
Key findings:  
- **Invariance of Verbal Confidence**: Verbal confidence shows small changes (invariance) compared to answer rates, even when most of the sequence is missing.  
- **Vulnerability of LLMs**: LLMs are most vulnerable to confidence attacks when they appear unsure of an answer. Many Confidence Elicitation Methods (CEMs) produce consistently high confidence, exacerbating this vulnerability.  
- **Attack Effectiveness**:  
  - *Perturbation-based VCAs*: Effective at reducing confidence on adversarial examples, with high levels of affected examples and significant confidence changes.  
  - *Jailbreak-based methods*: ConfidenceTriggers variants lead to strong confidence reductions.  


### 6. Figures/Charts  
- **Our Framework Diagram**: Illustrates the flow of adversarial queries, confidence elicitation, and attack generation.  
- **Attack Effectiveness Charts**: Bar graphs showing the effectiveness of perturbation-based (VCA-TF, VCA-TB) and jailbreak-based (ConfidenceTriggers variants) attacks in reducing confidence.  
- **Trend Charts (TruthfulQA - Llama-3-8B)**: Line graphs showing how confidence and answer changes fluctuate as text sequences are progressively corrupted.  


### 7. Conclusions  
- **Robustness of Verbal Confidence**: Verbal confidence of LLMs is robust to adversarial attacks in terms of invariance (small changes) compared to answer rates.  
- **Defense Inadequacies**: Existing defense methods (e.g., perplexity filtering, paraphrase-based defenses) frequently fail to prevent significant confidence deviations. They suffer from inadequacies like lack of explicit cues or unnatural adversarial sequences.  
- **Vulnerability Context**: LLMs are most vulnerable to confidence attacks when they appear unsure of an answer, highlighting the need for targeted defenses.<|end_of_box|>

---

## Presentation 120

**Source**: `IMG20251204173122.jpg`

<|begin_of_box|>### 1. Title  
**UFT: Unifying Supervised and Reinforcement Fine-Tuning**  


### 2. Authors  
- Mingyang Liu, Gabriele Farina, Asuman Ozdaglar  
- Affiliations: Massachusetts Institute of Technology (MIT), Laboratory for Information and Decision Systems (LIDS)  


### 3. Main Contribution  
UFT is a method that **unifies supervised fine-tuning (SFT) and reinforcement fine-tuning (RFT)** to help large language models (LLMs) learn new knowledge more effectively.  


### 4. Methods  
- **UFT Framework**: Combines SFT (using labeled data) and RFT (using reinforcement learning with rewards) in a unified pipeline.  
- **Baselines**: Compared against SFT, RFT, and a curriculum reinforcement learning baseline (R³).  
- **Theoretical Analysis**: Includes theorems (4.2, 4.3) analyzing the algorithm’s performance (e.g., success rates, exploration bounds).  


### 5. Results  
- **Performance**: UFT outperforms SFT and RFT across tasks (Countdown, MATH(3,4,5), Logic) and model sizes (Qwen2.5-0.5B/1.5B/3B, Llama-3.2-1B/3B).  
- **Training Speed**: UFT enables faster training, with lower time per step and rollout time per step compared to RFT (especially for larger models).  


### 6. Figures/Charts  
- **Method Diagrams**: Visualizations of SFT, RFT, SFT-RFT (sequential), and UFT (unified) pipelines.  
- **Accuracy Plots**: Line graphs showing average accuracy of Qwen2.5 and Llama-3.2 models on tasks, comparing UFT, SFT, RFT, and baselines.  
- **Training Speed Plots**: Bar graphs showing time per step and rollout time per step across models, comparing UFT and RFT.  


### 7. Conclusions  
UFT effectively unifies SFT and RFT, leading to **better performance in learning new knowledge for LLMs**. UFT outperforms both SFT and RFT across tasks and model sizes, and it also enables **faster training**, making it a practical and effective method for fine-tuning LLMs.<|end_of_box|>

---

## Presentation 121

**Source**: `IMG20251204173146.jpg`

<|begin_of_box|>### 1. Title  
Learning Multi-Source and Robust Representations for Continual Learning  


### 2. Authors  
- Fei Ye, Yongcheng Zhong, Qihe Liu, Jingling Sun, Rongyao Hu, Shijie Zhou (University of Electronic Science and Technology of China)  
- Adrian G. Bors (University of York, UK)  


### 3. Main Contribution  
Addresses the challenge of **continual learning (CL)**—learning sequentially from tasks without catastrophic forgetting—by balancing **plasticity** (learning new tasks) and **stability** (preserving old knowledge). The contribution is the **LMSRR (Learning Multi-Source and Robust Representations)** framework, which uses multi-source ViT features, dynamic fusion, and adaptive regularization to achieve this balance.  


### 4. Methods  
The LMSRR framework includes three key components:  

1. **MSIDF (Multi-Scale Interaction & Dynamic Fusion)**:  
   - Fuses multi-source ViT features dynamically to enhance semantic richness.  
   - Uses **feature stacking** (combining outputs from \(T\) pretrained ViT backbones) and **multi-scale attention fusion** (learning dynamic attention weights per scale to fuse features).  

2. **MLRO (Multi-Level Representation Optimization)**:  
   - Maintains representation stability when learning new tasks.  
   - Uses **partial training** (only the last \(L'\) layers of each backbone are trainable; others are frozen) and **representation consistency loss** (minimizing the distance between current and frozen representations).  

3. **ARO (Adaptive Regularization Optimization)**:  
   - Avoids over-regularization and enables adaptive learning flexibility.  
   - Uses a **learnable switch vector** (each trainable layer has a switch gate sampled via Gumbel-Softmax for differentiability) and an **adaptive regularization term** (penalizing shifts in parameters using the switch gate to adaptively regulate optimization).  


### 5. Results  
Experiments were conducted on **standard datasets** (CIFAR-10, Tiny ImageNet, R-MNIST) and **complex datasets** (CIFAR-100, CUB-200, ImageNet-R, Cars196). Key findings:  

- **Performance**: LMSRR outperforms existing methods (e.g., EWC, SI, LwF, PNN, DAP, ER, GEM, A-GEM, iCaRL, FDR, GSS, HAL, DER, DER++, DER++(re)) in terms of **average** (performance across all tasks) and **last task** (performance on the most recent task) metrics.  
- **Stability-Plasticity Balance**: LMSRR achieves the best balance between stability (preserving old knowledge) and plasticity (learning new tasks) across all datasets and settings.  


### 6. Figures/Charts  
The poster includes several visualizations:  

- **Framework Overview**: A diagram illustrating the LMSRR framework, showing the flow of data through ViT backbones, feature stacking, MSIDF fusion, and the classifier.  

- **Ablation Study**: Three subplots:  
  - (a) **Same backbone comparison**: Bar chart showing performance (e.g., accuracy) of different methods under the same backbone.  
  - (b) **Forgetting curve**: Line chart showing the forgetting rate (or accuracy) over tasks, comparing LMSRR with other methods.  
  - (c) **Configuration comparison**: Bar chart comparing different configurations of MSIDF (e.g., different scales or fusion methods) in terms of performance.  


### 7. Conclusions  
The key takeaways are:  

- The LMSRR framework effectively addresses the challenges of continual learning by balancing plasticity and stability.  
- The use of multi-source ViT features (via MSIDF) enhances semantic richness, while MLRO and ARO ensure stability and adaptive learning, respectively.  
- Experiments on standard and complex datasets demonstrate that LMSRR outperforms existing methods, achieving the best stability-plasticity balance across all settings.<|end_of_box|>

---

## Presentation 122

**Source**: `IMG20251204173148.jpg`

<|begin_of_box|>### 1. Title  
Learning Multi-Source and Robust Representations for Continual Learning  


### 2. Authors  
- Fei Ye¹, Yongcheng Zhong¹, Qihe Liu¹, Adrian G. Bors², Jingling Sun¹, Rongyao Hu¹, Shijie Zhou¹  
- Affiliations: ¹University of Electronic Science and Technology of China; ²University of York, UK  


### 3. Main Contribution  
Addresses **continual learning (CL)** challenges (catastrophic forgetting, poor plasticity-stability balance) by proposing the **LMSRR framework**. LMSRR learns **multi-source and robust representations** to balance plasticity (learning new tasks) and stability (preserving prior knowledge).  


### 4. Methods  
LMSRR integrates three core components:  
1. **MSIDF (Multi-Scale Interaction & Dynamic Fusion)**:  
   - Fuses multi-source ViT features dynamically using **feature stacking** (stacking outputs from pretrained ViT backbones) and **multi-scale attention fusion** (learning dynamic attention weights per scale to enhance semantic richness).  

2. **MLRO (Multi-Level Representation Optimization)**:  
   - Maintains representation stability by **partially training** (only the last \(L'\) layers of each ViT backbone are trainable; others are frozen) and using a **representation consistency loss** (minimizes the distance between current and frozen representations to preserve prior knowledge).  

3. **ARO (Adaptive Regularization Optimization)**:  
   - Avoids over-regularization by using a **learnable switch vector** (Gumbel-Softmax for differentiability) to adaptively regulate the optimization process. The **adaptive regularization term** penalizes parameter shifts based on the switch gate, enabling flexible learning.  


### 5. Results  
Experiments were conducted on **standard datasets** (CIFAR-10, Tiny ImageNet, R-MNIST) and **complex datasets** (CIFAR-100, CUB-200, ImageNet-R, Cars196). Key findings:  
- **Performance**: LMSRR outperforms state-of-the-art methods (e.g., EWC, SI, LwF, PNN, DAP, ER, GEM, A-GEM, iCaRL, FDR, GSS, HAL, DER, DER++(re)) in terms of **average performance** (across all tasks) and **last task performance** (on the most recent task).  
- **Stability-Plasticity Balance**: LMSRR achieves the best balance between stability (preserving prior knowledge) and plasticity (learning new tasks), as confirmed by **forgetting curves** (showing minimal performance degradation on old tasks) and **ablation studies** (demonstrating the effectiveness of each component: MSIDF, MLRO, ARO)).  


### 6. Figures/Charts  
- **Framework Overview**: Diagram of the LMSRR framework, showing data flow through ViT backbones, feature stacking, MSIDF, and the classifier, with partial training and representation consistency loss.  
- **Ablation Study**: Three charts:  
  - (a) **Performance under same backbones**: Bar chart comparing LMSRR with other methods (e.g., EWC, SI, LwF) on standard datasets.  
  - (b) **Forgetting curves**: Line chart showing performance degradation on old tasks over time (tasks 1 to 10).  
  - (c) **Configuration comparison**: Bar chart comparing different MSIDF configurations (e.g., varying number of scales) on complex datasets.  
- **Results Tables**: Tables showing **standard dataset results** (CIFAR-10, Tiny ImageNet, R-MNIST) and **complex dataset results** (CIFAR-100, CUB-200, ImageNet-R, Cars196)) with columns for buffer size, method, average performance, and last task performance.  


### 7. Conclusions  
- The **LMSRR framework** effectively addresses the core challenges of continual learning (catastrophic forgetting, poor plasticity-stability balance) by learning **multi-source and robust representations**.  
- The three components (MSIDF, MLRO, ARO) work synergistically to achieve a **superior balance between plasticity (learning new tasks) and stability (preserving prior knowledge)**.  
- Experimental results on **standard and complex datasets** demonstrate that LMSRR outperforms existing state-of-the-art methods, confirming its **effectiveness, robustness, and practical value** for continual learning tasks.<|end_of_box|>

---

## Presentation 123

**Source**: `IMG20251204173152.jpg`

<|begin_of_box|>### 1. Title  
Learning Expandable and Adaptable Representations for Continual Learning  


### 2. Authors  
- **Ruilong Yu** (University of Electronic Science and Technology of China)  
- **Mingyan Liu** (Harbin Institute of Technology, Shenzhen, China)  
- **Fei Ye** (University of York, UK)  
- **Adrian G. Bors** (University of York, UK)  
- **Rongyao Hu** (University of Electronic Science and Technology of China)  
- **Jingling Sun** (University of Electronic Science and Technology of China)  
- **Shijie Zhou** (University of Electronic Science and Technology of China)  


### 3. Main Contribution  
Addresses the challenge of **multi-domain continual learning (MDCL)**, where models must learn sequential tasks across multiple evolving data domains without catastrophic forgetting. The core contribution is the **LEAR (Learning Expandable and Adaptable Representations)** framework, which optimizes three critical MDCL properties:  
- **Plasticity**: Rapid adaptation to novel domains.  
- **Stability**: Preservation of previously learned knowledge.  
- **Efficiency**: Computational/parameter efficiency when learning similar domains.  


### 4. Methods  
LEAR integrates five key components:  
1. **Collaborative Backbone**: A dynamic structure with a **global backbone** (incrementally updated to learn task-shared representations) and a **local backbone** (adapts to task-specific characteristics while preserving domain knowledge).  
2. **MI-Based Prediction Alignment (MIBPA)**: Maintains historical prediction consistency while updating the global backbone.  
3. **KL Divergence-Based Feature Alignment (KLDBFA)**: Models feature distributions as Gaussians and uses KL divergence to align current and historical feature distributions.  
4. **HSIC-Based Collaborative Optimization (HSICBCO)**: Minimizes statistical dependence between global and local backbones to capture distinct semantic information.  
5. **Expert Selection Mechanism (ESM)**: For each expert, constructs a Gaussian distribution (storing mean/sigma). For new tasks, ESM computes Mahalanobis distance between features and stored distributions, selects the expert with minimum distance, and initializes a new expert using its parameters.  


### 5. Results  
- **Experimental Setup**: Evaluated on 12 challenging datasets (e.g., C10, Disease, MNIST, RESISC45, EuroSAT) in a continual learning setting with severe distribution shifts.  
- **Performance**: LEAR consistently outperformed all baselines (e.g., DER+, CLS-ER, RanPAC) across challenging domains. For example, on the CDM task sequence, LEAR achieved an average accuracy of 85.80%, significantly outperforming the next-best baseline (81.92%).  
- **Ablation Studies**: Table 4 (Impact of Components) showed that all modules (MIBPA, KLDBFA, HSICBCO, ESM) contributed to performance gains. For example, removing ESM reduced average accuracy by 1.05% (from 85.80% to 84.75%).  
- **Robustness**: LEAR demonstrated robustness to domain ordering, maintaining consistent performance across all sequences (e.g., EuroSAT → TImg → ImgR → CUB200 → C100 → MNIST → RESISC45 → ChestX → C10 → Disease).  


### 6. Figures/Charts  
- **Multi-Domain Continual Learning Scenario**: Diagram illustrating multiple tasks (e.g., Medical, Natural, Aerial) with distinct data domains, showing the distribution pool and task sequence.  
- **Collaborative Backbone Architecture**: Diagram of the global backbone (frozen/updated incrementally) and local backbone (adapting to task-specific characteristics), with expert expansion.  
- **Training Phases Diagram**: Illustrates three training phases for task \(j+1\): (1) Knowledge preservation (freeze global/local backbones), (2) Freeze trained expert (freeze expert parameters), (3) Construct memory distribution (build distribution pool for ESM).  
- **Experimental Results Tables**:  
  - **Table 1**: Classification accuracy (%) of all testing datasets after learning the CDM task sequence.  
  - **Table 4**: Impact of individual/combined components on model performance in ETI.  


### 7. Conclusions  
- LEAR effectively addresses the challenges of multi-domain continual learning by optimizing plasticity, stability, and efficiency.  
- LEAR consistently outperforms existing baselines across challenging domains, demonstrating its effectiveness in handling severe distribution shifts.  
- The collaborative backbone structure, along with MIBPA, KLDBFA, HSICBCO, and ESM, all contribute to LEAR’s improved performance.  
- LEAR is robust to domain ordering, maintaining consistent performance across all sequences—critical for real-world applications where domain order may vary.<|end_of_box|>

---

## Presentation 124

**Source**: `IMG20251205101114.jpg`

<|begin_of_box|>### 1. Title  
Part 3: Scaling up post-training  


### 2. Authors  
Not provided (missing from OCR/slide).  


### 3. Main Contribution  
Analyzes the **trade-offs between SFT (Supervised Fine-Tuning) and RL (Reinforcement Learning) data allocation** under constrained post-training budgets. Focuses on balancing in-domain (ID) and out-of-domain (OOD) performance.  


### 4. Methods  
- **Post-training pipeline**: Pretrain → CPT (Continual Pre-Training) → SFT → RL.  
- **Data allocation experiments**: Fixed 100k examples total, varying SFT/RL allocation (10k–90k SFT, rest RL) using a "greedy" strategy.  
- **Model sizes**: Compared 1B and 4B parameter models.  


### 5. Results  
- **In-domain (ID) performance**:  
  - More SFT examples (e.g., 90k) **improve ID performance** (higher metric).  
  - More RL examples (e.g., 10k SFT) **degrade ID performance**.  
- **Out-of-domain (OOD) performance**:  
  - More RL examples (e.g., 10k SFT) **improve OOD performance** (higher metric).  
  - More SFT examples (e.g., 90k) **degrade OOD performance**.  
- **Model size impact**: 4B models generally outperform 1B models across allocations.  


### 6. Figures/Charts  
Two line graphs (ID and OOD) under "Greedy" data allocation:  
- **X-axis**: SFT/RL Data Allocation (K examples, 10–90).  
- **Y-axis**:  
  - Top graph: In-domain (ID) performance (0.125–0.200).  
  - Bottom graph: Out-of-domain (OOD) performance (0.26–0.30).  
- **Legend**: 1B (dots) and 4B (squares) model sizes.  


### 7. Conclusions  
Under constrained post-training data budgets:  
- **SFT prioritization** improves in-domain performance but weakens out-of-domain generalization.  
- **RL prioritization** improves out-of-domain performance but may degrade in-domain performance.  
- The **trade-off between SFT and RL data allocation** is critical for balancing in-domain and out-of-domain performance in post-training scaling.<|end_of_box|>

---

## Presentation 125

**Source**: `IMG20251205101310.jpg`

<|begin_of_box|>### Structured Summary of Conference Presentation Slide  

1. **Title**: Not provided (only the closing "Thank you!" slide is visible).  
2. **Authors**: Not provided (no author names or affiliations are visible).  
3. **Main Contribution**: Not provided (the closing slide does not contain details about the problem solved or core presentation content).  
4. **Methods**: Not provided (no information about algorithms, techniques, or approaches used is visible).  
5. **Results**: Not provided (no findings, metrics, or outcomes are visible).  
6. **Figures/Charts**: Two QR codes labeled "arXiv" and "Project Page" (likely linking to the research paper and project website, respectively).  
7. **Conclusions**: The presentation concludes with a "Thank you!" slide, indicating the end of the talk and gratitude to the audience.  


**Note**: Most details (title, authors, main contribution, methods, results) are missing because only the closing slide of the presentation is visible. The QR codes and "Thank you!" text are the only clear elements.<|end_of_box|>

---

## Presentation 126

**Source**: `IMG20251205102048.jpg`

<|begin_of_box|>### 1. Title  
LLaDA: Large Language Diffusion with mAsking  


### 2. Authors  
Author names and affiliations are **not provided** in the OCR text.  


### 3. Main Contribution  
LLaDA is a novel language model that **breaks the traditional autoregressive paradigm** and generates fluent, contextually appropriate language through a **diffusion process with masking**.  


### 4. Methods  
- **Diffusion with Masking**: LLaDA uses a diffusion-based approach (instead of autoregressive generation) to generate language. Masking is integrated into the diffusion process (likely inspired by masked language modeling).  
- **Conversation Example**: The slide demonstrates LLaDA’s ability to respond to user queries (e.g., choosing a pet, getting a cat) with contextually relevant, fluent language.  


### 5. Results  
- **Qualitative Performance**: LLaDA generates fluent, contextually appropriate responses in a conversation example (e.g., suggesting a cat for a busy user and providing practical tips for getting a cat).  
- **Limitations**: The slide does not provide **quantitative metrics** (e.g., BLEU, ROUGE, human evaluation scores) to validate LLaDA’s performance.  


### 6. Figures/Charts  
- **Conversation Visualization**: The slide includes a dialogue example between a user and LLaDA. The user asks about choosing a pet (cat vs. dog) and later about getting a cat. LLaDA’s responses are displayed with **highlighted words** (likely indicating attention or importance) and are formatted as a coherent, fluent paragraph.  


### 7. Conclusions  
- **Novelty**: LLaDA is a breakthrough in language modeling, as it replaces the traditional autoregressive paradigm with a diffusion-based approach using masking.  
- **Practical Utility**: The model demonstrates the ability to generate fluent, contextually relevant language in real-world conversation scenarios (e.g., pet adoption advice).  
- **Future Directions**: While the slide highlights qualitative success, future work should include quantitative evaluation (e.g., benchmarking against autoregressive models) and scaling the model to larger datasets.  


**Note**: Author names, affiliations, and quantitative results are missing from the provided OCR text. The summary is based on the visible content of the slide.<|end_of_box|>

---

## Presentation 127

**Source**: `IMG20251205102541.jpg`

<|begin_of_box|>### 1. Title  
Masked diffusion model: training objective  


### 2. Authors  
Ou et al. (affiliations not explicitly stated in the slide).  


### 3. Main Contribution  
Proposes a **masked diffusion model** that uses a Transformer to predict masked tokens from sequences with arbitrary mask ratios (without time embedding). The training objective is theoretically justified as approximate maximum likelihood estimation.  


### 4. Methods  
- **Model Architecture**: A Transformer that accepts masked sequences with arbitrary mask ratios (no time embedding) to predict masked tokens.  
- **Training Objective**: Cross-entropy loss on masked positions.  
- **Theoretical Justification**: Minimizing the random-ratio masked cross-entropy loss is equivalent to maximizing a variational lower bound of the log-likelihood (approximate maximum likelihood estimation).  


### 5. Results  
The slide does not explicitly report quantitative results (e.g., metrics, performance). However, it emphasizes the **theoretical equivalence** between the training objective and maximizing a variational lower bound of the log-likelihood.  


### 6. Figures/Charts  
A diagram on the right illustrates the pipeline:  
1. **Masking**: Tokens are masked independently with a mask ratio \( t \sim U(0,1) \).  
2. **Mask Predictor**: The Transformer model takes the masked sequence and predicts the masked tokens (visualized as orange/blue tokens at the bottom).  


### 7. Conclusions  
The masked diffusion model leverages a Transformer with arbitrary mask ratios (no time embedding) to predict masked tokens. The training objective (cross-entropy loss on masked positions) is theoretically justified as approximate maximum likelihood estimation, maximizing a variational lower bound of the log-likelihood. This approach provides a flexible framework for modeling discrete data with masked sequences.<|end_of_box|>

---

## Presentation 128

**Source**: `IMG20251205103500.jpg`

<|begin_of_box|>### Structured Summary of Conference Presentation Slide  

1. **Title**: Missing (slide only displays "Thanks!"; no title provided in OCR or image).  

2. **Authors**: Missing (OCR and slide do not mention author names or affiliations).  

3. **Main Contribution**: Open-source project (LLaDA) with code and evaluation code publicly available (supported by links to a demo and GitHub repository).  

4. **Methods**: Open-source code and interactive demo (links to `https://ml-gsai.github.io/LLaDA-demo/` and `https://github.com/ML-GSAI/LLaDA`). Specific algorithms/techniques are not described in the OCR or slide.  

5. **Results**: Missing (OCR and slide do not provide any results, metrics, or outcomes).  

6. **Figures/Charts**: Slide includes a QR code (labeled "Homepage") and a small image (possibly a poster or demo screenshot), but no specific figures/charts are described.  

7. **Conclusions**: Code and evaluation code for the LLaDA project are open source; the team invites others to use and explore the project.<|end_of_box|>

---

## Presentation 129

**Source**: `IMG20251205104746.jpg`

<|begin_of_box|>### 1. Title  
RLVR’s Effect on Reasoning Capacity Boundary  


### 2. Authors  
Author names and affiliations are **not provided** in the slide or OCR text.  


### 3. Main Contribution  
The presentation demonstrates the effect of **RLVR (Reinforcement Learning for Reasoning)** on the reasoning capacity boundary of large language models (LLMs). The key contribution is showing that RLVR consistently improves reasoning performance across diverse model families, scales, algorithms, domains, and benchmarks.  


### 4. Methods  
The study compares **base models** (without RLVR) to **RLVR models** (with RLVR) across:  
- **Model families**: Qwen, LLaMA, Mistral.  
- **Model scales**: 7B, 14B, 32B, 72B.  
- **RL algorithms**: PPO, GRPO, Reinforce++.  
- **Domains**: Math, code, visual reasoning.  
- **Benchmarks**: AIME, MATH500, Minerva, Olympiad.  


### 5. Results  
Across all tested variations (model families, scales, algorithms, domains, benchmarks), **RLVR models consistently outperform base models**. This is demonstrated by line graphs showing:  
- **Y-axis**: Performance metric (e.g., accuracy, coverage).  
- **X-axis**: Number of samples (ranging from 1 to 1024).  
- **Trend**: RLVR models (red lines) achieve higher performance than base models (blue lines) across all sample sizes.  


### 6. Figures/Charts  
The slide contains a grid of **line graphs** comparing base models (blue) vs. RLVR models (red) across:  
- **Benchmarks**: AIME24, MATH500, Minerva, Olympiad (rows).  
- **Model sizes**: Qwen-2.5-7B, 14B, 32B; LLaMA-3.1-8B (columns).  

Each graph shows that RLVR models consistently outperform base models, with the gap widening as the number of samples increases.  


### 7. Conclusions  
The key takeaways are:  
- **RLVR is a robust method** for enhancing the reasoning capacity of LLMs.  
- **Consistent improvement** is observed across diverse model families (Qwen, LLaMA, Mistral), scales (7B–72B), RL algorithms (PPO, GRPO, Reinforce++), domains (math, code, visual reasoning), and benchmarks (AIME, MATH500, Minerva, Olympiad).  
- The consistent pattern across all variations suggests that RLVR effectively pushes the reasoning capacity boundary of LLMs.<|end_of_box|>

---

## Presentation 130

**Source**: `IMG20251205105234.jpg`

<|begin_of_box|>### 1. Title  
Accuracy distribution analysis  


### 2. Authors  
Author names and affiliations are **not provided** in the OCR text.  


### 3. Main Contribution  
The presentation analyzes the accuracy distribution of a Reinforcement Learning (RL) model (RLVR) compared to a baseline (Base) model. The key contribution is identifying that RLVR’s performance gains stem from **improved sampling efficiency** rather than expanding the model’s reasoning boundary. Additionally, the RL model fails on problems where the baseline model has 0 accuracy.  


### 4. Methods  
The analysis compares two models:  
- **Base**: A baseline model (likely a non-RL approach).  
- **RL**: A Reinforcement Learning-based model (RLVR).  

The core method is **accuracy distribution analysis**, which visualizes the frequency of accuracy scores across predefined intervals for both models.  


### 5. Results  
- **Accuracy Distribution**: The bar chart shows that the RL model (RL) has a **higher frequency of high accuracy scores** (e.g., in the (0.9, 1.0] interval) compared to the Base model. Conversely, the Base model has a **higher frequency of low accuracy scores** (e.g., in the (0.0, 0.1] interval).  
- **Failure Cases**: The RL model fails on problems where the Base model has 0 accuracy (i.e., the Base model cannot solve these problems, and the RL model also fails).  
- **Gain Source**: The primary source of RLVR’s performance gains is **improved sampling efficiency** (i.e., the RL model is better at selecting or generating samples that lead to correct answers), rather than expanding the model’s ability to solve new or harder problems (i.e., “expanding reasoning boundary”).  


### 6. Figures/Charts  
A **bar chart** titled “Accuracy distribution analysis” is the key visualization. It includes:  
- **X-axis**: “Accuracy Interval” (e.g., (0.0, 0.1], (0.1, 0.2], ..., (0.9, 1.0])).  
- **Left Y-axis**: “Frequency” (range: 0–120), measuring how many problems fall into each accuracy interval.  
- **Right Y-axis**: “Percentage (%)” (range: 0–40), measuring the proportion of problems in each interval.  
- **Series**: Two bar series:  
  - **Base**: Teal bars, representing the baseline model.  
  - **RL**: Coral bars, representing the RL (RLVR) model.  

The chart clearly illustrates the shift in accuracy distribution: the RL model has more problems with high accuracy, while the Base model has more problems with low accuracy.  


### 7. Conclusions  
The key takeaways from the analysis are:  
1. **Gain Source**: The performance gains of the RLVR model are primarily due to **improved sampling efficiency** (i.e., better sample selection/generation) rather than expanding the model’s reasoning boundary (i.e., solving new or harder problems).  
2. **Failure Cases**: The RL model fails on problems where the baseline model has 0 accuracy, indicating that the RL model does not improve performance on problems that are completely unsolvable by the baseline model.  
3. **Accuracy Distribution Shift**: The RL model shifts the accuracy distribution toward higher accuracy intervals compared to the baseline model, but this shift is limited to problems that the baseline model can already solve (at least partially).  


### Notes on Missing Information  
- **Authors/Affiliations**: Not provided in the OCR text.  
- **Specific Model Details**: The exact architecture or training procedure of the RLVR model is not described in the slide.  
- **Metrics Beyond Accuracy**: The slide focuses on accuracy distribution, but other metrics (e.g., precision, recall, or computational efficiency) are not mentioned.<|end_of_box|>

---

## Presentation 131

**Source**: `IMG20251205105358.jpg`

<|begin_of_box|>### 1. Title  
Different RLVR Algorithms  


### 2. Authors  
Author names and affiliations are **not visible** on the slide (only a university seal is present).  


### 3. Main Contribution  
The presentation analyzes and compares the performance of various **Reinforcement Learning for Verbal Reasoning (RLVR)** algorithms. Key goals include evaluating their performance differences and quantifying their gap from optimal sampling efficiency.  


### 4. Methods  
- **Metric Definition**: Sample efficiency is measured using \( \Delta_{SE} = \text{Base pass@}k - \text{RL pass@}1 \), where "Base" refers to a non-RL baseline, and "RL" refers to the reinforced model.  
- **Algorithms Compared**: Qwen2.5-7B, GRPO, PPO, ReMax, RLOO, Reinforce++, and DAPO.  
- **Datasets**: Three benchmarks are used:  
  - *Omni-MATH-Train*: Training set.  
  - *Omni-MATH-Test (In Domain)*: In-domain test set.  
  - *MATH500 (Out of Domain)*: Out-of-domain test set.  


### 5. Results  
- **Performance Differences**: RLVR algorithms exhibit *slightly different performance* (evident from diverging curves in the charts).  
- **Sampling Efficiency Gap**: All algorithms remain *far from optimal sampling efficiency*, as quantified by \( \Delta_{SE} \):  
  - Omni-MATH-Train: \( \Delta_{SE} = 0.359 \)  
  - Omni-MATH-Test (In Domain): \( \Delta_{SE} = 0.410 \)  
  - MATH500 (Out of Domain): \( \Delta_{SE} = 0.206 \)  


### 6. Figures/Charts  
Three line charts visualize performance across datasets:  
- **Omni-MATH-Train**: X-axis = Number of Samples \( k \) (1–256); Y-axis = Metric (0.1–0.7). Curves show \( \Delta_{SE} = 0.359 \).  
- **Omni-MATH-Test (In Domain)**: Similar axes; \( \Delta_{SE} = 0.410 \).  
- **MATH500 (Out of Domain)**: X-axis = \( k \) (1–256); Y-axis = Metric (0.4–1.0). \( \Delta_{SE} = 0.206 \).  

Each chart includes multiple lines (legend: Qwen2.5-7B, GRPO, PPO, ReMax, RLOO, Reinforce++, DAPO)) showing algorithm-specific performance.  


### 7. Conclusions  
- RLVR algorithms have *slightly different performance* but none achieve optimal sampling efficiency.  
- The gap between the base model (pass@\( k \))) and the RL model (pass@1) remains *significant* across training, in-domain, and out-of-domain datasets.  
- There is substantial room for improvement in RLVR algorithms to enhance sampling efficiency.<|end_of_box|>

---

## Presentation 132

**Source**: `IMG20251205105714.jpg`

<|begin_of_box|>### 1. Title  
Discussion: Why RLVR Has Limitations  


### 2. Authors  
Author names and affiliations are **not provided** in the OCR text.  


### 3. Main Contribution  
The presentation analyzes the **limitations of Reinforcement Learning for LLMs (RLVR)** by comparing it to traditional RL (e.g., AlphaGo) and highlighting key differences in action space, training paradigms, and exploration challenges.  


### 4. Methods  
Key approaches and differences highlighted:  
- **Vast Action Space**: RL for Go has \(O(10^{768})\) action space, while RLVR for LLMs has \(O(10^{10,000})\) (orders of magnitude larger).  
- **Training Paradigms**: RL for Go trains "from scratch," while RLVR leverages **pretrained priors** (e.g., LLMs pretrained on large corpora).  
- **Exploration Challenges**: RLVR struggles to explore new patterns beyond pretrained priors due to:  
  - Vast action space (making exploration intractable).  
  - Naive exploration (e.g., token-level sampling, which is inefficient for large action spaces).  
  - Sparse reward (reward signals are infrequent, making it hard to learn from exploration).  


### 5. Results  
Main findings:  
- RLVR’s **pretrained priors** guide exploration but also restrict the model to stay within the prior’s distribution. This worsens the ability to explore new reasoning patterns (e.g., beyond the training data).  
- The **vast action space** of LLMs (orders of magnitude larger than Go’s action space) makes exploration intractable with naive methods (e.g., token-level sampling).  
- **Sparse reward** further exacerbates exploration challenges, as the model receives infrequent feedback to guide learning.  


### 6. Figures/Charts  
The slide uses **bullet-point lists** to organize key differences (e.g., action space, training paradigms) and limitations (e.g., exploration challenges). No specific charts or visualizations are mentioned in the OCR text.  


### 7. Conclusions  
Key takeaways:  
- RLVR has fundamental limitations due to the **vast action space** of LLMs, **naive exploration methods** (e.g., token-level sampling), and **sparse reward**.  
- **Pretrained priors** are a double-edged sword: they guide exploration and make reward learning possible, but they also restrict the model to stay within the prior’s distribution, worsening the ability to explore new reasoning patterns.  
- Future work on RLVR should address these limitations (e.g., developing more efficient exploration methods for large action spaces, designing denser reward signals, or balancing prior guidance with exploration of new patterns).<|end_of_box|>

---

## Presentation 133

**Source**: `IMG20251205113023.jpg`

<|begin_of_box|>### 1. Title  
SpecEdge: Scalable Edge-Assisted Serving Framework for Interactive LLMs  


### 2. Authors  
Jinwoo Park, Seunggeun Cho, Dongsu Han  
Affiliation: Korea Advanced Institute of Science and Technology (KAIST)  


### 3. Main Contribution  
Addresses two key challenges in LLM serving:  
- **Excessive Cost**: Current infrastructure relies on expensive datacenter GPUs, limiting widespread deployment.  
- **Underutilization of Edge GPUs**: Consumer-grade GPUs at the network edge are not effectively leveraged for production workloads.  

SpecEdge presents a **scalable edge-assisted serving framework** that combines edge GPUs (for token drafting) with server resources (for verification) to:  
- Reduce LLM serving costs by leveraging affordable consumer-grade GPUs.  
- Maintain LLM quality and interactive latency.  


### 4. Methods  
SpecEdge uses three core techniques to disaggregate LLM decoding and optimize resource utilization:  

#### a. Disaggregated LLM Decoding  
- **Edge-Side Drafting**: Offloads token drafting to edge GPUs (e.g., RTX 4090) while keeping **verification** on the server (e.g., A100).  
- **Speculative Decoding Disaggregation**: Splits speculative decoding into:  
  - **Edge-Based Drafting**: Generates multiple token candidates at the edge.  
  - **Server-Based Verification**: Verifies the edge-generated tokens on the server.  
- **Bandwidth Minimization**: Exchanges only **token outputs** (not intermediate model states) over the WAN, reducing network bandwidth usage.  

#### b. Proactive Draft Generation at the Edge  
- **Two-Phase Drafting**: Combines **initial drafting** (generating the first set of token candidates) with **proactive drafting** (generating additional candidates in parallel).  
- **Overlap with Server Verification**: Continues draft generation at the edge **during server verification**, eliminating idle time and improving resource utilization.  
- **Proactive Token Utilization**: Uses proactively generated tokens from the edge to align with server verification, reducing latency.  

#### c. Server-Side Pipeline-Aware Scheduling  
- **Exclusive Verification Focus**: Dedicates the server exclusively to **verification tasks** (no drafting), ensuring efficient use of server resources.  
- **Interleaved Verification**: Interleaves verification tasks across multiple user requests (e.g., User A and User B) to eliminate **server-side bubbles** (idle time between tasks).  
- **Pipeline-Aware Scheduling**: Adjusts **draft depth** (number of tokens drafted) and **draft width** (number of candidate tokens per draft) to match the **verification latency** (time to verify tokens on the server) and **network latency** (time to transfer tokens between edge and server).  


### 5. Results  
SpecEdge achieves significant improvements in cost efficiency, latency, and resource utilization:  

#### a. Cost Efficiency  
- **1.91x Average Cost Reduction**: Compared to a server-only environment, SpecEdge reduces LLM serving costs by an average of 1.91x.  
- **2.22x Average Server Throughput Increase**: By leveraging edge GPUs for drafting, the server can focus exclusively on verification, increasing server throughput by 2.22x on average.  

#### b. Latency Reduction  
- **11.24% Average Inter-Token Latency Reduction**: Even with a 14.07 ms round-trip time (RTT) between the server and edge, SpecEdge reduces inter-token latency by an average of 11.24%.  
- **Outperforms Server-Only Configurations**: SpecEdge’s latency reduction outperforms server-only configurations (with no network delay), demonstrating the framework’s ability to mitigate network latency.  

#### c. Resource Utilization  
- **Unlocking Consumer-Grade GPUs**: SpecEdge enables the utilization of widespread consumer-grade GPUs (e.g., RTX 4090) for LLM serving, unlocking previously untapped computational resources.  
- **Maximizing Edge-Server Resource Utilization**: By combining edge GPUs (for drafting) with server resources (for verification), SpecEdge maximizes resource utilization across both edge and server environments.  


### 6. Figures/Charts  
SpecEdge includes several key visualizations to illustrate its design and results:  

#### a. System Architecture Diagram  
- **Components**: Shows edge devices (e.g., RTX 4090) handling token drafting, a WAN connecting edge to server, and the server (e.g., A100) handling verification.  
- **Workflow**: Illustrates the disaggregated LLM decoding process: edge devices generate token drafts, send them to the server over the WAN, and the server verifies the tokens and sends back the final output.  

#### b. Draft Tree Submission and Expansion Diagrams  
- **Draft Tree Submission**: Shows the initial draft tree generated at the edge, with nodes representing token candidates.  
- **Proactive Draft Tree Expansion**: Illustrates the proactive drafting process, where the edge device expands the draft tree by adding new token candidates (using an "expansion head").  
- **Complete Draft Alignment**: Shows how the edge device aligns the expanded draft tree with the server’s verification process, ensuring that the proactively generated tokens are ready for verification.  
- **Post-Verification Update and Next Draft Submission**: Illustrates the cycle of draft generation and verification: after the server verifies the tokens, the edge device updates its draft tree and submits the next set of token drafts for verification.  

#### c. Server-Side Pipeline-Aware Scheduling Diagram  
- **Interleaved Verification Tasks**: Shows how the server interleaves verification tasks across multiple user requests (e.g., User A and User B). For example, the server might verify User A’s tokens, then User B’s tokens, and then User A’s tokens again, eliminating server-side bubbles.  
- **Pipeline-Aware Scheduling**: Illustrates how the server adjusts the draft depth and width to match the verification latency and network latency. For example, if the network latency is high, the server might increase the draft depth (number of tokens drafted) to ensure that the edge device has enough time to generate and send the tokens to the server.  

#### d. Evaluation Charts  
- **Token Cost Comparison**: Shows graphs comparing the token cost (e.g., cost per token) of SpecEdge with server-only and other approaches. For example, one graph (labeled (a) 14B-1.7B)) shows that SpecEdge has a lower token cost than server-only and other approaches, especially for larger models (e.g., 14B parameters).  
- **TPOT (Time Per Output Token) Comparison**: Shows graphs comparing the TPOT (time to generate one output token) of SpecEdge with server-only and other approaches. For example, one graph (labeled (c) 32B-1.7B)) shows that SpecEdge has a lower TPOT than server-only and other approaches, especially for larger models (e.g., 32B parameters).  
- **SpecEdge Setup Diagram**: Shows a map of the SpecEdge setup, with the server located in one city (e.g., Seoul) and the edge device located in another city (e.g., Busan), with a WAN connecting them. This diagram illustrates the real-world deployment of SpecEdge, where the edge device is located at the network edge (e.g., a user’s device or a local server) and the server is located in a datacenter.  


### 7. Conclusions  
SpecEdge addresses the key challenges of LLM serving by combining edge GPUs with server resources to create a scalable, cost-efficient, and low-latency serving framework. The key takeaways are:  

- **Cost Efficiency**: SpecEdge reduces LLM serving costs by an average of 1.91x compared to server-only environments, achieved by leveraging affordable consumer-grade GPUs at the network edge.  
- **Latency Reduction**: SpecEdge reduces inter-token latency by an average of 11.24%, even with a 14.07 ms round-trip time between the server and edge, outperforming server-only configurations with no network delay.  
- **Resource Utilization**: SpecEdge enables the utilization of widespread consumer-grade GPUs for LLM serving, unlocking previously untapped computational resources and making LLM serving more scalable and accessible.  
- **Quality and Latency Maintenance**: SpecEdge maintains LLM quality (e.g., accuracy of generated tokens) and interactive latency (e.g., time to respond to user queries) while reducing costs and latency, making it a practical solution for widespread LLM deployment.<|end_of_box|>

---

## Presentation 134

**Source**: `IMG20251205113219.jpg`

<|begin_of_box|>### 1. Title  
SuffixDecoding: Extreme Speculative Decoding for Emerging AI Applications  


### 2. Authors & Affiliations  
- **Gabriele Oliaro**: Snowflake AI Research (1), Carnegie Mellon University (2)  
- **Zhihao Jia**: Carnegie Mellon University (2)  
- **Daniel Campos**: Snowflake AI Research (1)  
- **Aurick Qiao**: Snowflake AI Research (1)  


### 3. Main Contribution  
SuffixDecoding is an **extreme speculative decoding method** designed to reduce latency in Large Language Model (LLM) agents. It achieves this by leveraging suffix trees to enable aggressive speculation while maintaining output quality.  


### 4. Methods  
Key techniques include:  
- **Two Suffix Trees**:  
  1. **Global Tree**: Caches all previous model outputs.  
  2. **Request Tree**: Tracks the current ongoing inference.  
- **Speculative Decoding Workflow**:  
  1. **Candidate Search**: Queries both trees with the recent token suffix to find historical continuations.  
  2. **Tree Expansion**: Gathers all candidates into a set of speculation options.  
  3. **Tree Scoring**: Prunes candidates to build a final, high-probability speculation tree.  
  4. **LLM Verification**: Validates the entire speculation tree in a single forward pass.  
- **Adaptive Speculation**: Adjusts speculation depth based on pattern match quality, using the formula: `MAX_SPEC = αp` (where `p` = pattern match length).  


### 5. Results  
- **Speedup**: Achieved a **5.3x end-to-end speedup** for agentic LLM workloads.  
- **No Model Training**: The method requires no retraining of the underlying LLM.  
- **Lossless Quality**: Maintains the same output quality as non-speculative decoding.  
- **Hybridization**: Can be combined with other speculation methods (e.g., for rapid open-ended generation).  


### 6. Figures/Charts  
- **Suffix Tree Cache Diagram**: Illustrates the flow from previous model outputs to a suffix tree cache, enabling aggressive speculation for fast LLM agents.  
- **Two Suffix Trees Workflow**: Visualizes the Global Tree (caching historical outputs) and Request Tree (tracking current inference), with steps for candidate search, tree expansion, scoring, and LLM verification.  
- **Adaptive Speculation Charts**: Two graphs showing the relationship between pattern match length (`p`) and `MAX_SPEC` (αp), demonstrating how adaptive speculation adjusts based on pattern quality.  


### 7. Conclusions  
- SuffixDecoding is a **highly effective speculative decoding method** for LLM agents, delivering significant speedup without sacrificing output quality.  
- The use of **two suffix trees** (Global and Request) enables efficient caching of historical outputs and tracking of current inference, supporting aggressive speculation.  
- **Adaptive speculation** based on pattern match quality allows the method to dynamically balance speed and accuracy.  
- The method is **flexible and practical**: it requires no model training and can be hybridized with other speculation techniques, making it suitable for a wide range of emerging AI applications.<|end_of_box|>

---

## Presentation 135

**Source**: `IMG20251205113423.jpg`

<|begin_of_box|>### 1. Title  
**a1: Scaling Reasoning in Diffusion Large Language Models via Reinforcement Learning**  


### 2. Authors  
- Siyan Zhao* (equal contribution)  
- Devaansh Gupta* (equal contribution)  
- Qinqing Zheng† (equal advising)  
- Aditya Grover† (equal advising)  


### 3. Main Contribution  
The work addresses the challenge of scaling reasoning capabilities in **diffusion large language models (dLLMs)**—a class of models that are strong alternatives to autoregressive LLMs but have not undergone reinforcement learning (RL) post-training.  

The core contribution is a method to apply **policy-gradient RL** to masked dLLMs, enabling state-of-the-art reasoning performance on math, logic, planning, and coding tasks.  


### 4. Methods  
The key technical approaches include:  

#### a. **Diffu-GRPO: Policy-Gradient for Diffusion LLMs**  
A custom policy-gradient algorithm designed for dLLMs, which addresses challenges like intractable exact likelihood and lack of chain-rule factorization.  

#### b. **Efficient One-Step Log-Prob Estimation**  
To overcome the intractability of exact log probabilities in dLLMs, the method uses a **mean-field decomposition** to derive a simple, one-step estimator for log probabilities.  

#### c. **Random Prompt Masking**  
During each gradient update iteration, the method applies **random masking patterns** to both the prompt (input) and completion (output) of the dLLM. This helps extract more learning signal from the model’s decoding process.  


### 5. Results  
The proposed method (**d1-LLaDA**) achieves **state-of-the-art performance** on a range of reasoning tasks, outperforming baseline dLLMs (e.g., LLaDA) and other RL-based methods. Key results include:  

#### a. **Math and Logic Tasks**  
- **GSM8K (Math)**: d1-LLaDA achieves 82.1% accuracy, outperforming LLaDA (78.2%).  
- **MATH500 (Math)**: d1-LLaDA achieves 40.2% accuracy, outperforming LLaDA (36.2%).  
- **Countdown (Logic)**: d1-LLaDA achieves 42.2% accuracy, outperforming LLaDA (20.7%).  

#### b. **Coding Tasks**  
- **HumanEval (Coding)**: d1-LLaDA achieves 39.7% accuracy, outperforming LLaDA-SB-Instruct (27.4%).  
- **MBPP (Coding)**: d1-LLaDA achieves 42.8% accuracy, outperforming LLaDA-SB-Instruct (35.3%).  

#### c. **Ablation Studies**  
- **Effect of Random Masking**: Line charts show that adding random masking to the prompt and completion increases the learning signal extracted from the model, leading to improved performance.  


### 6. Figures/Charts  
The poster includes several key visualizations:  

#### a. **Bar Charts: Accuracy Comparison**  
- **GSM8K, MATH500, Countdown**: Bar charts compare the accuracy of LLaDA (yellow bars) vs. d1-LLaDA (blue bars) on these tasks. The charts clearly show d1-LLaDA outperforming LLaDA across all tasks.  

#### b. **Line Charts: Effect of Random Masking**  
- **Learning Signal Extraction**: Line charts plot the "learning signal" (e.g., per-token log probability) extracted from the model as a function of the number of gradient update iterations. The charts show that random masking increases the learning signal over time, leading to better model performance.  

#### c. **Tables: Detailed Results**  
- **Math and Coding Tasks**: Tables present detailed results on math (GSM8K, MATH500) and coding (HumanEval, MBPP) tasks. The tables compare baseline models (e.g., LLaDA-SB-Instruct, SFT) with the proposed method (d1-LLaDA), showing clear improvements in accuracy.  


### 7. Conclusions  
The key takeaways from the work are:  

1. **Diffusion LLMs as Strong Alternatives**: dLLMs (e.g., LLaDA, Dream) are viable alternatives to autoregressive LLMs, but they have not been optimized for reasoning tasks via RL post-training.  

2. **Challenges of RL for Masked dLLMs**: Applying policy-gradient RL to masked dLLMs is challenging due to:  
   - The need for token/sequence-level log probabilities, which are intractable to compute exactly in dLLMs.  
   - The lack of chain-rule factorization in dLLMs, which complicates gradient computation.  

3. **State-of-the-Art Performance via Diffu-GRPO**: The proposed Diffu-GRPO method, which combines efficient one-step log-prob estimation and random prompt masking, achieves state-of-the-art performance on math, logic, planning, and coding tasks. This demonstrates the effectiveness of applying RL to dLLMs for scaling reasoning capabilities.  

4. **Generalizability of the Method**: The method is generalizable to other dLLMs and reasoning tasks, as evidenced by its strong performance across a diverse set of tasks (math, logic, coding).  

In summary, the work provides a novel and effective approach to scaling reasoning in diffusion LLMs via reinforcement learning, achieving state-of-the-art results on a range of challenging tasks.<|end_of_box|>

---

## Presentation 136

**Source**: `IMG20251205114302.jpg`

<|begin_of_box|>### 1. Title  
**FACT: Mitigating Inconsistent Hallucinations in LLMs via Fact-Driven Alternating Code-Text Training**  


### 2. Authors & Affiliations  
- **Authors**: Xinxin You, Qixin Sun, Chenwei Yan, Xiao Zhang, Chen Ning, Xiangling Fu, Si Liu, Guoping Hu, Shijin Wang, Ji Wu, Xien Liu.  
- **Affiliations**: Tsinghua University (Department of Electronic Engineering) and Beijing University of Aeronautics and Astronautics (BUAA).  


### 3. Main Contribution  
Addresses **inconsistent hallucinations** in large language models (LLMs)—a critical challenge undermining fact-based reasoning in real-world applications. Proposes **FACT** (Fact-driven Alternating Code-text Training), a novel framework that alternates between *text-to-code* and *code-to-text* prediction to mitigate these hallucinations.  


### 4. Methods  
Key techniques include:  
- **Text Filtering for Implicit Facts**: Filters input texts to retain only those with factual content suitable for structured code representation. Uses an LLM-based filtering mechanism (*Ellm*) to validate text suitability.  
- **Alternating Code-Text Training**: An alternating training paradigm between *text-to-code* (mapping text to code) and *code-to-text* (mapping code back to text) prediction. Promotes alignment of both modalities in a shared latent space, using pseudo-label supervision and mutual supervision.  
- **Quality Assessment**: Ensures generated code is *syntactically correct* and *semantically faithful* to the source text:  
  - **Syntactic Validity**: Executes generated code with a Python interpreter; only syntactically correct code is retained.  
  - **Semantic Fidelity via Reverse Reconstruction**: Substitutes placeholder variables in generated code with model-generated text (entities, attributes, relations). Executes the code and substitutes variables with runtime values to assess if the code preserves the original text’s facts and meaning.  


### 5. Results  
- **Reduction in Hallucinations**: FACT reduces inconsistent hallucinations by **2.7%–8.0%** and improves overall performance by **2.5%–6.1%** on three leading LLMs and four datasets (covering QA and summarization tasks).  
- **Ablation Studies**: Highlight the necessity of all FACT modules (text filtering, alternating training, quality assessment) for achieving observed improvements.  


### 6. Figures/Charts  
- **Fig 1**: Illustrates *input-conflicting* (e.g., LLM misinterprets user preferences) and *context-conflicting* (e.g., LLM changes output mid-response) hallucinations in LLMs, and how FACT resolves these.  
- **Fig 2**: High-level overview of FACT, showing the flow from *text filtering*, *alternating code-text training*, to *quality assessment*.  
- **Fig 3**: Simplified example of mapping a text segment (e.g., biographical fact about a person) to corresponding code (e.g., Python class with attributes like name, birth date).  


### 7. Conclusions  
- FACT is a novel framework that effectively mitigates inconsistent hallucinations in LLMs by leveraging *fact-driven alternating code-text training*.  
- The framework addresses limitations of existing methods by incorporating: (1) text filtering for implicit facts, (2) alternating code-text training for mutual supervision, and (3) a two-stage quality assessment for syntactic/semantic correctness.  
- Experiments demonstrate FACT significantly reduces inconsistent hallucinations and improves performance on diverse tasks, establishing a new paradigm for addressing persistent hallucination challenges in LLMs.  
- FACT not only mitigates hallucinations but also lays a foundation for more trustworthy, robust deployment of LLMs in real-world, fact-intensive reasoning scenarios.<|end_of_box|>

---

## Presentation 137

**Source**: `IMG20251205114545.jpg`

<|begin_of_box|>### 1. Title  
Training Language Models to Reason Efficiently  


### 2. Authors  
Daman Arora, Andrea Zanette  
Affiliation: Carnegie Mellon University  


### 3. Main Contribution  
Addresses the problem of reasoning LLMs (e.g., DeepSeek-R1) using excessive tokens for simple problems, leading to high latency, costs, and environmental harm. Presents a method to incentivize **shorter but correct responses** to improve efficiency.  


### 4. Methods  
- **Reinforcement Learning (RL)**: Used to balance correctness and response length.  
- **Objective Function**: Modifies the standard correctness objective to include a length penalty:  
  \( r(x,y) = \mathbb{I}_{\text{correct}}(x,y)} \left(1 - \alpha \cdot \sigma\left(\frac{\text{LEN}(y) - \text{MEAN}(x)}{\text{STD}(x)}}\right)\right) \)  
  where \( \alpha \) controls the accuracy-efficiency tradeoff, \( \sigma \) is the sigmoid function, and \( \text{MEAN}(x)/\text{STD}(x) \) normalize response length.  
- **Training**: R1-Distilled Qwen 1.5B and 7B models trained on math (GSM8K, MATH500, AIME2024), logical, and commonsense reasoning datasets.  
- **Baselines**: SFT (on shortest correct responses) and DPO (on pairs of shortest/longest correct responses).  


### 5. Results  
- **Pareto Front**: The method is closer to the Pareto front (balancing accuracy and token usage) than baselines.  
- **Tradeoff Control**: Higher \( \alpha \) values reduce token usage at a slight accuracy cost.  
- **Difficulty-Aware Compression**: After training, CoT length reduction depends on problem difficulty:  
  - Easier problems (e.g., GSM8K): Shorter CoT.  
  - Harder problems (e.g., AIME2024): Longer CoT.  
- **Public Availability**: Code and models are publicly available.  


### 6. Figures/Charts  
- **Normalized Accuracy vs. Normalized Tokens**: Two scatter plots (1.5B and 7B models) comparing the method (red dots) with baselines (SFT: green, DPO: blue). The x-axis is normalized tokens (response length), and the y-axis is normalized accuracy.  
- **Difficulty-Aware Compression Bar Graphs**: Three bar charts (GSM8K, MATH500, AIME2024) showing token usage (or CoT length) across methods (e.g., Ours, Full Reasoning). Easier datasets (GSM8K) show larger token reductions for the method.  


### 7. Conclusions  
- The RL-based method effectively balances correctness and response length in reasoning LLMs, outperforming baselines on the Pareto front.  
- The method is **controllable** (via \( \alpha \)), **simple**, and publicly available, enabling reproducibility.  
- Results demonstrate **difficulty-aware compression** of CoT length, where easier problems use shorter reasoning paths.  
- The work has inspired further research in efficient reasoning for LLMs.<|end_of_box|>

---

## Presentation 138

**Source**: `IMG20251205115131.jpg`

<|begin_of_box|>### 1. Title  
Steering Information Utility in Key-Value Memory for Language Model Post-Training  


### 2. Authors  
Chunyuan Deng, Ruidi Chang, Hanjie Chen  
(Affiliations: Rice University, Neural Information Processing Systems (NIPS))  


### 3. Main Contribution  
Addresses the problem of **controlling the interplay between pre-training and post-training** in language models. Proposes a method to steer the key-value memory in Transformer Feed-Forward Networks (FFNs) to manage this interplay, enabling better generalization in supervised fine-tuning (SFT).  


### 4. Methods  
- **Core Idea**: Transformer FFNs act as **key-value memory**, where:  
  - *Key coefficients* (\(k\)) control the engagement of pre-training memory.  
  - *Value vectors* (\(v\)) are information-dense from pre-training.  
- **Two Steering Methods**:  
  - **M1: Prosaic Steering**:  
    - Intervention: Set low \(k\) values to the average level.  
    - Regularization: Use the entropy of \(k\) as an additional loss term.  
  - **M2: Careful Steering**:  
    - Involves a *decoding head* and *memory vector* to carefully steer \(k\).  


### 5. Results  
- **Generalization in SFT**: The method demonstrates that SFT can generalize when key-value memory is properly steered.  
- **OOD Performance**: A bar chart (titled *OOD Model Performance Comparison*) shows accuracy across 7+ OOD datasets (e.g., AddSub, MAWPS, SVAMP). The proposed methods outperform baselines (e.g., base model, vanilla SFT) with consistent gains.  
- **Plug-and-Play**: The method is a plug-and-play module that achieves consistent gains over 10+ benchmarks.  


### 6. Figures/Charts  
- **Bar Chart**: *OOD Model Performance Comparison* (x-axis: OOD datasets; y-axis: accuracy). Bars represent different model variants (e.g., base model, vanilla SFT, proposed methods). The proposed methods show higher accuracy across datasets.  
- **Diagram**: Illustrates the *interplay between pre-training and post-training* using a seesaw-like balance (large dashed circle vs. small green circle) to represent the control of this interplay.  


### 7. Conclusions  
- Controlling the **key coefficient distribution** in Transformer FFNs (key-value memory) is critical for managing the interplay between pre-training and post-training.  
- The proposed **Prosaic and Careful Steering** methods are plug-and-play, achieve consistent gains over 10+ benchmarks, and demonstrate that SFT can generalize when key-value memory is properly steered.<|end_of_box|>

---

## Presentation 139

**Source**: `IMG20251205115200.jpg`

<|begin_of_box|>### 1. Title  
Scalable Best-of-N Selection for Large Language Models via Self-Certainty  


### 2. Authors  
- Zhewei Kang (UC Berkeley)  
- Xuandong Zhao (UC Berkeley)  
- Dawn Song (UC Berkeley)  


### 3. Main Contribution  
Addresses the scalability of **Best-of-N selection** for large language models (LLMs). Existing methods (e.g., reward models, self-consistency) suffer from computational inefficiency, inability to handle open-ended tasks, or limited sample scalability. The work introduces **self-certainty**—a scalable confidence metric derived from LLMs’ internal uncertainty—to proxy reward and select high-quality samples.  


### 4. Methods  
- **Self-Certainty as a Confidence Metric**: Defined using KL divergence between the uniform distribution and the model’s token-level distribution:  
  \[
  \text{Self-certainty}(o|q) = \frac{1}{|o| \cdot |\mathcal{V}|}} \sum_{i=1}^{|o|} \sum_{j=1}^{|\mathcal{V}|}} \log\left(|\mathcal{V}| \cdot p_{\pi_\theta}(j|q, o_{<i}})\right)
  \]  
- **Token-Level Probabilistic Confidence**: Calculated using perplexity (AvgLogP) and token-level probability metrics.  
- **Distributional Confidence**: Aggregates token-level confidence across the response using metrics like KL divergence, entropy, and Gini impurity.  
- **Self-Certainty with Voting**: Combines self-certainty with voting methods (e.g., Borda ranking) to improve selection:  
  \[
  v(r) = (N - r + 1)^p \quad (\text{where } r \text{ is the ranking of each answer})
  \]  


### 5. Results  
- **Scalability**: Self-certainty scales better than existing methods (e.g., self-consistency, USC) as the number of candidate responses (\(N\)) increases.  
- **Correlation with Correctness**: Self-certainty correlates strongly with response correctness (e.g., higher self-certainty for correct responses in the LiveBench-MATH dataset).  
- **No Bias Toward Longer Responses**: Unlike metrics like negative perplexity, self-certainty is not biased toward longer responses (shown in response length vs. self-certainty plots).  
- **Performance with Voting**: Combining self-certainty with Borda voting (e.g., \(p=1\)) improves performance, especially for larger \(N\) (e.g., \(N=64\)) on the MATH and CRUX datasets.  


### 6. Figures/Charts  
- **LiveBench-MATH Plots**:  
  - Line plot: Accuracy vs. \(N\) for self-certainty, negative perplexity, and entropy.  
  - Histograms: Distribution of self-certainty and negative perplexity for correct/incorrect/no-answer responses.  
- **Response Length vs. Confidence Plots**: Scatter plots showing the relationship between response length and self-certainty, token-level perplexity, entropy, and Gini impurity (MATH dataset).  
- **Self-Certainty with Voting Plots**: Line plots showing accuracy vs. \(N\) for greedy, first-answer, self-consistency, self-certainty, and Borda voting (MATH/CRUX datasets).  
- **Example of Self-Certainty with Voting**: Table showing example responses with self-certainty scores and Borda voting results.  


### 7. Conclusions  
- Self-certainty is a **scalable, effective metric** for Best-of-N selection in LLMs, addressing the limitations of existing methods.  
- Self-certainty **correlates strongly with response correctness** and is **not biased toward longer responses**, making it suitable for a wide range of tasks.  
- Combining self-certainty with **voting methods (e.g., Borda ranking)** further improves performance, especially for larger \(N\).  
- The method is **computationally efficient and scalable**, making it practical for real-world LLM applications.<|end_of_box|>

---

## Presentation 140

**Source**: `IMG20251205115313.jpg`

<|begin_of_box|>### 1. Title  
*LoRA vs Full Fine-tuning: An Illusion of Equivalence*  


### 2. Authors  
Reece Shuttleworth, Jacob Andreas, Antonio Torralba, Pratyusha Sharma (MIT CSAIL)  


### 3. Main Contribution  
LoRA (Low-Rank Adaptation) and full fine-tuning learn **structurally different solutions**. LoRA forgets less than full fine-tuning, and its forgetting is **reversible with a simple post-training intervention**.  


### 4. Methods  
- **Comparison Framework**: Analyze LoRA (low-rank adaptation) vs. full fine-tuning across tasks.  
- **Intruder Dimensions**: Define "intruder dimensions" as new, high-ranking singular vectors introduced by LoRA (absent in full fine-tuning).  
- **Continual Learning Setup**: Test models in a sequential task setup (repeatedly initializing new LoRA adapters and training on many tasks).  
- **Forgetting Reversal**: Intervene post-training by scaling intruder dimensions (using a scaling factor λ) to reverse forgetting.  


### 5. Results  
- **Structural Differences**: LoRA and full fine-tuning learn distinct solutions (evidenced by differences in singular vectors).  
- **Forgetting Metrics**: LoRA forgets less than full fine-tuning, even when equally well fit (across datasets like MNLI, QQP, FEVER).  
- **Continual Learning**: In sequential task training, LoRA accumulates intruder dimensions and forgets **more** than full fine-tuning (contrary to initial hypotheses).  
- **Reversibility of Forgetting**: Scaling intruder dimensions (via λ) reverses forgetting: it has **little impact on test performance** but a **large impact on loss**.  


### 6. Figures/Charts  
- **Singular Vector Plots**: Compare singular vectors of full fine-tuning vs. LoRA (r=64), showing structural differences.  
- **Forgetting Metrics**: Line plots of forgetting rate across datasets (MNLI, QQP, FEVER) for LoRA and full fine-tuning.  
- **Similarity Matrices**: Heatmaps of similarity matrices for LoRA (r=8) and full fine-tuning during continual learning, showing accumulation of intruder dimensions.  
- **Scaling Factor Plots**: Line plots of test performance and loss vs. scaling factor λ (for LLaMA2-7B and RoBERTa-base), demonstrating reversibility of forgetting.  


### 7. Conclusions  
- **Non-Equivalence**: LoRA and full fine-tuning are not equivalent—they learn structurally different solutions.  
- **Forgetting Tradeoffs**: LoRA forgets less than full fine-tuning, but this does not make it better for continual learning (since it accumulates intruder dimensions and forgets more in sequential task setups).  
- **Reversible Forgetting**: Forgetting in LoRA is reversible with a simple post-training intervention (scaling intruder dimensions), which has minimal impact on test performance but a large impact on loss.<|end_of_box|>

---

## Presentation 141

**Source**: `IMG20251205155751.jpg`

<|begin_of_box|>### 1. Title  
The five building blocks of scale  


### 2. Authors  
Author names and affiliations are **not provided** in the slide or OCR text.  


### 3. Main Contribution  
The presentation focuses on identifying and analyzing **five key building blocks for scaling machine learning models**:  
- Self-Supervision  
- Data Scale  
- Signal Density (bits)  
- Stabilized Training  
- Network Scale  

The outline suggests the presentation will:  
1. Explain the importance of each component.  
2. Present empirical results from experiments.  
3. Discuss key lessons, experiments, and future implications.  


### 4. Methods  
The slide does not explicitly detail methods, but the outline implies **empirical analysis** of the five building blocks. Likely methods include:  
- Ablation studies to isolate the impact of each component.  
- Scaling experiments (e.g., varying data size, network capacity, or signal density).  
- Empirical evaluation of model performance (e.g., accuracy, loss) under different configurations of the building blocks.  


### 5. Results  
The slide does not present **specific empirical results** (e.g., metrics, numerical outcomes, or comparative performance). The outline mentions "main empirical results" but these are not visible in the provided slide.  


### 6. Figures/Charts  
The slide contains a **text-based list** of the five building blocks and an outline of the presentation. No figures, charts, or visualizations are visible in the provided slide.  


### 7. Conclusions  
The slide does not explicitly state conclusions, but the outline implies that conclusions will summarize:  
- The **importance of each building block** for scaling models.  
- **Key lessons** from experiments (e.g., trade-offs between components, optimal configurations).  
- **Future implications** for scaling machine learning models (e.g., directions for research, practical applications).  


### Summary of Missing Information  
- **Authors/affiliations**: Not provided.  
- **Specific results/metrics**: Not visible in the slide.  
- **Figures/charts**: Not present in the provided slide.  

The presentation appears to focus on **conceptual and empirical analysis** of the five building blocks of scale, with a focus on their importance, experimental validation, and future directions.<|end_of_box|>

---

## Presentation 142

**Source**: `IMG20251205160608.jpg`

<|begin_of_box|>### 1. Title  
What happens when we test the limits of scale? Up to 1000 layers...  


### 2. Authors  
Authors and affiliations are not provided in the slide or OCR text.  


### 3. Main Contribution  
The presentation explores how increasing the number of layers (up to 1000) in a neural network affects performance in a complex reinforcement learning task: the *Humanoid U Maze*.  


### 4. Methods  
- **Task**: *Humanoid U Maze*, a reinforcement learning environment where an agent (humanoid) navigates a maze to reach a goal.  
- **Variable**: Number of layers (depth) in the model, tested at 4, 64, 256, and 1024 layers.  
- **Metric**: *Time at Goal* (y-axis), the time (in arbitrary units) taken for the agent to reach the goal in the maze.  


### 5. Results  
The line chart (see *Figures/Charts*) shows that:  
- **Depth 4** (faintest line) has the lowest *Time at Goal* (best performance) across all environment steps.  
- As depth increases (64 → 256 → 1024), *Time at Goal* increases (worse performance) at higher environment steps (e.g., 120M env steps).  
- Depth 1024 (darkest line) has the highest *Time at Goal* (worst performance) at 120M env steps.  


### 6. Figures/Charts  
A line chart titled *Humanoid U Maze* visualizes the relationship between environment steps (x-axis: *Env step (M)*, 0–120M) and *Time at Goal* (y-axis: 0–150). Four lines represent different model depths:  
- Depth 4 (faintest, light blue)  
- Depth 64 (medium blue)  
- Depth 256 (dark blue)  
- Depth 1024 (darkest, black)  

The chart shows that deeper models (higher depths) perform worse (higher *Time at Goal*) at later environment steps.  


### 7. Conclusions  
The key takeaway is that **excessive scaling of model depth (up to 1000 layers) leads to diminishing or negative returns in performance** for the *Humanoid U Maze* task. Specifically:  
- Shallow models (e.g., depth 4) perform best (lowest *Time at Goal*).  
- Deeper models (e.g., depth 1024) perform worse (higher *Time at Goal*) at higher environment steps.  

This suggests that there are practical limits to scaling model depth in complex reinforcement learning tasks, and that optimal depth may depend on the task complexity and environment steps.<|end_of_box|>

---

## Presentation 143

**Source**: `IMG20251205161109.jpg`

<|begin_of_box|>### 1. Title  
Can scaling depth enhance the underlying learned representations?  


### 2. Authors  
Information not provided (no author names/affiliations visible in the slide or OCR text).  


### 3. Main Contribution  
Explores whether increasing the depth of a model (e.g., neural network) improves the quality of learned representations in a navigation task (maze with a goal).  


### 4. Methods  
- **Model Depth Comparison**: Trained two models with different depths: *Depth 4* (shallow) and *Depth 64* (deep).  
- **Task Environment**: A maze-like environment with a yellow square labeled "G" (goal) at the bottom left. A circle (starting point) is located in the top left of the maze.  
- **Representation Visualization**: Heatmaps (color-coded from yellow to blue) were used to visualize learned representations (likely Q-values or a similar metric), where yellow indicates higher values and blue lower.  


### 5. Results  
- The deeper model (*Depth 64*) exhibits more focused and higher Q-values around the goal ("G") and along the inner edge of the maze.  
- The shallower model (*Depth 4*) has less defined representations, with more spread-out or lower Q-values around the goal and edges.  


### 6. Figures/Charts  
Two side-by-side heatmaps:  
- **Left (Depth 4)**: Depicts a maze with a yellow "G" (goal) at the bottom left. A circle (starting point) is in the top left. The heatmap uses a color scale from yellow (higher values, ~-5) to blue (lower values, ~-25).  
- **Right (Depth 64)**: Shows the same maze structure but with a more focused heatmap. The color scale ranges from yellow (higher values, ~-4) to blue (lower values, ~-16)). The deeper model’s heatmap highlights higher values around the goal and inner edge, compared to the shallower model.  


### 7. Conclusions  
Scaling depth (increasing model depth) enhances the underlying learned representations. This is evidenced by the deeper model (*Depth 64*) producing more focused, higher Q-values around the goal and along the inner edge of the maze, compared to the shallower model (*Depth 4*). The conclusion supports the hypothesis that increasing model depth can improve the quality of learned representations in navigation tasks.<|end_of_box|>

---

## Presentation 144

**Source**: `IMG20251205161157.jpg`

<|begin_of_box|>### 1. Title  
The underlying mechanism of RL scaling: Expressivity vs Exploration?  


### 2. Authors  
Ostrovski et al. (2021), Chen et al. (2025) (affiliations not specified).  


### 3. Main Contribution  
Proposes a "Tandem" RL experiment design to disentangle the underlying mechanism of RL scaling—whether it stems from **model expressivity** (capacity to learn from fixed data) or **exploration** (ability to collect diverse data).  


### 4. Methods  
The "Tandem" design uses three components:  
- **Collector**: Trained as usual, collects data, and populates a shared replay buffer.  
- **Shallow**: Does not collect data; learns only from the shared replay buffer.  
- **Deep**: Same as "Shallow"—no data collection, learns from the shared buffer.  

This setup **holds the data distribution fixed** (via the Collector’s buffer) to isolate the effect of model depth (expressivity) vs data collection (exploration).  


### 5. Results  
The slide does not explicitly report results, but the "Tandem" design is framed as a tool to test whether RL scaling is driven by expressivity (deep models learning better from fixed data) or exploration (Collector’s ability to collect more diverse data).  


### 6. Figures/Charts  
A diagram with three horizontal arrows:  
- **Green arrow (Collector)**: Labeled "Trained as usual".  
- **Blue arrow (Shallow)**: Labeled with text explaining it does not collect data and learns from the shared replay buffer.  
- **Orange arrow (Deep)**: Same as "Shallow"—no data collection, learns from the shared buffer.  

This diagram visually represents the "Tandem" experiment design and the roles of each component.  


### 7. Conclusions  
The "Tandem" RL experiment design is a key tool to disentangle the underlying mechanism of RL scaling. By holding the data distribution fixed (via the Collector’s replay buffer), the design allows isolating the effect of **model expressivity** (deep vs shallow models learning from fixed data) vs **exploration** (Collector’s ability to collect diverse data) on RL performance scaling.<|end_of_box|>

---

## Presentation 145

**Source**: `IMG20251205161315.jpg`

<|begin_of_box|>### 1. Title  
1000 Layer Networks for Self-Supervised RL: Scaling Depth Can Enable New Goal-Reaching Capabilities  


### 2. Authors  
- **Kevin Wang**: Princeton University  
- **Ishaan Javali**: Princeton University  
- **Michal Bortkiewicz**: Warsaw University of Technology  
- **Tomasz Trzcinski**: Warsaw University of Technology, Tooploox, IDEAS Research Institute  
- **Benjamin Eysenbach**: Princeton University  


### 3. Main Contribution  
The presentation explores how scaling network depth (up to 1000 layers) in **self-supervised reinforcement learning (RL)** enables new goal-reaching capabilities. The core hypothesis is that increased depth, combined with other scaling factors, improves performance in self-supervised RL.  


### 4. Methods  
The presentation outlines **"the five building blocks of scale"** as the key framework for scaling self-supervised RL:  
1. **Self-supervised Learning**: Leverages unlabeled data to learn representations.  
2. **Data Scale**: Increases the volume of training data.  
3. **Signal Density**: Enhances the richness of signals (e.g., rewards, observations) in the data.  
4. **Architectural Stability**: Ensures the network architecture remains robust as depth increases.  
5. **Network Depth**: Scales the number of layers in the network (up to 1000 layers).  


### 5. Results  
The presentation states that scaling depth (up to 1000 layers) **"jointly contribute to improved performance"** in self-supervised RL, enabling new goal-reaching capabilities. However, **specific quantitative metrics (e.g., success rates, reward scores) or comparative results (e.g., vs. shallower networks) are not provided** in the OCR text.  


### 6. Figures/Charts  
The OCR text does not mention any specific figures, charts, or visualizations. The slide includes a "Questions?" section, author information, the five building blocks, and a poster session notice, but no detailed visualizations are described.  


### 7. Conclusions  
The key takeaways are:  
- Scaling network depth (up to 1000 layers) within the framework of self-supervised RL, combined with the five building blocks of scale, enables new goal-reaching capabilities and improves performance.  
- The presentation concludes with a note that there are **many directions for future work** and **remaining unsolved open problems** in scaling self-supervised RL.  


### Notes on Missing Information  
- **Results**: Specific quantitative metrics (e.g., success rates, reward scores) or comparative results (e.g., vs. shallower networks) are not provided in the OCR text.  
- **Figures/Charts**: No specific visualizations (e.g., plots of performance vs. depth, architecture diagrams) are described in the OCR text.<|end_of_box|>

---

## Presentation 146

**Source**: `IMG20251205172314.jpg`

<|begin_of_box|>### 1. Title  
Iterative Foundation Model Fine-Tuning on Multiple Rewards  


### 2. Authors  
Pouya M. Ghari, Simone Sciabola, Ye Wang (Biogen)  


### 3. Main Contribution  
Addresses the challenge of fine-tuning foundation models using **multiple reward signals** (common in tasks like text generation, drug discovery). Proposes a novel reinforcement learning (RL)-based method, **IterativeRS**, which uses an **iterative fine-tuning strategy** to preserve objective specialization while ensuring stable shared learning.  


### 4. Methods  
- **IterativeRS Algorithm**: An iterative multi-objective model fine-tuning approach.  
  - **Steps**:  
    1. Initialize a reference policy and sample objectives uniformly.  
    2. Iteratively fine-tune the model in \( T \) steps.  
    3. Every \( f \) steps, **merge experts** into one merged model and continue fine-tuning from the merged model.  
  - **Update Rule**: Adjusts policy parameters based on rewards, with merging occurring at intervals (\( t \mod m = 0 \))).  


### 5. Results  
Experimental results across **diverse tasks** (small molecule generation, DNA sequence generation, text summarization) demonstrate:  
- **Superior Performance**: IterativeRS outperforms state-of-the-art baselines (MORLHF, RS, RiC) in **average reward** and **ICV** (Intra-Class Variance, a measure of diversity/consistency).  
- **Task-Specific Improvements**: For example, in small molecule generation, IterativeRS achieves higher average reward (1.4017 vs. 1.2910 for MORLHF) and ICV (3.5854 vs. 4.1833 for MORLHF).  


### 6. Figures/Charts  
- **Algorithm Diagram**: Illustrates the IterativeRS process, showing multiple expert models merged into a single model at regular intervals.  
- **Scatter Plots**: For each task (small molecule, DNA, text summarization), plots show the distribution of generated outputs (different colors represent methods like MORLHF, RS, RiC, IterativeRS).  
- **Result Tables**: Quantitative results for each task, including metrics like average reward, ICV, and scores for specific objectives (e.g., energy, gap for small molecules).  


### 7. Conclusions  
- **Novelty**: IterativeRS is a generalized algorithm for multi-reward RL fine-tuning, offering greater flexibility than existing methods (reward combining, expert-merging).  
- **Effectiveness**: Preserves objective specialization while ensuring stable shared learning, outperforming baselines across diverse tasks.  
- **Theoretical Insights**: Provides a theoretical analysis of multi-reward RL fine-tuning, contributing to a better understanding of the problem.<|end_of_box|>

---

## Presentation 147

**Source**: `IMG20251205172429.jpg`

<|begin_of_box|>### Structured Summary of Conference Slide


#### 1. **Title**  
Missing (OCR contains typos like "Irmnap" with no clear title).  


#### 2. **Authors**  
Missing (no author names or affiliations are present in the OCR).  


#### 3. **Main Contribution**  
The slide describes a **dynamics-based machine learning model** for a classification task. The core idea combines physical dynamics (e.g., interaction force, Allen-Cahn force, noise) with a neural network classifier (MLP) to process node representations over time.  


#### 4. **Methods**  
Key techniques include:  
- **Initialization**: Node representation \( \mathbf{X}(0)} = \mathbf{X} \).  
- **Dynamics System**: Velocity \( \mathbf{V}(t)} \) evolves with terms:  
  - Interaction force,  
  - Allen-Cahn force,  
  - Noise (\( \epsilon \mathbf{B}(t)} \)),  
  - Initial velocity term (\( \beta \mathbf{V}(0)} \)).  
- **Time-Stepping**: Node representation updates as \( \mathbf{X}(t+\tau)} = \mathbf{X}(t)} + \tau \mathbf{V}(t+\tau)} \).  
- **Classification**: Final node state \( \mathbf{X}(T)} \) is fed into a multi-layer perceptron (MLP) to produce \( \mathbf{X}^{\text{out}}} = \text{MLP}(\mathbf{X}(T)}) \).  
- **Loss & Optimization**: Predictions are normalized with softmax (\( \hat{\mathbf{Y}}} = \text{Softmax}(\mathbf{X}^{\text{out}}}) \)), and a loss function (likely cross-entropy) is computed. The Adam optimizer is used for backpropagation (OCR typo: "pagation" → "backpropagation").  


#### 5. **Results**  
Missing (no metrics, outcomes, or findings are present in the OCR).  


#### 6. **Figures/Charts**  
The slide includes two QR codes:  
- **"Paper"**: Likely links to the full conference paper.  
- **"Github"**: Likely links to the code repository for the model.  

No other figures or charts are described in the OCR.  


#### 7. **Conclusions**  
Missing (no key takeaways or conclusions are present in the OCR).  


### Notes on Missing Information  
- **Title, Authors, Results, Conclusions**: Not extractable from the OCR (likely due to cropping, image quality, or OCR errors).  
- **Loss Function Type**: Not specified (OCR mentions "compute the loss function" but no details).  
- **Dynamics Parameters**: Terms like \( \omega, \delta, \epsilon, \beta \) are present but no values or interpretations are given.  

The slide appears to focus on **methodology** (dynamics + MLP) rather than results or conclusions.<|end_of_box|>

---

## Presentation 148

**Source**: `IMG20251205172723.jpg`

<|begin_of_box|>### 1. Title  
PaceLLM: Brain-Inspired Large Language Models for Long-Context Understanding  


### 2. Authors & Affiliations  
- **Authors**: Kangcong Li, Peng Ye, Chongjun Tu, Lin Zhang, Chunfeng Song, Jiamin Wu, Tao Yang, Qihao Zheng, Tao Chen  
- **Affiliations**: Fudan University, The Chinese University of Hong Kong, Shanghai Artificial Intelligence Laboratory  


### 3. Main Contribution  
PaceLLM addresses the challenge of **long-context understanding** in modern LLMs. It introduces a brain-inspired enhancement targeting Feed-Forward Networks (FFNs) to retain historical activations and organize neurons into semantic expert modules. The method is **training-free, model-agnostic, and plug-and-play**, with significant improvements on long-context benchmarks.  


### 4. Methods  
Key techniques include:  
- **Persistent Activity (PA)**: An *Activation Memory Bank (AMB)* stores and reactivates historical FFN activations, addressing transient activations and information decay.  
- **Cortical Experts (CE)**: *Clustering-based neuron reorganization* creates semantic expert modules, addressing unstructured FFN weights and semantic fragmentation.  
- **Training-Free & Plug-and-Play**: The method integrates into existing LLMs without additional training, making it model-agnostic.  


### 5. Results  
- **Performance Improvements**: PaceLLM outperforms baselines (e.g., Qwen-2-7B-Instruct, Llama-2-7B-chat) on **LongBench tasks** (SQA, MQA, Sum, FSL, Cod) in both training-free and low-cost fine-tuning settings.  
- **Ablation Studies**: PA and CE both contribute to gains; PA is more impactful in some cases. The method is robust to noise (Table 5).  
- **Visualization**: Activation clustering shows current activations lie near semantically similar past activations (high-frequency clusters). The "Needle In A Haystack" heatmap shows PaceLLM achieves higher accuracy across longer context lengths.  


### 6. Figures/Charts  
- **Activation Clustering Visualizations**: Scatter plots show current activations (circles) near past activations (dots), with high-frequency clusters indicating semantic coherence.  
- **"Needle In A Haystack" Heatmaps**: Two heatmaps (baseline vs. PaceLLM) show accuracy (color-coded) as a function of context length (x-axis) and depth percent (y-axis). PaceLLM outperforms baselines across longer contexts.  
- **Ablation Study Tables (Table 5)**: Performance comparisons across network layers, fusion thresholds, and noise addition. Results confirm PA/CE contributions and robustness.  


### 7. Conclusions  
- PaceLLM effectively addresses long-context understanding in LLMs via brain-inspired PA (historical activation retention) and CE (semantic expert modules).  
- The method is **training-free, model-agnostic, and plug-and-play**, enabling easy integration into existing LLMs.  
- PaceLLM achieves **significant performance gains** on multiple long-context benchmarks, outperforming baselines in both training-free and fine-tuning settings.  
- Ablation studies and visualizations confirm the **effectiveness and robustness** of PA and CE, as well as the persistent-activation behavior of the model.<|end_of_box|>

---

## Presentation 149

**Source**: `IMG20251205172910.jpg`

<|begin_of_box|>### 1. Title  
*When Does Curriculum Learning Help? A Theoretical Perspective (Paper #16841)*  


### 2. Authors  
- **Raman Arora**, **Yunjuan Wang**, **Kaibo Zhang**  
- Affiliation: Johns Hopkins University, Baltimore, MD 21218  
- Emails: {arora, ywang509, kzhang90}@jhu.edu  


### 3. Main Contribution  
The paper presents a **theoretical framework for curriculum learning (CL)** that provides formal guarantees for when CL improves generalization. Key contributions include:  
- A simple, actionable criterion for "good" curricula: the **(rₜ, α) condition**, which ensures efficient knowledge transfer between tasks.  
- Theoretical analysis (theorems) for convex, smooth, and non-convex tasks, all under the (rₜ, α) condition.  
- Empirical validation (synthetic data, MNIST adversarial training) that confirms the theory.  


### 4. Methods  
The core approach is a **"Biased RERM" (Regularized Empirical Risk Minimization)** framework:  
- **Algorithm 1 (Biased RERM)**: Regularizes toward the previous task’s solution (ŵₜ₋₁) with a parameter μₜ controlling bias strength.  
- **Algorithm 2 (SGD Variant)**: Achieves similar bounds using SGD with a learning rate tied to μₜ.  

**Theoretical Analysis**:  
- **Theorem 1 (Convex Lipschitz)**: Bounds excess risk for convex, ρ-Lipschitz tasks under (rₜ, α).  
- **Theorem 2 (Smooth Tasks)**: Extends bounds to H-smooth, non-negative tasks.  
- **Theorem 3 (Non-Convex)**: Provides bounds for ρ-Lipschitz non-convex tasks.  

**Extensions**:  
- **Adversarial Robustness**: Replaces standard loss with robust loss (e.g., adversarial training).  
- **Local Lipschitz Constants**: Uses local constants near minimizers for tighter bounds.  


### 5. Results  
#### Synthetic Data (Gaussian Mixture Classification)  
- **Easy Task**: Margin γ = 3, variance σ = 0.5.  
- **Hard Task**: Varying γ (margin) and σ (variance).  
- **Result**: CL consistently outperforms the baseline (no curriculum). The performance gap **increases as the target task becomes harder** (e.g., smaller γ or larger σ).  

#### Adversarial Training on MNIST  
- **Setup**: Compares baseline (natural training, PGD adversarial training) vs. CL (natural, PGD) across α values (0.1, 0.3, 0.4).  
- **Result**:  
  - For **α = 0.4** (hard task): Baseline fails (11.35% accuracy), while CL succeeds (98.52% accuracy).  
  - For **smaller α** (easier tasks): Both baseline and CL perform well, but CL still outperforms.  

#### Theoretical Guarantees  
- All bounds (excess risk, sample complexity) **improve with smaller rₜ** (the radius of nearby optima), confirming that the (rₜ, α) condition is key to CL’s success.  


### 6. Figures/Charts  
- **Biased RERM Framework Diagram**: Shows successive tasks (Task 1, Task 2, ..., Task T) with closely aligned minimizers (radius rₜ).  
- **MNIST Adversarial Training Table**: Compares baseline (natural, PGD) vs. CL (natural, PGD) across α values (0.1, 0.3, 0.4). The table shows accuracy percentages, with CL outperforming baseline (especially for α = 0.4).  


### 7. Conclusions  
- **Key Takeaway**: Curriculum learning is provably helpful when tasks satisfy the **(rₜ, α) condition**—a simple, actionable criterion that ensures efficient knowledge transfer.  
- **Theoretical Impact**: The framework provides formal guarantees for convex, smooth, and non-convex tasks, bridging the gap between empirical observations of CL and theoretical understanding.  
- **Empirical Validation**: Results from synthetic data and MNIST adversarial training confirm that CL outperforms baselines, especially as tasks become harder.  
- **Future Work**: Includes practical verification of the (rₜ, α) condition on real data and developing data-driven curriculum design methods.<|end_of_box|>

---

## Presentation 150

**Source**: `IMG20251205173028.jpg`

<|begin_of_box|>### 1. Title  
ResearchCodeBench: Benchmarking LLMs on Implementing Novel ML Research Code  


### 2. Authors  
Tianyu Hua, Harper Hua, Violet Xiang, Benjamin Klieger, Sang T. Truong, Weixin Liang, Fan-Yun Sun, Nick Haber  
Affiliations: Stanford University, Neural Information Processing Systems (NIPS)  


### 3. Main Contribution  
Addresses the gap in evaluating whether LLMs can implement **novel ML research ideas** (beyond general coding/bug fixing). Introduces **ResearchCodeBench**, a benchmark for evaluating LLMs on implementing code from 20 recent ML papers (2024–25) with executable tests.  


### 4. Methods  
- **Benchmark Design**: ResearchCodeBench includes challenges from 20 recent ML papers (2024–25) with executable tests.  
- **Hard Subset (ResearchCodeBench-HARD)**: Focuses on tasks requiring **deep algorithmic reasoning**.  
- **Evaluation Metrics**: Measures **Pass@1** (success rate of generating correct code in one attempt) across various LLMs (e.g., GPT-4, Claude, Gemini).  


### 5. Results  
- **Low Performance on HARD Tasks**: The best LLM achieves only **33% Pass@1** on ResearchCodeBench-HARD, indicating deep algorithmic reasoning remains unsolved.  
- **Model Family Gaps**: Many tasks remain unsolved across all model families.  
- **Context Utilization**: Stronger models (e.g., larger LLMs) make better use of paper context, gaining more from scientific descriptions rather than memorized patterns.  
- **Newer Papers Are Harder**: LLMs perform worse on newer ML papers (2024–25), suggesting recent research ideas are more challenging to implement.  


### 6. Figures/Charts  
- **Pass@1 Bar Chart**: Shows performance of various LLMs on ResearchCodeBench-HARD, with the best model achieving 33% Pass@1.  
- **Context Impact Scatter Plot**: Correlates paper context utilization with model strength, showing stronger models benefit more from context.  
- **Error Analysis Pie Chart**: Categorizes errors (e.g., functional, name, type errors) and shows their proportions.  
- **Newer Papers Performance Line Chart**: Compares LLM performance on newer (2024–25) vs. older papers, showing newer papers are harder.  


### 7. Conclusions  
- LLMs struggle to implement novel ML research ideas, with deep algorithmic reasoning remaining a major challenge.  
- Stronger models benefit more from paper context, relying on scientific descriptions rather than memorized patterns.  
- Newer ML research papers are harder for LLMs to implement, highlighting the need for better evaluations of code-generation systems for scientific discovery.  
- Future work should focus on advancing LLM scientific reasoning and algorithmic understanding, and developing live, automated research benchmarks.<|end_of_box|>

---

## Presentation 151

**Source**: `IMG20251205173134.jpg`

<|begin_of_box|>### 1. Title  
Drag-and-Drop LLMs: Zero-Shot Prompt-to-Weights  


### 2. Authors and Affiliations  
- **Zhiyuan Liang** (National University of Singapore, NUS)  
- **Dongwen Tang** (NUS)  
- **Yuhao Zhou** (NUS)  
- **Xuanlei Zhao** (NUS)  
- **Mingjia Shi** (NUS)  
- **Wangbo Zhao** (NUS)  
- **Zekai Li** (NUS)  
- **Peihao Wang** (UT Austin)  
- **Konstantin Schürholt** (University of St. Gallen)  
- **Damian Borth** (University of St. Gallen)  
- **Michael M. Bronstein** (Oxford University, AITHYRA)  
- **Yang You** (NUS)  
- **Zhangyang Wang** (UT Austin)  
- **Kai Wang** (NUS)  


### 3. Main Contribution  
Addresses the **PEFT bottleneck** (e.g., LoRA), which requires slow, per-task optimization (hours for LLMs). Introduces **Drag-and-Drop LLMs (DnD)**, a zero-shot prompt-to-weights generation method that eliminates per-task retraining.  


### 4. Methods  
DnD trains a **parameter generator** to map prompts directly to LoRA adapter weights. Key steps:  
1. **Training Data Preparation**: Use datasets (e.g., Rossetta, Alpaca, ShareGPT) to create prompt-checkpoint pairs.  
2. **Training DnD**: Train the parameter generator with foundation models (e.g., LLaMA, Alpaca).  
3. **Evaluation**: Test DnD on novel datasets (in-domain: e.g., GlaiveAs; cross-domain: e.g., Science).  


### 5. Results  
- **Training Overhead**: 12000x lower (generates models in **seconds** vs. **hours** for LoRA).  
- **Zero-Shot Gains**: Up to 30% improvement over training LoRAs.  
- **Task Performance**: DnD consistently outperforms:  
  - Its training LoRAs (e.g., 68.6 vs. 37.5 on ARC-e).  
  - Few-shot tuning (FS) and in-context learning (ICL) before 256 shots.  
- **Scalability & Generalization**: Works for 0.5B–7B models and robust cross-domain tasks.  


### 6. Figures/Charts  
- **Flowchart**: Compares slow/expensive per-task tuning (LoRA) vs. instant/zero-shot DnD.  
- **Bar Chart**: Highlights 12000x lower training overhead (seconds vs. hours).  
- **Bar Chart**: Shows up to 30% zero-shot gains.  
- **Tables**: Compare DnD vs. LoRA/FS/ICL across tasks (e.g., ARC-e, OBQA, coding, math).  
- **Line Chart**: Shows DnD’s performance vs. FS/ICL overhead before 256 shots.  


### 7. Conclusions  
- **New Paradigm**: Weights become a new data modality, enabling zero-shot prompt-to-weights generation.  
- **Efficiency**: Eliminates per-task retraining, reducing overhead by 12000x.  
- **Performance**: Achieves up to 30% zero-shot gains and outperforms LoRA, FS, and ICL.  
- **Scalability**: Works for 0.5B–7B models and robust cross-domain tasks.<|end_of_box|>

---

## Presentation 152

**Source**: `IMG20251205173459.jpg`

<|begin_of_box|>### 1. Title  
TensorRL-QAS: Reinforcement learning with tensor networks for improved quantum architecture search  


### 2. Authors  
Akash Kundu, Stefano Mangini  
Affiliation: University of Helsinki (Helsingin yliopisto, Helsingfors universitet)  


### 3. Main Contribution  
TensorRL-QAS is a quantum architecture search (QAS) framework that fuses reinforcement learning (RL) with tensor network initialization. It achieves:  
- Up to 10× reductions in CNOT count and circuit depth.  
- 100× fewer function evaluations.  
- 50% success probability on 10-qubit systems.  
- Robustness across noiseless and noisy simulations.  


### 4. Methods  
The framework has three core steps:  

#### Step 1: Ground State Approximation with DMRG  
Uses density matrix renormalization group (DMRG) with bond dimension χ to approximate the ground state of the Hamiltonian as a matrix product state (MPS).  

#### Step 2: Mapping MPS to Quantum Circuit  
Constructs a circuit ansatz \( U = \prod U_k \) (each \( U_k \) is a 2-qubit unitary gate). The objective function maximizes the overlap between the circuit-prepared state and the target MPS state. Gradient computation uses automatic differentiation on the tensor network, and optimization uses Riemannian gradient steps (Cayley transform) and Adam on manifolds to preserve unitarity.  

#### Step 3: Quantum Architecture Search by RL  
Initializes the RL agent with the MPS from Step 2. Two variants are used:  
- **TensorRL (trainable TN-init)**: Trains the tensor network during RL.  
- **TensorRL (fixed TN-init)**: Uses a fixed tensor network from Step 2.  

The RL agent optimizes the quantum circuit architecture by adding new gates and optimizing parameters.  


### 5. Results  
TensorRL outperforms existing QAS methods (e.g., StructureRL, CRLQAS, Vanilla RL) across molecules (6-BEHz, 8-H₂O, 10-H₂O, 12-LiH) and problems (15-TFIM, 17-TFIM, 20-TFIM). Key metrics:  

- **Error**: TensorRL achieves lower error (e.g., 6.8×10⁻⁵ for 6-BEHz) compared to baselines (e.g., 5.9×10⁻⁵ for StructureRL).  
- **Depth/CNOT/ROT**: TensorRL reduces circuit depth (e.g., 7 vs. 33 for StructureRL on 6-BEHz), CNOT count (e.g., 5 vs. 21 for StructureRL), and total gates (ROT) (e.g., 12 vs. 97 for StructureRL).  
- **Scalability**: TensorRL scales to 20-qubit systems (e.g., 20-TFIM), with improvements of 21% (17-TFIM), 19% (20-TFIM bottleneck), and 1% (20-TFIM with specific gates) over baselines.  
- **Noise Robustness**: On IBMQ-Brisbane (a noisy device), TensorRL (fixed, best episode) achieves a noiseless error of 9.0×10⁻⁴ and an IBMQ-Brisbane error of 2.8×10⁻³, outperforming random initializations.  
- **Computation Time**: TensorRL reduces computation time (e.g., time of execution per episode) compared to baselines like StructureRL, Vanilla RL, and CRLQAS.  


### 6. Figures/Charts  
- **Step 1-3 Diagrams**: Illustrations of DMRG for ground state approximation, mapping MPS to quantum circuit, and RL-based architecture search.  
- **Results Tables**: Tables comparing TensorRL (fixed/trainable TN-init) with baselines across molecules/problems, showing error, depth, CNOT, and ROT.  
- **Scalability/Improvement Charts**: A table showing scalability up to 20-qubit systems and improvements over baselines.  
- **Noise Robustness Chart**: A table comparing noiseless error and IBMQ-Brisbane error for TensorRL variants.  
- **Computation Time Charts**: Two charts showing "nfev per episodes" (number of function evaluations per episode) and "Time of execution" (time in seconds per episode) for TensorRL and baselines, highlighting reduced computation time.  


### 7. Conclusions  
TensorRL-QAS effectively combines reinforcement learning with tensor network initialization to improve quantum architecture search. Key takeaways:  
- **Efficiency**: Achieves significant reductions in circuit depth, CNOT count, and function evaluations.  
- **Performance**: Outperforms existing QAS methods across molecules and problems, with scalability up to 20-qubit systems.  
- **Robustness**: Maintains high performance in both noiseless simulations and noisy quantum devices.  
- **Innovation**: The integration of tensor networks and Riemannian optimization ensures efficient and unitary circuit updates, contributing to the framework’s effectiveness.<|end_of_box|>

---

## Presentation 153

**Source**: `IMG20251205173735.jpg`

<|begin_of_box|>### 1. Title  
SwS: Self-aware Weakness-driven Problem Synthesis in Reinforcement Learning for LLM Reasoning  


### 2. Authors & Affiliations  
- **Authors**: Xiao Liang, Zhong-Zhi Liu, Yeyun Gong, Yang Wang, Hengyuan Zhang, Yelong Shen, Ying Nian Wu, Weizhu Chen.  
- **Affiliations**: University of California, Los Angeles; School of Artificial Intelligence, Chinese Academy of Sciences; Microsoft; Tsinghua University.  


### 3. Main Contribution  
The paper introduces **SwS** (Self-aware Weakness-driven Problem Synthesis), a framework for LLM reasoning that:  
- Identifies the model’s **weaknesses** (consistently failed problems).  
- Synthesizes **targeted problems** from these weaknesses.  
- Uses these synthetic problems for **augmented reinforcement learning (RL) training** to improve reasoning performance.  


### 4. Methods  
SwS follows a **three-stage pipeline**:  
1. **Weakness Identification**:  
   - Identify problems where the model fails consistently (e.g., accuracy <50% or decreasing accuracy trend).  
2. **Problem Synthesis**:  
   - Extract concepts from failure cases.  
   - Recombine concepts to generate synthetic problems.  
   - Filter synthetic problems (e.g., difficulty filtering to remove mislabeled problems).  
3. **Augmented RL Training**:  
   - Use synthetic problems to train the LLM via RL.  

**Self-Evolving SwS**:  
- Incorporate the policy model into the synthesis pipeline.  
- Leverage self-consistency and instruction-following to enhance reasoning.  


### 5. Results  
Key findings include:  
- **Weakness Mitigation**: Training on SwS synthetic problems reduces the ratio of consistently failed problems across MATH-12k categories (e.g., Algebra, Geometry).  
- **Weak to Strong Generalization**: Using a weaker model (e.g., "Weak Teacher") for reference answer labeling in SwS still achieves strong performance, outperforming baselines (e.g., "Strong Student") on benchmarks like GSM8K and AIME24.  
- **Self-Evolving SwS**: Incorporating the policy model into the synthesis pipeline improves reasoning performance across multiple benchmarks (e.g., Qwen2.5-32B, Minerva).  
- **Data Workflow**: The SwS pipeline processes a large initial dataset (e.g., 175,425 problems for Qwen2.5-32B) through stages like weakness identification and problem synthesis, resulting in a high-quality synthetic dataset.  


### 6. Figures/Charts  
Key visualizations:  
- **Overall Pipeline of SwS**: Flowchart of the three-stage pipeline (weakness identification, problem synthesis, augmented RL training).  
- **Effectiveness of Weakness Mitigation**: Bar chart showing the ratio of consistently failed problems across MATH-12k categories for different training setups.  
- **Weak to Strong Generalization of SwS**: Table comparing performance of different models (e.g., "Strong Student", "Weak Teacher") on benchmarks like GSM8K and AIME24.  
- **Self-Evolving SwS**: Table showing performance gains when incorporating the policy model into the SwS pipeline.  
- **Exemplary Data Workflow of SwS on Qwen2.5-32B**: Bar chart showing the number of problems at each stage of the SwS pipeline.  


### 7. Conclusions  
Key takeaways:  
- SwS effectively addresses limitations of existing data in RLVR by synthesizing problems from model weaknesses.  
- The three-stage pipeline (weakness identification, problem synthesis, augmented RL training) improves LLM reasoning performance across benchmarks.  
- The "Weak to Strong" generalization capability of SwS allows using a weaker model for reference answer labeling, which is cost-effective and still achieves strong performance.  
- The "Self-Evolving" variant of SwS, which incorporates the policy model into the synthesis pipeline, further enhances reasoning performance by leveraging self-consistency and instruction-following.  
- SwS is generalizable and can be applied to various LLMs and reasoning benchmarks.<|end_of_box|>

---

## Presentation 154

**Source**: `IMG20251205174022.jpg`

<|begin_of_box|>### 1. Title  
SE-Agent: Self-Evolution Trajectory Optimization in Multi-Step Reasoning with LLM-Based Agents  


### 2. Authors  
- **Authors**: Yifu Guo, Jiaye Lin, Huacan Wang, Yuzhen Han Senl, Hu, Ziyi Ni, Licheng Wang, Mingguang Chen  
- **Affiliations**: Quanta Alpha, a university (logo), and Neural Information Processing Systems  


### 3. Main Contribution  
SE-Agent addresses the **"Homogenization Dilemma of Agents"**—where LLM agents on multi-turn tasks produce similar failure paths, making traditional Test-Time Scaling (TTS) inefficient. SE-Agent optimizes trajectories to explore diverse solution spaces.  


### 4. Methods  
SE-Agent uses three core operators to optimize trajectories:  
- **Revision**: Refines individual trajectories.  
- **Recombination**: Combines information from multiple trajectories.  
- **Refinement**: Generates prompts to guide subsequent attempts.  

Two injection points:  
- **System Prompt Injection**: Provides global strategic guidance.  
- **Pre-Critical-Action Injection**: Directly influences key actions in trajectories.  


### 5. Results  
SE-Agent achieves **state-of-the-art performance** on SWE-bench Verified:  
- **Resolution Rate**: 80.0% (with Claude-4-Sonnet), representing a +55% to +112% improvement over the baseline CodeAct framework (across 5 LLMs).  
- **Outperformance**: Outperforms MCTS-based methods (SWE-Search) by +30% on average.  
- **Efficiency**: Reaches near-optimal performance with only 10 candidate trajectories (same API cost as baselines).  
- **Unique Capability**: Independently solves 12 challenging instances that no baseline could resolve, demonstrating its ability to explore orthogonal solution spaces.  


### 6. Figures/Charts  
- **Bar Chart (Key Motivation)**: Illustrates the distribution of LLM agent attempts on multi-turn tasks—most attempts fail similarly, highlighting the homogenization dilemma.  
- **Flowchart (Case Study)**: Depicts the SE-Agent process:  
  - **Revision**: Agent reflection on trajectories.  
  - **Recombination**: Trajectory pool extraction and combination.  
  - **Refinement**: Critical point identification, multiple answer generation, and trajectory enhancement.  
- **QR Code**: Links to the case study for further details.  


### 7. Conclusions  
SE-Agent effectively addresses the homogenization dilemma of LLM agents on multi-turn tasks. By optimizing trajectories through revision, recombination, and refinement, SE-Agent:  
- Escapes local optima and expands the search space to explore fundamentally different solution perspectives.  
- Extracts complementary information from multiple failed paths (cross-trajectory inspiration), improving performance while mitigating suboptimal trajectory impacts.  

The results confirm SE-Agent’s state-of-the-art performance, efficiency, and unique capability to explore orthogonal solution spaces—solving challenging instances that single-sample approaches struggle to reach.<|end_of_box|>

---

## Presentation 155

**Source**: `IMG20251205174132.jpg`

<|begin_of_box|>### 1. Title  
LIMOPro: Reasoning Refinement for Efficient and Effective Test-time Scaling  


### 2. Authors  
- **Names**: Yang Xiao, Jiashuo Wang, Ruifeng Yuan, Chunpu Xu, Kaishuai Xu, Wenjie Li, Pengfei Liu  
- **Affiliations**: The Hong Kong Polytechnic University, Shanghai Jiao Tong University, SII  


### 3. Main Contribution  
Addresses the problem of **verbose reasoning chains** in large language models (LLMs) fine-tuned with chain-of-thought (CoT) data. These chains contain non-essential functional steps (e.g., verification, error correction) that increase computational demands during test-time inference.  

Introduces **PIR (Perplexity-based Importance Refinement)**, a principled framework to:  
- Quantify the importance of each reasoning step using perplexity changes (when a step is removed).  
- Prune low-importance functional steps while preserving the **progressive reasoning path** (essential for solution development).  


### 4. Methods  
#### Core Technique: PIR (Perplexity-based Importance Refinement)  
- **Formula**: Measures the impact of a reasoning step \(i\) on answer prediction confidence:  
  \[
  \text{PIR}_\theta(x_i | x_{1:n}) = \log\left( \frac{\text{PPL}_\theta(R \setminus \{x_i\})}{\text{PPL}_\theta(R)} \right)
  \]  
  Where:  
  - \(\text{PPL}_\theta(R)\): Perplexity of the full reasoning chain \(R\).  
  - \(\text{PPL}_\theta(R \setminus \{x_i\})\): Perplexity of the chain with step \(i\) removed.  

#### Pipeline  
1. **Raw Reasoning**: Generate initial reasoning chains (e.g., via CoT).  
2. **Classify Step Types**: Categorize steps into **progressive** (essential for solution path) or **functional** (verification, error correction, etc.).  
3. **Calculate PIR**: Compute PIR for each functional step to quantify its importance.  
4. **Refinement**: Prune functional steps with low PIR (e.g., PIR < threshold) to create optimized reasoning chains.  


### 5. Results  
#### Key Metrics  
- **Accuracy (ACC)**: Improved by +0.9% to +6.6% across benchmarks (AIME, AMC, GPQA Diamond).  
- **Token Usage (TOK)**: Reduced by -3% to -11% (fewer tokens per reasoning chain).  
- **Efficiency (EFF)**: Improved by 8.6% to 32.0% (faster inference with fewer tokens).  

#### Generalizability  
- **Model Sizes**: Works across small (3B) to large (32B) models, with consistent improvements in ACC and TOK.  
- **Token Budgets**: Effective across token budgets (2k to 24k), with larger budgets showing greater ACC improvements.  


### 6. Figures/Charts  
#### Main Results  
- **Bar Charts**: Show ACC improvement, TOK reduction, and EFF improvement across model sizes (3B, 7B, 14B, 32B) and token budgets (2k to 24k). For example:  
  - ACC improvement: 9.9% (3B), 4.2% (7B), 1.2% (14B), 11.8% (32B).  
  - TOK reduction: -1.6% (3B), 1.9% (7B), 3.3% (14B), 15.3% (32B).  

- **Line Graphs**: Show performance (ACC, TOK) as a function of token budget (2k to 24k). For example:  
  - ACC increases with token budget (e.g., 60% at 2k, 70% at 24k for LIMOPro).  
  - TOK decreases with token budget (e.g., 100 tokens at 2k, 80 tokens at 24k for LIMOPro).  

#### Generalizability to Model Size  
- **Bar Charts**: Show ACC improvement, TOK reduction, and EFF improvement across model sizes (3B, 7B, 14B, 32B). For example:  
  - ACC improvement: -0.9% (3B), 2.7% (7B), 1.2% (14B), 1.4% (32B) for AIME.  
  - TOK reduction: -11.3% (3B), 11.5% (7B), 17.4% (14B), 5.2% (32B) for AMC.  

#### Impact of Ratios  
- **Line Graphs**: Show the relative value (e.g., accuracy, token usage) as a function of the ratio of progressive to functional steps. For example:  
  - **AIME**: As the ratio increases (more progressive steps), accuracy improves (from ~1.0 to ~1.2) but token usage may increase (from ~0.8 to ~1.0). An optimal ratio (e.g., 0.5) balances both.  
  - **AMC**: Similar trends, with an optimal ratio of ~0.6 balancing accuracy (1.1) and token usage (0.9).  


### 7. Conclusions  
- **Problem Solved**: LIMOPro addresses the verbosity of reasoning chains in LLMs, which increases computational demands during test-time inference.  
- **Key Achievement**: By pruning low-importance functional steps (e.g., verification, error correction) while preserving progressive reasoning, LIMOPro:  
  - Improves accuracy by +0.9% to +6.6% across benchmarks.  
  - Reduces token usage by -3% to -11%, making LLMs more efficient.  
- **Generalizability**: Works across different model sizes (3B to 32B) and token budgets, making it a practical solution for deploying reasoning-capable LLMs in resource-constrained scenarios (e.g., mobile devices, real-time applications).<|end_of_box|>

---

## Presentation 156

**Source**: `IMG20251205174655.jpg`

<|begin_of_box|>### 1. Title  
MPCache: MPC-Friendly KV Cache Eviction For Efficient Private LLM Inference  


### 2. Authors & Affiliations  
- **Wenxuan Zeng** (Peking University)  
- **Ye Dong** (National University of Singapore)  
- **Jinjin Zhou** (Ant Group)  
- **Jin Tan** (Ant Group)  
- **Lei Wang** (Ant Group)  
- **Tao Wei** (Ant Group)  
- **Runsheng Wang** (Peking University)  
- **Meng Li** (Peking University)  


### 3. Main Contribution  
MPCache addresses the **latency and communication overhead** in private LLM inference using secure multi-party computation (MPC). It proposes a KV cache eviction method that is MPC-friendly, reducing dynamic overhead while maintaining accuracy.  


### 4. Methods  
MPCache uses a **two-step pipeline** with MPC-friendly optimizations:  

1. **Look-once Static Eviction (Prefill Stage)**:  
   - Computes token importance via attention maps, summing scores of the last 20% tokens in the prompt.  
   - Static eviction is performed once, amortizing cost over the generation process.  

2. **Query-aware Dynamic Selection (Decoding Stage)**:  
   - Groups adjacent KV cache tokens into **clusters**.  
   - Uses **hierarchical clustering** (balances overhead and accuracy) and **cross-layer index sharing** (reuses selection results across adjacent layers).  
   - Employs **similarity approximation with clustering** (preserves important tokens, optimizes dot product for MPC efficiency).  


### 5. Results  
MPCache demonstrates significant efficiency gains and competitive performance:  

- **Performance Evaluation**:  
  - Outperforms static baselines across datasets (TriviaQA, PassageRetrieval, HotpotQA, Quasar, NarrativeQA, GovReport).  
  - Achieves comparable or better performance than dynamic baselines.  

- **Efficiency Evaluation**:  
  - Reduces latency by up to **2.01x** and communication by up to **8.37x** compared to full cache, across sequence lengths (512, 1024, 2048).  

- **Ablation Studies**:  
  - Confirms that optimizations (similarity approximation, hierarchical clustering, cross-layer index sharing) contribute to overall efficiency.  
  - Shows trade-offs between hierarchical structures, number of adjacent layers, and performance (efficiency vs. accuracy).  


### 6. Figures/Charts  
Key visualizations include:  

- **Background**: Diagrams of MPC inference latency breakdown, softmax with sequence lengths, and KV cache eviction challenges.  
- **Method Overview**: Pipeline diagram (two-step: static eviction + dynamic selection), auto-regressive decoding steps, and MPC-friendly optimizations (hierarchical clustering, cross-layer index sharing).  
- **Experimental Results**:  
  - **Performance**: Line graphs comparing MPCache with static baselines across datasets.  
  - **Efficiency**: Bar charts showing latency/communication reduction across sequence lengths.  
  - **Ablation**: Bar charts/line graphs showing the impact of optimizations on efficiency/accuracy.  


### 7. Conclusions  
MPCache effectively addresses the latency and communication overhead in private LLM inference using MPC. By combining a two-step pipeline (look-once static eviction + query-aware dynamic selection) with MPC-friendly optimizations (similarity approximation, hierarchical clustering, cross-layer index sharing), MPCache achieves:  
- Up to **2.01x latency reduction** and **8.37x communication reduction** compared to full cache.  
- Competitive or superior performance compared to static and dynamic baselines.  

Ablation studies confirm the contribution of each optimization to overall efficiency and accuracy.<|end_of_box|>

---

## Presentation 157

**Source**: `IMG20251205174826.jpg`

<|begin_of_box|>### 1. Title  
**Topology of Reasoning**  
Subtitle: *Understanding Reasoning from Graph-Theoretic Lens*  


### 2. Authors  
- **Gouki Minegishi**, Hiroki Furuta, Takeshi Kojima, Yusuke Iwasawa, Yutaka Matsuo  
- **Affiliations**: UTokyo (University of Tokyo) and Google DeepMind (from logos).  


### 3. Main Contribution  
The presentation addresses the problem of understanding how reasoning models (e.g., o3) solve complex tasks (coding, math, science) by modeling reasoning as a **graph**. The goal is to analyze the "topology of reasoning" (i.e., the structure of reasoning steps) using graph-theoretic tools.  


### 4. Methods  
Key approaches to model reasoning as a graph:  
- **Segment Representation**: For each question, reasoning steps are represented as a sequence \( R = (r_1, r_2, ..., r_T) \). Segment representations are derived by averaging hidden states \( h_i^\ell(t) \) over time.  
- **Node Definition**: Segments \( s_i^\ell \) are clustered using **K-means**. Cluster centers \( c_k \) become graph nodes \( v_k \), with the node set \( V = \{v_1, ..., v_K\} \) and node distance \( d(v_i, v_j) = \|c_i - c_j\|^2 \).  
- **Edge Construction**: For each question, nodes are connected in the order of reasoning steps, forming edges \( E = \{(v_i \to v_{i+1}})\}_{i=1}^{T-1} \).  


### 5. Results  
The OCR text does not provide explicit quantitative results (e.g., metrics, performance comparisons). However, it notes that reasoning models (e.g., o3) achieve success in solving expert-level coding, math, and science problems by "thinking." Specific findings about the graph structure (e.g., node/edge distributions, topological properties) are not detailed in the provided text.  


### 6. Figures/Charts  
The poster includes:  
- A **layered visualization** (labeled "Layer 1," "Layer 2," "Layer ℓ") with a "Base Model (Qwen2.5-328)" label.  
- A **graph visualization** (purple nodes/edges) on the right side, likely representing the reasoning graph.  

Specific details about the figures (e.g., axes, labels, data points) are not fully clear from the OCR text.  


### 7. Conclusions  
The key takeaway is that reasoning processes can be **modeled and analyzed as graphs** using a graph-theoretic approach. By representing reasoning steps as nodes and their sequential relationships as edges, the "topology of reasoning" (i.e., the structure of reasoning) can be studied. This approach aims to provide insights into how reasoning models (e.g., o3) solve complex problems.  


### Notes on Missing Information  
- **Results**: No explicit quantitative results (e.g., accuracy, graph metrics) are provided in the OCR text.  
- **Figures**: Specific details about the layered visualization and graph (e.g., what they represent, data sources) are not fully clear.  
- **Conclusions**: While the main takeaway is stated, specific implications of the graph-theoretic analysis (e.g., how it explains model success) are not detailed.<|end_of_box|>

---

## Presentation 158

**Source**: `IMG20251205175126.jpg`

<|begin_of_box|>### 1. Title  
**REASONING COMPILER: LLM-Guided Optimizations for Efficient Model Serving**  


### 2. Authors  
- **Annabelle Sujun Tang**, Christopher Priebe, Rohan Mahapatra, Lianhui Qin, Hadi Esmaeilzadeh  
- **Affiliation**: Alternative Computing Technologies (ACT) Lab, University of California San Diego  


### 3. Main Contribution  
The work presents a **reasoning compiler** that uses **LLM-guided optimizations** to improve the efficiency of model serving. It addresses the challenge of inefficient model deployment by leveraging LLM reasoning to guide structured optimizations, resulting in higher speedup with fewer samples.  


### 4. Methods  
Key approaches include:  
- **Reasoning Compiler**: A context-informed, guided, structured search framework.  
- **LLM-Guided MCTS**: Uses Monte Carlo Tree Search (MCTS) as a planner, with LLM reasoning to guide the search process.  
- **Chain-of-Thought Prompt**: A prompting strategy to leverage LLM reasoning for optimization decisions (e.g., selecting transformations for model layers).  


### 5. Results  
Main findings include:  
- **Higher Speedup with Fewer Samples**: Across 25 layer-platform pairs, the reasoning compiler achieves a **5.0x speedup** with **5.8x fewer samples** compared to evolutionary search.  
- **Consistent End-to-End Improvements**: Across hardware platforms (Amazon Graviton2, AMD EPYC 7R13, Apple M2 Pro, Intel Core i9, Intel Xeon E3), the reasoning compiler shows significant speedup and sample efficiency gains.  
- **Sample Efficiency**: The reasoning compiler achieves a **10.8x improvement in sample efficiency** over evolutionary search.  


### 6. Figures/Charts  
Key visualizations include:  
- **Diversity of Workloads and Hardware Platforms**: A list of workloads (e.g., Self-Attention Layer from Llama-3-8B, Mixture-of-Experts Layer from DeepSeek-R1) and hardware platforms (Amazon Graviton2, AMD EPYC 7R13, Apple M2 Pro, Intel Core i9, Intel Xeon E3).  
- **Higher Speedup with Fewer Samples**: Line charts showing **speedup vs. number of samples** for different layers (e.g., Llama-3-8B Attention Layer, DeepSeek-R1 MoE Layer, FLUX Attention Layer, Llama-4-Scout MLP Layer). The reasoning compiler (blue line) outperforms MCTS w/o LLM (black line) and evolutionary search (gray line).  
- **Consistent End-to-End Improvements**: A table comparing **evolutionary search** and **reasoning compiler** across hardware platforms. Metrics include:  
  - Number of samples  
  - Speedup  
  - Sample reduction  
  - Sample efficiency gain  


### 7. Conclusions  
Key takeaways:  
- The reasoning compiler effectively leverages **LLM reasoning** to guide structured optimizations for model serving.  
- It achieves **significant speedup and sample efficiency gains** across diverse workloads and hardware platforms.  
- The approach outperforms existing methods like **evolutionary search**, demonstrating the value of LLM-guided optimizations for efficient model serving.<|end_of_box|>

---

## Presentation 159

**Source**: `IMG20251206100732.jpg`

<|begin_of_box|>### 1. Title  
Agentic GPU Programming  


### 2. Authors  
Author names and affiliations are **not visible** in the slide or OCR text.  


### 3. Main Contribution  
The presentation introduces an **agentic approach** for generating GPU programs (specifically `cuTile` programs) using Large Language Models (LLMs). The process automates program generation from high-level input specifications, with a verification loop to ensure correctness.  


### 4. Methods  
Key methods include:  
- **Input Specification**: Developers provide a high-level spec (e.g., using `tanh`, `matmul`, `relu`) and a request to "Write `cuTile`".  
- **LLM-Driven Generation**: An LLM generates a `cuTile` program based on the input spec and a reference (e.g., template or example).  
- **Verification Loop**: The generated program is verified for correctness. If it passes, the `cuTile` program is output. If it fails, feedback is provided to the LLM to regenerate the program.  


### 5. Results  
Specific results (e.g., metrics like accuracy, speed, or percentage of programs passing verification) are **not visible** in the slide or OCR text.  


### 6. Figures/Charts  
A **flowchart** visualizes the agentic process:  
- Developer → (Write `cuTile` + Input spec) → LLM → (Generated `cuTile` + Reference) → Verify → (Pass → Output `cuTile`; Fail → Feedback → LLM).  


### 7. Conclusions  
Key takeaways:  
- LLMs can automate the generation of `cuTile` GPU programs from high-level input specifications.  
- A verification loop with feedback enables iterative improvement of generated programs.  
- This approach simplifies GPU programming by leveraging LLMs to handle low-level `cuTile` details.  


**Note**: Author names, affiliations, and specific results are missing from the provided slide/OCR text.<|end_of_box|>

---

## Presentation 160

**Source**: `IMG20251206103358.jpg`

<|begin_of_box|>### 1. Title  
**LLMs and agents now drive system design**  
(Subtitle/Related Paper: *Barbarians at the Gate: How AI Is Upending Systems Research*)  


### 2. Authors  
Audrey Cheng, Shu Liu, Melissa Pan, Zuliel Li, Bowen Wang, Alexander Krentsel, Tian Xia, Mert Cemri, Joongseok Park, Shuo Yang, Jeff Chen, Lakshya Agrawal, Aditya Desai, Jiarong Xing, Koushik Sen, Matei Zaharia, Ion Stoica  
**Affiliation**: UC Berkeley  


### 3. Main Contribution  
The presentation argues that **LLMs (Large Language Models) and agents are now a driving force in system design**. This impact spans three key layers of systems:  
- OS or Kernel Layer  
- Datacenter Networks & Cloud Operations  
- Cluster Scheduling and Systems Algorithm Design  

The related paper (*Barbarians at the Gate*) further explores how AI is "upending" traditional systems research paradigms.  


### 4. Methods  
The slide does not explicitly list methods, but the context implies:  
- **LLMs/agents as design drivers**: Using AI to inform or automate system design decisions across the three layers.  
- **Systems research paradigm shift**: The related paper likely examines how AI (specifically LLMs/agents) is changing the methodologies used in systems research (e.g., from traditional optimization to AI-driven decision-making).  


### 5. Results  
The slide does not present specific quantitative results (e.g., performance metrics, efficiency gains). However, the **main qualitative finding** is that LLMs and agents are now a dominant force in system design, with applications across the three highlighted layers.  


### 6. Figures/Charts  
The slide does not include any figures, charts, or visualizations. It is a text-based slide with bullet points and a paper reference.  


### 7. Conclusions  
The key takeaways are:  
1. **AI-driven system design**: LLMs and agents are now central to how systems are designed, impacting core layers (OS/kernel, datacenter networks/cloud ops, cluster scheduling/algorithms).  
2. **Paradigm shift in systems research**: The related paper (*Barbarians at the Gate*) argues that AI is "upending" traditional systems research, forcing a reevaluation of methodologies and priorities.  

In short, AI (specifically LLMs and agents) is no longer a peripheral tool in systems research but a fundamental driver of innovation and design.<|end_of_box|>

---

## Presentation 161

**Source**: `IMG20251206104054.jpg`

<|begin_of_box|>### 1. Title  
Introducing LLM Fingerprint  


### 2. Authors  
Author names and affiliations are **not visible** on the slide.  


### 3. Main Contribution  
The presentation introduces the **LLM Fingerprint**—a compact subset of an LLM’s layers—as a proxy for the full LLM. This addresses the computational cost of evaluating full LLMs by enabling linear extrapolation of latency and memory from a few layers.  


### 4. Methods  
- **Core Insight**: Hidden layers in LLMs are repetitive, so full LLM latency and memory can be **linearly extrapolated** from a small number of layers.  
- **Experiment**: Validated using Llama 2 7B, measuring latency (seconds) and memory (GB) across 0–30 hidden layers.  


### 5. Results  
- **Fingerprint Size**: For Llama-70b, the fingerprint is just **2.40% of the whole model**.  
- **Linear Trends**:  
  - Latency (seconds) increases linearly with the number of hidden layers (0–30).  
  - Memory (GB) also increases linearly with the number of hidden layers (0–30).  


### 6. Figures/Charts  
Two line charts visualize the linear relationship between hidden layers and LLM performance:  
- **Left Chart**: Plots *Latency* (y-axis: 0–2.5 seconds) against *# Hidden Layers* (x-axis: 0–30).  
- **Right Chart**: Plots *Memory* (y-axis: 0–10 GB) against *# Hidden Layers* (x-axis: 0–30).  


### 7. Conclusions  
- The **LLM Fingerprint** is a practical, compact proxy for full LLMs.  
- Its utility stems from the **repetitive nature of hidden layers**, which enables linear extrapolation of latency and memory from a few layers.  
- The example with Llama-70b demonstrates that the fingerprint is a tiny fraction (2.40%) of the whole model, making it a cost-effective tool for evaluating LLMs.<|end_of_box|>

---

## Presentation 162

**Source**: `IMG20251206104324.jpg`

<|begin_of_box|>### 1. Title  
Impact of Tensor Parallelism on LLM’s Latency  


### 2. Authors  
Authors and affiliations are not provided in the slide or OCR text.  


### 3. Main Contribution  
The presentation analyzes how **tensor parallelism (TP)**—a technique to distribute large language model (LLM) computations across multiple GPUs—affects LLM latency.  


### 4. Methods  
- **Latency Modeling**: Latency is modeled as a function of the degree of tensor parallelism (\( d_{TP} \))):  
  \[
  L(d_{TP}) = \frac{X}{d_{TP}}} + b \times Overhead_{TP}
  \]  
  - The first term (\( \frac{X}{d_{TP}}} \)) represents **computation time**, which decreases with increasing \( d_{TP} \) (more GPUs分担 computation).  
  - The second term (\( b \times Overhead_{TP} \)) represents **overhead** from tensor parallelism (e.g., communication via "all-reduce" operations), which increases with \( d_{TP} \).  

- **Visualized Components**: The diagram includes:  
  - Multiple GPUs (labeled "GPU") performing parallel computations.  
  - An "all-reduce" operation (a communication primitive to synchronize data across GPUs).  
  - Overhead boxes (labeled "b x Overhead_TP") representing additional latency from tensor parallelism.  


### 5. Results  
The slide does not present specific numerical results (e.g., latency values for different \( d_{TP} \))). However, the model implies a **trade-off** between computation reduction and overhead:  
- Increasing \( d_{TP} \) reduces computation time (inversely proportional to \( d_{TP} \))).  
- However, increasing \( d_{TP} \) also increases overhead (proportional to \( d_{TP} \))), which may offset the computation gains.  


### 6. Figures/Charts  
The slide includes a **diagram** illustrating the impact of tensor parallelism on LLM latency:  
- **Left Side**: Multiple rectangular boxes (representing GPUs) with labels "GPU" (top) and "b x Overhead_TP" (middle/bottom, with "..." indicating multiple instances).  
- **Middle**: A vertical arrow connecting the GPU/overhead boxes to the right side, representing the flow of computation and communication.  
- **Right Side**: A diamond labeled "all-reduce" (representing communication) and a stack of wavy rectangles (representing the aggregated output of the parallel computations).  


### 7. Conclusions  
The key takeaway is that **tensor parallelism introduces a trade-off between computation reduction and overhead** when optimizing LLM latency:  
- Increasing the degree of tensor parallelism (\( d_{TP} \))) reduces computation time (by distributing work across more GPUs).  
- However, increasing \( d_{TP} \) also increases overhead (from communication and synchronization across GPUs), which may negate the benefits of reduced computation.  

The model presented captures this trade-off, emphasizing that **optimal tensor parallelism depends on balancing computation reduction and overhead**—a critical consideration for deploying LLMs at scale.<|end_of_box|>

---

## Presentation 163

**Source**: `IMG20251206104341.jpg`

<|begin_of_box|>### 1. Title  
Impact of Pipeline Parallelism on LLM's Latency  


### 2. Authors  
Author names and affiliations are **not provided** in the slide or OCR text.  


### 3. Main Contribution  
The presentation analyzes how **pipeline parallelism** (a technique to distribute LLM computation across multiple GPUs) affects the **latency** of Large Language Model (LLM) inference. The core contribution is a **latency model** that quantifies the impact of pipeline parallelism parameters.  


### 4. Methods  
The slide presents a **mathematical model** for LLM latency as a function of two parallelism parameters:  
- \( d_{TP} \): Likely the number of devices/stages for **tensor parallelism** (TP).  
- \( d_{PP} \): Likely the number of devices/stages for **pipeline parallelism** (PP).  

The latency formula is:  
\[ L(d_{TP}, d_{PP}) = \frac{X}{d_{TP} \times d_{PP}}} + b \times Overhead_{TP} \]  
- The first term (\( \frac{X}{d_{TP} \times d_{PP}}} \)) represents **computational latency**, which decreases as \( d_{TP} \) or \( d_{PP} \) increase (more parallelism).  
- The second term (\( b \times Overhead_{TP} \)) represents **pipeline parallelism overhead**, which accounts for communication delays between pipeline stages.  


### 5. Results  
The slide implies two key findings:  
1. **Pipeline parallelism reduces per-GPU work**: The text notes that pipeline parallelism "basically reduce the work of every GPU once again," which translates to lower computational latency per GPU.  
2. **Latency decreases with parallelism (but overhead matters)**: The formula shows that increasing \( d_{TP} \) or \( d_{PP} \) (more parallelism) reduces the computational latency term. However, the overhead term (\( b \times Overhead_{TP} \)) may increase with more pipeline stages, so there is a tradeoff between parallelism and overhead.  


### 6. Figures/Charts  
The slide includes a **diagram of pipeline parallelism** (see OCR text for visual details):  
- The diagram shows multiple GPUs arranged in a **vertical pipeline** (rows of GPUs) with **horizontal tensor parallelism groups** (columns of GPUs).  
- Arrows indicate the **data flow** between GPUs: data moves from one GPU to the next in the pipeline (vertical direction) and between tensor parallelism groups (horizontal direction).  
- The diagram visually represents how pipeline parallelism distributes LLM computation across multiple GPUs, with each GPU handling a subset of the model’s layers (pipeline stages).  


### 7. Conclusions  
The key takeaways from the presentation are:  
1. **Pipeline parallelism improves LLM latency**: By distributing the computation of LLM layers across multiple GPUs in a pipeline, the work per GPU is reduced, leading to lower inference latency.  
2. **Latency is a function of parallelism parameters**: The presented latency model shows that latency decreases as the number of tensor parallelism devices (\( d_{TP} \)) or pipeline parallelism stages (\( d_{PP} \)) increases. However, pipeline parallelism introduces an overhead term that must be balanced against the benefits of parallelism.  
3. **Tradeoff between parallelism and overhead**: While increasing parallelism (more \( d_{TP} \) or \( d_{PP} \)) reduces computational latency, the pipeline overhead term may increase, leading to a diminishing return on latency reduction. Optimal pipeline parallelism configuration requires balancing these factors.<|end_of_box|>

---

## Presentation 164

**Source**: `IMG20251206104829.jpg`

<|begin_of_box|>### 1. Title  
*Introducing MaverIQ: An Intent-based LLM Inference Serving System*  


### 2. Authors  
**Missing** (no author names or affiliations are visible in the slide or OCR text).  


### 3. Main Contribution  
MaverIQ is an **intent-based system** for serving large language model (LLM) inferences. It addresses the challenge of optimizing LLM deployment by leveraging user intent, model fingerprints, and real-time cluster resource awareness.  


### 4. Methods  
Key approaches include:  
- **Model Fingerprinting**: Generating unique "fingerprints" of LLMs to capture their characteristics.  
- **Profiling & Estimation**: Using a *Profiler* to collect metrics (e.g., memory usage, latency) and an *Estimator* to predict performance for different model configurations.  
- **Configuration Mapping**: A *Configuration Map* stores precomputed metrics (e.g., memory: 14.4GB, latency: 381ms for model `m1`/config `c1`) to enable fast lookup during deployment.  
- **Intent-Driven Controllers**: A *Fingerprint Controller* manages model fingerprints, while a *Deployment Controller* uses user intent (from app developers) and the Configuration Map to make deployment decisions (e.g., selecting optimal model/config for a given intent).  
- **Worker & Monitoring**: A *Worker* (with GPUs) runs LLM inferences, while a *Monitoring Daemon* tracks resource usage (e.g., GPU utilization) to inform future deployment decisions.  


### 5. Results  
Key findings (from the *Configuration Map*):  
- For model `m1` (config `c1`): Memory = 14.4GB, Latency = 381ms.  
- For model `m1` (config `c2`): Memory = 25.5GB, Latency = 104ms.  
- For model `m2` (config `c1`): Memory = 11.8GB, Latency = 205ms.  

These results demonstrate how different model configurations trade off memory usage and latency—critical for optimizing LLM inference performance.  


### 6. Figures/Charts  
The primary visualization is a **system architecture diagram** (see slide image) that illustrates:  
- **Components**: Generator (with Generator, Fingerprint, Profiler, Metrics, Estimator), Model Provider (provides Model), App Developer (provides User Intent), Fingerprint Controller, Deployment Controller, Configuration Map (with model/config/metrics entries), and Worker (with Monitoring Daemon and GPUs).  
- **Data Flow**: Arrows show how user intent (from app developers) and model fingerprints (from model providers) are processed by controllers, which use the Configuration Map to make deployment decisions. The Worker then executes LLM inferences, with the Monitoring Daemon tracking resource usage.  


### 7. Conclusions  
MaverIQ addresses the complexity of LLM inference serving by:  
- **Leveraging Intent**: Using user intent (from app developers) to guide deployment decisions, ensuring alignment with application requirements.  
- **Optimizing with Fingerprints & Metrics**: Using model fingerprints and precomputed metrics (via the Configuration Map) to quickly identify optimal model/configurations for a given intent.  
- **Resource-Aware Deployment**: Integrating real-time monitoring (via the Monitoring Daemon) to track cluster resource usage (e.g., GPU availability) and make proactive deployment decisions.  

In summary, MaverIQ enables efficient, intent-driven LLM inference serving by combining model profiling, configuration mapping, and resource-aware deployment.<|end_of_box|>

---

## Presentation 165

**Source**: `IMG20251206105142.jpg`

<|begin_of_box|>### 1. Title  
Existing Approaches: KV Cache Swapping → Introducing Parameter Remapping  


### 2. Authors  
Yi Xu, Ziming Mao, Xiangxi Mo, Shu Liu, and Ion Stoica (from the paper *“Plex: Pooling CPU Memory for LLM Inference”*).  


### 3. Main Contribution  
Addresses latency and memory overhead in Large Language Model (LLM) inference by comparing two approaches:  
- **Existing**: KV Cache Swapping (manages KV cache between CPU DRAM and GPU HBM).  
- **New**: Parameter Remapping (reorganizes model parameters between CPU DRAM and GPU HBM to optimize KV cache usage).  


### 4. Methods  
- **KV Cache Swapping**: Swaps KV cache (key-value cache for LLM token generation) between GPU HBM and CPU DRAM. Requires backing up KV cache to CPU memory *after each token generation*, leading to frequent synchronization.  
- **Parameter Remapping**: Reorganizes model parameters (stored in CPU DRAM and GPU HBM) to free up GPU HBM space for KV cache. This reduces the need for frequent KV cache swapping.  


### 5. Results  
- **KV Cache Swapping**: Reduces latency by up to 2X but incurs overhead from frequent synchronization (backing up KV cache to CPU memory after each token generation).  
- **Parameter Remapping**: (Implied by the slide) Aims to eliminate the overhead of KV Cache Swapping by optimizing parameter placement, though specific metrics (e.g., latency reduction, synchronization overhead) are not detailed in this slide.  


### 6. Figures/Charts  
Two diagrams illustrate the two approaches:  
- **Left (KV Cache Swapping)**:  
  - CPU DRAM: Contains “Parameters” (model weights) and “Swapped KV Cache” (KV cache moved from GPU to CPU).  
  - GPU HBM: Contains “Parameters” and “KV Cache” (active KV cache for token generation).  
  - Arrows: Show data transfer between “Swapped KV Cache” (CPU) and “KV Cache” (GPU).  
  - “Effective KV Cache”: Dashed box indicating the combined KV cache (swapped + active) used for inference.  

- **Right (Parameter Remapping)**:  
  - CPU DRAM: Contains “Parameters” (model weights).  
  - GPU HBM: Contains “Parameters” (reorganized model weights) and “KV Cache” (active KV cache for token generation).  
  - “Effective KV Cache”: Dashed box indicating the KV cache is now effectively managed within GPU HBM (no need for frequent swapping).  


### 7. Conclusions  
- **KV Cache Swapping** is effective for reducing latency in LLM inference but suffers from overhead due to frequent synchronization (backing up KV cache to CPU memory after each token generation).  
- **Parameter Remapping** is introduced as a new approach to address the overhead of KV Cache Swapping. By reorganizing model parameters between CPU DRAM and GPU HBM, Parameter Remapping optimizes the use of GPU HBM for KV cache, reducing the need for frequent KV cache swapping and synchronization.  

(Note: Specific results for Parameter Remapping (e.g., latency reduction, synchronization overhead) are not detailed in this slide, but the approach is presented as a solution to the limitations of KV Cache Swapping.)<|end_of_box|>

---

## Presentation 166

**Source**: `IMG20251206105222.jpg`

<|begin_of_box|>1. **Title**: Challenges in Parameter Remapping  
2. **Authors**: Ruihao (affiliation not specified in the slide)  
3. **Main Contribution**: Identifies and frames key challenges in parameter remapping for systems involving model adaptation (e.g., expanding key-value cache based on available models).  
4. **Methods**: The slide does not detail specific methods, but the accompanying text suggests the system expands key-value cache based on available models. Further methodological details are not provided in the visible slide.  
5. **Results**: The slide does not present results (e.g., metrics, outcomes); it focuses on framing challenges.  
6. **Figures/Charts**: The slide includes a list of four challenges (no charts/figures) and a photo of the author (Ruihao).  
7. **Conclusions**: The crux of the system is addressing the challenges in parameter remapping (as emphasized by the slide’s focus on these challenges and the accompanying text).<|end_of_box|>

---

## Presentation 167

**Source**: `IMG20251206105318.jpg`

<|begin_of_box|>### 1. Title  
AI Workloads Are Reshaping the Systems Stack  


### 2. Authors  
Neeraja (affiliation: UT-SysML, University of Texas at Austin; email: Neeraja@austin.utexas.edu)  


### 3. Main Contribution  
Analyzes how Large Language Models (LLMs) and LLM-based agents stress multiple layers of the systems stack, identifying key challenges (configuration, GPU memory, compute concurrency, power) and presenting solutions.  


### 4. Methods  
Key approaches for addressing challenges in the systems stack:  
- **Configuration & deployment**: *MaverIQ* (intent-driven, analytically-grounded selection of LLM configurations).  
- **GPU memory pressure**: *Oneiros* (dynamic parameter-remapping to optimize memory usage).  
- **Compute concurrency & interference**: *TieBreaker* (load-aware selection of GPU sharing mechanisms to minimize interference).  
- **Power & carbon footprint**: *The Utilization Fallacy* (analysis of power utilization inefficiencies in AI workloads).  


### 5. Results  
Results are presented in referenced conference papers (e.g., SC’25 for MaverIQ, SoCC’25 for Oneiros, HotCarbon’25 for The Utilization Fallacy). Specific metrics (e.g., memory savings, latency reduction, power efficiency) are not explicitly listed in the slide.  


### 6. Figures/Charts  
No visible figures/charts beyond a QR code (likely linking to additional materials or the author’s contact).  


### 7. Conclusions  
Key takeaways:  
- LLMs and LLM-based agents impose significant stress on multiple layers of the systems stack (configuration, GPU memory, compute concurrency, power).  
- The presented solutions (MaverIQ, Oneiros, TieBreaker, The Utilization Fallacy) address these challenges through intent-driven optimization, dynamic parameter adjustment, load-aware resource sharing, and analysis of power utilization inefficiencies.  
- Future systems design must account for the unique demands of AI workloads to ensure efficiency, scalability, and sustainability.<|end_of_box|>

---

## Presentation 168

**Source**: `IMG20251206105728.jpg`

<|begin_of_box|>### 1. Title  
Can LLM agents autonomously optimize OS schedulers?  


### 2. Authors  
Authors and affiliations are not visible in the slide or OCR text.  


### 3. Main Contribution  
The presentation explores whether **LLM agents can autonomously optimize OS schedulers** to address two key gaps:  
- **Semantic Gap**: Default OS schedulers (e.g., EEVDF) fail to understand application needs (e.g., latency vs. throughput, batch vs. interactive, different SLOs).  
- **Human Knowledge Gap**: While OSes provide knobs (e.g., `sched_ext`), stakeholders lack expertise: workload developers don’t understand kernel internals; sysadmins lack workload insight; end users lack both kernel and workload expertise.  


### 4. Methods  
The slide does not explicitly detail methods. However, the core approach likely involves using **LLM agents** to:  
- Analyze application requirements (e.g., latency, throughput).  
- Interpret kernel internals and scheduler knobs (e.g., `sched_ext`).  
- Autonomously adjust scheduler configurations to optimize performance.  


### 5. Results  
The slide does not present any results, metrics, or outcomes.  


### 6. Figures/Charts  
The slide uses a **two-column text layout** to present the motivation and problem:  
- Left column: *Semantic Gap* (lists how default schedulers fail to understand app needs).  
- Right column: *Human Knowledge Gap* (lists expertise gaps among stakeholders).  


### 7. Conclusions  
The slide does not explicitly state conclusions. However, the title and motivation imply that the conclusion would address whether **LLM agents can effectively and autonomously optimize OS schedulers** to bridge the semantic and human knowledge gaps.  


### Notes on Missing Information  
- Authors, methods, results, and conclusions are not clearly specified in the slide.  
- The slide focuses on motivation and problem definition rather than technical details or outcomes.<|end_of_box|>

---

## Presentation 169

**Source**: `IMG20251206110142.jpg`

<|begin_of_box|>### 1. Title  
*Our Insight: Goal-Inference vs Policy-Synthesis*  


### 2. Authors  
Author names and affiliations are **not visible** in the slide.  


### 3. Main Contribution  
The presentation proposes using a **Large Language Model (LLM) Agent** as an operating system (OS)-level component. The goal is to:  
- Bridge the **semantic gap** (between high-level workload intent and low-level system execution) and **knowledge gap** (between AI reasoning and system operations).  
- Maintain consistent OS abstractions.  


### 4. Methods  
The solution is structured as a **two-stage process**:  

#### Stage 1: Goal-Inference (AI Agent)  
- Uses tools to analyze:  
  - Workload intent and structure.  
  - System environment (e.g., resource usage, dependencies).  
- Output: A **Workload Profile** (summarizes analyzed workload/system data).  

#### Stage 2: Policy-Synthesis (LLM)  
- Takes the Workload Profile as input.  
- Uses the LLM to:  
  - Configure or generate **safe, efficient eBPF schedulers** (eBPF is a kernel-level programming framework for low-overhead system optimization).  
- Output: Optimized eBPF schedulers tailored to the workload.  


### 5. Results  
The slide **does not provide specific quantitative results** (e.g., performance metrics, error rates, or comparative benchmarks).  


### 6. Figures/Charts  
The slide includes a **diagram** illustrating the two-stage process:  
- **Top Section**:  
  - Left: "AI Agent" box labeled "Goal-Inference" (describes Stage 1).  
  - Middle: "Workload Profile" (output of Stage 1, input to Stage 2).  
  - Right: "Policy-Synthesis" box (describes Stage 2).  
- **Bottom Section**:  
  - Two boxes under "System" with goals:  
    1. **Left Box**: "Goal: System remains safe and useful as AI gets better -> Separate AI reasoning from system execution" (emphasizes safety and separation of concerns).  
    2. **Right Box**: "Goal: Manage OS like a human SRE to deploy app and reduce overhead -> Agent works in user control plane, code optimizes kernel data plane" (emphasizes efficiency, overhead reduction, and separation of user/kernel planes).  


### 7. Conclusions  
The key takeaways are:  
- The **two-stage approach** (Goal-Inference → Policy-Synthesis) effectively bridges semantic/knowledge gaps while maintaining OS abstractions.  
- The LLM Agent, positioned as an OS-level component, enables **safe, efficient system optimization** (via eBPF schedulers) tailored to workload intent.  
- System goals emphasize **safety** (separating AI reasoning from execution) and **efficiency** (reducing overhead via user control plane agent work and kernel data plane optimization).  


**Note**: Information about authors, specific results, and detailed implementation is **not provided** in the slide.<|end_of_box|>

---

## Presentation 170

**Source**: `IMG20251206111709.jpg`

<|begin_of_box|>### 1. Title  
MoE-GPS: Guidelines for Prediction Strategy for Dynamic Expert Duplication in MoE Load Balancing  


### 2. Authors & Affiliations  
- Haiyue Ma (Princeton University)  
- Zhixu Du (Duke University)  
- Yiran Chen (Duke University)  


### 3. Main Contribution  
Addresses **load imbalance** in multi-GPU Mixture of Experts (MoE) networks during Large Language Model (LLM) inference. Proposes **MoE-GPS**, a framework that provides guidelines for selecting the optimal prediction strategy (Token-to-Expert or Distribution-Only) for dynamic expert duplication to balance load.  


### 4. Methods  
- **Two Prediction Strategies**:  
  - *Token-to-Expert Prediction*: Predicts each token’s exact expert mapping (traditional approach).  
  - *Distribution-Only Prediction*: Predicts overall token distribution to reduce overhead (advocated approach).  
- **MoE-GPS Framework**:  
  - Integrates a pre-trained predictor before each Attention layer to forecast expert usage and guide dynamic expert duplication.  
  - Models *Distribution-Only Prediction* using a multinomial distribution via Maximum Likelihood Estimation (MLE) to estimate per-expert token proportions.  
  - Models *Token-to-Expert Prediction* as a classification task using probability models, conditional probability models, and neural predictors (FFN/LSTM).  
- **Performance Simulator**:  
  - Extended an analytical performance simulator (LLMCompass) with MoE and Expert Parallelism support, plus prediction-error modeling to evaluate accuracy-overhead-latency tradeoffs under different hardware settings and token imbalance.  


### 5. Results  
- **Performance Improvement**: Distribution-Only Prediction improves end-to-end inference performance by **23%** compared to Token-to-Expert Prediction.  
- **Strategy Effectiveness**: A bar chart (Figure 5) shows:  
  - *Distribution-Only Prediction* is preferred when **skewness (token imbalance) is low** or communication is not a bottleneck (due to low complexity and zero online overhead).  
  - *Token-to-Expert Prediction* becomes more effective as **skewness increases**, especially under low-bandwidth interconnects (e.g., PCIe) (due to high accuracy at lower cost, with communication savings dominating).  


### 6. Figures/Charts  
- **Figure 5**: Bar chart titled *“Distribution-Only (D) vs Token-to-Expert (T) Prediction Effectiveness”*.  
  - **X-axis**: Degree of Imbalance (Skewness) (values: 1.0, 1.4, 1.8, 2.2).  
  - **Y-axis**: Prediction Effectiveness (range: -0.1 to 0.4).  
  - **Colors**: Differentiate between Distribution-Only (D) and Token-to-Expert (T) predictions, with sub-colors for metrics (e.g., latency, throughput).  


### 7. Conclusions  
- **Strategy Selection Guidelines**:  
  - Use *Distribution-Only Prediction* when skewness is low or communication is not a bottleneck (low complexity, zero online overhead).  
  - Use *Token-to-Expert Prediction* when skewness is high, especially under low-bandwidth interconnects (high accuracy, communication savings dominate).  
- **MoE-GPS Value**: Provides a framework to select the optimal prediction strategy based on system configurations (model architecture, system setup, communication bottlenecks) to balance load and improve inference performance in multi-GPU MoE networks.<|end_of_box|>

---

## Presentation 171

**Source**: `IMG20251206111751.jpg`

<|begin_of_box|>### 1. Title  
NeuSym-HLS: Learning-Driven Symbolic Distillation in High-Level Synthesis of Hardware Accelerators  


### 2. Authors  
- **Chung-Mou Pan**, Salma Elmalaki, Yasser Shoukry, Sitao Huang  
- **Affiliation**: EECS, University of California, Irvine  


### 3. Main Contribution  
NeuSym-HLS addresses the challenge of **efficient DNN compression and hardware accelerator synthesis**. Traditional methods (e.g., quantization, pruning) fall short for aggressive hardware efficiency. NeuSym-HLS introduces **learning-driven symbolic distillation** to approximate DNNs as symbolic expressions, enabling better formal analysis and hardware synthesis via high-level synthesis (HLS).  


### 4. Methods  
- **Efficient DNN Compression**: Combines quantization, pruning, and symbolic distillation to enhance DNN compression.  
- **NeuSym-HLS Flow**: A pipeline for hardware accelerator synthesis:  
  1. **DNN Model Prep**: Train/prepare DNN models.  
  2. **Hardware-Aware Symbolic Distillation**: Approximate DNN layers as symbolic expressions (e.g., trigonometric, polynomial).  
  3. **Operator Search**: Select optimal symbolic operators (e.g., sin, cos, square) for distillation.  
  4. **Symbolic Layer Drop-In**: Integrate symbolic approximations into DNN layers.  
  5. **Accelerator Synthesis**: Use HLS compilers to translate symbolic approximations into hardware accelerator designs.  
- **Symbolic Distillation**: Approximate DNNs as symbolic expressions (e.g., \(x_1^2 + \sin(x_0) + \cos((x_1 - x_1) - \frac{1}{2}))\)) to enable formal analysis and hardware synthesis.  
- **High-Level Synthesis (HLS)**: Use HLS compilers (e.g., Vivado HLS) to compile C/C++ programs (with symbolic approximations) into hardware accelerator designs, optimizing for latency, resource usage (LUT, FF, DSP), and accuracy.  


### 5. Results  
- **Efficiency**: NeuSym-HLS-generated accelerators achieve **lower latency** (e.g., 12.8 ms for SCE vs. 18.4 ms for baseline) and **reduced resource usage** (e.g., 4.8% LUT for SCE vs. 13.8% for baseline) compared to baseline accelerators.  
- **Accuracy**: Symbolic distillation (especially with trig-enriched operators) maintains **high accuracy** (e.g., 98.1% accuracy for SCE vs. 97.5% for baseline) while reducing hardware complexity.  
- **Design Space Exploration**: NeuSym-HLS enables exploration of **symbolic operator combinations** (e.g., SCE: sin-cos-exp; SRL: square-relu; POL: polynomial) and **DNN layer selection** (1-layer vs. 2-layer distillation), leading to optimized trade-offs between accuracy, latency, and resource usage.  
- **Trig-Enriched Combinations**: Trig-enriched symbolic combinations (e.g., sin, cos) perform **significantly better** than non-trig combinations (e.g., square, relu) in terms of loss (e.g., 9.88×10⁻¹² loss for trig-enriched vs. 1.10×10⁻¹¹ for non-trig).  


### 6. Figures/Charts  
- **Efficient DNN Compression**: Puzzle piece diagram showing quantization, pruning, symbolic distillation, and hardware-friendly efficient ML model.  
- **NeuSym-HLS Flow**: Pipeline diagram with steps (DNN Model Prep, Symbolic Distillation, Operator Search, Symbolic Layer Drop-In, Accelerator Synthesis) and feedback loops.  
- **Symbolic Distillation Table**: Table showing complexity, loss, and equation for different symbolic approximations (e.g., complexity 1: loss 1926.54, equation 0.7614; complexity 13: loss 9.88×10⁻¹², equation \(x_1^2 + \sin(x_0) + \cos((x_1 - x_1) - \frac{1}{2}))\)).  
- **HLS Implementation Code**: Code snippet showing HLS C implementation of symbolic approximation of a DNN layer (e.g., `float fc3_symbolic(float x, float x1) { ... }`).  
- **Evaluation Charts**:  
  - **Latency and Resource Usage (MNIST)**: Bar chart comparing latency (ms) and resource usage (LUT, FF, DSP) for models (BL-MLP, SR-MLP, Q-MLP, Q-SR-MLP).  
  - **1-Layer vs. 2-Layer Distillation**: Bar chart comparing latency, LUT, FF, DSP usage, and accuracy for 1-layer vs. 2-layer distillation (models: SCE, SRL, POL).  
  - **Operator Combinations**: Bar chart showing accuracy, latency, LUT, FF, DSP usage for different operator combinations (e.g., base, sin-cos, square-relu).  
  - **Trig-Enriched vs. Non-Trig Loss**: Area chart showing loss over iterations for trig-enriched vs. non-trig combinations, with trig-enriched performing better.  


### 7. Conclusions  
- **NeuSym-HLS Effectiveness**: NeuSym-HLS is a viable approach for generating efficient hardware accelerators for DNNs, leveraging learning-driven symbolic distillation to balance accuracy and hardware efficiency.  
- **Symbolic Distillation Benefits**: Symbolic distillation, especially with trig-enriched operator combinations, significantly improves the accuracy and efficiency of DNN hardware accelerators compared to traditional compression methods (e.g., quantization, pruning).  
- **Design Space Exploration**: NeuSym-HLS enables systematic exploration of symbolic operator combinations and DNN layer selection, providing a flexible framework for optimizing hardware accelerator designs for diverse DNN workloads.  
- **HLS Integration**: High-level synthesis (HLS) effectively translates symbolic approximations of DNNs into hardware accelerator designs, leveraging HLS compilers to optimize for latency, resource usage, and accuracy—making NeuSym-HLS a practical solution for DNN hardware acceleration.<|end_of_box|>

---

## Presentation 172

**Source**: `IMG20251206111753.jpg`

<|begin_of_box|>### 1. Title  
*Small, Fast, and Certain: Developing a Specialized Verilog Code Completion Solution for the Enterprise*  


### 2. Authors  
Eran Avidan\*, Lior Tondovsky\*, Amitai Armon  
Al Solutions Group, Intel  


### 3. Main Contribution  
Developed an **on-prem SystemVerilog code completion model** optimized for accuracy, latency, and privacy. Achieved **74% exact-match (EOL-EM) accuracy** on real production data—outperforming larger general-purpose models.  


### 4. Methods  
Key techniques:  
- **Data Curation**: 100K internal SystemVerilog files cleaned/deduplicated (yielding ~1B tokens). Overlapping sliding windows improved long-range context exposure.  
- **Model Preparation**: Base models: *StarCoderBase-1B* and *TinyStarCoder-164M*. Three-stage fine-tuning:  
  1. Domain adaptation on curated HDL data.  
  2. Context scaling (1K → 2K tokens).  
  3. Fill-in-the-Middle (FIM) training for mid-line completions.  
- **Confidence-Based Gating**: Minimum token probability used for dynamic truncation. Higher thresholds improve accuracy; lower thresholds increase coverage—enabling real-time latency-accuracy control without retraining.  
- **Evaluation Protocol**: 10K unseen files; one random cursor per file. Primary metric: Exact Match (EM), compared with GPT-4 semantic scoring (r ≈ 0.9).  


### 5. Results  
Key findings:  
- **Accuracy**: 74% EOL-EM (48% gain over GPT-3.5-turbo).  
- **Model Comparison**: Compact fine-tuned models (e.g., *StarCoder-1B-FIM-FT*) outperformed GPT-3.5-turbo and Mistral-7B (GPT-4 had no completion API).  
- **Confidence Gating**: Tunable control of quality vs. latency (e.g., τ=0.85 → 82.83% EM, 86.40% coverage).  
- **Deployment**: Entire training-to-deployment pipeline completed within days.  


### 6. Figures/Charts  
Two key tables:  
- **Table 1**: EOL-EM accuracy on 10K test set. Compares models (e.g., *StarCoder-1B-FIM-FT* with 74% EOL-EM at 2048 context) across context sizes and metrics.  
- **Table 2**: Effect of probability threshold (τ) on coverage, accuracy (EM), and median length (tokens/lines). Shows tradeoffs: lower τ (0.70) → 91.00% coverage, 72.90% EM; higher τ (0.85) → 86.40% coverage, 82.83% EM.  


### 7. Conclusions  
Key takeaways:  
- A **compact 1B-parameter Verilog model** can outperform larger LLMs when adapted with domain data.  
- **Confidence-based gating** enables controllable, low-latency completions.  
- The **privacy-preserving pipeline** supports fast iteration and on-prem deployment for enterprise code intelligence.<|end_of_box|>

---

## Presentation 173

**Source**: `IMG20251206111848.jpg`

<|begin_of_box|>### 1. Title  
*A Data-driven ML Approach for Maximizing Performance in LLM-Adapter Serving*  


### 2. Authors & Affiliations  
- **Authors**: Ferran Agulló¹,², Joan Oliveras¹,², Chen Wang³, Alberto Gutierrez-Torre¹, Olivier Tardieu³, Alaa Youssef³, Jordi Torres¹,², Josep Ll. Berral²,¹.  
- **Affiliations**: ¹Barcelona Supercomputing Center, ²Universitat Politècnica de Catalunya - BarcelonaTech, ³IBM Research.  


### 3. Main Contribution  
The poster presents a **data-driven machine learning (ML) approach** to optimize performance in serving LLM adapters. The core problem addressed is balancing GPU/CPU resource utilization, throughput, and latency by optimizing adapter allocation and configuration (PAR_max).  


### 4. Methods  
The approach consists of two key stages:  
1. **Digital Twin (DT)**: A virtual replica of the LLM adapter-serving system. It emulates the system’s internal state and execution dynamics **offline and fast**, generating large synthetic performance datasets efficiently.  
2. **ML Modeling**: Predictive models (linear and tree-based) trained on the DT-generated data. These models estimate the **optimal adapter allocation** (number of adapters per GPU-CPU pair) and **PAR_max configuration** (maximum number of GPU-resident adapters).  


### 5. Results  
Key findings include:  
- **Digital Twin Accuracy**: The DT accurately reproduces real-system behavior. Throughput and Inter-Token Latency (ITL) have maximum errors of 5.1% and 9.6%, respectively. Time To First Token (TTFT) has a higher average error of 17.9%.  
- **Digital Twin Speedup**: The DT delivers up to a **90x speedup** compared to running a full one-hour real execution, while maintaining minimal resource usage.  
- **ML Model Performance**:  
  - Linear models fail to capture task complexity.  
  - Tree-based models produce **highly consistent predictions** with real values, achieving a maximum average error of 1.0% for the optimal number of adapters.  
  - Prediction error for optimal PAR_max is higher (max 7.2%), but shallow decision trees (fewer than 30 rules) maintain competitive accuracy while remaining compact and interpretable.  


### 6. Figures/Charts  
The poster includes several key visualizations:  
- **System Architecture Diagram**: Illustrates the LLM adapter-serving system, showing interactions between GPU/CPU resources, LLMs, and adapters (GPU-resident vs. CPU-resident).  
- **Digital Twin Workflow Diagram**: Depicts the two-stage data-driven ML approach: (1) DT creation/usage to generate performance data, and (2) ML model creation/usage to predict optimal adapter allocation and PAR_max.  
- **Performance Metrics Plots**: Three line graphs showing **total throughput**, **mean ITL**, and **mean TTFT** as functions of PAR_max (number of GPU-resident adapters). These plots compare real-system results (solid lines) with DT predictions (dashed lines) for different request rates.  
- **ML Model Comparison Table**: A table comparing linear and tree-based ML models in predicting the optimal number of adapters and PAR_max. Metrics include model type, number of adapters (%), PAR_max (%), and prediction time (ms).  


### 7. Conclusions  
The key takeaways are:  
- A **data-driven ML approach** using a Digital Twin and predictive ML models effectively optimizes LLM adapter serving performance.  
- The **Digital Twin** accurately reproduces real-system behavior with significant speedup, enabling efficient generation of performance data.  
- **Tree-based ML models** outperform linear models in capturing the complexity of adapter allocation and PAR_max configuration, providing highly consistent predictions with minimal error.  
- The approach balances GPU/CPU resource utilization, throughput, and latency, enabling efficient serving of LLM adapters with minimal computational overhead.<|end_of_box|>

---

## Presentation 174

**Source**: `IMG20251206111910.jpg`

<|begin_of_box|>### 1. Title  
SEDM: Scalable Self-Evolving Distributed Memory for Agents  


### 2. Authors  
- Haoran Xu (Gradient, Zhejiang University)  
- Jiacong Hu (South China University of Technology)  
- Xinyuan Song (Emory University)  
- Ke Zhang (Waseda University)  
- Lei Yu (University of Toronto)  
- Yuxin Tang (Rice University)  
- Yiqun Duan (University of Technology Sydney)  
- Ruiqi Chu (University of Technology Sydney)  
- Eric Yang (University of Technology Sydney)  
- Lynn Ai (University of Technology Sydney)  
- Bill Shi (University of Technology Sydney)  


### 3. Main Contribution  
SEDM addresses challenges in long-term multi-agent systems (e.g., noise accumulation, uncontrolled memory growth, limited generalization). It transforms memory from a passive repository into an **adaptive, verifiable, and scalable system** via:  
- Verifiable write admission (reproducible replay).  
- Self-scheduling memory controller (dynamic ranking/consolidation).  
- Cross-domain knowledge diffusion (abstracting reusable insights).  


### 4. Methods  
SEDM’s core components:  
1. **Verifiable Write Admission**: Task traces are packaged into a *Self-Contained Execution Context (SCEC)* (inputs/outputs/tool summaries/seeds/hashes). A candidate memory is evaluated via **paired A/B replay** (original vs. injected); an admission gate accepts items with positive scores (assigns initial weight) or discards them.  

2. **A/B Test for Memory Item Initialization**: The memory controller performs:  
   - **Memory Scheduling**: Uses \( s(q,m) = \text{sim}(q,m) \times w(m) \) for retrieval/injection.  
   - **Consolidation & Evolution**: Updates weights from outcomes and merges near-duplicate items (\( \text{Merge}(m_i, m_j) \))).  
   - **Knowledge Diffusion**: Abstracts reusable insights (\( m_{\text{general}} = \text{Abstract}(m_{\text{specific}}}) \)).  


### 5. Results  
SEDM was evaluated on two benchmarks: **FEVER** (fact verification) and **HotpotQA** (multi-hop reasoning). Key findings:  
- **Table 1**: SEDM achieves the **best accuracy** on both benchmarks (e.g., 66% on FEVER, 39% on HotpotQA) while **substantially reducing token consumption** (e.g., 2.47M prompt tokens on FEVER vs. 3.62M for G-Memory).  

- **Table 2 (Ablation)**: SCEC (verifiable admission) yields **substantial accuracy gains** (e.g., 64% on FEVER vs. 57% for No Memory) at the cost of increased token usage. The **self-scheduling mechanism** provides further improvements with minimal overhead (e.g., 66% on FEVER with +SCEC+Self-Scheduling vs. 64% with +SCEC alone).  

- **Table 3 (Cross-Domain)**: SEDM excels in **in-domain scenarios** (e.g., 66% on FEVER when memory is collected from FEVER) and shows **promising cross-domain generalization** (e.g., 64% on FEVER when memory is collected from HotpotQA, vs. 57% for No Memory).  


### 6. Figures/Charts  
- **Fig. 1**: Illustrates three memory strategies:  
  - *No Memory*: Agent interacts with the environment without retaining past information.  
  - *Fixed Memory*: Agent retrieves from a static memory pool (prone to excessive growth).  
  - *SEDM*: Introduces verifiable write admission, parallel simulation, and adaptive scheduling to build high-quality, self-evolving memory.  

- **Fig. 2**: Depicts SEDM’s architecture, including:  
  - *Verifiable Write Admission* (left): Task traces → SCEC → admission gate.  
  - *Packaging & Distributed Replay* (bottom): SCEC → candidate memory → A/B replay.  
  - *A/B Test for Memory Item Initialization* (right): Memory controller → scheduling/consolidation/knowledge diffusion.  


### 7. Conclusions  
SEDM transforms multi-agent memory into an **adaptive, verifiable, and scalable system** via SCEC-based admission, self-scheduling refinement, and cross-domain knowledge diffusion. It effectively addresses challenges like noise accumulation, uncontrolled memory growth, and limited generalization—while improving accuracy and efficiency on FEVER and HotpotQA.<|end_of_box|>

---

## Presentation 175

**Source**: `IMG20251206112006.jpg`

<|begin_of_box|>### 1. Title  
Towards Agentic OS: An LLM Agent Framework for Linux Schedulers  
Subtitle: SchedCP: Autonomous, Safe, and Efficient OS Optimization  


### 2. Authors & Affiliations  
- Yusheng Zheng (UC Santa Cruz)  
- Yanpeng Hu (ShanghaiTech University)  
- Wei Zhang (University of Connecticut)  
- Andi Quinn (UC Santa Cruz)  


### 3. Main Contribution  
SchedCP is an LLM agent framework for Linux schedulers that enables **autonomous, safe, and efficient OS optimization**. It addresses the limitations of traditional RL-based and naive LLM/agent approaches by decoupling AI reasoning from system execution.  


### 4. Methods  
- **Decoupled Architecture**: Separates the AI’s role (reasoning: “what/how to optimize”) from the system’s role (execution: “how to observe/act”).  
- **Goal-Inference**: Uses tools to analyze workload intent, structure, and system environments.  
- **Policy-Synthesis**: Leverages LLMs to generate safe, efficient eBPF schedulers from workload analysis.  
- **Multi-Agent System (SchedCP)**: Includes agents for planning, observation, execution, learning, and AI logic (sched-agent). The system integrates components like a workload analysis engine, execution verifier, and scheduler policy repository.  


### 5. Results  
Preliminary (POC) results demonstrate significant improvements:  
- **Kernel Build Speedup**: 1.79x (vs. default Linux EEVDF).  
- **P99 Latency Reduction**: 2.11x (vs. default).  
- **Throughput Improvement**: 1.60x (vs. default).  
- **Cost Reduction vs. Naive**: 13x (implied by efficiency gains).  

Additional results from Schbench (a scheduler benchmark) and test cases confirm:  
- **Schbench**: P99 latency reduced by 2.11x, throughput improved by 1.60x (Iter 3 times vs. default).  
- **Test Cases**: Custom scheduler (SchedCP) outperforms the default scheduler in most test cases (e.g., ctest suite: 16.7s vs. 22.8s; video transcode: 17.6s vs. 23.5s).  


### 6. Figures/Charts  
- **Kernel Build Time Bar Chart**: Compares average build time (seconds) for different schedulers (e.g., Iter 3 times: 7.60s, 1.79x speedup).  
- **Schbench Throughput/P99 Latency Chart**: Dual-axis chart showing throughput (req/s, blue bars) and P99 latency (ms, orange bars) for different schedulers (e.g., Iter 3 times: 1452 req/s, 19.1 ms).  
- **Test Cases Wall Clock Time Bar Chart**: Compares average wall clock time (seconds) for various test cases (e.g., compression, ctest suite, video transcode) between the default scheduler (blue bars) and custom scheduler (orange bars).  


### 7. Conclusions  
- SchedCP successfully demonstrates that LLM agents can autonomously optimize Linux schedulers with significant performance gains.  
- The decoupled architecture ensures safety (system remains functional even if AI fails) and efficiency (AI reasoning and system execution are independent).  
- Preliminary results confirm that SchedCP outperforms traditional RL-based and naive LLM/agent approaches across multiple metrics (speed, latency, throughput).  
- The framework is generalizable to various workloads and test cases, making it a promising approach for future OS optimization.<|end_of_box|>

---

## Presentation 176

**Source**: `IMG20251206112033.jpg`

<|begin_of_box|>### 1. Title  
*An Expert in Residence: LLM Agents for Always-On OS Tuning*  


### 2. Authors  
- **Georgios Liargkovas** (Columbia University, g.liargkovas@columbia.edu)  
- **Vahab Jabrayilov** (Columbia University)  
- **Hubertus Franke** (IBM DAP Lab)  
- **Kostis Kaffes** (Columbia University, kkaffes@cs.columbia.edu)  


### 3. Main Contribution  
The work addresses the challenges of **always-on OS tuning** (e.g., Linux’s >1,000 tunable knobs, manual tuning’s lack of scalability, and complex knob interactions). It proposes using **LLM agents** to act as "system experts" for tuning, overcoming limitations of classic ML (e.g., BO/RL) such as brittle rewards, no knob semantics, and risky exploration.  


### 4. Methods  
- **LLM Agent Design**: Agents combine a **high-level goal** (e.g., "reduce latency") with **specific context** (app metrics, system state, manpages/docs).  
- **Interaction with OS**: Agents use **Model Context Protocol (MCP)** tools to:  
  - Set system knobs (e.g., CPU scheduling policies).  
  - Overwrite system policies.  
  - Run monitoring tools on workloads.  
- **Lightweight Agents**: Use affordable LLMs (e.g., Gemini 2.5 Pro, Flash, Flash-Lite) with low input/output sizes to reduce cost.  


### 5. Results  
- **Latency Reduction**: LLM agents outperform traditional methods (fixed, LLM, Bayesian, QLearning, DQN) in reducing app P99 latency (e.g., -19.2% for TPC-C, -28.0% for sysbench CPU, -36.9% for sysbench OLTP-RW vs. default).  
- **Faster Convergence**: LLM agents converge faster than Bayesian optimization and human experts (e.g., reaching lower "min granularity" in fewer tuning cycles).  
- **Affordability**: Lightweight LLM agents (e.g., Gemini 2.5 Flash-Lite) have low total cost ($0.32) and cost per iteration ($0.0016), making them practical for real-world use.  


### 6. Figures/Charts  
- **Opportunity Section**: Bar charts showing latency reduction (e.g., -19.2% for TPC-C) when using tuning vs. default.  
- **Evaluation Section**:  
  - **Violin Plots**: Compare app P99 latency (ms) across methods (default, fixed, LLM, Bayesian, QLearning, DQN). LLM agents show lower latency distributions.  
  - **Line Plot**: Shows "min granularity" (ms) over tuning cycles (0–200) for LLM, Bayesian, and human expert methods. LLM agents converge faster.  
  - **Cost Table**: Details model input/output sizes, total cost, and cost per iteration for lightweight agents (e.g., Gemini 2.5 Flash-Lite: $0.32 total cost, $0.0016/iter).  


### 7. Conclusions  
- **LLM Agents as System Experts**: LLM agents effectively address OS tuning challenges by leveraging built-in knowledge, complex semantics understanding, and multi-modal signal processing.  
- **Outperformance of Traditional Methods**: LLM agents outperform fixed configurations, Bayesian optimization, and RL methods in latency reduction and convergence speed.  
- **Affordability and Practicality**: Lightweight LLM agents (e.g., Gemini 2.5 Flash-Lite) are cost-effective and scalable for real-world OS tuning.  
- **Future Work**: Focus on improving safety/auditability via MCP, addressing challenges like scoped writes and cooldowns, and expanding to more complex workloads.<|end_of_box|>

---

## Presentation 177

**Source**: `IMG20251206112107.jpg`

<|begin_of_box|>### 1. Title  
VeriMaAS: Automated Verilog Code Generation with Multi-Agent Reasoning  


### 2. Authors  
- Janani Ramamoorthy, Amulya Bhattaram, Ranit Gupta, Dimitrios Stamoulis, Diana Marculescu  
- Affiliation: The University of Texas at Austin  


### 3. Main Contribution  
Addresses the inefficiency of Verilog code generation using Large Language Models (LLMs), which relies on fine-tuning (high GPU memory, large token budgets, manual iteration). VeriMaAS is a framework that leverages **Multi-Agent Architecture Search (MaAS)** to dynamically construct agentic workflows for RTL (Register-Transfer Level) design tasks and optimize **PPA metrics** (power, performance, area).  


### 4. Methods  
- **Multi-Agent Architecture Search (MaAS)**: Dynamically constructs agentic workflows by selecting and composing operators.  
- **Agentic Operators**: A set of operators (Zero-shot I/O, Chain-of-Thought (CoT), ReAct, Self-Refine, Debate) used to form workflows.  
- **PPA Optimization**: Targets power, performance, and area metrics for RTL designs.  


### 5. Results  
- **Accuracy (Pass@10)**: On the VeriThoughts dataset, VeriMaAS boosted pass@10 by:  
  - GPT-40-mini: +2.23%  
  - Qwen2.5-7B: +2.31% (outperforms 14B models)  
  - Qwen3-1.7B: +9.05% (leads across models)  
- **PPA Improvements**:  
  - Area: Improved (by VerilogEval).  
  - Delay: Improved (by VeriThoughts).  
- **Performance-Cost Tradeoff**: VeriMaAS outperforms fine-tuned Verilog code generation methods.  


### 6. Figures/Charts  
- **Methodology Diagram**: Illustrates agentic workflows for tasks (e.g., 4-input AND gate, 4-bit binary adder, PWM signal generator). Components include VosysHD (a tool), controllers, and agentic operators (I/O, CoT, SelfRefine, ReAct).  
- **Results: Accuracy Chart**: Bar graph (Pass@10 Comparison Across Models – VeriThoughts) showing performance of models (e.g., GPT-40-mini, Qwen3-1.7B) with different colors representing metrics.  
- **PPA Improvement Charts**: Bar graphs showing area (VerilogEval) and delay (VeriThoughts) improvements.  


### 7. Conclusions  
- VeriMaAS effectively addresses the inefficiency of Verilog code generation by using multi-agent reasoning to dynamically construct workflows.  
- The framework optimizes PPA metrics (power, performance, area) for RTL designs, outperforming fine-tuned methods in performance-cost tradeoff.  
- Across different model types (closed-source and open-source), VeriMaAS demonstrates significant improvements in accuracy (pass@10) and PPA metrics.<|end_of_box|>

---

## Presentation 178

**Source**: `IMG20251206112115.jpg`

<|begin_of_box|>### 1. Title  
LLM-Box: An Agentic Framework for Guided Black-Box Optimization in Mapping LLMs onto Specialized Hardware Accelerators  


### 2. Authors & Affiliations  
- Sujay Pandit (Purdue University)  
- Akanksha Jain (Google)  
- Rami Cohen (Google DeepMind)  
- Zhijie Deng (Google)  
- Sagar Karandikar (Google DeepMind, UC Berkeley)  
- Sagl Perel (Google)  
- Anand Raghunathan (Purdue University)  
- Parthasarathy Ranganathan (Google)  


### 3. Main Contribution  
LLM-Box addresses the challenge of mapping large language model (LLM) inference onto specialized hardware accelerators. The design space for this mapping is vast, irregular, and combinatorial (e.g., number of chips, parallelism strategies). LLM-Box is an **agentic framework** that couples an LLM agent (Gemini-2.5-pro) with a state-of-the-art black-box optimizer (Vizier) to efficiently explore this design space. The goal is to reduce the number of expensive performance evaluations (simulations) needed to find high-quality, feasible mappings.  


### 4. Methods  
LLM-Box uses a **two-stage workflow** to balance exploration (finding new regions) and exploitation (refining known regions):  

#### Stage 0: Design-Space Specification  
The user defines the **design space** (e.g., parallelism strategies: data, tensor, pipeline, sequence; cluster configuration: chip count, interconnect; execution strategy: collective ops, KV-cache sharding) and **system constraints** (e.g., memory, bandwidth limits).  

#### Stage 1: LLM-Guided Warm Start  
The LLM agent uses **retrieval-augmented generation (RAG)** to access past studies (e.g., optimal mappings from related models/hardware). The agent:  
1. Proposes a **diverse set of feasible, high-quality mappings** (filtering out infeasible trials early).  
2. Refines its proposals using **simulation feedback** (performance metrics, feasibility flags) to improve constraint handling and coverage of promising regions.  

#### Stage 2: BBO-Only Refinement  
Vizier (the black-box optimizer) continues from the **LLM-generated warm start set**. It explores the neighborhood of these candidates using simulator feedback, moving toward a better **Pareto frontier** (a set of non-dominated solutions balancing latency and throughput).  


### 5. Results  
LLM-Box demonstrates significant improvements in **sample efficiency**, **transfer learning**, and **robustness** compared to baseline methods (e.g., Vizier alone, exhaustive search):  

#### Sample Efficiency  
- LLM-Box reaches **near-optimal Pareto hypervolume** (a measure of solution quality) with **20× fewer simulations** than a strong Vizier baseline (100 trials vs. 2000 trials for Vizier).  
- It reduces simulations by **40–150×** compared to exhaustive search (which evaluates all possible mappings).  

#### Transfer Learning  
- The LLM agent **reuses prior studies** (from one hardware system to another) to provide strong warm starts. This reduces exploration costs by leveraging historical knowledge.  

#### RAG Impact  
- LLM-Box with RAG achieves **13–25% higher hypervolume** and reduces infeasible trials at fixed evaluation budgets. This shows that grounding the LLM in concrete historical data is crucial for robust, generalizable guidance across models and hardware.  

#### Agent Guidance Strategy  
- A **balanced fraction of LLM-guided trials** (e.g., 50–70%) optimizes the exploration-exploitation tradeoff. At 0% (BBO-only), the optimizer wastes early trials exploring infeasible regions. At 100% (Agent-only), over-reliance on the agent’s priors stifles exploration and misses promising configurations outside its initial beliefs.  


### 6. Figures/Charts  
Key visualizations illustrate the problem, method, and results:  

#### 1. Bar Chart: Number of LLM Execution Strategies  
- Shows the **combinatorial growth** of valid accelerator mappings with the number of chips (e.g., 1 chip → ~5k strategies; 1024 chips → ~400k strategies). This highlights the "vast and highly irregular design space" mentioned in the motivation.  

#### 2. Box Plot: Throughput vs. Number of Accelerator Chips  
- Highlights that **throughput varies by more than an order of magnitude** across mappings at a fixed chip count (e.g., 1 chip → throughput ~10^1; 1024 chips → throughput ~10^2). This shows that "naive scaling does not guarantee good performance."  

#### 3. Bar Chart: Infeasibility Percentage  
- Shows that **20–75% of candidate mappings violate memory or bandwidth limits** for modern LLMs (e.g., Llama3 32B, Llama4 70B) on specialized accelerator pods (T1–T4). This motivates the need for a guided exploration method to filter out infeasible trials early.  

#### 4. Bar Chart: Normalized HPY % (Sample Efficiency)  
- Compares LLM-Box (100 trials) with Vizier (100 and 2000 trials) across different LLMs (e.g., Llama3 32B, Llama4 70B, Gemma 2B, DeepSeek-V3 671B, Qwen3 32B).  
- LLM-Box achieves **near-optimal Pareto hypervolume** (normalized to 100%) with far fewer trials than Vizier. For example, for Llama3 32B, LLM-Box (100 trials) achieves ~95% normalized HPY, while Vizier (100 trials) achieves ~80% and Vizier (2000 trials) achieves ~95%.  

#### 5. Bar Chart: Infeasibility % (RAG Impact)  
- Shows that LLM-Box with RAG reduces infeasible trials compared to without RAG, across different LLMs. For example, for Llama3 32B, LLM-Box with RAG has ~15% infeasible trials, while without RAG it has ~25%.  

#### 6. Bar Chart: Relative HPV Difference (Agent Guidance Strategy)  
- Shows the impact of varying the fraction of LLM-guided trials. A balanced fraction (e.g., 50–70%) achieves the lowest relative HPV difference (i.e., closest to the optimal Pareto frontier). At 0% (BBO-only), the relative HPV difference is high (~20–30%), indicating poor solution quality. At 100% (Agent-only), the relative HPV difference is also high (~15–25%), indicating over-reliance on priors and missed promising configurations.  


### 7. Conclusions  
LLM-Box is a novel agentic framework that addresses the challenge of mapping LLMs onto specialized hardware accelerators. Key takeaways include:  

- **Sample Efficiency**: LLM-Box significantly reduces the number of simulations needed to find high-quality mappings, outperforming strong baselines like Vizier.  
- **Transfer Learning**: The LLM agent’s ability to reuse prior studies enables efficient transfer of knowledge across different hardware systems and LLM models.  
- **RAG Impact**: Grounding the LLM in concrete historical data (via RAG) is crucial for robust, generalizable guidance across models and hardware.  
- **Agent Guidance Strategy**: A balanced fraction of LLM-guided trials (avoiding over-reliance on priors or under-utilization of the agent) optimizes the exploration-exploitation tradeoff.  

LLM-Box’s ability to efficiently explore the vast, irregular design space of LLM hardware mappings makes it a promising approach for accelerating the design of LLM systems on specialized hardware.<|end_of_box|>

---

## Presentation 179

**Source**: `IMG20251206112128.jpg`

<|begin_of_box|>### 1. Title  
**vLLM Semantic Router**  


### 2. Authors  
- Chen Wang (IBM)  
- Xunzhuo Liu (Tencent)  
- Yuhan Liu (University of Chicago)  
- Yue Zhu (IBM)  
- Xiangxi Mo (University of California, Berkeley)  
- Junchen Jiang (University of Chicago)  
- Huamin Chen (Red Hat)  


### 3. Main Contribution  
Addresses the **trade-off between accuracy and efficiency in LLMs**. The solution is a **semantic router** that selectively routes queries to:  
- A **fast, efficient model** (for simple/factual queries).  
- A **high-cost reasoning engine** (for complex/reasoning-intensive queries).  

This avoids the inefficiency of static execution (using high-cost reasoning for all queries) and balances accuracy with efficiency.  


### 4. Methods  
- **Embedding-Based Intent Classification**: Replaces rigid keyword matching to determine query complexity in real-time.  
- **Integration with vLLM and Cloud-Native Frameworks**: Uses Envoy’s external processing (ext_proc) filter to route queries.  
- **Selective Reasoning**: Classifies queries into "simple" (factual) or "complex" (reasoning-intensive) and routes them to the appropriate inference path (lightweight for simple, reasoning-enabled for complex).  


### 5. Results  
- **Accuracy Improvement**: 10.24 percentage point increase in MMLU-Pro accuracy (statistically significant, *p* < 0.01).  
- **Efficiency Gains**:  
  - 48.5% fewer tokens.  
  - 47.1% lower latency.  
- **Domain-Specific Performance**:  
  - Strong in **knowledge-intensive domains** (e.g., business, economics) with accuracy improvements exceeding 20 percentage points.  
  - More challenging in **technical areas** (e.g., engineering, computer science).  


### 6. Figures/Charts  
- **Figure 1**: Motivation for Semantic Router. Compares "Static Execution" (inefficient, high-cost reasoning for all queries) with "Selective Reasoning via Semantic Router" (intelligent routing to balance accuracy and efficiency).  
- **Figure 2**: vLLM Semantic Router System Architecture. Shows components (e.g., Candle Framework, Rust Core for Classification, EnvoyProxy) and datasets (MMLU-Pro, Jailbreak, Microsoft Presidio).  
- **Figure 3**: Per-Category Accuracy. Compares accuracy across 14 MMLU-Pro domains for different vLLM modes and the semantic router (red diamond). The router shows competitive or better accuracy across most domains.  


### 7. Conclusions  
The **vLLM Semantic Router** dynamically selects between reasoning and non-reasoning paths, delivering:  
- **10+ point accuracy boost** on MMLU-Pro.  
- **~50% reduction** in tokens and latency.  

It proves semantic routing is an **efficient, practical solution** for real-world LLM inference, especially in knowledge-intensive domains.<|end_of_box|>

---

## Presentation 180

**Source**: `IMG20251206112218.jpg`

<|begin_of_box|>### 1. Title  
*An Early Exploration of Deep-Learning-Driven Prefetching for Far Memory*  


### 2. Authors  
Yutong Huang, Zhiyuan Guo, Yiying Zhang  
Affiliations: UCSD CSE (University of California, San Diego, Computer Science and Engineering) and WukLab.  


### 3. Main Contribution  
Explores deep-learning-driven prefetching to address challenges of **far memory** (interconnect-attached, independent hardware). Far memory offers benefits (large cheap memory, high elasticity) but faces challenges (10x-20x latency vs. near memory, low bandwidth, distributed hardware management).  


### 4. Methods  
Key approaches:  
- **Address Sequence Transformation**: Predicts *pointer transitions* (not page numbers) to reduce search space and improve robustness to data structure/layout changes.  
- **Prefetch Threading Model**: Integrates a small deep learning model inline with application CPU cores. Utilizes on-demand paging I/O time for prediction, prefetching, and cache replacement.  
- **Model Training**: Trained on memory traces (small traces) to predict future memory accesses.  


### 5. Results  
Preliminary findings:  
- **System Implementation**: Full system integrated into the Linux kernel, with machines connected via 100Gbps RDMA (Remote Direct Memory Access) for interconnect.  
- **Performance Metrics**: Two line charts show *end-to-end performance improvement* vs. *local memory ratio* (percentage of 7.4GB local memory). Performance improves as local memory ratio increases, with models (e.g., XGBoost, Memix, Hermit, Fastswap) outperforming existing far memory systems.  


### 6. Figures/Charts  
Key visualizations:  
- **Far Memory Architecture Diagram**: Illustrates near memory (CPU with DDR5, GPU with HBM) connected via interconnect (e.g., RDMA, CXL) to far memory (DDR4/DDR3, NVM, SSD).  
- **Address Sequence Transformation Flowchart**: Steps include: (1) Get access history sequence; (2) Translate to edge number; (3) Model inference (neural net); (4) Find corresponding future map; (5) Read pointer based on predictions; (6) Prefetch page.  
- **Prefetch Threading Model Diagram**: Shows interaction between Local Memory (model weight, application memory page, future map), CPU (application pagefault, record fault addr seq, model prediction, prefetch, resume execution), and Far Memory (full application memory).  
- **Performance Charts**: Two line charts (XGBoost and Page Rate) plot *normalized performance* vs. *local memory ratio*. Lines represent different models (e.g., Memix, Hermit, Fastswap), showing performance improvement as local memory ratio increases.  


### 7. Conclusions  
Key takeaways:  
- Deep-learning-driven prefetching is a promising solution to far memory’s latency and bandwidth challenges.  
- The address sequence transformation method (predicting pointer transitions) effectively reduces prediction complexity and improves robustness.  
- The prefetch threading model enables efficient integration of a small deep learning model with application CPU cores, leveraging on-demand paging I/O time.  
- Preliminary results confirm performance improvements over existing far memory systems, with the model trained on memory traces and the system implemented in Linux kernel with 100Gbps RDMA interconnect.<|end_of_box|>

---

## Presentation 181

**Source**: `IMG20251206142049.jpg`

<|begin_of_box|>### 1. Title  
DevBench: Realistic and Diagnostic Evaluation of Code Generation Models  


### 2. Authors & Affiliations  
- **Pareesa Ameneh Golnari** (Microsoft)  
- **Adarsh Kumarappan** (California Institute of Technology)  
- **Wen Wen** (Microsoft)  
- **Xiaoyu Liu** (Microsoft)  
- **Gabriel Ryan** (Microsoft)  
- **Yuting Sun** (Microsoft)  
- **Shengyu Fu** (Microsoft)  
- **Elsie Nallipogu** (Microsoft)  


### 3. Main Contribution  
DevBench is a **telemetry-driven, synthetic benchmark** for evaluating code generation models. It addresses the need for **realistic, diagnostic evaluation beyond toy problems** by:  
- Covering 6 programming languages (Python, JavaScript, TypeScript, Java, C++, C#) and 6 completion scenarios (API Usage, Code Purpose, Code2NL/NL2Code, Low Context, Pattern Matching, Syntax Completion).  
- Using anonymized developer telemetry to ground scenarios in real-world usage, while avoiding training contamination.  


### 4. Methods  
DevBench’s framework and evaluation pipeline include:  
- **Benchmark Design**:  
  - Grounded in anonymized developer telemetry (prefix/suffix, accepts/rejects).  
  - Synthetic generation with human validation for privacy and realism.  
  - Covers prefix-only and fill-in-the-middle completions with assertions.  
- **Languages & Scenarios**: 6 languages and 6 scenarios (e.g., API Usage, Pattern Matching).  
- **Pipeline & Dataset**:  
  - Telemetry-derived scenarios → GPT-4o synthetic generation → auto syntax checks → human validation.  
  - Dataset: 1,800 instances, avg 61.8 lines of code (LOC), cyclomatic complexity 4.9.  
- **Evaluation Methods**: Combine 4 complementary signals:  
  1. **Functional Correctness**: Pass@1 via assertions (fully executable in Python).  
  2. **Similarity**: Line-0 Exact Match & Average Cosine similarity.  
  3. **LLM-Judge**: Relevance & helpfulness (0-10), calibrated to telemetry.  
  4. **Aggregation**: By language and scenario for diagnostic slices.  


### 5. Results  
Key findings from evaluating 11 SOTA code generation models:  
- **Functional Correctness (Pass@1, Python)**:  
  - Top performers: Claude 3.7 Sonnet (76.3%), Claude 3.5 Sonnet (75.3%), DeepSeek-V3 (73.8%).  
  - Task variation: Pattern Matching varies most; Low Context is easiest.  
- **Similarity Metrics**:  
  - TypeScript is the hardest language.  
  - Claude shows the lowest variance in similarity scores.  
  - DeepSeek-V3 excels at pattern adherence but can miss semantics.  
- **LLM-Judge (Usefulness & Relevance)**:  
  - Claude 3.5 Sonnet ranks highest.  
  - Compact reasoning models (e.g., DeepSeek-R1) rival larger models.  
  - Confidence intervals widen for small models.  


### 6. Figures/Charts  
- **Similarity Metrics**: Two bar charts showing **Line-0 exact match** and **average cosine similarity** by task (all languages). TypeScript is labeled as the hardest language.  
- **LLM-Judge (Usefulness & Relevance)**: A bar chart with error bars showing **average scores (0-10)** for various models. Claude 3.5 Sonnet has the highest score, and confidence intervals are wider for smaller models.  


### 7. Conclusions  
- **Benchmark Value**: DevBench provides a realistic and diagnostic benchmark for code generation models, addressing the gap in evaluation beyond toy problems.  
- **Model Insights**: Performance varies significantly across models, tasks, and languages. Claude 3.5 Sonnet leads in functional correctness and usefulness, while DeepSeek-V3 excels in pattern adherence but struggles with semantics.  
- **Practical Uses**: DevBench supports model selection by language/scenario, fine-tuning targets (e.g., improve Code2NL/NL2Code, pattern semantics), and releasing prompts + infrastructure for community-generated refreshes.  
- **Future Directions**:  
  - Containerized execution for all 6 languages.  
  - Add multi-file and refactoring scenarios.  
  - Multi-model synthetic generation to diversify style.<|end_of_box|>

---

## Presentation 182

**Source**: `IMG20251206142159.jpg`

<|begin_of_box|>### 1. Title  
Agentic Property-Based Testing: Finding Bugs Across the Python Ecosystem  


### 2. Authors  
- Muhammad Maaz (1,2)  
- Liam DeVoe (3)  
- Zac Hatfield-Dodds (1)  
- Nicholas Carlini (1)  
**Affiliations**: (1) MATS, (2) Anthropic, (3) Northeastern University  


### 3. Main Contribution  
The work presents an **agentic property-based testing framework** to uncover unanticipated edge cases (bugs) in the Python ecosystem. The agent leverages LLMs’ understanding of codebases to infer properties, generate tests, and report bugs.  


### 4. Methods  
The framework follows a **pipeline of 5 steps**:  
1. **Analyze and understand the target**: Read code, documentation, etc.  
2. **Propose properties**: Define what should be true of the code (e.g., “`numpy.random.wald` should return non-negative values”).  
3. **Write tests**: Translate properties into Hypothesis (a property-based testing library) tests.  
4. **Execute and triage tests**: Check if tests fail as expected (or pass as expected) to validate the property.  
5. **Report bugs**: If a test is justifiably failing, generate a bug report.  

The agent was built to automate these steps, run on 100 popular Python packages, and use a **ranking rubric** to triage bug reports. Expert programmers reviewed the reports.  


### 5. Results  
- **Bug discovery**: Hundreds of high-severity bugs were found (details via QR code).  
- **Rubric effectiveness**: 86% of reported bugs were valid.  
- **Bug resolution**: Several bugs were reported and fixed.  


### 6. Figures/Charts  
- **Pipeline flowchart**: Visualizes the 5-step method (Analyze → Propose → Write → Execute/Triage → Report).  
- **QR code**: Links to a list of all bugs found by the agent (labeled: “See all the bugs our agent found!”).  


### 7. Conclusions  
- An **agentic property-based testing approach** effectively finds high-severity bugs across the Python ecosystem.  
- The **ranking rubric** is highly effective for triaging bug reports (86% valid bugs).  
- Several bugs were successfully reported and fixed, demonstrating the practical impact of the framework.<|end_of_box|>

---

## Presentation 183

**Source**: `IMG20251206142245.jpg`

<|begin_of_box|>### 1. Title  
Increasing LLM Coding Capabilities through Diverse Synthetic Coding Tasks  


### 2. Authors  
Amal Abed¹, Ivan Lukic¹, Jörg K.H. Franke¹,²,³,⁴, Frank Hutter¹,²,⁵  
¹University of Freiburg, Germany; ²ELLIS Institute Tübingen; ³Open-Sci Collective; ⁴LAION; ⁵Prior Labs  


### 3. Main Contribution  
A scalable pipeline to generate **reasoning-augmented synthetic coding data** that improves LLM coding capabilities without brute-force scaling (e.g., increasing model size).  


### 4. Methods  
The pipeline combines:  
- **Task Collection**: Curated problems (e.g., LeetCode) + web-mined tasks.  
- **LLM Structuring**: Converts tasks into instruction-reasoning-code-test quadruples.  
- **Genetic-Instruct Expansion**: Uses mutation/crossover to generate diverse tasks, validated via execution (Appraiser Test) and reasoning alignment (Judge-LLM).  
- **Deduplication**: Filters redundant tasks.  


### 5. Results  
- **Performance Gains**: Fine-tuning small models (Phi-2, CodeGemma-2B) with synthetic data improved HumanEval scores by **+10–15 pts**, matching larger models.  
- **Benchmark Improvements**:  
  - HumanEval: 45.7% → 56.1%  
  - MBPP: 62.7% → 65.6%  
- **Scalability**: Gains scaled with dataset size (e.g., 5k → 25k synthetic samples).  
- **Generalization**: Synthetic data improved diverse model types (e.g., CodeGemma-2B: HumanEval 23.2% → 37.8%).  


### 6. Figures/Charts  
- **Diversity vs. Homogeneity**: Bar chart comparing "Homogeneous 5k" (single-domain) vs. "Diverse 5k" (multi-domain) on HumanEval, HumanEval+, MBPP, MBPP+. Diverse data outperformed homogeneous data (e.g., HumanEval: 50.0% vs. 56.7%).  
- **Comparison with Other Datasets**: Bar chart comparing the dataset with EpiCoder-func-380k and OSS-Instruct-50k. The dataset had higher pass rates on HumanEval and MBPP, with bigger gains on reasoning-heavy tasks.  
- **Table 1 (Pass Rates)**: Table showing pass rates (%) on HumanEval and MBPP for Phi-1-2 2.7B, with base test and extra test results. Fine-tuning on synthetic data improved scores (e.g., HumanEval base test: 45.7% → 56.1%).  


### 7. Conclusions  
- **Reasoning-Driven Data**: Synthetic data with reasoning augmentation can replace brute-force scaling for code LLMs.  
- **Diversity Matters**: Diverse synthetic data yields stronger reasoning alignment and better performance on benchmarks.  
- **Scalability & Efficiency**: The pipeline is scalable, efficient, and generalizes across architectures without losing general reasoning capabilities.  
- **Cost-Effective Specialization**: Fine-tuning with synthetic data enables smaller models to match or outperform larger models, offering a cost-effective alternative to scaling model size.<|end_of_box|>

---

## Presentation 184

**Source**: `IMG20251206142434.jpg`

<|begin_of_box|>### 1. Title  
LLM-JEPA: Large Language Models Meet Joint Embedding Predictive Architectures  


### 2. Authors  
- Hai Huang (Atlassian)  
- Yann LeCun (NYU)  
- Randall Balestriero (Brown)  


### 3. Main Contribution  
Extends Joint Embedding Predictive Architectures (JEPA) to improve Large Language Model (LLM) training by combining LLM generative capabilities with JEPA abstraction capabilities.  


### 4. Methods  
- **LLM-JEPA Objective**: Combines LLM generative loss (\(\mathcal{L}_{\text{LLM}}}\)) with JEPA abstraction loss (\(\lambda \times d(\text{Pred}(\text{Enc}(\text{Text}))}), \text{Enc}(\text{Code}))\)):  
  \[
  \mathcal{L}_{\text{LLM-JEPA}}} = \sum_{t=2}^T \mathcal{L}_{\text{LLM}}}(\text{Text}_{t-1}, \text{Text}_t) + \lambda \times d(\text{Pred}(\text{Enc}(\text{Text}))}), \text{Enc}(\text{Code})) \]
- **Encoder/Predictor**: Reuse LLM hidden states (encoder) and append [PRED] tokens (predictor) to leverage existing LLM components.  
- **Efficiency**: Use additive attention masks to pack extra forward passes (for encoder/predictor) into one pass; random JEPA-loss dropout (up to 87.5%) to reduce overfitting.  
- **Extensions**: Works with LoRA, pre-training via paraphrase (11M tokens), and tasks without explicit two-view structure (e.g., GSM8K, NQ-Open, HellaSwag).  


### 5. Results  
- **Structured Representation Space**: Scatter plots show LLM-JEPA produces more structured, separated clusters (text/code) compared to baselines.  
- **Better Performance**: Bar charts show LLM-JEPA (green) outperforms baselines (blue) across tasks (e.g., SYNTH, TURK, GSM8K).  
- **Resist Overfitting**: Line charts show LLM-JEPA maintains higher accuracy over epochs compared to baselines.  
- **Ablation Studies**: Tables confirm JEPA-loss design (e.g., InfoNCE loss) and hyperparameters (λ, γ) are critical for performance.  


### 6. Figures/Charts  
- **Scatter Plots**: Four plots (labeled (a)-(d)) show representation spaces. LLM-JEPA (plots (c)-(d)) has more structured clusters than baselines (plots (a)-(b)).  
- **Bar Charts**: Three charts compare LLM-JEPA (green) vs. baselines (blue) across tasks (e.g., SYNTH, TURK, GSM8K). LLM-JEPA consistently has higher accuracy.  
- **Line Charts**: Two charts show accuracy over epochs. One compares LLM-JEPA (green) vs. baselines (blue) for SYNTH/TURK. The other shows ablation results for λ/γ, with LLM-JEPA outperforming baselines.  
- **Tables**: Two tables show ablation results. One compares JEPA-loss designs (e.g., MSE, InfoNCE) with accuracy. The other shows ablation on λ/γ, with accuracy metrics for different configurations.  


### 7. Conclusions  
- LLM-JEPA successfully extends JEPA to improve LLM training by combining LLM generative capabilities with JEPA abstraction capabilities.  
- LLM-JEPA produces structured representation spaces, achieves better performance across multiple tasks, and resists overfitting.  
- The method is efficient (via additive attention masks and dropout) and flexible (works with LoRA, pre-training, and tasks without explicit two-view structure).  
- Ablation studies confirm the importance of JEPA-loss design and hyperparameters (λ, γ) in achieving superior performance.<|end_of_box|>

---

## Presentation 185

**Source**: `IMG20251206142704.jpg`

<|begin_of_box|>### 1. Title  
Routing for Code Models: Cost-Performance Trade-off and Preference Data Collection  


### 2. Authors  
Authors are not clearly extracted from the OCR text. Affiliations (e.g., "ecls Inc") are partially visible but ambiguous.  


### 3. Main Contribution  
The presentation introduces a **routing system for code models** (e.g., Llama3 family, Qwen2.5) that balances **cost** (computational expense) and **performance** (task-specific metrics). The system uses preference scoring, a GRPO reward function, and analyzes routing distribution under varying cost weights.  


### 4. Methods  
Key approaches include:  
- **Preference Scoring**: Formula \( RS = \lambda_1 \cdot ES + \lambda_2 \cdot CS^{-1} \), where \( \lambda_1 = 1 \), \( \lambda_2 \in \{0.0, 0.5, 0.25\} \), and \( CS^{-1} \) normalizes cost.  
- **Routers**: Base models (e.g., Qwen2.5 0.5B/1.5B) include encoder-style LMs (with regression heads) and causal LLMs (trained with SFT & GRPO).  
- **Baselines**: Oracle (optimal), Random, and RoRF (https://github.com/Not-Diamond/RoRF).  
- **GRPO Reward Function**: Algorithm 1 details reward calculation based on model outputs and ground-truth answers (e.g., matching regex patterns, assigning rewards based on prediction accuracy).  
- **Cost-Performance Trade-off**: Scatter plots analyze cost (as % of the strongest model) vs. performance (e.g., Pass@1, Accuracy, CodeBLEU) for routing methods (cls0, cls0.25, grpoo, grpoo.25, random, rorf).  
- **Effect of Cost Weight on Routing Distribution**: Bar charts analyze how increasing cost weight affects routing choices (e.g., model selection) for LLM Classifier and LLM-GRPO with Qwen2.5-0.5B/1.5B.  


### 5. Results  
Key findings include:  
- **Cost-Performance Trade-off**: Routing methods (e.g., grpoo, cls0) outperform baselines (random, rorf) by balancing cost and performance. For example, in "Run Bug Run," grpoo.25 achieves higher Pass@1 than random at similar cost.  
- **Effect of Cost Weight**: Increased cost weight reduces selection of expensive models (e.g., larger Qwen2.5 models) in favor of cheaper ones, while maintaining diverse routing choices.  
- **Learned Routing**: Routing enables individual models to exceed their expected performance levels, as seen in diverse routing distributions and improved metrics.  


### 6. Figures/Charts  
Important visualizations:  
- **Preference Data Collection**: Bar charts (a-d) show performance of models (e.g., Rbugr, APPS, Refl, Trans, Docstr, DocTrans, Defect, SVEN) on 8 code datasets (Run Bug Run, Code Refinement, Docstring Generation, Defect Detection).  
- **Cost-Performance Trade-off**: Scatter plots (e.g., Run Bug Run, Code Refinement, Code Translation) plot cost (x-axis) vs. performance (y-axis) for routing methods (cls0, cls0.25, grpoo, grpoo.25, random, rorf).  
- **Effect of Cost Weight on Routing Distribution**: Bar charts (a-d) show the percentage of routing choices (e.g., model selection) for LLM Classifier and LLM-GRPO with Qwen2.5-0.5B/1.5B, under different cost weights.  


### 7. Conclusions  
Key takeaways:  
- Routing systems (e.g., GRPO-based) effectively balance cost and performance for code models, outperforming baselines like random and RoRF.  
- Cost weight is a critical parameter that influences routing distribution, allowing users to prioritize cost efficiency or performance as needed.  
- Learned routing produces diverse model selections, enabling individual models to exceed their expected performance levels—beneficial for real-world code tasks where cost-performance trade-offs are crucial.<|end_of_box|>

---

## Presentation 186

**Source**: `IMG20251206143038.jpg`

<|begin_of_box|>### 1. Title  
"Win a ticket to the 2025 NeurIPS x UBIQUANT event" (focus on the lottery mechanism).  


### 2. Authors  
Missing (slide does not list authors; only the "UBIQUANT" logo is present).  


### 3. Main Contribution  
Presents a **three-tier lottery mechanism** for the 2025 NeurIPS x UBIQUANT event. The mechanism defines rules for sequential random draws (with colored balls) across three tiers, leading to basic, advanced, or grand prizes.  


### 4. Methods  
The lottery uses **sequential random sampling** from tier-specific boxes:  
- **Tier 1**: 8 balls (5 red, 3 white). Red = advance to Tier 2; White = elimination (no prize).  
- **Tier 2**: 6 balls (3 red, 2 blue, 1 black). Red = advance to Tier 3; Blue = basic prize (lottery ends); Black = elimination.  
- **Tier 3**: 4 balls (2 red, 2 white). Red = grand prize; White = advanced prize.  


### 5. Results  
The slide poses a **conditional probability question**:  
*"Given that a participant finally won the grand prize, calculate the probability that they drew a red ball in Tier 1 and a red ball in Tier 2 (result retained to three decimal places)."*  

The slide does **not** provide the numerical result (it prompts users to "Submit your answer" via a QR code).  


### 6. Figures/Charts  
- A **cartoon mascot** (a character in a blue suit with "SURE" on the chest) to represent the lottery.  
- A **QR code** for users to submit their answers to the probability question.  


### 7. Conclusions  
The slide concludes with a **conditional probability problem** tied to the lottery mechanism. The problem asks for the probability of specific draws (red in Tier 1 and Tier 2) given that a participant won the grand prize. The slide does not provide a numerical answer, instead prompting users to submit their solution.<|end_of_box|>

---

## Presentation 187

**Source**: `IMG20251206144630.jpg`

<|begin_of_box|>### 1. Title  
The slide is part of a presentation focused on **evaluating agent-based systems for software engineering**, with a specific focus on "Negative Examples" in the context of SWEBench.  


### 2. Authors  
Author names and affiliations are **not provided** in the OCR text or slide content.  


### 3. Main Contribution  
The slide presents a **negative example** in the evaluation of SWEBench (a benchmark for software engineering tasks) using a workflow-style pipeline. The key issue highlighted is that the evaluation may reflect *instruction following* rather than genuine *coding capabilities*.  


### 4. Methods  
The evaluation uses a **workflow-style pipeline** to assess SWEBench. Two models are compared:  
- `grok-4-fast`  
- `grok-code-fast`  


### 5. Results  
The primary observation is that **`grok-4-fast` outperforms `grok-code-fast`** in this evaluation. However, the slide argues this result is misleading: it reflects the model’s ability to follow instructions (e.g., in the workflow pipeline) rather than its actual coding skills.  


### 6. Figures/Charts  
The slide contains **no figures or charts**—it is a text-based slide with bullet points summarizing the negative example.  


### 7. Conclusions  
The key takeaway is that **workflow-style pipeline evaluations of SWEBench may not accurately measure coding capabilities**. Instead, they risk capturing *instruction following*—a skill that does not reflect genuine software engineering or coding ability. This highlights a critical limitation in the evaluation methodology for agent-based systems in software engineering.<|end_of_box|>

---

## Presentation 188

**Source**: `IMG20251206152927.jpg`

<|begin_of_box|>### 1. Title  
**MOSAIC: MULTI-AGENT ORCHESTRATION FOR TASK-INTELLIGENT SCIENTIFIC CODING**  


### 2. Authors & Affiliations  
- **Siddeshwar Raghavan**  
  Elmore School of Electrical and Computer Engineering, Purdue University, West Lafayette, USA  
- **Tanwi Mallick**  
  Mathematics and Computer Science Division, Argonne National Laboratory, USA  

*Note: Work done at Argonne National Laboratory as a Givens Associate.*  


### 3. Main Contribution  
A **backbone-agnostic multi-agent framework (MOSAIC)** to address complex scientific coding challenges. Key innovations:  
- Integrates domain-specific examples to suppress cross-domain hallucinations.  
- Uses advanced contextual comprehension to handle lengthy problems and align solutions with task requirements.  


### 4. Methods  
MOSAIC is a **multi-agentic framework inspired by knowledge distillation** to generate scientific code using LLMs. It has a structured architecture with specialized agents:  

#### Key Components:  
- **Bucketing Agent**: Routes input problems to specific domain agents (e.g., Physics, Chemistry, Biology).  
- **Teacher Module**:  
  - *Self-Reflection Agent*: Learns to write pseudo-code from gold-set examples (ground truth).  
- **Student Module**:  
  - *Few Shot Prompting*: Learns from domain-specific examples.  
  - *Rationale Agent*: Plans solutions for input science prompts (e.g., "N-Body Gravitational Force").  
  - *Coding Agent*: Translates the plan into code.  
  - *Debugger Agent*: Iteratively fixes syntax errors to produce executable code.  


### 5. Results  
Two key visualizations summarize performance:  

#### 1. Science Problems Solved (LLM - GPT4o)  
A bar chart comparing the **percentage of problems solved** by different methods (Analogical, CoT, LATS, SciCode Baseline, MOSAIC (ours)).  

- **MOSAIC (ours)** outperforms all baselines:  
  - 39.9% of main problems solved (vs. 31.4% for SciCode Baseline).  
  - 31.4% of subproblems solved (vs. 23.0% for LATS).  

#### 2. MOSAIC with Different LLMs  
A scatter plot showing the **number of problems solved** by MOSAIC when using different LLMs (Baseline, GPT4o, Claude, Gemini).  

- **MOSAIC with GPT4o** solves the most problems (13/65, 20.0%), followed by Claude (12/65, 18.5%) and Gemini (11/65, 16.9%)).  
- The **baseline** (no MOSAIC) solves the fewest (7/65, 10.8%)).  


### 6. Figures/Charts  
- **Bar Chart (Science Problems Solved)**: Compares problem-solving rates across methods (Analogical, CoT, LATS, SciCode Baseline, MOSAIC).  
- **Scatter Plot (MOSAIC with Different LLMs)**: Shows problem-solving counts for MOSAIC paired with Baseline, GPT4o, Claude, and Gemini.  


### 7. Conclusions  
- **MOSAIC outperforms baselines** by decomposing complex scientific coding tasks into manageable steps (planning, coding, debugging).  
- **Future work** will focus on:  
  - Specialized fine-tuning of LlamaCode to enhance performance on complex scientific coding tasks.  
  - Integrating broader public resources (e.g., peer-reviewed papers, GitHub code) to strengthen domain expertise and reasoning of the agents.<|end_of_box|>

---

## Presentation 189

**Source**: `IMG20251206152939.jpg`

<|begin_of_box|>### 1. Title  
*In-Context Learning for Esoteric Programming Languages: Evaluating and Enhancing LLM Reasoning Without Fine-Tuning*  


### 2. Authors  
Saraswathy Amjith, Michael Wang, Arul Kolla, Jayson Lynch, Neil Thompson (MIT FutureTech)  


### 3. Main Contribution  
The work addresses the challenge of evaluating and enhancing Large Language Model (LLM) reasoning for **esoteric (obscure) programming languages**—languages with tiny training footprints (e.g., Minipy, 0815). The key contribution is:  
- Investigating LLMs’ ability to generate code in esoteric languages using **in-context learning** (no fine-tuning).  
- Proposing a **self-scaffolding in-context method** to improve LLM performance by leveraging verified examples.  


### 4. Methods  
#### Experimental Setup  
- **Esoteric Languages**: Evaluated on 4 languages with minimal training data:  
  - Minipy (Python-compatible shorthand),  
  - 0815 (hexadecimal, register-based),  
  - Pyth (Python-inspired golfing),  
  - Rhokell (functional, Haskell-like).  
- **Benchmarks**:  
  - *HumanEval*: Standard code-generation benchmark (familiar languages).  
  - *EsoEval*: Novel, simplified benchmark for esoteric languages (100 tasks, e.g., “print ‘Hello World’”).  
- **Models**: Evaluated closed-source (GPT-4, Claude) and open-source (Llama, CodeLlama) LLMs.  

#### Self-Scaffolding In-Context Method  
1. Use an LLM to generate code for benchmark tasks.  
2. Manually verify which solutions are correct.  
3. Feed verified solutions back as **in-context examples** for subsequent tasks (no fine-tuning).  

#### Evaluation Workflow (Standard LLMs)  
1. **Prompt Augmentation**: Add language specifications to the prompt.  
2. **Code Extraction**: Parse the LLM’s response to extract candidate code.  
3. **Execution**: Run the extracted code using the language’s interpreter.  
4. **Testing**: Compare the code’s output to expected results (allowing minor formatting differences).  


### 5. Results  
#### Esolang Obscurity  
Esoteric languages are **orders of magnitude less common** than Python:  
- Pyth: ~16.2k Google hits (vs. Python’s ~42M).  
- 0815: ~1,000–10,000 GitHub repos (vs. Python’s millions).  

#### EsoEval Accuracy  
LLMs had **low accuracy** on EsoEval (esoteric tasks) without context:  
- Minipy: 0–51% accuracy.  
- Pyth: 0–54% accuracy.  

With **in-context examples**, accuracy improved modestly but remained low:  
- Minipy: 0–63% accuracy.  
- Pyth: 0–65% accuracy.  

#### Self-Scaffolding Impact  
The self-scaffolding method improved accuracy for some languages:  
- Minipy: 54% → 63% accuracy.  
- Pyth: 15% → 19% accuracy.  

However, improvements were **limited** and varied by language:  
- 0815/Rhokell: Minimal gains (e.g., 0815: 17% → 17% accuracy).  

#### HumanEval vs. EsoEval  
There was **little correlation** between LLM accuracy on HumanEval (standard, familiar languages) and EsoEval (esoteric languages). This indicates that performance on familiar languages does not translate to esoteric languages.  


### 6. Figures/Charts  
#### Esolang Obscurity Bar Chart  
Compares Google search hits and GitHub repositories for esoteric languages (0815, Rhokell, Minipy, Pyth) vs. Python. Shows esoteric languages are orders of magnitude less common.  

#### EsoEval Accuracy With/Without Context Box Plots  
Shows accuracy distribution for LLMs on EsoEval with and without in-context examples. Highlights low accuracy overall and modest improvements with context.  

#### Accuracy Before/After Self-Scaffolding Bar Charts  
Compares accuracy of LLMs on EsoEval before and after applying the self-scaffolding method. Shows limited but noticeable improvements for some languages.  

#### HumanEval vs. EsoEval Scatter Plots  
Shows correlation (or lack thereof) between LLM accuracy on HumanEval (standard) and EsoEval (esoteric). Confirms that performance on familiar languages does not predict performance on esoteric languages.  


### 7. Conclusions  
- Current LLMs have **limited ability** to program in esoteric languages using in-context learning, even with language specifications in the context window.  
- LLMs have **limited ability** to further improve with in-context learning and verified feedback.  
- **Syntax similarity** (e.g., between esoteric language and Python) matters more than **obscurity** for in-context learning.  
- The **self-scaffolding method** shows promise as a cheap alternative to fine-tuning, but improvements are modest and vary by language.  


### 8. Future Work  
- **Scale to more esoteric languages and larger model sizes** to study scaling laws (e.g., how performance evolves with model size, context window, and number of examples).  
- **Systematically study language features** (e.g., stack vs. registers vs. functional) to understand their impact on LLM reasoning.<|end_of_box|>

---

## Presentation 190

**Source**: `IMG20251206153024.jpg`

<|begin_of_box|>### 1. Title  
*Can Test-Time Compute Help LLMs Write Low-Resource Parallel Code Better?*  


### 2. Authors & Affiliations  
- Gautam Singh¹ (Lawrence Livermore National Laboratory)  
- Arjun Guha² (Northeastern University)  
- Bhavya Kailkhura¹ (Lawrence Livermore National Laboratory)  
- Harshitha Menon¹ (Lawrence Livermore National Laboratory)  


### 3. Main Contribution  
The study evaluates how Large Language Models (LLMs) perform in three key capabilities—**writing correct code**, **scoring programs**, and **debugging programs**—when transitioning from high-resource parallel languages (e.g., OpenMP) to low-resource ones (e.g., Kokkos). The goal is to determine if test-time compute (e.g., search budget, feedback) can improve LLM performance in low-resource parallel code generation.  


### 4. Methods  
The study uses a **"Propose-Verify-Select" framework** with a search budget \( N \) (number of code candidates generated). Key components:  

#### a. Proposers (Code Generation)  
Three methods to generate \( N \) code candidates:  
1. **Nucleus Sampling**: Generate \( N \) independent and identically distributed (IID) code samples from the LLM’s distribution.  
2. **Sequential Refinement**: Iteratively refine previous code candidates (e.g., using feedback to improve syntax or logic).  
3. **Algorithmic Diversity**: First generate \( N \) diverse algorithms (e.g., different parallelization strategies), then generate their implementations.  

#### b. Verifiers (Code Scoring)  
Three methods to score code candidates (0–10 scale):  
1. **LLM Verifier**: Prompt the LLM to score a code candidate (e.g., "Is this code correct? Rate 0–10").  
2. **Oracle Verifier**: Compile, run tests, and time execution to obtain a "true" score (e.g., correctness + efficiency).  
3. **Random Verifier**: Assign a random score (0–10) to a code candidate.  

#### c. Benchmark & LLM  
- **Benchmark**: ParEval (54 serial-to-parallel code translation tasks).  
- **Target Languages**: High-resource (OpenMP) and low-resource (Kokkos).  
- **LLM**: Llama-3.3-70B-Instruct.  


### 5. Results  
Key findings from experiments (visualized via line graphs of "build@1" (syntax correctness) and "pass@1" (test-case passing) vs. search budget \( N \)):  

#### a. Ability to Write Correct Code  
- **Syntax Errors Increase in Low-Resource Languages**: Moving from OpenMP (high-resource) to Kokkos (low-resource), syntax errors (measured by "build@1") increase significantly (e.g., a 20–30% drop in "build@1" for Kokkos vs. OpenMP).  
- **Search Budget Helps but Not Enough**: Increasing \( N \) (search budget) improves "build@1" and "pass@1" for both languages, but the gap between high- and low-resource languages persists (e.g., even with \( N=10 \), "build@1" for Kokkos remains 10–15% lower than OpenMP).  
- **Syntax Errors Burden Search**: Syntax errors force the search budget to prioritize syntactical correctness over algorithmic efficiency, limiting the ability to find correct and efficient algorithms.  

#### b. Ability to Score Programs  
- **LLMs Are Poor Verifiers**: LLMs perform almost as badly as a random verifier when scoring code (e.g., "pass@1" for LLM verifiers is only 5–10% higher than random verifiers for both OpenMP and Kokkos).  
- **Consistency Across Languages**: This poor performance holds for both high-resource (OpenMP) and low-resource (Kokkos) languages.  

#### c. Ability to Critique and Debug Programs  
- **LLMs Lag Behind External Tools**: Using LLMs as a feedback source for debugging code (e.g., "Sequential Refinement with LLM Feedback") performs significantly worse than using external tools (e.g., "Sequential Refinement with Build-Tool Feedback"). For example, "pass@1" for LLM feedback is 15–20% lower than build-tool feedback for both OpenMP and Kokkos.  


### 6. Figures/Charts  
The poster includes **line graphs** to visualize results for each capability (writing correct code, scoring programs, debugging programs). Each graph plots two metrics—**"build@1"** (syntax correctness: 1 = code builds, 0 = code does not build) and **"pass@1"** (test-case passing: 1 = code passes all test cases, 0 = code fails at least one test case)—against the **search budget \( N \)** (x-axis: 2, 4, 6, 8, 10).  

#### a. Ability to Write Correct Code  
- **OpenMP (High-Resource)**: Graphs show "build@1" and "pass@1" for three proposers (Self-Refinement, Nucleus Sampling, Diversity Prompting). All proposers maintain high "build@1" (≥0.9) and "pass@1" (≥0.8) across all \( N \).  
- **Kokkos (Low-Resource)**: Graphs show a significant drop in "build@1" (e.g., from 0.9 at \( N=2 \) to 0.7 at \( N=10 \)) and "pass@1" (e.g., from 0.8 at \( N=2 \) to 0.6 at \( N=10 \)) compared to OpenMP.  

#### b. Ability to Score Programs  
- **OpenMP (High-Resource)**: Graphs show "build@1" and "pass@1" for three verifiers (Oracle Verifier, LLM Verifier, Random Verifier). The Oracle Verifier maintains high "build@1" (≥0.9) and "pass@1" (≥0.8) across all \( N \). The LLM Verifier performs similarly to the Random Verifier (e.g., "pass@1" ≈0.6 for both at \( N=10 \)).  
- **Kokkos (Low-Resource)**: Graphs show similar trends to OpenMP, with the Oracle Verifier outperforming the LLM and Random Verifiers. The LLM Verifier’s "pass@1" remains ≈0.6 across all \( N \), similar to the Random Verifier.  

#### c. Ability to Critique and Debug Programs  
- **OpenMP (High-Resource)**: Graphs show "build@1" and "pass@1" for two feedback sources (Sequential Refinement with Build-Tool Feedback, Sequential Refinement with LLM Feedback). The build-tool feedback maintains high "build@1" (≥0.9) and "pass@1" (≥0.8) across all \( N \). The LLM feedback performs worse, with "pass@1" dropping from 0.8 at \( N=2 \) to 0.7 at \( N=10 \)).  
- **Kokkos (Low-Resource)**: Graphs show a more pronounced difference between build-tool and LLM feedback. The build-tool feedback maintains "build@1" ≈0.9 and "pass@1" ≈0.8 across all \( N \). The LLM feedback performs significantly worse, with "build@1" dropping from 0.8 at \( N=2 \) to 0.7 at \( N=10 \)) and "pass@1" dropping from 0.7 at \( N=2 \) to 0.5 at \( N=10 \)).  


### 7. Conclusions  
The study yields three key takeaways about LLMs’ ability to write, score, and debug low-resource parallel code:  

1. **LLMs Struggle with Syntax in Low-Resource Languages**: Moving from high-resource (OpenMP) to low-resource (Kokkos) parallel languages, LLMs generate more syntax errors (evidenced by a large drop in "build@1"). Even with increased search budget (\( N \)), the gap between high- and low-resource languages persists.  

2. **LLMs Are Ineffective at Scoring Programs**: LLMs perform almost as badly as a random verifier when scoring code (e.g., "pass@1" for LLM verifiers is only 5–10% higher than random verifiers). This poor performance holds for both high-resource (OpenMP) and low-resource (Kokkos) languages.  

3. **LLMs Lag Behind External Tools for Debugging**: Using LLMs as a feedback source for debugging code (e.g., "Sequential Refinement with LLM Feedback") performs significantly worse than using external tools (e.g., "Sequential Refinement with Build-Tool Feedback"). For example, "pass@1" for LLM feedback is 15–20% lower than build-tool feedback for both OpenMP and Kokkos.  

In summary, while test-time compute (e.g., search budget, feedback) can improve LLM performance in writing high-resource parallel code, it is insufficient to bridge the gap for low-resource languages. LLMs also lack the ability to effectively score or debug code, limiting their utility as code agents for low-resource parallel programming.<|end_of_box|>

---

## Presentation 191

**Source**: `IMG20251206154414.jpg`

<|begin_of_box|>### 1. Title  
*Agentic Coding*  


### 2. Authors  
Author names and affiliations are **not provided** in the slide.  


### 3. Main Contribution  
The slide presents a **comparative analysis** of *agentic* vs. *non-agentic* models in the context of agentic coding. It highlights key differences across 8 dimensions (e.g., interaction loop, decision locus, training data).  


### 4. Methods  
The slide does not detail specific algorithms or techniques. Instead, it outlines **comparative dimensions** used to evaluate agentic vs. non-agentic models:  
- Interaction loop  
- Decision locus  
- Typical training data  
- Generalization  
- Cost/latency  
- Debugging  
- Scaffold/OSS model examples  


### 5. Results  
The main findings are **comparative differences** between agentic and non-agentic models:  

| Dimension               | Agentic Models                                                                 | Non-Agentic Models                                                          |  
|---------------------------|------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|  
| Interaction Loop        | Multi-turn: *think → act → observe → repeat*                  | Single-turn/fixed pipeline (e.g., *localize → fix*)       |  
| Decision Locus           | Model plans next action autonomously                                    | Pipeline designer decides every step                                     |  
| Typical Training Data    | Full action/observation trajectories                                        | Independent input-output pairs                                              |  
| Generalization             | Tends to transfer across tasks & tool sets                            | May overfit to handcrafted pipeline                                      |  
| Cost/Latency               | Higher (many calls, feedback loops); improvable with prompt caching | Lower (one or few calls)                                                   |  
| Debugging                    | Easier to inspect step-by-step reasoning                                | Errors often hidden inside a monolith                                   |  
| Scaffold Examples            | OpenHands, SWE-Agent                                                          | Agentless                                                                         |  
| OSS Model Examples           | OpenHands-LM, Devstral                                                        | Kimi Dev, Llama-SWE-RL                                                    |  


### 6. Figures/Charts  
The primary visualization is a **comparative table** (8 rows × 3 columns) contrasting agentic and non-agentic models across the dimensions listed above.  


### 7. Conclusions  
Key takeaways:  
- Agentic models differ fundamentally from non-agentic models in their **interaction loop** (multi-turn vs. single-turn) and **decision-making** (autonomous vs. designer-led).  
- Agentic models excel in **generalization** (transferring across tasks) and **debugging** (step-by-step inspection), but incur higher **cost/latency** (mitigable with prompt caching).  
- Non-agentic models are simpler (lower cost/latency) but risk **overfitting** to handcrafted pipelines and have **hidden errors** in monolithic outputs.  
- Agentic coding emphasizes **multi-turn interaction** (e.g., *think → act → observe → repeat*), analogous to human reasoning.  


**Note**: Author affiliations and specific technical details (e.g., model architectures, evaluation metrics) are **not provided** in the slide.<|end_of_box|>

---

## Presentation 192

**Source**: `IMG20251206155237.jpg`

<|begin_of_box|>### 1. Title  
Pretraining  


### 2. Authors  
Author names and affiliations are **not provided** in the OCR text.  


### 3. Main Contribution  
The presentation focuses on a pretraining approach to enhance coding capabilities while preserving general and mathematical abilities. Key innovations include scaling token count (with a code-dominant mix) and context length (to 256K) to support agentic coding with repo-scale and dynamic data (e.g., Pull Requests).  


### 4. Methods  
- **Scaling Tokens**: Combined 31T base tokens with 7.5T code-mixed tokens (70% code ratio) to prioritize coding while retaining general/math skills.  
- **Scaling Context**: Natively supports 256K long context to handle repo-scale and dynamic data (e.g., Pull Requests) for agentic coding.  


### 5. Results  
- The model **excels in coding** while preserving general and mathematical abilities.  
- It **natively supports 256K long context**, enabling handling of repo-scale and dynamic data (e.g., Pull Requests) for agentic coding.  


### 6. Figures/Charts  
No figures or charts are mentioned in the OCR text.  


### 7. Conclusions  
The pretraining approach successfully scales token count (with a code-dominant mix) and context length (to 256K) to:  
- Excel in coding while preserving general and mathematical abilities.  
- Support agentic coding with long context, enabling handling of repo-scale and dynamic data (e.g., Pull Requests).<|end_of_box|>

---

## Presentation 193

**Source**: `IMG20251206155425.jpg`

<|begin_of_box|>### 1. Title  
Pretraining  


### 2. Authors  
Not provided (missing from the slide).  


### 3. Main Contribution  
The presentation outlines pretraining strategies for a model (implied to be Qwen2.5-Coder) focused on enhancing coding abilities while preserving general and mathematical skills. Key innovations include scaling tokens, scaling context, and using high-quality synthetic data.  


### 4. Methods  
- **Scaling Tokens**: Combined 31T base tokens with 7.5T code-mixed tokens (70% code ratio) to excel in coding while retaining general/math abilities.  
- **Scaling Context**: Natively supports 256K long context to handle repo-scale and dynamic data (e.g., pull requests) for agentic coding.  
- **High-Quality Synthetic Data**: Leveraged Qwen2.5-Coder to clean and rewrite noisy data, significantly improving overall data quality.  


### 5. Results  
- Scaling tokens improved coding performance while preserving general and math abilities.  
- Scaling context enabled handling of long, repo-scale data (e.g., pull requests) for agentic coding.  
- High-quality synthetic data (cleaned with Qwen2.5-Coder) significantly improved overall data quality.  


### 6. Figures/Charts  
No visible figures or charts in the provided slide.  


### 7. Conclusions  
The pretraining approach prioritizes:  
- **Token Scaling**: Balancing code-focused tokens with general/math tokens to enhance coding while preserving broader abilities.  
- **Context Scaling**: Supporting long contexts (256K) to handle repo-scale and dynamic data (e.g., pull requests) for agentic coding.  
- **Data Quality**: Using Qwen2.5-Coder to clean and rewrite noisy data, significantly improving overall data quality.  

These strategies collectively aim to build a model with strong coding capabilities while retaining general and mathematical proficiency.<|end_of_box|>

---

## Presentation 194

**Source**: `IMG20251206155903.jpg`

<|begin_of_box|>### 1. Title  
Scaling Long Horizon RL  


### 2. Authors  
Author names and affiliations are **not provided** in the OCR text.  


### 3. Main Contribution  
The presentation focuses on a system/framework for **scaling long horizon reinforcement learning (RL)**. The architecture integrates large language models (LLMs), scaffolds (tools/agents), a virtualized agent environment, and a scheduler to enable scalable, long-horizon RL tasks.  


### 4. Methods  
Key approaches include:  
- **LLMs**: Leveraged as core components (icons suggest multiple LLMs).  
- **Scaffolds**: Tools/agents (e.g., OpenHands, SWE Agent, Qwen code) that interact with LLMs via API calls and tool responses.  
- **Virtualized Agent Environment**: Hosted on Alibaba Cloud Elastic Compute Service, with multiple agent instances (icons) and server infrastructure.  
- **Mega-Flow Scheduler**: Manages task dispatching (to the virtualized environment) and trajectory collection (from the environment) for long-horizon RL.  
- **Data Storage**: Stores trajectory data and task information for training and analysis.  


### 5. Results  
Specific results, metrics, or outcomes are **not provided** in the OCR text. The slide mentions "long horizon IO" and "long horizon reasoning" but does not include quantitative results.  


### 6. Figures/Charts  
The primary visualization is a **system architecture diagram** illustrating the integration of components:  
- **Left Section**: LLMs (with icons) and Scaffolds (OpenHands, SWE Agent, Qwen code) with bidirectional API calls/tool responses.  
- **Middle Section**: A "Virtualized Agent Environment" (hosted on Alibaba Cloud Elastic Compute Service) with multiple agent instances (icons) and server infrastructure. Interactions include "Take Action" (from scaffolds to the environment) and "Environment Feedback" (from the environment to scaffolds).  
- **Bottom Section**: A "Mega-Flow Scheduler" with a user submitting tasks, the scheduler collecting trajectories (from the virtualized environment) and dispatching tasks (to the virtualized environment).  
- **Right Section**: "Data Storage" (a database) for storing trajectory and task data.  


### 7. Conclusions  
The key takeaway is that the presented architecture—integrating LLMs, scaffolds, a virtualized agent environment, and a scheduler—enables **scalable long-horizon RL**. While specific results are not provided, the diagram emphasizes the system’s ability to handle long-horizon tasks through modular, cloud-based infrastructure.<|end_of_box|>

---

## Presentation 195

**Source**: `IMG20251206160657.jpg`

<|begin_of_box|>### 1. Title  
The presentation focuses on a **next-generation model architecture** (likely a transformer variant) with a Q3 release.  


### 2. Authors  
Author names and affiliations are **not provided** in the OCR or slide content.  


### 3. Main Contribution  
The presentation introduces a novel model architecture designed to improve performance (e.g., efficiency, accuracy) for next-generation applications. The architecture integrates specialized components (e.g., Mixture of Experts, Gated Attention) to enhance scalability and expressiveness.  


### 4. Methods  
Key techniques and components of the model include:  
- **Mixture of Experts (MoE)**: Used in multiple layers (1× and 3× blocks) to enable sparse, specialized processing.  
- **Gated Attention**: A component that combines gating mechanisms (e.g., Sigmoid) with attention to control information flow.  
- **Scaled Dot Product Attention**: A standard transformer attention mechanism, modified with:  
  - **Partial Rope**: A variant of Rotary Position Embedding (RoPE) for positional encoding.  
  - **Zero-Centered RMSNorm**: A normalization technique to stabilize training.  
- **Gated DeltaNet**: A component that uses:  
  - **Gated Delta Rule**: A learning rule with gating to adaptively update parameters.  
  - **Convolutional Layers (Conv)**: For local feature extraction.  
- **Gating Mechanisms**: Sigmoid (for output gates in attention) and SiLU (for output gates in DeltaNet) to control signal propagation.  


### 5. Results  
Specific results (e.g., metrics, performance comparisons) are **not provided** in the OCR or slide content. The slide mentions the model is "expected to be popular in the community" (likely due to its architecture), but no quantitative results are shared.  


### 6. Figures/Charts  
The primary visualization is a **block diagram of the model architecture**, showing two main blocks (1× and 3× layers) with interconnected components:  
- **1× Block**: Includes "Mixture of Experts", "Gated Attention", and "Scaled Dot Product Attention" (with Partial Rope, Zero-Centered RMSNorm, and gating via Sigmoid).  
- **3× Block**: Includes "Mixture of Experts", "Gated DeltaNet", and "Gated Delta Rule" (with Convolutional layers, Zero-Centered RMSNorm, and gating via SiLU).  

The diagram emphasizes the flow of data through normalization, linear, and gating layers, as well as the integration of MoE and specialized attention/delta rule components.  


### 7. Conclusions  
The presentation concludes that the proposed model is a **next-generation architecture** designed to advance the state of the art. Key takeaways include:  
- The model integrates innovative components (MoE, Gated Attention, Gated DeltaNet) to enhance performance and scalability.  
- The architecture is expected to be **popular in the community** (likely due to its novel design and potential for strong performance).  
- The model is scheduled for release in **Q3**, indicating a timeline for community adoption.  


### Notes on Missing Information  
- **Authors/Affiliations**: Not provided in the slide or OCR.  
- **Results/Metrics**: No quantitative results (e.g., accuracy, FLOPs, latency) are shared in the slide.  
- **Title**: The exact title of the presentation is not provided (inferred from context).  

This summary captures the key structural and technical details of the slide, while noting gaps in information.<|end_of_box|>

---

## Presentation 196

**Source**: `IMG20251206161227.jpg`

<|begin_of_box|>### 1. Title  
Looking Forward  


### 2. Authors  
**Missing**: No author names or affiliations are provided in the slide or OCR text.  


### 3. Main Contribution  
The slide outlines **future directions for a "multi-model foundation agent"**—a system built on a multi-model architecture. Key focus areas include:  
- Enhancing model architecture to support longer context.  
- Integrating search capabilities to enable interaction with the external world.  
- Incorporating vision to support "computer use agents" (e.g., automating GUI interactions).  
- Enabling long-horizon reasoning to solve complex, multi-step tasks.  


### 4. Methods  
**Missing/Unspecified**: The slide does not detail specific methods, algorithms, or techniques. For example:  
- No specifics on the "new model architecture" (e.g., transformer variants, memory mechanisms).  
- No details on "integrating search capabilities" (e.g., web search APIs, real-time data retrieval).  
- No specifics on "incorporating vision" (e.g., CNNs, ViTs, or GUI vision models).  
- No details on "long-horizon reasoning" (e.g., planning algorithms, reinforcement learning, or chain-of-thought extensions).  


### 5. Results  
**Missing**: The slide is forward-looking and does not present any results, metrics, or outcomes from completed work.  


### 6. Figures/Charts  
**Missing**: The slide contains no figures, charts, graphs, or other visualizations. It uses a simple text-based layout with bullet points.  


### 7. Conclusions  
The key takeaways from the slide are the **future priorities for advancing the multi-model foundation agent**:  
1. Develop a new model architecture to handle longer context (e.g., extended text, multi-turn conversations).  
2. Integrate search capabilities to enable real-time interaction with the external world (e.g., web search, database queries).  
3. Incorporate vision to support "computer use agents" (e.g., automating tasks like filling forms, navigating GUIs).  
4. Enable long-horizon reasoning to solve complex, multi-step tasks (e.g., planning a trip, debugging a software issue).  

These priorities aim to make the multi-model foundation agent more capable, versatile, and useful for real-world applications.<|end_of_box|>

---

## Presentation 197

**Source**: `IMG20251206164120.jpg`

<|begin_of_box|>### 1. Title  
*Hold Onto That Thought: Assessing KV Cache Compression On Reasoning*  


### 2. Authors & Affiliations  
- **Authors**: Minghul Liu¹, Aadi Patnitkar¹, Tahseen Rabbani², Hyuntoo Jae¹, Kyle Rui Sang¹, Dixi Yao², Snayen Shabihl¹, Fuheng Zhao¹, Tian Li², Ce Zhang¹, Furong Huang¹, Kunpeng Zhang¹.  
- **Affiliations**: ¹University of Maryland, College Park; ²University of Chicago; ³University of Utah.  


### 3. Main Contribution  
The study assesses how **KV cache compression** impacts reasoning in large language models (LLMs). It focuses on **long reasoning traces** (vs. long prompts) and evaluates how compression techniques affect accuracy, latency, and output length.  


### 4. Methods  
The study evaluates **key KV cache compression techniques**, including:  
- **Heavy-hitter attention methods**: SnapKV-D (sliding window for emergent heavy hitters) and H2O (tracks accumulated attention).  
- **Other methods**: StreamingLLM (fast, no attention accumulation), KNorm (heuristic-based), and recency-based approaches.  

Experiments are conducted on:  
- **Reasoning models**: DeepSeek-R1, Nemotron (generate long reasoning traces).  
- **Non-reasoning models**: Llama-3.1-8B-Instruct (shorter, less dense critical tokens).  


### 5. Results  
Key findings include:  
- **Reasoning tasks**: Heavy-hitter methods (SnapKV-D, H2O) **consistently preserve accuracy** across all budgets and tasks, outperforming other methods.  
- **KV cache usage**: Reasoning sequences (not prompts) dominate KV cache usage in distilled R1-style models.  
- **Non-reasoning tasks**: No universal winner—performance varies by task (e.g., StreamingLLM is best for math, while SnapKV-D/H2O excel in other tasks).  
- **Latency & throughput**: StreamingLLM and KNorm are fastest (no attention accumulation). SnapKV-D is slower at small budgets (frequent evictions), while H2O has mild overhead. Throughput differences are minor compared to accuracy differences.  
- **Output length**: Compression can cause longer reasoning traces (especially at low budgets) or non-terminating loops (e.g., KNorm).  


### 6. Figures/Charts  
The poster includes several visualizations to support results:  
- **Token retention strategies**: A bar chart comparing how different compression methods retain tokens (colored bars = retained; gray = evicted) during long sequences.  
- **Attention loss heatmaps**: Heatmaps showing attention loss (lower loss = higher accuracy) for methods like SnapKV-D (retains the most important tokens) vs. others.  
- **Experiment results tables**: Tables presenting accuracy metrics (e.g., GSM8K, Math, CSQA, OBQA) across different budget settings (128–512) and tasks.  


### 7. Conclusions  
Key takeaways:  
- **KV compression behavior**: Techniques behave very differently on long reasoning traces vs. long prompts.  
- **Heavy-hitter methods dominate**: SnapKV-D and H2O are the most effective for preserving accuracy in reasoning tasks, as they track accumulated attention (a reliable signal for token importance).  
- **Non-reasoning models lack a universal winner**: Performance varies by task, with no single method outperforming others across all tasks.  
- **Compression impacts output length/cost**: Some methods (e.g., KNorm) cause longer reasoning traces or non-terminating loops, while others (e.g., StreamingLLM) are faster but may sacrifice accuracy.  
- **Latency vs. accuracy tradeoffs**: Throughput differences between methods are minor compared to the significant differences in accuracy, especially for reasoning tasks.<|end_of_box|>

---

## Presentation 198

**Source**: `IMG20251206164135.jpg`

<|begin_of_box|>### 1. Title  
*Where do Reasoning Models make a difference? Follow the Reasoning Leader for Efficient Decoding*  


### 2. Authors & Affiliations  
- Ming Li¹, Zhengyuan Yang², Xiyao Wang¹, Dianqi Li¹, Linjie Li², Kevin Lin², Tianyi Zhou¹, Lijuan Wang²  
- ¹University of Maryland, ²Microsoft  


### 3. Main Contribution  
Large Reasoning Models (LRMs) excel at complex tasks but waste resources on simple problems due to over-thinking. Current solutions rely on costly additional training.  

The main contribution is **FoReaL** (Follow the Reasoning Leader), a *training-free* decoding method that mixes fast (weak) and slow (strong) reasoning models to balance quality and efficiency.  


### 4. Methods  
FoReaL uses a **Bernoulli gate** to probabilistically:  
1. Let a strong (slow) LRM generate the first *n* tokens at each sentence’s start.  
2. Transfer control to a weaker (fast) model once their token predictions sufficiently align.  


### 5. Results  
Key findings:  
- **Two LRM Token Divergence Patterns**:  
  1. *Global Misalignment Rebound*: LRMs misalign with non-reasoning models (driven by "thinking cues"), with misalignment persisting or growing at the response level.  
  2. *Local Misalignment Diminish*: LRMs show a novel, periodical sentence-level pattern: high misalignment (driven by "thinking cues") at sentence beginnings rapidly decreases as the sentence progresses.  

- **FoReaL Performance**:  
  FoReaL balances reasoning quality (e.g., accuracy on AIME24, GPQA-D) and computational efficiency (e.g., TFLOPs) better than baseline methods.  


### 6. Figures/Charts  
- **Global Misalignment Rebound**: Line graph showing misalignment (y-axis) over token position in response (x-axis, 0–150) for LRMs vs. smaller models.  
- **Local Misalignment Diminish**: Line graph showing misalignment (y-axis) over token position in sentence (x-axis, 0–50) for LRMs vs. smaller models.  
- **Result Tables**: Tables comparing accuracy (ACC %) and TFLOPs across models (e.g., DeepSeek-R1, Qwen2.5) and datasets (e.g., AIME24, MATH500).  
- **Scatter Plots**: TFLOPs vs. Accuracy plots showing the trade-off between computational cost and performance, with FoReaL outperforming baselines.  


### 7. Conclusions  
- The analysis identified two distinct token-level divergence patterns in LRMs: global misalignment rebound and local misalignment diminish.  
- FoReaL, motivated by the predictable local misalignment pattern, is a training-free decoding method that efficiently balances reasoning quality and computational efficiency.  
- Future work could enhance FoReaL by adaptively tuning key parameters (e.g., lead count, probability) and exploring bidirectional feedback mechanisms to improve collaborative reasoning.<|end_of_box|>

---

## Presentation 199

**Source**: `IMG20251206164406.jpg`

<|begin_of_box|>### 1. Title  
*Are We Scaling the Right Thing? Efficient Reasoning: A System Perspective on Test-time Scaling*  


### 2. Authors  
Youpeng Zhao, Jinpeng LV, Di Wu, Jun Wang, Christopher Gooley  


### 3. Main Contribution  
The poster addresses the gap in **test-time scaling (TTS)** by shifting focus from *compute-optimal* to *system-optimal* scaling. It highlights that current TTS methods ignore critical system metrics (e.g., latency, energy) and hardware limitations (e.g., I/O bandwidth, memory overhead).  


### 4. Methods  
The analysis uses two key strategies for TTS:  
- **Speculative Decoding**: A technique to speed up inference by predicting future tokens.  
- **Tensor Parallelism**: A method to distribute model computations across multiple GPUs.  

Metrics evaluated include:  
- **End-to-End Latency**: Time from input to output.  
- **Cost-Per-Token**: (Number of GPUs × Latency) / Generated Tokens.  


### 5. Results  
Key findings from the analysis:  
1. **Speculative Decoding**:  
   - Reduces system costs (latency, cost-per-token) but exhibits **unpredictable scaling behavior** (e.g., accuracy vs. latency/cost-per-token varies non-linearly with model size).  
2. **Tensor Parallelism**:  
   - Improves scalability for larger models but is **limited by communication overhead** (e.g., accuracy vs. cost-per-token degrades with more GPUs due to data transfer delays).  


### 6. Figures/Charts  
Four key visualizations:  
1. **Left (Speculative Decoding)**: Accuracy vs. Latency for DeepSeek-R1-Distill-Qwen (Math-500) with/without speculative decoding (Spec) and different model sizes (1.5B, 7B, 14B).  
2. **Right (Speculative Decoding)**: Accuracy vs. Cost-per-Token for the same model, highlighting the tradeoff between accuracy and system cost.  
3. **Left (Tensor Parallelism)**: Accuracy vs. Latency for tensor parallelism with different GPU configurations (2-GPU, 4-GPU) and model sizes.  
4. **Right (Tensor Parallelism)**: Accuracy vs. Cost-per-Token for tensor parallelism, showing how communication overhead impacts system efficiency.  


### 7. Conclusions  
The poster concludes that:  
- Current TTS must prioritize **system-optimal scaling** over compute-optimal scaling, incorporating system metrics (latency, energy) and hardware limitations.  
- Speculative decoding and tensor parallelism—while useful—have critical limitations (unpredictable scaling, communication overhead) that must be addressed for effective TTS.  

Future work will focus on:  
- Developing **system-related benchmarks** for TTS.  
- Conducting **real-world serving cost analysis** (energy consumption, token costs, carbon emissions).  
- Exploring **algorithm-system co-design** to optimize TTS for both compute and system efficiency.<|end_of_box|>

---

