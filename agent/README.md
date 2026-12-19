# ZeroDiff Research Agent

一个最小可用的“相关工作检索 + 创新点查新”Agent，用于课程作业第 2 项（30 分）。

## 功能

1. 用 arXiv API 检索研究领域的相关工作；
2. 调用 OpenAI 兼容接口的 LLM，对论文分组、总结研究空白；
3. 让 LLM 提出 3 个可落地到代码/实验的候选创新点；
4. 针对每个候选点生成检索式，再次检索 arXiv；
5. 让 LLM 根据检索结果判断该点是否已被人做过；
6. 输出 Markdown 查新报告和原始 JSON 证据。

## 安装

```powershell
python -m pip install -r agent/requirements.txt
```

## 配置 API

不要把 key 写进代码。用环境变量：

```powershell
$env:LLM_URL="http://116.56.241.53:9123/v1/chat/completions"
$env:LLM_MODEL="aigdut"
$env:LLM_API_KEY="你的 key"
```

也可以复制 `agent/.env.example` 为 `agent/.env` 后自行加载，但 `.env` 已被 `.gitignore` 忽略。

## 运行

在仓库根目录：

```powershell
python agent/zero_agent.py `
  --topic "zero-shot cross-domain time series reconstruction" `
  --max-results 8 `
  --out docs/novelty_report.md
```

自定义检索式：

```powershell
python agent/zero_agent.py `
  --topic "zero-shot cross-domain time series reconstruction" `
  --seed-query 'all:"zero-shot time series reconstruction"' `
  --seed-query 'all:"informed prior diffusion time series"'
```

## 输出

- `docs/novelty_report.md`：查新报告（推荐提交到仓库）；
- `agent/output/run_*.json`：原始检索结果与 LLM 判断（已在 `.gitignore` 中，不提交）。

## 局限

- 只检索 arXiv，未覆盖 Google Scholar、DBLP、Web of Science 和专利库；
- LLM 对摘要的判断可能遗漏论文细节，需要人工复核最接近的 2–3 篇；
- 检索式由 LLM 生成，建议人工补充同义词和专利关键词。
