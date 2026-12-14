# Independent audit: alternative q-Charlier at higher roots of unity

**Verdict: PASS. No mathematical correction requested.**

Reviewed manuscript: `../tutte/alternative_q_charlier_higher_root_blocks.tex`.
The result covers every primitive root order \(\ell\ge3\), every
\(n\equiv0,1\pmod\ell\), every shift \(B\), and both positive powers.
The excluded residual degrees are stated explicitly in the manuscript.

## The two inertia lemmas

The delicate assertion is complete disjointness at \(B^\ell=1\).
Write \(h=\gcd(d,\ell)\), let \(\rho\) cyclically rotate coordinates,
and use the semidirect-product law
\((v,b)(w,c)=(v+\rho^bw,b+c)\).
For \(a=(e_0,0)\), \(t=(e_0,1)\), direct multiplication gives

\[
t_k=a^kta^{-k}=((k+1)e_0-k\rho(e_0),1),
\qquad t_{k+1}t_k^{-1}=e_0-\rho(e_0).
\]

The vector difference has no coefficient depending on \(d\), \(\ell\),
or the order of \(t\), so the argument works for composite moduli.
Its rotations generate precisely the augmentation subgroup
\(V_0=\{v:\sum v_j=0\pmod d\}\).
The quotient of \(J=\{(v,b):\sum v_j\equiv b\pmod h\}\)
by \(V_0\) consists of pairs \((s,b)\) with
\(s\equiv b\pmod h\). It has order \(d\ell/h\), and \((1,1)\)
has that exact order, so it generates. Every \(t_k\) maps to it.
Killing two adjacent \(t_k\)'s therefore kills all of \(J\).
The wraparound case works because \(a^\ell\in J\), so a normal
subgroup containing \(t_0\) contains \(t_\ell\).

The added corollary for any finite Galois second cover unramified
at two adjacent seed points follows from the same full normal-closure
calculation. It does not require the common quotient to be cyclic;
the lemma kills the whole quotient of \(J\). Its hypotheses and
three-line proof are sufficient.

The actual branch generators are also correctly identified.
Over \(w=u^\ell\), inertia at zero is a single radical rotation
\(a=(e_0,0)\). At one, an inverse positive loop sends the seed
\(z\) to \(\zeta_\ell z\), with total radical phase one, since
the roots have poles of order \(1/(\ell d)\). A phase conjugation
puts its vector at \(e_0\) while preserving \(a\), as the phase
subgroup is abelian. Lifting the paths through \(w=u^\ell\)
gives \(a^kta^{-k}\) at the successive preimages of one.
The pullback group is \(J\) by the independently computed norm
relation; changes of lifted paths conjugate within that group.
No abstract inertia class is substituted without justification
for the actual branch inertia.

## Exhaustion of shifts

At \(B=1\), the residual branches only at zero and one. All but one
seed branch points are private. For \(\ell\ge3\) these contain
adjacent indices, so the two inertia lemmas apply.

For \(B\ne1\) with \(B^\ell=1\), the residual zero
\(c=1-1/B\) is private unless \(c^\ell=1\). If both \(B,c\)
have absolute value one, then \(|B-1|=1\), forcing
\(B=e^{\pm i\pi/3}\) and \(6\mid\ell\).
At most two seed points are then shared. A set of \(\ell-2\)
vertices in a cycle of length \(\ell\ge6\) contains adjacent
vertices. These alternatives exhaust the exceptional shifts.

At \(B\ne0,B^\ell\ne1\), private radical inertia kills the whole
base of the wreath product in any common quotient; a private seed
branch kills the remaining cyclic quotient. At \(B=0\), one private
seed branch has full inertia in the cyclic block. Thus disjointness
is proved in every stated case.

## Norm character, constants, and powers

The independently checked norm identity is

\[
(\beta_0\cdots\beta_{\ell-1})^d
=(-1)^{\ell-1}A^{-\ell}(uz)^\ell.
\]

After dividing exponents by \(h\), it gives the geometric condition
\(\sum v_j\equiv b\pmod h\) and the arithmetic character

\[
\zeta_h^{\sum v_j-b}=\tau(\kappa)/\kappa,
\quad \kappa=1\ (\ell\text{ odd}),\quad
\kappa=\zeta_{2h}\ (\ell\text{ even}).
\]

The constants are visible in ratios and products of roots. The allowed
action count equals the geometric degree for every constant automorphism,
proving exactness. Geometric disjointness then gives the joint arithmetic
count and excludes an extra joint constant.

For \(B\ne0\), both fields are unramified at infinity; for \(B=0\),
they are unramified at zero. Every nontrivial subextension of
\(u=Ct^s\) ramifies at both. Hence the entire joint field is disjoint
from the power cover. Matching degrees preserves the exact arithmetic
constants and actions too.

## Validation and scope

This mathematical review is independent of the author's verifier.
The reported exact verification checks 56 finite-series identities,
64 concrete inertia groups and 416 adjacent pairs, the sixth-root
branch exclusion, and six arithmetic groups through order 4096.
No further broad finite run was necessary once those checks and
the complete argument above resolved the relevant risks.

The theorem is complete for the block and linear-residual family at
every root order. It correctly leaves residual degrees
\(2,\ldots,\ell-1\) outside its scope and makes no priority claim.
