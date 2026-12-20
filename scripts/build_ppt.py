#!/usr/bin/env python3
"""Build a compact draft PPT for the ZeroDiff course project."""

import os

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "docs", "figures")
OUT = os.path.join(ROOT, "docs", "ZeroDiff_course_presentation.pptx")

DARK = RGBColor(0x1F, 0x38, 0x64)
BLUE = RGBColor(0x2E, 0x75, 0xB6)
LBLUE = RGBColor(0xDE, 0xEB, 0xF7)
YELLOW = RGBColor(0xFF, 0xF2, 0xCC)
ORANGE = RGBColor(0xC5, 0x5A, 0x11)
GRAY = RGBColor(0x59, 0x59, 0x59)
LGRAY = RGBColor(0xF2, 0xF2, 0xF2)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x26, 0x26, 0x26)
FONT = "Microsoft YaHei"


def style(run, size=16, bold=False, color=BLACK):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = FONT
    run.font.color.rgb = color
    rpr = run._r.get_or_add_rPr()
    ea = rpr.find(qn("a:ea"))
    if ea is None:
        ea = etree.SubElement(rpr, qn("a:ea"))
    ea.set("typeface", FONT)


def txt(s, text, l, t, w, h, size=16, bold=False, color=BLACK, align=PP_ALIGN.LEFT):
    box = s.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.04)
    tf.vertical_anchor = MSO_ANCHOR.TOP
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = 1.1
        r = p.add_run()
        r.text = line
        style(r, size, bold, color)
    return box


def bullets(s, items, l, t, w, h, size=16, color=BLACK):
    box = s.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.04)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(5)
        p.line_spacing = 1.1
        r = p.add_run()
        r.text = "• " + item
        style(r, size, False, color)
    return box


def box(s, text, l, t, w, h, fill=LBLUE, color=BLACK, size=15, bold=True):
    shp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(l), Inches(t), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    shp.line.color.rgb = fill
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    style(r, size, bold, color)


def arrow(s, l, t):
    shp = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(l), Inches(t), Inches(0.30), Inches(0.24))
    shp.fill.solid()
    shp.fill.fore_color.rgb = GRAY
    shp.line.fill.background()


def flow(s, items, top=1.55):
    left = 0.55
    for i, (text, fill) in enumerate(items):
        box(s, text, left, top, 2.0, 0.9, fill=fill, size=14)
        if i < len(items) - 1:
            arrow(s, left + 2.02, top + 0.33)
        left += 2.42


def table(s, data, l, t, w, h, widths=None, fs=11):
    rows, cols = len(data), len(data[0])
    tbl = s.shapes.add_table(rows, cols, Inches(l), Inches(t), Inches(w), Inches(h)).table
    if widths:
        for i, x in enumerate(widths):
            tbl.columns[i].width = Inches(x)
    for r in range(rows):
        for c in range(cols):
            cell = tbl.cell(r, c)
            cell.text = str(data[r][c])
            cell.margin_left = cell.margin_right = Inches(0.04)
            cell.margin_top = cell.margin_bottom = Inches(0.02)
            for p in cell.text_frame.paragraphs:
                p.alignment = PP_ALIGN.CENTER if c != 1 else PP_ALIGN.LEFT
                for run in p.runs:
                    style(run, fs, r == 0, WHITE if r == 0 else BLACK)
            if r == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = BLUE


def pic(s, name, l, t, w):
    path = os.path.join(FIG, name)
    if os.path.exists(path):
        s.shapes.add_picture(path, Inches(l), Inches(t), width=Inches(w))
    else:
        box(s, "缺少图片：" + name, l, t, w, 0.8, fill=LGRAY, color=GRAY, size=11)


