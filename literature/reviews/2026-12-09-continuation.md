# Complete Taylor and Jacobi groups, and generic Tutte parallel extensions

**Proof review and edition update — 9 December 2026**

This continuation separates three kinds of work: new all-degree completions in
the Atlas, complete checks of the author's already public theorems, and a
generic theorem whose exceptional set remains part of its statement. The
published chapters contain the proofs, exact finite certificates and source
comparisons. A successful finite computation is never used to extrapolate to
unbounded degree.

## Completed statements

Write

\[
B_{s,n}(X)=\sum_{j=0}^{n}\frac{(s)_j}{j!}X^j,
\qquad n\ge1.
\]

All root actions below are the natural permutation actions, and degree one has
the trivial group \(S_1\).

| Family | Irreducibility and exact group | Nature of this edition's work |
|---|---|---|
| Central-binomial sections \(C_n=\sum_{j=0}^n\binom{2j}{j}X^j\) | Irreducible in every degree; \(A_n\) exactly at \(n=2r(r+1)\), \(r\ge1\), and \(S_n\) otherwise | Complete check of Wei's irreducibility and Nguyen-Dang's public all-degree group theorem |
| Catalan sections \(P_n=\sum_{j=0}^n\binom{2j}{j}X^j/(j+1)\) | Irreducible with group \(S_n\) in every degree | Complete check of Seki's irreducibility and Nguyen-Dang's public group theorem |
| Gauss–Radau interior polynomials \(P_n^{(0,1)}\), \(P_n^{(1,0)}\) | Irreducible with group \(S_n\) in every degree | Atlas all-degree completion of the corresponding eventual Jacobi range |
| Four Kaneko–Zagier residuals \(P_n^{(\pm1/3,\pm1/2)}\) | Irreducible with group \(S_n\) in every degree | Complete check of Nguyen-Dang's public Theorem 1.1, including every finite range |
| Square-root sections \(B_{-1/2,n}\) | Irreducible with group \(S_n\) in every degree | Atlas completion of a pattern already observed experimentally by Katz–Rivin |
| Cube-root sections \(B_{-1/3,n}\) | Irreducible with group \(S_n\) in every degree | Atlas completion of the Katz–Rivin experimental cube-root sequence |
| \(B_{3/2,n}\) | Irreducible in every degree; \(A_n\) exactly at \(n=6r(r+1)\), \(r\ge1\), and \(S_n\) otherwise | Wei supplies all-degree irreducibility; the Atlas completes every group |
| \(B_{5/2,n}\) | Irreducible in every degree; \(A_n\) exactly at \(n=10r(r+1)\), \(r\ge1\), and \(S_n\) otherwise | Wei supplies all-degree irreducibility; the Atlas completes every group |
| Tutte polynomials of parallel extensions of a connected rank-\(r\) matroid | Absolute irreducibility for every positive multiplicity vector; geometric and arithmetic \(S_r\) outside finitely many homogeneous rational hyperplanes; no exceptions in ranks one and two | Complete Atlas proof of the precise generic scope, including nonprimitive vectors |
| General fixed \(s\in\mathbb Q\setminus\mathbb Z\) | Explicit eventual irreducibility over every fixed number field; exact alternating/symmetric criterion and exceptional-degree count | Complete check of Nguyen-Dang's public Theorem C; initial degrees remain outside the general theorem |

The first eight rows concern every positive degree over \(\mathbb Q\).
The last two rows retain their stated restrictions. In particular, a generic
parallel-extension theorem does not solve the ordinary Tutte group conjecture,
and an effective eventual theorem does not classify all small degrees for all
rational exponents.

## Proof chapters

- [Central-binomial Taylor polynomials](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/central-binomial-complete-groups.html)
- [Catalan Taylor polynomials](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/catalan-complete-groups.html)
- [Gauss–Radau polynomials](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/radau-complete-groups.html)
- [All four Kaneko–Zagier families](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/kaneko-zagier-complete-groups.html)
- [Three half-integral Taylor sequences](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/half-integral-taylor-complete-groups.html)
- [Cube-root Taylor polynomials](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/cube-root-taylor-complete-groups.html)
- [Tutte parallel extensions](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/tutte-parallel-complete-groups.html)
- [Effective rational-binomial classification](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/binomial-effective-classification.html)

## What was checked mathematically

### Local cycles and exact signs

The translated binomial identity

\[
B_{s,n}(1-Y)=\frac{(s+1)_n}{n!}
\sum_{j=0}^{n}(-1)^j\binom nj\frac{s}{s+j}Y^j
\]

