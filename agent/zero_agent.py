#!/usr/bin/env python3
"""
ZeroDiff Research Agent
=======================

一个最小可用的“相关工作检索 + 创新点查新”Agent：

1. 用 arXiv API 检索指定研究领域的相关工作；
2. 调用 OpenAI 兼容接口的 LLM 对论文分组、总结研究空白；
3. 让 LLM 提出 3 个候选创新点；
4. 针对每个候选创新点生成检索式，再次检索 arXiv；
5. 让 LLM 根据检索结果判断该创新点是否已被人做过；
6. 输出 Markdown 查新报告，并保存原始 JSON 证据。

用法（PowerShell）：
    $env:LLM_URL="http://116.56.241.53:9123/v1/chat/completions"
    $env:LLM_MODEL="aigdut"
    $env:LLM_API_KEY="你的 key"
    python agent/zero_agent.py --topic "zero-shot cross-domain time series reconstruction"

注意：API key 只从环境变量读取，不要写进代码或提交到仓库。
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime
from typing import Any

import requests
import xml.etree.ElementTree as ET

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ARXIV_API = "https://export.arxiv.org/api/query"
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV = "{http://arxiv.org/schemas/atom}"

DEFAULT_LLM_URL = "http://116.56.241.53:9123/v1/chat/completions"
DEFAULT_MODEL = "aigdut"


def log(msg: str) -> None:
    print(f"[agent] {msg}", flush=True)


def llm_chat(messages: list[dict[str, str]], temperature: float = 0.2,
             max_tokens: int = 2500, retries: int = 3) -> str:
    """调用 OpenAI 兼容的 /v1/chat/completions 接口。"""
    url = os.environ.get("LLM_URL", DEFAULT_LLM_URL)
    key = os.environ.get("LLM_API_KEY", "").strip()
    if not key:
        raise SystemExit("请先设置环境变量 LLM_API_KEY，例如：$env:LLM_API_KEY=\"...\"")
    model = os.environ.get("LLM_MODEL", DEFAULT_MODEL)

    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False,
    }
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {key}",
    }

    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            r = requests.post(url, headers=headers, json=payload, timeout=180)
            if r.status_code != 200:
                raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
            data = r.json()
            return data["choices"][0]["message"]["content"]
        except Exception as exc:  # noqa: BLE001
            last_err = exc
            log(f"LLM 调用失败（第 {attempt}/{retries} 次）：{exc}")
            if attempt < retries:
                time.sleep(3 * attempt)
    raise RuntimeError(f"LLM 调用失败：{last_err}")


def normalize_query(query: str) -> str:
    """把普通查询补成 arXiv 的 all:\"...\" 形式。"""
    q = " ".join(query.strip().split())
    if not q:
        return 'all:"time series"'
    first = q.split(" ", 1)[0]
    if ":" in first:
        return q
    return f'all:"{q}"'


def search_arxiv(query: str, max_results: int = 8, retries: int = 3) -> list[dict[str, Any]]:
    """调用 arXiv API，返回论文列表。"""
    params = {
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance",
        "sortOrder": "descending",
    }
    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            r = requests.get(
                ARXIV_API,
                params=params,
                timeout=60,
                headers={"User-Agent": "ZeroDiff-Research-Agent/1.0"},
            )
            if r.status_code != 200:
                raise RuntimeError(f"HTTP {r.status_code}")
            root = ET.fromstring(r.text)
            papers: list[dict[str, Any]] = []
            for entry in root.findall(ATOM + "entry"):
                title = " ".join((entry.findtext(ATOM + "title") or "").split())
                abstract = " ".join((entry.findtext(ATOM + "summary") or "").split())
                link = (entry.findtext(ATOM + "id") or "").strip()
                published = (entry.findtext(ATOM + "published") or "")[:10]
                authors = [
                    (a.findtext(ATOM + "name") or "").strip()
                    for a in entry.findall(ATOM + "author")
                ]
                comment = " ".join((entry.findtext(ARXIV + "comment") or "").split())
                if title and link:
                    papers.append({
                        "title": title,
                        "abstract": abstract,
                        "link": link,
                        "published": published,
                        "authors": authors[:4],
                        "comment": comment,
                    })
            return papers
        except Exception as exc:  # noqa: BLE001
            last_err = exc
            log(f"arXiv 检索失败（第 {attempt}/{retries} 次）：{exc}")
            if attempt < retries:
                time.sleep(5 * attempt)
    log(f"arXiv 检索最终失败：{last_err}")
    return []


