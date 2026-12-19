# ZeroDiff 课程报告

> 课程：人工智能开源软件开发与管理
>
> 项目：ZeroDiff: Zero-Shot Time Series Reconstruction via Informed-Prior Diffusion
>
> 会议：ICML 2026（CCF-A 类会议）
>
> 官方代码：https://github.com/YingdaFan/ZeroDiff-ICML2026
>
> 个人 Fork：https://github.com/kurum1-vv/ZeroDiff-ICML2026

## 0. 选题合规证据

| 条件 | 本项目情况 | 证据 |
|---|---|---|
| 对应论文为 CCF-A 类 | ICML 2026，2026 第七版目录人工智能分表序号 6，A 类会议 | `evidence/03_ccf_icml_a.png` |
| 代码发布在 12 个月内 | 官方仓库创建于 2026-01-29 | `evidence/02_github_created_at.png` |
| 未被本届/历届同学选择 | 已在腾讯文档登记表确认并登记 | 登记表记录 |

![arXiv 页面：ICML 2026 与 PMLR 306](evidence/01_arxiv_icml2026.png)

![GitHub API：官方仓库创建时间 2026-01-29](evidence/02_github_created_at.png)

![CCF 2026 第七版目录：ICML 为 A 类，序号 6](evidence/03_ccf_icml_a.png)

## 1. 论文总结

### 1.1 研究问题

时间序列建模通常依赖目标变量的观测值，但在实际场景中，很多区域或领域只有外生变量（气象、地形等），目标观测（如径流）完全缺失。论文将这一问题定义为 **零样本跨域时间序列重建**：模型只能在有目标观测的域上训练，却要重建从未观测过目标变量的域。

直接把外生变量映射到目标变量并不可行：缺少目标信号时，模型难以学到目标本身的动态，预测往往过于平滑，并系统性低估极值。论文要解决的核心困难是：**在没有目标观测的情况下，如何构造可靠的先验，并对重建误差进行校准**。

### 1.2 论文创新点

论文的主要贡献可以概括为三点：

1. **提出新任务**：零样本跨域时间序列重建，区别于传统的预测、插补和域适应。
2. **基于外生变量的 informed prior**：用条件 VAE 从外生变量估计目标的矩信息，再用 LSTM 在归一化空间学习动态并生成先验预测。
3. **扩散校准**：在先验基础上训练非平稳扩散模型，并用 moment-guided loss 对重建误差进行校准，从而得到概率化的重建结果。

### 1.3 方法流程图

```mermaid
flowchart LR
    X["外生变量 X"] --> VAE["条件 VAE 矩估计"]
    VAE --> LSTM["LSTM 先验预测"]
    LSTM --> DIFF["扩散校准"]
    DIFF --> Y["目标序列重建 Y"]

    style VAE fill:#fff3cd,stroke:#d39e00,stroke-width:2px
    style LSTM fill:#fff3cd,stroke:#d39e00,stroke-width:2px
    style DIFF fill:#d1ecf1,stroke:#0c5460,stroke-width:2px
```

> 图中高亮环节为论文创新点所在位置：先用外生变量构造 informed prior，再通过扩散模型校准重建误差。

## 2. 论文公式与代码对照表

> 说明：公式编号以论文 PDF 为准；行号在完成代码注释后统一更新。

| 编号 | 公式/含义 | 代码文件 | 函数/位置 | 行号 |
|---|---|---|---|---|
| (1) | 标准扩散前向（无先验） | `imputation/diffusion/src/layer/nsdiff_utils.py` | `q_sample` | 106 |
| (2) | informed-prior 前向（带先验 Ŷ） | `imputation/diffusion/src/layer/nsdiff_utils.py` | `q_sample` | 106 |
| (3) | 矩估计 (μ_k, σ_k) = h(Z^(k)) | `imputation/spatial_extrapolation/vae_ablation_7_res.py` | `ConditionalBasinVAE.decode` | 341（定义 315-329） |
| (4) | VAE 损失 L_VAE = 重构项 + λ·KL | `imputation/spatial_extrapolation/vae_ablation_7_res.py` | `vae_loss` | 394、399、402 |
| (5) | 未观测 basin 的矩预测 | `imputation/spatial_extrapolation/vae_ablation_7_res.py` | `predict_new_basin` | 366-367 |
| (6) | 动力学学习（代码用 masked RMSE 实现） | `imputation/lstm/base.py`；`imputation/lstm/torch_utils.py` | `train_torch` / `train_loop` | 77；30 |
| (7) | 观测 basin 的先验构造 Ŷ = μ̂ + σ̂·f_ω(X) | `imputation/lstm/fill_prepped_npz_raw.py` | `fill_partition_raw` | 66 |
| (8) | 未观测 basin 的先验构造（使用 VAE 预测的 μ̂、σ̂） | `imputation/lstm/fill_prepped_npz_raw.py` | `fill_partition_raw` | 66 |
| (9) | informed-prior 前向（校准起点） | `imputation/diffusion/src/layer/nsdiff_utils.py` | `q_sample` | 106 |
| (10) | 反向 posterior mean μ_{t-1} | `imputation/diffusion/src/layer/nsdiff_utils.py` | `p_sample` | 154 |
| (11) | Y_0 重参数化 | `imputation/diffusion/src/layer/nsdiff_utils.py` | `p_sample` | 150 |
| (12) | moment-guided 权重 w_k | `imputation/diffusion/src/experiments/diffcal_gx_enc.py` | `BalanceLossWeighter.compute_weights` | 129 |
| (13) | 加权去噪损失 | `imputation/diffusion/src/experiments/diffcal_gx_enc.py` | `_process_train_batch` | 413、427 |
| (14) | 双向去噪器 ε_θ | `imputation/diffusion/src/models/NsDiff.py`；`imputation/diffusion/src/layer/denoise.py` | `NsDiff.forward`；`ConditionalGuidedModel.forward` | 208；213 |

