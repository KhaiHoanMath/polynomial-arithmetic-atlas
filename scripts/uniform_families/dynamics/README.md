# Exact Misiurewicz examples

Run from the repository root with Python 3 and `python-flint` available:

```sh
python scripts/uniform_families/dynamics/check_portraits.py
```

The program writes `portrait_certificates.json` beside itself. This is an independent reconstruction of the four finite quadratic examples and one reduced sextic in the supplied manuscript, rather than a replay of a manuscript-provided program. The original source and its SHA-256 provenance are preserved in `literature/manuscripts/2026-12-11-uniform-families/dynamical-portraits.tex` and the adjacent provenance JSON.

## Exact calculations

The critical orbit is rebuilt in the integer polynomial ring from `a_0=0` and `a_(j+1)=a_j^p+c`. The full rational portrait polynomial is formed with the Möbius formula and geometric sums over the root-of-unity branches. Every integer polynomial division is checked to have zero remainder. No floating-point approximations are used.

For each displayed reduction, FLINT proposes a factorization. The checker then verifies the exact product, squarefreeness, multiplicity one, and the degree list. Each proposed monic factor `g` of degree `d` over `F_p` is certified by the exact Frobenius criterion:

- `X^(p^d) = X (mod g)`;
- `gcd(g, X^(p^(d/ell))-X) = 1` for every prime divisor `ell` of `d`.

These conditions prove finite-field irreducibility; they do not merely record the factorization routine's answer. The verification uses FLINT polynomial arithmetic, so it is an independent criterion applied to the proposed factors, not a separately implemented arithmetic library.

| Portrait `(m,n)` | Degree | First prime and factor degrees | Second prime and factor degrees |
| --- | ---: | --- | --- |
| `(6,3)` | 96 | 13: `6,7,10,73` | 3: `16,18,62` |
| `(6,4)` | 192 | 13: `4,6,23,24,26,109` | 11: `7,85,100` |
| `(6,5)` | 465 | 7: `5,6,8,16,18,65,347` | 5: `11,25,53,68,141,167` |
| `(7,3)` | 189 | 3: `24,53,112` | 41: `1,188` |

## Published local input and the rational irreducibility deduction

The factor-degree restriction comes from Goksel, *A note on Misiurewicz polynomials*, Journal de Théorie des Nombres de Bordeaux **32** (2020), 373–385, Theorem 1.4 and its proof. For the quadratic portrait, every local factor over `Q_2` above a residue factor of the critical-period polynomial of degree `d_i` has degree `E*d_i`, where `E=2^(m-1)-1_(n|(m-1))`. Thus the degree of a rational factor is a sum of these local degrees. The checker reconstructs and certifies the residue factors and intersects the possible degree sums at 2 with the possible sums in the first odd-prime reduction.

For period three the local polynomial is already irreducible. For `(6,4)`, the only possible degree of a smallest rational factor is 64, excluded by the first reduction. For `(6,5)`, it is 155, likewise excluded. Therefore all four rational polynomials are irreducible using this published local theorem and the finite reductions, independently of the manuscript's new all-period theorem.

Dedekind's factorization theorem supplies the corresponding cycle types. In degrees 96, 192, and 465, powers of the first permutations give prime cycles of lengths 73, 109, and 347. Each exceeds half the degree, which makes a transitive action primitive. Jordan's prime-cycle theorem then gives the alternating group, and the second reduction gives an odd permutation. In degree 189, the 188-cycle gives double transitivity; the 53-cycle from the first reduction gives the alternating group by Jordan, and the 188-cycle is odd. The four groups are consequently `S_96`, `S_192`, `S_465`, and `S_189`. This group-theoretic deduction is explained in the proof note; the program certifies its arithmetic input rather than executing a general Galois-group algorithm.

## Reduced sextic and limits of the check

The program also proves the exact identity `F_(3,2,2)(c)=H(c^2)`, where

```text
H(t)=t^6+3t^5+3t^4+2t^3+3t^2+1,
Disc(H)=-3^6*43.
```

The sextic's group `S_3 wr C_2` is justified in the accompanying mathematical note, using its two conjugate cubics over `Q(zeta_3)`, published irreducibility input, and their distinct discriminant quadratic fields. The script checks the polynomial identity and discriminant only.

None of these finite examples proves the uniform claim for every prime degree, every preperiod at least six, and every period. That statement rests on the manuscript's complete-section, local-disk, lattice, and zero-divisor proof and retains its explicit unpublished-manuscript status in the Atlas. Likewise, the program does not prove a full global symmetric-group statement for the uniform family: the manuscript's general quadratic Galois criteria have additional hypotheses, and odd prime degrees have invariant scaling and cyclotomic branch blocks.
