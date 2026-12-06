# Uniform necklace and Mirimanoff proof audit

**Review date:** 6 December 2026. **Authored companion deductions:** Khai-Hoan Nguyen-Dang. This report records an independent check of the stated arguments, not a claim of journal publication or certified historical priority.

## Decisions

The all-power necklace arguments in Chapter 7 and the all-index non-alternation argument in Chapter 16 withstand the checks below. The catalogue must retain their precise scopes: the necklace Galois conclusions are finite certifications, and the Mirimanoff theorem proves an odd permutation without proving general irreducibility or the full wreath product. The Mirimanoff citation to the class-number formula needs an author correction: the linked lecture notes are by **Yichao Tian**, although hosted on J. Anschütz's website.

### Necklace residuals

Over $\mathbf Q$, the checked statements are:

- $R_{6p}(X^s)$ is irreducible for every prime $p\ge5$ and integer $s\ge1$.
- $R_{2qp}(X^s)$ is irreducible for every prime $p>q$ and $s\ge1$ when $q\in\{5,7,11\}$, and for arbitrary primes $q\ge5$ when $p>64q$.
- If the positive divisors of squarefree $m\ge2$ have distinct positive pair differences, the explicit bound in Chapter 7 gives strong irreducibility at radical $mp$. In particular, $p>16(\omega(m)+1)m$ suffices.

Here $R_n$ is the monic product, with multiplicities, of all nonzero noncyclotomic irreducible factors of the necklace polynomial. These statements concern $R_n$, not the visibly reducible whole polynomial. An arbitrary power substitution need not preserve the original symmetric Galois group.

### Mirimanoff and Nanninga residuals

For the precise reduced polynomials in Chapter 16, the group contains an odd permutation for every odd $n\ge9$ and every even $n\ge6$, including after base change to $\mathbf Q(\zeta_{12})$. The constant residual at $n=7$ is excluded. For each fixed number field, the notes also prove this assertion at every sufficiently large index; the even-index argument uses Siegel's finiteness theorem and supplies no uniform numerical threshold.

Karapetyan–Hambardzumyan's earlier Theorem 1.9 covers even $n\ge6$ with $n\not\equiv4\pmod{12}$. Their Question 1.8 asks for the full wreath group. The companion improvement fills the missing even congruence class, treats every odd index, and gives the stated base-field extensions. These improvements do not resolve Question 1.8. [Author version, Theorem 1.9 and Question 1.8](https://arxiv.org/html/2510.00020v4).

## Necklace: the parts that require proof, not a finite pattern

### 1. Power substitutions and reciprocal factors

If $z$ and $z^{-1}$ occur in a power substitution, their $s$th powers form an inverse pair in the original polynomial. Thus exclusion of noncyclotomic inverse pairs transfers to every substitution. This excludes reciprocal irreducible factors as well as a nonreciprocal factor appearing together with its reversal.

For the four fixed seeds $P(U)=U^{2q}-U^q-U^2+U$, $q=3,5,7,11$, the resultant identities and integer power sums were replayed exactly. No numerical root approximation is used. The noncyclotomic resultant factors have a conjugate too large to satisfy the seven-term root bound. The listed cyclotomic factors have the claimed multiplicities: at an off-diagonal root of unity, a derivative cancellation would force $p^{\varphi(k)}=1$ after taking field norms.

### 2. The large-prime argument at $6p$

The six possible interior support positions yield a linear system whose rows are incidences or differences of two incidences. Total unimodularity of graph incidence matrices bounds each relevant minor by the appropriate power of two. For a minimal dependence, the bound is

$$|w\cdot b|\le 2^6\cdot35s.$$

Since $N=s(6p-1)>2^6\cdot35s$ for $p\ge379$, an integer relation $w\cdot b+Nw\cdot c=0$ separates into two zero relations. This justifies lifting the autocorrelation identity to a Laurent polynomial ring; it is not an assumption that a large integer exponent behaves as an independent variable.

The divided difference $H(U,V)$ is absolutely irreducible because the seed polynomial has five distinct simple critical values and hence geometric monodromy $S_6$. At a simple nonzero root on each coordinate axis, the valuations of $(U,V)$ are respectively $(1,0)$ and $(0,1)$. Therefore the classes of $U,V$ are independent modulo every power in the complex function field. Kummer theory gives the full degree $rt$ for adjoining their $r$th and $t$th roots, so $H(U^r,V^t)$ stays absolutely irreducible on the torus. Its triangular Newton polygon rules out reciprocity. Unique factorization then forces the lifted polynomial to be the original or its reversal, contradicting a partial factor reversal.

### 3. The uniform house estimate

For squarefree $m$, the rational functions $P_m(z)$ and $P_m(1/z)$ generate $\mathbf C(z)$. Indeed, Lüroth's theorem and their unique poles at infinity and zero force any common intermediate generator, after a fractional-linear change, to be $cz^d$. The nonzero linear term of $P_m$ forces $d=1$. This proves that the reciprocal resultant is nonzero, with degree at most $2(m-1)^2$.

A noncyclotomic inverse root pair therefore gives an algebraic unit of degree at most $2(m-1)^2$. Applying Dimitrov's theorem to the reciprocal minimal polynomial gives a conjugate $z$ with

$$|z|\ge2^{1/(8(m-1)^2)}.$$

The root equation gives $|z|^{p(m-m/r)}\le2^{\omega(m)+1}-1$, where $r$ is the least prime divisor of $m$. The displayed bound in the notes is exactly the resulting contradiction. The stronger $p>64q$ estimate for $m=2q$ follows by setting $t=|z|^{pq}$: for $t\ge4$, the six smaller terms are strictly less than $\sqrt t$, giving $t^2<t+6\sqrt t\le4t\le t^2$.

