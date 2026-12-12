# Finite proofs for Hahn, Laguerre, Gegenbauer and Taylor families

The [family guides](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/proofs.html)
give the full theorems, their base fields and their proofs. This directory
reproduces the finite parts of those arguments. It also contains an executable
classification for integral dyadic-necklace levels.

## Reproduce the calculations

Run from the repository root with Python 3.12 and a C++17 compiler. The
tested versions are SymPy 1.14.0, python-flint 0.9.0 and GCC 14.2. The
compiler defaults to `g++` or `clang++`. You can set `CXX` to its path.

```sh
python -m pip install -r scripts/family_classifications/requirements.txt
python -B scripts/family_classifications/run_checks.py
python -B scripts/family_classifications/run_checks.py --diagnostics --reports
```

The first replay runs **46 targets**. These comprise 37 finite checks,
eight earlier inputs and one consistency check. The second command
includes those targets and 11 optional implementation checks. Use
`--jobs 1` to run sequentially. Assertions are essential. The driver
rejects Python optimization, clears `PYTHONOPTIMIZE` for its children
and compiles the five C++ programs with `-UNDEBUG`.

The driver checks the SHA-256 digests in [inputs.json](inputs.json) and
stages only those files in a fresh temporary directory. Every expected
C++ table is compared in full with the newly computed output. The Python
programs check the witnesses and their coverage by exact arithmetic.
`--reports` writes logs, a summary and newly generated JSON to a fresh
directory under `runs/`. These files do not enter the website or the
source tree tracked by Git. Without `--reports`, all generated files
are discarded. Run the driver to keep the working tree clean, since some
individual programs write their results next to their source.

## Supplemental checks

The following three checks run separately from the 57 targets above.

```sh
python -B scripts/check_legendre_extensions.py
python -B scripts/family_classifications/verify_gegenbauer_shifts.py
python -B scripts/check_taylor_extensions.py
```

The first checks the two short Legendre prime ranges through degrees 23 and
37, including the four exceptional square-class computations, the low-degree
polynomials and the cyclic Laguerre cubic. The second checks both shifts of
the positive half-integral Gegenbauer polynomials for indices 1 through 13,
including the low degrees 2 through 38 and the short prime intervals. The third
checks the Catalan and central-binomial witnesses, the quartic resolvent and
all 36 cyclotomic actions used to identify the cubic field of conductor 63.

## How the calculations fit the proofs

Paths below are relative to this directory, except for earlier inputs
beginning with `../`. Several independent calculations address the same
range. The counts below refer to cases checked, not to separate theorems.

### Centered and endpoint Hahn polynomials

For integral shapes $0\le r\le13$, let
$P=n+(n\bmod 2)+2r+1$. The finite range consists of all $n\ge2$
with $P<2^{20}$.

| Step | Program | Coverage |
|---|---|---|
| Prime cycles | [C++ sieve](scout/certificates/hahn_prime_bridge.cpp) | 14,679,495 of 14,679,840 pairs |
| Exceptions | [Frobenius and polynomial gcds](scout/certificates/verify_hahn_small_certificates.py) | All 345 remaining pairs, using 72 modular factorizations |
| Independent replay | [Standard-library sieve and witnesses](computations/arithmetic_hahn_stdlib_verify.py) | The same prime range, 291 further cycle arguments, then 95 witnesses for 54 pairs |
| Shape $3/2$ | [Integer polynomial identities](computations/arithmetic_hahn_half_verify.py), [Sylvester determinants](scout/certificates/verify_hahn_half_uniform_group.py) and [folded matrices](computations/structural_hahn_half_independent_check.py) | Tail sizes 4, 6, 8 and 10 |
| Gutkin input | [Pell calculation](computations/arithmetic_gutkin_alternating_checks.py), [trace verification](../selected_families/src/trace_checks.py), [bounds](../selected_families/src/gutkin.py) and [Mersenne estimates](../selected_families/src/mersenne.py) | 31 squarefree Pell parameters through index 40 and 997 trace indices |
| Endpoint shapes | [Second-fiber identity and exceptions](computations/arithmetic_endpoint_hahn_verify.py) and [Jacobi replay](computations/replay_jacobi_with_flint.py) | Two exceptional discriminants, a cubic modulo 13, the identity in $\mathbb Z[n,t]$ and the nine existing Jacobi inputs |

