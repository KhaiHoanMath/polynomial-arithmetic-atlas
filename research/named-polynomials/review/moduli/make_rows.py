"""Build the candidate catalogue entries from the proof chapter."""
import json
from pathlib import Path

finite="Finite fields, class fields and modular forms"
dyn="Dynamics, geometry and topology"
def ref(label,url,locator):return dict(label=label,url=url,locator=locator)
def doi(label,id,locator):return ref(label,"https://doi.org/"+id,locator)
ell=ref("A. Sutherland, Elliptic Curves, lectures 6–8","https://math.mit.edu/classes/18.783/2025/","Torsion subgroups; characteristic equation of Frobenius, lecture 8 §8.2")
miret=doi("Miret, Sadornil, Tena and Valera, division-polynomial factorization","10.3792/pjaa.99.011","Prime-index factorization over finite fields")
leg=doi("Corvaja, Tsimerman and Zannier, Legendre monodromy","10.5802/aif.3783","§2.1, equation (2.1)")
drin=doi("Breuer, Explicit Drinfeld moduli schemes","10.1016/j.jnt.2015.08.021","§2; Theorem 6")
hayes=doi("Hayes, Explicit class field theory for rational function fields","10.1090/S0002-9947-1974-0330106-6","Carlitz torsion and Frobenius, §§2–3")
blu=doi("Bluher, On x^{q+1}+ax+b","10.1016/j.ffa.2003.08.004","Splitting fields and rational root counts, §§2–5")
jia=doi("Jia, Li, Sun and Yue, On the trinomial x^{p^k+1}−bx+b in F_{p^n}[x]","10.1016/j.ffa.2025.102740","February 2026; Proposition 2.3 and main factorization results under k|n and existence of a ground-field root")
hd=doi("Hull and Dobell, Random Number Generators","10.1137/1004061","§3, full-period theorem for mixed congruential sequences")
gao=doi("Gao, Preperiodic dynatomic curves for z ↦ z^d+c","10.4064/fm91-12-2015","Corollary 4.2; Theorems 4.3 and 6.2; Proposition 6.1")
hug=doi("Huguin, Unicritical polynomial maps with rational multipliers","10.1090/ecgd/359","Proposition 10, multiplier polynomial")
km=doi("Koizumi, Murakami, Sano and Takehira, period-three parabolic parameters","10.4064/aa241008-26-9","Conjecture 1.1; Theorems 1.2 and 1.4; Lemmas 2.5, 2.6, 2.9; Remark 2.10")
wei=doi("Wei, Cyclotomic specialization of unicritical multiplier curves (preprint)","10.5281/zenodo.22093057","25 August 2026, Theorems 1.1–1.4, Corollary 1.5")
rows=[]
def add(name,field,obj,irr,group,refs,note,topic=finite,ist="Proved",gst="Proved",aliases=()):
 rows.append(dict(name=name,field=field,object=obj,irr=irr,group=group,irStatus=ist,gStatus=gst,sources=refs,note=note,topic=topic,aliases=list(aliases),chapter="moduli"))
add("Primitive elliptic division polynomials over finite fields",r"$\mathbb F_Q$, $p=\mathrm{char}\,\mathbb F_Q$",
 r"Monic polynomial of the distinct $x(P)$ of exact order $N\ge2$, $p\nmid N$, on an elliptic curve $E$. Write $t=Q+1-\#E(\mathbb F_Q)$.",
 r"For $N=\ell$ prime exactly when $T^2-tT+Q$ is primitive over $\mathbb F_\ell$. For $N=4$ exactly when $Q\equiv3\pmod4$ and $t$ is odd. For $N=6$ exactly when $Q\equiv5\pmod6$ and $\gcd(t,6)=1$. Reducible at every other index.",
 r"Cyclic of order the smallest $j>0$ for which Frobenius on $E[N]$ equals $I$ or $-I$ after taking its $j$th power. The proof gives all factor degrees by two Möbius inversions.",
 [ell,miret],"The all-index classification is deduced in the companion. Independent Weierstrass recurrences and factorizations check 6,452 polynomials.",aliases=["Primitive Weierstrass division polynomials"])
