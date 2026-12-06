# Riley and Yamamura: public proof and attribution review

**Khai-Hoan Nguyen-Dang · 6 December 2026**

This review concerns the mathematical scope and provenance of two contributions in the atlas. It records internal proof review and exact computation; it does not claim journal acceptance or certify historical priority. The rewritten chapters preserve all existing proof anchors.

## Public statements

| Contribution in these notes | Exact scope | Public status |
| --- | --- | --- |
| Parabolic twist Riley groups | For every integer $q\ne0$, the proposed proof gives $\operatorname{Gal}(P_q/\mathbb Q)=S_d$, with $d=2q-1$ for $q>0$ and $d=-2q$ for $q<0$. | Proposed theorem by Khai-Hoan Nguyen-Dang; no gap found in the present audit. The catalogue group status remains **Claimed**. |
| Twist Riley groups with variable meridian trace | Both arithmetic and geometric groups are proposed to be $S_d$ over $\mathbb Q(t)$; the algebraic constant field is $\mathbb Q$. | Consequence of the preceding proposed theorem, with a separately checked constant-field argument; **Claimed** is retained. |
| Logarithmic density theorem | For $F_n=1+\sum_{j=1}^n X^j/j$, the exceptional nonsquare degrees satisfy $E_{\rm ns}(x)\ll x^{1/2-\eta}$, and $E(x)\le c_0\sqrt{x}+O(x^{1/2-\eta})$, where $c_0=(1-\sqrt{6/7})/[2(1-2^{-1/2})]$. | Theorem proved in these notes by Khai-Hoan Nguyen-Dang. The complete all-degree group assertion remains **Open**. |
| Limitation of a fixed finite list of local discriminant tests | For every finite prime set $S$, at least $\gg_S\sqrt{x}$ square degrees $n\le x$ have group $S_n$ although $D_n$ is a square in every $\mathbb Q_p$, $p\in S$. | Proposition proved in these notes. This concerns nonsquare-discriminant tests, and does not assert a limitation on every possible method using local information. |
| Additional prime-cofactor cases | Every prime $q$ gives $S_{mq}$ for each $m\in\{9,11,13,15,21\}$. | Exact extension using the published Cullinan–Gajek-Leonard criterion and certified finite exceptions. |
| Finite logarithmic ranges | Every $1\le n\le10^9$ and every positive square degree $n\le10^{16}$. | Exact finite certificates. The full-range independent replays and their outcomes are recorded separately. |
| Twist discriminant identities | The explicit polynomial discriminant, signature and asymptotic hold for every $q\ne0$ by the Laurent identity. The field-discriminant and unramified-extension conclusions use the proposed local proof. | Authored family calculation. The general transposition-inertia criterion and alternating-extension construction are classical. |

## What the source comparison establishes

Hoste and Shanahan already prove the parabolic twist polynomial irreducible. Morifuji explicitly states the same signed-degree normalization in Lemma 2.1. Those results are not contributions of this edition. Le and Palmer explicitly ask the all-degree group and trace-field questions after reporting computations through degree 99. The proposed Riley theorem would answer their Questions 5.1 and 5.2. Through their published Theorem 1.3, it also implies uniqueness of their totally geodesic thrice-punctured sphere for every odd trace-field degree at least three. It does not settle the even-degree geometric question.

Cullinan and Gajek-Leonard give infinite families and all-degree alternating containment, but their fixed-cofactor families do not by themselves give density one in the degree variable. Nguyen-Dang's October 2026 preprint explicitly formulates the logarithmic density problem on page 46. The present quantitative theorem addresses that problem while leaving Yamamura's stronger all-degree conjecture open.

The real signature of the twist trace fields is also already covered by Dean–Tran, Theorem 1; the elementary proof in the discriminant supplement is a rederivation.

The accurate priority wording is: **“A result proved (or proposed, for Riley) in these notes by Khai-Hoan Nguyen-Dang; no earlier result of this exact scope was located in the primary sources reviewed on 6 December 2026.”** A search without an earlier hit is not a proof of historical first priority.

## Proof audit

### Riley: the delicate local points

The substitution $u=v-v^{-1}$ gives
\[
(v^2+1)v^{2q-1}P_q(u)=(v+1)-(v-1)v^{4q-1}.
\]
It holds in both index directions, by the recurrence and its initial values. In characteristic two, the removed factor $v+1$ is the only ramification point of the substitution, and the remaining roots are simple because $4q-1$ is odd.

In odd characteristic, put $h=4q-1$ and $R=v^h(v-1)/(v+1)$. Away from $v^2=-1$, a multiple root must have $hu+2=0$, and its multiplicity is at most two. At $v^2=-1$, a multiple root of $P_q$ would force $R-1$ to vanish to order at least five. Its derivative would then have order at least four, whereas
\[
R'/R=\frac{h(v^2-1)+2v}{v(v^2-1)}
\]
has unit denominator and a nonzero numerator of degree at most two. This rules out the apparent branch-point loophole. Primes dividing $h$ are unramified, since the remaining numerator is the nonzero constant $2$ in the unramified coordinate. If an odd prime divides $h^2+1$, the only candidate $u=-2/h$ for a multiple root satisfies $u^2+4=0$, so the branch-point argument again excludes it. Thus $\gcd(\operatorname{disc}P_q,2h(h^2+1))=1$.

