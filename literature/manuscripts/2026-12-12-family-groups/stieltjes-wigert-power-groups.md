# Stieltjes–Wigert: complete residual and whole-polynomial power groups

<span id="stieltjes-wigert-power-groups-theorem"></span>

## Definition and scope

Let \(q\) be transcendental, \(n=2m+\delta\), \(m\ge1\),
\(\delta\in\{0,1\}\), and \(u\ge1\). Define
\[
\mathcal S_n(T;q)=\sum_{k=0}^n(-1)^kq^{k^2}{n\brack k}_qT^k,
\qquad
B_n(T;q)=\mathcal S_n(T;q)/(T-q^{-n})^\delta.
\]
Put \(W_m=C_2^m\rtimes S_m\), \(U_u=(\mathbb Z/u\mathbb Z)^\times\).
The polynomial variable is \(X\), and the geometric and arithmetic
fields are \(\mathbb C(q)\) and \(\mathbb Q(q)\).
### Stieltjes–Wigert residual

Put \(g=\gcd(u,2n)\) and \(e=u/g\). The exact groups of
\(B_n(X^u;q)\) are

\[
\boxed{G^{\rm geom}=(C_u^m\times C_e)\rtimes W_m,}
\tag{1.3}
\]

\[
\boxed{G^{\rm arith}=(C_u^m\times C_e)
\rtimes(W_m\times U_u).}
\tag{1.4}
\]

On a normal-subgroup coordinate \((t_1,\ldots,t_m,v)\), a flip in
pair \(i\) sends \(t_i\) to \(gv-t_i\), leaving the other coordinates
and \(v\) fixed. Pair permutations permute the \(t_i\), and \(U_u\)
scales every coordinate. Its action on \(C_e\) is reduction modulo
\(e\). The constants are exactly \(\mathbb Q(\zeta_u)\), and the
orders are \(u^m e2^m m!\) and this number times \(\varphi(u)\).

The explicit root permutations are

\[
\begin{aligned}
(i,0,j)&\longmapsto(\pi(i),\epsilon_i,hj+t_i),\\
(i,1,j)&\longmapsto(\pi(i),1-\epsilon_i,hj+gv-t_i),
\end{aligned}
\tag{1.5}
\]

where \(v\pmod e\) is independent of the other choices.

This residual is irreducible over \(\mathbb C(q)\) and
\(\mathbb Q(q)\) for every \(n\ge2,u\ge1\). The actions displayed
above are transitive and determine the groups completely.


## 2. Forced factors and the exact joint field

For the odd Stieltjes–Wigert polynomial, put
\(g_0=\gcd(u,n)\), \(e_0=u/g_0\). Its full rational factorization is

\[
\mathcal S_n(X^u;q)=q^{-n}
\left(\prod_{d\mid g_0}\Phi_d(q^{n/g_0}X^{u/g_0})\right)
B_n(X^u;q).
\tag{2.4}
\]

Every displayed factor is irreducible and the factors are distinct.
Its joint geometric splitting group is

\[
(C_u^m\times C_{e_0})\rtimes W_m.
\tag{2.5}
\]

The flip in pair \(i\) now sends \(t_i\) to \(2g_0v-t_i\), with
\(v\pmod{e_0}\). The arithmetic extension is by \(U_u\), scaling
all coordinates; its constants are exactly \(\mathbb Q(\zeta_u)\).
In (1.5) replace \(gv\) by \(2g_0v\), and add on the forced roots

\[
j\longmapsto hj+g_0v\pmod u.
\tag{2.6}
\]

These are joint groups, including the actual intersection of the
binomial and residual splitting fields. The geometric order in (2.5)
is \(u^m e_0 2^m m!\), and the arithmetic order multiplies this by
\(\varphi(u)\).

## 3. Deriving the Stieltjes–Wigert groups

Write \(\mathcal R_n(T;q)=\sum_k{n\brack k}_qT^k\) for the Rogers–Szegő polynomial and let \(\alpha_i,\alpha_i^{-1}\) be its residual pairs. Gaussian inversion gives the exact identity

\[
\mathcal S_n(T;q)=\mathcal R_n(-q^nT;q^{-1}).
\tag{9.1}
\]

Thus its selected residual roots can be written

\[
t_i=-q^{-n}\alpha_i(q^{-1}),
\]

and their reciprocal partners are \(q^{-2n}/t_i\). [the joint Rogers–Szegő Kummer theorem](rogers-szego-power-groups.html#all-kummer-exponents-jointly-with-the-parameter), with
parameter inverted, shows that \(t_1,\ldots,t_m,q\) are jointly
Kummer-independent at every exponent. Multiplication by the constant
\(-1\) is irrelevant over algebraically closed constants, and the
exponent change from \(\alpha_i\) to \(q^{-n}\alpha_i\) is unimodular
when \(q\) is included.

Choose \(x_i^u=t_i\) and choose

\[
c^e=q^{-2n/g},\qquad e=u/g,\quad g=\gcd(u,2n).
\]

Then \(c^u=q^{-2n}\), and all residual roots are
\(\zeta_u^j x_i\) and \(\zeta_u^j c/x_i\). Joint independence gives
degree \(u^m e\) over the baseline field: it is also the image degree
from adjoining all \(u\)th roots of \(t_i,q\), whose restriction
kernel has size \(g\). The pair-flip lift \(x_i\leftrightarrow c/x_i\)
fixes \(c\); its conjugation on rotations is exactly
\(t_i\mapsto gv-t_i\) in the additive notation of (1.3).

This proves the full geometric group. The arithmetic root action is
bounded by (1.4), and the splitting field contains \(\zeta_u\); the
same degree argument gives equality and constant field
\(\mathbb Q(\zeta_u)\). In particular the minus sign in (9.1) does
not introduce an extra constant quadratic extension.

For odd \(n\), choose the forced root \(\gamma\) with

\[
\gamma^{e_0}=q^{-n/g_0},\qquad
e_0=u/g_0,\quad g_0=\gcd(u,n).
\]

Then \(\gamma^u=q^{-n}\), the common pair product can be chosen as
\(c=\gamma^2\), and joint independence gives degree \(u^m e_0\).
The flips \(x_i\leftrightarrow\gamma^2/x_i\) yield the action in
(2.5), and direct application to the roots gives (2.6). This proves
the exact joint splitting group.

The cyclotomic factors in (2.4) are irreducible because the exponent
vector \((u/g_0,n/g_0)\) is primitive. More explicitly, a root
\(\theta\) of the factor indexed by \(d\) contains the primitive
\(d\)th root \(q^{n/g_0}\theta^{u/g_0}\); over that cyclotomic
constant field the remaining binomial has degree \(u/g_0\), by its
valuation at \(q=0\). Its total degree is therefore
\((u/g_0)\varphi(d)\), the degree of the displayed factor.

## 4. Dependencies and primary sources

The complete root-relation calculation is proved in the
[Rogers–Szegő family note](rogers-szego-power-groups.html). Gaussian
inversion (9.1) and the independent parameter radical give the exact
Stieltjes–Wigert groups above. The normalization is the Stieltjes–Wigert
system of [DLMF §18.27(vi)](https://dlmf.nist.gov/18.27#vi).
The joint fields are computed explicitly; no disjointness of the
residual and binomial splitting fields is assumed.

## Unit and degree-one boundaries

For \(n=0\) the raw polynomial is 1. For \(n=1\) the residual is a unit,
and the raw polynomial is \(1-qX^u\). Its geometric group is \(C_u\),
its arithmetic group is \(C_u\rtimes U_u\), and its constant field is
\(\mathbb Q(\zeta_u)\).
