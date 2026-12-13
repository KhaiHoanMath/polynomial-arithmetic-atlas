# Complete arithmetic deliverables: third and fourth Chebyshev kinds

Date: 13 December 2026. Working directory: `/tmp/atlas-round4/arithmetic`.

## Scope completed

Use the **monic** recurrences

- `V_0=1`, `V_1=Y−1`, `V_(n+1)=Y V_n−V_(n−1)`;
- `W_0=1`, `W_1=Y+1`, `W_(n+1)=Y W_n−W_(n−1)`.

The three manuscripts together determine complete irreducible factorizations, exact arithmetic Galois groups, and faithful joint root actions for **every n≥1, every m≥1, and both adjacent coefficients +2 and −2**, after the input substitution `Y=X^m`.

The normalization matters: these are the usual third/fourth Chebyshev polynomials evaluated at `Y/2`. Do not silently replace the displayed monic recurrence by the standard recurrence with `2Y`; an additional rational input scaling changes radical norm characters.

## Files

- `W_all_powers.tex` and `W_all_powers.pdf`: all `W_n−2W_(n−1)` and their reflections `V_n+2V_(n−1)`, including the forced linear factor, every cyclotomic factor after composition, the quadratic boundary, and the full seed proof in an appendix.
- `V_all_powers.tex` and `V_all_powers.pdf`: all `V_n−2V_(n−1)` and their reflections `W_n+2W_(n−1)`, including every small index. It includes the complete general radical/group reconstruction and a V-only seed proof. Its cyclic-cubic case is proved in the following companion.
- `cyclic_cubic_all_powers.tex` and `cyclic_cubic_all_powers.pdf`: fully independent treatment of `X^(3m)−3X^(2m)+3` and its reflected sign, with an exact 75-triple certificate for the required fundamental unit group.
- `verify_W.py`, `verify_W.json`; `verify_V.py`, `verify_V.json`; `verify_cyclic_cubic.py`, `verify_cyclic_cubic.json`: exact finite verification supporting the uniform proofs.
- `audit_complex_meixner.md`, `audit_meixner_certificates.py`, `audit_meixner_certificates.json`: independent successful audit of the other agent's complex Meixner/Krawtchouk proof and exact certificates.
- `audit_laguerre_all_shapes.md`, `audit_laguerre_boundaries.py`, `audit_laguerre_boundaries.json`: independent successful audit of the corrected complete Laguerre-shape supplement, including both quadratic boundaries and exact arithmetic constants.

All three PDFs compile with Tectonic without warnings. Intermediate snippets `W_seed_appendix.tex` and `V_kummer_section.tex` are already incorporated into their main manuscripts; they need not be included in the final bundle. `cubic_unit_explore.py` is scratch exploration, not a deliverable.

## Main mathematical additions

### Fourth kind

A path matrix with endpoint diagonal entries −1,+1 has symmetric spectrum. Perturbing the +1 endpoint by one gives `W_n−2W_(n−1)`. Its endpoint resolvent at `it` is `−a(t)−ib(t)` with `a,b>0`, `b<1/t`. A determinant-argument identity and a Mellin integral yield the strict fractional trace interval `(0,1)`. Removing the forced root1 gives `(−1,0)`. This excludes every rational odd radical twist.

The degree-two seed `Y²−Y−3` is handled separately: central conjugation puts `γ·γ̄` back in `Q(√13)`, and the two primes above3 force each relation exponent to be a half-exponent. Mixed signs leave only the norm relation.

### Third kind

A continued-fraction comparison gives, for n≥3 and 0<s<1,

`3^s < sum sign(α_i)|α_i|^s < 1+2^s < 2·3^s`.

Good-prime inertia restricts a rational odd radical twist to `α=3^r w^ell`. The cases r=0 and r=1 contradict the trace interval and Frobenius congruence. For r≥2, an elementary positive lattice-point construction produces an algebraic integer γ of house below2 in the root field. Kronecker makes `Q(γ)` abelian. Primitivity forces it to equal the non-Galois S_n root field, contradiction. This resolves all indices, including pure powers of3; no local-unit-place exception remains.

### Exceptional cyclic cubic

