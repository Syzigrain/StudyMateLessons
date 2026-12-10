#!/usr/bin/env python3
# 把 NAS 拷来的 PDF/PPTX 转成 reference/ 下的 Markdown（纯机械转换，供课件对齐用）
import os, re, subprocess, sys, zipfile
from pathlib import Path

RAW = Path("/home/syzigrain/StudyMate/.learning/subjects/dsp/.stage/nas-raw")
OUT = Path("/home/syzigrain/StudyMate/.learning/subjects/dsp/reference")

def pdftotext(pdf: Path) -> str:
    r = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(pdf), "-"],
                       capture_output=True)
    return r.stdout.decode("utf-8", "replace")

def clean(text: str) -> str:
    text = text.replace("\f", "\n")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    return text.strip()

def write_md(target: Path, title: str, source: str, body: str, note: str = ""):
    front = f"---\ntitle: {title}\ngoal: 来源材料（{source}）\n---\n\n" if False else ""
    head = f"# {title}\n\n> 本地资料 · 原始文件：`{source}`。由 PDF 机械抽取文本，公式中的部分符号（ω、π、上下标）可能丢失，遇到公式请对照原 PDF。{note}\n\n"
    target.write_text(head + body + "\n", encoding="utf-8")
    print(f"  -> {target.name}  ({len(body)} 字符)")

def convert_pdf(pdf: Path, target: Path, title: str, note: str = ""):
    body = clean(pdftotext(pdf))
    if len(body) < 200:
        print(f"  !! 文本太少，跳过：{pdf.name}")
        return False
    write_md(target, title, pdf.name, body, note)
    return True

def convert_pptx(pptx: Path, target: Path, title: str):
    try:
        from pptx import Presentation
    except Exception as e:
        print(f"  !! 没有 python-pptx：{e}")
        return False
    prs = Presentation(str(pptx))
    lines = []
    for i, slide in enumerate(prs.slides, 1):
        lines.append(f"\n## 第 {i} 页\n")
        for shape in slide.shapes:
            if shape.has_text_frame:
                t = "\n".join(p.text for p in shape.text_frame.paragraphs if p.text.strip())
                if t.strip():
                    lines.append(t)
    body = clean("\n".join(lines))
    write_md(target, title, pptx.name, body)
    return True

JOBS = [
    # 期末试卷
    ("期末21.pdf", "期末试卷-2021-2022A卷.md", "期末试卷 · 2021/2022 学年第二学期 A 卷", ""),
    ("2023~2024数字信号处理B期末卷(1).pdf", "期末试卷-2023-2024B卷.md", "期末试卷 · 2023/2024 学年 B 卷", ""),
    ("数字信号处理期末试卷 (1).pdf", "期末试卷-数字信号处理期末试卷.md", "期末试卷 · 数字信号处理", ""),
    ("数字信号处理复习试卷合订版(1).pdf", "期末复习试卷合订版.md", "期末复习试卷合订版", ""),
    # 复习课 / 习题课
    ("24秋复习课.pdf", "复习课-24秋.md", "24 秋复习课", ""),
    ("24第二十四次课复习课.pdf", "复习课-第二十四次课.md", "第 24 次课 · 复习课（双语版）", ""),
    ("23第二十三次课—习题课（7-11章）.pdf", "习题课-7-11章（双语版）.md", "第 23 次课 · 习题课（7-11 章，双语版）", ""),
    ("14第十四次课 习题课（1）.pdf", "习题课-第14次课（双语版）.md", "第 14 次课 · 习题课（一，双语版）", ""),
    # 作业答案
    ("第一章1.1-1.2作业答案.pdf", "作业答案-第1章1.1-1.2.md", "第 1 章作业答案（1.1-1.2）", ""),
    ("第一章1.3-1.4作业答案.pdf", "作业答案-第1章1.3-1.4.md", "第 1 章作业答案（1.3-1.4）", ""),
    ("第二章 作业答案.pdf", "作业答案-第2章.md", "第 2 章作业答案", ""),
    ("第三章 作业答案.pdf", "作业答案-第3章.md", "第 3 章作业答案", ""),
    ("第四章 作业答案.pdf", "作业答案-第4章.md", "第 4 章作业答案", ""),
    ("第五章 作业答案.pdf", "作业答案-第5章.md", "第 5 章作业答案", ""),
    ("第六章 作业答案.pdf", "作业答案-第6章.md", "第 6 章作业答案", ""),
    # 答疑 / 习题汇总
    ("DSP答疑汇总1.pdf", "答疑汇总-1.md", "DSP 答疑汇总（一）", ""),
    ("DSP答疑汇总2.pdf", "答疑汇总-2.md", "DSP 答疑汇总（二）", ""),
    ("DSP作业和习题汇总8-11章基础版.pdf", "习题汇总-8-11章基础版.md", "DSP 作业和习题汇总（8-11 章 · 基础版）", ""),
    ("DSP作业和习题汇总8-11章提高版.pdf", "习题汇总-8-11章提高版.md", "DSP 作业和习题汇总（8-11 章 · 提高版）", ""),
]

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for src, dst, title, note in JOBS:
        p = RAW / src
        if not p.exists():
            print(f"缺失：{src}")
            continue
        print(f"+ {src}")
        convert_pdf(p, OUT / dst, title, note)

    # 中文版课件（Mitra 体系）
    for p in sorted(RAW.glob("Ch*.pdf")):
        chapter = p.stem.split("_")[0] if "_" in p.stem else p.stem
        print(f"+ {p.name}")
        convert_pdf(p, OUT / f"课件中文-{p.stem}.md", f"中文课件 · {p.stem}", "")

    # 双语版课件
    for p in sorted(RAW.glob("*第*次课*.pdf")):
        if "复习课" in p.name or "习题课" in p.name:
            continue
        print(f"+ {p.name}")
        convert_pdf(p, OUT / f"课件双语-{p.stem}.md", f"双语课件 · {p.stem}", "")

    for p in sorted(RAW.glob("绪论.pdf")):
        convert_pdf(p, OUT / "课件中文-绪论.md", "中文课件 · 绪论", "")

    # 纯 md 文件直接搬运
    for p in RAW.glob("DSP慕课习题整理*.md"):
        (OUT / "DSP慕课习题整理.md").write_text(p.read_text(encoding="utf-8", errors="replace"), encoding="utf-8")
        print(f"  -> DSP慕课习题整理.md")
    for p in RAW.glob("DSP常见单词*.md"):
        (OUT / "DSP常见单词.md").write_text(p.read_text(encoding="utf-8", errors="replace"), encoding="utf-8")
        print(f"  -> DSP常见单词.md")

    # 复习 PPT
    for p in sorted(RAW.glob("宋浩然_DSP_复习*.pptx")):
        print(f"+ {p.name}")
        convert_pptx(p, OUT / f"复习PPT-{p.stem}.md", f"复习 PPT · {p.stem}")

if __name__ == "__main__":
    main()
