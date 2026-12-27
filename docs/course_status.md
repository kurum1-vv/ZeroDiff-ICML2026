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

- [ ] **PPT**：`docs/ZeroDiff_course_presentation.pptx` 已有 12 页初稿，**姓名/学号未填**
  - 课程第 9 项明确要求“论文汇报 ppt”，PPT 本身是必要交付物
  - 但课程**没有明确要求 PPT 必须推送到 GitHub**；提交渠道以老师/课程平台为准
  - 已决定不放在 GitHub：PPT 与生成脚本从当前仓库移除，仅本地保留，按老师要求渠道提交
- [ ] **课内答辩**：5 分钟讲稿 + 常见问答，尚未准备
- [ ] **MindSpore 实习加分（+5）**：未申请（可选，但建议尽早）
- [ ] **最终提交**：未提交，截止 1 月 20 日 24:00

## Git 状态

- PPT 与生成脚本已从当前 Git 索引移除，改为本地保留（`.gitignore` 已忽略）；
- 本次提交推送后，`origin/main` 的最新树中将不再包含 PPT；
- 注意：历史提交中仍保留该文件；如果目的是彻底消除公开记录，需要重写 Git 历史或联系 GitHub，单次删除不够。

## 备注

- `report.md` 第 8 节已改为文字说明，不再链接公开仓库中的 PPT。
- PPT 中包含候选 3 的专利化论证；`report.md` 已经公开描述该思路。如果担心专利公开风险，先做专利检索/交底评估，但不要因此漏交课程第 9 项。
- 下一步：补姓名/学号 → 按老师要求渠道提交；是否推送 GitHub 是可选项。
