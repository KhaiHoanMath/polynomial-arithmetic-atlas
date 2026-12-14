# Independent review of the Littlewood factor-reversal argument

Reviewed 14 December 2026. Source: the uploaded manuscript
“Irreducibility and symmetric Galois groups of random Littlewood
polynomials”, section “Factor reversals and irreducibility”
(attachment lines 533–1007).

## Conclusion and scope

I found no gap in the complete balanced-factor argument or its combination
with the published small-factor theorem. It proves, without a zero-free
strip assumption, that the monic polynomial with independent uniform
sign coefficients satisfies

\[
\mathbb P(F_n\text{ reducible over }\mathbb Q)=O(n^{-c})
\]

for some absolute \(c>0\), along all integer degrees.

This review concerns the irreducibility engine. The later inertia and
primitivity arguments for the full symmetric Galois group require their
own review; this supplement does not certify them.

## 1. Counting lift pairs is legitimate

Fix a monic factorization \(\Sigma_n=ab\) over \(\mathbb F_2\), with
degrees \(d,e>0\). Since \(a(0)=b(0)=1\), the \(2^d2^e=2^n\) choices
of the second coefficient bits give the complete monic lift space
modulo four. Each pair determines exactly one monic Littlewood
polynomial, because each nonleading odd residue has a unique sign
representative.

Every actual integral factorization supplies at least one lift pair.
One pair cannot represent two different sign polynomials. Consequently
the number of qualifying polynomials is bounded by the number of
qualifying pairs, even when several pairs give the same polynomial.
Both denominators are \(2^n\). No unjustified push-forward uniformity
assumption is used.

For an integral factorization, the normalization
\(Q=B(0)AB^*\) has leading coefficient one and constant coefficient
\(F(0)\). The identity \(QQ^*=FF^*\) is exact because \(B(0)^2=1\);
its middle coefficient gives \(\sum Q_i^2=n+1\). In particular, the
argument correctly permits zero, even, and large odd coefficients
of \(Q\); it never assumes \(Q\) is itself Littlewood.

## 2. The code image and its dual

At the even positions \(E\) of \(q=ab^*\), the normalized reversal's
second bits are an affine map. The normalization term
\((B_1)_0q\) vanishes on \(E\), so their linear part is the projection of

\[
L(A_1,B_1)=b^*A_1+aB_1^*.
\]

Here \(B_1^*\) must be reversed in the *formal degree \(e\)*, and the
manuscript does this. It has zero constant coefficient, not necessarily
zero leading coefficient. With \(H=\gcd(a,b^*)\), \(h=\deg H\), the
kernel is exactly

\[
A_1=(a/H)C,\qquad B_1^*=(b^*/H)C,\qquad
\deg C<h,\quad C(0)=0.
\]

The final condition is forced by the zero constant coefficient of
\(B_1^*\), since all constant coefficients of \(a,b,H\) are one.
If \(E\ne\varnothing\), then \(h\ge1\): \(h=0\), together with
\(ab=a^*b^*\), would imply \(a=a^*\), then \(b=b^*\), hence
\(q=\Sigma_n\). Thus the kernel dimension is \(h-1\) and the image
dimension is \(n-h+1\).

The image consists of all polynomials of degree less than
\(N=n+1\) divisible by \(H\), so it is exactly the cyclic code
\(\mathcal C=(H)\) modulo \(X^N-1\). The inclusions
\(H\mid a\) and \(H^*\mid b\) give \(HH^*\mid\Sigma_n\), including
all multiplicities. Therefore

\[
\mathcal C^\perp=((X^N-1)/H^*)\subseteq\mathcal C.
\]

Repeated factors of \(X^N-1\) cause no exception: the Euclidean dual
identity follows by orthogonality against every cyclic shift, or by
the standard polynomial annihilator computation, and uses no
squarefreeness.

If \(V\) is the projection to \(E\), each vector of \(V^\perp\),
extended by zero outside \(E\), belongs to \(\mathcal C^\perp\).
Two such extensions are orthogonal since
\(\mathcal C^\perp\subseteq\mathcal C\). This proves the
self-orthogonality of \(V^\perp\), the exact property needed in the
weight estimate.

## 3. The moment and large-\(z\) estimates

For \(D=V^\perp\), the finite Fourier identity bounds the moment in
any affine coset by the zero-coset expression with the unsigned weight
enumerator. A systematic generator \([I_k\mid A]\) of the
self-orthogonal code satisfies \(AA^{\mathsf T}=I_k\).
Thus \(x\mapsto xA\) is injective. Cauchy–Schwarz gives

