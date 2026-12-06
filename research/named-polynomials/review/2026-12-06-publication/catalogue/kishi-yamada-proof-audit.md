# Kishi–Yamada: complete integral classifications

**Independent review:** 6 December 2026. **Companion arguments and certificates:** Khai-Hoan Nguyen-Dang. The author credit applies to the rational reducible-locus and all-integral irreducibility arguments below, with the original family construction and conditional group criteria separately attributed.

## Exact result

Use Komatsu's normalization from Chapter 36,

$$f_i(X)=X^5+bA_iX^3+A_i^2X+C_i.$$

For integral $b$, the first family is irreducible with group $D_5$ except at $b=-2$, where it is $X(X^2-100)^2$. The second is irreducible with group $D_5$ except at $b=0,2$. At zero it is $X(X^2-10X+50)(X^2+10X+50)$, with splitting field $\mathbb Q(i)$; at two it is $X(X^2-100)^2$.

The first family's complete rational reducible locus is also parametrized by

$$b=-2-\frac{25t^2(t-1)^2}{12t^5-30t^4+55t^3-15t^2-15t+9},\qquad t\in\mathbb P^1(\mathbb Q),$$

with only finite values included. These statements require proofs at every parameter; checking a large interval of integers would not suffice.

## Earlier results and the added theorem

[Kishi–Yamada, *Construction of families of dihedral quintic polynomials*, Math. J. Okayama Univ. 66 (2024), 63–69](https://www.math.okayama-u.ac.jp/mjou/mjou66/_04_kishi.pdf), Theorem 1, constructs the two families and assumes irreducibility when determining their groups. Remark 2 records invariance of the splitting field under the additional scaling parameter. The article's [publisher repository](https://ousar.lib.okayama-u.ac.jp/en/journal/mjou/66/1/article/66001) supplies DOI 10.18926/mjou/66001 and the January 2024 publication date.

[Komatsu, *Generator of the quadratic subextension of an odd dihedral extension*, Math. J. Okayama Univ. 68 (2026), 1–12](https://www.math.okayama-u.ac.jp/mjou/mjou68/_01_Komatsu.pdf), Propositions 3.1 and 3.3, gives the discriminants and quadratic characters. Corollary 3.2 proves that every irreducible rational specialization of the first family has group $D_5$. Corollary 3.4 and Lemma 3.5 distinguish $D_5$ from $C_5$ in the second family, again assuming irreducibility. Those source theorems do not classify all integral irreducible parameters.

The companion supplies that missing all-integral classification, together with the first rational reducible-locus parametrization. Targeted primary-source searches and comparison of both papers located no earlier proof of these exact additions as of 6 December 2026. This is a bounded priority statement, not an assertion that every possible prior publication has been excluded.

## Checks of the reduction

### Rational reducible locus

Every proper nontransitive subgroup of $D_5$ fixes a vertex in the degree-five action. Thus a separable quintic whose group is contained in $D_5$ is reducible exactly when it has a rational root. The rational functions $B(t)$ and $R(t)$ in Chapter 36 satisfy $f_1(R(t))=0$ identically; the replay checks this in $\mathbb Q(t)$.

The degree-five rational map $B$ and generic irreducibility imply $\mathbb Q(B,R)=\mathbb Q(t)$. The rational parametrization is therefore the smooth projective root cover, not merely a collection of examples. Every rational root above a separable rational parameter lifts to a rational parameter $t$. The singular rational values are checked separately: $B(0)=-2$ and $B(3)=-5/2$.

### First family: finitely many exact Thue equations

For coprime $u,v$, write $t=u/v$ and $M=v^5D(u/v)$. Integrality gives

$$M\mid25u^2(u-v)^2v.$$

The residues at $u=0$, $u=v$ and $v=0$ force all prime divisors of $M$ to lie in $\{2,3,5\}$. The separate valuation arguments bound their exponents by $4,2,2$, respectively. Hence only the 90 signed equations

$$M=\pm2^i3^j5^k,\qquad 0\le i\le4,\quad 0\le j,k\le2$$

need be solved. The primitive solutions with integral $B(t)$ yield exactly $t=0,1,\infty$, all with $b=-2$. The local bounds, including the cases $2\mid v$ and $2^k\mid(u-v)$, have been checked individually; there is no assumption of a bound on the height of $t$.

### Second family: all 90 twists

Put $P=b^2+b-1$. For $p\mid P$ outside $5,11$, the Newton polygon has one edge from $(0,2v_p(P))$ to $(5,0)$. If $5\nmid v_p(P)$, every nonconstant factor must have degree divisible by five. Thus reducibility forces all those valuations to be multiples of five.

The ring of integers of $\mathbb Q(\sqrt5)$ is $\mathbb Z[\phi]$, where $\phi=(1+\sqrt5)/2$; it is a principal ideal domain with unit group $\{\pm\phi^j\}$. The norm factorization $P=N(b+\phi)$, the conjugate gcd dividing $\sqrt5$, and $11=(3+\phi)(4-\phi)$ reduce a putatively reducible parameter to

$$b+\phi=\phi^u(\sqrt5)^e\pi^j(s+t\phi)^5,$$

where $0\le u,j\le4$, $e\in\{0,1\}$ and $\pi\in\{3+\phi,4-\phi\}$, counting the $j=0$ choice once. These are precisely 90 twists. Equating the coefficient of $\phi$ to one gives an exhaustive finite list of Thue equations. When the leading coefficient vanishes, the remaining equation has $t\mid1$ and is treated directly. Reducible forms in this list are allowed by PARI's documented `thueinit` interface; they are not silently discarded.

The complete candidate list is

$$-37,-8,-4,-3,-2,-1,0,1,2,3,7,36.$$

Exact factorization leaves only $0,2$ reducible. The remaining integral parameters have $D_5$, since $q_2=-5(b-2)(3b-10)$ is negative outside $[2,10/3]$, and the sole interior integer $b=3$ gives the nonsquare $q_2=5$.

## Actual unconditional replay

The archived `review/arithmetic/verify_kishi_yamada.gp` was run on 6 December 2026 with PARI/GP 2.19.1, using its existing flag `1` in every `thueinit` call. The [official reference entries](https://pari.math.u-bordeaux.fr/dochtml/html/Polynomials_and_power_series.html) state that nonzero flag makes the computation unconditional; nonmonic and reducible inputs are supported. This is not the conditional flag-zero mode.

The replay completed successfully and produced:

```
First family: [[-2, 0], [-2, 1], [-2, "infinity"]]
Second family: 90 twists; candidates [-37, -8, -4, -3, -2, -1, 0, 1, 2, 3, 7, 36]; reducible [0, 2]
```

The captured log is `kishi-yamada-replay.log`. It was inspected for PARI errors in addition to checking process completion and both expected terminal results. The only message was the harmless stack-size update printed at initialization. No assertion here is based solely on an untested program or a process exit code.
