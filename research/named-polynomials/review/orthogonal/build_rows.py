"""Build the source-linked catalogue from the accompanying proof notes."""
import json
from pathlib import Path
D=Path(__file__).resolve().parent
def ref(label,url): return {'label':label,'url':url}
J=ref('NIST DLMF, 18.5.7 and 18.9.15 (Jacobi expansion and derivative)','https://dlmf.nist.gov/18.5.E7')
L=ref('Bernstein, Gourevitch and Sahi, §6.1, (45) (Lommel recurrence)','https://www.math.tau.ac.il/~bernstei/Publication_list/publication_texts/2024-02-13-Hypergeometric-orthogonal-polynomials-Jacobi.pdf')
K=ref('Kim and Stanton, Three families of q-Lommel polynomials, Definitions 2.1–2.4','https://www.mat.univie.ac.at/~slc/wpapers/lattpath/KimStanton/KimStanton.pdf')
B=ref('Boros and Moll, The double square root, Theorem 5.4, (5.6), and following Jacobi identification','https://www.math.tulane.edu/~vhm/papers_html/dsq.pdf')
Dscr=ref('Brauchart, Theorem 2.3, citing Szegő, Theorem 6.71 (Jacobi discriminant)','https://doi.org/10.1007/s00365-023-09673-x')
GT=ref('Green and Tao, Linear equations in primes, Corollary 1.9','https://annals.math.princeton.edu/2010/171-3/p08')
CF=ref('Cohl, Costas-Santos and Wakhare, Some generating functions for q-polynomials, §§2–3','https://doi.org/10.3390/sym10120758')
F=ref('Filaseta and Moy, Theorem 1, Lemma 3, and §4 (groups, discriminant and prime interval)','https://arxiv.org/abs/1803.02754')
BL=ref('Borisov, Filaseta, Lam and Trifonov, Conjecture 1 and Theorem 1','https://doi.org/10.4064/aa-90-2-121-153')
H=ref('Hoffman, Derivative polynomials, Euler polynomials, and associated integer sequences, §1','https://doi.org/10.37236/1453')
BY=ref('Boyadzhiev, Derivative polynomials for tanh, tan, sech and sec, (1.1)–(1.4)','https://fq.math.ca/Papers1/45-4/quartboyadzhiev04_2007.pdf')
CH=ref('Chow and Gessel, (5) and Theorem 3.7 (type B Eulerian generating series)','https://people.brandeis.edu/~gessel/homepage/papers/chow.pdf')
E=ref('Sharma and Straus, On the irreducibility of a class of Euler–Frobenius polynomials','https://doi.org/10.4153/CMB-1974-052-x')
KO=ref('Koelink, On Jacobi and continuous Hahn polynomials, (1.1), (1.3) and p. 893','https://arxiv.org/abs/math/9409230')
HA=ref('NIST DLMF, 18.20.5 and 18.22.1–3 (Hahn normalization)','https://dlmf.nist.gov/18.20.E5')
BOR=ref('Borisov, abc-polynomials, Lemmas 2.1 and 2.4, Theorems 3.4–3.10','https://people.math.binghamton.edu/borisov/documents/papers/abc.pdf')
JO=ref('Jones, Primitive permutation groups containing a cycle, Theorem 1.1 (Jordan)','https://arxiv.org/abs/1209.5169')
rows=[]
O='Orthogonal polynomials';C='Bernoulli and combinatorial families';T='Taylor sections';A='Algebra and arithmetic'
Q=r'@\mathbb Q@';PP=('Proved','Proved');TT=('Partial','Partial');OT=('Open','Partial')
def add(name,field,obj,irr,group,stats,sources,note,topic=O,aliases=()):
    def fmt(s):return s.replace('@',chr(36))
    rows.append(dict(name=name,field=fmt(field),object=fmt(obj),irr=fmt(irr),group=fmt(group),irStatus=stats[0],gStatus=stats[1],sources=sources,note=fmt(note),chapter='round2-orthogonal',topic=topic,aliases=list(aliases)))
