# Source comparison: Daubechies complete odd-degree classes

Research date: 13 December 2026. Atlas comparison baseline: upstream
commit `3dbfaf2` in the assigned round-three checkout.

## Exact additional conclusion

For odd `n>=3`, the degree-`n` polynomial
`P_(n+1)(X)=sum_(j=0)^n binom(n+j,j)X^j` has group `S_n` over `Q`
if `omega(n)<=2`, `rad(n)<=1200`, or
`least_prime_factor(n)>=12*omega(n)+1`.

The first alternative includes every odd prime-power degree and every
product of arbitrary powers of two arbitrary odd primes. The second and
third alternatives also include degrees with more distinct prime divisors.
The proof supplies all members of each stated scope; no prime-existence
test or irreducibility assumption is left unevaluated.

## What was already present

The [baseline Daubechies note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/daubechies-polynomial-arithmetic.html)
already contains:

- all-index irreducibility via the published truncated-binomial theorem;
- the exact discriminant and Pell square criterion;
- the published finite group range of Klappenecker;
- a supplied proof in every prime degree;
- a sufficient prime-witness criterion, requiring a prime `r` with
  `n+4<=r<=2n-2` and `gcd(n,r-1)=1`;
- an overall partial group status, retained here.

The new proof does not reclassify irreducibility or merely rerun the
sufficient test on examples. It proves uniform existence of the required
primes throughout the three infinite classes and closes the exact finite
regions left by those analytic arguments. Its additional intersection-
class count is what permits both prime divisors of `p^a q^b` to vary without
restriction.

## Primary theorem inputs inspected

| Source | Exact inspected input | Role |
|---|---|---|
| [Khanduja–Khassa–Laishram, JNT 131 (2011), 300–308](https://arxiv.org/pdf/1306.0758) | Theorem 1.1; equation (1) | Irreducibility at upper index `2n+1` and degree `n`; shifted coefficient identity. |
| [Jones, Bull. Austral. Math. Soc. 89 (2014), 159–165](https://arxiv.org/pdf/1209.5169) | Corollary 1.3 | A primitive group with a cycle fixing at least three points contains `A_n`; the isolated local cycle need not have prime length. |
| [Bennett–Martin–O'Bryant–Rechnitzer, Illinois J. Math. 62 (2018), 427–532](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf) | Corollary 1.6, printed page 433 | For modulus at most 1200 and `x>=50Q^2`, the displayed explicit upper and lower bounds on `pi(x;Q,a)`. |
| [Rosser–Schoenfeld, Illinois J. Math. 6 (1962), 64–94](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf) | Corollary 3, equation (3.8), printed page 69 | `pi(2x)-pi(x)>3x/(5log x)`; our proof uses only the conservative subrange `x>=20`. |
| [Montgomery–Vaughan, Mathematika 20 (1973), 119–134](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf) | Theorem 2, equation (1.10), printed page 121 | Interval Brun–Titchmarsh: fewer than `2y/[phi(k)log(y/k)]` primes in a reduced class modulo `k` in `(x,x+y]`, when `y>k`. |
| [Dilcher–Ulas, Periodica Math. Hung. 84 (2022), 89–118](https://link.springer.com/article/10.1007/s10998-020-00376-5) | Proposition 2.3; Conjecture 9.1 | Identifies `Q_n(-X)=P_(n+1)(X)` and records the broader all-index `A_n/S_n` conjecture. |

The analytic statements were read in full text; the Rosser–Schoenfeld and
Montgomery–Vaughan formulas were also checked on the original page images
because PDF extraction obscures their fractions. All estimates used here
are unconditional. Jones's group theorem uses the classification of finite
simple groups.

Stable DOIs are, respectively,
`10.1016/j.jnt.2010.08.004`, `10.1017/S000497271300049X`,
`10.1215/ijm/1552442669`, `10.1215/ijm/1255631807`,
`10.1112/S0025579300004708`, and `10.1007/s10998-020-00376-5`.

## Adjacent results and search limits

Filaseta–Moy's 2018 truncated-binomial group theorem concerns fixed degree
and sufficiently large upper index; that asymptotic regime does not itself
supply an explicit all-degree result on the diagonal `(2n+1,n)`.
Laishram–Yadav's 2024 published abstract describes a broader irreducibility
range and conditional explicit bounds in the fixed-degree group problem;
it was not used as a group input here.

The user's separate central-binomial and Catalan Taylor families have
different coefficients. Their all-index results are not Daubechies group
theorems and have not been repackaged here.

The source comparison establishes the difference from the specified Atlas
baseline. It does not certify exhaustive bibliographic absence or claim
historical priority. The unrestricted odd-degree and even-degree Galois
questions remain outside the new catalogue scope.

## Exact finite verification

The smooth-support bridge has 6453 degrees, 6449 prime witnesses, and four
exceptions with seven complete squarefree factorization certificates.
The two-prime bridge has 3143 degrees on 560 supports and a witness for
every one. Both parameter sets are reconstructed independently of their
certificate files. Prime checks use exact trial division; finite-field
factors use Rabin's irreducibility criterion. The finite arithmetic is
integer or rational throughout. Both verifiers passed and both complete
proofs were independently reviewed by the parent reviewer without a
substantive gap.

## Every input power of the completed seeds

The final power theorem has no restriction on d. It is not a restatement of a test requiring an unknown radical relation: all odd-prime relations are excluded, and the only possible binary relation is explicitly evaluated by the norm and three fundamental discriminants. The one-class prime lemma proves a suitable q exists for every odd n and every odd p; its entire small range is certified for 1,224 degrees. Local normalized valuations, rational-norm binomial irreducibility, central cyclotomic descent and a D4 quotient obstruction then determine every prime-power tower. The arithmetic extension is stated as an exact parity subgroup; splitting is not assumed, and n=3,d=M=4 gives an explicit nonsplit example.

Additional primary inputs are [Milne, Fields and Galois Theory, Theorem 5.30](https://www.jmilne.org/math/CourseNotes/FT.pdf), for Kummer theory, and [Conrad, Quadratic characters associated to quadratic fields, Theorems 3.3–3.4](https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf), for the Kronecker character and minimal cyclotomic modulus. The same three unconditional prime estimates listed above prove the new prime lemma. Their ranges are checked explicitly in the proof.

Bibliographic audit: arXiv:1306.0758 explicitly links DOI 10.1016/j.jnt.2010.08.004 and gives the title *Some irreducibility results for truncated binomial expansions*. The Dilcher–Ulas publication is titled *Arithmetic properties of polynomial solutions of the Diophantine equation P(x)x^(n+1)+Q(x)(x+1)^(n+1)=1*. The proof gives full attribution, without a claim of historical priority for the new deductions.
