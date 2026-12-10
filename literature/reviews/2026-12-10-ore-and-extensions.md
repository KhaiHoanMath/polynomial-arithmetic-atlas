# Ore pencils and further polynomial families: proof and publication review

**Author of the research notes:** Khai-Hoan Nguyen-Dang.  
**Review and revision date:** 10 December 2026.

## Material examined

The supplied continuation archive contains the complete written proofs,
exact finite certificates, their verifier programs, two assembled manuscripts,
and the earlier results used as inputs. Its SHA-256 is
`d8fdbd7a30a3ea3dd2c678f9934c779ca69fe83cc91f62c6e0d1c8cd6c9d5021`.
All 52 entries in its checksum manifest matched. The original archive was
preserved, and revisions were made in a separate working copy.

The preceding selected-family manuscript had already been reviewed in this
update. Its checked 81-page revision replaces the older copy among the
continuation's prior inputs. The continuation itself has 68 pages and 22
references; the standalone Ore note has seven pages. The website presents
the continuation as nine numbered chapters, one appendix, and a scope and
verification guide. Equation and theorem numbers agree with the manuscript.

## Mathematical disposition

### Ore scalar pencils

The all-rank statement was read independently twice. For a monic
`L(X)=sum a_i X^(q^i)` over `F_q`, with
`e=gcd{i>=1:a_i!=0}`, `Q=q^e`, and `h=n/e`, the theorem gives geometric
group `GL_h(Q)`, arithmetic group `GL_h(Q) semidirect Gal(F_Q/F_q)`, and
exact constants `F_Q`. The coefficient `a_0` does not enter the support gcd.
There is no restriction that the reduced rank be prime.

The checked steps are the Hensel construction of the positive-valuation
root packet; the elementary abelian wild-inertia kernel; the commutator
identity `P=[P,gamma]`; containment of the Singer subgroup in the normal
linear subgroup; the special `q=2,m=1` argument; the exclusion of a
nontrivial tame quotient with one branch point; and recovery of the scalar
field from the deck group. The exact constant-field argument and the
projective, affine, arbitrary-coefficient-field and polynomial-decomposition
consequences were also checked, including reduced rank one.

