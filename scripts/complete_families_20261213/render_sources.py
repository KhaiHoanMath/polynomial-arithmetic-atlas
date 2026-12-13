#!/usr/bin/env python3
"""Reproduce the family-separated HTML from the retained original TeX sources. Requires Pandoc."""
from pathlib import Path
import re, json, shutil, subprocess, html, hashlib, zipfile, sys
ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'content/named-updates/2026-12-13-complete-families'
INPUT=BASE/'source'
R2=INPUT/'round2'
R1=INPUT/'round1'
CHECK='--check' in sys.argv
def write_output(path,body):
 if CHECK:
  if not path.exists() or path.read_text()!=body:raise SystemExit('Generated content differs: '+str(path.relative_to(ROOT)))
 else:path.write_text(body)
BASE.mkdir(parents=True,exist_ok=True)
SOURCE=BASE/'source'; SOURCE.mkdir(exist_ok=True)
def rd(p):return p.read_text()
def before(s,m):return s[:s.index(m)]
def after(s,m):return s[s.index(m):]
def between(s,a,b):return s[s.index(a):s.index(b)]
def section(t,b):return '\\section{'+t+'}\n'+b
notes=[]
def note(slug,title,body,family,description,sources):
 notes.append(dict(slug=slug,title=title,tex=body,family=family,description=description,sources=sources))
