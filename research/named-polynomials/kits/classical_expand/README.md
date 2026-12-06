# Named classical, knot-theoretic and dynamical polynomials

The two entry files contain 19 classical and 10 additional named-family entries. Each distinguishes its base field, index range, published results and derivations.

## Replay

Use Python 3.10 or later with python-flint 0.9.0, with ordinary Python assertions enabled. Run the commands in this directory. The polynomial-factorization verifiers and numerical regression scripts use python-flint. The discriminant and coverage checks use the Python standard library.

```sh
python -m pip install 'python-flint==0.9.0'
python check_coverage.py
python check_classical_examples.py
python check_binomials.py
python verify_mirimanoff_discriminant.py 39999 --cyclotomic
python verify_mirimanoff_unreduced.py verify mirimanoff_unreduced_certificates.json --bound 3000
python verify_mirimanoff.py verify mirimanoff_certificates.json --all-bound 1200 --prime-bound 2000
python verify_mirimanoff_large.py verify mirimanoff_large_certificates.json
python verify_jones.py verify jones_certificates.json --total-bound 112
python verify_ramanujan.py verify ramanujan_certificates.json --bound 400 --full-wreath
```

| Polynomial | Coverage |
|---|---|
| Reduced Cauchy–Mirimanoff and even Fermat relatives | The two disjoint tables verify the full $S_3 \wr S_m$ at **3,419 distinct indices**, including every integer $6\le n\le 3001$ except the constant case 7, every prime $11\le p<5737$, and every prime $10,000<p<10601$. Some additional prime indices have certificates. The JSON files give the exact set. Nanninga's thesis proves irreducibility for all primes below 10,000. |
| Original Cauchy–Mirimanoff numerators | Through index 3,000, all 1,995 cases having removed cubic roots yield the extra direct factor $C_2$. The remaining 999 positive-degree residuals in the interval already have the same splitting field as the original. |
| Reduced Cauchy–Mirimanoff discriminant | An independent proof over $\mathbf Q(\zeta_{12})$ gives an odd permutation for **every** even index $n\ge6$ and odd index $n\ge9$. In the odd-index argument the finite verification ends at $n=39,999$ and a regulator estimate applies from $n=40,001$ onward. |
| Jones polynomials of torus knots | All are irreducible. Full groups are determined for all **1,807** coprime pairs $2\le a<b$ with $a+b\le112$. The proof determines the entire three-strand case, proves $S_b$ for every two-strand torus knot $T(2,b)$ and proves infinitely many full symmetric groups for each fixed winding. |
| Ramanujan polynomials | At all **400** indices $1\le k\le 400$, the residual is irreducible with group $(C_2^2)\wr S_m$. Independent quadratic generators $\sqrt{-1}$ and $\sqrt{-3}$ must be included when $2\mid k$ and $3\mid k$, respectively. In that range the full polynomial is irreducible exactly when $\gcd(k,6)=1$. |
| Pure binomials over the rationals | A uniform formula covers every $X^n-a$, $n\ge2$, $a\in\mathbf Q^\times$. A separate regression compares Galois orbits with rational irreducible-factor degrees for 1,610 signed integral or rational examples. |

## Proofs and witness tables

| File | Contents |
|---|---|
| `atlas4_classics.json` | 19 named-family records with statuses and sources |
| `atlas4_topology.json` | 10 records on knot invariants, dynamical polynomials, finite-field Conway polynomials, and Pisot and Salem minimal polynomials |
| `classical_proofs.md` | Fibonacci, Lucas and Jacobsthal factorizations and fields, simplest fields, Lehmer's Salem polynomial, Mignotte, Ramanujan and all-rational binomials |
| `mignotte_uniform_proof.md` | Odd coprime degrees, every positive integral parameter in odd prime degree, and even degrees $n=2m$ with $\gcd(a,m)=1$ |
| `multinacci_uniform_proof.md` | An all-degree multinacci proof with the separate 2026 preprint attribution |
| `topology_and_dynamics_proofs.md` | Alexander, Conway and Jones groups, torus and twist knots, and power-map and Chebyshev dynatomic classifications |
| `mirimanoff_proof.md` | Anharmonic quotient, two modular Galois criteria, a discriminant proof valid at every positive-degree index |
| `ramanujan_proof.md` | Trace quotient, quadratic signs on each block, and exact splitting fields including cyclotomic roots |
| `mirimanoff_certificates.json`, `mirimanoff_large_certificates.json`, `jones_certificates.json`, `ramanujan_certificates.json` | Finite witnesses |
| `verify_mirimanoff.py`, `verify_mirimanoff_large.py`, `verify_jones.py`, `verify_ramanujan.py` | Exact finite-field computations and optional witness searches |
| `verify_mirimanoff_unreduced.py`, `mirimanoff_unreduced_certificates.json` | Verify whether restoring cubic roots of unity enlarges the splitting field |
| `verify_mirimanoff_discriminant.py` | Quadratic residue witnesses for the finite portion of the universal sign theorem |
| `check_coverage.py`, `coverage.json` | Coverage and distinct-record checks for all four finite witness tables |
| `check_classical_examples.py`, `check_binomials.py` | Independent small examples and identity checks |
