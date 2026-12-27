# 课程任务状态

> 更新时间：2026-12-28

## 已完成

- 选题合规：ZeroDiff（ICML 2026，CCF-A），代码仓库 2026-01-29，已登记
- `report.md` 主体：论文总结、方法流程图、公式—代码对照、安装/数据/运行、单折结果、代码注释、Agent 查新
- 三张证据图：`evidence/01_arxiv_icml2026.png`、`02_github_created_at.png`、`03_ccf_icml_a.png`
- 代码注释：Eq. (1)–(14) 已加到对应实现处
- 单折复现：CAMELS 200-basin demo，fold 3，NSE 0.6168、R² 0.6488
- Agent：`agent/zero_agent.py`，48 篇 arXiv 论文、3 个候选创新点、查新报告 `docs/novelty_report.md`
- 专利检索：模板、检索式、权利要求草案、初步公开网络检索记录 `docs/patent_search.md`

## 待完成

- [ ] **PPT**：`docs/ZeroDiff_course_presentation.pptx` 已有 12 页初稿，但**姓名/学号未填**，**尚未推送到 GitHub**
  - 课程第 9 项明确要求“论文汇报 ppt”
  - 第 10 项课内答辩也要用
  - 结论：**属于必要项**，不是可选
- [ ] **课内答辩**：5 分钟讲稿 + 常见问答，尚未准备
- [ ] **MindSpore 实习加分（+5）**：未申请（可选，但建议尽早）
- [ ] **最终提交**：未提交，截止 1 月 20 日 24:00

## Git 状态

本地 `main` 领先 `origin/main` **3 个提交**，均未推送：

1. `d85ef32` feat(ppt): add course presentation draft
2. `27eb842` docs: add patent search template and claim draft
3. `c8389d2` docs: add preliminary patent search records

推送时会一起上传；如果只想先推 PPT，需要额外的 cherry-pick/rebase，通常没必要。

## 备注

- `report.md` 第 8 节已经链接到 PPT；PPT 未推送时，GitHub 上这个链接会失效。
- PPT 中包含候选 3 的专利化论证；`report.md` 已经公开描述该思路。如果担心专利公开风险，先做专利检索/交底评估，但不要因此漏交课程第 9 项。
