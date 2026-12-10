"""Independent symbolic comparisons for Sections 2, 9 and 11.

The two rational maps in Section 2 are checked identically in characteristic
zero. The point loop recovers the exceptional indices, assuming the list
of abscissas proved by the descent. The final loop is a sample, with the
coefficient kept symbolic, for the general discriminant calculation.
"""
from sympy import (Rational, cancel, diff, discriminant, expand, factorial,
                   prod, simplify, sqrt, symbols)
m,r,s,w,u,t,n,X,Y,B=symbols("m r s w u t n X Y B")
F=lambda n:sum(prod(n-i for i in range(j))/factorial(j)*X**(6-j) for j in range(7))
assert expand(F(n).subs(X,-1-X)-F(6-n))==0
f=(m-4)*(m-1)**2*r**6-15*m*(m-4)*(m-1)*r**4+Rational(15,2)*m*(m-4)*(m-1)*r**3+Rational(225,4)*m*m*(m-4)*r*r-Rational(135,4)*m*m*(m-6)*r-Rational(675,16)*m**3
f1=cancel((16*(2*t-15)*r/m**3*f).subs(m,r**2/(r**2-t)))
f2=10125*u**2*(5*w*u**2-(4*w**3+5*w)*u+8*w**2-5*w+1)
f2=f2.subs(w,((2*t-15)*r+15)/(15*u)).subs(u,4*t/15-1)
assert cancel(f1-f2)==0
g=-20*s**5+125*s**4-160*s**3+40*s**2+16
gu=(10*u-4*w**2-5)**2/w**4-g.subs(s,1/w)
assert cancel(gu-20*(5*w*u**2-(4*w**3+5*w)*u+8*w**2-5*w+1)/w**5)==0
us=(4+5*s**2+B)/(10*s**2)
rs=2*(u/s-1)/(u-1)
ms=16*(u/s-1)**2/(16*(u/s-1)**2-15*(u+1)*(u-1)**2)
ans=[]
for a in [-2,-1,0,1,2,4,Rational(4,5),Rational(6,5),Rational(-14,9),Rational(-2,9)]:
    b=sqrt(g.subs(s,a))
    assert b.is_Rational and b>0
    print('point',a,b)
    if a==0:continue
    for c in [b,-b]:
        d=us.subs({s:a,B:c})
        if d in [-1,0,1]:continue
        h=ms.subs({s:a,u:d})
        if h==0 or not h.is_Rational:continue
        r0=rs.subs({s:a,u:d})
        assert f.subs({m:h,r:r0})==0
        ans.append(h)
        if h>=25:
            y=simplify((r0-10)*(h-9)*(h-4)*(h-1)/180)
            assert diff(f,r).subs({m:h,r:r0})!=0
            print('exception',h, a,c, r0,y)
assert sorted(h for h in ans if h>=25)==[25,49]
print('m:',sorted(set(ans)))
assert discriminant(g,s)==2**34*5**6
print('Degree six identities OK.')
assert discriminant(X**4+6*Y*(Y+X+X**2+X**3),X)==expand(-432*Y**4*(54*Y**2-38*Y+9)**2)
for d in range(2,36):
    assert discriminant(X**d-X**(d-1)-Y,X)==expand((-1)**((d-1)*(d+2)//2)*Y**(d-2)*(Y*d**d+(d-1)**(d-1)))
print('Discriminants OK.')
