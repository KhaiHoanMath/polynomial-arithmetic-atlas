from pathlib import Path
import sympy as s
import json
x=s.symbols('x'); E=[s.Poly(1,x),s.Poly(x,x)]
for n in range(2,52):E.append(s.Poly(x,x)*E[-1]-E[-2])
def v2(a):
 a=abs(int(a));r=0
 while a%2==0:a//=2;r+=1
 return r
checks=[]
for n in range(3,52,2):
 f=E[n]-2*E[n-1]
 assert (s.Poly(x*x-4,x)*f.diff()-2*((2*n+1)*s.Poly(x,x)-(5*n+1))*E[n-1])%f==0
 assert v2(f.discriminant())==n-1
 assert int(f.TC())==-2*(-1)**((n-1)//2)
 checks.append({'n':n,'degree':f.degree(),'discriminant_v2':n-1})
actual=[]
for n,m in [(1,2),(1,3),(1,4),(1,5),(1,6),(3,1),(3,2),(5,1)]:
 for eps in [-1,1]:
  f=E[n]-2*eps*E[n-1]
  p=s.Poly(f.as_expr().subs(x,x**m),x)
  group,_=s.polys.numberfields.galois_group(p)
  expected=int(m**n*s.factorial(n)*s.totient(m))
  assert group.order()==expected,(n,m,eps,group.order(),expected)
  actual.append({'n':n,'m':m,'epsilon':eps,'degree':p.degree(),'actual_order':int(group.order()),'expected_order':expected})
result={'symbolic_discriminant_and_derivative_checks':checks,'independent_small_galois_groups':actual,'status':'all checks passed','note':'The infinite conclusions follow from the written proof; these checks are diagnostics.'}
Path(__file__).with_name('odd_second_kind_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS:',len(checks),'symbolic checks;',len(actual),'independent Galois groups')