def dedupe_papers(papers: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    out: list[dict[str, Any]] = []
    for p in papers:
        key = re.sub(r"\W+", " ", p["title"].lower()).strip()
        if key in seen:
            continue
        seen.add(key)
        out.append(p)
    return out


def parse_json(text: str) -> dict[str, Any]:
    """尽量从 LLM 输出中解析 JSON，容忍 ```json 代码围栏和尾逗号。"""
    raw = text.strip()
    raw = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.I)
    raw = re.sub(r"\s*```$", "", raw)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        pass

    start, end = raw.find("{"), raw.rfind("}")
    if start >= 0 and end > start:
        candidate = raw[start:end + 1]
        try:
            return json.loads(candidate)
        except json.JSONDecodeError:
            fixed = re.sub(r",\s*([}\]])", r"\1", candidate)
            return json.loads(fixed)
    raise ValueError("LLM 没有返回可解析的 JSON")


def default_queries(topic: str) -> list[str]:
    """当 LLM 规划失败时使用的宽检索式。"""
    return [
        'all:"zero-shot" AND all:"time series"',
        'all:"time series" AND all:reconstruction',
        'all:"cross-domain" AND all:"time series"',
        'all:diffusion AND all:"time series"',
        'all:streamflow AND all:reconstruction',
        'all:hydrology AND all:"deep learning"',
    ]


QUERY_SYSTEM = """你是一个科研检索专家。你要把研究主题拆成若干条互补的 arXiv 检索式。
只输出合法 JSON，不要输出代码围栏或解释。"""

QUERY_USER = """研究主题：{topic}

请生成 5 条 arXiv 检索式，要求：
1. 覆盖三类：宽泛领域词、方法词、应用/数据词；
2. 使用 arXiv 语法，例如 all:"zero-shot" AND all:"time series"；
3. 不要只用一条很长的精确短语（容易 0 命中）；
4. 英文检索。

输出 JSON：
{{"queries": ["all:... AND all:...", "..."]}}
只输出 JSON。"""


def plan_queries(topic: str) -> list[str]:
    """让 LLM 生成一组合适的 arXiv 检索式，失败时回退到默认检索式。"""
    try:
        raw = llm_chat(
            [
                {"role": "system", "content": QUERY_SYSTEM},
                {"role": "user", "content": QUERY_USER.format(topic=topic)},
            ],
            temperature=0.1,
            max_tokens=800,
        )
        data = parse_json(raw)
        queries = [
            normalize_query(q)
            for q in data.get("queries", [])
            if isinstance(q, str) and q.strip()
        ]
        if queries:
            return queries[:6]
    except Exception as exc:  # noqa: BLE001
        log(f"检索式规划失败，使用默认检索式：{exc}")
    return default_queries(topic)


def format_papers(papers: list[dict[str, Any]], max_abstract: int = 450) -> str:
    lines = []
    for i, p in enumerate(papers, 1):
        abstract = p["abstract"][:max_abstract]
        lines.append(
            f"[{i}] {p['title']} ({p['published']})\n"
            f"    comment: {p['comment'][:160]}\n"
            f"    link: {p['link']}\n"
            f"    abstract: {abstract}"
        )
    return "\n\n".join(lines)


STAGE1_SYSTEM = """你是一个严谨的科研调研助手。你的任务是基于给定的 arXiv 论文列表，
梳理研究现状、指出尚未解决的空白，并提出可落地到代码/实验的候选创新点。
你必须只输出合法 JSON，不要输出 Markdown 代码围栏或额外解释。"""

