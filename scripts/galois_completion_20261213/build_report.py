#!/usr/bin/env python3
"""Build a self-contained report with Pandoc and XeLaTeX (optional tools)."""
from pathlib import Path
import argparse
import re
import subprocess

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent.parent
parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
out = args.output.resolve()
out.mkdir(parents=True, exist_ok=True)
proofs = [
    ("classical/perron_common_eight.md", "Perron trinomials with coefficient valuation three"),
    ("classical/perron_sixteen.md", "Perron coefficient sixteen in the proved degree ranges"),
    ("geometric/laguerre_cyclic_covers.md", "Laguerre groups under normalized cyclic parameter covers"),
    ("geometric/zero_base_shifted_powers.md", "Zero-base big q-Hermite: every shift and both powers"),
    ("combinatorial/central_path_power_groups.md", "Central potentials on even paths"),
    ("combinatorial/central_odd_path_power_groups.md", "Central odd-path moving factors"),
]
header = r"""---
title: "Six complete Galois-group classifications"
subtitle: "Perron, Laguerre, big q-Hermite, and central path potentials"
author: "Prepared for Khai-Hoan Nguyen-Dang"
date: "13 December 2026"
lang: en
documentclass: report
fontsize: 11pt
geometry: [a4paper, margin=25mm]
colorlinks: true
linkcolor: blue
urlcolor: blue
toc-depth: 2
header-includes:
  - \usepackage{amsmath,amssymb,mathtools,xurl,etoolbox}
  - \AtBeginEnvironment{longtable}{\footnotesize}
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhf{}
  - \fancyhead[L]{\small Polynomial Arithmetic Atlas}
  - \fancyhead[R]{\small Complete Galois classifications}
  - \fancyfoot[C]{\thepage}
  - \setlength{\headheight}{14pt}
  - \setlength{\emergencystretch}{3em}
---

"""
overview = (ROOT / "literature/reviews/2026-12-13-galois-completion.md").read_text()
overview = re.sub(r"^# .*", "# Overview {.unnumbered}", overview, count=1)
overview = re.sub(r"^## (.*)$", r"## \1 {.unnumbered}", overview, flags=re.M)
overview = overview.replace("../../scripts/", "https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/blob/main/scripts/")
overview += "\n\n**Acknowledgement.** Khai-Hoan Nguyen-Dang acknowledges support from the Morningside Center of Mathematics, Chinese Academy of Sciences.\n"
parts = [header + overview]
for relative, title in proofs:
    text = (BASE / relative).read_text()
    text = re.sub(r"^# .*", "# " + title, text, count=1)
    text = re.sub(r"^(#{2,6})\s+\d+(?:\.\d+)*\.?\s+", r"\1 ", text, flags=re.M)
    text = re.sub(r'<span\s+id="[^"]+"></span>', "", text)
    text = re.sub(r"\]\((perron-coefficient-valuation-three\.html(?:#[^)]*)?)\)", r"](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/\1)", text)
    parts.append(text)

appendix = BASE / "combinatorial/half_plane_criterion.md"
if appendix.exists():
    text = appendix.read_text()
    text = re.sub(r"^# .*", "# A half-plane criterion for Jacobi boundary pencils", text, count=1)
    text = re.sub(r"^(#{2,6})\s+\d+(?:\.\d+)*\.?\s+", r"\1 ", text, flags=re.M)
    text = re.sub(r'<span\s+id="[^"]+"></span>', "", text)
    parts.extend([r"\appendix", text])

supplement = BASE / "geometric/zero_base_cyclic_cover_appendix.md"
text = supplement.read_text()
text = re.sub(r"^# .*", "# Zero-base big q-Hermite under rational cyclic covers", text, count=1)
text = re.sub(r"^(#{2,6})\s+\d+(?:\.\d+)*\.?\s+", r"\1 ", text, flags=re.M)
text = re.sub(r'<span\s+id="[^"]+"></span>', "", text)
parts.append(text)

stem = out / "Galois_classifications_2026-12-13"
md, tex, pdf = [stem.with_suffix(ext) for ext in (".md", ".tex", ".pdf")]
full = "\n\n".join(parts)
full = re.sub(r"\]\(([a-z0-9-]+\.html(?:#[^)]*)?)\)", r"](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/\1)", full)
md.write_text(full)
subprocess.run(["pandoc", str(md), "--from=markdown+tex_math_single_backslash",
    "--standalone", "--toc", "--number-sections", "--top-level-division=chapter",
    "--to=latex", "-o", str(tex)], check=True)
latex = tex.read_text()
# Break source filenames and paths without altering any mathematics.
def break_code(match):
    value = match.group(1)
    if re.fullmatch(r"[A-Za-z0-9/_.\\-]+", value) and ("_" in value or "/" in value):
        return r"\path{" + value.replace(r"\_", "_") + "}"
    return match.group(0)
latex = re.sub(r"\\texttt\{([^{}]+)\}", break_code, latex)
latex = latex.replace(
    r"P_0(Z)=1,\quad P_1(Z)=Z,\quad" + "\n " + r"P_{j+1}(Z)=ZP_j(Z)-P_{j-1}(Z),\qquad" + "\n " + r"D_n(Z)=P_n(Z)-P_{n-2}(Z)=2T_n(Z/2).",
    r"\begin{gathered} P_0(Z)=1,\quad P_1(Z)=Z,\quad P_{j+1}(Z)=ZP_j(Z)-P_{j-1}(Z),\\ D_n(Z)=P_n(Z)-P_{n-2}(Z)=2T_n(Z/2).\end{gathered}")
tex.write_text(latex)
for _ in range(3):
    subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error",
        "-output-directory", str(out), str(tex)], check=True,
        stdout=subprocess.DEVNULL, cwd=out)
print(pdf)
