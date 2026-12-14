# Independent review of the dyadic Daubechies theorem

Reviewed file: `research/arithmetic_groups/daubechies_dyadic.md`.
Review date: 14 December 2026.

## Conclusion

I found no substantive mathematical gap in the stated theorem or its proof. The proof establishes, for every `n=2^a`, `a>=0`, the symmetric group for `D_n` and the full signed symmetric group for its reciprocal filter. It does not settle every degree, and the proposed catalogue treatment correctly retains the encompassing Partial record.

This conclusion follows from an independent reading of the local arguments and the primary theorem statements. It does not claim to independently reprove the classification of finite simple groups used by Jones, or the published irreducibility theorem of Khanduja–Khassa–Laishram.

## Primary sources checked directly

1. Khanduja–Khassa–Laishram, *Some irreducibility results for truncated binomial expansions*, arXiv:1306.0758v1, Theorem 1.1 on PDF p. 2. Its exact hypothesis is `2k<=N<(k+1)^3`, with positive integers `k,N`. Taking `k=n`, `N=2n+1` is valid for every positive `n`. The exceptions in Theorem 1.2 concern the larger class of modified coefficients and do not apply to Theorem 1.1. URL: https://arxiv.org/pdf/1306.0758 . Web reference `turn104585982view1`.
2. Jones, *Primitive permutation groups containing a cycle*, arXiv:1209.5169v1, Theorem 1.2(2), PDF pp. 1–2. For a primitive group not containing `A_n` and containing an `(n-1)`-cycle, the list is precisely `AGL_d(q)<=G<=AΓL_d(q)`, or `G=PSL_2(p),PGL_2(p)` of degree `p+1` with prime `p>=5`, or `M_11,M_12,M_24` in degrees `12,12,24`. The draft's list is accurate. The theorem's reliance on the classification of finite simple groups is explicitly stated by Jones and correctly disclosed in the draft. URL: https://arxiv.org/pdf/1209.5169 . Web reference `turn104585982view0`.
3. Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy 28 (1952), Theorem on printed p. 180. The `x<p<6x/5` conclusion for `x>=25` suffices at `x=n+2` for `n>=32`. URL: https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf . Web reference `turn104585982view2`.

## Detailed checks

### Fractional-linear transformation and discriminant

The transformation `D_n(X)=(1-X)^n T_n(X/(1-X))` has full degree and does not lose a root: `T_n(-1)=(-1)^n binom(2n,n)` and `D_n(1)=binom(2n+1,n)` are nonzero. It therefore transfers both irreducibility and the root permutation action.

The differential identity and signed discriminant formula are correct. In particular, `D_2=1+3X+6X^2` has discriminant `-15`, and for dyadic `n>=4` the square class is `(n+1)(2n+1)`. These two factors are coprime. The only dyadic `n>=4` with `n+1` square is `n=8`; then `2n+1=17` is nonsquare. Thus the odd-permutation conclusion is valid in every required degree.

### The place above 2

The reduction `F_n(Y)=Y(Y+1)^(n-1) (mod 2)` and valuation `v_2(F_n(1))=1` yield the Newton polygon with the asserted two sides. Its degree `n-1` local factor is irreducible and totally ramified: the root valuation has denominator `n-1`, which forces its degree to be at least `n-1`, and the side contains only that many roots. The remaining factor is linear.

Because `n-1` is odd, this root extension and its normal closure lie in the tame closure. Tame inertia is cyclic. It is transitive on the `n-1` roots because the original local field extension is totally ramified; it fixes the linear root. Moreover the inertia action on all roots is faithful, since they generate the local splitting field. A faithful transitive cyclic permutation action on `n-1` points has order `n-1`. This verifies both the global `(n-1)`-cycle and the exact ramification index needed later.

At `n=2`, this assertion means two Q_2-roots and inertia order one. The subsequent parity argument still works. No separate unproved local claim is hidden at this boundary.

### Affine and projective alternatives

