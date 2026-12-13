#!/usr/bin/env python3
"""Render five family-separated adjacent-polynomial proofs from the supplied TeX.

The general Kummer argument is retained once. Each family page contains its
normalization, complete theorem, seed proof, arithmetic action and linear
boundary. The supplied manuscript remains unchanged in literature/manuscripts.
Run with --check to verify that committed HTML agrees with this renderer.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "literature/manuscripts/2026-12-13-galois-completions/adjacent_classical_power_groups.tex"
OUTPUT = ROOT / "content/named-updates/2026-12-13-galois-completions"
METHOD = "adjacent-pencil-power-method"
TITLES = {
    METHOD: "Adjacent polynomial pencils: the common power theorem",
    "adjacent-hermite-power-groups": "Adjacent Hermite polynomials: every shift and both powers",
    "adjacent-laguerre-power-groups": "Adjacent Laguerre polynomials: every shift and both powers",
    "adjacent-jacobi-power-groups": "Adjacent Jacobi polynomials: every shift and both powers",
    "adjacent-chebyshev-power-groups": "Four adjacent Chebyshev families: every shift and both powers",
}


def between(text: str, first: str, last: str) -> str:
    start = text.index(first)
    return text[start:text.index(last, start)]


def link(slug: str, label: str, anchor: str = "") -> str:
    return r"\href{" + slug + ".html" + ("#" + anchor if anchor else "") + "}{" + label + "}"


REFERENCES = r"""
\section{Sources and scope}\label{references}
The parameter \(T\) is indeterminate throughout. The statements classify
function-field Galois groups and do not assert the same group after every
numerical specialization. The classical orthogonality and differential
identities are established literature; the additional calculation determines
the full actions after every shift and both powers in the stated ranges.
No historical-priority claim is made from a literature search alone.
\begin{itemize}
\item NIST Digital Library of Mathematical Functions,
\href{https://dlmf.nist.gov/18.3}{Section 18.3} (definitions and orthogonality),
\href{https://dlmf.nist.gov/18.5}{Section 18.5} (finite representations), and
\href{https://dlmf.nist.gov/18.9}{Section 18.9} (recurrences and derivatives).
\item H. W. Lenstra, \emph{Galois Groups of Radical Extensions},
\href{https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf}{Theorem 1.1},
for Kummer duality. The relation module needed here is calculated in the proof.
\item M. Sawa and Y. Uchida, \emph{Discriminants of classical quasi-orthogonal
polynomials with application to Diophantine equations}, Journal of the
Mathematical Society of Japan 71 (2019), 831--860,
\href{https://doi.org/10.2969/jmsj/79877987}{doi:10.2969/jmsj/79877987}.
This is predecessor work on adjacent classical discriminants; the seed and
power-group arguments used here are displayed explicitly.
\item K.-H. Nguyen-Dang, Polynomial Arithmetic Atlas,
\href{adjacent-chebyshev-actions.html}{Adjacent Chebyshev actions},
for the earlier generic Chebyshev seed result, and
\href{one-moving-graph-potential.html}{One moving graph potential},
for the earlier linear-pencil irreducibility framework.
\end{itemize}
"""

GROUP_DEFINITION = r"""
For \(h\mid r\), define the permutation group on \(n\) blocks of size \(r\)
\[
 W_{r,n}(h)=
 \left\{(v,\pi)\in(\mathbb Z/r\mathbb Z)^n\rtimes S_n:
             \sum_i v_i\equiv0\pmod h\right\}.
\]
Its action is \((i,j)\mapsto(\pi(i),j+v_i)\), and its order is
\(r^n n!/h\). In particular \(W_{r,n}(1)=C_r\wr S_n\).
"""


def classification(symbol: str) -> str:
    return r"""
\section{Complete classification}\label{complete-classification}
Let \(n\ge2\), \(a\in\mathbb C\), and \(r,s\ge1\). Put
\[
 f(Y)=SYMBOL_n(Y),\qquad g(Y)=SYMBOL_{n-1}(Y),\qquad
 F(X,T)=f(a+X^r)-T^s g(a+X^r),
\]
where \(T\) is indeterminate. The fixed shape hypotheses above remain in
force. Every displayed polynomial is irreducible over \(\mathbb C(T)\).
Its exact geometric Galois group is \(W_{r,n}(h)\), with
\[
 h=\begin{cases}
 1,&f(a)g(a)\ne0,\\
 \gcd(r,s),&f(a)=0,\\
 r,&g(a)=0.
 \end{cases}
\]
The cases are disjoint and exhaustive: consecutive polynomials are coprime.
This includes every complex shift, including every zero of either polynomial.
""".replace("SYMBOL", symbol) + GROUP_DEFINITION + r"""
The symmetric seed is proved below. Together with its simple zero and pole
fibers, it satisfies every hypothesis of the
\href{adjacent-pencil-power-method.html#thm-general}{common three-case power theorem}.
That proof evaluates all Kummer relations before changing the parameter,
then computes the exact cyclic intersection for \(t=T^s\).
"""


ARITHMETIC = r"""
\section{Arithmetic action and exact constants}\label{arithmetic-action}
Let \(k\subseteq\mathbb C\) contain the fixed shapes and the shift \(a\).
In the ordinary-shift case put \(K=k(\zeta_r)\). In the other two cases put
\[
 c=\begin{cases}
 (-1)^{n+1}g(a),&f(a)=0,\\
 (-1)^n f(a),&g(a)=0,
 \end{cases}
 \qquad \eta^h=c,\qquad K=k(\zeta_r,\eta).
\]
This is exactly the algebraic closure of \(k\) in the splitting field.
For \(\tau\in\operatorname{Gal}(K/k)\), write
\(\tau(\zeta_r)=\zeta_r^{u(\tau)}\). In the two norm cases also write
\(\tau(\eta)=\zeta_h^{b(\tau)}\eta\), where
\(\zeta_h=\zeta_r^{r/h}\). The arithmetic group consists of exactly
\[
 (i,j)\longmapsto(\pi(i),u(\tau)j+v_i),
 \quad \pi\in S_n,\quad v\in(\mathbb Z/r\mathbb Z)^n,
\]
subject to \(\sum_i v_i\equiv b(\tau)\pmod h\) in the two norm cases;
there is no sum restriction in the ordinary case. Its order is
\[
 [K:k]\,r^n n!/h.
\]
The \href{adjacent-pencil-power-method.html#thm-arithmetic}{common arithmetic proof}
obtains both the exact constant field and every compatible lift by matching
the geometric degree with this upper permutation bound. For rational shapes
and a rational shift, the
\href{zero-base-big-q-hermite-cyclic-parameter-covers.html#completely-evaluated-cyclotomic-radical-constants}{rational radical degree table}
also evaluates \([\mathbb Q(\zeta_r,c^{1/h}):\mathbb Q]\) explicitly
(replace its \(d,\epsilon\) by \(r,c\)); its character table evaluates the
displayed congruence without a further Kummer-rank calculation.
"""


def linear_boundary(root: str) -> str:
    return r"""
\section{The degree-one boundary}\label{degree-one}
Here \(f(Y)=Y-b\), \(g(Y)=1\), with \(b=ROOT\). Thus
\[
 F(X,T)=X^r+a-b-T^s.
\]
If \(a\ne b\), it is geometrically irreducible with group \(C_r\),
and has exact constants \(k(\zeta_r)\); the arithmetic action is every
\(j\mapsto u j+v\) with \(v\in\mathbb Z/r\mathbb Z\) and \(u\)
in the cyclotomic image of \(\operatorname{Gal}(k(\zeta_r)/k)\).
Indeed \(T^s-(a-b)\) has simple nonzero zeros, so a valuation forces the
full radical degree.

If \(a=b\), put \(h=\gcd(r,s)\), \(r_0=r/h\), \(s_0=s/h\). Then
\[
 X^r-T^s=\prod_{j=0}^{h-1}(X^{r_0}-\zeta_h^jT^{s_0})
\]
is its exact geometric factorization: the factors are irreducible by
\(\gcd(r_0,s_0)=1\). The geometric group is \(C_{r_0}\) on these
\(h\) orbits. The arithmetic splitting field has constants
\(k(\zeta_r)\), and the action consists of
\(j\mapsto uj+v\) with \(v\equiv0\pmod h\).
Over \(\mathbb Q(T)\), when the coefficient data are rational, the complete
irreducible factorization is
\[
 X^r-T^s=\prod_{e\mid h}
 T^{s_0\varphi(e)}\Phi_e(X^{r_0}/T^{s_0}),
\]
where \(\Phi_e\) is the \(e\)-th cyclotomic polynomial. Each displayed
factor has degree \(r_0\varphi(e)\): a root recovers a primitive
\(e\)-th root of unity, and the remaining binomial has degree \(r_0\)
over that constant field. Over another coefficient field \(k\), take the
orbits of its cyclotomic Galois action on the displayed geometric factors.
""".replace("ROOT", root)


def seed_intro() -> str:
    return r"""
\section{Proof of the symmetric seed}\label{seed-proof}
Let \(P_j\) denote the monic family defined above. Write \(f=P_n\),
\(g=P_{n-1}\), and \(R=f-tg\), with \(t\) indeterminate.
Positive orthogonality gives simple roots of \(f,g\) and
coprimality of consecutive polynomials. Thus \(R\) is irreducible over
\(\mathbb C(t)\), by its linear dependence on \(t\) and coprime
coefficients. The rational map \(f/g\) has simple poles, including
infinity, and its zero fiber is simple. Its splitting field is therefore
unramified over both zero and infinity.
"""


SEED_CLOSE = r"""
Every branch fiber therefore contains exactly one double root and all its
other roots are simple. Its inertia generator is a transposition. The
connected cover is generated by its branch inertia groups, since the
projective line has no nontrivial unramified cover. A transitive group
generated by transpositions is \(S_n\). Riemann--Hurwitz gives exactly
\(2n-2\) finite branch values. The arithmetic seed group over its
coefficient field embeds in \(S_n\) and contains this geometric group;
it is therefore \(S_n\) as well. This proves the seed hypothesis of the
common power theorem in every degree \(n\ge2\).
"""


def make_notes(source: str) -> dict[str, str]:
    general = between(source, r"\section{The general three-case theorem}",
                      r"\section{Adjacent Hermite, Laguerre, and Jacobi polynomials}")
    general = general.replace(r"Section~\ref{sec:explicit} makes this constant",
                              link("adjacent-chebyshev-power-groups", "The Chebyshev companion") + " makes this constant")
    general += between(source, r"\subsection{The degree-one boundary}",
                       "For the unshifted Chebyshev boundary")
    general = general.replace(r"\subsection{The degree-one boundary}",
                              r"\section{The degree-one boundary}\label{degree-one}")
    general += r"""
\section{Applications and explicit rational constants}
The hypotheses are verified in the separate
\href{adjacent-hermite-power-groups.html}{Hermite},
\href{adjacent-laguerre-power-groups.html}{Laguerre},
\href{adjacent-jacobi-power-groups.html}{Jacobi}, and
\href{adjacent-chebyshev-power-groups.html}{four Chebyshev} proofs.
For \(k=\mathbb Q\) and rational \(c\), the
\href{zero-base-big-q-hermite-cyclic-parameter-covers.html#completely-evaluated-cyclotomic-radical-constants}{cyclotomic-radical degree table}
and its \href{zero-base-big-q-hermite-cyclic-parameter-covers.html#exact-arithmetic-permutation-group}{quadratic-character action}
evaluate the single constant extension \(\mathbb Q(\zeta_r,c^{1/h})\).
They apply to any nonzero rational \(c\), including negative constants
and the fourth-root cancellation at \(c=-4\).
""" + REFERENCES

    hermite_seed = between(source, "For Hermite,", "For monic Laguerre,")
    laguerre_seed = between(source, "For monic Laguerre,", "For monic Jacobi,")
    jacobi_seed = between(source, "For monic Jacobi,", "In all three cases a branch fiber")
    hermite = r"""
\section{Normalization and parameters}
Let \(H_n(Y)=\operatorname{He}_n(Y)\) be the monic probabilists' Hermite
polynomials, fixed by
\[
 H_0=1,\qquad H_1=Y,\qquad H_{j+1}=YH_j-jH_{j-1}\quad(j\ge1).
\]
They are orthogonal for the positive Gaussian weight on the real line.
There is no shape parameter. The shift may be any complex number.
""" + classification("H") + seed_intro() + hermite_seed + SEED_CLOSE + ARITHMETIC
    hermite = hermite.replace("The fixed shape hypotheses above remain in\nforce. ", "")
    hermite += r"""
\subsection{The unshifted family}
At \(a=0\), the norm index and rational norm constants are
\[
 \begin{array}{c|c|c}
 n&h&c\\\hline
 n\text{ even}&r&(-1)^{n/2}(n-1)!!\\
 n\text{ odd}&\gcd(r,s)&(-1)^{(n-1)/2}(n-2)!!.
 \end{array}
\]
Here \(q!!\) is the product of positive integers at most \(q\) of its
parity. These constants are part of the arithmetic action and cannot be
discarded by passing to the geometric group.
""" + linear_boundary("0") + REFERENCES

    laguerre = r"""
\section{Normalization and fixed shape}
Fix a real number \(\alpha>-1\). Use the monic polynomials
\[
 L_n^{[\alpha]}(Y)=(-1)^n n!L_n^{(\alpha)}(Y)
 =\sum_{j=0}^n(-1)^{n+j}\frac{n!}{j!}
       \binom{n+\alpha}{n-j}Y^j.
\]
Their orthogonality measure has positive density \(Y^\alpha e^{-Y}\)
on \((0,\infty)\). The shape is fixed; the adjacent coefficient \(T\)
is the independent moving parameter. This is a different family from
varying the Laguerre shape itself along a cyclic cover.
""" + classification(r"L^{[\alpha]}") + seed_intro() + laguerre_seed + SEED_CLOSE + ARITHMETIC
    laguerre += r"""
\subsection{Every unshifted positive-orthogonality shape}
At \(a=0\), neither adjacent polynomial vanishes, because
\(L_n^{[\alpha]}(0)=(-1)^n(\alpha+1)_n\ne0\). Therefore
\[
 \operatorname{Gal}_{\mathbb C(T)}
 (L_n^{[\alpha]}(X^r)-T^sL_{n-1}^{[\alpha]}(X^r))=C_r\wr S_n
\]
for every \(n\ge2\) and every \(r,s\ge1\). If \(\alpha\in\mathbb Q\),
the exact constants over \(\mathbb Q(T)\) are \(\mathbb Q(\zeta_r)\),
and the arithmetic group is
\(C_r^n\rtimes(S_n\times(\mathbb Z/r\mathbb Z)^\times)\).
For example, at \(\alpha=0,n=3\), the polynomial is
\[
 X^{3r}-(9+T^s)X^{2r}+(18+4T^s)X^r-(6+2T^s).
\]
""" + linear_boundary(r"\alpha+1") + REFERENCES

    jacobi = r"""
\section{Normalization and fixed shapes}
Fix real \(\alpha,\beta>-1\), and put
\[
 P_n^{(\alpha,\beta)}(Y)=2^{-n}\sum_{j=0}^n
 \binom{n+\alpha}{j}\binom{n+\beta}{n-j}
 (Y-1)^{n-j}(Y+1)^j,
\]
\[
 \ell_n=2^{-n}\binom{2n+\alpha+\beta}{n},\qquad
 J_n^{[\alpha,\beta]}(Y)=P_n^{(\alpha,\beta)}(Y)/\ell_n.
\]
These are monic. The positive orthogonality density is
\((1-Y)^\alpha(1+Y)^\beta\) on \((-1,1)\).
Both shapes are fixed. No denominator in the seed proof vanishes for
\(n\ge2\) in this range, including \(\alpha+\beta=-1\).
""" + classification(r"J^{[\alpha,\beta]}") + seed_intro() + jacobi_seed + SEED_CLOSE + ARITHMETIC
    jacobi += linear_boundary(r"(\beta-\alpha)/(\alpha+\beta+2)") + REFERENCES

    chebyshev = between(source, r"\section{The four Chebyshev families}",
                        r"\section{Boundaries, examples, and scope}")
    chebyshev = chebyshev.replace(r"\section{The four Chebyshev families}",
                                 r"\section{Normalization and complete classification}\label{complete-classification}")
    chebyshev = chebyshev.replace(r"\section{Explicit arithmetic Chebyshev groups}\label{sec:explicit}",
                                 r"\section{Explicit arithmetic Chebyshev groups}\label{sec:explicit}\label{arithmetic-action}")
    # Keep the mathematical statement self-contained without copying its proof.
    marker = r"\begin{corollary}[Every shift and both powers for four Chebyshev kinds]"
    chebyshev = chebyshev.replace(marker, GROUP_DEFINITION + r"""
For a chosen kind write \(f=P_n\), \(g=P_{n-1}\), and define
\[
 h=\begin{cases}1,&f(a)g(a)\ne0,\\
 \gcd(r,s),&f(a)=0,\\r,&g(a)=0.
 \end{cases}
\]
For the arithmetic statement let \(k\subseteq\mathbb C\) contain \(a\).
The constants are \(k(\zeta_r)\) in the first case. In the other cases
put \(c=(-1)^{n+1}g(a)\) or \(c=(-1)^nf(a)\), respectively, and
\(K=k(\zeta_r,c^{1/h})\). The full root action is
\((i,j)\mapsto(\pi(i),uj+v_i)\), with \(\pi\in S_n\), a constant
automorphism \(\tau\) satisfying \(\tau(\zeta_r)=\zeta_r^u\), and
\(\zeta_h^{\sum v_i}=\tau(c^{1/h})/c^{1/h}\) in the two norm cases.
Every compatible action occurs; its order is \([K:k]r^n n!/h\).
""" + marker)
    chebyshev += r"""
\section{Proof of every symmetric seed}\label{seed-proof}
For \(n\ge1\), the four kinds are exactly \(2^n\) times the monic
Jacobi polynomial at \(Y/2\), with the following fixed parameters:
\[
 \begin{array}{c|c|c}
 P&\alpha&\beta\\\hline
 D&-1/2&-1/2\\ E&1/2&1/2\\ V&-1/2&1/2\\ W&1/2&-1/2.
 \end{array}
\]
The finite trigonometric or Jacobi definitions prove these identities.
For \(n\ge2\), both adjacent degrees are positive, so the equation
\(P_n(Y)-tP_{n-1}(Y)=0\) is the corresponding monic Jacobi seed after
\(Y\mapsto Y/2\), \(t\mapsto t/2\). The
\href{adjacent-jacobi-power-groups.html#seed-proof}{Jacobi seed proof}
therefore establishes group \(S_n\), simple zero and pole fibers, and
one simple critical point above each branch value. The
\href{adjacent-pencil-power-method.html#thm-general}{common power theorem}
then proves every complex shift and both powers. The exceptional
normalization \(D_0=2\) is handled directly in degree one below.

\section{Every degree-one shift}\label{degree-one}
Write \(P_1(Y)=Y-b_P\), \(P_0=q_P\), where
\[
 \begin{array}{c|rrrr}P&D&E&V&W\\\hline
 b_P&0&0&1&-1\\q_P&2&1&1&1.
 \end{array}
\]
The polynomial is \(X^r+a-b_P-q_PT^s\). If \(a\ne b_P\), its
simple nonzero parameter zeros give geometric group \(C_r\), geometric
irreducibility and exact constants \(k(\zeta_r)\). The arithmetic group
contains every translation and every multiplier in the cyclotomic image.
If \(a=b_P\), put \(h=\gcd(r,s)\). Its geometric factorization is
\[
 X^r-q_PT^s=\prod_{\gamma^h=q_P}
       (X^{r/h}-\gamma T^{s/h}).
\]
Every factor is irreducible by the coprimality of \(r/h,s/h\).
The geometric group is \(C_{r/h}\) on \(h\) orbits. Its exact constants
are \(k(\zeta_r,q_P^{1/h})\), and the arithmetic action is the
\href{adjacent-pencil-power-method.html#thm-arithmetic}{common norm action}
with \(n=1\). Over \(\mathbb Q(T)\), the \(D\) boundary
\(X^r-2T^s\) is irreducible: \(X^h-2\) is Eisenstein and its roots
give a single orbit of the geometric factors. In each other kind the
complete rational factorization is
\[
 X^r-T^s=\prod_{e\mid h}T^{(s/h)\varphi(e)}
       \Phi_e(X^{r/h}/T^{s/h}),
\]
and every displayed factor is irreducible. A factor root recovers its
primitive \(e\)-th root of unity; the residual binomial degree is
\(r/h\), giving total degree \((r/h)\varphi(e)\).
"""
    chebyshev += between(source, r"\subsection{Small examples that distinguish geometry from arithmetic}",
                         "In contrast, every unshifted adjacent Laguerre")
    chebyshev += REFERENCES + r"""

K. Dilcher and K. B. Stolarsky, \emph{Resultants and discriminants of
Chebyshev and related polynomials}, Transactions of the American Mathematical
Society 357 (2005), 965--981, is further predecessor work on these
discriminants. The complete radical actions here use the explicit proof above.
"""
    return {
        METHOD: general,
        "adjacent-hermite-power-groups": hermite,
        "adjacent-laguerre-power-groups": laguerre,
        "adjacent-jacobi-power-groups": jacobi,
        "adjacent-chebyshev-power-groups": chebyshev,
    }


def render_notes(source: str) -> dict[str, str]:
    notes = make_notes(source)
    preamble = source[:source.index(r"\begin{document}")]
    ref_map = {
        "thm:general": (METHOD, "thm-general", "the three-case theorem"),
        "thm:arithmetic": (METHOD, "thm-arithmetic", "the arithmetic-action theorem"),
        "eq:trichotomy": (METHOD, "eq-trichotomy", "(1.1)"),
        "eq:constants": (METHOD, "eq-constants", "(1.2)"),
        "eq:arithmetic-action": (METHOD, "eq-arithmetic-action", "(1.3)"),
        "eq:root-action": (METHOD, "eq-root-action", "(1.4)"),
        "eq:full-kummer": (METHOD, "eq-full-kummer", "(2.1)"),
        "eq:constant-norm": (METHOD, "eq-constant-norm", "(2.2)"),
        "eq:augmentation-kummer": (METHOD, "eq-augmentation-kummer", "(2.3)"),
        "eq:moving-norm": (METHOD, "eq-moving-norm", "(2.5)"),
        "eq:abelianization": (METHOD, "eq-abelianization", "(2.6)"),
        "eq:intersection": (METHOD, "eq-intersection", "(2.7)"),
        "eq:eta": (METHOD, "eq-eta", "(2.8)"),
        "eq:hermite-critical": ("adjacent-hermite-power-groups", "eq-hermite-critical", "(3.1)"),
        "eq:laguerre-critical": ("adjacent-laguerre-power-groups", "eq-laguerre-critical", "(3.2)"),
        "eq:jacobi-critical": ("adjacent-jacobi-power-groups", "eq-jacobi-critical", "(3.4)"),
        "eq:cheb-constants": ("adjacent-chebyshev-power-groups", "eq-cheb-constants", "(4.2)"),
        "eq:cminusone": ("adjacent-chebyshev-power-groups", "eq-cminusone", "(5.3)"),
        "eq:conductor8": ("adjacent-chebyshev-power-groups", "eq-conductor8", "(5.4)"),
        "eq:linear-factorization": (METHOD, "eq-linear-factorization", "(6.1)"),
    }
    citations = {
        "Lenstra": ("https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf", "Lenstra"),
        "DLMF": ("https://dlmf.nist.gov/18", "NIST DLMF"),
        "SawaUchida": ("https://doi.org/10.2969/jmsj/79877987", "Sawa--Uchida"),
        "AtlasAdjacent": ("adjacent-chebyshev-actions.html", "the earlier adjacent Chebyshev proof"),
    }
    rendered = {}
    digest = hashlib.sha256(source.encode()).hexdigest()
    for slug, body in notes.items():
        # Textual references use descriptive links, never stale source numbering.
        def reference(match: re.Match[str]) -> str:
            key = match[2]
            if key not in ref_map:
                raise ValueError(f"Unresolved reference {key} in {slug}")
            target, anchor, label = ref_map[key]
            return link(target, label, anchor)

        body = re.sub(r"\\(?:Theorems?|Lemmas?)~", "", body)
        body = body.replace(r"Theorems~\ref{thm:general} and \ref{thm:arithmetic}",
                            r"\ref{thm:general} and \ref{thm:arithmetic}")
        body = body.replace(r"Theorem~\ref{thm:general}", r"\ref{thm:general}")
        body = body.replace(r"Theorem~\ref{thm:arithmetic}", r"\ref{thm:arithmetic}")
        body = re.sub(r"\\(eqref|ref)\{([^}]+)\}", reference, body)

        def citation(match: re.Match[str]) -> str:
            suffix = ", " + match[1] if match[1] else ""
            result = []
            for key in match[2].split(","):
                url, label = citations[key]
                result.append(r"\href{" + url + "}{" + label + suffix + "}")
            return "; ".join(result)

        body = re.sub(r"\\cite(?:\[([^\]]+)\])?\{([^}]+)\}", citation, body)
        # Pandoc treats a leading [K:k] as an optional environment argument.
        body = re.sub(r"(\\begin\{(?:equation\*?|align\*?|gather\*?)\}\s*)(?=\[)",
                      lambda m: m[1] + "{}", body)
        source_for_pandoc = preamble + "\n\\begin{document}\n" + body + "\n\\end{document}\n"
        result = subprocess.run(["pandoc", "-f", "latex", "-t", "html5", "--mathjax", "--wrap=none"],
                                input=source_for_pandoc, text=True, capture_output=True, check=True)
        output = result.stdout
        output = re.sub(r"<(/?)h([1-6])\b", lambda m: "<" + m[1] + "h" + str(min(6, int(m[2]) + 1)), output)

        def clean_math(match: re.Match[str]) -> str:
            math = match[2]
            labels = re.findall(r"\\label\{([^}]+)\}", math)
            math = re.sub(r"\\label\{[^}]+\}", "", math)
            anchors = "".join('<span id="' + key.replace(":", "-") + '"></span>' for key in labels)
            return anchors + math

        output = re.sub(r'<span class="math (display|inline)">([\s\S]*?)</span>', clean_math, output)
        output = re.sub(r'id="([^"]+)"', lambda m: 'id="' + m[1].replace(":", "-") + '"', output)
        output = re.sub(r' label="[^"]*"', "", output)
        if slug != METHOD:
            output = '<aside class="named-scope-note"><p><strong>Shared proof.</strong> The <a href="' + METHOD + '.html">common adjacent-pencil theorem</a> contains the Kummer and arithmetic argument. This page gives the family normalization, seed proof, exact action and boundary cases.</p></aside>\n' + output
        output = '<!-- Reproduced from adjacent_classical_power_groups.tex; SHA256 ' + digest + '. -->\n<span id="' + slug + '-theorem"></span>\n' + output
        output += '<aside class="named-scope-note"><p><strong>Read the related families.</strong> ' + " · ".join(
            '<a href="' + key + '.html">' + html.escape(title) + '</a>'
            for key, title in TITLES.items() if key != slug) + '</p></aside>\n'
        if re.search(r"\\(?:eqref|ref|label|cite)\{", output) or "data-reference=" in output:
            raise ValueError("Unresolved TeX references in " + slug)
        # Preserve field-degree expressions, a known LaTeX/Pandoc edge case.
        if "[K:k]" in body and "[K:k]" not in output:
            raise ValueError("Lost field-degree expression in " + slug)
        ids = re.findall(r'\bid="([^"]+)"', output)
        if len(ids) != len(set(ids)):
            raise ValueError("Duplicate anchors in " + slug)
        rendered[slug] = output
    # Every reference into one of these five pages must resolve locally.
    for slug, output in rendered.items():
        for target, anchor in re.findall(r'href="(adjacent-[a-z0-9-]+)\.html#([^"]+)"', output):
            if target in rendered and f'id="{anchor}"' not in rendered[target]:
                raise ValueError(f"Broken cross-reference from {slug} to {target}#{anchor}")
    return rendered


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    rendered = render_notes(SOURCE.read_text())
    for slug, body in rendered.items():
        path = OUTPUT / f"{slug}.html"
        if args.check:
            if not path.exists() or path.read_text() != body:
                raise SystemExit("Generated content differs: " + str(path.relative_to(ROOT)))
        else:
            path.write_text(body)
    print(("Verified" if args.check else "Rendered") + " 5 adjacent family/method pages with resolved cross-references")


if __name__ == "__main__":
    main()
