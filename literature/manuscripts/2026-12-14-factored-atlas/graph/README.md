# Singular Meixner: complete joint groups

## Deliverable

`meixner_singular_joint_groups.pdf` is a 13-page self-contained chapter.
The main new deduction occupies Sections 1–6. The appendices reproduce,
with attribution, the retained positive-shape seed and nonexceptional-shift
proof from the preceding Atlas report. No historical priority is claimed.

The exact scope is

\[
Q_{n,-j}(X^d+B,p(t)),\quad n\ge j+1,\ j\ge0,\quad
B\in\{0,\ldots,j\},\quad d,b\ge1,\quad D\in\mathbb Q^\times,
\]

with either `p(t)=D t^b` or `p(t)=D t^b/(D t^b-1)`.
This is an infinite complete singular-shape stratum within the still broader
`meixner-fixed-shape-coordinate-powers` catalogue record. Its scope must not
be promoted to all fixed complex shapes.

Write `s=n-j-1`, `M=max(B,j-B)`, `N=d` for `B=0`, and `N=2d` for `B>0`.
Outside the trivial `j=s=0` boundary, the full constant field is
`Q(zeta_N, p^(1/d): p prime <=M)`. Its degree and every automorphism are
given by explicit conductor conditions, with no unevaluated class rank.
The full order is `d^(s+pi(M)) s! phi(N)/2^r`; the rank table is in Theorem 1.1.
The permutation formula in Theorem 2.1 describes all fixed grid roots,
including their irreducible rational factor orbits, and the independent
moving wreath action, with their one common cyclotomic action.

## Proof dependencies

1. The singular Meixner factor identity is proved coefficientwise here.
2. Positive real radicals in abelian number fields have degree at most two;
   a short proof reduces every cyclotomic Kummer relation to a quadratic one.
3. The classical quadratic conductor theorem and its Kronecker action are
   proved via the standard Gauss-sum and CRT character calculation.
4. The retained positive-shape Meixner proof is reproduced in the appendix.
   Its small-degree algebraic certificates are included and rerun.
5. Regularity over the exact moving constants proves the joint fiber product.

The optional Section 6 gives arbitrary affine nonexceptional shifts over
any characteristic-zero coefficient field `k ⊂ C`, with an explicitly
specified finite radical constant field. The closed integer-grid theorem is
the fully evaluated arithmetic result.

## Exact verification

Run:

```bash
python verify_meixner_singular_joint.py
python verify_nonexceptional_small_degrees.py
tectonic meixner_singular_joint_groups.tex --keep-logs
```

Dependencies: Python 3, SymPy, python-flint; Tectonic or a suitable LaTeX engine.
The checks already passed:

- 91 polynomial singular-factor identities, all degrees through 13.
- 10,240 conductor-rank comparisons with independently enumerated squareclasses.
- 1,292 exact quadratic Gauss-sum and cyclotomic-character identities.
- 784 predicted fixed-root orbit lists matched exact factorization over Q.
- The retained n=2,3,4 remainder/resultant identities were reconstructed
  exactly, with every removed normalization factor proved nonzero for shape>0.

These are finite diagnostics; the infinite conclusions follow from the proofs.
The PDF compiles without unresolved references or overfull boxes. Main theorem,
group actions, example table, and appendix/reference pages were visually reviewed.

## Primary references

- NIST DLMF §18.20: https://dlmf.nist.gov/18.20
- J.S. Milne, *Fields and Galois Theory*, v5.10 (2022), Theorem 5.30:
  https://www.jmilne.org/math/CourseNotes/FT.pdf
- P. Moree, *On the distribution of the order and index of g(mod p) over residue
  classes III*, J. Number Theory 120 (2006), 132–160, Lemmas 1 and 2:
  https://arxiv.org/abs/math/0405527
- Prior Atlas positive-shape proof at repository commit
  `684a27f6a021f1de66c8d5445e5537216de23592`:
  `literature/manuscripts/2026-12-13-rounds34/round3/proofs/meixner_all_positive_shapes.tex`.

