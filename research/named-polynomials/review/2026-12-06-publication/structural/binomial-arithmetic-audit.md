# Independent audit of the truncated-binomial certificate

**Reviewed 6 December 2026.** This audit concerns Chapter 29 of the named-polynomial proof notes attributed to **Khai-Hoan Nguyen-Dang**. It checks the finite arithmetic reduction and its complete certificates. It does not assert the unrestricted conjecture that every sextic index \(n\ge11\) has group \(S_6\), and it does not establish historical priority for the bounded certificate or the low-degree results.

## Outcome

No gap was found in the sixteen-stream Pell reduction, its treatment of the prime five, the finite modular sieve, or the certified fifth-power Thue enumeration. The advertised bound \(10^{1,000,000}\) is supported by the reduction and exact certificate, not by an enumeration of that many indices. The four complete congruence covers additionally settle their entire Pell streams, without an index bound.

The citation to the PARI/GP `thueinit` documentation should be changed to [Polynomials and power series, `thueinit`](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Polynomials_and_power_series.html#thueinit). The old `General_number_fields.html#thueinit` locator does not identify this function in the current manual. The manual explicitly states that a nonzero flag certifies the result unconditionally; the replay uses `thueinit(F,1)` throughout.

## Complete Pell reduction

For an index not already settled by a prime \(\ell\ge7\) with odd valuation in \(n-2\) or \(n-4\), write
\[
n-2=au^2,\qquad n-4=bv^2,
\quad a,b\in\{1,2,3,5,6,10,15,30\},\quad \gcd(a,b)\mid2.
\]
With \(D=ab\) and \(X=au\), the norm equation is
\[
X^2-Dv^2=2a,\qquad a\mid X.
\]
The coefficients \(a,b\) are squarefree, so \(D\) is a square precisely when \(a=b\); the resulting positive-integer equation \(a(u-v)(u+v)=2\) has no solution. For nonsquare \(D\), use the least unit \(\epsilon=S+H\sqrt D>1\) of norm one **in \(\mathbb Z[\sqrt D]\)**. It is unnecessary to use the fundamental unit of the maximal order. Both multiplication by \(\epsilon\) and by its inverse preserve integral coordinates and \(a\mid X\), because \(a\mid D\).

Every positive solution has a unique representative \(\alpha_0=X_0+v_0\sqrt D\) in
\[
\sqrt{2a}\le\alpha_0<\epsilon\sqrt{2a}.
\]
The norm relation gives
\[
v_0=\frac{\alpha_0-2a/\alpha_0}{2\sqrt D}.
\]
This expression is strictly increasing for \(\alpha_0>0\). The interval is therefore equivalent to \(0\le v_0<H\sqrt{2a}\), along with the norm equation and divisibility condition. Seeds with \(v_0=0\) must be retained: they can produce admissible positive solutions after multiplication by \(\epsilon\). Every original positive solution is obtained with a nonnegative exponent. Direct exact enumeration gives the following sixteen seeds.

| \(a\) | \(b\) | \(X_0\) | \(v_0\) | \(S\) | \(H\) |
|---:|---:|---:|---:|---:|---:|
|1|2|2|1|3|2|
|2|1|2|0|3|2|
|2|3|2|0|5|2|
|2|5|2|0|19|6|
|2|6|2|0|7|2|
|2|6|4|1|7|2|
|2|10|2|0|9|2|
|2|15|2|0|11|2|
|2|30|2|0|31|4|
|2|30|8|1|31|4|
|3|1|3|1|2|1|
|3|10|6|1|11|2|
|5|2|10|3|19|6|
|5|3|5|1|4|1|
|6|1|6|2|5|2|
|10|2|10|2|9|2|

The height estimate follows from \(\alpha_j\ge\sqrt{2a}\epsilon^j\) and \(X_j=(\alpha_j+2a/\alpha_j)/2\):
\[
n_j=X_j^2/a+2\ge\epsilon^{2j}/2+2.
\]
Every displayed unit exceeds two. If \(j>2,000,000\), then \(n_j>2^{4,000,000}>10^{1,000,000}\). Thus all indices at or below the stated height occur among the exponents that were checked.

## Why the prime five must remain

At \(n=17\), the valuation of \(n-2=15\) at five is odd, but
\[
P_{17,6}(X)\bmod5=X^6+3X^5+X^2+2X+1
\]
is squarefree and irreducible over \(\mathbb F_5\). This was recomputed independently by Frobenius gcds. The splitting field is unramified at five, so there is no inertia element of type \((2,4)\) at this prime. Consequently the Newton-polygon argument used for \(\ell>6\) cannot justify excluding five from the squarefree coefficients.

The author manuscript of Filaseta–Moy, §4, uses a prime condition \(p>3\) at this step and reduces to coefficients supported on two and three. The Chapter 29 calculation correctly keeps five and hence obtains sixteen streams. This observation identifies the limitation of that particular local deduction; it does **not** refute their eventual-group result or the later finiteness theorem.

## Exact computations replayed

1. The independent, standard-library `sextic_replay.py` reconstructed all sixteen seeds, computed every finite-field factor degree through gcds with \(X^{q^i}-X\), checked the complete modular periods, verified every deletion count, and covered every exponent \(0\le j\le2,000,000\). The only surviving admissible indices were \(8,10\). All fifty distinct primes in the certificate are prime, lie above five, and are at most 263.
2. The same replay verified all four complete infinite congruence covers. Each used profile is periodic modulo sixty on its own complete recurrence cycle; their unions cover all sixty exponent residues. This is an unbounded assertion for those four streams, not an extrapolation from the finite run.
3. A separate new standard-library script, `verify_sextic_thue_independent.py`, rebuilt the fifth-power coefficient set and congruence filters. It recovered 362 ordered pairs, 148 primitive forms and 180 right-hand sides. It reran all 180 Thue equations under **PARI/GP 2.19.1, with `thueinit(...,1)`**. Every complete solution set exactly matched the archived certificate. The thirteen surviving indices and their squarefree \((1,5)\) Frobenius witnesses were checked independently.
4. The two quartic Thue systems used for the quintic discriminant were also rerun with unconditional certification. Both quartics are irreducible, both resultants have absolute value 1080, and all 64 right-hand sides yield precisely the retained values \(|s|=3\) and \(|s|=7\). These are outside the admissible range \(s=2n-5\ge9\).
5. A further independent script, `verify_binomial_low_degree_independent.py`, rebuilt the cubic coefficient reductions in degrees four and five and reran all 19 and 62 equations, respectively, with `thueinit(...,1)`. Every complete solution set matched the archive. All eleven finite-field witnesses were recomputed. The coefficient-pair counts 40 and 125 and the exceptional-index lists in the note are correct.

The independent sextic replay script and its generated GP inputs and JSON outcome are included beside this audit. The result rests on exact arithmetic and PARI's documented complete Thue solver, not on numerical root approximations or a search restricted to small possible solutions.

## Prior literature and contribution scope

The following items must retain their original attribution:

- **Discriminant identity and general Newton-polygon setup:** Michael Filaseta and Richard Moy, *On the Galois group over \(\mathbb Q\) of a truncated binomial expansion*, Colloquium Mathematicum **154** (2018), 295–308, [doi:10.4064/cm7474-3-2018](https://doi.org/10.4064/cm7474-3-2018); author manuscript, equation (1), Lemmas 2–3 and §4, [primary PDF](https://webpages.leeu.edu/rmoy/files/2018/08/truncatedbinomialgaloisgroup.pdf).
- **The exceptional projective groups at \(n=8,10\):** already identified by Filaseta–Moy, §4 (their parameter \(t=1,3\), with \(n=t+7\)). These cases are not new discoveries in the atlas.
- **Sextic finiteness:** Jacob Juillerat's 2021 dissertation attributes its result to joint work with Jeremy Rouse; [university record](https://scholarcommons.sc.edu/etd/6321/) confirms finiteness of the projective exceptional set. The independent argument by Martin Klahn and Marc Technau is *Galois groups of \(\binom n0+\binom n1X+\cdots+\binom n6X^6\)*, International Journal of Number Theory **19** (2023), 2443–2450, [doi:10.1142/S1793042123501208](https://doi.org/10.1142/S1793042123501208); [author manuscript](https://arxiv.org/pdf/2304.12658), Theorem 2 and the following attribution on p. 2. The Faltings argument supplies finiteness, not the unrestricted assertion for every \(n\ge11\).
- **A related 2024 paper:** Shanta Laishram and Prabhakar Yadav, *Irreducibility and Galois groups of truncated binomial polynomials*, International Journal of Number Theory **20** (2024), 1663–1680, [doi:10.1142/S1793042124500817](https://doi.org/10.1142/S1793042124500817), has an [institutional abstract](https://digitalcommons.isical.ac.in/journal-articles/4864/) distinguishing its unconditional irreducibility ranges from eventual Galois results conditional on an explicit \(abc\) conjecture. Its full text was not obtained during this audit; no claim of a complete priority search is justified.

The appropriate public contribution label is **an authored certificate theorem/application in these notes**, credited to Khai-Hoan Nguyen-Dang, with the precise bounded sextic conclusion and the four unbounded streams stated separately. The all-degree/sufficiently-large results above remain attributed to their authors. This audit did not locate the same numerical height certificate in the primary sources reviewed, but absence from this search is not a proof of historical priority.
