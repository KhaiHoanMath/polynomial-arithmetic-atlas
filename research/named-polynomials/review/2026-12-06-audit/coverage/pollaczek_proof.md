# Generic Pollaczek and associated Pollaczek polynomials

Let $n\ge1$. The type 2 Pollaczek polynomial has independent parameters $\lambda,a,b$; the type 3, or associated Pollaczek, polynomial has the additional independent parameter $c$. These are the families of DLMF §18.35, distinct from the Meixner–Pollaczek family. We use their monic normalizations $Q_n^{(\lambda)}(X;a,b,c)$.

**Theorem.** The type 2 polynomial is irreducible with Galois group $S_n$ over both $\mathbb Q(\lambda,a,b)$ and $\overline{\mathbb Q}(\lambda,a,b)$. The type 3 polynomial has the same conclusions over the corresponding fields with $c$ adjoined. The statement concerns independent parameters; it does not assert the result for every numerical specialization.

## Proof

DLMF (18.35.2_2)–(18.35.2_4), or the original recurrence in Charris–Ismail–Monsalve (5.35), gives
\[
 Q_{j+1}=(X-d_j)Q_j-e_jQ_{j-1},\qquad Q_{-1}=0,\quad Q_0=1,
\]
where
\[
 d_j=-\frac{b}{j+c+\lambda+a},\qquad
 e_j=\frac{(j+c)(j+c+2\lambda-1)}
 {4(j+c+\lambda+a-1)(j+c+\lambda+a)}.
\]
The term $e_0Q_{-1}$ is immaterial. Type 2 is exactly $c=0$, a regular specialization of the monic recurrence over the generic remaining parameters.

For type 2, put
\[
 a=t^{-1}-\lambda,\qquad b=t^{-1},\qquad X=-1+tY,
 \qquad R_j(Y)=t^{-j}Q_j(-1+tY;\lambda,t^{-1}-\lambda,t^{-1},0).
\]
The transformed monic recurrence has coefficients
\[
 \widetilde d_j=\frac{d_j+1}{t}=\frac{j}{1+jt},\qquad
 \widetilde e_j=\frac{e_j}{t^2}
 =\frac{j(j+2\lambda-1)}{4(1+(j-1)t)(1+jt)}.
\]
They are regular at $t=0$, so induction proves the same for every coefficient of every $R_j$. At $t=0$ the recurrence becomes
\[
 R_{j+1}=(Y-j)R_j-\frac{j(j+2\lambda-1)}4R_{j-1}.
\]
Writing $\widehat L_n^{(\alpha)}=(-1)^n n!L_n^{(\alpha)}$ for monic Laguerre, this uniquely identifies the limit as
\[
 R_n(Y)\big|_{t=0}
 =2^{-n}\widehat L_n^{(2\lambda-1)}(2Y+2\lambda).
 \tag{1}
\]
The parameter $2\lambda-1$ is independent, and the affine change of variable is invertible. Generic Laguerre has geometric group $S_n$, as recalled below. The polynomial in (1) is therefore separable with group $S_n$ over $\overline{\mathbb Q}(\lambda)$.

For clarity, the specialization is performed in two regular steps: first restrict to $b=\lambda+a$, then write $b=t^{-1}$ and make the invertible affine change of variable. The discriminant on the restricted family is nonzero because its normalized limit is separable. A separable specialization embeds its Galois group in the generic group: over the ring where the monic coefficients and discriminant are regular units, the finite étale cover ordering the roots pulls back to the specialized base, whose monodromy is a subgroup. Applying this first at $t=0$, then to the parameter restriction, shows that the type 2 geometric group contains $S_n$. It is a subgroup of $S_n$, so equality follows. Specializing the type 3 family regularly at $c=0$ proves the same conclusion there. The arithmetic groups contain their geometric groups and lie in $S_n$, so they also equal $S_n$. Transitivity proves irreducibility. $\square$

## The generic Laguerre fact used in the proof

Over an algebraically closed characteristic-zero constant field, the monic degree-$n$ Laguerre polynomial with independent parameter $\alpha$ has group $S_n$. One short proof uses the identity
\[
 L_n^{(-k)}(X)=(-X)^k\frac{(n-k)!}{n!}L_{n-k}^{(k)}(X)
 \qquad(1\le k\le n).
\]
The nonzero factor has distinct positive roots, and its constant term is nonzero. The constant term of $L_n^{(\alpha)}$ is $(\alpha+1)_n/n!$, which vanishes simply at $\alpha=-k$. Hensel lifting therefore gives an Eisenstein degree-$k$ zero cluster at this divisor; in characteristic zero its inertia is a $k$-cycle fixing the other roots. For $n\ge3$, take $k=n,n-1,2$. The $n$-cycle gives transitivity, the $(n-1)$-cycle makes a point stabilizer transitive on the remaining roots, and the transposition then gives $S_n$. For $n=2$ use $k=2$; degree one is immediate. The polynomial identity follows directly from the terminating Laguerre formula, DLMF (18.5.12), and the root statement is the usual Laguerre orthogonality for $k>-1$.

## Exact sources

- NIST Digital Library of Mathematical Functions, [§18.35](https://dlmf.nist.gov/18.35), (18.35.0_5), (18.35.2), (18.35.2_2)–(18.35.2_4), and the paragraph after (18.35.2_5). These identify the three named types, their monic normalization and recurrence, and the associated-family terminology. The type 1 restriction $\lambda=1/2,c=0$ is not part of the independent-parameter theorem above.
- J. A. Charris, M. E. H. Ismail and S. Monsalve, *On sieved orthogonal polynomials. X. General blocks of recurrence relations*, Pacific Journal of Mathematics **163**(2) (1994), 237–267, [publisher PDF](https://msp.org/pjm/1994/163-2/pjm-v163-n2-p03-s.pdf), §5, (5.35), printed p.257. This primary paper states the associated Pollaczek recurrence and identifies $c=0$ with ordinary Pollaczek.
- NIST DLMF, [§18.5, (18.5.12)](https://dlmf.nist.gov/18.5.E12), for the terminating Laguerre formula; [§18.3](https://dlmf.nist.gov/18.3), for Laguerre orthogonality.

The cited sources supply the defining recurrences and identities. The Galois deductions and the explicit regular limit (1) are proved here; no source is credited with an unlocated Galois theorem.