All roots are integral, and inertia fixes every simple residue root. It can therefore move at most one pair of roots at each prime. The normal subgroup generated by finite inertia is the full group by Minkowski's discriminant bound. Published irreducibility then turns these transpositions into $S_d$. This is an upper bound on each inertia group, not an assertion that every double residue root ramifies. At the index prime $q=-46$, $p=71$, the polynomial discriminant has valuation two but the field is unramified there; the argument and supplement explicitly allow this case.

For variable trace, the trace-zero splitting field is $\mathbb Q(\zeta_{|h|})^+$, ramified only at primes dividing $h$; the parabolic splitting field is unramified at those primes. Their intersection is therefore $\mathbb Q$. Both specializations are separable and preserve degree. Hensel lifting places the generic splitting field inside each $K_a((t-a))$, so its algebraic constant field embeds into both specialized fields. The constant field is normal over $\mathbb Q$, making those embeddings compatible as subfields of a fixed algebraic closure. This proves rational constants.

### Yamamura: the analytic and local points

The odd-prime normalization $P^{n-1}D_n$ has a square scaling factor for $n\equiv1\pmod4$. Hence a quadratic nonresidue of its resultant reduction proves $S_n$. The dyadic computation is a unit calculation modulo eight, so a unit congruent to one is genuinely a square in $\mathbb Q_2$.

For a nonsquare exceptional degree $n=ds^2$, the kernel $d>1$ is squarefree and $d\equiv1\pmod4$. Every prime in $(n/2,n)$ would have $(d/p)=1$. Motohashi's precise form of Gallagher's theorem excludes all $d<X^\theta$ on either fixed prime interval used in the proof. The possible exceptional real zero causes no obstruction: its positive correction is subtracted when recovering the ordinary character sum, and thus strengthens the required upper bound. Heath-Brown's theorem then bounds the number of remaining kernels. With $\epsilon=\theta/16$, the displayed error is $O(X^{1/2-\theta/4})$ after absorbing the logarithm. All source hypotheses, including the conductor restriction and short-interval inequalities, are met for a fixed sufficiently small positive $\theta$.

For the finite-place proposition, the congruence $s\equiv1\pmod{p(p^{L_p}-1)}$ makes every auxiliary resultant equal to one modulo each listed odd prime. The extra witness prime is outside the prescribed set; its congruences are compatible because the auxiliary prime $q$ is coprime to the fixed modulus. Irrational rotation has bounded return gaps to the selected open interval, which upgrades infinitely many examples to the claimed $\gg_S\sqrt{x}$ lower bound. No lower bound for actual nonsymmetric degrees is asserted.

In the prime-cofactor argument, the exceptional set is the **union** of the prime divisors of the numerators of $X(m)$ and $Y(m)$, together with primes at most $m$. Omitting either numerator would invalidate the published criterion. The recursive primality certificates and rational resultants were freshly replayed.

## Primary source locators