exposes a unique coefficient of valuation \(-1\) at a suitable prime larger
than the degree. Primitive Newton edges give two irreducible local factors.
The tame inertia generator acts simultaneously as two cycles; the proof does
not isolate one cycle unless the necessary coprimality has been established.
The block-system argument and Müller's classification then give alternating
containment. The dependence on the finite simple group classification in this
route is stated explicitly.

The exact discriminant is derived from the coefficient recurrence, rather
than guessed from samples:

\[
\operatorname{Disc}(B_{s,n})=
(-1)^{n(n-1)/2}s(n+s)^{n-1}
\left(\frac{(s)_n}{n!}\right)^{n-2}.
\]

For even degree and \(s=a/b\), its rational squareclass is
\([(-1)^{n/2}a(a+bn)]\). This gives the precise alternating degrees. Odd
degrees receive an actual odd inertia element or an explicit small-degree
certificate; nonsquareness is not assumed from a few discriminant values.

The half-integral proof required one real boundary repair. In the square-root
prime tables, the right endpoint equals the smallest listed prime. That prime
is unusable there. Every such endpoint is instead handled using prime degree
and the second prime's supported short cycle. All sixteen endpoints have
separate checks. The positive-parameter tables have strict prime inequalities
throughout and require no such repair.

### Cube-root sections: every degree

For \(B_{-1/3,n}\), the translated denominator is \(3j-1\).
Primes in the two nonzero classes modulo three give the two indices
\((p+1)/3\) and \((2p+1)/3\). Two successive applications of Nagura's
theorem produce incompatible proper-factor degree sets for every \(n\ge25\).
Twenty-three exact irreducible reductions complete the smaller degrees.

The group proof uses the actual modulus-eighteen Ramaré–Rumely constant
\(0.003228\), including its common-upper-endpoint formulation across the
\(10^{10}\) threshold. The eligible-prime lower bound exceeds both block
divisibility exclusions, with a strict margin. Forty-one consecutive prime
rows reach degree 1,119,999,618 and overlap the analytic range from \(10^9\).
Every smaller group is covered by an explicit local or modular certificate.
The even-degree discriminant class \([(-1)^{n/2+1}(3n-1)]\) is always
nonsquare; odd degrees receive an explicit odd permutation. The sequence was
already identified experimentally by Katz–Rivin, and the proof retains that
attribution.

### Catalan root reflection and two possible blocks

The irreducibility proof reconstructs Seki's root annulus, factor-reflection
argument and nonzero integer resultant contradiction. Every smaller degree
has a fresh irreducible-reduction witness. For the group, local inertia and
prime counting exclude block systems with at least three blocks. The remaining
two-block case uses Frobenius on the unit roots, whose reduction satisfies
\(u^p=4-u\). The product of the two block sums is integral and constrained
modulo several primes. Those constraints force distinct rational block sums,
contradicting transitivity. The chapter spells out why the decomposition group
fixes both blocks; this is not an inference from irreducibility alone.

### Gauss–Radau resultant comparison

The specialization to \(P_n^{(0,1)}\) supplies explicit projective moment
bounds, including the residue class at infinity. A real derivative estimate,
Chebyshev–Hadamard bound, and exact binary content comparison force a numerical
inequality incompatible with a factorization. Hanson’s least-common-multiple
bound makes the contradiction uniform from degree 200. The remaining degrees
are closed by exact modular factor-degree intersections. Reflection gives the
other endpoint family.

A separate prime-cycle argument establishes alternating containment. The
Jacobi discriminant supplies an odd local valuation, giving \(S_n\).
Nagura’s theorem covers every degree from 38, and explicit certificates cover
every smaller group. Restoring the prescribed rational endpoint factor does
not change the splitting field.

### Kaneko–Zagier: written proof and the full finite ranges

The review checks the exact modular/Jacobi normalization, projective moment
identity, joint carry/content calculation, the local root-distance estimates
at two and three, the digit-sum deficits, and elimination of the unknown
endpoint valuation shares. The explicit upper and lower comparisons cover
the unbounded irreducibility range. The separate group proof checks its prime
progressions, block-system exclusions and supported cycle.

The offline runner completes all finite inputs. It uses nine source files
retained verbatim from the public companion commit
`4dcebb408099c46e16258b0129e8d108299f3a93`, with byte counts and SHA256 hashes.
An additional even-cycle prime checks oddness in every prime-pair group case.
It avoids dependence on a blanket nonsquare-discriminant assertion at degree
one. Two independent logarithm implementations were checked during the audit.
This is not a claim that a Lean development has no remaining computational
hypotheses.

### Tutte parallel extensions and their predecessors