r1=rd(R1/'atlas_complete_families_2026-12-13.tex')
note('weighted-divisor-signed-quintic-powers','Weighted divisor quintics: all signed weights and powers',between(r1,'\\section{Weighted divisor quintics:','\\section{Meixner polynomials'),'weighted-divisor','All coprime signed squarefree weights and every input power, with exact norm, discriminant and cyclotomic compatibility.',['round1/atlas_complete_families_2026-12-13.tex'])
note('weighted-divisor-prime-step-powers','Weighted divisor polynomials with an arbitrary prime step',rd(R2/'round2_arithmetic/weighted_prime_step_section.tex'),'weighted-divisor','An unbounded prime-step classification, with exact groups after every power and the complete signed degree-thirteen family.',['round2/round2_arithmetic/weighted_prime_step_section.tex'])
q=rd(R2/'round2_root/positive_q_families.tex')
local=before(q,'\\subsection{Wall,').replace('\\section{Fixed positive bases: Wall and little \\(q\\)-Jacobi}','\\section{Local cycles, parameter powers and independent radicals}')
note('positive-q-local-monodromy','Local cycles and independent radicals for positive q-families',local,'positive-q-monodromy','Two local lemmas for pure cycles and full cyclic wreath products, including the arithmetic constant-field argument.',['round2/round2_root/positive_q_families.tex'])
wall=between(q,'\\subsection{Wall,','The following exact finite-sum identities').replace('\\subsection{Wall, \\(q\\)-Charlier and \\(q\\)-Laguerre}','\\section{Wall polynomials at every positive base}')
note('wall-positive-base-powers','Wall polynomials: every positive base and both powers',wall,'wall','Full geometric and arithmetic groups for every positive nonunit base, every degree and simultaneous coordinate and parameter powers.',['round2/round2_root/positive_q_families.tex'])
little=after(q,'\\subsection{Little \\(q\\)-Jacobi').replace('\\subsection{Little \\(q\\)-Jacobi with a fixed positive shape}','\\section{Little \\(q\\)-Jacobi with a fixed positive shape}')
note('little-q-jacobi-positive-shape-powers','Little q-Jacobi: fixed positive shapes and both powers',little,'little-q-jacobi','All degrees and both powers in the two positive-shape ranges, with the stated complex-shift condition.',['round2/round2_root/positive_q_families.tex'])
note('q-hahn-positive-shape-powers','q-Hahn: every cutoff and both powers at positive shapes',rd(R2/'round2_root/q_hahn_positive.tex'),'q-hahn','Every N at least n, including the grid-factor regime and the endpoint shift, with exact arithmetic groups.',['round2/round2_root/q_hahn_positive.tex'])
mei=rd(R2/'generic_completion/meixner_section.tex')
poll_start=mei.index('\\begin{corollary}\\label{cor:meixner-pollaczek-positive}')
poll_end=mei.index('\\begin{corollary}\\label{cor:meixner-positive-wreath}')
poll=mei[poll_start:poll_end]
mei=(mei[:poll_start]+mei[poll_end:]).replace('\\subsection{Meixner--Pollaczek and affine powers}','\\subsection{Affine spectral powers}')
note('meixner-positive-shape-groups','Meixner polynomials: every positive real shape',mei,'meixner','A uniform symmetric-group proof for every positive real shape and every degree, using a simple collision and primitivity.',['round2/generic_completion/meixner_section.tex'])
poll=section('Every positive Meixner--Pollaczek shape',r'''The angular coordinate \(T=e^{i\varphi}\) is an indeterminate. Write \(Q_{n,a}(Y,p)=\sum_{j=0}^n\binom njY^{\underline j}(a+j)_{n-j}p^{n-j}\), with rising and falling factorials as in the \href{meixner-positive-shape-groups.html}{Meixner seed theorem}. That theorem proves group \(S_n\) for every fixed \(a>0\), including arbitrary positive powers of its native parameter.
'''+poll+r'''
\subsection{Affine coordinate powers}
The \href{meixner-all-complex-shifts.html}{Meixner complex-shift theorem} also proves the following consequence. For \(\lambda>0\), \(A\ne0\), \(n,d,r\ge1\), and \(B\in\mathbb C\setminus\{i\lambda,-i\lambda\}\), the polynomial \(P_n^{(\lambda)}(A X^d+B;T^r)\) has group \(C_d\wr S_n\) over \(\mathbb C(T)\). In particular every real shift is permitted. Under the displayed affine identification the Meixner shift is \(-\lambda-iB\); it equals \(0\) or \(-2\lambda\) exactly at those two excluded shifts. The same identification transfers the \href{meixner-six-integer-shapes.html}{complete norm-index classification} to every shift when \(2\lambda\in\{1,2,3,4,5,6\}\). These are function-field assertions; the angle is not specialized.
''')
note('meixner-pollaczek-positive-shape-groups','Meixner–Pollaczek: positive shapes and angular powers',poll,'meixner-pollaczek','All positive shapes, degrees and angular powers, with affine coordinate powers and their two distinguished shifts.',['round2/generic_completion/meixner_section.tex','round2/round2_generic/meixner_all_shifts_section.tex'])
for slug,title,path,desc in [
 ('meixner-all-complex-shifts','Meixner: every nonexceptional complex shift','round2_generic/meixner_all_shifts_section.tex','Every positive shape, every nonexceptional complex shift and both power exponents in both parameter conventions.'),
 ('meixner-distinguished-shift-groups','Meixner: the exact groups at the two distinguished shifts','round2_generic/meixner_origin_supplement.tex','Exact norm-index actions for all positive shapes in the stated degree and power ranges.'),
 ('meixner-six-integer-shapes','Meixner: six complete integer shapes and every shift','round2_generic/meixner_integer_shapes_complete.tex','Every degree, every complex shift and both powers at shapes one through six, with complete factorization exceptions.'),
 ('meixner-integer-origin-arithmetic','Meixner: explicit arithmetic groups at the integer origins','round2_generic/meixner_integer_arithmetic_sharpening.tex','The full semilinear group or its precise quadratic index-two subgroup, and the exact radical constant fields.')]:
 note(slug,title,rd(R2/path),'meixner',desc,['round2/'+path])
