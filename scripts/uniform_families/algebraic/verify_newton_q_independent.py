"""Independent symbolic checks for the supplied Newton and q-family reports.

Run from scratch with python. These identities support, but do not replace,
the uniform geometric arguments independently reviewed in the audit.
"""
import json
from pathlib import Path
import sympy as s

q,Y,A,z,v,u,Z,w,B=s.symbols('q Y A z v u Z w B')
checks=[]
def check(name, expression):
    value=s.cancel(expression)
    assert value==0,(name,s.factor(value))
    checks.append(name)
    print(name, 'OK', flush=True)
def qbin(n,k):
    if k<0 or k>n:return s.Integer(0)
    if k==0 or k==n:return s.Integer(1)
    return s.expand(qbin(n-1,k-1)+q**k*qbin(n-1,k))
def asc(n):
    return s.expand(sum(qbin(n,k)*s.prod(Y-q**j for j in range(k))*(-A)**(n-k)*q**s.binomial(n-k,2) for k in range(n+1)))
def qc(n):
    return s.expand(sum(qbin(n,k)*q**(k*(k+1)//2)*s.prod(1-Y*q**j for j in range(k))*A**(n-k) for k in range(n+1)))

F=A**4+12*(Y-1)*A**3+12*Y*(Y-1)*A**2+104*Y*(Y-1)*(Y-s.Rational(27,26))*A+52*Y*(Y-1)*(Y-s.Rational(27,26))*(Y-s.Rational(3,2))
f=z**4-4*z**3
check('Universal Newton quartic sharpness',F.subs({Y:f/(f+1),A:z*(z-3)*(z-1)/(f+1)}))
for n in range(1,6):
    check('ASC/q-Charlier projective identity n='+str(n),qc(n)-q**(n*(n+1)//2)*Y**n*asc(n).subs({Y:1/Y,A:-A/(q**n*Y)},simultaneous=True))

P=9*q**4+10*q**3+6*q**2+3*q-1
F=asc(3)
check('ASC cubic discriminant',s.discriminant(F.subs(A,1),Y)-4*q**3*(q-1)**3*P)
h=(-9*q**3+8*q**2+5*q+5)/9
for label,poly in [('F',F),('F_Y',s.diff(F,Y)),('F_A',s.diff(F,A))]:
    num=s.together(poly.subs({Y:h,A:1})).as_numer_denom()[0]
    check('ASC cubic singular point '+label,s.rem(num,P,q))
check('ASC cubic exceptional polynomial discriminant',s.discriminant(P,q)+807003)
check('ASC cubic singularities off unit circle',s.gcd(P,s.expand(q**4*P.subs(q,1/q)))-1)

F=asc(4)
disc=s.discriminant(F,A)
fixed=q**8*(q-1)**6*(q+1)**2*(Y-1)**3*(Y-q)**2*(Y-q*q)
R=s.cancel(disc/fixed)
assert s.denom(R)==1
R=s.Poly(R,Y)
assert R.degree()==6
a=R.all_coeffs()
check('ASC quartic discriminant leading coefficient',a[0]-(q-1)**6*(q+1)**2*(q*q+q+1)**2)
v2=s.cancel(a[1]/(2*a[0]));v1=s.cancel((a[2]/a[0]-v2*v2)/2);v0=s.cancel((a[3]/a[0]-2*v2*v1)/2)
cond2=s.factor(a[4]/a[0]-v1*v1-2*v2*v0)
cond1=s.factor(a[5]/a[0]-2*v1*v0)
E17=405*q**17+2187*q**16+7087*q**15+17039*q**14+32012*q**13+49944*q**12+64233*q**11+70793*q**10+66356*q**9+53532*q**8+36481*q**7+21057*q**6+9808*q**5+3684*q**4+967*q**3+135*q**2-5*q-3
E20=243*q**20+1026*q**19+2361*q**18+2788*q**17-151*q**16-10440*q**15-27054*q**14-47148*q**13-63160*q**12-71788*q**11-68548*q**10-57356*q**9-41140*q**8-26072*q**7-14066*q**6-6452*q**5-2419*q**4-630*q**3-85*q**2+8*q+3
assert s.rem(s.together(cond2).as_numer_denom()[0],E17,q)==0
assert s.rem(s.together(cond1).as_numer_denom()[0],E20,q)==0
checks.append('ASC quartic square equations match both displayed obstruction polynomials')
print(checks[-1], 'OK',flush=True)
A19=s.Poly.from_list([35,-25,8,46,-35,17,10,41,-42,20,-15,11,-28,-12,41,-3,-1,-24,-39,39],q)
B16=s.Poly.from_list([9,-42,-28,-13,-23,-13,-29,27,-46,-35,2,-12,14,10,12,-34,-28],q)
assert s.Poly(A19.as_expr()*E17+B16.as_expr()*E20-1,q,modulus=101).is_zero
checks.append('ASC quartic displayed Bezout certificate modulo 101')
print(checks[-1],'OK',flush=True)

# q-Meixner cubic resultant and quartic positive-genus certificate.
S=q*q+q+1
A5=5*q**5+13*q**4+27*q**3+25*q**2+8*q+3
Sigma=s.expand(-B**3*q**9*(q+1)*q**4*P.subs(q,1/q)+B**2*q**6*A5+B*q**3*q**5*A5.subs(q,1/q)-(q+1)*P)
Ec=S*S*(v+1)*(v-1)**2+9*q*q*(v+1)**2-3*q*S*(v+2)
Lc=3*q*q*(v+2)*(1-B*q)-(q+1)*S*(v+1)*(v-1)**2*(1-B*q*q)
check('q-Meixner cubic singular-locus resultant',s.resultant(Ec,Lc,v)-243*q**3*(q-1)**3*(q+1)**2*S*Sigma)
check('Cubic rational-model resultant',s.resultant(u**3-3*u-w,Z-(u-1)*(u-v),u)-(Z**3-3*(v+2)*Z**2+3*(v+1)*(w+2)*Z+(w+2)*(v**3-3*v-w)))
check('Quartic rational-model resultant',s.resultant(u**4-4*u**3-w,Z-u*(u-3)*(u-v),u)-(Z**4+4*(v-4)*Z**3-2*w*(v*v+2*v+3)*Z**2+4*w*v*(w+27)*Z+w*(w+27)*(v**4-4*v**3-w)))
W=v*v+2*v+3
N=27*z*(z+2)*W
D=8*(z+1)*(v-4)**2
V=(z+1)*(v**4-4*v**3)+27*(z+2)
E3=2*(z+2)*(v-4)*W**2-v*(z+1)*(D-N)
E4=32*(z+2)*(v-4)**2*W**3-z*(D-N)*((z+1)*D-(z+2)*N)
P13=s.Poly(s.cancel(s.resultant(V,E3,v)/(19683*(z+2)**2)),z)
P25=s.Poly(s.cancel(s.resultant(V,E4,v)/(531441*(z+2)**3)),z)
assert (P13.degree(),P25.degree())==(13,25)
assert (P13.LC(),P25.LC())==(17537553,307565765227809)
assert [int(x)%5 for x in P13.all_coeffs()]==[3,4,1,3,1,3,4,1,0,3,0,4,3,3]
assert [int(x)%5 for x in P25.all_coeffs()]==[4,3,0,2,1,0,1,0,2,3,2,3,1,3,0,3,1,4,0,3,1,0,2,2,3,3]
AA=s.Poly.from_list([2,-2,0,0,-2,0,2,-2,1,-1,-2,0,-1,-2,-2,-1,2,0,0,-1,0,-1,-2],z)
BB=s.Poly.from_list([1,0,-1,-2,0,-1,-1,0,2,-1,-1],z)
assert s.Poly(AA*P13+BB*P25-1,z,modulus=5).is_zero
checks.append('q-Meixner quartic exact resultants and displayed Bezout certificate modulo 5')
print(checks[-1],'OK',flush=True)
svar=s.symbols('s')
den=(4-svar*svar)*(2*svar*svar+1)**2-4*q*(svar*svar-1)**3
check('q-Meixner exceptional residual genus-four discriminant',s.discriminant(den,svar)-101559956668416*q*q*(q+1)**4)

Path(__file__).with_name('exact-results.json').write_text(json.dumps({'passed':len(checks),'checks':checks},indent=2)+'\n')
print('TOTAL',len(checks),'checks',flush=True)
