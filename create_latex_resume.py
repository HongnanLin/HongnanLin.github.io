# -*- coding: utf-8 -*-
"""
使用标准 LaTeX (article + xeCJK + Noto Sans CJK SC) 编译林泓楠最新个人简历 resume.pdf。
运行:
    PATH="/home/lab345/mnt4T/lhn/texlive/2025/bin/x86_64-linux:$PATH" python3 create_latex_resume.py
"""
import os
import subprocess

latex_template = r"""
\documentclass[9.5pt,a4paper]{article}

\usepackage{geometry}
\usepackage{fontspec}
\usepackage{xeCJK}
\usepackage[colorlinks=true,urlcolor=blue!70!black]{hyperref}
\usepackage{titlesec}
\usepackage{enumitem}
\usepackage{xcolor}

\geometry{a4paper, left=0.68in, right=0.68in, top=0.55in, bottom=0.55in}

\setmainfont{DejaVu Sans}
\setCJKmainfont{Noto Sans CJK SC}

\pagestyle{empty}
\definecolor{navy}{HTML}{1D4ED8}

\titlespacing*{\section}{0pt}{1.0ex}{0.45ex}
\titlespacing*{\subsection}{0pt}{0.55ex}{0.15ex}
\titleformat{\section}{\large\bfseries\color{navy}}{}{0em}{}[\color{navy!40}\titlerule]
\titleformat{\subsection}{\normalsize\bfseries}{}{0em}{}

\begin{document}

\begin{center}
    {\LARGE\bfseries 林泓楠 \ (Hongnan Lin)}\\[4pt]
    {\footnotesize
    Email: \href{mailto:hongnanlin390@gmail.com}{hongnanlin390@gmail.com} \ $|$ \
    SCUT: \href{mailto:202430580649@mail.scut.edu.cn}{202430580649@mail.scut.edu.cn} \ $|$ \
    GitHub: \href{https://github.com/HongnanLin}{github.com/HongnanLin} \ $|$ \
    Web: \href{https://hongnanlin.github.io/}{hongnanlin.github.io}
    }
\end{center}

\section*{教育背景 (Education)}
\textbf{华南理工大学 (South China University of Technology, SCUT)} \hfill {\small\textbf{2024.09 -- 至今（预计 2028 毕业）}}\\
计算机科学与工程学院 \ $|$ \ 计算机科学拔尖基地班（本科在读）

\section*{研究兴趣 (Research Interests)}
多模态大语言模型（MLLMs）与视频时序定位（Video Temporal Grounding）；冻结大模型注意力机理与 KV-Cache 高效推理；双耳声源空间定位与音频感知；多智能体自主科研基础设施。

\section*{学术论文与在审稿件 (Publications \& Manuscripts)}
\begin{itemize}[leftmargin=1.2em, itemsep=3pt, topsep=2pt]
    \item \textbf{[ICLR 2026 · 共同第一作者（共一第二）]} \textit{Invert4TVG: A Temporal Video Grounding Framework with Inversion Tasks Preserving Action Understanding Ability}.\\
    {\small Zhaoyu Chen*, \textbf{Hongnan Lin*}, Yongwei Nie, Fei Ma, Xuemiao Xu, Fei Yu, Chengjiang Long \ (\href{https://arxiv.org/abs/2508.07388}{arXiv:2508.07388})}
    \item \textbf{[CVPR 2027 在审 · 第一作者]} 面向视频时序定位的密集区间验证与学习排序框架（双盲匿名暂隐题目）。\\
    探索多模态大模型密集区间验证信号与可学习排序融合机制，解决候选排序失配与边界校准问题。
    \item \textbf{[IEEE TASLP 在审 · 第一作者]} 面向双耳声源空间定位的因子化训练缓存与高效声学表征（匿名暂隐题目）。\\
    设计因子化训练缓存与高效空间音频表征，在多声学条件下实现低开销、高精度声源定位。
    \item \textbf{[ICML 2027 / IEEE TMM 撰稿中 · 第一作者]} 冻结多模态大模型全头注意力探针与免训练视频时序定位（匿名暂隐题目）。\\
    通过真实提示反序与分层隔离换题反事实实验揭示因果掩码不对称性与高维残差淹没机理，提出保留视频 KV-Cache 复用的端到端全头单纯形注意力读取与免微调自教师选头方法。
\end{itemize}

\section*{科研平台与代表性项目 (Research Systems \& Projects)}
\subsection*{Research Atlas：多智能体统一科研基础设施 \hfill {\normalfont\small\itshape 系统架构与主开发}}
\begin{itemize}[leftmargin=1.2em, itemsep=1pt, topsep=1.5pt]
    \item 构建面向实验型 AI 科研的多智能体协同平台，集成论文知识库、实验全生命周期账本、加密防泄漏封存测试闸门、长训练自动监控与跨模型盲审把关。
\end{itemize}

\subsection*{Auto\_Arxiv \ {\normalfont\small(\href{https://github.com/HongnanLin/auto_arxiv}{github.com/HongnanLin/auto\_arxiv})} \hfill {\normalfont\small\itshape 独立开发}}
\begin{itemize}[leftmargin=1.2em, itemsep=1pt, topsep=1.5pt]
    \item 多智能体科研文献助手，实现个性化 arXiv 论文追踪、精读摘要、调研报告生成与本地 RAG 知识库问答（Python, LangChain, Multi-Agent）。
\end{itemize}

\subsection*{Auto-Programmer \ {\normalfont\small(\href{https://github.com/HongnanLin/Auto-Programmer}{github.com/HongnanLin/Auto-Programmer})} \hfill {\normalfont\small\itshape 独立开发}}
\begin{itemize}[leftmargin=1.2em, itemsep=1pt, topsep=1.5pt]
    \item 端到端 AI 自主软件工程框架，自动化完成需求澄清、架构规划、代码编写、测试验证与迭代调试闭环。
\end{itemize}

\subsection*{Study\_System \ {\normalfont\small(\href{https://github.com/HongnanLin/study_system}{github.com/HongnanLin/study\_system})} \hfill {\normalfont\small\itshape 独立开发}}
\begin{itemize}[leftmargin=1.2em, itemsep=1pt, topsep=1.5pt]
    \item 集成视觉深度学习（ResNet50）的实时学习专注度感知与智能番茄钟分析系统。
\end{itemize}

\section*{专业技能 (Technical Skills)}
\begin{itemize}[leftmargin=1.2em, itemsep=1.5pt, topsep=2pt]
    \item \textbf{语言与框架：} Python (PyTorch, HuggingFace Transformers, LangChain, NumPy/SciPy), C++, Kotlin, LaTeX, Typst
    \item \textbf{研究与系统：} Qwen-VL 等多模态大模型、视频时序定位（DETR / Attention Probing）、KV-Cache 优化、双耳空间音频、多智能体编排
    \item \textbf{工程环境：} Linux / CUDA 多卡训练与性能剖析、Docker、Git \& GitHub、严格封存评测与统计学检验
\end{itemize}

\end{document}
"""


def create_latex_resume():
    tex_filename = "resume"
    pdf_filename = "resume.pdf"
    with open(f"{tex_filename}.tex", "w", encoding="utf-8") as f:
        f.write(latex_template)
    for i in range(2):
        res = subprocess.run(
            ["xelatex", "-interaction=nonstopmode", f"{tex_filename}.tex"],
            capture_output=True, text=True, encoding="utf-8",
        )
        if res.returncode != 0:
            print(res.stdout[-1500:])
            raise SystemExit(1)
    for ext in ["aux", "log", "out", "tex"]:
        p = f"{tex_filename}.{ext}"
        if os.path.exists(p):
            os.remove(p)
    print(f"Built {pdf_filename} successfully.")


if __name__ == "__main__":
    create_latex_resume()