STAGE1_USER = """研究主题：{topic}

所选项目：ZeroDiff: Zero-Shot Time Series Reconstruction via Informed-Prior Diffusion（ICML 2026）。
它的核心做法是：条件 VAE 从外生变量估计目标矩 → LSTM 在标准化空间学习动态 → 扩散模型校准重建。
候选创新点必须是对 ZeroDiff 的具体改进或扩展（能落到代码、跑实验），
不要泛泛地提“掩码重建/对比学习/换 backbone”这类与时序大领域相关但与 ZeroDiff 关系不大的方向。

下面是 arXiv 检索到的论文（编号仅用于引用）：
{papers}

请输出如下 JSON：
{{
  "field_summary": "用 150 字以内总结该领域在做什么、主流方法是什么",
  "categories": [
    {{"name": "方向名", "paper_ids": [1, 2], "summary": "该方向一句话总结"}}
  ],
  "gaps": ["仍然没有解决的空白 1", "空白 2", "空白 3"],
  "candidates": [
    {{
      "idea": "一句话描述一个具体的改进点（要能写代码、跑实验）",
      "why_novel": "与上面论文的差异，说明为什么可能没人做过",
      "search_queries": ["all:\\"...\\"", "all:\\"...\\""]
    }}
  ]
}}

要求：
1. candidates 恰好 3 个；
2. 每个 candidate 的 search_queries 给 2 条英文 arXiv 检索式；
3. 不要提出“换数据集/调参/换 backbone”这类缺乏新意的点；
4. 只输出 JSON。"""


STAGE2_SYSTEM = """你是一个严格的查新审稿人。你要判断一个候选创新点是否已经被给定论文做过。
判断标准：
- already_done：相同问题 + 相同核心方法已经被明确实现；
- partially：问题或方法有一半重叠，但核心组合尚未出现；
- novel：检索结果中没有发现相同的问题-方法组合。
你必须只输出合法 JSON，不要输出额外解释。"""

STAGE2_USER = """研究主题：{topic}

候选创新点：
{idea}

提出该点的理由：
{why_novel}

针对该点检索到的论文：
{papers}

请判断该候选点的新颖性，并输出 JSON：
{{
  "verdict": "novel|partially|already_done",
  "confidence": 0.0,
  "closest_paper_ids": [1, 2],
  "reasoning": "用 100 字以内说明判断依据，必须引用上面的论文编号",
  "refinement": "如果只是 partially，给出一个更具体的差异化建议；否则留空"
}}

注意：如果检索结果为空，或没有一篇直接相关的论文，不要给出 novel 的高置信度；
verdict 最多为 partially，confidence 不超过 0.4，并在 reasoning 中说明“检索证据不足”。
只输出 JSON。"""


def propose_candidates(topic: str, papers: list[dict[str, Any]],
                       retry: bool = True) -> dict[str, Any]:
    user = STAGE1_USER.format(topic=topic, papers=format_papers(papers))
    raw = llm_chat([
        {"role": "system", "content": STAGE1_SYSTEM},
        {"role": "user", "content": user},
    ], max_tokens=4000)
    try:
        return parse_json(raw)
    except Exception:
        os.makedirs("agent/output", exist_ok=True)
        with open("agent/output/stage1_raw.txt", "w", encoding="utf-8") as f:
            f.write(raw)
        log("第一次 JSON 解析失败，原始输出已保存到 agent/output/stage1_raw.txt")
        log("原始输出前 600 字：" + raw[:600].replace("\n", " "))
        if not retry:
            raise
        log("要求模型重排为合法 JSON")
        raw2 = llm_chat([
            {"role": "system", "content": "你是一个 JSON 修复器。只输出合法 JSON。"},
            {"role": "user", "content": "把下面的内容重新输出为合法 JSON，不要改变含义：\n\n" + raw},
        ], max_tokens=4000)
        try:
            return parse_json(raw2)
        except Exception:
            with open("agent/output/stage1_raw_retry.txt", "w", encoding="utf-8") as f:
                f.write(raw2)
            log("重排后仍无法解析，已保存 agent/output/stage1_raw_retry.txt")
            raise


