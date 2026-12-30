# 候选 3 专利检索与权利要求草案

> 候选方案：在 ZeroDiff 的扩散校准阶段加入 LSTM 先验一致性引导（energy guidance），并联合多尺度 Sobolev/频率域损失，约束重建轨迹的一阶/二阶差分与低频结构。
>
> 说明：本文件是技术检索与交底草案，不构成法律意见。正式申请前须由学校知识产权办公室或专利代理机构评估新颖性、创造性和公开风险。

## 1. 要解决的技术问题

现有零样本跨域时间序列重建方法（以 ZeroDiff 为代表）存在以下问题：

1. 条件 VAE 只给出目标矩的点估计，跨域外生变量偏移时先验可能不可靠；
2. 扩散校准阶段没有显式约束去噪轨迹与 LSTM 动态先验的一致性，容易产生高频幻觉；
3. 只用扩散损失训练，缺少对一阶/二阶动态和低频结构的约束，极值容易被平滑；
4. 现有 Sobolev 约束多用于预测任务，尚未见用于零样本跨域重建的扩散校准；
5. 无测站水文场景下，目标观测完全缺失，无法用目标标签校正上述偏差。

## 2. 技术方案（S1–S7）

- **S1 数据获取**：获取目标域外生变量序列 \(X\)，目标域目标变量 \(Y\) 的观测缺失；获取源域 \((X,Y)\) 观测数据。
- **S2 矩先验**：用条件 VAE 从 \(X\) 估计目标变量的均值 \(\hat{\mu}\) 和标准差 \(\hat{\sigma}\)；VAE 损失包含重构项和 KL 项。
- **S3 动态先验**：用 LSTM 在标准化空间学习源域动态 \(f_\omega(X)\)，反归一化得到先验 \(\hat{Y}=\hat{\mu}+\hat{\sigma}\cdot f_\omega(X)\)。
- **S4 扩散校准**：构建扩散模型，以 \(\hat{Y}\) 为起点定义前向过程
  \[
  q(Y_t\mid Y,X)=\mathcal{N}\big(\sqrt{\bar{\alpha}_t}Y+(1-\sqrt{\bar{\alpha}_t})\hat{Y},\ \bar{\sigma}_t I\big),
  \]
  并通过反向过程逐步去噪。
- **S5 先验一致性引导**：在反向采样的每一步，根据当前去噪估计与 LSTM 先验 \(\hat{Y}\) 的差异构造引导项 \(g_t\)，将其加入反向均值更新，使去噪轨迹向动态先验靠拢。
- **S6 联合约束训练**：扩散模型的训练损失至少包括：
  - 加权去噪损失 \(L_{\text{diff}}\)；
  - Sobolev 约束 \(L_{\text{Sob}}\)：约束重建序列的一阶差分、二阶差分与真实序列一致；
  - 频率域约束 \(L_{\text{freq}}\)：约束低/高频分量的重构，抑制高频幻觉；
  - 先验一致性约束 \(L_{\text{prior}}\)：约束去噪估计与 \(\hat{Y}\) 的偏差。
- **S7 输出**：输出目标域重建序列，或进一步输出概率区间/置信度。

## 3. 技术效果

- 降低高频幻觉，改善极值和峰值重建；
- 在跨域外生变量缺失/噪声下保持 NSE、RMSE、CRPS 稳定；
- 比“仅扩散校准”更符合目标变量的动态结构；
- 可用于无测站流域径流重建、传感器缺失补全等场景。

## 4. 关键词表（检索用）

| 维度 | 中文关键词 | 英文关键词 |
|---|---|---|
| 任务 | 零样本、跨域、时间序列重建、时序补全、插补 | zero-shot, cross-domain, time series reconstruction, imputation |
| 方法 | 扩散模型、去噪扩散、DDPM、生成模型、扩散校准 | diffusion model, DDPM, score-based, generative model, calibration |
| 先验 | 条件 VAE、CVAE、矩估计、均值方差估计、信息先验 | conditional VAE, moment estimation, informed prior |
| 动态 | LSTM、长短期记忆、循环神经网络、动态建模 | LSTM, recurrent neural network, dynamics learning |
| 引导 | 先验一致性、能量引导、classifier guidance | prior consistency, energy guidance, classifier guidance |
| 约束 | Sobolev、索伯列夫、平滑约束、一阶差分、二阶差分、总变差 | Sobolev, smoothness, difference constraint, total variation |
| 频率 | 频率域、频域、频谱、小波、傅里叶、多尺度 | frequency domain, spectral, wavelet, Fourier, multi-scale |
| 应用 | 水文、径流、流量、无测站流域、无资料流域 | hydrology, streamflow, runoff, ungauged basin |