The two integral Hahn calculations use different witnesses for exactly
the same 54 exceptional pairs. For the half-integral calculation the
two tables have identical scaled folds. The degree-ten tail has a
discriminant numerator differing by the square $405^2$, which
[check_boundaries.py](check_boundaries.py) verifies coefficient by coefficient.
The Jacobi replay loads the existing Radau and Jacobi programs and their
original tables. It checks the accelerated finite-field operations against
the standard-library implementation before using FLINT.

### Laguerre and Gegenbauer polynomials

| Scope | Input and verification |
|---|---|
| Half-integral Laguerre, $-18\le u\le45$ | [The prime sieve](root/half_band_prime_bridge.cpp) handles 67,108,033 of 67,108,544 pairs with $5\le n<2^{20}$. [The base-group checker](scout/certificates/verify_half_band_laguerre_groups.py) covers all 511 exceptions using 486 modular factorizations and gives 12 alternating cases. |
| Power substitutions in the same band | [The radical checker](q_orthogonal/verify_half_band_radical_certificates.py) covers 5,696 pairs in degrees 5 through 93, including 113 mixed Newton polygons and 887 prime-exponent witnesses. [Norms](root/verify_half_band_norms.py), [small seeds](combinatorial/verify_laguerre_small_seed_certificates.py) and [quartic radicals](q_orthogonal/verify_quartic_radical_certificates.py) have their own checks. |
| Third- and quarter-parameter Laguerre | [The group verifier](q_orthogonal/verify_third_quarter_groups.py) regenerates `third_quarter_group_certificates.json` from the defining coefficients. The output includes 10,478 Newton-prime witnesses and 106 additional group records. [The valuation check](combinatorial/verify_laguerre_third_quarter_packets.py) covers all 488 pairs in degrees 4 through 64. |
| Positive Gegenbauer shapes | The Hahn sieve also supplies the prime range for the [thirteen shapes](scout/certificates/verify_gegenbauer_band_groups.py). Separate checks cover [the two distinguished shapes](scout/certificates/verify_gegenbauer_small_certificates.py), [the conductor-39 calculation](scout/certificates/verify_quartic_conductor39.py) and [radical relations](q_orthogonal/verify_gegenbauer_band_radical_certificates.py). |
| Negative Gegenbauer shapes | [The low-degree check](scout/certificates/verify_negative_gegenbauer_groups.py) covers 133 nonmiddle cases with 171 pair factorizations and 111 square-kernel witnesses. [The exceptional cases](scout/certificates/verify_negative_gegenbauer_exceptions.py) include the octic and sextic actions. The low-degree assertion concerns the original residuals. |

