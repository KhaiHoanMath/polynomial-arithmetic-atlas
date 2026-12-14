from pathlib import Path
import json
import re
import subprocess

root = Path(__file__).parent
out = root / "atlas"
out.mkdir(exist_ok=True)

provenance = r'''<p class="named-proof-overview"><strong>External analytic input and status.</strong> The complete implication proved here uses the universal Dedekind zero-free assertion reported by Cureton–Thorner, Hexagon 2610.00200v2. The unconditional conclusion is recorded as <strong>Claimed</strong>, with the source checked. <a href="random-factor-transfer.html#analytic-provenance">Analytic provenance and the review boundary</a>. The proof below introduces no additional Riemann-hypothesis assumption.</p>'''

anderson = provenance + r'''
<h2 id="anderson-whole-law-theorem">Anderson characteristic polynomials: every original law and every dimension</h2>
<p>Let \(V_1,V_2,\ldots\) be independent identically distributed nonconstant integer-valued variables. The original Atlas scope assumes a bounded law. The theorem also covers every law satisfying, for some fixed \(B,\beta&gt;0\),</p>
<div class="named-equation">\[
 \mathbb P(|V_1|\ge t)\le B(\log t)^{-\beta}\qquad(t\ge3).
\]</div>
<p>Let \(J_n\) be the symmetric tridiagonal matrix with diagonal \(V_1,\ldots,V_n\) and adjacent off-diagonal entries one, and put \(P_n(X)=\det(XI-J_n)\).</p>
<div class="theorem math-block"><p><strong>Complete implication.</strong> Under the external universal zero-free input, for every fixed law above there are constants \(c,C&gt;0\) such that, for every \(n\ge1\),</p>
<div class="named-equation">\[
 \mathbb P(P_n\text{ is reducible over }\mathbb Q)\le Ce^{-cn}.
\]</div>
<p>The constants depend on the law. Every original bounded nondegenerate law is included, without a restriction to any subsequence of dimensions.</p></div>
<p>This is the complete probabilistic factorization statement in the original row: with the displayed probability, the entire characteristic polynomial is one irreducible factor. Exceptional individual matrices can still have reducible characteristic polynomials. In dimension one, the polynomial is linear and irreducible directly. The exact Galois group is not determined by this note.</p>

<h2 id="anderson-proof">Proof for the full logarithmic-tail class</h2>
<p>Every realized matrix has simple spectrum. Its eigenvalue equation determines an eigenvector from its first coordinate, and a zero first coordinate forces the vector to vanish; the real spectral theorem then gives algebraic multiplicity one. Thus the factor count \(r(P_n)\) satisfies \(\mathbf1_{\{P_n\text{ reducible}\}}\le r(P_n)-1\) for every realization.</p>
<p>For primes outside a set containing at most \(O(\sqrt x)\) primes in \([x/2,x]\), the one-prime transfer-matrix estimate gives</p>
<div class="named-equation">\[
 \mathbb E\#\{\lambda\in\mathbb F_p:P_n(\lambda)=0\}
 =\frac p{p+1}+O(pe^{-bn}),\qquad n\ge A\log p.
\]</div>
<p>This estimate depends only on two fixed distinct atoms and their positive masses; it remains uniform for an unbounded integer law. With the nonnegative weight \(w(u)=48(u-1/2)(1-u)\mathbf1_{[1/2,1]}(u)\), take \(x=e^{\epsilon n}\), where \(\epsilon&gt;0\) is sufficiently small for the mixing estimate. The exceptional-prime contribution is at most \(O(n\log x/\sqrt x)\). The uniform smoothed prime-ideal estimate therefore gives a smoothed expected root count \(1+O(e^{-c_1n})\).</p>
<p>For the arithmetic comparison, put \(\kappa=\epsilon/128\) and \(H=e^{e^{\kappa n}}\). The probability that any diagonal exceeds \(H\) in absolute value is \(O(n e^{-\beta\kappa n})\). On the complementary event every root has modulus at most \(H+2\), and the sum of logarithmic root-field discriminants is at most</p>
<div class="named-equation">\[
 n(n-1)\log(2H+4)=O(n^2e^{\kappa n}).
\]</div>
<p>The zero-free half-plane supplies the prime-ideal saving \(x^{-1/64}\). Hence the arithmetic comparison error is exponentially small because \(e^{\kappa n}x^{-1/64}=e^{-\epsilon n/128}\). The height-complement contribution is at most \(n\) times its probability. Nonnegativity of the smoothed statistic permits taking its unrestricted expectation; no coefficient law is conditioned in the finite-field estimate. Consequently \(\mathbb E r(P_n)=1+O(e^{-cn})\), which proves the claim. Increasing \(C\) handles the finite initial range.</p>
<p><a href="jacobi-prime-mixing.html#anderson-with-the-full-logarithmic-tail-hypothesis">Full height argument</a>; <a href="jacobi-prime-mixing.html#primary-inputs-and-their-exact-locations">precise external inputs and uniform mixing proof</a>; <a href="jacobi-prime-mixing.html#arithmetic-meaning-of-the-average">discriminant and prime-ideal comparison</a>.</p>
'''