clas=rd(R2/'classical_completion/classical_section.tex')
defs=between(clas,'\\subsection{Definitions}','\\subsection{Theorem W:')
wilson=section('Every positive fixed Wilson pair',defs+between(clas,'\\subsection{Theorem W:','\\subsection{Theorem H:'))
note('wilson-positive-pair-groups','Wilson polynomials: every positive fixed pair',wilson,'wilson','All degrees and coordinate powers for every positive fixed pair, with the exact arithmetic action.',['round2/classical_completion/classical_section.tex'])
cdhdefs=r'''\subsection{Definition and root actions}
Put \(P_k(Y;a)=\prod_{i=0}^{k-1}(Y+(a+i)^2)\) and
\[
S_n(Y;a,b,c)=\sum_{k=0}^n\frac{(-n)_k}{k!}(a+b+k)_{n-k}(a+c+k)_{n-k}P_k(Y;a).
\]
Its leading coefficient is \((-1)^n\). The monic normalization is \(\widehat S_n=(-1)^nS_n\). Write \(\mathcal W_{m,n}=C_m^n\rtimes S_n\) and \(\mathcal A_{m,n}=C_m^n\rtimes(S_n\times(\mathbb Z/m\mathbb Z)^\times)\), in their natural actions on \(mn\) roots. The parameter \(b\) is transcendental. These are continuous dual Hahn polynomials; classical Hahn polynomials have a different normalization and different parameters.
'''
cdh=section('Rational fixed sum lines for continuous dual Hahn polynomials',cdhdefs+after(clas,'\\subsection{Theorem H:'))
cdh=cdh.replace('Theorem H: fifty-four complete rational sum lines','The initial fifty-four rational sum lines')
note('continuous-dual-hahn-rational-sum-groups','Continuous dual Hahn: rational sum lines and exact exceptions',cdh,'continuous-dual-hahn','The Laguerre-limit seed theorem, its split quadratic exception and the exact cyclic-power actions.',['round2/classical_completion/classical_section.tex'])
for slug,title,path,desc in [
 ('continuous-dual-hahn-fractional-sum-groups','Continuous dual Hahn: completing both fractional sum lines','round2_classical/fractional_sum_lines.tex','Universal discriminant certificates complete the rational sum lines one third and five thirds in every degree.'),
 ('continuous-dual-hahn-integral-sum-groups','Continuous dual Hahn: the sum-two line','round2_classical/sigma_two_integral_primes.tex','All degrees under the exact denominator condition, with an odd-valuation theorem and ten universal certificates.'),
 ('continuous-dual-hahn-positive-powers','Continuous dual Hahn: positive fixed shapes and both powers','round2_classical/positive_hahn_native_powers.tex','A private simple zero removes the balanced-shape restriction on the solved positive seed families.'),
 ('continuous-dual-hahn-morse-compositions','Continuous dual Hahn: fixed Morse substitutions','round2_classical/positive_hahn_compositions.tex','An interval of transverse levels, complete fixed Morse families and arbitrary maps with an independent translation.')]:
 body=rd(R2/path).replace('positive Hahn shapes','positive continuous dual Hahn shapes').replace('positive fixed Hahn pair','positive fixed continuous dual Hahn pair')
 note(slug,title,body,'continuous-dual-hahn',desc,['round2/'+path])
for slug,title,path,desc in [
 ('wilson-positive-morse-compositions','Wilson polynomials: fixed Morse substitutions and parameter powers','round2_classical/positive_wilson_compositions.tex','Every positive fixed pair, explicit whole Morse families and independent powers of both free parameters.'),
 ('wilson-nonreal-morse-compositions','Wilson polynomials: nonreal critical values','round2_classical/wilson_complex_morse_addendum.tex','Complex Morse substitutions at nonintegral shape difference, including X to the m plus X and both parameter powers.')]:
 note(slug,title,rd(R2/path),'wilson',desc,['round2/'+path])

