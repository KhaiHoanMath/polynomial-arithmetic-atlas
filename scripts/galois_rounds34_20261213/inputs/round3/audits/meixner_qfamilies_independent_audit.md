# Independent audit of shifted cyclic root blocks

Audited source: `/tmp/atlas-round3/qfamilies/cyclic_root_blocks.tex`.
Auditor: independent Meixner research agent, 13 December 2026.

## Conclusion

No mathematical gap found in the two complete block-group theorems, the
root-of-unity substitutions, or the joint zero-shift theorem at n=m*ell+1.
In particular the joint theorem's constant field and common cyclotomic
semidirect action are correct, with the coefficient-field hypotheses as stated.

## Main field intersections

Over C(z), the radical functions (zeta_ell^j*z-B)/A have distinct private
simple zeros, so their d-th roots give C_d^ell. Any cyclic common subfield
with the N-th-root parameter cover has degree dividing d, because every
cyclic quotient of C_d^ell has exponent dividing d. This supplies the
intersection bound gcd(d,N), rather than the weaker degree d^ell bound.

For the reciprocal cover, the parameter radical has pole order ell at
z=0, whereas the entire coordinate-radical field is unramified there.
The degree-e cyclic parameter subfield has local ramification index
e/gcd(e,ell); hence e divides ell. The exact common-subfield degree is
therefore gcd(d,N,ell), and the product identity realizes this bound.

The direct product normalization is invariant under a block rotation,
so that cyclic quotient splits. In the reciprocal case the additional
z^(ell/h) term changes by zeta_h^a under a block translation by a. This
is exactly the defining condition sum(v)-a=0 mod h and explains why the
reciprocal group cannot automatically be replaced by a split subgroup.

## Exact constants

For B=0, simple zeros/poles give the full geometric binomial degree ell*d.
The field k(zeta_(ell*d)) is visible in root ratios; the affine upper bound
matches that geometric degree times its constant-field degree. A possible
radical constant from A does not give an extra constant: the matching
geometric lower and arithmetic upper bounds exclude it.

For B!=0, root images A*beta_j^d+B recover zeta_ell; within-block ratios
recover zeta_d. The product identities recover eta. Applying an arithmetic
automorphism gives exactly the stated character condition (with the extra
-a in the reciprocal case). Counting all allowed vectors matches the
known geometric degree and proves both exhaustiveness and exact constants.
The normalization eta^h=-1 produces the additional conductor 2h when
needed; the odd-h redundancy of cyclotomic conductors is handled correctly.

## Joint theorem at n=m*ell+1

For U and V, the two distinct factors are binomials of degrees ell*d and d.
The first has simple-zero branch values Dt^s equal to the ell distinct
ell-th roots of -1; the second has only the value -1. Since ell>=2, choose
a branch point of the first that is not a branch point of the second.
Every nontrivial subextension of the first cyclic geometric extension
ramifies there, whereas the second extension is unramified. Their
intersection is trivial.

For K, the first reciprocal binomial has the ell distinct pole values
Dt^s=-zeta_ell^j; the residual binomial has the single pole value -q^(-1).
Again there is a private pole, and the same argument proves disjointness.
The two factors cannot coincide: their Y-degrees differ, and substitution
of the linear residual root into the block is not identically zero in t.

Their joint geometric degree is ell*d^2. The visible roots of unity have
order ell*d, already containing all d-th roots of unity. Thus the full
common cyclotomic action gives the exact arithmetic upper bound, attained
by the geometric lower bound. The exact constants are k(zeta_(ell*d)),
and every independent pair of rotations together with every permitted
cyclotomic automorphism occurs. The semidirect product assertion follows.
Multiplicity m of the full block does not change its splitting field;
the text correctly calls these distinct irreducible factors, rather than
claiming that the entire repeated polynomial is irreducible.

## Normalizations and boundaries

The finite q-sums agree with the standard terminating definitions. At a
primitive ell-th root, the q-Lucas phase for j=s*ell+u is (-1)^s times
the degree-r coefficient, giving exactly the displayed K block.
U and V blocks are Y^ell-a^ell-1, and K's block is
1-(1-(-a)^ell)*Y^ell. Substituting a=D*t^s gives N=s*ell and the stated E.

For ell=1 the direct exceptional polynomial is a binomial whose gcd(d,N)
factors and arithmetic constant factors are correctly listed. The reciprocal
case has h=1. The direct and reciprocal order-two examples have respectively
V4 and C4 geometric groups, with Q(i) constants, consistently giving
arithmetic order eight. The nonic and odd-prime groups have their claimed
orders and exponents by the cyclic-sum formula in the wreath product.

The result remains a function-field classification. Arbitrary residual
indices 2<=r<ell and non-root-of-unity bases are correctly left outside its
scope.
