from pathlib import Path
import sympy as s
import json
x=s.symbols('x');D=[s.Poly(2,x),s.Poly(x,x)]
for n in range(2,52):D.append(s.Poly(x,x)*D[-1]-D[-2])
def v2(a):
 a=abs(int(a));r=0
 while a%2==0:a//=2;r+=1
 return r
checks=[]
for n in range(3,52,2):
 F=D[n]-2*D[n-1];delta=int(n%3==0);R=F.exquo(s.Poly(x-1,x)) if delta else F
 assert (s.Poly(x*x-4,x)*F.diff()-2*((2*n-1)*s.Poly(x,x)-(5*n-4))*D[n-1])%F==0
 assert v2(R.discriminant())==n-1-2*delta
 assert (-1)**R.degree()*int(R.TC())==4*(-1)**((n-1)//2)
 checks.append({'n':n,'degree':R.degree(),'discriminant_v2':n-1-2*delta})
actual=[]
for n,m in [(3,1),(3,2),(3,3),(5,1)]:
 for eps in [-1,1]:
  F=D[n]-2*eps*D[n-1]
  R=F.exquo(s.Poly(x-eps,x)) if n%3==0 else F
  p=s.Poly(R.as_expr().subs(x,x**m),x)
  group,_=s.polys.numberfields.galois_group(p)
  expected=int(m**R.degree()*s.factorial(R.degree())*s.totient(m))
  assert int(group.order())==expected,(n,m,eps,group.order(),expected)
  actual.append({'n':n,'m':m,'epsilon':eps,'degree':p.degree(),'actual_order':int(group.order()),'expected_order':expected})
F5=D[5]-2*D[4]
assert F5.discriminant()==16*81*587
linears=[]
for m in range(1,21):
 for eps in [-1,1]:
  f=s.Poly(x**m-4*eps,x)
  factors=s.factor_list(f)[1]
  expected=[m] if (m%2 or (eps==-1 and m%4)) else ([m//2,m//2])
  assert sorted(g.degree() for g,e in factors for _ in range(e))==expected,(m,eps,factors)
  linears.append({'m':m,'epsilon':eps,'factor_degrees':expected})
result={'symbolic_discriminant_and_derivative_checks':checks,'independent_small_galois_groups':actual,'linear_boundary_factorizations':linears,'status':'all checks passed','note':'The infinite conclusions follow from the written proof; these checks are diagnostics.'}
Path(__file__).with_name('odd_first_kind_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS:',len(checks),'symbolic checks;',len(actual),'independent Galois groups;',len(linears),'linear factorizations')