add("Characteristic-power elliptic division polynomials",r"$\mathbb F_Q$, $Q=p^h$",
 r"Reduced, exact-order polynomial with distinct roots $x(P)$ for $P$ of order $p^a$, $a\ge1$.",
 r"For ordinary $E$, irreducible exactly if the $p$-adic unit Frobenius root generates $(\mathbb Z/p^a)^\times/\{\pm1\}$. For supersingular $E$ the polynomial is $1$.",
 r"For ordinary $E$, cyclic of order the order of that unit root in the quotient. Every irreducible factor has that degree. The constant case has trivial splitting group.",[ell],"Deduction using the étale torsion. The polynomial uses each geometric coordinate only once.")
add("Primitive division polynomials of the Legendre family",r"$\mathbb Q(\lambda)$ or $\overline{\mathbb Q}(\lambda)$",
 r"Exact-order $x$-coordinate polynomial of $y^2=x(x-1)(x-\lambda)$ for $N\ge3$, with $\lambda$ transcendental.",
 r"Irreducible at every odd $N$. At every even $N$ there are three irreducible factors of equal degree $J_2(N)/6$, distinguished by reduction of primitive columns modulo two.",
 r"Over $\mathbb Q(\lambda)$, $H_N/\{\pm I\}$ with $H_N=\mathrm{GL}_2(\mathbb Z/N)$ at odd $N$ and its kernel of reduction modulo two at even $N$. Over algebraically closed constants impose determinant one. Individual factor groups are computed in the proof.",
 [leg,ell],"The proof derives the arithmetic image and the individual factor kernels from the explicit geometric monodromies.")
add("Primitive Drinfeld division polynomials",r"$k(T,a_1,\ldots,a_{r-1})$, $k\supseteq\mathbb F_q$",
 r"Exact monic-$M$ torsion of $\psi_T=TX+a_1X^q+\cdots+a_{r-1}X^{q^{r-1}}+X^{q^r}$, $r\ge2$, independent parameters. Put $A=\mathbb F_q[T]$.",
 r"Irreducible of degree $|M|^r\prod_{P\mid M}(1-|P|^{-r})$ at every nonconstant monic level.",
 r"$\mathrm{GL}_r(A/M)$ acting on primitive vectors; this action is faithful.",[drin],"Breuer's Theorem 6 proves the full division group. The exact-level factor follows from transitivity on primitive vectors.",aliases=["Abhyankar generalized iteration polynomials"])
add("Drinfeld division polynomials over finite fields",r"Finite fields of definition of rank-$r$ Drinfeld modules",
 r"Exact $M$-torsion, for $r\ge2$ and nonconstant monic $M$ prime to the characteristic ideal in $\mathbb F_q[T]$.",
 r"Irreducible exactly when $M=P$ is irreducible and the characteristic polynomial of Frobenius is primitive of degree $r$ over $\mathbb F_q[T]/P$.",
 r"The cyclic group generated by Frobenius on the free rank-$r$ module over $\mathbb F_q[T]/M$; its action on exact-level points is faithful.",[drin],"Finite-field deduction from the torsion module. The criterion includes all composite levels.")
add("Carlitz cyclotomic polynomials at finite primes",r"$\mathbb F_q[T]/P$ for monic irreducible $P$",
 r"Reduction of the monic exact-$M$ Carlitz cyclotomic polynomial at $P\nmid M$, $M$ monic and nonconstant.",
 r"Irreducible exactly when $P\bmod M$ generates $(\mathbb F_q[T]/M)^\times$. All factors have degree $d=\mathrm{ord}_M(P)$.",
 r"$C_d$, acting on the torsion generators by multiplication by the residue of $P$.",[hayes],"Follows directly from the Carlitz Frobenius congruence and the rank-one torsion action.")