def slide(prs, title, page):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(0.85))
    bar.fill.solid()
    bar.fill.fore_color.rgb = DARK
    bar.line.fill.background()
    txt(s, title, 0.45, 0.12, 11.8, 0.6, size=24, bold=True, color=WHITE)
    txt(s, str(page), 12.35, 0.18, 0.6, 0.4, size=13, color=RGBColor(0xBF, 0xBF, 0xBF), align=PP_ALIGN.RIGHT)
    return s


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # 1 title
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK
    bg.line.fill.background()
    txt(s, "ZeroDiff 论文复现与创新点查新", 0.9, 1.8, 11.6, 0.9, size=38, bold=True, color=WHITE)
    txt(s, "Zero-Shot Time Series Reconstruction via Informed-Prior Diffusion", 0.95, 2.85, 11.4, 0.5, size=19, color=RGBColor(0xD9, 0xE2, 0xF3))
    txt(s, "人工智能开源软件开发与管理 · 课程报告", 0.95, 3.75, 8.0, 0.5, size=17, color=RGBColor(0xBF, 0xBF, 0xBF))
    txt(s, "姓名：____________    学号：____________    日期：2026-12", 0.95, 5.5, 9.0, 0.5, size=14, color=RGBColor(0xBF, 0xBF, 0xBF))
    txt(s, "ICML 2026 · CCF-A · 官方代码 2026-01-29", 0.95, 6.2, 9.0, 0.4, size=12, color=RGBColor(0x8E, 0xA9, 0xCE))

    # 2 selection
    s = slide(prs, "1. 选题与合规", 2)
    txt(s, "论文", 0.55, 1.1, 2.0, 0.4, size=17, bold=True, color=DARK)
    bullets(s, [
        "ZeroDiff: Zero-Shot Time Series Reconstruction via Informed-Prior Diffusion",
        "ICML 2026（CCF-A，第七版目录人工智能分表序号 6）",
        "PMLR 306:28802–28823, 2026",
        "官方代码：github.com/YingdaFan/ZeroDiff-ICML2026",
    ], 0.55, 1.55, 7.0, 2.6, size=14)
    txt(s, "三个硬性条件", 7.9, 1.1, 4.0, 0.4, size=17, bold=True, color=DARK)
    cards = [("CCF-A", "ICML 2026\nA 类会议"), ("12 个月内", "仓库创建于\n2026-01-29"), ("未撞题", "登记表已确认\n并登记")]
    for i, (h, b) in enumerate(cards):
        top = 1.6 + i * 1.35
        box(s, h, 7.9, top, 1.6, 0.6, fill=BLUE, color=WHITE, size=15)
        txt(s, b, 9.7, top, 3.0, 0.8, size=13, color=GRAY)
    box(s, "证据截图与说明见 report.md 第 0 节；三张图已提交到 evidence/ 目录。", 0.55, 6.5, 12.2, 0.5, fill=LGRAY, color=GRAY, size=12, bold=False)

    # 3 problem
    s = slide(prs, "2. 论文要解决的问题", 3)
    txt(s, "现实场景", 0.55, 1.1, 3.0, 0.4, size=17, bold=True, color=DARK)
    bullets(s, ["很多流域/区域只有外生变量（气象、地形等）", "目标观测（如径流）完全缺失或长期没有测站", "模型只能在有观测的域上训练，却要重建从未观测的目标"], 0.55, 1.55, 5.8, 2.4, size=14)
    txt(s, "直接映射为什么不行", 6.7, 1.1, 4.0, 0.4, size=17, bold=True, color=DARK)
    bullets(s, ["缺少目标信号，模型学不到目标自身的动态", "预测过于平滑，系统性低估极值", "跨域分布偏移时映射不稳定"], 6.7, 1.55, 5.8, 2.4, size=14)
    box(s, "核心困难：没有目标观测，如何构造可靠先验并校准重建误差？", 0.55, 5.6, 12.2, 0.8, fill=YELLOW, color=BLACK, size=16)

    # 4 innovation
    s = slide(prs, "3. 论文创新点", 4)
    items = [("新任务", "零样本跨域时间序列重建\n区别于预测、插补、域适应"), ("Informed prior", "条件 VAE 从外生变量估计目标矩\nLSTM 在标准化空间学习动态"), ("扩散校准", "从先验出发做扩散\nmoment-guided loss 校准误差")]
    for i, (h, b) in enumerate(items):
        l = 0.55 + i * 4.2
        box(s, h, l, 1.3, 3.7, 0.7, fill=BLUE, color=WHITE, size=18)
        txt(s, b, l + 0.1, 2.2, 3.5, 1.4, size=14, color=GRAY)
    box(s, "先构造可迁移的“外生→目标”先验，再用扩散模型校准，而不是从纯噪声生成。", 0.55, 4.6, 12.2, 0.8, fill=YELLOW, color=BLACK, size=15)
    txt(s, "论文贡献：新任务 + informed prior + 扩散校准 + 概率化重建", 0.55, 5.8, 12.2, 0.4, size=14, color=GRAY, align=PP_ALIGN.CENTER)

    # 5 method
    s = slide(prs, "4. 方法流程图", 5)
    flow(s, [("外生变量 X", LBLUE), ("条件 VAE\n矩估计", YELLOW), ("LSTM\n先验预测", YELLOW), ("扩散校准", RGBColor(0xD1, 0xEC, 0xF1)), ("重建 Y", LBLUE)])
    txt(s, "高亮环节为论文创新点：informed prior（VAE + LSTM）与扩散校准。", 0.55, 2.6, 12.2, 0.4, size=12, color=GRAY)
    pic(s, "framework7.png", 0.7, 3.1, 5.4)
    bullets(s, ["Stage 1：VAE 估计 (μ, σ)，LSTM 预测标准化动态，反归一化得到先验 Ŷ", "Stage 2：以 Ŷ 为起点做扩散，学习校准误差", "moment-guided loss：按 basin 与目标的矩相似度加权"], 6.6, 3.1, 6.1, 2.8, size=13)

    # 6 formulas
    s = slide(prs, "5. 核心公式", 6)
    txt(s, "矩估计与先验", 0.55, 1.05, 5.8, 0.4, size=17, bold=True, color=DARK)
    txt(s, "(3)  (μ_k, σ_k) = h(Z^(k))\n\n(4)  L_VAE = E[||(μ,σ) − Dec(z, φ(Z))||²] + λ·D_KL\n\n(5)  (μ̂_j, σ̂_j) = Dec(0, φ(Z^(j)))\n\n(7)  Ŷ^(k) = μ̂_k + σ̂_k · f_ω(X^(k))\n\n(8)  Ŷ^(j) = μ̂_j + σ̂_j · f_ω(X^(j))", 0.55, 1.5, 5.9, 4.8, size=13)
    txt(s, "扩散校准与加权", 6.9, 1.05, 5.9, 0.4, size=17, bold=True, color=DARK)
    txt(s, "(9)  q(Y_t|Y,X) = N(√ᾱ_t·Y + (1−√ᾱ_t)·Ŷ, σ̄_t·I)\n\n(10) μ_{t−1} = γ₀·Y + γ₁·Y_t + γ₂·Ŷ\n\n(11) Ŷ₀ = (Y_t − (1−√ᾱ_t)·Ŷ − √σ̄_t·ε_θ) / √ᾱ_t\n\n(12) w_k = exp(−||(μ̂_k,σ̂_k) − (μ̂*,σ̂*)||² / (2τ²))\n\n(13) L = Σ_k w_k · E[||ε − ε_θ(Y_t,X,Ŷ,t)||²]", 6.95, 1.5, 5.9, 4.8, size=13)
    box(s, "Stage 2 代码还包含方差项（KL）与先验重构项；完整对照见 report.md 第 2 节。", 0.55, 6.55, 12.2, 0.45, fill=LGRAY, color=GRAY, size=11, bold=False)

    # 7 code map
    s = slide(prs, "6. 公式—代码对照", 7)
    data = [["公式", "含义", "代码文件 / 函数", "行号"], ["(3)", "矩估计 (μ,σ)=h(Z)", "vae_ablation_7_res.py · decode", "341"], ["(4)", "VAE 损失（重构 + KL）", "vae_ablation_7_res.py · vae_loss", "394/399/402"], ["(9)", "informed-prior 前向", "nsdiff_utils.py · q_sample", "106"], ["(12)", "moment-guided 权重", "diffcal_gx_enc.py · compute_weights", "129"], ["(13)", "加权去噪损失", "diffcal_gx_enc.py · _process_train_batch", "413/427"], ["(14)", "双向去噪器 ε_θ", "NsDiff.py · forward", "208"]]
    table(s, data, 0.55, 1.35, 12.2, 4.3, widths=[1.0, 4.2, 5.6, 1.4], fs=11)
    txt(s, "完整表格（含 (1)(2)(5)-(8)(10)(11)）见 report.md 第 2 节。", 0.55, 6.2, 12.2, 0.4, size=12, color=GRAY)

    # 8 environment
    s = slide(prs, "7. 实验环境与运行", 8)
    bullets(s, ["GPU：NVIDIA RTX 4090 24GB（服务器）", "Python 3.10.22（conda）", "PyTorch 2.5.1 + CUDA 12.4", "numpy 1.26.4 · pandas 2.3.3 · torchmetrics 1.1.1", "补装 pyarrow（parquet）与 CRPS（Stage 2 指标）"], 0.55, 1.2, 6.0, 2.8, size=14)
    txt(s, "运行命令", 6.9, 1.1, 4.0, 0.4, size=16, bold=True, color=DARK)
    box(s, "conda activate zerodiff\ncd imputation\nCUDA_VISIBLE_DEVICES=0 \\\nbash run_gx_enc.sh diffcal 200 3 3", 6.9, 1.6, 5.9, 1.9, fill=LGRAY, color=BLACK, size=12, bold=False)
    box(s, "单折：Stage 1 LSTM + Stage 2 扩散校准（200 epochs）", 6.9, 3.8, 5.9, 0.7, fill=YELLOW, color=BLACK, size=13)

    # 9 results
    s = slide(prs, "8. 单折运行结果", 9)
    data = [["指标", "数值"], ["Overall RMSE", "1.6428"], ["N-RMSE", "0.009528"], ["NSE", "0.6168"], ["R²", "0.6488"]]
    table(s, data, 0.55, 1.35, 4.8, 2.4, widths=[2.8, 2.0], fs=13)
    txt(s, "CAMELS 200-basin demo · fold 3 · 目标 basin 01047000", 0.55, 4.0, 5.2, 0.6, size=12, color=GRAY)
    pic(s, "pred_vs_obs_trn.png", 6.2, 1.25, 5.8)
    txt(s, "预测 vs 观测（TRN，原始尺度）", 6.2, 6.05, 5.8, 0.4, size=12, color=GRAY, align=PP_ALIGN.CENTER)

    # 10 agent
    s = slide(prs, "9. 相关工作检索 Agent", 10)
    flow(s, [("LLM 规划\n检索式", LBLUE), ("arXiv\n检索", YELLOW), ("LLM 分组\n总结", LBLUE), ("3 个\n候选点", YELLOW), ("逐点\n查新", LBLUE)])
    txt(s, "8 条检索式 · 48 篇去重论文 · 6 个方向 · 3 个候选创新点", 0.55, 2.65, 12.2, 0.5, size=14, color=DARK, align=PP_ALIGN.CENTER)
    bullets(s, ["数据源：arXiv API；LLM：DeepSeek V4.1 Flash（学校 OpenAI 兼容接口）", "完整报告：docs/novelty_report.md；代码：agent/zero_agent.py", "每个候选点自动生成 2 条查新检索式，再由 LLM 判断 novel / partially / already_done"], 0.55, 3.3, 12.2, 1.8, size=13)

    # 11 candidates
    s = slide(prs, "10. 创新点查新结论", 11)
    data = [["#", "候选创新点", "结论", "置信度"], ["1", "条件 VAE 输出矩后验 + 条件白化", "partially", "0.35"], ["2", "外生变量可靠性门控 + 不变性惩罚", "partially", "0.30"], ["3", "LSTM 先验引导 + Sobolev/频率损失", "partially", "0.60"]]
    table(s, data, 0.55, 1.25, 12.2, 2.1, widths=[0.6, 7.4, 2.0, 2.2], fs=12)
    box(s, "选定候选 3：扩散校准 + LSTM 先验一致性引导 + 多尺度 Sobolev/频率约束", 0.55, 3.65, 12.2, 0.75, fill=YELLOW, color=BLACK, size=14)
    bullets(s, ["arXiv 检索：Sobolev + 时序重建 0 篇；Sobolev + 扩散 + 时序仅 2 篇无限维扩散", "最接近工作只把 Sobolev 用于预测，未用于零样本跨域重建的扩散校准", "仍需 Google Patents / CNIPA 检索与人工复核"], 0.55, 4.6, 12.2, 1.6, size=13)

    # 12 summary
    s = slide(prs, "11. 总结与下一步", 12)
    bullets(s, ["已完成：单折复现（NSE 0.6168）、公式—代码对照、代码注释、Agent 查新报告", "报告：report.md；PPT：本文件；证据：evidence/ 与 docs/figures/", "下一步：候选 3 的消融实验（有无 Sobolev / 先验引导 / 频率约束）", "下一步：专利库检索、完善 report.md、准备答辩"], 0.55, 1.3, 12.2, 3.0, size=15)
    box(s, "谢谢！欢迎提问", 4.2, 5.5, 4.9, 0.8, fill=BLUE, color=WHITE, size=22)

    prs.save(OUT)
    print("saved:", OUT)


if __name__ == "__main__":
    main()
