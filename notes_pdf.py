"""Typeset the four Markdown notes with their displayed mathematics intact."""
import re
from pathlib import Path

BASE = "https://github.com/mocca95/erdos-940-cube-full-gaps/blob/main/"
PARTS = [
    ("profile", "Distribution and removal"),
    ("slices", "Hyperplane sections"),
    ("obstruction", "A density-zero comparison"),
    ("positive", "A positive-density comparison"),
]
START = r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern,microtype,amsmath,amssymb,mathtools}
\usepackage[margin=24mm,headheight=15pt]{geometry}
\usepackage{xcolor,fancyhdr}
\definecolor{ink}{HTML}{174C5C}
\usepackage[colorlinks,allcolors=ink,pdfauthor={Tony Montero Canete},
 pdftitle={Distribution, deletion and density comparisons for Erdos problem 940}]{hyperref}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\color{ink}Erd\H os 940 $\cdot$ Companion notes}
\fancyhead[R]{\small Tony Montero Canete}
\fancyfoot[C]{\thepage}
\setlength{\emergencystretch}{3em}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt plus 1pt minus 1pt}
\raggedbottom
\begin{document}
"""


def link(match):
    title, url = match.groups()
    if not url.startswith("https://"):
        url = BASE + url
    return r"\href{" + url.replace("#", r"\#") + "}{" + title + "}"


def inline(line):
    line = re.sub(r"\[([^]]+)\]\(([^)]+)\)", link, line)
    return re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", line)


def body(name, short, number):
    lines = Path(name + ".md").read_text().splitlines()
    yield r"\clearpage\phantomsection\pdfbookmark[0]{" + short + "}{" + name + "}"
    yield r"{\small\bfseries\color{ink}NOTE " + str(number) + " / 4}\\\\[3pt]"
    yield r"{\LARGE\bfseries\color{ink}" + lines[0][2:] + r"\par}"
    yield r"{\small " + lines[2] + r"\par}\medskip"
    display = False
    for line in lines[3:]:
        if line == "$$":
            yield r"\]" if display else r"\["
            display = not display
        elif display:
            yield line
        elif line.startswith("## "):
            yield r"\section*{" + line[3:] + "}"
        elif line.startswith("### "):
            yield r"\subsection*{" + line[4:] + "}"
        elif line.startswith("* "):
            yield r"\par$\bullet$\enspace " + inline(line[2:])
        elif re.match(r"^\d+\. ", line):
            yield r"\par " + inline(line)
        else:
            yield inline(line)
    assert not display


if __name__ == "__main__":
    print(START)
    for i, (name, short) in enumerate(PARTS, 1):
        print("\n".join(body(name, short, i)))
    print(r"\end{document}")
