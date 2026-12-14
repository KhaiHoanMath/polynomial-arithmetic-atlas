"""Exact native-normalization certificate for the explicit q-Charlier D8 example."""
from pathlib import Path
from hashlib import sha256
import json
import sympy as S
x,t,q,W,z,Y=S.symbols('x t q W z Y')
def qp(a,n):return S.prod(1-a*q**j for j in range(n))
C=sum(qp(q**-2,j)*qp(W,j)/qp(q,j)*(-q**3/z)**j for j in range(3))
closed=1+q*(q+1)*(1-W)/z+q**3*(1-W)*(1-q*W)/z**2
assert S.cancel(C-closed)==0
native=S.cancel(C.subs({q:-S.Rational(1,3),W:1-4/(x*x-1)**2,z:4*t*t/9}))
p1=t*x*x-x-t;p2=t*x*x+x-t
f4=t*t*x**4+(1-2*t*t)*x*x+t*t-2
product=S.expand(p1*p2*f4)
assert S.cancel(t**4*(x*x-1)**4*native-product)==0
Delta=1+4*t*t;norm=(t*t-2)/(t*t)
assert S.expand(S.discriminant(p1,x)-Delta)==0
assert S.expand(S.discriminant(p2,x)-Delta)==0
assert S.expand(S.discriminant(t*t*Y*Y+(1-2*t*t)*Y+t*t-2,Y)-Delta)==0
assert S.gcd(t*t-2,Delta)==1
assert S.gcd(t*t-2,S.diff(t*t-2,t))==1
assert S.gcd(Delta,S.diff(Delta,t))==1
assert S.resultant(t*t-2,Delta,t)==81
for polynomial,degree in [(p1,2),(p2,2),(f4,4)]:
    _,factors=S.Poly(polynomial,x,domain=S.QQ.frac_field(t)).factor_list()
    assert len(factors)==1 and factors[0][1]==1 and factors[0][0].degree()==degree
special=S.expand(product.subs(t,1))
assert special==x**8-4*x**6+3*x**4+2*x*x-1
special_factors=[p1.subs(t,1),p2.subs(t,1),f4.subs(t,1)]
for polynomial in special_factors:assert S.Poly(polynomial,x,domain=S.QQ).is_irreducible
group,_=S.galois_group(special_factors[2],x)
assert group.order()==8
out={'status':'PASS','base_q':'-1/3','native_normalization':'2phi1(q^-2,W;0;q,-q^3/z)',
 'spectral_map':'1-4/(X^2-1)^2','parameter_map':'4*t^2/9',
 'clearing_factor':'t^4*(X^2-1)^4','irreducible_factor_degrees':[2,2,4],
 'seed_discriminant':str(Delta),'quartic_radical_norm':str(norm),
 'squarefree_numerator_resultant':81,'geometric_and_arithmetic_joint_group':'D8, order 8',
 'exact_constant_field':'Q','t_equals_one_polynomial':str(special),
 't_equals_one_irreducible_factors':[str(p) for p in special_factors],
 'exact_quartic_galois_group_order':int(group.order()),
 'note':'The companion direct proof establishes the whole joint field, not just the quartic component or a numerical specialization.'}
out['certificate_sha256']=sha256(Path(__file__).read_bytes()).hexdigest()
Path(__file__).with_name('explicit_q_charlier_D8_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','irreducible_factors':[2,2,4],'joint_group_order':8,
 'integer_specialization':str(special)}))