common_q=r'''Write \((z;q)_k=\prod_{i=0}^{k-1}(1-zq^i)\), with empty product \(1\). Fix \(q>0\), \(q\ne1\), integers \(n,d,r\ge1\), and \(A,D\in\mathbb C^\times\). The parameter is transcendental. The finite sums below are polynomial continuations of the standard terminating definitions in Koekoek--Swarttouw (1998); scalar normalization does not change a splitting field.
'''
charlier=r'''\section{The complete positive-base theorem}
'''+common_q+r'''
Define
\[
\mathcal C_{n,q}(Y,c)=\sum_{k=0}^n\frac{(q^{-n};q)_k(Y;q)_k}{(q;q)_k}(-q^{n+1})^k c^{n-k}=c^n C_n(Y;c;q).
\]
Then \(\mathcal C_{n,q}(A X^d,D t^r)\) is irreducible of degree \(nd\) over \(\mathbb C(t)\), with group \(C_d\wr S_n\). For rational \(q,A,D\), the group over \(\mathbb Q(t)\) is \(C_d^n\rtimes(S_n\times(\mathbb Z/d\mathbb Z)^\times)\), with constant field \(\mathbb Q(\zeta_d)\).
\subsection{Proof by the exact Wall transformation}
Let \(H_{n,q}\) be the polynomial normalization defined in the \href{wall-positive-base-powers.html}{Wall proof}. The finite \(q\)-binomial expansion of each \((Y;q)_k\), followed by collection of the powers of \(Y\), gives
\[
\mathcal C_{n,q}(Y,c)=q^{n(n+1)/2}H_{n,q^{-1}}(Y,-c).
\]
Both sides are polynomials in \(Y,c\), so the identity also holds at canceled parameter values. Since \(q^{-1}>0\) and \(q^{-1}\ne1\), the complete Wall theorem applies with coordinate multiplier \(A\) and parameter multiplier \(-D\). The nonzero scalar changes neither roots nor splitting field. This proves every assertion, including both independent powers. The arithmetic statement also follows from the \href{positive-q-local-monodromy.html}{semilinear upper bound and contained roots of unity}.
\subsection{Scope and source}
This is the ordinary \(q\)-Charlier family, not the alternative normalization. It fixes the base and leaves the parameter \(t\) free. The proof gives all degrees, not a numerical-specialization theorem. See \href{https://tudelft.roelofkoekoek.nl/documents/as98.pdf}{Koekoek--Swarttouw (1998), Sections 3.20 and 3.23}, for the terminating definitions. The retained verifier reconstructs the transformation by exact coefficient arithmetic.
'''
note('q-charlier-positive-base-powers','q-Charlier polynomials: every positive base and both powers',charlier,'q-charlier','All positive nonunit bases and both arbitrary power exponents, with exact semilinear arithmetic groups.',['round2/round2_root/positive_q_families.tex'])
qlag=r'''\section{The complete positive-base theorem}
'''+common_q+r'''
Define
\[
\mathcal L_{n,q}(Y,z)=\sum_{k=0}^n\frac{(q^{-n};q)_k(-Y;q)_k}{(q;q)_k}q^{(n+1)k}z^{n-k}.
\]
In the standard notation this is \(z^n(q;q)_nL_n^{(\alpha)}(Y;q)\), where \(z=q^{-\alpha}\). The algebraic parameter in this theorem is \(z\), and its specialization is \(z=D t^r\). For every displayed choice, \(\mathcal L_{n,q}(A X^d,D t^r)\) is irreducible of degree \(nd\) over \(\mathbb C(t)\), with group \(C_d\wr S_n\). For rational \(q,A,D\), its arithmetic group is \(C_d^n\rtimes(S_n\times(\mathbb Z/d\mathbb Z)^\times)\), with constant field \(\mathbb Q(\zeta_d)\).
\subsection{Proof by the exact Wall transformation}
The finite \(q\)-binomial identity, applied to \((-Y;q)_k\), gives the polynomial identity
\[
\mathcal L_{n,q}(Y,z)=(-1)^nq^{n(n+1)/2}H_{n,q^{-1}}(-Y,z),
\]
where \(H\) is the normalization in the \href{wall-positive-base-powers.html}{Wall theorem}. Apply that theorem at base \(q^{-1}\), with multipliers \(-A,D\). The scalar is nonzero, so this proves the exact degree, irreducibility, geometric action and arithmetic action. See also the \href{positive-q-local-monodromy.html}{local Kummer and arithmetic argument}.
\subsection{Scope and source}
The statement fixes \(q\) and varies its algebraic shape coordinate \(z=q^{-\alpha}\). It does not assert the same group after fixing a numerical value of \(z\), or for arbitrary rational substitutions in \(Y\). The normalizations are in \href{https://tudelft.roelofkoekoek.nl/documents/as98.pdf}{Koekoek--Swarttouw (1998), Sections 3.20 and 3.21}. The transformation is independently checked by the retained exact verifier.
'''
note('q-laguerre-positive-base-powers','q-Laguerre polynomials: every positive base and both powers',qlag,'q-laguerre','The algebraic shape coordinate and both arbitrary powers, with exact geometric and arithmetic groups.',['round2/round2_root/positive_q_families.tex'])

