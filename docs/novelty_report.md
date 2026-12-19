# ZeroDiff 相关工作检索与创新点查新报告

- 研究主题：**zero-shot cross-domain time series reconstruction**
- 生成时间：2026-12-19 20:56
- 数据源：arXiv API
- Agent：`agent/zero_agent.py`（LLM：DeepSeek V4.1 Flash，OpenAI 兼容接口）

## 1. 检索策略

| # | 检索式 | 命中数 |
|---|---|---:|
| 1 | `all:"zero-shot time series reconstruction"` | 1 |
| 2 | `all:"informed prior" AND all:diffusion AND all:"time series"` | 5 |
| 3 | `all:streamflow AND all:reconstruction` | 7 |
| 4 | `all:"zero-shot" AND all:"time series" AND all:reconstruction` | 7 |
| 5 | `all:"cross-domain" AND all:"time series" AND all:reconstruction` | 7 |
| 6 | `all:"domain adaptation" AND all:"time series" AND all:reconstruction` | 7 |
| 7 | `all:"time series" AND all:reconstruction AND all:"foundation model"` | 6 |
| 8 | `all:"time series" AND all:reconstruction AND (all:sensor OR all:ECG OR all:imputation)` | 8 |

## 2. 领域总结

该领域研究目标域无观测时，利用外生变量或跨域先验重建目标时序；主流方法包括条件VAE、扩散/流匹配、跨域迁移与自监督基础模型，常以插补和重建误差评估。

## 3. 相关工作分组

### 零样本跨域重建与插补

关注目标域无标签或无观测时的跨域重建、插补与测试时适配。