add("Generic Bluher trinomials",r"$\mathbb F_s(b)$, $s=p^h$, $q=p^k$",
 r"$X^{q+1}-bX+b$, with $b$ transcendental.",
 r"Irreducible of degree $q+1$ over the indicated field.",
 r"$\mathrm{PGL}_2(\mathbb F_q)\rtimes\mathrm{Gal}(\mathbb F_q/(\mathbb F_q\cap\mathbb F_s))$ on $\mathbb P^1(\mathbb F_q)$. The geometric subgroup is $\mathrm{PGL}_2(\mathbb F_q)$.",[blu],"The companion constructs the splitting field with a rational parameter and identifies both permutation actions.")
add("Bluher trinomials over finite fields",r"$\mathbb F_s$, $s=p^h$, $q=p^k$",
 r"$X^{q+1}-bX+b$, $b\in\mathbb F_s^\times$, with arbitrary positive $h,k$.",
 r"The polynomial is irreducible exactly when its explicitly constructed semilinear Frobenius is a $(q+1)$-cycle. The proof counts all such $b$ by a closed formula in $q,s$.",
 r"Cyclic of order the order of that permutation on $\mathbb P^1(\mathbb F_q)$. Its cycle lengths give all factor degrees, including when there is no rational root.",[blu,jia,hd],"The proof gives a direct count for all field and exponent pairs; 12,158 exact irreducibility tests check 123 of them.")
add("Unicritical periodic dynatomic polynomials",r"$\mathbb Q(c)$ or $\overline{\mathbb Q}(c)$",
 r"$\Phi_{d,n}=\prod_{j\mid n}(f_c^j(X)-X)^{\mu(n/j)}$ for $f_c=X^d+c$, $d\ge3$, $n\ge1$, $c$ transcendental.",
 r"Irreducible for every period. The degree is $\nu=\sum_{j\mid n}\mu(n/j)d^j$.",
 r"$C_n\wr S_{\nu/n}$, in its action on the $n$ vertices in each of the $\nu/n$ cycles.",[gao],"The geometric group already gives the full centralizer of iteration. The quadratic case has its own catalogue entry.",topic=dyn)
add("Unicritical preperiodic dynatomic polynomials",r"$\mathbb Q(c)$ or $\overline{\mathbb Q}(c)$",
 r"$\Phi_{d,n}(f_c^m(X))/\Phi_{d,n}(f_c^{m-1}(X))$ of preperiod $m\ge1$ and period $n\ge1$, $f_c=X^d+c$, $d\ge2$.",
 r"Over $\mathbb Q(c)$ irreducible exactly for prime $d$; one factor of degree $\varphi(j)d^{m-1}\nu$ for each $j>1$ dividing $d$, where $\nu=\deg\Phi_{d,n}$. Over algebraically closed constants there are $d-1$ factors.",
 r"Geometrically the full graph automorphisms commuting with iteration and fiber rotations. Arithmetically all graph automorphisms sending every fiber rotation to its same unit power. The arithmetic order is $\varphi(d)n^r r! d^{\nu(d^{m-1}-1)}$, $r=\nu/n$.",
 [gao],"Gao computes the geometric factors and group. The companion proves the rational descent, exact permutation group and order.",topic=dyn,aliases=["Generalized unicritical dynatomic polynomials"])
add("Unicritical cycle multiplier polynomials",r"$\mathbb Q(c)$ or $\overline{\mathbb Q}(c)$",
 r"For $f_c=X^d+c$ with $c$ transcendental, take one root $(f_c^n)'(z)$ for each cycle of exact period $n$.",
 r"Irreducible of degree $r=\frac1n\sum_{j\mid n}\mu(n/j)d^j$.",
 r"$S_r$. All generic cycle multipliers are distinct and the dynatomic group induces every permutation on cycles.",[gao,hug],"The companion distinguishes the generic multipliers by specializing at an exact-period critical parameter.",topic=dyn)
add("Morton–Vivaldi delta factors in periods one and two",r"$\mathbb Q$",
 r"For $f_c=X^2+c$, the parameter polynomial $\Delta_{km,m}(c)$ for a formal period-$m$ cycle with primitive $k$th-root multiplier, $m\in\{1,2\}$, $k\ge2$.",
 r"Irreducible of degree $\varphi(k)$ in each case.",
 r"$(\mathbb Z/k)^\times$ acting regularly. The period-one parameter is $c=(2\zeta-\zeta^2)/4$ and the period-two parameter is $c=\zeta/4-1$.",[km],"These parametrizations give explicit splitting fields and groups.",topic=dyn)