ri=r'After division by @X^{n\bmod2}@ the residual is irreducible for every @n\ge2@. In odd degree zero is a simple root.'
gw=r'@C_2^m\rtimes S_m@ on the @2m@ nonzero roots, where @m=\lfloor n/2\rfloor@. The group on the squares is @S_m@. The arithmetic and geometric groups agree.'
fi=r'The noncentral residual is irreducible for @2\le n\le350@.'
fw=r'@C_2\wr S_{\lfloor n/2\rfloor}@ on the nonzero roots for @2\le n\le350@.'
sng=r'@S_n@ arithmetically and geometrically.'
add('Jacobi polynomials on a fixed-sum parameter line',r'@\mathbb Q(c)(u)@, with @c@ fixed and @u@ free',r'@P_n^{(u,c-u)}(X)@, @n\ge1@.','Irreducible whenever its actual degree @d@ is positive.',r'@S_d@ arithmetically and geometrically. Here @d=n@ unless @n+c+1=-r@ with @0\le r<n@, in which case @d=r@. A constant has trivial group.',PP,[J,F,JO],'Specializing the free parameter to negative integers produces cycles at the Jacobi endpoints. The proof includes the exceptional fixed sums.')
add('Lommel polynomials with free order',r'@\mathbb Q(a)@',r'@h_{-1}=0,\ h_0=1,\ h_{n+1}=2X(a+n)h_n-h_{n-1}@.',ri,gw,PP,[L,K],'At @a=1-k@, reversing the variable produces a single cluster of @2k@ roots. Its inertia realizes the required cycle lengths and single sign flips.')
add('Lommel polynomials at orders one-half, one and three-halves',Q,r'The classical @h_n(X;a)@ at @a=1/2,1,3/2@.',fi,fw,TT,[L,K],'Each rational order has separate good-prime certificates.')
for name,df in [('Classical q-Lommel polynomials','2.2'),('Even–odd q-Lommel polynomials','2.3')]:
    add(name,r'@\mathbb Q(c,q)@',f'The monic degree-@n@ recurrence of Kim–Stanton, Definition {df}, with @c,q@ independent.',ri,gw,PP,[K],r'Under @q=1-t@, @c=1-at@ and a rescaling of the variable, the parity residual specializes to classical Lommel with free order.')
