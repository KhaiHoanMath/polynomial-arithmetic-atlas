import json
from pathlib import Path
import sympy as s
A,C,Y,R,X,alpha,beta=s.symbols('A C Y R X alpha beta')
def qp(a,n,q): return s.prod(1-a*q**j for j in range(n))
checks={}
jac=[]
for n in range(1,9):
    F=s.expand(sum(s.rf(-n,k)*s.rf(C,k)*s.rf(A+k,n-k)*Y**k/s.factorial(k) for k in range(n+1)))
    assert s.expand(F.subs(C,0)-s.rf(A,n))==0
    assert s.expand(F.subs(A,1-n)-(-1)**n*s.rf(C,n)*Y**n)==0
    B=s.expand(sum(s.rf(-n,k)*s.rf(C,k)*R**(n-k)/s.factorial(k) for k in range(n+1)))
    assert s.expand(B-s.factorial(n)*s.assoc_laguerre(n,-n-C,-R))==0
    delta=s.discriminant(s.rf(A,n),A)
    expected=s.prod((j-i)**2 for i in range(n) for j in range(i+1,n))
    assert delta==expected and delta!=0
    if n<=6:
        subst=F.subs({A:alpha+1,C:n+alpha+beta+1,Y:(1-X)/2})
        assert s.expand(subst-s.factorial(n)*s.jacobi(n,alpha,beta,X))==0
    jac.append({'n':n,'split_discriminant':str(delta)})
checks['jacobi_endcap_split_fiber_infinity_and_coordinate']=jac
# Check the angular parameter identities directly before any finite expansion.
a,b,c,d,z,h,q=s.symbols('a b c d z h q',nonzero=True)
u=a*z;v=b*z;w=c/z;t=d/z
assert s.cancel(u*v-a*b*z*z)==0
assert s.cancel(u*w-a*c)==0
assert s.cancel(u*t-a*d)==0
assert s.cancel(u*v*w*t-a*b*c*d)==0
xang=(h*z+1/(h*z))/2
for j in range(8):
    paired=1-2*a*z*xang*q**j+(a*z)**2*q**(2*j)
    source=(1-a*h*z*z*q**j)*(1-a/h*q**j)
    assert s.cancel(paired-source)==0
    assert s.cancel((a*z)*(a/z)-a*a)==0
checks['continuous_q_hahn_and_q_meixner_pollaczek_angular_pair_j']=list(range(8))
# Independent finite-series versus recurrence check of Q_n=(q;q)_n P_n.
q0=s.Rational(2);a0=s.Rational(3);z0=s.Rational(5)
u0=a0*z0;v0=a0/z0
rec=[s.Integer(1),2*X-u0-v0]
for j in range(1,7):
    rec.append(s.expand((2*X-(u0+v0)*q0**j)*rec[j]-(1-q0**j)*(1-u0*v0*q0**(j-1))*rec[j-1]))
ids=[]
for n in range(1,8):
    series=0
    for k in range(n+1):
        coeff=qp(q0**(-n),k,q0)*q0**k/qp(q0,k,q0)
        pair=s.prod(1-2*u0*X*q0**j+u0*u0*q0**(2*j) for j in range(k))
        series+=coeff*pair*qp(a0*a0*q0**k,n-k,q0)
    qmp=series/(a0*z0)**n/qp(q0,n,q0)
    assert s.expand(qp(q0,n,q0)*qmp-rec[n])==0
    ids.append(n)
checks['q_meixner_pollaczek_prefactor_and_recurrence_degrees']=ids
out=Path(__file__).with_name('final_coordinate_diagnostics.json')
out.write_text(json.dumps(checks,indent=2))
print(json.dumps({'status':'all focused coordinate diagnostics passed','output':str(out)}))