Dimitrov's primary abstract states the precise constant for an integer polynomial with constant term one. The Annals record says **accepted 27 August 2026**, with forthcoming publication; it must not be assigned an invented final volume or page range. [Primary record](https://annals.math.princeton.edu/articles/22975).

### 4. Support reconstruction and the finite gap

The signed autocorrelation has exactly $\binom M2$ nonzero positive lags when the $M$ support marks have distinct differences. Its constant coefficient forces any competing integer polynomial to have at most $M$ terms. Counting pairs forces exactly $M$ coefficients, all equal to $\pm1$, and no repeated distances. Bekir–Golomb then determines the support up to translation/reflection, since $M$ is a power of two and is never six. The unique signed lag at each pair recovers the signs up to a global sign. The eight-mark case also has the independently published Postpischil–Gilbert verification. [Bekir–Golomb, IEEE Trans. Inform. Theory 53 (2007), 2864–2867](https://doi.org/10.1109/TIT.2007.899468); [Postpischil–Gilbert, Experimental Mathematics 3 (1994), §3](https://emis.de/ft/52010).

For the remaining small primes, the Mahler-measure argument is valid because $\alpha=\beta^r$ inside $\mathbf Q(\alpha)$ implies equality of the root fields and preserves nonreciprocity. Smyth's lower bound and the coefficient norm give $\theta^r\le2^{3/2}$. Thus only squares, cubes, and the exceptional negative fourth-power obstruction from Capelli require attention. Odd degree and norm $-1$ exclude the square and exceptional cases. The recorded residue norm at a good prime excludes cubes. [Smyth, §5.1, equation (15), printed p. 328](https://webhomes.maths.ed.ac.uk/~chris/papers/Smyth240707.pdf); [Guersenzvaig, §3, Capelli's Theorems 1–2, and Corollary 4.5](https://arxiv.org/pdf/1303.5333).

## Mirimanoff: regulator argument and its finite closure

The quadratic-composition identity

$$\operatorname{disc}(D(x(x+1)))=(-1)^d4^dD(-1/4)\operatorname{disc}(D)^2$$

follows from the discriminants of $x^2+x-t_i$ and the pairwise resultants $(t_i-t_j)^2$. The reduced polynomials are separable: a repeated numerator root must lie at a primitive cubic root of unity, and exactly its actual multiplicity is removed. The resulting square classes in the notes are therefore classes of nonzero discriminants.

At odd $n=2k+1$, a positive square discriminant would imply that the squarefree part $s$ of $2^{2k}-1$ satisfies $s\le3n\le7k$. Since $s\equiv7\pmod8$, the integer ring is $\mathbf Z[\sqrt s]$ and norm $-1$ units do not exist. In the Pell solution $2^k+y\sqrt s=\epsilon^j$, an even $j$ makes the half-trace odd. For odd $j$, the quotient $T_j(X_1)/X_1$ is odd and exceeds one unless $j=1$. It cannot divide a power of two. Thus the displayed Pell solution is the fundamental unit, and its regulator exceeds $k\log2$.

With $\Delta=4s$, the ordinary class-number normalization is

$$h\log\epsilon=\frac{\sqrt\Delta}{2}L(1,\chi_\Delta)=\sqrt s\,L(1,\chi_\Delta).$$

The first period of the character series is bounded by $1+\log\Delta$, and partial summation bounds its tail by one. Hence $R\le\sqrt s(\log(4s)+2)$. Under $s\le7k$ this contradicts $R>k\log2$ for $k\ge20000$ by the explicit elementary inequality in the notes. There is no missing factor of two from a narrow class number or a norm-minus-one fundamental unit. [Yichao Tian, Lectures on Algebraic Number Theory, Theorem 7.5.4 and proof, printed p. 81](https://janschuetz.perso.math.cnrs.fr/lehre/ANT.pdf#page=81).

The two finite residue checks were replayed through odd index 39,999. Over $\mathbf Q$, the counts were 9,999 negative classes, 4,998 dyadic exclusions and 4,999 odd-prime exclusions. Over $\mathbf Q(\zeta_{12})$, both candidate scales $n$ and $3n$ were excluded, with 29,994 dyadic and 9,998 odd-prime exclusions. The largest prime witness was 79. No large-integer fallback test was needed. This finite computation closes an explicit theorem bound; it is not extrapolation from a numerical pattern.

## Priority and replay limits

The primary sources inspected include the 2026 Karapetyan–Hambardzumyan author version, [Nanninga's 2013 thesis](https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/858747a8-a489-4738-b8b8-aa6879b57521/content), including Appendix B, and [Lucie Gatzmaga's 2022 Warwick research report](https://urss.warwick.ac.uk/files/original/3fc57ea37d8cadc07933e24d3aad5a27.pdf), §§4–5. The last gives a Frobenius/cross-ratio program and leaves its uniform goal open; no regulator proof or uniform non-alternation theorem appears there. Helou's publisher metadata was checked, but the full-text download was behind a CAPTCHA and was not obtained. These checks support the bounded wording “no earlier proof of this exact scoped result was located,” not an absolute historical-first declaration.

Exact replays in this pass covered the four fixed necklace resultants, every prime $5\le p\le373$ needed by the $6p$ proof, and all 81 records with $q=5,7,11$ and $q<p\le127$, including their noncube and cyclotomic-intersection checks. The larger $6p$ range $379\le p\le768$ and the full Mirimanoff wreath-group witness collection were not freshly replayed in this pass.
