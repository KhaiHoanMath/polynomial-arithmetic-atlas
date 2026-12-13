---
title: "Galois groups of polynomial families III"
subtitle: "Uniform results, exact arithmetic actions, and the remaining scope"
author: "Research continuation prepared for Khai-Hoan Nguyen-Dang"
date: "13 December 2026"
lang: en
---

# Scope and standard of completion

This report continues the Galois-group investigation of the Polynomial Arithmetic Atlas. The reference snapshot is commit `28b405798c46c0d9781b30aacadc05e4d4adab0f`, read on 13 December 2026 in the Asia/Shanghai time zone. The complete catalogue contains 689 records. Exactly 76 records have a proved irreducibility or factorization status and a Galois status of Partial, Not determined, or Open. Eight of these are factorization statements or conditional criteria; the other 68 contain explicitly scoped irreducible members. Several records describe overlapping substitutions of the same underlying family.

The accompanying audit gives every one of these 76 records, its exact coefficient field, parameter range, existing conclusion, and remaining question. A status label is not an independent verification of a prior proof. The results below have been checked separately against their stated hypotheses. The coefficients three, four, and five in the Perron chapter consolidate parameter ranges already covered in separate Atlas notes; coefficient eight completes additional ranges.

Three different conclusions must be distinguished throughout this investigation.

1. A **uniform named group** gives one explicit permutation group for every parameter in its stated range.
2. An **exact arithmetic criterion** gives a proved finite list of possible groups together with an explicit integer calculation selecting the actual group for each input. For example, a cubic resultant followed by an integer square test is such a criterion. It does not prove that one branch of that test is empty in all degrees.
3. A **remaining Galois problem** still requires an unknown seed group, an unspecified branch action, or a group-theoretic containment that has not been proved.

This report never replaces the third kind of statement by a general-purpose Galois algorithm and calls the family solved. Likewise, a geometric result over a function field does not determine the groups of all its arithmetic specializations.

The uniform-matroid argument is independent of the arithmetic finite bridges. A differential identity makes both separated polynomial summands Morse. Their critical-value formulas and the Tutte hyperbola identity force their finite branch loci to be disjoint. This proves the full symmetric group in both rank and size, and isolated simple zeros then determine every radical kernel under coordinate powers.

For a cycle with one edge replaced by an odd number of parallel edges, the established all-degree multinacci theorem gives full arithmetic symmetry by specialization. A self-contained consolidation proof of that input is included. The finite Eisenstein fiber and the Newton polygon at infinity provide two geometric inertia cycles, proving geometric maximality and the exact constant field. For logarithmic Taylor sections in degree three times a prime power, a uniform prime-adic reduction gives an odd discriminant valuation; the sole exceptional prime needed by the argument, eleven, is resolved by an exact valuation formula in every exponent.

The arithmetic results in this continuation use local ramification to reduce a hypothetical imprimitive action to blocks of small size. At a ramified prime of the corresponding block field, the reduced roots satisfy a low-degree differential identity. A symmetric expression in one block therefore vanishes modulo that prime. Its nonzero integer norm bounds the block-field discriminant from above, while a number-field discriminant estimate bounds it from below. The contradiction excludes the block system in all sufficiently large degrees; exact finite-field certificates cover the entire complementary range.

The Carlitz argument uses a different feature: its index-three curve is rational. Every primitive toric projection has two coprime zero-inertia cycles. A valuation argument separates its two additional critical values, except in four explicitly identified directions. This makes the geometric and arithmetic permutation groups accessible in every degree arising from such a direction.

All finite calculations are exact. They verify the finite bridge required by the infinite proof; they are not extrapolations from numerical examples. No assertion of historical priority is made for the methods or the resulting families.

## Principal results