## 5. 检索式（可直接复制）

### CNIPA / 智慧芽 / incoPat

```text
(时序 OR 时间序列) AND (重建 OR 补全 OR 插补) AND (扩散 OR 去噪扩散 OR 生成模型) AND (先验 OR 引导)
```

```text
(LSTM OR 长短期记忆 OR 循环神经网络) AND (扩散 OR 生成模型) AND (时序 OR 时间序列) AND (先验 OR 引导)
```

```text
(Sobolev OR 索伯列夫 OR 平滑约束 OR 差分约束) AND (时序 OR 时间序列)
```

```text
(频率域 OR 频域 OR 频谱 OR 小波 OR 多尺度) AND (时序 OR 时间序列) AND (重建 OR 补全 OR 插补)
```

```text
(无测站 OR 无资料流域 OR 缺资料流域) AND (径流 OR 流量) AND (重建 OR 预测) AND (深度学习 OR 神经网络 OR 扩散)
```

### Google Patents / WIPO / Espacenet

```text
("time series" OR "temporal sequence") AND (reconstruction OR imputation) AND (diffusion OR "generative model") AND (prior OR guidance)
```

```text
(LSTM OR "long short-term memory" OR "recurrent neural network") AND diffusion AND ("time series" OR temporal) AND (prior OR guidance)
```

```text
(Sobolev OR "smoothness constraint" OR "difference constraint" OR "total variation") AND ("time series" OR temporal)
```

```text
("frequency domain" OR spectral OR wavelet OR "multi-scale") AND ("time series") AND (reconstruction OR imputation) AND diffusion
```

```text
("ungauged basin" OR "ungauged catchment" OR "data-scarce") AND (streamflow OR runoff) AND (reconstruction OR prediction) AND ("deep learning" OR diffusion)
```

## 6. 检索记录模板

| 编号 | 日期 | 数据库 | 检索式 | 字段 | 命中 | 初筛相关 | 最相关公开号 | 结论 |
|---|---|---|---|---|---:|---:|---|---|
| S01 |  | CNIPA |  | 标题/摘要/权利要求 |  |  |  |  |
| S02 |  | Google Patents |  | 全文 |  |  |  |  |
| S03 |  | WIPO |  | 全文 |  |  |  |  |
| S04 |  | Espacenet |  | 标题/摘要/权利要求 |  |  |  |  |

### 最接近专利 D1/D2 记录

- 公开号：
- 标题：
- 申请人：
- 公开日：
- 法律状态：
- 链接：
- 公开的特征（F1–F7）：
- 与候选 3 的相同点：
- 与候选 3 的不同点：
- 独立权利要求要点：
- 新颖性影响：无 / 部分 / 全部
- 创造性影响：无 / 部分 / 高

### 特征对比表

| 特征 | 候选 3 | D1 | D2 | D3 |
|---|---|---|---|---|
| F1 零样本/跨域时序重建 | ✔ |  |  |  |
| F2 条件 VAE/矩估计 | ✔ |  |  |  |
| F3 LSTM/动态建模 | ✔ |  |  |  |
| F4 扩散校准（先验起点） | ✔ |  |  |  |
| F5 先验一致性/energy guidance | ✔ |  |  |  |
| F6 Sobolev/差分/频率约束 | ✔ |  |  |  |
| F7 水文/无测站应用 | ✔ |  |  |  |

## 7. 权利要求草案（供代理机构参考）

### 权利要求 1（方法）

一种零样本跨域时间序列重建方法，其特征在于，包括：