dyson = provenance + r'''
<h2 id="dyson-whole-law-theorem">Dyson characteristic polynomials: every original law and every dimension</h2>
<p>Fix \(a\in\mathbb Z\). Let \(W_1,W_2,\ldots\) be independent identically distributed nonzero integer variables, with \(U_j=|W_j|\) nonconstant. The original Atlas scope assumes a bounded law of the absolute values. The stronger theorem permits every law satisfying \(\mathbb P(U_1\ge t)\le B(\log t)^{-\beta}\), \(t\ge3\), for some fixed \(B,\beta&gt;0\).</p>
<p>Let \(J_n\) be the symmetric tridiagonal matrix with constant diagonal \(a\) and adjacent off-diagonal entries \(W_1,\ldots,W_{n-1}\). Define</p>
<div class="named-equation">\[
 P_n(X)=\det(XI-J_n),\qquad Q_n(Y)=P_n(a+Y),\qquad
 F_n(Y)=Y^{-\epsilon_n}Q_n(Y),\quad\epsilon_n=n\bmod2\in\{0,1\}.
\]</div>
<div class="theorem math-block"><p><strong>Complete implication.</strong> Under the external universal zero-free input, for every fixed law above there are \(c,C&gt;0\), independent of \(a\), such that for every \(n\ge2\),</p>
<div class="named-equation">\[
 \mathbb P(F_n\text{ is reducible over }\mathbb Q)\le Ce^{-cn}.
\]</div>
<p>The residual is monic, even, squarefree, has nonzero constant term, and has degree \(2\lfloor n/2\rfloor\).</p></div>
<p>The resulting complete factorization has one irreducible factor in even dimension and the exact factor \(X-a\) followed by one irreducible factor in odd dimension \(n\ge3\), with the stated probability. This includes every original bounded law, all hopping signs, and all dimensions. It is a probability theorem for the whole family, and does not classify each exceptional realized matrix.</p>

<h2 id="dyson-small-dimensions">Small dimensions and the forced factor</h2>
<p>At \(n=1\), \(P_1(X)=X-a\) exactly and \(F_1=1\) is the unit residual. At \(n=2\),</p>
<div class="named-equation">\[
 P_2(X)=(X-a-|W_1|)(X-a+|W_1|).
\]</div>
<p>The probability estimate may therefore be vacuous in this initial dimension; its fixed prefactor \(C\) is enlarged to cover it. The recurrence</p>
<div class="named-equation">\[
 Q_0=1,\quad Q_1=Y,\quad
 Q_n=YQ_{n-1}-W_{n-1}^2Q_{n-2}
\]</div>
<p>proves parity and \(Q_{2m}(0)=(-1)^m\prod_{j=1}^mW_{2j-1}^2\ne0\). The same simple-spectrum argument as for Anderson makes the odd zero simple and proves every residual assertion.</p>

<h2 id="dyson-primewise-replacement">Primewise replacement for unbounded hopping</h2>
<p>Choose two fixed distinct positive atoms \(u,v\) of \(U_1\), with masses bounded below by \(\alpha&gt;0\). For each sufficiently large prime \(p\), replace \(U_j\) by \(u\) whenever \(p\mid U_j\). For this fixed prime the replaced variables remain iid, all their values are invertible modulo \(p\), and the same two atoms retain mass at least \(\alpha\). The normalized transfer matrices therefore have the same uniform spectral gap on the good primes, even though the replacement law depends on \(p\).</p>
<p>Let \(N_n(p)\) and \(N_n^{(p)}\) count the original and replaced nonzero roots modulo \(p\), and put \(a_p=\mathbb P(p\mid U_1)\). Coupling the two arrays gives</p>
<div class="named-equation">\[
 |\mathbb EN_n(p)-\mathbb EN_n^{(p)}|\le n(n-1)a_p.
\]</div>
<p>Writing \(W_x(p)=x^{-1}\log p\,w(p/x)\), the divisor-logarithm inequality gives, for every \(H\ge1\),</p>
<div class="named-equation">\[
 \sum_pW_x(p)a_p
 \le\frac{3\log H}{x}
       +\left(\sum_pW_x(p)\right)\mathbb P(U_1&gt;H).
\]</div>
<p>Indeed, for \(U_1\le H\) use \(\sum_{p\mid U_1}\log p\le\log U_1\); on the complementary event bound the prime sum by the total weight. Set \(x=e^{\epsilon n}\), \(\kappa=\epsilon/128\), and \(H=e^{e^{\kappa n}}\). Both terms, even after multiplication by \(n(n-1)\), are exponentially small. Only a first moment is used, so independence across primes is unnecessary.</p>

<h2 id="dyson-discriminant-comparison">The residual comparison, including zero modulo a prime</h2>
<p>On \(\max_{j&lt;n}U_j\le H\), all centered roots have modulus at most \(2H\). Use the discriminant of the full polynomial \(Q_n\). It is nonzero and has logarithm at most \(n(n-1)\log(4H)\). In odd dimension,</p>
<div class="named-equation">\[
 \operatorname{disc}(YF_n)=\operatorname{disc}(F_n)F_n(0)^2.
\]</div>
<p>This includes primes at which the residual acquires a zero root. In even dimension, zero would be a repeated root of the even polynomial modulo \(p\), so it is also excluded whenever \(p\) does not divide the full discriminant. Thus the nonzero-root count has the required prime-ideal interpretation at every good arithmetic prime. The uniform comparison error is exponentially small at the chosen scale, and the probability of exceeding the height threshold is \(O(n e^{-\beta\kappa n})\). Hence \(\mathbb E r(F_n)=1+O(e^{-cn})\), proving the theorem.</p>
<p><a href="jacobi-prime-mixing.html#dyson-with-the-full-logarithmic-tail-hypothesis">Full primewise replacement and height proof</a>; <a href="jacobi-prime-mixing.html#direct-check-of-the-two-algebraic-generation-statements">independent algebraic-generation check</a>; <a href="jacobi-prime-mixing.html#arithmetic-meaning-of-the-average">uniform root-field comparison</a>. The exact Galois column is unchanged.</p>
'''