intro_by_slug={
 'weighted-divisor-signed-quintic-powers':r'<p class="named-note"><strong>Position in the family.</strong> This is the complete signed quintic proof. The <a href="weighted-divisor-prime-step-powers.html">prime-step theorem</a> gives the unbounded-degree extension, including every odd prime step and the exact discriminant-selected group.</p>',
 'weighted-divisor-prime-step-powers':r'<p class="named-note"><strong>Current scope.</strong> The structural supplement at the end proves the displayed exact subgroup formula for every signed squarefree coprime pair and every odd prime \\(s\\ge5\\), allowing a square discriminant. The first theorem isolates four ranges where the seed is always symmetric. The <a href="weighted-divisor-signed-quintic-powers.html">quintic companion</a> supplies \\(s=3\\). These two proofs give the complete prime-step classification recorded in the catalogue.</p>',
 'meixner-positive-shape-groups':r'<p class="named-note"><strong>Seed and later extensions.</strong> This page proves the symmetric seed group and the first simple collision for every positive shape. The <a href="meixner-all-complex-shifts.html">complex-shift theorem</a> uses those facts to cover every shift except the two norm origins. The <a href="meixner-six-integer-shapes.html">six-integer-shape theorem</a> covers every shift, including the exact origin exceptions.</p>',
 'meixner-distinguished-shift-groups':r'<p class="named-note"><strong>Dependencies.</strong> The polynomial normalization and simple collision are in the <a href="meixner-positive-shape-groups.html">positive-shape seed proof</a>. The Coxeter ratio-lifting lemma and endpoint disjointness are proved in the <a href="meixner-all-complex-shifts.html">complex-shift note</a>. They are used below with the exact degree and power restrictions stated in the theorem.</p>',
 'meixner-six-integer-shapes':r'<p class="named-note"><strong>Dependencies and exact exceptions.</strong> Use the normalization in the <a href="meixner-positive-shape-groups.html">seed proof</a>, the <a href="meixner-all-complex-shifts.html">nonexceptional-shift theorem</a>, and the <a href="meixner-distinguished-shift-groups.html">norm-index action and arithmetic constants</a>. This note removes the origin restrictions for the six stated integer shapes; the direct degree-one factorization remains explicit.</p>',
 'meixner-integer-origin-arithmetic':r'<p class="named-note"><strong>Scope.</strong> This is the explicit arithmetic form of the <a href="meixner-six-integer-shapes.html">six-shape classification</a> at both native origins and the direct shift \\(B=-a\\), for \\(n\\ge2\\). Rational nonzero coordinate and parameter scales are allowed. The direct shift \\(B=0\\) uses the separate norm table in that companion.</p>',
 'continuous-dual-hahn-rational-sum-groups':r'<p class="named-note"><strong>Current family guide.</strong> This foundational proof gives fifty-four rational sum lines and the unique split quadratic. The <a href="continuous-dual-hahn-fractional-sum-groups.html">fractional supplement</a> completes the two omitted fractional lines, giving fifty-six lines. The <a href="continuous-dual-hahn-integral-sum-groups.html">sum-two supplement</a> adds its precise denominator family. Positive solved pairs then admit <a href="continuous-dual-hahn-positive-powers.html">both powers</a> and <a href="continuous-dual-hahn-morse-compositions.html">fixed Morse substitutions</a>.</p>',
 'continuous-dual-hahn-fractional-sum-groups':r'<p class="named-note"><strong>Normalization and foundation.</strong> The finite definition of \\(S_n\\), the Laguerre limit, rational split fiber, and cyclic-power lift are proved in the <a href="continuous-dual-hahn-rational-sum-groups.html">rational-sum seed note</a>. This supplement handles the two additional sum lines and explicitly corrects the cyclic-cubic omission in the cited Laguerre theorem.</p>',
 'continuous-dual-hahn-integral-sum-groups':r'<p class="named-note"><strong>Normalization and foundation.</strong> Use the continuous dual Hahn finite sum and regular split fiber in the <a href="continuous-dual-hahn-rational-sum-groups.html">rational-sum note</a>. The universal discriminant method is introduced in the <a href="continuous-dual-hahn-fractional-sum-groups.html">fractional supplement</a>. The denominator restriction in the theorem below is part of the proved scope.</p>',
 'continuous-dual-hahn-positive-powers':r'<p class="named-note"><strong>Seed scope.</strong> The private-zero lemma below holds for every positive real pair. The full wreath-group conclusion additionally uses a symmetric seed, proved here for positive rational pairs on the <a href="continuous-dual-hahn-fractional-sum-groups.html">fifty-six sum lines</a> and the <a href="continuous-dual-hahn-integral-sum-groups.html">sum-two denominator family</a>. The normalization and recurrence are in the <a href="continuous-dual-hahn-rational-sum-groups.html">seed note</a>.</p>',
 'continuous-dual-hahn-morse-compositions':r'<p class="named-note"><strong>Dependencies.</strong> Equations (PN3)–(PN4) and the private-zero argument are in the <a href="continuous-dual-hahn-positive-powers.html">positive-pair power note</a>. The seed-group condition below is known on the <a href="continuous-dual-hahn-fractional-sum-groups.html">fifty-six rational sum lines</a> and the <a href="continuous-dual-hahn-integral-sum-groups.html">sum-two denominator family</a>. The level lemma itself holds for every positive real pair.</p>',
 'wilson-positive-morse-compositions':r'<p class="named-note"><strong>Dependencies.</strong> The finite Wilson definition and symmetric seed proof are in the <a href="wilson-positive-pair-groups.html">positive-pair seed note</a>. The unconditional continuous dual Hahn level lemma, and the block-disjointness arguments labeled (PC4)–(PC6), are in the <a href="continuous-dual-hahn-morse-compositions.html">Morse-composition method</a>; they apply to every positive pair at the level-lemma stage. The Wilson conclusions below have no fixed-sum restriction.</p>',
 'wilson-nonreal-morse-compositions':r'<p class="named-note"><strong>Dependencies.</strong> The <a href="wilson-positive-pair-groups.html">Wilson seed proof</a> and the <a href="wilson-positive-morse-compositions.html">real-critical-value and parameter-power theorem</a> provide the preceding results used here. This addendum keeps the nonintegral shape-difference hypothesis and proves a further fixed complex-Morse family.</p>'
}
for n in notes:
 if n['family'] in ('continuous-dual-hahn','wilson'):
  n['tex']=re.sub(r'(?<!dual )\bHahn\b','continuous dual Hahn',n['tex'])