add("Morton–Vivaldi period-three delta factors",r"$\mathbb Q$",
 r"$\Delta_{3k,3}(c)$ for $f_c=X^2+c$, $k\ge1$. For $k\ge2$ its roots correspond to those of $\Phi_k(T^3-T^2+7T+1)$.",
 r"Irreducible at every multiplier order, even over $\mathbb Q(\zeta_\ell)$ when $\gcd(k,\ell)=1$.",
 r"For $k=1$ the factor is linear. For every $k\ge2$ whose odd part divides $255$, and every $2\le k\le1000$, the group is $S_3^{\varphi(k)}\rtimes(\mathbb Z/k)^\times$, with regular action on the cubic blocks.",
 [km],"Irreducibility is Koizumi–Murakami–Sano–Takehira, Theorem 1.2. The eight infinite towers and finite group certificates are provided here.",topic=dyn,gst="Partial")
add("Morton–Vivaldi period-four delta factors",r"$\mathbb Q$",
 r"$\Delta_{4k,4}(c)$ for $f_c=X^2+c$, $k\ge1$. For $k\ge2$ its degree is $6\varphi(k)$.",
 r"Published infinite subfamilies follow from Koizumi et al., Theorem 1.4. Cyclotomic specialization also proves irreducibility at all sufficiently large orders. Wei's 2026 preprint claims every order. Independent finite-field certificates here prove all $2\le k\le1000$.",
 r"At $k=1$ the group is $S_3$. For every $2\le k\le1000$ and every sufficiently large $k$ whose odd part divides $255$, the group is $S_6^{\varphi(k)}\rtimes(\mathbb Z/k)^\times$, acting on sextic blocks. Wei's general fiber-group claim concerns the individual sextic over $\mathbb Q(\zeta_k)$.",
 [km,wei,doi("Ferretti and Zannier, cyclotomic specialization","10.2422/2036-2145.2007.3.05","Proposition 3.1")],"The finite group results and the eventual eight-tower result have independent proofs. The same product formula holds at every order with odd part dividing 255 if Wei’s preprint Theorem 1.3 is invoked.",topic=dyn,ist="Claimed",gst="Partial")
add("Morton–Vivaldi delta factors in higher periods",r"$\mathbb Q$",
 r"$\Delta_{km,m}(c)$ for $f_c=X^2+c$, $m\ge5$, $k\ge1$, when the factor is nonconstant. The diagonal case $k=1$ uses the primitive factor of the multiplier-one specialization.",
 r"The uniform irreducibility conjecture is open. Published infinite subfamilies follow if a normalized lower factor is irreducible modulo a suitable prime. A 2026 preprint claims at most finitely many exceptional multiplier orders in each fixed period.",
 r"For $k\ge2$ every root field contains $\mathbb Q(\zeta_k)$, and the splitting group permutes the multiplier fibers accordingly. No uniform exact splitting-group computation is asserted.",
 [km,wei],"Morton–Vivaldi's conjecture is expressly identified as open in Koizumi et al., Conjecture 1.1. The finite-exception claim is separate.",topic=dyn,ist="Open",gst="Partial")
yz=doi("Yui and Zagier, On the singular values of Weber modular functions","10.1090/S0025-5718-97-00854-5","§1, Proposition and principal-class equation, pp. 1646–1649")
add("Weber modular equation",r"$\mathbb Q(J)$ or $\overline{\mathbb Q}(J)$",
 r"$(X^{24}-16)^3-JX^{24}$, with $J$ transcendental.",
 r"Irreducible of degree $72$ over both fields.",
 r"Geometrically $(C_{24}\times C_8)\rtimes S_3$ of order 1,152. Arithmetically the group has order 9,216. The companion gives the full permutation action on the $3\times24$ roots, including the sign condition from $\sqrt2$.",
 [yz],"The Weber identity is classical; the geometric and arithmetic group calculation is proved here.")