add('Type R-I q-Lommel polynomials',r'@\mathbb Q(c,q)@',r'@R_{j+1}=(X-b_j)R_j-Xa_jR_{j-1}@ with the coefficients of Kim–Stanton, Definition 2.4.',r'Irreducible for every @n\ge1@.',r'@S_n@ arithmetically and geometrically. For the rational pair @(q,c)=(2,3)@ the group is @S_n@ for @1\le n\le350@.',PP,[K],r'Put @c=Aq^{1-n}@ and @X=q^{n-1}Z/A@. Reduction at @q=0@ gives @Z+\cdots+Z^n-A/(1-A)@, whose finite branch values are simple.',aliases=['type RI q-Lommel','type R_I q-Lommel'])
add('Boros–Moll polynomials',Q,r'@M_n(X)=P_n^{(n+1/2,-n-1/2)}(X)@, @n\ge1@.',r'Irreducible whenever @4n+1@ is prime, and at every degree @1\le n\le350@.',r'@S_n@ for @1\le n\le350@ and for infinitely many degrees. The discriminant is nonsquare for every @n\ge2@.',TT,[B,Dscr,GT],r'A prime @2n+1<p\le4n+1@ supplies a single cycle of length @(p-2n-1)/2@. Green–Tao’s prime-forms theorem yields infinitely many indices satisfying the symmetric-group criterion.',aliases=['quartic integral polynomials','Boros Moll'])
add('Secant derivative polynomials with free exponent',r'@\mathbb Q(a)@',r'@D^n\sec^a\theta=\sec^a\theta\,Q_n(\tan\theta;a)@.',ri,gw,PP,[H,BY],r'The recurrence is @Q_{n+1}=(1+X^2)Q_n^{\prime}+aXQ_n@. Negative integral exponents produce the individual inertia cycles.',C)
add('Secant and hyperbolic secant derivative polynomials',Q,r'@D^n\sec\theta=\sec\theta\,Q_n(\tan\theta)@ and @D^n\operatorname{sech}\theta=(-1)^n\operatorname{sech}\theta\,H_n(\tanh\theta)@.',r'After the central zero in odd degree is removed, both forms are irreducible at every odd prime index and for @2\le n\le350@.',fw,TT,[H,BY,CH],r'The hyperbolic form is a rational transform of the type B Eulerian polynomial. The circular form is its twist by @i@. The finite groups were certified separately.',C)
add('Eulerian polynomials of type B',Q,r'@B_n(t)=\sum_{w\in B_n}t^{\operatorname{des}_B(w)}@. Remove @1+t@ in odd degree.',r'The residual is irreducible whenever @n@ is an odd prime, and for @2\le n\le350@.',r'@C_2\wr S_{\lfloor n/2\rfloor}@ on reciprocal pairs for @2\le n\le350@. Reciprocity bounds the group for every @n@.',TT,[CH,BY],r'For an odd prime @p@, @B_p/(1+t)@ is Eisenstein after translation by one. The Cayley transform identifies its residual field with that of the hyperbolic secant derivative.',C,aliases=['hyperoctahedral Eulerian polynomials','signed permutations'])
add('Tangent and hyperbolic tangent derivative polynomials',Q,r'@D^n\tan\theta=P_n(\tan\theta)@ and @D^n\tanh\theta=C_n(\tanh\theta)@, @n\ge1@.',r'Remove @1+X^2@ or @1-X^2@, respectively, and @X@ in even order. Both residuals are irreducible for @3\le n\le420@ and at @n=p,p+1@ for odd primes @p@.',r'For @3\le n\le420@ let @W=C_2\wr S_{\lfloor(n-1)/2\rfloor}@. The group on all circular roots is @W\times C_2@, and that on all hyperbolic roots is @W@.',TT,[BY,E],r'The hyperbolic residual is a rational transform of a classical Eulerian polynomial. The extra @C_2@ comes from the forced roots @\pm i@ and the totally real Eulerian splitting field.',C)
add('Cesàro polynomials with free order',r'@\mathbb Q(s)@',r'@g_n^{(s)}(X)=\sum_{j=0}^n\binom{s+j}{j}X^{n-j}@.','Irreducible in every positive degree.',sng,PP,[CF,F],r'Rational specializations supply @S_n@ arithmetically. At @s=-1,-2@ consecutive inertia-cycle lengths force an odd geometric permutation.',T)
add('q-Cesàro polynomials',r'@\mathbb Q(A,q)@',r'@g_n(X;q,A)=\sum_{j=0}^n(Aq;q)_j(AX)^{n-j}/(q;q)_j@, with free @A=q^s@.','Irreducible in every positive degree.',sng,PP,[CF,F],r'Formula (11) specializes under @q=1+t@, @A=1+st@ to the separable classical Cesàro polynomial with free order.',T)
add('Cesàro polynomials of order one (first derivatives of geometric sums)',Q,r'@g_n(X)=[X^{n+2}-(n+2)X+n+1]/(X-1)^2@.',r'Irreducible for density one of the indices and for @1\le n\le350@. Uniform irreducibility is Conjecture 1 of Borisov–Filaseta–Lam–Trifonov.',r'Through degree 350 the group is @A_n@ when @n\in\{2v^2-2,2v^2-1\}@ for odd @v@. It is @S_n@ otherwise except at @n=6@, where it is @\mathrm{PGL}_2(5)@.',OT,[CF,BL,F],r'This polynomial is reciprocal to the derivative of @1+X+\cdots+X^{n+1}@. Its signed discriminant is @(-1)^{n(n-1)/2}2(n+2)^{n-1}(n+1)^{n-2}@.',T)
add('Bateman polynomials (Fourier-transform sequence)',Q,r'@F_n(X)={}_3F_2(-n,n+1,(X+1)/2;1,1;1)@.',fi,fw,TT,[KO,CF],'Parity follows from the monic recurrence. The noncentral residual is obtained by dividing by @X@ in odd degree.')
add('Pasternack polynomials and the centered Gram pencil',r'@\mathbb Q(u)@',r'@F_n^u(X)={}_3F_2(-n,n+1,(X+u+1)/2;1,u+1;1)@.',fi,fw,TT,[KO,HA],r'This is the centered uniform-lattice Hahn family with @N=-u-1@. Bateman at @u=0@ and Legendre at infinity give arithmetic lower bounds. The displayed results concern the free parameter.',aliases=['discrete Chebyshev','Chebyshev polynomials of a discrete variable','Gram polynomials'])
add('Bateman polynomials (terminating ₂F₂ sequence)',Q,r'@Z_n(X)={}_2F_2(-n,n+1;1,1;X)@.',r'Irreducible at every odd prime-power degree and for @1\le n\le350@.',r'@S_n@ for @1\le n\le350@.',TT,[CF],r'At @n=p^e@ for odd @p@, the Newton polygon has one edge of width @n@ and height @(n-1)/(p-1)@, coprime to @n@.')
add('q-Bateman polynomials (terminating ₂φ₂ sequence)',r'@\mathbb Q(q)@',r'@\mathcal Z_n(Z;q)={}_2\phi_2(q^{-n},q^{n+1};q,q;q,q^n Z)@.',r'Irreducible at every odd prime-power degree and for @1\le n\le350@.',r'@S_n@ for @1\le n\le350@.',TT,[CF],r'After replacing @Z@ by @-(1-q)X@, reduction at @q=1@ gives Bateman’s classical terminating @{}_2F_2@ polynomial.')
add('Sylvester polynomials (terminating ₂F₀ family)',Q,r'@S_n(X)=n!\phi_n(X)=\sum_{j=0}^n\binom{n}{j}(X)_jX^{n-j}@.',r'For @n\ge2@ remove one factor @X@. The residual is irreducible for @2\le n\le350@ and at every odd prime index @p@ for which 2 is a primitive root.',r'@S_{n-1}@ on the nonzero roots for @2\le n\le350@.',TT,[CF],r'For prime @n=p>2@, the residual reduces to @2X^{p-1}-1@. Frobenius divides each of its roots by two.',T)
add('Borisov abc-polynomials',Q,r'@f_{abc}(X)=(bX^a-aX^b+c)/(X-1)^2@, with @a=b+c\ge3@ and @\gcd(b,c)=1@.',r'Irreducible for density one of coprime triples, including when @c=2@ or when @b,c>1@ are squarefree. Uniform irreducibility remains unresolved.',r'For primes @b>c\ge5@ the group is @A_{a-2}@ or @S_{a-2}@ according to the signed discriminant. For @c=2@ and odd prime @b@ it is @S_b@. For @a\le150@ the same square test gives @A_{a-2}@ or @S_{a-2}@ except at @a=8@, where both reciprocal classes give @\mathrm{PGL}_2(5)@.',OT,[BOR,JO],r'The discriminant is @(-1)^{\lfloor(a-2)/2\rfloor}2a^{a-3}(bc)^{a-4}@. The prime subfamilies follow by separating tame cycles at zero and one. Interchanging @b,c@ reverses the polynomial.',A)

