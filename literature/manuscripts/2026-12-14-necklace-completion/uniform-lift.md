## Uniform factor reversal and Laurent lifting {#necklace-2pq-lift}

Let \(p>q\ge5\) be distinct odd primes. Put

\[
P_{2pq}(X)=X^{2pq}-X^{pq}-X^{2p}-X^{2q}+X^p+X^q+X^2-X,
\qquad F_s(X)=P_{2pq}(X^s)/X^s.
\]

The index \(s\ge1\) is arbitrary. Write

\[
N=s(2pq-1),\qquad B=s(4p-1).
\]

For a Laurent polynomial \(A\), let \(A^\iota\) mean simultaneous inversion of every variable. For a monic integer polynomial \(A\) of degree \(d\) and constant coefficient \(a_0\in\{\pm1\}\), its **monic reversal** is

\[
A^\#(X)=a_0X^dA(X^{-1}).
\]

It is monic, has constant coefficient \(a_0\), and satisfies \(A^\#(A^\#)^\iota=AA^\iota\).

### Analytic conclusions

**Theorem L1.** If \(q\ge131\), then, for every \(s\ge1\), every monic \(G\in\mathbb Z[X]\) of degree \(N\) and constant coefficient \(-1\) satisfying

\[
GG^\iota=F_sF_s^\iota
\tag{L1}
\]

is \(F_s\) or \(F_s^\#\).

**Theorem L2.** If \(q\ge67\), the same conclusion holds for \(s=1\).

Consequently, in the respective ranges, \(F_s\) has exactly one nonreciprocal irreducible factor over \(\mathbb Q\), and that factor occurs once. Here an irreducible factor is called nonreciprocal when it is not associated to its reversal. Reciprocal irreducible factors are not ruled out by this conclusion alone.

To justify the consequence without an additional hypothesis, factor \(F_s\) into monic irreducible integer polynomials. All constant coefficients are \(\pm1\). For every two-element reversal orbit \(\{A,A^\#\}\), let \(m\) be the total multiplicity in that orbit. Reversing arbitrary submultisets produces all \(m+1\) distributions of these factors, independently for different orbits. If the total number of nonreciprocal factors, counted with multiplicity, were at least two, these choices would produce at least three distinct monic integer polynomials satisfying (L1), contrary to the theorem. There is at least one such factor: the first gap in the support of \(F_s\) is \(s\), while its last gap is \(spq\), so its support is not invariant under reflection. A product of reciprocal factors would be reciprocal.

If a separate inverse-pair exclusion proves that every reciprocal factor of \(F_s\) is cyclotomic, its complete noncyclotomic residual is therefore irreducible and occurs once.

### The eight labels and the support bound

The eight coefficients of \(F_s\) are \(\pm1\); its constant coefficient is \(-1\), and its leading coefficient is \(1\). Taking the coefficient of \(X^0\) in (L1) gives

\[
\sum_i G_i^2=8.
\tag{L2}
\]

Thus \(G\) has at most eight nonzero coefficients, including its two endpoints. There are at most six unknown interior support positions.

Double all support positions, so that we work with \(F_s(X^2)\) and \(G(X^2)\). Every support position of \(F_s(X^2)\) has the integer label \((b,c)\) representing \(b+cN\):

| Exponent before subtracting \(s\) | Position in \(F_s(X^2)\) | Label \((b,c)\) |
|---|---:|---:|
| \(sd\), \(d\in\{1,2,q,2q,p,2p\}\) | \(2s(d-1)\) | \((2s(d-1),0)\) |
| \(spq\) | \(2s(pq-1)\) | \((-s,1)\) |
| \(2spq\) | \(2s(2pq-1)=2N\) | \((0,2)\) |

These are eight distinct positions. The endpoints have labels \((0,0)\), \((0,2)\). The first coordinates range from \(-s\) to \(s(4p-2)\), so every first-coordinate difference has absolute value at most \(B=s(4p-1)\).

If two differences between positions of \(F_s(X^2)\) are equal as integers, the difference between their first-coordinate differences has absolute value at most \(2B\). If \(N>2B\), equality

\[
b_1+c_1N=b_2+c_2N
\]

therefore forces \(b_1=b_2\) and \(c_1=c_2\). Thus equal integer distances in this support have equal labels in both coordinates.

### The matching system includes cancellations

Write \(z_1,\ldots,z_k\) for the interior positions in the support of \(G(X^2)\), with \(k\le6\). Its endpoints are fixed at \(0\) and \(2N\).

Partition all ordered pairs of support positions \(z_i<z_j\) by their positive distance \(z_j-z_i\). In each class choose a representative pair. For each other pair in that class, impose equality of its distance with the representative distance. These are **comparison equations**.

In the doubled identity, the coefficient of a positive lag is the sum of the signed coefficient products over that distance class. If this coefficient is nonzero, (L1) implies that the same positive distance occurs among the support differences of \(F_s(X^2)\). Choose one such pair in \(F_s(X^2)\) and equate the representative distance to its label \(b+cN\). These are **matching equations**. Classes whose signed sum vanishes require no matching equation.

After moving the endpoint contributions to the right, the equations form

\[
Az=b+Nc,
\tag{L3}
\]

with integral \(A,b,c\). In every matching row, \(A\) is an edge-incidence row with the two endpoint columns removed, and \(|b_i|\le B\). In every comparison row, \(A\) is the difference of two such incidence rows and \(b_i=0\).

The contribution of the endpoint \(2N\) affects only \(c\), not \(b\). The actual integer support of \(G(X^2)\) is a solution of (L3).

The reason for using comparison equations even for a zero-sum distance class is that its monomials must remain at one common lifted distance. Otherwise cancellations that hold after one-variable specialization would not be justified before specialization.

### A circuit bound splits the two coordinates

An edge-incidence row has one entry \(1\), one entry \(-1\), and zero elsewhere before columns are removed. Every square subdeterminant of an edge-incidence matrix is \(0,1\), or \(-1\). One elementary proof is induction on its order: a column with at most one nonzero entry permits expansion; if every column has at least two, the square submatrix has exactly two entries in every row and column, and its row sum is zero, so the determinant vanishes. The same conclusion holds after removing arbitrary columns.

Take a minimal dependent set of \(r+1\) rows of \(A\), where \(r\le k\le6\), and choose \(r\) columns on which its rank is \(r\). The signed maximal minors yield an integral nonzero dependence vector \(w\) on those rows. Because the original row dependence is minimal, this is a multiple of its unique dependence and holds on every column of \(A\).

Suppose \(t\) of these rows are matching rows. Deleting a matching row leaves \(r-t+1\) comparison rows. Expanding each comparison row as a difference of two incidence rows bounds that cofactor by

\[
2^{r-t+1}.
\]

Only matching rows contribute to \(w\cdot b\). Hence, if \(t\ge1\),

\[
|w\cdot b|\le t2^{r-t+1}B\le2^rB\le64B.
\tag{L4}
\]

The middle inequality follows from \(t\le2^{t-1}\). If \(t=0\), the left side is zero. This also covers zero rows: a minimal dependence of rank zero has one row, and the usual empty determinant is \(1\).

Multiplying (L3) by \(w\) gives

\[
w\cdot b+N(w\cdot c)=0.
\]

Both terms in parentheses are integers. If \(N>64B\), (L4) implies \(w\cdot b=w\cdot c=0\). Minimal row dependences span the left kernel: subtract a dependence supported on a minimal dependent subset and continue by induction on support size. Thus every rational left-kernel vector annihilates \(b\) and \(c\), so both systems

\[
Aa=b,\qquad Ad=c
\tag{L5}
\]

are consistent over \(\mathbb Q\).

For \(q\ge131\),

\[
N-64B=s\bigl(2p(q-128)+63\bigr)>0,
\]

so the required bound holds, uniformly in \(p\) and \(s\).

### Construction and verification of the Laurent lift

Choose pivot and free coordinates for \(A\). Choose particular solutions \(a,d\) of (L5) whose free coordinates are zero. Choose a rational kernel basis \(k_1,\ldots,k_h\) having the identity matrix in its free coordinates. Since the actual support vector \(z\) is integral, it has the representation

\[
z=a+Nd+\sum_{j=1}^h t_jk_j,
\qquad t_j\in\mathbb Z,
\tag{L6}
\]

where \(t_j\) are its free coordinates.

Choose a positive integer \(D\) clearing all denominators of \(a,d,k_j\). In the rational Laurent polynomial ring

\[
\mathcal L=\mathbb Q[U^{\pm1},V^{\pm1},Z_1^{\pm1},\ldots,Z_h^{\pm1}],
\]

lift the monomial at the interior position \(z_i\) of \(G(X^2)\) to

\[
U^{Da_i}V^{Dd_i}\prod_{j=1}^hZ_j^{D(k_j)_i}.
\]

Lift its endpoints to \(1\) and \(V^{2D}\), retaining every coefficient. This defines \(\widetilde G\). Lift a term of \(F_s(X^2)\) with label \((b,c)\) to \(U^{Db}V^{Dc}\), retaining its coefficient; this defines \(\widetilde F\).

The homomorphism

\[
U\longmapsto X,\qquad V\longmapsto X^N,\qquad Z_j\longmapsto X^{t_j}
\tag{L7}
\]

sends these polynomials to \(G(X^{2D})\) and \(F_s(X^{2D})\). In particular, distinct original support positions cannot merge in the lift: merged Laurent monomials would specialize to equal powers of \(X\).

All comparisons and matchings hold in every lifted coordinate by (L5) and the kernel equations. Consequently:

1. Every distance class within \(G(X^2)\) lifts to one Laurent distance.
2. Every class whose signed sum is nonzero has the same Laurent distance as the corresponding class of \(F_s(X^2)\).
3. Every zero-sum class still sums to zero after lifting.
4. Distinct integer distance classes cannot merge, by specialization (L7).
5. Equal distances in \(F_s(X^2)\) already have equal two-coordinate labels, because \(N>2B\).

The constant autocorrelation coefficient is preserved by (L2); negative distances follow by inversion. This proves the exact Laurent identity

\[
\widetilde G\widetilde G^\iota=\widetilde F\widetilde F^\iota.
\tag{L8}
\]

This verification accounts for all signed cancellations. It does not assume that the support differences are collision-free.

### An elementary absolute-irreducibility lemma

Define

\[
A(X)=X^{2p}-X^p+X^{2q}-X^q-X^2+X,
\qquad H(T,X)=T^2-T-A(X).
\]

**Lemma.** For every pair of positive integers \(r,t\), the polynomial

\[
H(Y^t,X^r)=Y^{2t}-Y^t-A(X^r)
\tag{L9}
\]

is irreducible over \(\mathbb C\).

#### First step: \(H(T,X^r)\) is absolutely irreducible

If this monic quadratic in \(T\) were reducible over \(\mathbb C(X)\), it would have a root \(h\in\mathbb C(X)\). A finite pole of \(h\) would give a pole of twice that order in \(h^2-h\), impossible because \(A(X^r)\) is polynomial. Thus \(h\in\mathbb C[X]\).

Its degree is \(pr\) and its leading coefficient is \(\pm1\). Comparing coefficients from degree \(2pr-1\) down to degree \(pr\) determines every remaining coefficient successively and rationally. Hence \(h\in\mathbb Q[X]\). In fact \(h\in\mathbb Z[X]\): if \(h=J/d\), with \(J\in\mathbb Z[X]\), \(d>0\), and no prime dividing both \(d\) and all coefficients of \(J\), then

\[
J^2-dJ=d^2A(X^r).
\]

Reducing modulo a prime dividing \(d\) would give \(J^2=0\) in a polynomial ring over a field and would force every coefficient of \(J\) to be divisible by that prime, a contradiction.

Put \(R=X^{pr}+X^{qr}+X^r\). Reduction modulo \(2\) gives

\[
\bar h^2+\bar h=R^2+R.
\]

The domain \(\mathbb F_2[X]\) has only the two solutions \(u=0,1\) of \(u^2+u=0\). Hence

\[
h=R+\varepsilon+2K,
\qquad\varepsilon\in\{0,1\},\quad K\in\mathbb Z[X],\quad\deg K\le pr.
\]

Modulo \(4\), all terms in \(h^2-h\) of degree greater than \(pr\) are therefore the corresponding terms of \(R^2\). The coefficient at degree \(r(p+q)\) is exactly \(2\) modulo \(4\). Indeed \(p>q>1\) ensures that \(p+q\) is different from \(2p,2q,2,p+1,q+1\). But \(A(X^r)\) has coefficient zero there. This contradiction proves irreducibility over \(\mathbb C(X)\), hence absolute irreducibility by Gauss's lemma.

#### Second step: adjoining an arbitrary root of \(T\)

Let \(K_r=\mathbb C(X,T)\), where \(T^2-T=A(X^r)\). The affine point \((X,T)=(1,0)\) lies on this curve, and

\[
\left.\frac{\partial}{\partial X}\bigl(T^2-T-A(X^r)\bigr)\right|_{(1,0)}
=-r(p+q-1)\ne0.
\]

Thus the point is smooth, and \(T\) is a local parameter there. Equivalently, the associated discrete valuation \(v\) on \(K_r\) has \(v(T)=1\). For completeness, one can solve \(X\) uniquely as a formal power series in \(T\) near \(X=1\) by the formal implicit-function theorem; the resulting embedding into \(\mathbb C((T))\) gives this valuation.

The polynomial \(Z^t-T\) is Eisenstein for this discrete valuation, so adjoining a root \(Z\) gives an extension of degree \(t\) over \(K_r\). The first step gives \([K_r:\mathbb C(X)]=2\). Since \(T=Z^t\), the resulting field is \(\mathbb C(X,Z)\), of degree \(2t\) over \(\mathbb C(X)\). Its element \(Z\) satisfies (L9), a monic polynomial of degree \(2t\), which is therefore its minimal polynomial. This proves the lemma.

This argument proves every separate-power substitution directly. It does not need a Kummer-theory assertion about independence of two coordinate classes.

### The lifted polynomial is one nonreciprocal prime

The labels give the exact identity

\[
\widetilde F=U^{-2sD}H\bigl((U^sV)^D,U^{2sD}\bigr).
\tag{L10}
\]

For example, its leading two terms are \(V^{2D}-U^{-sD}V^D\), as required. Apply the Laurent-ring automorphism \(V\mapsto U^{-s}V\); apart from the monomial unit, (L10) becomes

\[
H(V^D,U^{2sD}).
\]

The lemma with \(r=2sD,t=D\) proves this polynomial absolutely irreducible. Localization to the Laurent ring preserves irreducibility because the polynomial is not a coordinate factor. Adjoining the independent Laurent variables \(Z_j\) also preserves primality. Hence \(\widetilde F\) is irreducible in \(\mathcal L\).

It is not associated to its inverse. To see this after the Laurent automorphism, use the polynomial \(H(V^D,U^{2sD})\). Its face of minimum \(V\)-exponent has at least two distinct points: its nonzero terms include \(U^{2sD}\) and \(U^{4psD}\). Its face of maximum \(V\)-exponent is the single term \(V^{2D}\). A Newton polytope that is invariant under reflection through a point has opposite faces of equal dimension. These two faces have dimensions one and zero. The polytope is not centrally symmetric, so the polynomial cannot be a Laurent unit times its inverse. Monomial multiplication and invertible integral changes of Laurent variables preserve this property.

In the UFD \(\mathcal L\), (L8) and the fact that \(\widetilde F,\widetilde F^\iota\) are nonassociated primes force

\[
\widetilde G=u\widetilde F
\quad\hbox{or}\quad
\widetilde G=u\widetilde F^\iota,
\tag{L11}
\]

where \(u\) is a Laurent unit. More explicitly, the exponents of these two primes in \(\widetilde G\) are nonnegative integers \(a,b\); inversion exchanges them, so (L8) gives \(a+b=1\). There can be no other irreducible factor.

A Laurent unit over \(\mathbb Q\) is a nonzero rational constant times a Laurent monomial. Equation (L8) gives \(u u^\iota=1\), so this rational constant is \(\pm1\). Under (L7), \(u\) specializes to \(\pm X^j\) for an integer \(j\).

In the first case of (L11), the minimum and maximum support positions of both specialized polynomials force \(j=0\), and their monic leading coefficients force the positive sign. Thus \(G=F_s\). In the second case, the support endpoints force \(j=2DN\); since \(F_s(0)=-1\), the monic leading coefficient forces the negative sign. Thus

\[
G(X^{2D})=-X^{2DN}F_s(X^{-2D})=F_s^\#(X^{2D}),
\]

and \(G=F_s^\#\). This proves Theorem L1.

### The five-variable refinement for the seed

Now take \(s=1\). The six low support positions of \(F_1\) lie in \([0,2p-1]\), its middle position is \(M=pq-1\), and its top position is \(N=2pq-1\).

There are thirteen positive distances that occur uniquely among all support pairs:

* The six distances from the top to each low position.
* The six distances from the middle to each low position.
* The distance \(N-M=pq\).

They are distinct: the middle-to-low distances are all below \(pq\), the top-to-low distances are all above \(pq\), and each list itself has distinct entries. They exceed every low-to-low distance because \(p(q-2)>2p-1\) for \(q\ge5\). Their signed autocorrelation coefficients are therefore nonzero.

Equation (L2) now forces every competing \(G\) to have exactly eight nonzero coefficients, all \(\pm1\). Indeed, if some coefficient had absolute value at least two, (L2) would allow at most five nonzero coefficients, hence at most \(\binom52=10\) positive nonzero autocorrelation lags, fewer than the thirteen just found.

At lag \(N-1\), the only possible pairs in a degree-\(N\) polynomial are \((0,N-1)\) and \((1,N)\). Since \(G_0=-1\), \(G_N=1\), the coefficient is

\[
G_1-G_{N-1}=1.
\]

With the two coefficients in \(\{0,1,-1\}\), the possibilities are \((G_1,G_{N-1})=(1,0)\) and \((0,-1)\). Monic reversal exchanges these possibilities. After reversing \(G\) if necessary, take \(G_1=1\), \(G_{N-1}=0\). The doubled support position \(2\) is now fixed, with label \((2,0)\). There are only five remaining unknown interior positions.

Construct the same equations, removing the columns for \(0,2,2N\). Moving the contribution at position \(2\) to the right changes a matching-row first coordinate by at most \(2\), and a comparison-row first coordinate by at most \(4\). Thus

\[
|b_i|\le B+2\quad\hbox{on matching rows},\qquad
|b_i|\le4\quad\hbox{on comparison rows}.
\]

For a minimal dependence of \(r+1\) rows, \(r\le5\), with \(t\) matching rows, the same cofactor expansion gives

\[
|w\cdot b|
\le t2^{r-t+1}(B+2)+(r+1-t)2^{r-t}\,4
\le\max(32B+384,768).
\tag{L12}
\]

When \(t=r+1\), the second summand is zero; the harmless formal factor \(2^{-1}\) is multiplied by zero. If \(t=0\), the bound is \(4(r+1)2^r\le768\). If \(t\ge1\), its largest value for \(r\le5\) is bounded by the \(r=5,t=1\) expression \(32B+384\). For instance the \(r=5\) expressions for \(t=1,\ldots,6\) are respectively

\[
32B+384,\quad32B+192,\quad24B+96,\quad16B+48,\quad10B+24,\quad6B+12.
\]

For \(q\ge67\) and \(p>q\), \(p\ge71\), and

\[
N-32B=2p(q-64)+31\ge457>384,
\qquad N\ge9513>768.
\]

Thus (L12) is strictly less than \(N\), and the systems split exactly as before. Lift the additional fixed position \(2\) to \(U^{2D}\). All remaining arguments, including the explicit formula for \(\widetilde F\), are unchanged. This proves Theorem L2.

The fixed-position argument has only been proved for \(s=1\): when \(s>1\), lag \(N-s\) can contain additional pairs with interior positions between \(0\) and \(s\). The proof does not silently extend this refinement to arbitrary powers.


The factor-reversal and exponent-lifting approach has precedents in Schinzel's *Reducibility of lacunary polynomials I* and Filaseta's *On the factorization of polynomials with small Euclidean norm*, §2. The proof here establishes its explicit constants and its bivariate irreducibility input directly.