def check_candidate(topic: str, candidate: dict[str, Any],
                    per_query: int = 5) -> dict[str, Any]:
    queries = [normalize_query(q) for q in candidate.get("search_queries", [])][:3]
    if not queries:
        queries = [normalize_query(candidate["idea"])]

    evidence: list[dict[str, Any]] = []
    for q in queries:
        log(f"查新检索：{q}")
        found = search_arxiv(q, max_results=per_query)
        for p in found:
            p["query"] = q
        evidence.extend(found)
        time.sleep(3)  # arXiv 建议的请求间隔

    evidence = dedupe_papers(evidence)[:10]
    user = STAGE2_USER.format(
        topic=topic,
        idea=candidate.get("idea", ""),
        why_novel=candidate.get("why_novel", ""),
        papers=format_papers(evidence) if evidence else "（没有检索到相关论文）",
    )
    raw = llm_chat([
        {"role": "system", "content": STAGE2_SYSTEM},
        {"role": "user", "content": user},
    ])
    try:
        verdict = parse_json(raw)
    except Exception:
        log("查新 JSON 解析失败，使用保守默认值")
        verdict = {
            "verdict": "partially",
            "confidence": 0.3,
            "closest_paper_ids": [],
            "reasoning": "模型未返回合法 JSON，需要人工复核。",
            "refinement": "",
        }

    return {
        "candidate": candidate,
        "queries": queries,
        "evidence": evidence,
        "verdict": verdict,
    }


def paper_by_id(papers: list[dict[str, Any]], idx: int) -> dict[str, Any] | None:
    if 1 <= idx <= len(papers):
        return papers[idx - 1]
    return None


