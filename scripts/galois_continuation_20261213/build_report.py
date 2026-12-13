#!/usr/bin/env python3
"""Build the complete continuation report with Pandoc and XeLaTeX."""
from pathlib import Path
import argparse,re,subprocess

BASE=Path(__file__).resolve().parent
ROOT=BASE.parent.parent
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True)
out=p.parse_args().output.resolve();out.mkdir(parents=True,exist_ok=True)
proofs=[
 ('classical/cyclotomic_perron_completion.md','Perron trinomials: cyclotomic coefficient ranges'),
 ('classical/perron_common_sixteen_large_prime_degrees.md','The common-sixteen degree class'),
 ('combinatorial/binomial_unit_potentials.md','Binomial-tree unit potentials over the rational numbers'),
 ('combinatorial/binomial_tree_groups.md','Binomial-tree potentials under shifts, powers and cyclic covers'),
 ('eulerian/eulerian_rational_parameter_groups.md','Higher-order Eulerian groups under rational parameter covers'),
 ('geometric/laguerre_all_cyclic_rational_covers.md','Laguerre under every cyclic rational parameter cover'),
 ('geometric/laguerre_chebyshev_parameter_covers.md','Laguerre under natural Chebyshev parameter covers'),
 ('geometric/big_q_hermite_quadratic_seed_powers.md','Continuous big q-Hermite: every rational quadratic seed'),
 ('geometric/big_q_hermite_minus_one_all_degrees.md','Continuous big q-Hermite at base minus one'),
 ('geometric/perfect_parameter_covers.md','Perfect parameter monodromy and complete group preservation'),
]
header=r'''---
title: "Complete Galois groups in further arithmetic and parameter families"
subtitle: "Perron trinomials, binomial trees, Eulerian, Laguerre and big q-Hermite polynomials"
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
  - \fancyhead[R]{\small Further complete Galois groups}
  - \fancyfoot[C]{\thepage}
  - \setlength{\headheight}{14pt}
  - \setlength{\emergencystretch}{3em}
---

'''
review=(ROOT/'literature/reviews/2026-12-13-galois-continuation.md').read_text()
review=re.sub(r'^# .*','# Overview {.unnumbered}',review,count=1)
review=re.sub(r'^## (.*)$',r'## \1 {.unnumbered}',review,flags=re.M)
parts=[header+review]
for relative,title in proofs:
 text=(BASE/relative).read_text()
 text=re.sub(r'^# .*','# '+title,text,count=1)
 text=re.sub(r'^(#{2,6})\s+\d+(?:\.\d+)*\.?\s+',r'\1 ',text,flags=re.M)
 text=re.sub(r'<span\s+id="[^"]+"></span>','',text)
 parts.append(text)
full='\n\n'.join(parts)
full=re.sub(r'\]\(([a-z0-9-]+\.html(?:#[^)]*)?)\)',r'](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/\1)',full)
stem=out/'Galois_continuation_2026-12-13'
md,tex,pdf=[stem.with_suffix(ext) for ext in ('.md','.tex','.pdf')]
md.write_text(full)
subprocess.run(['pandoc',str(md),'--from=markdown+tex_math_single_backslash','--standalone','--toc','--number-sections','--top-level-division=chapter','--to=latex','-o',str(tex)],check=True)
latex=tex.read_text()
def break_code(m):
 value=m.group(1)
 if re.fullmatch(r'[A-Za-z0-9/_.\\-]+',value) and ('_' in value or '/' in value):return r'\path{'+value.replace(r'\_','_')+'}'
 return m.group(0)
latex=re.sub(r'\\texttt\{([^{}]+)\}',break_code,latex)
tex.write_text(latex)
for _ in range(3):
 subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','-output-directory',str(out),str(tex)],check=True,stdout=subprocess.DEVNULL,cwd=out)
print(pdf)