- S1：获取目标域的外生变量序列以及源域观测数据，其中目标域的目标变量观测缺失；
- S2：基于所述外生变量序列，通过条件变分自编码器估计目标变量的矩统计量，得到均值估计和标准差估计；
- S3：基于源域观测数据训练时序动态模型，将所述均值估计和标准差估计应用于所述时序动态模型的输出，得到目标域的目标变量先验序列；
- S4：构建扩散模型，以所述先验序列为扩散过程的起点，对目标变量进行扩散校准；
- S5：在扩散反向采样过程中，根据当前去噪估计与所述先验序列之间的差异构造先验一致性引导项，并基于所述引导项更新去噪结果；
- S6：以包含 Sobolev 约束和频率域约束的损失函数训练所述扩散模型，输出目标域的重建序列。

### 权利要求 2（VAE）

根据权利要求 1 所述的方法，其特征在于，所述条件变分自编码器的损失包括：

\[
L_{\text{VAE}}=\mathbb{E}\left[\|(\mu,\sigma)-\mathrm{Dec}(z,\phi(Z))\|^2\right]+\lambda D_{\mathrm{KL}},
\]

其中 \(Z\) 为外生变量特征，\(\phi\) 为编码器，\(\mathrm{Dec}\) 为解码器。

### 权利要求 3（LSTM 与反归一化）

根据权利要求 1 所述的方法，其特征在于，所述先验序列满足：

\[
\hat{Y}=\hat{\mu}+\hat{\sigma}\cdot f_\omega(X),
\]

其中 \(f_\omega\) 为在标准化空间训练的 LSTM 动态模型。

### 权利要求 4（扩散前向）

根据权利要求 1 所述的方法，其特征在于，所述扩散过程的前向分布为：

\[
q(Y_t\mid Y,X)=\mathcal{N}\left(\sqrt{\bar{\alpha}_t}Y+(1-\sqrt{\bar{\alpha}_t})\hat{Y},\ \bar{\sigma}_t I\right).
\]

### 权利要求 5（先验一致性引导）

根据权利要求 1 所述的方法，其特征在于，所述先验一致性引导项根据当前去噪估计 \(\hat{Y}_\theta(Y_t)\) 与先验 \(\hat{Y}\) 的差异构造，包括：

\[
g_t=\nabla_{Y_t}\left\|\hat{Y}_\theta(Y_t)-\hat{Y}\right\|^2,
\]

并将 \(g_t\) 加入反向均值更新。

### 权利要求 6（Sobolev 约束）

根据权利要求 1 所述的方法，其特征在于，所述 Sobolev 约束包括对重建序列的一阶差分和二阶差分中的至少一种进行约束：

\[
L_{\text{Sob}}=\left\|D_1(\hat{Y})-D_1(Y)\right\|^2+\left\|D_2(\hat{Y})-D_2(Y)\right\|^2.
\]

### 权利要求 7（频率域约束）

根据权利要求 1 所述的方法，其特征在于，所述频率域约束包括对重建序列的低频分量和高频分量中的至少一种进行约束，所述频率域约束通过傅里叶变换、小波变换或滤波器组实现。

### 权利要求 8（moment-guided 加权）

根据权利要求 1 所述的方法，其特征在于，所述扩散模型的训练损失包括按源域 basin 与目标 basin 的矩相似度加权的去噪损失：

\[
w_k=\exp\left(-\frac{\|(\hat{\mu}_k,\hat{\sigma}_k)-(\hat{\mu}^*,\hat{\sigma}^*)\|^2}{2\tau^2}\right).
\]

### 权利要求 9（应用）

根据权利要求 1 所述的方法，其特征在于，所述时间序列为水文时间序列，所述目标域为无测站流域，所述重建序列包括径流序列。

### 权利要求 10（系统）

一种零样本跨域时间序列重建系统，其特征在于，包括处理器和存储器，所述存储器存储计算机程序，所述处理器执行所述计算机程序时实现权利要求 1–9 任一项所述的方法。

### 权利要求 11（存储介质）

一种计算机可读存储介质，其上存储有计算机程序，其特征在于，所述计算机程序被处理器执行时实现权利要求 1–9 任一项所述的方法。

## 8. 实施例与实验设计