paths=sorted(set(p for n in notes for p in n['sources']))
for rel in paths:
 p=(R1/rel[len('round1/'):]) if rel.startswith('round1/') else R2/rel[len('round2/'):]
 out=SOURCE/rel;out.parent.mkdir(parents=True,exist_ok=True)
 if p.resolve()!=out.resolve():shutil.copyfile(p,out)
labels={}
for n in notes:
 counters={}; eqnums={}; stmtmap={}
 # One aligned display has one visible tag. Its row labels share that number.
 display=re.compile(r'\\begin\{(equation\*?|align\*?|gather\*?|multline\*?|alignat\*?)\}([\s\S]*?)\\end\{\1\}|\\\[([\s\S]*?)\\\]')
 eqcounter=0
 for block in display.finditer(n['tex']):
  keys=[k for k in re.findall(r'\\label\{([^}]+)\}',block[0]) if k.startswith('eq:')]
  if keys:
   eqcounter+=1
   for k in keys:eqnums[k]=eqcounter
 for env,kind in [('theorem','thm'),('lemma','lem'),('corollary','cor'),('proposition','prop')]:
  for num,block in enumerate(re.finditer(r'\\begin\{'+env+r'\}([\s\S]*?)\\end\{'+env+r'\}',n['tex']),1):
   for k in re.findall(r'\\label\{([^}]+)\}',block[1]):
    if k.startswith(kind+':'):stmtmap[k]=num
 for match in re.finditer(r'\\label\{([^}]+)\}',n['tex']):
  key=match[1]
  if key in labels:continue
  kind=key.split(':')[0];counters[kind]=counters.get(kind,0)+1
  number=eqnums.get(key,stmtmap.get(key,counters[kind]))
  labels[key]={'slug':n['slug'],'id':re.sub('[^a-z0-9-]','-',key.lower()),'kind':kind,'number':number,'title':n['title']}
  if kind in ('sec','subsec'):
   headings=list(re.finditer(r'\\(?:sub)*section\{',n['tex'][:match.start()]))
   if headings:
    start=headings[-1].end();pos=start;depth=1
    while pos<len(n['tex']) and depth:
     depth+=(n['tex'][pos]=='{')-(n['tex'][pos]=='}');pos+=1
    labels[key]['title']=n['tex'][start:pos-1]

DISPLAY_MATH=re.compile(
 r'\\begin\{(?P<env>equation\*?|align\*?|gather\*?|multline\*?|alignat\*?|flalign\*?|displaymath)\}'
 r'(?P<envbody>[\s\S]*?)\\end\{(?P=env)\}'
 r'|\\\[(?P<bracket>[\s\S]*?)\\\]|\$\$(?P<dollar>[\s\S]*?)\$\$')

def protect_leading_math_brackets(tex):
 # Pandoc accepts optional arguments after these environment openers and
 # silently consumes a mathematical [K:F] there. An empty math group stops
 # that parser ambiguity without changing the displayed expression.
 return re.sub(
  r'(\\begin\{(?:equation\*?|align\*?|gather\*?|multline\*?|alignat\*?|flalign\*?|displaymath)\}'
  r'(?:\s|%[^\n]*(?:\n|$))*)(?=\[)',lambda m:m[1]+'{}',tex)