The Laguerre discriminant calculation includes the cyclic cubic at
$(\alpha,n)=(-2/3,3)$. Its scaled monic polynomial is
$X^3-21X^2+84X-28$, with discriminant $756^2$.
This case is omitted from Theorem 1.1 of
[Laishram (2014)](https://hrj.episciences.org/1317/pdf) but appears
in that paper's Lemma 2.3. The verifier computes the square cases
directly, including the split quadratic at $(1/4,2)$.

### Taylor polynomials

For $B_{s,n}(X)=\sum_{j=0}^n(s)_jX^j/j!$ the following checks separate
base groups, valuations and relations among the radicals.

- For the sixteen shapes with denominators 3, 4 and 5, the
  [small seeds](combinatorial/verify_taylor_small_seed_certificates.py),
  [base groups](scout/certificates/verify_binomial_taylor_groups.py),
  [norms](combinatorial/verify_taylor_norm_heights.py) and
  [radical checks](q_orthogonal/verify_binomial_taylor_radical_certificates.py)
  cover the indicated finite ranges through degree 64.
  [Taylor prime chains](root/verify_taylor_prime_chains.py) certify
  951 intervals across $65\le n<10^{12}$, with 5,251 recursively
  verified primes. [The consistency check](check_boundaries.py) also
  verifies the 16 residue classes and rational bounds for the logarithms
  in the analytic argument.
- The [reflected](scout/certificates/verify_reflected_taylor_packet_bridge.py)
  and [three fixed half-integral](scout/certificates/verify_three_fixed_half_taylor_packet_bridge.py)
  programs independently recompute the C++ tables below $2^{20}$.
  The [small seeds](combinatorial/verify_half_taylor_small_seed_certificates.py)
  and [six prime obstructions](q_orthogonal/verify_three_fixed_half_taylor_radical_certificates.py)
  have separate checks. The [earlier verification](../check_half_integral_complete.py)
  covers the underlying half-integral theorem.
- The [moving diagonal](scout/certificates/verify_moving_diagonal_all_packets.py)
  checks 1,048,574 indices, including the full central-binomial gcds,
  the congruence modulo four and the exceptional square witness.
  [The combined sieve](scout/certificates/moving_diagonal_all_packets_bridge.cpp)
  includes the folded calculation. This avoids a redundant sixth binary.
  Further checks handle [the first four indices](combinatorial/verify_moving_diagonal_small_indices.py),
  [the odd-prime exception](q_orthogonal/verify_moving_diagonal_m5_p3.py)
  and [the earlier base proof](../check_central_binomial_complete.py).

The native-parameter proofs also use the existing
[Pasternack prime calculation](../research_pasternack_fifth.py)
and [four fixed $q$-Bateman discriminant identities](../family_groups/q/computations/sparse_q_bateman_wreath_audit.py).
Their supplementary bounded examples do not establish the uniform conclusions.

## Exact dyadic-necklace calculation

For $c\in\mathbb Z$ and $d\ge1$,
[arithmetic_quadratic_radical.py](computations/arithmetic_quadratic_radical.py)
determines the arithmetic group of $X^{2d}-X^d-c$. For example,

```sh
python -B scripts/family_classifications/computations/arithmetic_quadratic_radical.py -7 6
python -B scripts/family_classifications/computations/arithmetic_quadratic_radical.py -16 2 --elements
```

The first example has a single orbit of size $12$ and group order $72$.
The second has two orbits of size $2$ and group order $2$. Indeed,
$X^4-X^2+16=(X^2+3X+4)(X^2-3X+4)$, and both factors have
discriminant $-7$.

The function `classify(c, d, include_elements=False)` uses the quadratic
trace and norm search, root tests of degree at most six, then a lattice
basis and exact lift congruences. For $c\ne0,-1$, `--elements`
enumerates the action on labels $id+j$, where $i=0,1$ and
$0\le j<d$. For the two cyclotomic cases the program returns
the unit group, its order and factor degrees directly. At zero the
multiplicity of the zero root is a separate field. Large exponents or
levels may be expensive because the method explicitly enumerates relations
and lifts.

The optional diagnostics compare 51 small cases against independent
factor degrees and 38 irreducible cases against group orders and element
order distributions. They also cover 12 extended cases. A second
implementation uses factorization in the quadratic field. The driver
checks agreement on 60 levels and exponents, then checks 18 positive-level
cases up to explicit permutation conjugacy. Both comparisons start only
after the entire second calculation finishes. An incomplete intermediate
file cannot pass as the full input.

## Source correspondence and limits

Both 12 December 2026 archive manifests were checked in full, covering
133 and 219 files respectively. In [inputs.json](inputs.json), `packet`
identifies the archive and `source` gives the original path where it differs
from the path under this directory. `sourceSha256` records the original
digest when it differs from the repository digest. Earlier Jacobi JSON
matches the original mathematical data, and earlier Python programs
match apart from trailing whitespace. The Jacobi driver uses the existing
repository layout. The two dyadic programs use direct primitive-element
coordinates and the positive-level check enforces complete input coverage.
The runner, consistency check and cross-comparison are local additions.

The finite verifiers test exactly the cited bounded inputs. The published
irreducibility theorems, analytic estimates, group arguments and
infinite-range deductions require the mathematical proofs in the family
guides. In particular, a numerical example or a matching order alone
does not certify an unbounded permutation-group classification.