| Source | Locator and role | Access in this review |
| --- | --- | --- |
| J. Hoste and P. D. Shanahan, *Trace fields of twist knots*, J. Knot Theory Ramifications **10** (2001), 625–639, [DOI](https://doi.org/10.1142/S0218216501001049) | Theorem 1: irreducibility. | Publisher/institution metadata checked; theorem and exact normalization crosschecked through Morifuji's published paper. |
| T. Morifuji, *On a conjecture of Dunfield, Friedl and Jackson*, C. R. Acad. Sci. Paris I **350** (2012), 921–924, [published PDF](https://www.numdam.org/item/10.1016/j.crma.2012.10.013.pdf) | §2, pp. 922–923; Lemma 2.1 and Examples 2.2: normalization, signed degree, irreducibility. | Full primary text inspected. |
| K. Le and R. Palmer, *Totally geodesic surfaces in twist knot complements*, Pacific J. Math. **319** (2022), 153–179, [DOI](https://doi.org/10.2140/pjm.2022.319.153), [preprint](https://arxiv.org/pdf/2009.04637) | Equation (3), Theorem 1.3, Corollary 1.4, §5.1 Questions 5.1–5.2; preprint pp. 2–4 and 21. | Full primary preprint inspected. |
| S. Yoon, *A vanishing identity of adjoint Reidemeister torsions of twist knots*, Algebr. Geom. Topol. **22** (2022), 227–249, [DOI](https://doi.org/10.2140/agt.2022.22.227), [preprint](https://arxiv.org/pdf/2002.12576) | §2.2, equations (4)–(6): the two-variable recurrence and sign convention. | Primary preprint normalization inspected. |
| J. C. Dean and A. T. Tran, *On nonabelian representations of twist knots*, Involve **9** (2016), 831–838, [published PDF](https://msp.org/involve/2016/9-5/involve-v9-n5-p10-s.pdf) | Theorems 1–2: real-root signature and an alternative irreducibility proof in a different trace-coordinate presentation. | Full primary statements inspected. |
| K. Jo and H. Kim, *Continuant, Chebyshev polynomials, and Riley polynomials*, J. Knot Theory Ramifications **31** (2022), 2150078, [preprint](https://arxiv.org/pdf/2201.03922) | Corollaries 5.3–5.4: the square-substitution factorization; their parameter is $\lambda=-u$ in the atlas convention. | Full primary preprint inspected. |
| J. Cullinan and R. Gajek-Leonard, *On the discriminants of truncated logarithmic polynomials*, Integers **25** (2025), A39, [published PDF](https://math.colgate.edu/~integers/z39/z39.pdf) | Conjecture 1; Theorems 1, 3 and 5; Proposition 2; especially pp. 7–11 for the cofactor exceptions. | Full published text inspected. |
| K. Monsef Shokri, J. Shaffaf and R. Taleb, *Galois groups of Taylor polynomials of some elementary functions*, Int. J. Number Theory **15** (2019), 1127–1141, [DOI](https://doi.org/10.1142/S1793042119500623) | Published irreducibility and alternating containment; see also Cullinan–Gajek-Leonard §1. | Metadata checked and precise family attribution crosschecked in the 2025 primary paper; no claim to have independently reproved their whole theorem. |
| P. X. Gallagher, *A large sieve density estimate near $\sigma=1$*, Invent. Math. **11** (1970), 329–339, [DOI](https://doi.org/10.1007/BF01403187) | Theorem 7, p. 337; used in the explicit form in Motohashi. | Original journal scan inspected at Göttingen; the exceptional-zero correction has positive sign. Motohashi attributes his Theorem 17 to Gallagher on p. 162. |
| Y. Motohashi, *Lectures on Sieve Methods and Prime Number Theory*, TIFR **72** (1983), [PDF](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr72.pdf) | §6.2, Theorem 17, p. 154; corrections for trivial and exceptional characters; notes p. 162. | Full primary text inspected. |
| D. R. Heath-Brown, *A mean value estimate for real character sums*, Acta Arith. **72** (1995), 235–275, [DOI](https://doi.org/10.4064/aa-72-3-235-275), [journal PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf) | Theorem 1, p. 237: both summation variables are odd squarefree integers. | Original journal PDF downloaded and inspected. |
| K.-H. Nguyen-Dang, *Galois groups of Taylor polynomials: prescriptions and arithmetic families*, October 2026, [v3](https://hexagonmath.org/pdf/2610.00527v3) | p. 46, “The logarithmic discriminant”: the density question. | Primary preprint inspected. |
| T. Kondo, *Algebraic number fields with the discriminant equal to that of a quadratic number field*, J. Math. Soc. Japan **47** (1995), 31–36, [DOI](https://doi.org/10.2969/jmsj/04710031), [published PDF](https://www.jstage.jst.go.jp/article/jmath1948/47/1/47_1_31/_pdf/-char/ja) | Theorem 1, p. 31, and Lemma 4, p. 35: the general transposition-inertia and discriminant criterion. | Full published text inspected. |
| K. S. Kedlaya, *A construction of polynomials with squarefree discriminants*, Proc. Amer. Math. Soc. **140** (2012), 3025–3033, [preprint](https://arxiv.org/pdf/1103.5728) | Introduction and Corollary 1.3: general constructions with prescribed signature. | Full primary preprint inspected. |
| J. Sorenson and J. Webster, *Strong pseudoprimes to twelve prime bases*, Math. Comp. **86** (2017), 985–1003, [DOI](https://doi.org/10.1090/mcom/3134), [preprint](https://arxiv.org/pdf/1509.00864) | Theorem 1.1: the least composite passing the first twelve prime bases is $318665857834031151167461>2^{64}$. | Primary theorem inspected; the replay's candidates are below $5\cdot10^{15}$. |

## Files for integration

- `proofs/38-watch.md`: complete revised logarithmic chapter.
- `proofs/41-round2-geometry.md`: complete chapter with only the Riley passages revised.
- `review/source-checks/riley-discriminants.md`: complete revised supplement.
- `catalogue-row-updates.json`: four row patches, keyed by existing identifiers; no `irStatus` or `gStatus` changes.
- `attribution-updates.json`: matching authorship/priority overlay patches.
- `verification-results.json`: exact replays, compiler/runtime details and source hashes, updated after the full ranges complete.

The original Gallagher statement was inspected in the Göttingen digitization, [printed p. 337](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN356556735_0011:00000349/full/1800,/0/default.jpg) and p. 338. The article metadata and scan are linked by [EuDML](https://eudml.org/doc/142061).

The `checks/vendor` directory contains a temporary numerical dependency, and `sources` contains downloaded literature for inspection. These directories are not intended for publication in the atlas.