- [ZeroDiff: Zero-Shot Time Series Reconstruction via Informed-Prior Diffusion](http://arxiv.org/abs/2609.37078v1)（2026-09-29）
- [Cross-Domain Conditional Diffusion Models for Time Series Imputation](http://arxiv.org/abs/2506.12412v1)（2025-06-14）
- [Spatial Imputation Drives Cross-Domain Alignment for EEG Classification](http://arxiv.org/abs/2508.03437v1)（2025-08-05）
- [Learning Compositional Transferability of Time Series for Source-Free Domain Adaptation](http://arxiv.org/abs/2504.14994v1)（2025-04-21）
- [From Reconstruction to Imputation: Test-Time Optimization for Missing Time-Series Channels](http://arxiv.org/abs/2611.06612v1)（2026-11-04）

### 带先验的扩散/流生成时序模型

利用条件白化、模板先验、扩散桥或原型引导提升时序生成与重建。

- [Series-to-Series Diffusion Bridge Model](http://arxiv.org/abs/2411.04491v1)（2024-11-07）
- [Conditionally Whitened Generative Models for Probabilistic Time Series Forecasting](http://arxiv.org/abs/2509.20928v3)（2025-09-25）
- [Improving Diffusion Models for ECG Imputation with an Augmented Template Prior](http://arxiv.org/abs/2310.15742v2)（2023-10-24）
- [ProtoFlow: Prototype-Guided Flow Matching for Multivariate Time Series Forecasting](http://arxiv.org/abs/2610.01320v1)（2026-10-01）
- [When Does Adversarial Refinement Help? A Negative Result and Open Problem in Adapting R3GAN to Time Series Imputation](http://arxiv.org/abs/2609.23102v1)（2026-09-19）

### 时序基础模型与自监督零样本迁移

通过掩码重建、跨模态迁移、token化与指令上下文实现零样本泛化。

- [PatchFormer: A Patch-Based Time Series Foundation Model with Hierarchical Masked Reconstruction and Cross-Domain Transfer Learning for Zero-Shot Multi-Horizon Forecasting](http://arxiv.org/abs/2601.20845v2)（2026-01-28）
- [VisionTS: Visual Masked Autoencoders Are Free-Lunch Zero-Shot Time Series Forecasters](http://arxiv.org/abs/2408.17253v4)（2024-08-30）
- [Multimodal Collaborative Debate for Zero-Shot Time Series Reasoning](http://arxiv.org/abs/2601.19151v2)（2026-01-27）
- [Towards Foundation Models for Zero-Shot Time Series Anomaly Detection: Leveraging Synthetic Data and Relative Context Discrepancy](http://arxiv.org/abs/2509.21190v6)（2025-09-25）
- [Evaluating Language Model Features for Zero-Shot Time-Series Anomaly Detection Under Isolation Assumption](http://arxiv.org/abs/2611.07720v1)（2026-11-05）
- [Cross-Domain Pre-training with Language Models for Transferable Time Series Representations](http://arxiv.org/abs/2403.12372v3)（2024-03-19）
- [OneCast: Structured Decomposition and Modular Generation for Cross-Domain Time Series Forecasting](http://arxiv.org/abs/2510.24028v2)（2025-10-28）
- [SimMTM: A Simple Pre-Training Framework for Masked Time-Series Modeling](http://arxiv.org/abs/2302.00861v4)（2023-02-02）
- [WinoTS: Wavelet-based Self-Distillation for Time Series Models](http://arxiv.org/abs/2609.39337v1)（2026-09-30）
- [TimeSiam: A Pre-Training Framework for Siamese Time-Series Modeling](http://arxiv.org/abs/2402.02475v2)（2024-02-04）
- [TimeRadar: A Domain-Rotatable Foundation Model for Time Series Anomaly Detection](http://arxiv.org/abs/2602.19068v1)（2026-02-22）
- [Time Series as Language: A Universal Tokenizer for General-Purpose Time Series Foundation Models](http://arxiv.org/abs/2606.09861v1)（2026-05-31）
- [A Foundation Model for Instruction-Conditioned In-Context Time Series Tasks](http://arxiv.org/abs/2603.22586v4)（2026-03-23）
- [VisionTS++: Cross-Modal Time Series Foundation Model with Continual Pre-trained Vision Backbones](http://arxiv.org/abs/2508.04379v3)（2025-08-06）

### 水文无测站与物理约束重建

面向无测站流域和传感器故障，结合水文先验、反演与RNN进行重建。

- [Imputation of Missing Streamflow Data at Multiple Gauging Stations in Benin Republic](http://arxiv.org/abs/2211.11576v1)（2022-11-17）
- [HydroGEM: A Self Supervised Zero Shot Hybrid TCN Transformer Foundation Model for Continental Scale Streamflow Quality Control](http://arxiv.org/abs/2512.14106v3)（2025-12-16）
- [Probabilistic Inverse Modeling: An Application in Hydrology](http://arxiv.org/abs/2210.06213v1)（2022-10-12）
- [Robust Inverse Framework using Knowledge-guided Self-Supervised Learning: An application to Hydrology](http://arxiv.org/abs/2109.06429v2)（2021-09-14）
- [Recurrent Neural Networks for Dynamical Systems: Applications to Ordinary Differential Equations, Collective Motion, and Hydrological Modeling](http://arxiv.org/abs/2202.07022v1)（2022-02-14）
- [Evaluating Transformer and LSTM Frameworks for Prediction in Ungauged Basins](http://arxiv.org/abs/2606.02791v1)（2026-06-01）

### 通用时序插补方法

涵盖连续时间自编码、低秩卷积、SIREN、分布鲁棒与检索增强插补。

- [Continuous-time Autoencoders for Regular and Irregular Time Series Imputation](http://arxiv.org/abs/2312.16581v3)（2023-12-27）
- [Laplacian Convolutional Representation for Traffic Time Series Imputation](http://arxiv.org/abs/2212.01529v3)（2022-12-03）
- [MADS: Modulated Auto-Decoding SIREN for time series imputation](http://arxiv.org/abs/2307.00868v1)（2023-07-03）
- [Multivariate Time Series Data Imputation via Distributionally Robust Regularization](http://arxiv.org/abs/2602.00844v2)（2026-01-31）
- [ALER-TI: Aligned Latent Embedding Retrieval for Time Series Imputation](http://arxiv.org/abs/2607.07640v2)（2026-07-08）
- [Filling the G_ap_s: Multivariate Time Series Imputation by Graph Neural Networks](http://arxiv.org/abs/2108.00298v3)（2021-07-31）

### 物理嵌入、域适应及相关生成建模

涉及物理引导嵌入、跨域对齐、潜变量因果机制与重建监督目标。

- [Seamless High-Resolution Terrain Reconstruction: A Prior-Based Vision Transformer Approach](http://arxiv.org/abs/2507.09681v3)（2025-07-13）
- [Zero-Shot Self-Supervised Joint Temporal Image and Sensitivity Map Reconstruction via Linear Latent Space](http://arxiv.org/abs/2303.02254v1)（2023-03-03）
- [Toward Physics-guided Time Series Embedding](http://arxiv.org/abs/2410.06651v1)（2024-10-09）
- [Self-Supervised Time Series Representation Learning via Cross Reconstruction Transformer](http://arxiv.org/abs/2205.09928v2)（2022-05-20）
- [Time Series Domain Adaptation via Latent Invariant Causal Mechanism](http://arxiv.org/abs/2502.16637v1)（2025-02-23）
- [Black-Box Time-Series Domain Adaptation via Cross-Prompt Foundation Models](http://arxiv.org/abs/2510.00487v1)（2025-10-01）
- [Adversarial Domain Adaptation for Stable Brain-Machine Interfaces](http://arxiv.org/abs/1810.00045v2)（2018-09-28）
- [Compositionality in Time Series: A Proof of Concept using Symbolic Dynamics and Compositional Data Augmentation](http://arxiv.org/abs/2508.20656v1)（2025-08-28）
- [Brain-Semantoks: Learning Semantic Tokens of Brain Dynamics with a Self-Distilled Foundation Model](http://arxiv.org/abs/2512.11582v2)（2025-12-12）
- [T-SAR-JEPA: Self-Supervised Temporal Anomaly Detection in SAR Amplitude Stacks via Latent Prediction](http://arxiv.org/abs/2606.05700v1)（2026-06-04）
- [ChronoVAE-HOPE: Beyond Attention -- A Next-Generation VAE Foundation Model for Specialized Time Series Classification](http://arxiv.org/abs/2605.22684v2)（2026-05-21）
- [Reconstruction-Based Sobolev Supervision for Time Series Forecasting](http://arxiv.org/abs/2612.05039v1)（2026-12-03）

## 4. 研究空白

- ZeroDiff 的条件VAE仅给出目标矩的点估计，未建模外生变量跨域偏移下矩估计的不确定性，扩散校准缺少可校准的矩后验。
- ZeroDiff 默认所有外生变量可用且有益，未处理跨域外生变量的噪声、缺失与负迁移，缺少变量可靠性筛选和域不变性约束。
- ZeroDiff 的扩散校准缺少与LSTM动态先验、差分/频率结构的显式一致性约束，易产生高频幻觉并偏离真实动态。

## 5. 候选创新点与查新结论

| # | 候选创新点 | 结论 | 置信度 | 最接近论文 |
|---|---|---|---:|---|
| 1 | 将 ZeroDiff 的条件VAE改为输出目标矩的后验分布（均值、方差或低秩协方差），扩散采样时按矩后验做条件白化与多假设聚合，并用CRPS/NLL校准。 | **partially** | 0.35 | Conditionally Whitened Generative Models for Probabilistic Time Series Forecasting |
| 2 | 在 ZeroDiff 外生变量编码器前加入可学习的变量可靠性门控与跨域不变性惩罚，按域/环境划分学习稳定外生表示，只保留对目标矩估计有益的外生变量。 | **partially** | 0.3 | — |
| 3 | 在 ZeroDiff 扩散校准阶段加入LSTM先验一致性引导与多尺度Sobolev/频率域损失：采样时用标准化动态先验做energy guidance，训练时约束一阶/二阶差分与低频重构。 | **partially** | 0.6 | Reconstruction-Based Sobolev Supervision for Time Series Forecasting |

### 候选 1：将 ZeroDiff 的条件VAE改为输出目标矩的后验分布（均值、方差或低秩协方差），扩散采样时按矩后验做条件白化与多假设聚合，并用CRPS/NLL校准。

- 为什么可能新：ZeroDiff只用VAE点估计目标矩；[4]虽做条件白化但面向概率预测而非零样本重建，尚未见矩后验传播到扩散校准的零样本重建工作。
- 查新结论：**partially**（confidence=0.35）
- 判断依据：检索到[1]做条件白化生成模型，但面向概率时间序列预测，非零样本重建；候选点将VAE矩后验传播到扩散条件白化与多假设聚合，并用于零样本重建，该问题-方法组合尚未见[1]明确实现。检索证据有限，仅一篇相关。
- 差异化建议：建议明确限定为零样本跨域时间序列重建任务，强调VAE输出目标矩后验分布（均值/方差/低秩协方差）并与扩散采样中的条件白化、多假设聚合及CRPS/NLL校准耦合，与[1]的概率预测任务和条件白化框架形成差异化。
- 检索式与证据：
  - `all:"conditional whitening" AND all:"time series"`
  - `all:"moment estimation" AND all:"diffusion" AND all:"time series reconstruction"`
    - [Conditionally Whitened Generative Models for Probabilistic Time Series Forecasting](http://arxiv.org/abs/2509.20928v3)（2025-09-25）

### 候选 2：在 ZeroDiff 外生变量编码器前加入可学习的变量可靠性门控与跨域不变性惩罚，按域/环境划分学习稳定外生表示，只保留对目标矩估计有益的外生变量。

- 为什么可能新：[2]做跨域扩散插补但未筛选外生变量；[29]学习潜不变因果机制但面向域适应分类，ZeroDiff则假设外生变量全部可用，缺少可靠性门控与负迁移抑制。
- 查新结论：**partially**（confidence=0.3）
- 判断依据：检索结果为空，证据不足；[2]跨域扩散插补未筛选外生变量，[29]不变因果面向域适应分类，均未覆盖ZeroDiff外生编码器前的可靠性门控与跨域不变性惩罚组合。
- 差异化建议：建议明确差异化：仅在ZeroDiff外生变量编码器前加入按域/环境划分的门控，并以目标矩估计误差和负迁移抑制为约束设计不变性惩罚，同时与[2]的无筛选插补和[29]的分类域适应做消融对比。
- 检索式与证据：
  - `all:"exogenous variable selection" AND all:"time series"`
  - `all:"domain-invariant" AND all:"exogenous" AND all:"reconstruction"`

### 候选 3：在 ZeroDiff 扩散校准阶段加入LSTM先验一致性引导与多尺度Sobolev/频率域损失：采样时用标准化动态先验做energy guidance，训练时约束一阶/二阶差分与低频重构。

- 为什么可能新：[40]将Sobolev损失用于预测；[3]研究扩散桥的确定性预测；尚无工作把LSTM动态先验一致性与Sobolev/频率约束用于零样本跨域重建的扩散校准。
- 查新结论：**partially**（confidence=0.6）
- 判断依据：论文[1]已将Sobolev损失用于时间序列预测，与候选点的Sobolev约束部分重叠；但[1]未涉及零样本跨域重建、扩散校准、LSTM先验一致性引导及频率域损失，核心组合尚未出现。
- 差异化建议：建议明确差异化：将Sobolev损失从预测任务迁移至重建任务，并强调扩散校准阶段energy guidance与LSTM动态先验一致性的联合设计，以及多尺度频率域损失在零样本跨域场景下的必要性。
- 检索式与证据：
  - `all:"Sobolev loss" AND all:"time series"`
  - `all:"diffusion" AND all:"prior consistency" AND all:"time series reconstruction"`
    - [Reconstruction-Based Sobolev Supervision for Time Series Forecasting](http://arxiv.org/abs/2612.05039v1)（2026-12-03）

## 6. 结论与建议

综合检索与 LLM 判断，建议优先考虑候选 **在 ZeroDiff 扩散校准阶段加入LSTM先验一致性引导与多尺度Sobolev/频率域损失：采样时用标准化动态先验做energy guidance，训练时约束一阶/二阶差分与低频重构。**。

> 注意：本报告基于 arXiv 公开论文检索，不构成专利法意义上的新颖性结论；正式申请专利前还需要做专利数据库检索和人工审查。LLM 的判断也可能存在遗漏，所有结论都应回到原文核对。

## 7. 局限

- 只检索 arXiv，未覆盖 Google Scholar、DBLP、Web of Science 和专利库；
- LLM 对摘要的判断可能漏掉论文细节，需要人工复核最接近的 2–3 篇；
- 检索式由 LLM 生成，可能遗漏同义词，建议人工补充 1–2 组关键词。