The finite-group input is Gill's **Theorem 7 and §2**, checked in the
[original paper](https://cahierstgdc.com/wp-content/uploads/2017/11/Gill-57-3.pdf).
The [2024 correction](https://nickpgill.github.io/a-correction-to-paper-on-degos-conjecture)
concerns a separate companion-matrix theorem. The fixed-space bound needed
here is proved independently. The earlier prime-rank statements of
[Gow–McGuire](https://doi.org/10.1016/j.jnt.2023.06.018) and
[Müller](https://arxiv.org/abs/2311.14953) retain their attribution.
The all-rank proof has no finite computational input.

### Third geometric derivatives

The three prime-offset classifications and the finite range `6<=n<=150`
were checked, including the degree-six `PGL_2(5)` exception at `n=10`.
The exact discriminant, local root packets, complex estimates, block
exclusions and primitive-group alternatives were read together with their
certificate programs and the primary Jones and Müller classification
statements.

The revised note makes an additional consequence explicit: the preceding
middle-derivative theorem, with `k=3,d=n-4`, gives irreducibility for every
`n>=7`. The two remaining positive-degree cases are `X+4` and
`X^2+4X+10`, the latter with discriminant `-24`. The broad catalogue record
therefore has **Proved irreducibility / Partial Galois group**. A separate
complete record describes the three prime offsets and the finite range.

At every even index the appendix excludes block size two or three and
block count two or three. It does not exclude systems whose block size
and block count are both at least four. One sentence was corrected from
“positive values” to **“positive maxima”**; the displayed maxima and
the numerical bound were unchanged. Additional independent checks covered
the low-degree identities and 949 delicate local Newton polygons.

### Gould–Hopper results

The folded-cubic and folded-quartic proofs cover **every integer order
`d>=2` and every residue `0<=r<d`**, including `y=1`. The generic groups
and constants agree with the earlier band theorems; the specialization
statement supplies the added scope. The two normalized valuation vectors
and their conjugates force full Kummer independence even for composite
orders. Every finite replacement for a missing prime interval was checked.

For folded degree `m>=65`, the larger exact arithmetic region is the union
of `m<=78,193,976`, `n<=4*10^18`, and the pairs with `d<=1,500,000`
satisfying **both**

```
d<=5000 or d odd or m even,
d<=200000 or 3 does not divide d or 3 divides m.
```

The core-group statement through order 1,500,000 has no such additional
conditions. These two conclusions are kept distinct. The separate full
semidirect-product corollary uses `m<=39,096,999` or `n<=4*10^18`, with
`d>=1476`; its folded-degree bound is not 78,193,976. The comparable-
parameter radical theorem retains its hypothesis of core alternating
containment. The unrestricted Gould–Hopper group record remains Partial.

The local norm obstruction, pair-stabilizer character argument, full
relation module, exact constants, specialization condition and deletion
criterion were checked. The explicit prime intervals use the **corrected
Cully–Hugill–Lee version 3**, Theorem 1 and Table 2, with interval constant
39,097,000 at `4*10^18`. The published prime-gap bound 1476, the BMOR
`1/840` bound, the Ramaré–Rumely constant, Nagura's threshold, Jones's
cycle theorem and Milne's Kummer theorem were checked against primary
texts. The published prime-gap computation through `4*10^18` was not rerun.

### Factorial sections and trinomials

The prime-index factorial and Gould–Hopper trinomials are restricted to
residues **zero and one**. The symbolic proof checks the integral and
nonintegral quadratic-unit trace cases, cyclotomic disjointness, norm
descent, and the exceptional factorial sextic. That sextic has splitting
field `Q(sqrt(5),zeta_3,cuberoot(300))` and group `S_3 x C_2` of order
twelve. The Gould–Hopper analogues have no exception in their stated scope.

Both cubic-step exponential families are complete at `m=2 mod 4`.
The irreducibility hypotheses in Filaseta and Allen–Filaseta, the exact
prime chains, the local norm obstruction and the full Kummer relation
argument were checked. The revised text expands the construction of the
root-label offsets from a fixed reference ordered pair, making its
independence of choices explicit.

The all-index prime-step discriminant valuation and odd-prime square class
have written proofs using an integral completion of the differential
identity. The separate dyadic calculation determines the sine/cosine
local classes. Its global consequences explicitly retain the prior
sign-kernel theorem; the revised text supplies the nontriviality of the
signed factorial class by Bertrand's theorem in the same paragraph.

## Reproduction and presentation checks

The nine required programs and the optional diagnostic all passed with
Python 3.12 and python-flint 0.9.0. The copied verifier and certificate
inputs remain byte-identical to the supplied archive.

| Exact check | Coverage |
| --- | --- |
| Third derivatives | 144 regular cases and the separate sextic resolvent |
| Smooth-number reduction | Complete Pell certificates used by the proofs |
| Two-block exclusion | 74 finite even-index comparisons |
| Expanded Gould–Hopper bounds | Recursive prime certificates, rational inequalities and 157,374 coefficient checks |
| Cubic-step families | Both modular certificate sets, 60 chain primes and the small local cases |
| Folded cubics and quartics | 135 and 77 small order/residue pairs |
| Local-discriminant diagnostics | 700 prime-step and 200 dyadic check cases |

The 900 diagnostics are checks of instances, not the proofs of the
all-index formulas. Some parameter triples appear in both diagnostic
loops. The exact programs and scope are documented in
[the verification guide](../../scripts/continuation_families/README.md)
and [the run record](../../scripts/continuation_families/verification-results.json).
Both CI workflows run the collection, and the publication job requires it.

The conversion preserves mathematical expressions, equation labels and
cross-chapter references. Each chapter has local notation and primary
references. Historical proofs keep their original scopes and link to
the current theorems. The updated catalogue, contribution directory,
review totals, proof directory, bibliography, subject articles and search
index are generated together. The website publishes rendered pages and
display assets; verifier programs and certificate inputs remain in the
repository. These checks do not constitute proof-assistant formalization
or external peer review.


## Integrated website validation

The final local build produced 263 HTML pages, 518 scoped records and 157
proof chapters. The website checker passed all 22,203 local links and assets,
10,371 external URL references, citation keys and mathematical rendering.
This URL-reference check validates the recorded URLs and markup; it does not
claim that every external server was fetched. All 57 existing interaction,
content, diagram and catalogue tests passed. The affected subject-article
sections and reading guides use the new references and retain earlier scopes.

The final browser review also corrected two presentation details. Command-line
options now use literal double hyphens in both the PDFs and HTML; the website
overview gives the verifier path from the repository root. The equation-number
flex layout is applied only to displays that have an equation number, so
unnumbered formulas retain KaTeX's centered layout. Equation-number placement
and horizontal scrolling are preserved. These changes do not alter a
mathematical statement or a certificate input.
