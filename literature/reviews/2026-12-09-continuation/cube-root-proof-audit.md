# Cube-root Taylor sequence: complete proof audit

## Statement and scope

For every integer \(n\ge1\), the Taylor section

\[
B_{-1/3,n}(x)=\sum_{j=0}^n(-1/3)_j x^j/j!
\]

is irreducible over \(\mathbb Q\) with natural Galois group \(S_n\). No arbitrary-number-field extension or all-parameter binomial assertion is made.

Katz–Rivin’s `kGalois_9ter.pdf`, §2, printed p. 3, lists the experiment for \((1-9x)^{1/3}\); the beginning of §2, p. 2, states that its default experimental range is through degree 2000. This is exactly the rational rescaling \(B_{-1/3,n}(9x)\). The primary PDF was opened independently. The chapter gives credit to this experimental precedent and to Wei’s and Nguyen-Dang’s eventual classifications. It makes no historical-first or new general-method claim.

## Uniform irreducibility

Two successive applications of Nagura at the integers \(n\) and then the first prime give \(n<p_1<p_2<36n/25\), for every \(n\ge25\). A denominator \(3j-1\) can contain one unique prime multiple: \(p\) if \(p\equiv2\pmod3\), or \(2p\) if \(p\equiv1\pmod3\). The resulting indices lie strictly below or above \(n/2\), respectively. Same-residue indices yield disjoint proper-factor degree sets; mixed-residue indices have sum greater than \(n\), so their degree sets are disjoint as well. The corresponding Newton edges are primitive. Every smaller degree is included in the exact irreducibility certificate.

## Group argument

For \(n\ge10^9\), primes in \((9n/8,21n/16]\), congruent to one modulo 18, yield indices \(j=(2p+1)/3\) coprime to six and strictly between \(n/2\) and \(n-\sqrt n\). Ramaré–Rumely’s actual modulus-18 value is \(\varepsilon=0.003228\), Table 1, p. 419. Using a common endpoint across the \(10^{10}\) transition gives a supply exceeding \(0.0294n/\log n\). Reduced CRT classes and interval Brun–Titchmarsh bound the two divisor obstructions by \(0.022307n/\log n\). The strict surplus proves the necessary block-divisor condition. The hypergeometric agent independently checked this analytic proof and supplied a rational checker for all numerical inequalities:

- `research-2026-12-09/hypergeometric/cube-root-analytic-prime-supply.md`
- `research-2026-12-09/hypergeometric/check_cube_root_analytic_constants.py`

Müller’s primitive two-cycle classification then gives alternating containment, including exclusion of its product-action cases. Forty-one consecutive finite rows cover every degree from 200 through 1,119,999,618 and overlap the analytic range. All their primes strictly exceed the upper degree endpoint, so there is no endpoint defect like the one repaired in the square-root proof.

Every degree 5–199 has either an exact coprime local-cycle witness or one of thirteen certified modular factorizations. The exceptional degree-six group is \(S_6\), through a 5-cycle and a transposition; no exceptional primitive action remains. Every even discriminant has nonsquare class \([(-1)^{n/2+1}(3n-1)]\), and every odd degree has an odd inertia or modular permutation. This determines \(S_n\) in every degree.

## Exact finite verification

`check_cube_root_complete.py` uses only the Python standard library, with no network or external-data dependency. It independently reconstructs all polynomial coefficients. Its successful output records:

- 23 small-degree irreducible reductions;
- 41 prime-interval rows;
- 185 ordinary local group witnesses;
- 13 modular group factorizations, checked by exact products and Rabin irreducibility;
- 19,924 coefficient valuation checks;
- 495 affine-identity coefficients;
- 12 independently computed Sylvester discriminants.

The chapter has seven stable heading anchors and 140 mathematical expressions passing strict KaTeX. The JSON manifest validates and matches every heading anchor. No shared repository files were edited during this research task.