CS=ref('Cullinan, Hajir and Sell, Algebraic properties of a family of Jacobi polynomials, Proposition 3.1','https://doi.org/10.5802/jtnb.659')
for row in rows:
    if row['name']=='Cesàro polynomials with free order':
        row['sources'].append(CS)
        row['note']='Cullinan–Hajir–Sell prove the arithmetic group in Proposition 3.1 for the translated binomial form. The endpoint inertia gives the geometric group.'
    if row['name'].startswith('q-Bateman polynomials'):
        row.update(irr='Irreducible in every positive degree.', group='The arithmetic and geometric groups are both '+chr(36)+'S_n'+chr(36)+'.', irStatus='Proved',gStatus='Proved',note='At suitable roots of unity the reversed polynomial has a single Eisenstein cluster. A cubic discriminant check and the cycle theorem determine the full group.')
        row['sources'].append(ref('Jones, Theorem 1.2 (primitive groups containing a cycle)','https://arxiv.org/abs/1209.5169'))
add('q-Bateman and q-Pasternack polynomials (multiplicative Fourier coordinate)',r'@\mathbb Q(q)@ or @\mathbb Q(A,q)@',r'@{}_3\phi_2(q^{-n},q^{n+1},Y;q,Aq;q,q^n)@ in @Y=q^{(1+z+u)/2}@, with @A=q^u@. Bateman has @A=1@.','Irreducible for every positive degree in both named families.',sng,PP,[CF,JO],r'Root-of-unity degeneration in the Newton basis @(Y;q)_j@ proves the Bateman case. The Pasternack result follows from its separable specialization at @A=1@.')
add('Bivariate Rogers–Szegő polynomials on lines through the origin',r'@\mathbb Q(q,Y)@',r'@Z^nh_n(1/Z,Y/Z\mid q)=\sum_{j=0}^n{n\brack j}_q(Y;q)_jZ^{n-j}@, with independent slope @Y@.','Irreducible in every positive degree.',sng,PP,[ref('Chen, Saad and Sun, The bivariate Rogers–Szegő polynomials, §1','https://doi.org/10.1088/1751-8113/40/23/005'),CF],r'At @Y=q^{-k}@ the origin has multiplicity @n-k@ and the other roots have distinct valuations. This is also the algebraic form of the basic Sylvester expression when the exponential coefficient @q^Z@ is kept independent.',aliases=['q-Sylvester algebraic lift'])

