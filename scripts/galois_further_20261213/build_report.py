#!/usr/bin/env python3
"""Build the complete further-completions research report with XeLaTeX."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess
BASE=Path(__file__).resolve().parent
ROOT=BASE.parent.parent
parser=argparse.ArgumentParser()
parser.add_argument('--output',type=Path,required=True)
parser.add_argument('--allow-pending',action='store_true',help='Initial layout only; explicitly report pending proof sources.')
args=parser.parse_args()
out=args.output.resolve();out.mkdir(parents=True,exist_ok=True)
proofs=[
 ('classical/daubechies_smooth_and_rough_degrees.md','Daubechies polynomials: bounded radical and large least prime'),
 ('classical/daubechies_two_prime_degrees.md','Daubechies polynomials: every odd degree with at most two prime divisors'),
 ('classical/daubechies_all_input_powers.md','Daubechies polynomials: exact arithmetic groups under every input power'),
 ('combinatorial/stern_cubic_all_powers.md','Every cubic quadratic-seed Stern residual under every input power'),
 ('geometric/meixner_odd_power_completion.md','Meixner polynomials: independent proofs and exact arithmetic constants'),
 ('geometric/meixner_pollaczek_distinguished_powers.md','Meixner--Pollaczek polynomials: distinguished-shift corollaries'),
 ('root/parameter_branch_intervals.md','Exact geometric and arithmetic preservation from branch intersections'),
 ('root/wall_nonpositive_shifts.md','Wall polynomials: every nonpositive shift and parameter covers'),
 ('root/q_charlier_nonpositive_shifts.md','q-Charlier polynomials: every nonpositive shift and parameter covers'),
 ('root/charlier_positive_branch_covers.md','Charlier polynomials under positive-branch parameter covers'),
 ('root/laguerre_positive_branch_covers.md','Laguerre polynomials under nonnegative-branch parameter covers'),
]
header=r'''---
title: "Complete Galois groups in further polynomial families"
subtitle: "Daubechies, cubic Stern, Meixner, Meixner--Pollaczek, Wall, q-Charlier, Charlier and Laguerre"
author: "Prepared for Khai-Hoan Nguyen-Dang"
date: "13 December 2026"
lang: en
documentclass: report
fontsize: 11pt
geometry: [a4paper, margin=24mm]
colorlinks: true
linkcolor: blue
urlcolor: blue
toc-depth: 2
header-includes:
  - \usepackage{amsmath,amssymb,xurl,etoolbox}
  - \AtBeginEnvironment{longtable}{\footnotesize\setlength{\tabcolsep}{4pt}}
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhf{}
  - \fancyhead[L]{\small Polynomial Arithmetic Atlas}
  - \fancyhead[R]{\small Further complete Galois groups}
  - \fancyfoot[C]{\thepage}
  - \setlength{\headheight}{14pt}
  - \setlength{\emergencystretch}{4em}
---

# Research status and acknowledgements {.unnumbered}

These are research notes prepared from the complete proofs and exact
certificates assembled on 13 December 2026. Every theorem is stated over
its specified field and with its full parameter restrictions. A complete
proof in these notes is not a claim of prior publication or historical
priority. The broader families that remain unresolved retain their
partial status.

The author gratefully acknowledges the Morningside Center of Mathematics,
Chinese Academy of Sciences.

The report contains the supplied proofs in full. Its dependency appendix
identifies the earlier seed-group and affine-action results that are
used, without duplicating their entire prior manuscripts. Exact finite
certificates are distinguished from diagnostic samples. Equation and
section references inside each proof chapter have their local source
meaning.

'''
review_path=ROOT/'literature/reviews/2026-12-13-galois-further.md'
review_bytes=None
if review_path.exists():
 review_bytes=review_path.read_bytes()
 review=review_bytes.decode()
 review=re.sub(r'\n## Acknowledgement\s*\n[\s\S]*$','',review)
 review=re.sub(r'^# .*','# Overview {.unnumbered}',review,count=1)
 review=re.sub(r'^## (.*)$',r'## \1 {.unnumbered}',review,flags=re.M)
else:
 review='''# Overview {.unnumbered}

The proof chapters complete precisely scoped arithmetic and function-field
families whose irreducibility had been established more broadly than their
Galois groups. They include numerical number-field groups, explicit
cyclotomic intersections, exact radical relations, and preservation under
unbounded parameter-cover families. The detailed theorem statements and
exceptions appear in each chapter.
'''
parts=[header+review];source_hashes={};missing=[]
for relative,title in proofs:
 path=BASE/relative
 if not path.exists():
  missing.append(relative)
  if args.allow_pending:continue
  raise FileNotFoundError(f'Required complete proof not yet integrated: {path}')
 proof_bytes=path.read_bytes()
 text=proof_bytes.decode()
 source_hashes[relative]=hashlib.sha256(proof_bytes).hexdigest()
 text=re.sub(r'^# .*','# '+title,text,count=1)
 text=re.sub(r'^(#{2,6})\s+\d+(?:\.\d+)*\.?\s+',r'\1 ',text,flags=re.M)
 text=text.replace(r'### All degrees \(n\geq Q^2\)',
                   '### Degrees at least the squared prime support')
 text=text.replace(r'### Degrees \(n<Q^2\) when \(q\geq653\)',
                   '### Smaller degrees when the second prime is at least 653')
 text=re.sub(r'<span\s+id="[^"]+"></span>','',text)
 parts.append(text)

appendix=r'''# Dependency and reproducibility appendix {.unnumbered}

## Exact earlier inputs {.unnumbered}

**Daubechies.** The first three proof chapters include the local
Newton-polygon criterion and every new analytic and Kummer step. The
published truncated-binomial irreducibility theorem of
Khanduja--Khassa--Laishram and the primitive-cycle theorem of Jones are
quoted with their exact statements and primary references. The finite
bridges are exhaustive certificate sets; the source comparison identifies
what was already in the [earlier Daubechies note](daubechies-polynomial-arithmetic.html).

**Cubic Stern.** The [quadratic-seed Stern theorem](quadratic-seed-stern-residuals.html)
previously proved strong irreducibility for every seed degree. The new
chapter reproduces that argument in its complete cubic slice and proves
all additional local, square-class and conductor claims. Its Kummer
framework extends the earlier [odd-prime norm radical theorem](odd-prime-norm-radical-actions.html);
all needed descent and saturation arguments are included in the new proof.

**Meixner.** The [positive-shape seed theorem](meixner-positive-shape-groups.html)
gives the exact symmetric seed group for every real shape greater than
zero. The [arbitrary-shift theorem](meixner-all-complex-shifts.html)
contains the established ratio-descent mechanism, reproduced in the new
chapter. The [distinguished-shift supplement](meixner-distinguished-shift-groups.html)
supplies the explicitly treated quadratic and quartic boundaries and the
quadratic direct-parameter transfer. The independent proof establishes
the perfect-power obstruction, symbolic square certificates and rational
shape range, then computes every radical relation and arithmetic constant
in its stated scope. The concurrently published
[2,198-shape theorem](meixner-2198-shapes-all-powers.html) already contains
these geometric ranges. Its stronger catalogue entry is retained; the
chapter here is a proof and arithmetic supplement rather than a new
geometric catalogue scope.

**Meixner--Pollaczek.** The separate chapter gives the exact terminating
identity reducing both distinguished shifts to the completed Meixner
theorem. The [earlier positive-shape Pollaczek note](meixner-pollaczek-positive-shape-groups.html)
records the prior symmetric seed and the nonexceptional shifts. The
corollary does not extend its arbitrary-complex-shape scope.

**Wall and ordinary q-Charlier.** The new Wall chapter proves the symmetric
seed group, the dual parameter interlacing, and the full spectral-power
Kummer kernel directly. The q-Charlier chapter proves the all-degree
finite-sum transformation to Wall. Only the classical definitions and
recurrences are taken from Koekoek--Swarttouw. The new branch-intersection
chapter proves preservation of the full geometric and arithmetic actions
and constants for every permitted parameter cover.

**Charlier and Laguerre.** The earlier [Charlier affine-power proof](charlier-affine-powers.html)
and [Laguerre affine-power proof](laguerre-affine-powers.html) establish
the required seed and radical facts. The [explicit affine-action theorem,
Sections 1, 7 and 8](charlier-laguerre-affine-actions.html) gives the full
actions, constants and both exceptional quadratic factorizations. The new
chapters use those exact uncomposed statements and prove preservation for
every stated positive-branch cover. In the Charlier origin case the
normalizing constant is rational; in either even quadratic exception the
extra constant is precisely the square root of the spectral scale.

## Certificate files and independent replay {.unnumbered}

The complete source and certificate directory is
[scripts/galois_further_20261213](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/galois_further_20261213).
Each family directory contains a README explaining its exact scope,
source comparisons and replay commands. The numerical boundaries and
prime-factor tests in theorem statements are explicitly evaluated.

The Daubechies finite bridges and the Meixner square-fiber arrays are
proof certificates: their verifiers reconstruct the full residual
parameter sets or symbolic resultants and verify every required identity.
The all-input-power Daubechies proof includes an additional exhaustive
bridge covering all 1,224 odd degrees below 2,450 for its prime-avoidance
lemma. Its binary towers are governed by the explicitly evaluated norm
square class, including the possible nonsplit arithmetic extension.
The Stern and Wall finite checks are diagnostics of independently proved
uniform formulas. They are not extrapolated into all-degree conclusions.

The report renderer is
`scripts/galois_further_20261213/build_report.py`. It records SHA-256
digests of the included proof sources in the accompanying build manifest.
Three XeLaTeX passes produce the contents and cross-references; the final
PDF is inspected by page rendering in addition to log and text checks.
'''
parts.append(appendix)
full='\n\n'.join(parts)
full=re.sub(r'\]\(([a-z0-9-]+\.html(?:#[^)]*)?)\)',r'](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/\1)',full)
full=full.replace('\u2011','-').replace('\u2010','-').replace('\u2013','--').replace('\u2014','---').replace('\u2212','-')
def normalize_multitag_display(match):
 value=match.group(1)
 if value.count(r'\tag{')>1:
  value=re.sub(r'\\(?:begin|end)\{(?:split|aligned)\}','',value).strip()
  return '\n\\begin{align*}\n'+value+'\n\\end{align*}\n'
 return match.group(0)
full=re.sub(r'\\\[([\s\S]*?)\\\]',normalize_multitag_display,full)
stem=out/'Galois_further_completions_2026-12-13'
md,tex,pdf=[stem.with_suffix(ext) for ext in ('.md','.tex','.pdf')]
md.write_text(full)
subprocess.run(['pandoc',str(md),'--from=markdown+tex_math_single_backslash',
 '--standalone','--toc','--number-sections','--top-level-division=chapter',
 '--to=latex','-o',str(tex)],check=True)
latex=tex.read_text()
def break_code(match):
 value=match.group(1)
 if re.fullmatch(r'[A-Za-z0-9/_.\\-]+',value) and ('_' in value or '/' in value):
  return r'\path{'+value.replace(r'\_','_')+'}'
 return match.group(0)
latex=re.sub(r'\\texttt\{([^{}]+)\}',break_code,latex)
latex=re.sub(r'\{([^{}]+)\\brack\s+([^{}]+)\}',
 lambda m:r'\genfrac{[}{]}{0pt}{}{'+m.group(1)+'}{'+m.group(2)+'}',latex)
tex.write_text(latex)
for _ in range(3):
 subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error',
  '-output-directory',str(out),str(tex)],check=True,
  stdout=subprocess.DEVNULL,cwd=out)
manifest=dict(pdf=str(pdf),pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),
 proof_chapters=len(source_hashes),source_sha256=source_hashes,
 overview_included=review_bytes is not None,
 overview_sha256=hashlib.sha256(review_bytes).hexdigest() if review_bytes is not None else None,
 pending_sources=missing)
stem.with_suffix('.build.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(manifest,indent=2))