For u³−3u+1=0, the unit group is `±u^a(u²−2)^b`. This is proved by reducing logarithmic vectors to a centered parallelogram and checking exactly75 integer triples using explicit norm and trace forms. The three roots of `Y³−3Y²+3` form a unimodular basis of the units outside3. Central conjugation makes every radical relation a half-exponent relation; sign vectors force it to be diagonal. This gives the exact group for every power, not an extrapolation from an S_n argument.

## Concrete examples for a user-facing answer

All polynomials below are irreducible for every m≥1, and the displayed numbers are their full arithmetic splitting-field degrees. Iverson brackets mean1 when the condition holds and0 otherwise.

1. `X^(3m)−3X^(2m)+3`:

   `3 m³ φ(m) / (3^[9|m] 2^[6|m])`.

2. `X^(3m)+3X^(2m)−3`:

   `3 m³ φ(m) / (3^[9|m] 2^[12|m])`.

3. `X^(4m)−3X^(3m)−X^(2m)+6X^m−1` (seed discriminant2777):

   `24 m³ φ(m) / 2^[2777|m]` for odd m;
   `48 m³ φ(m) / 2^[2777|m]` for even m.

4. `X^(5m)−3X^(4m)−2X^(3m)+9X^(2m)−X^m−3` (seed discriminant157457):

   `120 m⁵ φ(m) / (2^[157457|m] 2^[12|m])`.

5. `X^(3m)−5X^m−3` (fourth-kind residual at n=4, discriminant257):

   `6 m³ φ(m) / (2^[257|m] 2^[12|m])`.

The manuscripts give the actual faithful semilinear actions and all character constraints, so these are not order-only determinations.

The genuine reducibility boundary is `X^(2m)−3X^m+1` with even m=2r:

`(X^(2r)−X^r−1)(X^(2r)+X^r−1)`.

Both factors are irreducible, and their full joint group is proved. The reflected polynomial `X^(2m)+3X^m+1` is irreducible for every m; its even-power arithmetic parity condition is different and is stated explicitly.

## Verification counts

- W:15 seed indices,84 exact power irreducibility checks,10 independently computed small Galois groups.
- V:16 seed indices,128 exact power factorization/irreducibility checks,75,790 explicit lattice constructions,27 actual Galois groups of total degree≤6, and exact order/closure/orbit checks of both quadratic boundary actions through m=24.
- Cyclic cubic:75-triple integral unit certificate,48 power irreducibility checks,4 actual small Galois groups.
- Meixner audit: both supplied full discriminants, index-one subresultants, content factorizations, and integer Bezout identities were independently reconstructed and checked.
- Laguerre audit:12 truncated-seed indices,66 negative-shape factorization cases, and exact normal-closure/order/orbit checks for both quadratic boundaries for every d=1,...,16.

## Primary literature verified

- S. D. Cohen and W. W. Stothers, *The Galois group of f(x^r)*, Glasgow Mathematical Journal25 (1984),75–91. DOI: https://doi.org/10.1017/S0017089500005449 . Primary PDF: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8CB33674D9DE174E8745EA2B2934ECC8/S0017089500005449a.pdf/the-galois-group-of-fxr.pdf . In particular p.76 explicitly separates cyclic cubic seeds from the usual symmetric-group argument. Retrieved reference `turn998748325view0` (root must open itself before citing).
- G. Prasad and S.-K. Yeung, *Fake projective planes*, Inventiones Mathematicae168 (2007),321–370, revised arXiv v7 incorporating the2010 addendum: https://arxiv.org/pdf/math/0512115 . Section6.1 lists the minimum totally real discriminants in degrees2–8. Retrieved refs `turn760993086view0`, `turn717312869view1`. Only the small-degree table plus elementary Minkowski is needed in the seed appendices; the stronger Odlyzko estimate is not required.
- NIST DLMF, https://dlmf.nist.gov/18.7 , for third/fourth-kind conventions and reflection.

No assertion that these exact conclusions are absent from all prior literature is warranted by the searches. The proofs fill the identified atlas arithmetic scopes and supply complete explicit families; describe novelty as a new derivation/result within this research session, not a verified historical priority claim.