add("Weber class polynomials of singular moduli",r"$\mathbb Q$ or $K=\mathbb Q(\sqrt D)$",
 r"Yui–Zagier's $W_D$ of the normalized principal-class Weber invariant, for negative quadratic-order discriminant $D\equiv1\pmod8$, $3\nmid D$.",
 r"Irreducible of degree the class number $|C|$, $C=\mathrm{Pic}(\mathcal O_D)$.",
 r"Over $K$, $C$ acting regularly. Over $\mathbb Q$, $C\rtimes C_2$ with inversion if the exponent of $C$ exceeds two and $C$ otherwise.",
 [yz],"The Weber and Hilbert principal root fields coincide, so their normal closures and permutation actions agree.")
add("Weber division values on CM elliptic curves",r"Hilbert class field $H$ of an imaginary quadratic field $K$",
 r"Monic polynomial of all distinct normalized Weber values $h(P)$ at generators of $E[\mathfrak m]$ for the CM lattice $\mathcal O_K$ and a nonzero proper integral ideal $\mathfrak m$.",
 r"Irreducible for every such ideal, of degree $|(\mathcal O_K/\mathfrak m)^\times/\mathrm{im}(\mathcal O_K^\times)|$.",
 r"The same abelian quotient in its regular action. Its splitting field over $H$ is the ray class field $K_{\mathfrak m}$.",
 [doi("Jung, Koo and Shin, Class fields generated by coordinates of elliptic curves","10.1515/math-2022-0502","§1, normalized Weber function; Proposition 3.1(ii)")],"This uses the quotient of the elliptic curve by its automorphism units, including the exceptional j-invariants.")
add("Lattès multiplication-map dynatomic polynomials",r"$\mathbb Q(A,B)$, $A,B$ independent",
 r"Finite period-$n$ points of $L_d(x(P))=x([d]P)$ on $E:y^2=x^3+Ax+B$, $d\ge2$; omit $\infty$ in period one.",
 r"Irreducible exactly for $(d,n)=(2,1)$ and $(2,2)$. The irreducible factors are $D_{E,N}$ for the levels $N\ge2$ at which the order of $d$ modulo simultaneous sign is exactly $n$.",
 r"For $M$ the lcm of the active levels, the group is $\mathrm{GL}_2(\mathbb Z/M)$ modulo scalar units $u$ satisfying $u\equiv\pm1\pmod N$ separately at every such level. For algebraically closed constants intersect both groups with determinant one.",
 [ref("Milnor, On Lattès maps","https://people.math.harvard.edu/~demarco/Math295/Milnor_Lattes.pdf","§§3–5, torus quotient and periodic multipliers"),leg],"The factorization, exceptional pairs and simultaneous congruence kernel are proved in the companion.",topic=dyn)
hesse=doi("Artebani and Dolgachev, The Hesse pencil of plane cubic curves","10.4171/LEM/55-3-3","Hesse pencil and its tetrahedral parameter action")
ket=doi("Kettinger, The dynamics of the Hesse derivative on the j-invariant","10.1016/j.jaca.2026.100043","§§2–3, rational map and periodic j-invariants")
mpt=doi("Mula, Pintore and Taufer, The Hessian of elliptic curves as a Lattès map","10.1090/mcom/4277","Theorem 3.19 and Corollary 3.20")
cm=doi("Jung, Koo and Shin, class fields","10.1515/math-2022-0502","Proposition 3.1(ii)")
add("Hesse pencil modular equation",r"$\mathbb Q(J)$ or $\overline{\mathbb Q}(J)$",
 r"$27X^3(X^3+8)^3-J(X^3-1)^3$ for the Hesse pencil $x^3+y^3+z^3-3Xxyz=0$ and transcendental invariant $J$.",
 r"Irreducible of degree $12$ over both fields.",
 r"Geometrically $A_4$ in its regular action; arithmetically $S_4$, from the nontrivial action on the cube roots of unity.",[hesse,ket],"The companion checks the fractional linear generators and recovers the precise constant field.")