- 数据：CAMELS 200-basin demo / 531-basin 子集；
- 目标 basin：fold 3，`01047000`；
- 基线：ZeroDiff、Cross-Domain Conditional Diffusion Imputation、SimMTM/TimeMAE；
- 指标：RMSE、NSE、CRPS、PICP、极值误差；
- 消融：
  1. 无先验引导 vs 有先验引导；
  2. 无 Sobolev vs 一阶/二阶差分；
  3. 无频率约束 vs 多尺度频率；
  4. 三者组合；
- 预期效果：NSE 提升、极值误差下降、高频幻觉减少。

## 8.5 初步公开网络检索记录（2026-12-28）

> 说明：以下为公开网络 / Google Patents 索引的初步检索，不是 CNIPA、WIPO、Espacenet 的专业检索；仅用于判断是否值得继续投入，不能据此得出新颖性结论。

| 编号 | 平台 | 检索式 | 查看结果 | 最相关文献 | 与候选 3 的关系 | 结论 |
|---|---|---|---|---|---|---|
| P01 | Google Patents（网页索引） | time series reconstruction diffusion prior LSTM | 8 | US20240395028A1（Latent diffusion model autoencoders） | 图像/生成，非时序重建 | 不构成对比文件 |
| P02 | Google Patents（网页索引） | 无测站 径流 重建 扩散 模型 | 8 | CN119647108A（河道径流遥感测量） | 水动力模型，非零样本扩散重建 | 不构成对比文件 |
| P03 | Google Patents（网页索引） | Sobolev time series reconstruction | 7 | CA3111498A1（Digital character blending） | 图像/纹理，非时序 | 不构成对比文件 |
| P04 | Google Patents（网页索引） | "zero-shot" "time series" reconstruction | 8 | US20240395028A1（Latent diffusion model autoencoders） | 扩散用于生成/恢复，非跨域零样本重建 | 不构成对比文件 |
| P05 | Google Patents（网页索引） | 无资料流域 径流 重建 深度学习 | 8 | CN114662310B（无资料小流域参数区域化） | 参数区域化，非时序扩散重建 | 不构成对比文件 |
| P06 | Google Patents（网页索引） | "informed prior" diffusion time series | 8 | US20250292092A1（Generative optimization models） | 优化先验用于生成，非时序重建 | 不构成对比文件 |

初步结论：

- 公开网络索引中**未发现同时公开 F1–F6 的专利**；
- 未发现“LSTM 先验一致性引导 + Sobolev/频率约束 + 零样本跨域时序扩散重建”的相同组合；
- 但检索深度不足，**不能据此判断新颖性**；必须在 CNIPA、WIPO、Espacenet 做专业检索，并对最接近专利做引证追踪和权利要求比对。

## 8.6 CNIPA 专业检索记录（2026-12-30）

### S01

- 数据库：CNIPA 专利检索及分析系统
- 检索式：`摘要=((时序 OR 时间序列) AND (重建 OR 补全 OR 插补) AND (扩散 OR 去噪扩散 OR 生成模型) AND (先验 OR 引导))`
- 范围：中国，发明 + 实用新型
- 命中：50 条
- 初筛相关：2 条（D1、D2）

### D1：CN123271282A

- 标题：物理先验引导生成式大模型重建地表反射率的方法及系统
- 申请人：武汉大学
- 申请日：2026-11-10
- 公开日：2026-12-11
- 法律状态：审中（实质审查生效 2026-12-29）
- 同族：无其他版本
- 链接：https://patents.google.com/patent/CN123271282A/zh

独立权利要求 1（原文）：

> 一种物理先验引导生成式大模型重建地表反射率的方法，其特征在于，包括：获取并预处理地表反射率时序数据，获得缺失掩膜；构建仅针对缺失掩膜对应的缺失区域的扩散初始状态作为扩散模型的输入，并构建扩散模型的前向加噪与反向去噪过程；以反射率观测序列、缺失掩膜以及观测元数据作为输入，通过物理先验提取器获得云退化物理先验；基于扩散模型构建时空去噪网络，采用物理引导注入器将云退化物理先验逐层注入时空去噪网络，获取预测扩散噪声并执行掩膜约束的反向去噪，最终得到完整重建序列；对时空去噪网络进行联合优化和模型推理输出时空连续、光谱一致的无缺失地表反射率重建序列。