The proof first places a circuit's ordinary two-root collision inside the
shifted torus \(z_e=1+v_e\) of an arbitrary connected matroid. The resulting
reduced discriminant divisor makes the sign quadratic extension ramify there.
Every torus power map is unramified there. Since the only nontrivial abelian
quotient of \(S_r\) is its sign quotient, the full splitting field has trivial
intersection with every Kummer power extension.

Toric Bertini is applied to the full splitting cover, not just a one-root
cover. Applying it after a square pullback also excludes the unique possible
quadratic intersection when all multiplicities have a common even factor.
The conclusion consequently includes all positive exponent vectors outside
the stated finite hyperplane union, not only primitive vectors.

The circuit Morse calculation is prior work of Elkies, reproduced with credit
in Goodall–Jouve–Sereni, Lemma 4.6. Zannier already introduced the pullback
condition, its isogeny characterization, and the Galois-closure/power-pullback
strategy. Fuchs–Mantova–Zannier provide the toric Bertini theorem used here.
The Atlas contribution is the complete verification and assembly for this
Tutte scope. None of these general methods is claimed as newly invented.

## Exact finite verification

| Runner | Checked inputs |
|---|---|
| `check_central_binomial_complete.py` | 16 prime intervals; 56 ordinary small-cycle degrees; three classification exceptions; the sextic factorization; affine identities and rational constants |
| `check_catalan_complete.py` | 25 prime intervals; 60 small-group reductions; 453 local identities; 319 small irreducibility witnesses; 7,872 prime-product comparisons |
| `check_radau_complete.py` | 143 exact inequalities; 55 remaining irreducibility degrees with 152 reductions and 538 factors; 12 small-group degrees with 18 reductions and 49 factors; 23 local primes |
| `check_half_integral_complete.py` | 48 prime intervals; 16 separate square-root endpoints; 170 small local witnesses; 16 small positive-parameter irreducibility cases; 18 modular factorizations; 6,374 valuations; 1,850 identity coefficients; 37 independent Sylvester discriminants |
| `check_cube_root_complete.py` | 23 irreducible reductions; 41 prime intervals; 185 local witnesses; 13 modular group factorizations; 19,924 valuations; 495 identity coefficients; 12 independent Sylvester discriminants |
| `check_cube_root_analytic_constants.py` | Exact rational enclosures for all logarithms and numerical margins in the modulus-eighteen prime-supply argument |
| `check_tutte_parallel_identities.py` | Circuit identities in twelve sizes; the simple quadratic branch; direct rank-sum comparisons for three graphic examples; the restriction and rank-one cases |
| `check_kz_complete.py` | 7,236 small parameter-degree cases and 15,930 reductions; 992,764 exact inequality cases; both infinite-cutoff constants; 3,999,945 prime-pair/even-cycle cases, eight linear/quadratic cases and 43 exceptional Frobenius cases |

All eight runners passed in the integrated repository. The Kaneko–Zagier replay
took 218.568 seconds on the integration host. Its provenance and timings, and
the independent proof-review notes, are retained in
`literature/reviews/2026-12-09-continuation/`.

The site validation also checks mathematical rendering, internal links,
reference keys, catalogue totals, deep links, filters, and diagram layout.
The new checks are included in the existing publication and validation
workflows. The validation timeout is increased to accommodate the complete
Kaneko–Zagier replay; no mathematical range is shortened.

## Source and novelty boundaries

The precise Taylor source is Nguyen-Dang's
[Hexagon 2610.00527v3](https://hexagonmath.org/2610.00527v3), posted
26 October 2026; the PDF is dated 24 October. The Jacobi source is
[arXiv:2611.35364v1](https://arxiv.org/abs/2611.35364v1), posted
26 November 2026. Wei's current source is
[DOI 10.5281/zenodo.23115023](https://doi.org/10.5281/zenodo.23115023),
deposited 3 October 2026, with a PDF dated 1 October. Seki's irreducibility
source is [arXiv:2609.10526v1](https://arxiv.org/abs/2609.10526v1).

The preprints and the new Atlas completions remain research notes. A checked proof
status is distinct from journal publication. The literature search identified
the close predecessors and their exact scopes but does not establish a
universal historical-priority claim. No new general-method card is added for
this batch. The existing method entries retain their narrower, attributed
contributions.

The ordinary Tutte conjecture, arbitrary small degrees in the general rational
binomial family, and Sun's explicit bound on the least Catalan
irreducible-reduction prime remain outside the completed results. In
particular, the group \(S_n\) guarantees irreducible reductions at infinitely
many primes but does not prove the proposed bound \(n^2+n+5\).