sources = [
    {"url": "https://arxiv.org/html/2502.17218v3", "label": "Bary-Soroker–Garzoni–Sodin, Irreducibility of the characteristic polynomials of random tridiagonal matrices (2026)", "scope": "Latest author version: equation (22), k=1, and the analogous nonzero-root mixing argument following Claim 7.3; algebraic generation in Lemma 3.1 and Claim 7.2."},
    {"url": "https://hexagonmath.org/2610.00200v2", "label": "Cureton–Thorner, A quasi-Riemann hypothesis for Dedekind zeta functions, version 2 (2026)", "scope": "External preprint assertion, Theorem 1.1: the universal zero-free half-plane Re(s)>31/32. The unconditional conclusion retains the analytic provenance review boundary."},
    {"url": "https://hexagonmath.org/2611.00927v1", "label": "Hu–Tang, Unconditional irreducibility of characteristic polynomials of symmetric Rademacher matrices (2026)", "scope": "Lemma 3.2: the general smoothed prime-ideal estimate with uniform degree and discriminant dependence."},
    {"url": "https://arxiv.org/abs/0911.3022", "label": "Breuillard–Gamburd, Strong uniform expansion in SL(2,p)", "scope": "Theorem 1.1 and Corollary 1.1: uniform expansion outside a sparse exceptional set of primes."},
]

base = {
    "irreducibilityStatus": "Claimed",
    "reviewStatus": "Source checked",
    "contributionStatus": "Proposed theorem",
    "attribution": "Complete implication proved in these notes from the stated external zero-free input, using Bary-Soroker–Garzoni–Sodin’s finite-field mixing and Hu–Tang’s uniform prime-ideal estimate. The original bounded scope and the full logarithmic-tail extension are both included.",
}