add("Hessian dynatomic polynomials of the Hesse pencil",r"$\mathbb Q$",
 r"The monic finite exact-period polynomial of $L(t)=(4-t^3)/(3t^2)$ for $n\ge1$. The fixed point at infinity is omitted.",
 r"Reducible for every period. The two-torsion labels split a contributing primitive-ideal block into at least three orbits over $\mathbb Q(\sqrt{-3})$.",
 r"On primitive CM torsion of the contributing ideals modulo signs, take multiplication by residue units fixing the two-torsion and complex conjugation. The proof gives the finite module and explicit group for every $n$.",
 [mpt,ket,cm],"The all-period proof and the group calculation combine the published Lattès description with ray class reciprocity.",topic=dyn)
add("Hessian dynatomic polynomials of elliptic j-invariants",r"$\mathbb Q$",
 r"The monic finite exact-period polynomial of $H(z)=(4-z)^3/(27z^2)$, $z=j/1728$, $n\ge1$. The fixed point at infinity is omitted.",
 r"Reducible at every period. At $n\ge3$ two primitive-ideal factors have different norms, so complex conjugation cannot join them.",
 r"On CM torsion modulo the six Eisenstein units, take all residue-unit multiplications and conjugation. The proof gives each irreducible block and its degree, and the exact simultaneous permutation group for every $n$.",
 [mpt,ket,cm],"The companion derives the all-period arithmetic result from the 2026 Hessian literature; direct rational factorizations check every factor degree through period six.",topic=dyn)
klein=ref("Gow and McGuire, finite projective groups as Galois groups","https://arxiv.org/abs/2109.06693","Explicit fixed-field equations and descent, tetrahedral and octahedral cases")
poly=ref("Klein's binary tetrahedral and octahedral invariants","https://www.claudiastadlmayr.com/documents/Bern-Singularities-of-Algebraic-Surfaces-complete-2026.pdf","Binary polyhedral groups; the invariants F, H and T")
add("Klein's tetrahedral equation",r"$\mathbb Q(t)$ or $\overline{\mathbb Q}(t)$",
 r"$X^{12}-33X^8-33X^4+1-tX^2(X^4-1)^2$ in the rational tetrahedral normalization, $t$ transcendental.",
 r"Irreducible of degree $12$.",
 r"Geometric $A_4$ acting regularly, arithmetic $A_4\times C_2$. The splitting field over $\mathbb Q(t)$ is $\mathbb Q(i,X)$ for a root $X$.",
 [klein,poly],"The normalization matters; the related Hesse pencil has a different arithmetic constant action.")
add("Klein's octahedral equation",r"$\mathbb Q(t)$ or $\overline{\mathbb Q}(t)$",
 r"$(X^8+14X^4+1)^3-tX^4(X^4-1)^4$, $t$ transcendental.",
 r"Irreducible of degree $24$.",
 r"Geometric $S_4$ acting regularly, arithmetic $S_4\times C_2$. The splitting field over $\mathbb Q(t)$ is $\mathbb Q(i,X)$ for a root $X$.",[klein,poly],"The proof gives explicit deck transformations and the arithmetic action on them.")
add("Elliptic division polynomials of mixed torsion order",r"$\mathbb F_Q$, $Q=p^h$",
 r"Distinct exact-order abscissae for $N=p^a m$, $a\ge1$, $m>1$, $p\nmid m$. For ordinary $E$, write $r,s$ for the two signed primitive set sizes.",
 r"Both signed projections must be transitive and $r,s$ coprime. If both levels exceed two, additionally the signs of $u^{rs}$ and $A_m^{rs}$ must differ. These conditions suffice. Supersingular curves give the constant polynomial.",
 r"Trivial for the supersingular constant. For ordinary curves, cyclic of order the least $j>0$ for which the Frobenius unit $u^j$ on the characteristic part and matrix $A_m^j$ on the prime-to-characteristic part are a common scalar sign.",[ell,miret],"The single-sign action on the product gives this extension of the prime-power and prime-to-characteristic classifications.")
Path(__file__).with_name("rows.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n")