特征对比（基于独立权利要求 1 与摘要）：

| 特征 | 候选 3 | D1 | 判断 |
|---|---|---|---|
| F1 零样本/跨域时序重建 | 目标域无目标观测，仅有外生变量 | 缺失区域重建，目标域仍有观测 | D1 未公开 F1 |
| F2 条件 VAE/矩估计 | 条件 VAE 估计目标矩 | 物理先验提取器，未限定 VAE/矩估计 | D1 未公开 F2 |
| F3 LSTM/动态建模 | LSTM 在标准化空间学动态 | 时空去噪网络，未限定 LSTM；仅背景列举 RNN | D1 未公开 F3 |
| F4 扩散校准（先验起点） | 以 LSTM 先验序列为扩散起点 | 缺失区域扩散初始状态 + 物理先验 | 部分重叠 |
| F5 先验一致性/energy guidance | LSTM 先验一致性引导 | 物理先验逐层注入去噪网络 | 部分重叠 |
| F6 Sobolev/差分/频率约束 | 一阶/二阶差分 + 频率约束 | 未涉及 | D1 未公开 F6 |
| F7 水文/无测站应用 | 无测站径流重建 | 遥感地表反射率 | D1 未公开 F7 |

全文文本关键词核查（2026-12-30）：

- `LSTM`、`长短期记忆`、`频率`、`频域`、`小波`、`傅里叶`、`Sobolev`、`索伯列夫`、`差分`、`水文`、`径流`、`无测站`：**均无命中**；
- 仅 `循环神经网络` 在背景技术列举中出现（与 CNN、U-Net、Transformer、GAN、扩散模型并列），未具体实现 LSTM 先验；
- `平滑` 出现在对现有方法“假设地表空间变化平滑”的批评，不是 Sobolev/时序差分约束。

结论：

- D1 属于**弱对比文件**：只覆盖“先验引导 + 扩散 + 时序重建”的上位概念；
- 不覆盖 F2（条件 VAE 矩估计）、F3（LSTM 先验）、F6（Sobolev/频率约束）、F7（水文/无测站）；
- 对创造性有一般性影响，但不足以否定候选 3 的完整组合；
- 仍需 A/B/C 检索其他专利，尤其是水文、LSTM、Sobolev 方向；
- 建议在独立权利要求 1 中明确“目标域与源域为不同域，且目标域完全没有目标变量观测”，以区别于 D1 的“缺失区域重建”。

### D2：CN123071374A

- 标题：一种基于变分扩散模型的雷达点云轮廓重建方法
- 申请人：应急管理部沈阳消防研究所
- 公开日：2026-10-13
- 结论：雷达点云轮廓重建，不是时序重建；不构成对比文件。

### 待补检索

- 检索 A：`(时序/时间序列) AND (重建/补全/插补) AND (扩散/生成模型) AND (先验/引导) AND (水文/径流/无测站/流量)`
- 检索 B：`(LSTM/长短期记忆/循环神经网络) AND (扩散/生成模型) AND (时序/时间序列) AND (先验/引导)`
- 检索 C：`(Sobolev/索伯列夫/平滑约束/差分约束) AND (时序/时间序列)`

## 9. 三性初步评估（待填）

- 新颖性：是否有一篇专利同时公开 F1–F6？最接近的 D1/D2 是什么？还差哪些特征？
- 创造性：D1+D2 的组合是否显而易见？候选 3 的技术效果是否超出简单叠加？
- 实用性：能否在无测站流域部署？是否有可量化效果？

## 10. 公开风险与下一步

- 候选 3 已在公开 `report.md` 第 6.4 节描述，可能构成现有技术；
- 申请前不要再公开代码细节、实验配置、权利要求级方案；
- 先找学校知识产权办公室/专利代理机构评估已公开内容；
- 完成检索记录后，把结论补回 `report.md` 第 6.4 节；
- 如确认可申请，按“先申请、后发表”的顺序推进。