For a dyadic degree `q^d=2^a`, the field characteristic is two. Both an F_q-linear transformation and a field automorphism of F_q are F_2-linear, so every affine semilinear transformation is affine over F_2. For `a>=3`, translations have `2^(a-1)` transpositions, and elementary transvections have `2^(a-2)` transpositions. These generators are even. Hence the entire affine candidate lies in `A_n`, contradicting the discriminant.

The translated coefficient formula at an odd prime `q` is correct. Since `n+1<q<2n+1<2q`, the numerator factorial has valuation one. The three denominator factorials are units, and the remaining denominator `2n+1-i` equals `q` only at `i=2n+1-q`. Thus the Newton polygon has the asserted two slopes, with lengths `r` and `ell=n-r`.

Both lengths are smaller than the residue characteristic `q`; the two corresponding irreducible root extensions are totally ramified and tame. Their normal closures and compositum are tame. A generator of the cyclic inertia group projects to a generator on each root orbit, and hence has **simultaneously** one `r`-cycle and one `ell`-cycle. Coprimality of `r` and `ell` is not needed. This point is essential and the draft's claim is valid.

The selected prime gives `r>ell>0`. In degree 8 the prime 11 gives `(6)(2)`. In degree 16 the prime 19 gives `(14)(2)`. For all larger dyadic degrees, the quoted prime interval gives strict inequality `q<(3n+2)/2`, which is exactly `r>ell`.

Every fixed-point-free nonidentity element of `PGL_2(p)` is nonsplit semisimple. Every nonidentity power short of its order retains the same pair of nonrational eigenlines, so it has no rational fixed point. Consequently all its cycles have the same length. The unequal two-cycle element excludes `PGL_2(p)` and its subgroup `PSL_2(p)`. No larger semilinear projective group is missing: the specific one-fixed-point case in Jones has prime `p`, not a general prime power.

The base case `n=4` is correct: transitivity and a 3-cycle force a subgroup order divisible by 12, leaving only `A_4` and `S_4`, and the discriminant selects `S_4`. Degrees 1 and 2 are immediate.

### Filter square classes

The quadratic above a reciprocal root `y_i` has discriminant `16(1-y_i)/y_i^2`, so adjoining `sqrt(1-y_i)` is the exact quadratic lift. Conversely `y_i=4/(2-Z-Z^(-1))` is recovered from any associated filter root, so the filter splitting field contains the base splitting field.

At the chosen place above 2, the one root reducing to zero gives valuation zero for `1-y_j`, and all other roots give fractional valuation `1/(n-1)`. Multiplying by the exact ramification index `n-1` gives the asserted vector with one zero and all other entries one.

A multiplicative square relation therefore satisfies `sum_{i!=j}b_i=0` over F_2. Transitivity transports the distinguished index through all `j`, yielding the matrix `J-I`. This matrix is invertible over F_2 when `n` is even: the equations force all entries equal and their common value equal to `n` times itself, hence zero. Thus all `n` square classes are independent. This directly excludes both an even-sign kernel and every other proper Kummer subgroup.

The full kernel `C_2^n`, quotient `S_n`, and the natural embedding into the wreath product imply equality by order. No splitting of the exact sequence needs to be assumed. Its transitivity proves filter irreducibility.

## Minor exposition suggestions

These are clarity improvements, not repairs to a mathematical gap.

* After the two-side Newton polygon at `q`, add one sentence explaining that a generator of the cyclic tame inertia of the compositum projects to generators on both local root orbits; hence unequal two cycles occur simultaneously even when the lengths have a common divisor.
* When defining the filter splitting field, explicitly state the inverse formula `y=4/(2-Z-Z^(-1))`; this makes the inclusion of the base splitting field immediate.
* The local normal-closure ramification justification already appears in Section 4. Cross-reference it in Section 2 if readers might wonder why a tame normal closure cannot have larger ramification index here.

## Independent exact diagnostics

I separately verified the differential identity and translated coefficient formula at `n=1,2,4,8,16,32,64`; and the discriminant formula at `n=1,2,4,8,16`. These are supporting diagnostics. The argument above establishes the infinite range and does not infer it from those calculations.
