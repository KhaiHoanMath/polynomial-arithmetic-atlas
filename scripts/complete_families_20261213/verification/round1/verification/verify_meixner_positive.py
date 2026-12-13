#!/usr/bin/env python3
"""Check proof identities; finite checks are not proofs of family assertions."""
import json
from pathlib import Path
import sympy as s
import mpmath as mp
x,p,a,z,T,L=s.symbols('x p a z T lambda')
def Q(n,Y=x,P=p,A=a):
    return s.expand(sum(s.binomial(n,j)*s.ff(Y,j)*s.rf(A+j,n-j)*P**(n-j) for j in range(n+1)))
checks=[]
for n in range(1,9):
    f=Q(n)
    tests={
      'difference_equation':p*(x+a)*f.subs(x,x+1)+(p-1)*x*f.subs(x,x-1)-(n+(2*p-1)*x+a*p)*f,
      'parameter_ode':p*(1-p)*s.diff(f,p,2)+(1+x-n+(a+2*n-2)*p)*s.diff(f,p)-n*(n+a-1)*f,
      'reflection':f.subs(p,1-p)-(-1)**n*f.subs(x,-a-x),
      'split_fiber_zero':f.subs(p,0)-s.ff(x,n),
      'split_fiber_one':f.subs(p,1)-s.rf(x+a,n),
      'trace':-s.Poly(f,x).nth(n-1)-(s.Rational(n*(n-1),2)-n*(a+n-1)*p),
      'laguerre_limit':sum(s.binomial(n,j)*s.rf(a+j,n-j)*z**j for j in range(n+1))-s.factorial(n)*s.assoc_laguerre(n,a-1,-z)}
    for name,expr in tests.items(): assert s.expand(expr)==0,(n,name)
    checks.append({'degree':n,'exact_identities':list(tests)})
normalizations=[]
for n in range(1,7):
    F=sum(s.rf(-n,j)*s.rf(L+s.I*x,j)/s.rf(2*L,j)/s.factorial(j)*(1-T**(-2))**j for j in range(n+1))
    dlmf=s.rf(2*L,n)*T**n/s.factorial(n)*F
    transformed=(T*T-1)**n/(s.factorial(n)*T**n)*Q(n,-L-s.I*x,T*T/(T*T-1),2*L)
    assert s.cancel(dlmf-transformed)==0,n
    normalizations.append(n)
mp.mp.dps=60
integrals=[]
for n,astr,ystr,pstr in [(3,'0.01','1.1','0.03'),(3,'1','1.5','0.2'),(4,'2','2.25','0.15'),(5,'0.1','3.8','0.4'),(7,'10','5.4','0.02'),(8,'0.5','6.6','0.7')]:
    aa,yy,pp=map(mp.mpf,(astr,ystr,pstr))
    F=sum(mp.binomial(n,j)*mp.ff(yy,j)*mp.rf(aa+j,n-j)*pp**(n-j) for j in range(n+1))/mp.factorial(n)
    H=mp.gamma(n+aa)/mp.gamma(aa+yy)*pp**(n-yy)*(1-pp)**(n+aa+yy)*mp.hyp2f1(n+1,n+aa,n-yy+1,pp)/mp.gamma(n-yy+1)
    I=(1-pp)**(n+aa+yy)*mp.quad(lambda v:v**yy*(1-v)**(n+aa-1)*(1-(1-pp)*v)**(-aa-yy),[0,1])
    rhs=H+(-1)**(n+1)*mp.sin(mp.pi*yy)/mp.pi*I
    err=abs(F-rhs)/(1+abs(F))
    assert err<mp.mpf('1e-48'),(n,err)
    integrals.append({'n':n,'a':astr,'y':ystr,'p':pstr,'relative_error':mp.nstr(err,5)})
collisions=[]
for n,astr in [(3,'0.01'),(3,'1'),(4,'1'),(5,'0.2'),(6,'3')]:
    f=Q(n,A=s.Rational(astr))
    fn=s.lambdify((x,p),f,'mpmath');fx=s.lambdify((x,p),s.diff(f,x),'mpmath')
    fxx=s.lambdify((x,p),s.diff(f,x,2),'mpmath');fp=s.lambdify((x,p),s.diff(f,p),'mpmath')
    found=None
    for gp in ('0.005','0.02','0.05','0.1','0.2','0.35'):
        try:
            yy,pp=mp.findroot((fn,fx),(mp.mpf(n)-mp.mpf('1.5'),mp.mpf(gp)),tol=mp.mpf('1e-45'),maxsteps=80)
            if n-2<yy<n-1 and 0<pp<1: found=yy,pp;break
        except (ValueError,ZeroDivisionError): pass
    assert found is not None,(n,astr)
    yy,pp=found
    assert fxx(yy,pp)>0 and fp(yy,pp)>0
    collisions.append({'n':n,'a':astr,'collision_y':mp.nstr(yy,20),'collision_p':mp.nstr(pp,20),'Q_YY':mp.nstr(fxx(yy,pp),10),'Q_p':mp.nstr(fp(yy,pp),10)})
out={'statement':'All recorded checks passed. Finite checks do not prove the theorem.','symbolic_checks':checks,'meixner_pollaczek_degrees':normalizations,'integral_checks':integrals,'collision_checks':collisions}
Path(__file__).with_name('meixner_verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
