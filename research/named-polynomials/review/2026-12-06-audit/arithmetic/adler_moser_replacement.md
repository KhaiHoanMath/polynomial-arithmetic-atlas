### Proposed replacement for the last Adler–Moser paragraph

The discriminant calculation also identifies its sign. For \(j\ge2\), put \(F=A_{j+1}\), \(B=A_{j-1}\), \(C=A_j\), and let their degrees be \(a=T_{j+1}\), \(b=T_{j-1}\), \(c=T_j\). The identity
\[
F'B-FB'=(2j+1)C^2
\]
evaluated at the roots of \(F\) and \(B\), respectively, gives
\[
\operatorname{Res}(F,F')\operatorname{Res}(F,B)
 =(2j+1)^a\operatorname{Res}(F,C)^2,
\]
\[
(-1)^{b+ab}\operatorname{Res}(F,B)\operatorname{Res}(B,B')
 =(2j+1)^b\operatorname{Res}(B,C)^2.
\]
All denominators below are nonzero by generic coprimeness. Since
\(a-b=2j+1\), \(a+b=2c+1\), and
\[
\binom a2+\binom b2+b+ab
\equiv c+b=j^2\equiv j\pmod2,
\]
division and \(\operatorname{disc}(F)=(-1)^{a(a-1)/2}\operatorname{Res}(F,F')\) yield
\[
\frac{\operatorname{disc}(A_{j+1})}{\operatorname{disc}(A_{j-1})}
=(-1)^j(2j+1)^{2j+1}
\left(\frac{\operatorname{Res}(A_{j+1},A_j)}
{\operatorname{Res}(A_{j-1},A_j)}\right)^2.
\]
The constant case uses the convention \(\operatorname{disc}(1)=1\); equivalently begin the induction with \(\operatorname{disc}(X^3+q_3)=-27q_3^2\). Thus the square class is the rational constant
\[
\prod_{\substack{1\le j<n\\j\equiv n-1\pmod2}}(-1)^j(2j+1).
\]
It becomes square over \(\overline{\mathbb Q}\), so the geometric group is exactly alternating. It is nonsquare over \(\mathbb Q\) for every \(n\ge2\). For \(n\ge7\), Cullinan–Hajir's modulo-4 prime consequence gives a prime \(n<p<2n\) with \(p\equiv2n-1\pmod4\); it occurs exactly once in the displayed product. For \(n=3,4,6\), take \(p=5,7,11\), respectively. For \(n=5\), the product is 45, and for \(n=2\) the class is \(-3\). A rational nonsquare remains nonsquare in a purely transcendental extension. The arithmetic group is therefore \(S_{T_n}\). [Cullinan–Hajir, p. 1, modulo-4 consequence; Theorem 1 and Table 1](https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf).

### Optional replacement in the earlier Yablonskii–Vorob'ev paragraph

Choose a prime \(n<p<2n\) of residue \(2n-1\pmod4\). For every \(n\ge7\), its existence is the modulo-4 consequence stated on the first page of Cullinan–Hajir. For \(n=3,4,6\), take \(p=5,7,11\). At \(n=5\), the product is \(5\cdot9\), and 5 suffices. The chosen prime occurs exactly once in the product and differs from 3. [Cullinan–Hajir, p. 1; Theorem 1 and Table 1](https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf).