\[
\sum_{x\in\mathbb F_2^k}u^{\operatorname{wt}x+\operatorname{wt}(xA)}
\le (1+u^2)^{N_E/2},\qquad N_E=|E|.
\]

Substitution \(u=(1-t)/(1+t)\) gives the stated
\(((1+t^2)/2)^{N_E/2}\) moment bound. Markov's inequality with
\(t^2=a/(1-a)\) gives
\(\exp[-N_E(\log2-h(a))/2]\). The endpoint \(a=0\) follows by a
limit.

The norm identity forces \(\operatorname{wt}Z\le z/4\):
the \(N-z\) odd entries already use that much of the norm, while an
even coefficient congruent to two modulo four contributes at least four.
The exponent
\(\kappa=(\log2-h(1/4))/2>0.0654\) is therefore correct.

## 4. Exceptional coefficients and conditional autocorrelations

The excess-energy identity is

\[
\sum_{i\in E}Q_i^2+
\sum_{i\notin E}(Q_i^2-1)=z.
\]

Every odd coefficient of absolute value at least three costs at least
eight. Thus \(|J|\le z/8\). The exponential weighting bounds the
integer assignments for fixed \(J\) by \(e^{2z}\); the binomial
partial-sum bound contributes
\(\exp[(z/8)\log(8eN/z)]\). The separate handling of \(z=0\) and
\(\lfloor z/8\rfloor=0\) is correct.

For each prescribed exceptional data set, the proof works in the
original uniform lift space. It does **not** condition on those data
being realized. At unexceptional positions it assigns the unique sign
with the prescribed odd residue; at exceptional positions it uses
the fixed integer, while imposing no residue requirement. This only
enlarges the counted set.

At step \(k\), the four new bits are distinct because \(2k<d,e\).
Their contributions to the four relevant second digits are
\((x+y,u+v,x+v,u+y)\), a rank-three map whose sole relation is the
sum of all four coordinates. Every other coefficient term depends
on previously exposed outer bits or the prescribed exceptional data.

The necessary coefficient equation of \(TT^*=FF^*\) therefore has
a previously measurable right side. At a tested step its left side
is the sum of four signs with fixed product. Its largest atom is
exactly \(6/8=3/4\). All preceding tests are measurable before the
next four bits are exposed, so iterative conditioning preserves this
factor. No independence between the autocorrelation equations is
assumed. Since the pairs \(\{k,n-k\}\) are disjoint, at most
\(|E\cup J|\le9z/8\) steps are discarded.

This proves the stated robust bound after the union over exceptional
data. It also handles reciprocal reduction splits and \(z=0\);
neither case needs a nonexistent nonreciprocal coefficient.

## 5. The divisor union and final irreducibility deduction

For any degree-\(n\) polynomial over \(\mathbb F_2\), small-degree
irreducibles contribute \(O(\sqrt n\log n)\) to the logarithm of its
divisor count if the cutoff is
\(\lfloor\frac12\log_2n\rfloor\). Larger irreducibles contribute
\(O(n/\log n)\). These bounds include repeated factors, giving
\(\tau(\Sigma_n)=\exp(O(n/\log n))\).

For balanced degrees, the number of exposure steps is at least
\(\theta n/2-1\). A sufficiently small fixed threshold
\(z=\eta N\) makes the robust estimate exponentially small below
that threshold, while the energy estimate is exponentially small
above it. The subexponential number of reduction splits is absorbed.
All constants depend only on the fixed balance parameter \(\theta\).

The last external step was checked in the author's primary PDF of
Bary-Soroker–Koukoulopoulos–Kozma, *Irreducibility of random
polynomials: general measures*, Theorem 2, printed page 3:

<https://dms.umontreal.ca/~koukoulo/documents/publications/irreducible.pdf>

Its support and nonconcentration hypotheses apply with \(H=4\),
\(\varepsilon=1/2\). The condition \(a_0\ne0\) is automatic for signs.
It excludes nonconstant factors of degree at most \(\theta n\)
with error \(O(n^{-c})\). Outside that event any reducible monic
polynomial has a balanced factorization, so the exponential
balanced-factor bound completes the all-degree irreducibility proof.

## Attribution and limits

Kogler's primary preprint was also inspected:
<https://arxiv.org/pdf/2609.26771v2>, especially Proposition 2.1.
It treats the zero-one model. The sign-polynomial conclusion here
does not follow merely by quoting that proposition: the new
code/energy argument and treatment of non-sign reversal coefficients
are substantive additions, and the manuscript supplies their proofs.

This supplement is a written proof audit, not a Lean certification,
and it does not establish historical priority for the sign result.
The independent finite linear-algebra checks performed elsewhere in
this integration are supplementary evidence, not the source of the
asymptotic theorem.