anderson_entry = dict(base,
    id="one-dimensional-anderson-model-random-jacobi-characteristic-polynomial",
    title="One-dimensional Anderson model (random Jacobi characteristic polynomial)",
    irreducibility=r"For every original bounded nondegenerate integer diagonal law, \(P_n\) is irreducible with probability at least \(1-Ce^{-cn}\), for all \(n\ge1\), as a complete implication from the cited universal zero-free input. The stronger logarithmic-tail class is also proved. The unconditional assertion retains the external preprint’s review boundary.",
    review="Checked the full original laws and every dimension, deterministic simple spectrum, uniform field discriminants, the finite-field atom comparison, and the logarithmic-tail height argument. The deduction is complete; the unconditional status follows the explicitly linked external analytic input.",
    sections=[{"id": "anderson-whole-law-theorem", "title": "Every original law and every dimension"}, {"id": "anderson-proof", "title": "The full logarithmic-tail proof"}],
    summary=r"Complete implication giving probability \(1-Ce^{-cn}\) for every original law, with the full logarithmic-tail extension."
)

dyson_entry = dict(base,
    id="dyson-random-hopping-jacobi-characteristic-polynomials",
    title="Dyson random-hopping Jacobi characteristic polynomials",
    irreducibility=r"For every original bounded nondegenerate absolute hopping law, after removing \(X-a\) in odd dimension the residual is irreducible with probability at least \(1-Ce^{-cn}\), for all \(n\ge2\), as a complete implication from the cited zero-free input. The full logarithmic-tail class is also proved. At \(n=1\) the polynomial is \(X-a\) and the residual is \(1\); at \(n=2\) it always splits and the bound may be vacuous. The unconditional assertion retains the external preprint’s review boundary.",
    review="Checked the entire original scope, all hopping signs and dimensions, then the full logarithmic-tail extension. The prime-dependent replacement retains two uniform atoms; its averaged coupling cost uses the divisor-logarithm bound. The full-polynomial discriminant includes all residual zero primes. The complete implication retains the stated external analytic input.",
    sections=[{"id": "dyson-whole-law-theorem", "title": "Every original law and every dimension"}, {"id": "dyson-small-dimensions", "title": "Exact small dimensions and forced factor"}, {"id": "dyson-primewise-replacement", "title": "Primewise replacement for unbounded hopping"}, {"id": "dyson-discriminant-comparison", "title": "The residual discriminant comparison"}],
    summary=r"Complete implication giving an irreducible residual with probability \(1-Ce^{-cn}\), including every original law and the full logarithmic-tail class."
)

for stem, html, entry in [
    ("anderson-whole-laws", anderson, anderson_entry),
    ("dyson-whole-laws", dyson, dyson_entry),
]:
    (out / (stem + ".html")).write_text(html.strip() + "\n")
    manifest = {"proofFiles": [stem + ".html"], "summary": entry["summary"], "entries": [entry], "sources": sources}
    (out / (stem + ".json")).write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

shared = subprocess.run([
    "pandoc", "-f", "markdown+tex_math_single_backslash", "-t", "html", "--mathjax",
    str(root / "jacobi_unconditional_factorization.md")
], check=True, capture_output=True, text=True).stdout
# Atlas performs its own math rendering. Keep Pandoc's TeX delimiters, but
# remove the renderer-specific span wrappers and the chapter-internal h1.
shared = re.sub(
    r'<span\s+class="math (?:inline|display)">(.*?)</span>',
    lambda match: match.group(1), shared, flags=re.DOTALL,
)
shared = re.sub(r'<h1(?=\s|>)', '<h2', shared).replace('</h1>', '</h2>')
(out / "jacobi-prime-mixing.html").write_text(provenance + "\n" + shared)
(out / "jacobi-prime-mixing.json").write_text(json.dumps({
    "proofFiles": ["jacobi-prime-mixing.html"],
    "summary": "Uniform one-prime mixing, root-field discriminants, logarithmic-tail height estimates, and primewise replacement: complete implications for the Anderson and Dyson families from the stated external zero-free input.",
    "entries": [], "sources": sources,
}, ensure_ascii=False, indent=2) + "\n")

subprocess.run([
    "pandoc", "-f", "markdown+tex_math_single_backslash", "-t", "latex",
    str(root / "jacobi_unconditional_factorization.md"), "-o", str(root / "jacobi_unconditional_factorization.tex")
], check=True)
print("Created separate Anderson, Dyson, and shared-method notes and manifests.")
