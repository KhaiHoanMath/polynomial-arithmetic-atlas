# Graph and discriminant verification

These are exact algebra checks supplementing the accompanying proofs. Python 3.11+, python-flint 0.9.0 and, for the optional group computations, PARI/GP 2.17 with its Galois data package reproduce the outputs. Install the Python dependency in a virtual environment with `python -m pip install python-flint==0.9.0`. Run in this folder with Python assertions enabled (the default).

## Normalized quadratic geometric-sum pencils

For each listed $d$, the elimination treats $a,b$ as indeterminates in $H=1+aY+bY^2$. Both the exact and modular routines exclude all simultaneous complex zeros of three necessary equations for the residual discriminant to be square. The proof note explains why the modular computation, including preservation of the maximum possible degrees of the resultants, proves the assertion in characteristic zero.

```sh
python pencil_mod.py 6 8 12 14 18 20 24 30 32 38 42 44 48 54 60 62 68 72 74 80 84 90 98 > pencil_mod.out
diff -u pencil_mod.expected pencil_mod.out
python pencil_exact.py 6 8 12 14 18 20 > pencil_exact.out
diff -u pencil_exact.expected pencil_exact.out
```

The modular file reports $d$, the prime, the degree of a prospective normalized square root, the two resultant degrees and the gcd result. The independent rational/integer computation permits more than three equations, although each listed degree stops after the first three.

## Contents of coordinate double discriminants

The script computes two exact polynomial discriminants over the integers and extracts the coefficient gcd in every independent coordinate through degree six. It prints the polynomial degree, chosen index, degree of the first discriminant in that index, computed content, predicted content, term count and equality. Coefficient reversal identifies the other half of the directions. These are finite checks on the supplied general content formula.

```sh
python double_discriminant.py > double_discriminant.out
diff -u double_discriminant.expected double_discriminant.out
```

## Signed matching groups for complete bipartite graphs

The Python identities verify the cubic resolvent and square identities for $K_{4,4}$ and the cyclic-sextic identity for $K_{3,4}$. The proof notes use these identities together with group theory for the all-degree theorems. The optional PARI/GP table independently identifies the transitive permutation groups for $K_{n,n}$ and $K_{n,n+1}$ through $n=5$, after removing the forced zero factor.

```sh
python exceptional_identities.py
gp -fq rectangles.gp > rectangles.out
diff -u rectangles.expected rectangles.out
```

Different PARI versions may print equivalent transitive-group names. The first and third group data are the order and transitive group index. No numerical approximation is used.

## Proofs

The source notes below give the proof of every independent extension, including the Galois-theoretic steps connecting the quadratic-discriminant check with the full symmetric group.

- `pencils.md` reviews the three supplied manuscripts, the Tutte literature and the elimination bound.
- `complex_finiteness.md` proves function-field finiteness of the possible complex exceptions.
- `discriminant_proof.md` proves the first-discriminant theorem with prescribed pole multiplicities.
- `graph_proofs.md` covers unweighted chromatic and independence families and two types of edge-weighted graph Laplacian.
- `activity_proof.md` covers independently weighted independence and matching polynomials, bipartite adjacency and discrete Schrödinger operators.
- `matching_proof.md` and `matching_extensions.md` treat complete bipartite matching and rook polynomials.
- `matrix_proofs.md` covers generic determinant, permanent, Pfaffian, resultant, Coxeter and Ihara families.
- `zernike_integral.md` and `zernike_rational.md` are supplementary proofs for the one-parameter Jacobi and Zernike entries. The first includes an exact low-degree Pell condition and integral-specialization theorems. The second proves cofiniteness among rational parameters in degrees at least six using the genus of each quotient of the signed splitting cover.

## Independent Zernike grid verification

The PARI/GP replay reconstructs the 1,812 shifted Jacobi polynomials using the Bernstein expansion. It independently factors each over the rationals and each supplied modular witness over its finite field. To recover the weight of a pure flip it factors the whole signed polynomial and counts precisely the roots whose signed cycle length fails to divide the order on the folded roots. Its expected output consists of a single line; any PARI diagnostic indicates failure. The separate Python replay enumerates all bit vectors in the witnessed orbits of the reflection-pair action and computes their rank, verifies the generic signed pair group, and checks the four individual exceptional discriminant classes and weights.

```sh
python zernike_grid_check.py ../../root/zernike.csv > zernike_grid.out
diff -u zernike_grid.expected zernike_grid.out
python zernike_exception_audit.py zernike-exceptions.txt > zernike_exception_audit.out
diff -u zernike_exception_audit.expected zernike_exception_audit.out
```