> 说明：Stage 2 的代码损失在 Eq. (13) 的 ε-MSE 加权主体之外，还包含方差项（KL）和先验重构项，见 `diffcal_gx_enc.py` 第 396、413-435 行。

## 3. 安装、数据、依赖与运行命令

### 3.1 实验环境

- 操作系统：Ubuntu（实验室服务器）
- GPU：NVIDIA GeForce RTX 4090 24GB
- Python：3.10.22（conda）
- PyTorch：2.5.1 + CUDA 12.4
- numpy：1.26.4；pandas：2.3.3；torchmetrics：1.1.1

### 3.2 安装步骤

```bash
conda create -n zerodiff python=3.10 -y
conda activate zerodiff

pip install torch==2.5.1 torchvision==0.20.1 \
  --index-url https://download.pytorch.org/whl/cu124

pip install "numpy==1.26.4"
pip install -r requirements.txt

# 原 requirements.txt 缺失的依赖
pip install pyarrow CRPS

# CRPS 可能把 numpy 升到 2.x，锁回 1.26.4
pip install "numpy==1.26.4"
```

发现并修复的问题：

- `requirements.txt` 未包含 `pyarrow`，导致 `pandas.read_parquet` 无法读取 demo 数据；
- `requirements.txt` 未包含 `CRPS`，而 `imputation/diffusion/src/metrics/CRPS.py` 直接 `import CRPS.CRPS`，Stage 2 会在导入阶段失败。

### 3.3 数据准备

- 仓库自带 200-basin demo 数据：`denormalized_camels_data_time.parquet`；
- 论文完整实验使用 CAMELS 531-basin 子集，本报告使用 demo 子集完成单折复现；
- 数据无需额外下载即可运行单折。

### 3.4 运行命令

```bash
cd imputation
CUDA_VISIBLE_DEVICES=0 bash run_gx_enc.sh diffcal 200 3 3 \
  2>&1 | tee ../logs/run_fold3.log
```

本次实际运行时，Stage 1 完成后 Stage 2 因缺少 `CRPS` 失败；补装后单独重跑 Stage 2：

```bash
cd imputation
CUDA_VISIBLE_DEVICES=0 bash diffusion/scripts/CAMELS/run_gx_enc_stage2.sh \
  diffcal 01047000 2>&1 | tee ../logs/stage2_fold3.log
```

## 4. 测试/运行结果截图

### 4.1 实验设置

- 数据：CAMELS 200-basin demo 子集
- 协议：leave-one-basin-out，fold 3，目标 basin `01047000`
- Stage 1：LSTM 先验；Stage 2：扩散校准，200 epochs
- 样本数 2600，basin 数 200，时间窗口数 13

### 4.2 指标（TRN，原始尺度）

| 指标 | 数值 |
|---|---:|
| Overall RMSE | 1.6428 |
| N-RMSE | 0.009528 |
| N-MAE | 0.7377 |
| NSE | 0.616807 |
| R² | 0.648846 |

### 4.3 预测 vs 观测

![预测 vs 观测](docs/figures/pred_vs_obs_trn.png)

### 4.4 运行日志

- [Stage 2 日志](docs/logs/stage2_fold3.log)

> 说明：本报告完成的是 demo 子集上的单折复现，用于验证环境、流程与指标计算；论文完整结果需要在 531-basin 子集上跑 100 个测试折，未在本次作业中全量复现。

## 5. 论文公式对应的代码注释

已在公式实现处添加行内注释，具体映射见第 2 节。涉及文件：

- `imputation/spatial_extrapolation/vae_ablation_7_res.py`：Eq. (3)(4)(5)
- `imputation/lstm/fill_prepped_npz_raw.py`：Eq. (7)(8)
- `imputation/lstm/base.py`：Eq. (6)
- `imputation/diffusion/src/layer/nsdiff_utils.py`：Eq. (1)(2)(9)(10)(11)
- `imputation/diffusion/src/models/NsDiff.py`：Eq. (14)
- `imputation/diffusion/src/layer/denoise.py`：Eq. (14)
- `imputation/diffusion/src/experiments/diffcal_gx_enc.py`：Eq. (9)(12)(13)

提交记录：见仓库 commit `docs: annotate paper equations in code`。

## 6. 相关工作检索 Agent 与查新报告

待补：

- Agent 代码位置；
- 检索式与数据源；
- 相关工作表；
- 候选创新点；
- 查新结论与证据。

## 7. 参考文献

1. Fan, Y., Lu, D., Jia, X. ZeroDiff: Zero-Shot Time Series Reconstruction via Informed-Prior Diffusion. ICML 2026, PMLR 306:28802-28823.
2. arXiv:2609.37078. https://arxiv.org/abs/2609.37078
3. PMLR 306. https://proceedings.mlr.press/v306/fan26d.html
4. 中国计算机学会推荐国际学术会议和期刊目录（2026）. https://ccf.atom.im/