def compact_math(tex):
 tex=html.unescape(tex)
 tex=re.sub(r'(?<!\\)%[^\n]*','',tex)
 tex=re.sub(r'\\label\{[^}]+\}','',tex)
 tex=re.sub(r'\s+','',tex)
 if tex.startswith(r'\[') and tex.endswith(r'\]'):tex=tex[2:-2]
 tex=re.sub(r'^\\begin\{(?:aligned|gathered|split|alignedat)\}(?:\[[tbc]\])?(?:\{\d+\})?','',tex)
 while tex.startswith('{}'):tex=tex[2:]
 return tex

def guard_leading_math_brackets(source,rendered,slug):
 # Compare corresponding display blocks, not an unconstrained substring
 # elsewhere in the page: another mention of [K:F] must not hide its loss.
 displays=list(DISPLAY_MATH.finditer(source));targets=[]
 for index,m in enumerate(displays):
  raw=next(m[k] for k in ('envbody','bracket','dollar') if m[k] is not None)
  math=compact_math(raw)
  if not math.startswith('['):continue
  depth=0
  for pos,char in enumerate(math):
   if char=='[':depth+=1
   elif char==']':
    depth-=1
    if depth==0:
     targets.append((index,math[:pos+1]));break
  else:raise ValueError('Unclosed leading math bracket in '+slug)
 if targets:
  # Before editorial cleanup Pandoc wraps displays in spans; retained HTML
  # has the same ordered displays with only the outer TeX delimiters.
  if '<span class="math display">' in rendered:
   output=re.findall(r'<span class="math display">([\s\S]*?)</span>',rendered)
  else:
   output=[next(m[k] for k in ('envbody','bracket','dollar') if m[k] is not None)
           for m in DISPLAY_MATH.finditer(rendered)]
  if len(output)!=len(displays):raise ValueError('Display count differs while guarding field degrees in '+slug)
  for index,prefix in targets:
   if not compact_math(output[index]).startswith(prefix):
    raise ValueError('Leading bracket expression lost in '+slug+' display '+str(index+1)+': '+prefix)
 return len(targets)

def check_rendered_math():
 # Importable by the source-fidelity verifier: no Pandoc invocation needed.
 return sum(guard_leading_math_brackets(n['tex'],(BASE/(n['slug']+'.html')).read_text(),n['slug']) for n in notes)

