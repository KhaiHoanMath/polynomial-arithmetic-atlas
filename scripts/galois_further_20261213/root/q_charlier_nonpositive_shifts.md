# q-Charlier polynomials with every nonpositive shift and parameter covers

Related proof: [Exact preservation from branch intersections](parameter-branch-intersection.html). [Wall nonpositive-shift theorem](wall-nonpositive-shift-covers.html).

## 1. Complete statement {#q-charlier-nonpositive-shift-covers-theorem}

Fix a real base \(0<q<1\), and use the polynomial continuation
\[
 \mathcal C_{n,q}(Y,c)=\sum_{k=0}^n
 \frac{(q^{-n};q)_k(Y;q)_k}{(q;q)_k}
 (-q^{n+1})^k c^{n-k}.
\tag{1}
\]
This is \(c^n C_n(Y;c;q)\) in the standard q-Charlier
normalization. Multiplication by a nonzero element of the parameter
field changes neither roots nor the Galois group.

**Theorem.** For every \(n,d\ge1\), real \(B\le0\), and
\(A\in\mathbb C^*\), let \(R(t)\in\mathbb R(t)\) be nonconstant
and have every finite branch value in \([0,\infty)\). Then
\[
                 \mathcal C_{n,q}(A X^d+B,R(t))
\]
is irreducible over \(\mathbb C(t)\), of degree \(nd\), with
exact geometric group \(C_d^n\rtimes S_n\).
For rational \(q,A,B,R\), its exact arithmetic group is
\[
             C_d^n\rtimes\bigl(S_n\times(\mathbb Z/d)^*\bigr),
\]
acting by \((i,k)\mapsto(\sigma(i),uk+v_i)\), and its constant
field is precisely \(\mathbb Q(\zeta_d)\). The orders are
\(d^n n!\) and \(d^n n!\varphi(d)\), respectively.

The same assertions hold for \(R(t)=D t^r\) with arbitrary
\(D\in\mathbb C^*\) and \(r\ge1\); rational data give the
stated arithmetic group. For degree zero the polynomial is a unit.

## 2. Proof

The exact finite-sum transformation is
\[
 \boxed{\mathcal C_{n,q}(Y,c)
       =q^{n(n+1)/2}H_{n,q^{-1}}(Y,-c).}
\tag{2}
\]
Here is an all-degree coefficient verification. The finite
q-binomial theorem and
\({n\brack k}_q{k\brack j}_q={n\brack j}_q{n-j\brack k-j}_q\)
give
\[
 [Y^j]\mathcal C_{n,q}(Y,c)
  =(-1)^j q^{j^2}{n\brack j}_q
                         \prod_{r=j+1}^{n}(c+q^r).
\]
The coefficient of \(Y^j\) in the right side of (2) is the
same: use
\((q^n;q^{-1})_j q^{-j}/(q^{-1};q^{-1})_j
=(-1)^j q^{j(j-1)/2}{n\brack j}_q\), and extract
\(q^{-r}\) from its product factors. This proves (2) as an
identity of polynomials, including \(c=0\).

Set \(Q=q^{-1}>1\) and \(z=-c\). The Wall nonpositive-shift
theorem applies to every \(B\le0\). The map \(-R(t)\) has
all its finite branch values in \(( -\infty,0]\), exactly the
Wall branch condition. Formula (2) therefore identifies the full
splitting fields, including their root actions and arithmetic
constants. It also identifies pure parameter powers with Wall
powers, using coefficient \(-D\). This proves every assertion.

## 3. Explicit parameter families and scope

One may take any finite tower
\[
 R_0(t)=t,\qquad R_j(t)=R_{j-1}(t)^{m_j}+a_j,
 \qquad m_j\ge1,\ a_j\ge0.
\]
The branch-value proof in the shared method note applies for every
length and every exponent. Another choice is
\(R(t)=b^b-\prod_{j=0}^{b-1}(t-j)\), for any \(b\ge2\).

This extends the earlier positive-base q-Charlier result from shift
zero to all nonpositive shifts for \(0<q<1\), and from pure
parameter powers to the displayed branch-cover class. The wider
fixed-complex-base and arbitrary-shift record remains partial.
These are exact function-field statements, not assertions about all
numerical parameter specializations.

## 4. Sources and proof dependency

The terminating q-Charlier definition is in Koekoek--Swarttouw,
*The Askey-scheme of hypergeometric orthogonal polynomials and its
q-analogue* (1998), Section 3.23,
<https://tudelft.roelofkoekoek.nl/documents/as98.pdf>.
The new deduction uses the complete proofs in the accompanying
Wall nonpositive-shift and branch-intersection notes. Its finite-sum
normalization is independently checked by exact rational polynomial
arithmetic in `verify_wall_shift_identities.py`.