| Family and exact scope | Conclusion of this continuation |
|---|---|
| Tutte \(T_{U_{r,N}}\), every \(1\le r<N\), over \(k(Y)\) for every characteristic-zero field \(k\) | Geometric and arithmetic group \(S_r\) for all ranks and sizes; squarefree parameter discriminant; exact root actions after both independent coordinate powers |
| Tutte polynomials of cycles with one edge replaced by \(j\) parallel edges, every odd \(j\ge1\) and every cycle length \(n\ge3\) | Geometric and arithmetic group \(S_{n-1}\), with no parity or primality restriction on the degree; exact regularity |
| Yamamura \(F_n=1+\sum_{i=1}^n X^i/i\), every \(n=3p^e\), prime \(p\ne3\), \(e\ge1\) | Full symmetric group \(S_n\) in every exponent, with no residual discriminant test |
| \(X^n+aX+b\), every \(n\ge2\), \(|a|\in\{3,4,5,8\}\), \(b=\pm1\) | \(S_n\), except the explicitly listed cyclic cubics and dihedral quartics; coefficient eight adds a completion, while three, four, and five are independent consolidations |
| Carlitz \(C_3\), every full-rank integer monomial substitution in both variables | Complete geometric and arithmetic permutation groups, all radical kernels, and exact constant fields |
| Carlitz \(R_4\) and full \(C_4=(1+q^2T)R_4\), every full-rank integer monomial substitution | Complete geometric and arithmetic actions, exact constants, and the exact residual–companion field intersection |
| \(A_{n,p,2}\), every \(n\ge2\), \(p\in\{3,5,7,11,13,17,19\}\), every input power | Exact \(A_D/S_D\) seed test by a cubic resultant; full radical action and all cyclotomic companions by explicit quadratic characters |
| Ordinary Stern offset eleven, every positive index of the form \(2^h(2^k-11)\), every input power | A detailed instance of the preceding result; every even auxiliary index \(n=k-3\) gives the symmetric seed group, with explicit further congruence classes |
| Jones polynomials of \(T(5,b)\), every \(b\ge2\) with \((5,b)=1\) | The even-partner gap is closed. Together with the rechecked odd-partner proof, an explicit discriminant test and signed action determine every member |

The fixed-prime families in this table have unbounded degree and arbitrary positive power substitutions. The Carlitz theorems allow positive, negative, and zero entries in the exponent matrix, subject only to nonzero determinant. Clearing the least spectral monomial removes no nonzero root.

The exact square tests are part of the conclusions. They are evaluated in the integers; no previously unknown splitting field is supplied as input. For the radical formulas, testing a quadratic conductor against a given cyclotomic modulus requires factoring that modulus, but does not require factoring the potentially much larger seed discriminant. An executable classifier and a separately implemented prime-leading selector are supplied with the source bundle.

## What remains outside these theorems

The unrestricted catalogue is not completely settled by this continuation. In particular, its records with a free dominant coefficient, arbitrary winding numbers, an arbitrary prime-leading shape, or an arbitrary rational map still include parameters outside the proved theorems. The following distinctions are material.

* The uniform-matroid theorem treats every rank and size, and the thick-edge cycle theorem treats every odd thickness and every cycle length. These results do not settle the Tutte conjecture for arbitrary connected matroids or all even thicknesses.
* The logarithmic-Taylor theorem treats every degree \(3p^e\) with \(p\ne3\). The unrestricted Yamamura conjecture, including the unhandled powers of three, remains open here.
* The Perron theorem here fixes the dominant coefficient to the values stated above; it does not classify every integer coefficient of absolute value at least three.
* The Carlitz theorems complete indices three and four under all mixed monomial maps. Higher indices with arbitrary mixed monomial maps retain their separate unresolved scope.
* The prime-leading theorem fixes the shape parameter to two and the prime to the seven values listed. It does not determine all \(A_{n,p,b}\), all \(B_{n,p,b}\), or all quadratic-seed Stern residuals.
* The winding-five theorem does not classify \(J_{a,b}\) for arbitrary coprime winding numbers.
* For the Jones and prime-leading discriminant tests, a uniform assertion that every selected seed group is symmetric remains stronger than what is proved.

Other substantial open scopes in the inventory include the unrestricted Schur falling-factorial perturbations, the remaining necklace degrees, the complete Yamamura logarithmic-Taylor symmetric-group question, and several fixed-shape orthogonal-polynomial families under arbitrary rational composition. In the latter cases an arbitrary map already contributes its own monodromy; irreducibility alone does not identify the resulting wreath-product subgroup.

The separate audit preserves the precise parameter ranges and the earlier results for every one of the 76 records. No whole catalogue record is marked complete merely because a subfamily in this report has been completed.