for row in rows:
    if row['name'].startswith('Pasternack polynomials'):
        row['group']+=' The arithmetic and geometric groups agree.'
        row['note']='At '+chr(36)+'u=n'+chr(36)+' Chu–Vandermonde gives distinct rational roots, so the constant field is rational. Bateman at zero and Legendre at infinity give lower bounds. The finite range concerns the free parameter.'
    if row['name']=='Lommel polynomials with free order':
        row['aliases']+=['Bernstein–Gourevitch–Sahi Jacobi-type E and F polynomials']
        row['note']+=' The two signed-square component sequences of Bernstein–Gourevitch–Sahi, (50), have the symmetric group in their own degree.'
    if row['name'].startswith('Bateman polynomials (Fourier'):
        row['aliases'].append('Touchard’s Bernoulli orthogonal polynomials')
        row['sources'].append(ref('Carlitz, Some polynomials of Touchard connected with the Bernoulli numbers, (10)','https://doi.org/10.4153/CJM-1957-021-9'))
        row['note']+=' Carlitz identifies Touchard’s Bernoulli orthogonal polynomial with a rational affine transform of this sequence.'

for row in rows:
    if row['name'].startswith('Tangent and hyperbolic tangent'):
        row['aliases']+=['cotangent derivative polynomials','hyperbolic cotangent derivative polynomials']
        row['group']+=' In the same range the circular residual alone also has group '+chr(36)+'W'+chr(36)+'.'
    if row['name'].startswith('Secant and hyperbolic secant'):
        row['aliases']+=['cosecant derivative polynomials','hyperbolic cosecant derivative polynomials']
(D/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