def write_report(topic: str, queries: list[str], papers: list[dict[str, Any]],
                 plan: dict[str, Any], checks: list[dict[str, Any]],
                 out_path: str) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines: list[str] = []
    lines.append("# ZeroDiff 相关工作检索与创新点查新报告\n")
    lines.append(f"- 研究主题：**{topic}**")
    lines.append(f"- 生成时间：{now}")
    lines.append("- 数据源：arXiv API")
    lines.append("- Agent：`agent/zero_agent.py`（LLM：DeepSeek V4.1 Flash，OpenAI 兼容接口）\n")

    lines.append("## 1. 检索策略\n")
    lines.append("| # | 检索式 | 命中数 |")
    lines.append("|---|---|---:|")
    for i, q in enumerate(queries, 1):
        count = len([p for p in papers if p.get("_query") == q])
        lines.append(f"| {i} | `{q}` | {count} |")
    lines.append("")

    lines.append("## 2. 领域总结\n")
    lines.append(plan.get("field_summary", "（模型未返回）") + "\n")

    lines.append("## 3. 相关工作分组\n")
    for cat in plan.get("categories", []):
        lines.append(f"### {cat.get('name', '未命名方向')}\n")
        lines.append(cat.get("summary", "") + "\n")
        for pid in cat.get("paper_ids", []):
            p = paper_by_id(papers, int(pid))
            if p:
                lines.append(f"- [{p['title']}]({p['link']})（{p['published']}）")
        lines.append("")

    lines.append("## 4. 研究空白\n")
    for gap in plan.get("gaps", []):
        lines.append(f"- {gap}")
    lines.append("")

    lines.append("## 5. 候选创新点与查新结论\n")
    lines.append("| # | 候选创新点 | 结论 | 置信度 | 最接近论文 |")
    lines.append("|---|---|---|---:|---|")
    for i, chk in enumerate(checks, 1):
        c = chk["candidate"]
        v = chk["verdict"]
        closest = []
        for pid in v.get("closest_paper_ids", []) or []:
            p = paper_by_id(chk["evidence"], int(pid))
            if p:
                closest.append(p["title"])
        lines.append(
            f"| {i} | {c.get('idea', '')} | **{v.get('verdict', '?')}** | "
            f"{v.get('confidence', 0)} | {'；'.join(closest) if closest else '—'} |"
        )
    lines.append("")

    for i, chk in enumerate(checks, 1):
        c = chk["candidate"]
        v = chk["verdict"]
        lines.append(f"### 候选 {i}：{c.get('idea', '')}\n")
        lines.append(f"- 为什么可能新：{c.get('why_novel', '')}")
        lines.append(f"- 查新结论：**{v.get('verdict', '?')}**（confidence={v.get('confidence', 0)}）")
        lines.append(f"- 判断依据：{v.get('reasoning', '')}")
        if v.get("refinement"):
            lines.append(f"- 差异化建议：{v['refinement']}")
        lines.append("- 检索式与证据：")
        for q in chk["queries"]:
            lines.append(f"  - `{q}`")
        for p in chk["evidence"][:8]:
            lines.append(f"    - [{p['title']}]({p['link']})（{p['published']}）")
        lines.append("")

    lines.append("## 6. 结论与建议\n")
    if checks:
        best = max(checks, key=lambda x: (x["verdict"].get("verdict") == "novel",
                                          x["verdict"].get("confidence", 0)))
        lines.append(
            f"综合检索与 LLM 判断，建议优先考虑候选 **{best['candidate'].get('idea', '')}**。\n"
        )
    lines.append(
        "> 注意：本报告基于 arXiv 公开论文检索，不构成专利法意义上的新颖性结论；"
        "正式申请专利前还需要做专利数据库检索和人工审查。LLM 的判断也可能存在遗漏，"
        "所有结论都应回到原文核对。\n"
    )

    lines.append("## 7. 局限\n")
    lines.append("- 只检索 arXiv，未覆盖 Google Scholar、DBLP、Web of Science 和专利库；")
    lines.append("- LLM 对摘要的判断可能漏掉论文细节，需要人工复核最接近的 2–3 篇；")
    lines.append("- 检索式由 LLM 生成，可能遗漏同义词，建议人工补充 1–2 组关键词。\n")

    os.makedirs(os.path.dirname(os.path.abspath(out_path)) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    log(f"报告已写入：{out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="ZeroDiff related-work and novelty agent")
    parser.add_argument("--topic", required=True, help="研究主题")
    parser.add_argument("--max-results", type=int, default=8, help="第一轮每个检索式的论文数")
    parser.add_argument("--seed-query", action="append", default=[], help="自定义检索式，可多次指定")
    parser.add_argument("--out", default="docs/novelty_report.md", help="输出 Markdown 路径")
    parser.add_argument("--raw-out", default="", help="原始 JSON 证据路径")
    parser.add_argument("--max-candidates", type=int, default=3, help="最多查新几个候选点")
    args = parser.parse_args()

    if args.seed_query:
        queries = [normalize_query(q) for q in args.seed_query]
    else:
        log("调用 LLM 规划检索式……")
        queries = plan_queries(args.topic)

    # 始终补上 ZeroDiff 项目本身的检索式，避免检索结果里漏掉被分析的项目。
    required_queries = [
        'all:"zero-shot time series reconstruction"',
        'all:"informed prior" AND all:diffusion AND all:"time series"',
        'all:streamflow AND all:reconstruction',
    ]
    queries = list(dict.fromkeys(required_queries + queries))

    all_papers: list[dict[str, Any]] = []
    for q in queries:
        log(f"第一轮检索：{q}")
        found = search_arxiv(q, max_results=args.max_results)
        for p in found:
            p["_query"] = q
        all_papers.extend(found)
        time.sleep(3)

    all_papers = dedupe_papers(all_papers)
    if not all_papers:
        raise SystemExit("没有检索到论文，请检查网络或检索式。")
    log(f"第一轮共得到 {len(all_papers)} 篇去重论文")

    log("调用 LLM 总结领域并生成候选创新点……")
    plan = propose_candidates(args.topic, all_papers)
    candidates = plan.get("candidates", [])[: args.max_candidates]
    if not candidates:
        raise SystemExit("LLM 没有返回候选创新点。")

    checks = []
    for i, cand in enumerate(candidates, 1):
        log(f"查新候选 {i}/{len(candidates)}：{cand.get('idea', '')}")
        checks.append(check_candidate(args.topic, cand))

    raw_path = args.raw_out or (
        "agent/output/run_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"
    )
    os.makedirs(os.path.dirname(raw_path) or ".", exist_ok=True)
    with open(raw_path, "w", encoding="utf-8") as f:
        json.dump({
            "topic": args.topic,
            "queries": queries,
            "papers": all_papers,
            "plan": plan,
            "checks": checks,
        }, f, ensure_ascii=False, indent=2)
    log(f"原始证据已写入：{raw_path}")

    write_report(args.topic, queries, all_papers, plan, checks, args.out)


if __name__ == "__main__":
    main()