def make_html(n):
 tex=n['tex']
 if n['slug']!='positive-q-local-monodromy':
  tex=tex.replace(r'\eqref{eq:q-arithmetic}',r'\href{positive-q-local-monodromy.html#eq-q-arithmetic}{the shared arithmetic formula}')
  tex=tex.replace(r'Lemma~\ref{lem:q-cluster}',r'\href{positive-q-local-monodromy.html#lem-q-cluster}{the local-cluster lemma}')
  tex=tex.replace(r'Lemma~\ref{lem:q-private}',r'\href{positive-q-local-monodromy.html#lem-q-private}{the private-valuation lemma}')
  tex=tex.replace(r'Theorems~\ref{thm:wall-positive} and \ref{thm:little-q-positive}',r'The \href{wall-positive-base-powers.html#thm-wall-positive}{Wall theorem} and the \href{little-q-jacobi-positive-shape-powers.html#thm-little-q-positive}{little q-Jacobi theorem}')
 tex=re.sub(r'\\cite(?:\[([^\]]+)\])?\{KS98\}',lambda m:r'\href{https://tudelft.roelofkoekoek.nl/documents/as98.pdf}{Koekoek--Swarttouw (1998)'+(', '+m[1] if m[1] else '')+'}',tex)
 tex=re.sub(r'Section~(?=\\ref\{(?:sec|subsec):)', '',tex)
 def reflink(m):
  if m[2] not in labels:return m[0]
  info=labels[m[2]]
  text=info['title'] if info['kind'] in ('sec','subsec') else ('('+str(info['number'])+')' if m[1]=='eqref' else str(info['number']))
  return r'\href{'+info['slug']+'.html#'+info['id']+'}{'+text+'}'
 tex=re.sub(r'\\(eqref|ref)\{([^}]+)\}',reflink,tex)
 p=subprocess.run(['pandoc','-f','latex','-t','html5','--mathjax','--wrap=none'],input=protect_leading_math_brackets(tex),text=True,capture_output=True,check=True)
 n['leadingBracketDisplays']=guard_leading_math_brackets(tex,p.stdout,n['slug'])
 body=re.sub(r'<(/?)h([1-6])\b',lambda m:'<'+m[1]+'h'+str(min(6,int(m[2])+1)),p.stdout)
 # A TeX paragraph may follow a subsection without a subsubsection. Keep
 # sibling relationships while closing those gaps in the HTML outline.
 heading_stack=[]
 def heading_level(m):
  raw=int(m[1])
  while heading_stack and heading_stack[-1][0]>=raw:heading_stack.pop()
  level=min(raw,(heading_stack[-1][1] if heading_stack else 1)+1)
  heading_stack.append((raw,level))
  return '<h'+str(level)+m[2]+'>'+m[3]+'</h'+str(level)+'>'
 body=re.sub(r'<h([2-6])([^>]*)>([\s\S]*?)</h\1>',heading_level,body)
 def mathspan(m):
  cls,math=m[1],m[2];keys=re.findall(r'\\label\{([^}]+)\}',math)
  clean=re.sub(r'\\label\{[^}]+\}','',math)
  # TeX permits an inline math switch inside a text box, while the site's
  # delimiter scanner intentionally rejects nested public math delimiters.
  clean=re.sub(r'\\text\{([^{}]*?)\\\((.*?)\\\)([^{}]*?)\}',lambda x:r'\text{'+x[1]+'}'+x[2]+r'\text{'+x[3]+'}',clean)
  anchors=''.join('<span id="'+labels[k]['id']+'"></span>' for k in keys if k in labels)
  eqs=[labels[k] for k in keys if k in labels and labels[k]['kind']=='eq']
  if eqs and '\\tag{' not in clean:clean=clean.replace('\\]',r'\tag{'+str(eqs[0]['number'])+'}'+r'\]')
  return anchors+clean
 body=re.sub(r'<span class="math (display|inline)">([\s\S]*?)</span>',mathspan,body)
 for key,info in labels.items():
  if info['slug']!=n['slug']:continue
  body=body.replace('id="'+key+'"','id="'+info['id']+'"')
  if info['kind']!='eq' and 'id="'+info['id']+'"' not in body:body='<span id="'+info['id']+'"></span>\n'+body
 body=re.sub(r' label="[^"]*"', '',body)
 statement_counts={}
 def statement_heading(m):
  kind=m[1];statement_counts[kind]=statement_counts.get(kind,0)+1
  return m[0]+'<strong>'+kind.title()+' '+str(statement_counts[kind])+'.</strong> '
 body=re.sub(r'<div class="(theorem|lemma|corollary|proposition)">\s*<p>',statement_heading,body)
 first=re.search(r'<h2\b[^>]*>',body)
 if first:body=body[:first.start()]+'<span id="'+n['slug']+'-theorem"></span>\n'+body[first.start():]
 else:body='<h2 id="'+n['slug']+'-theorem">Theorem and proof</h2>\n'+body
 companions=[x for x in notes if x['family']==n['family'] and x['slug']!=n['slug']]
 if companions:body='<aside class="named-scope-note"><p><strong>Read this family.</strong> '+' · '.join('<a href="'+x['slug']+'.html">'+html.escape(x['title'])+'</a>' for x in companions)+'</p></aside>\n'+body
 if n['slug'] in intro_by_slug:body=intro_by_slug[n['slug']].replace('\\\\','\\')+'\n'+body
 body='<!-- Family-separated edition of the supplied 13 December 2026 research sources. -->\n'+body
 if re.search(r'\\(?:eqref|ref|label)\{',body):raise ValueError('Unresolved TeX label in '+n['slug'])
 if 'data-reference=' in body:raise ValueError('Unresolved cross-reference in '+n['slug'])
 write_output(BASE/(n['slug']+'.html'),body)
 return body
def main():
 for n in notes:make_html(n)
 config={'folder':'2026-12-13-complete-families','chapters':[]}
 for n in notes:
  config['chapters'].append({k:n[k] for k in ['slug','title','description']}|{'folder':config['folder'],'manifest':n['slug']+'.json','dateLabel':'13 December 2026','numberedSections':True})
 write_output(BASE/'chapters.json',json.dumps(config,indent=2,ensure_ascii=False)+'\n')
 write_output(BASE/'proof-source-map.json',json.dumps([{'slug':n['slug'],'family':n['family'],'sources':n['sources']} for n in notes],indent=2)+'\n')
 print('Rendered',len(notes),'family/method notes; guarded',sum(n['leadingBracketDisplays'] for n in notes),'leading-bracket displays')

if __name__=='__main__':main()

