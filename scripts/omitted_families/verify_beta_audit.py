"""Independent finite checks of the written beta formulas, not the proofs."""
from math import comb, factorial
import json
import sympy as s
from sympy.combinatorics import Permutation, PermutationGroup
X,T=s.symbols('X T')
checks={'discriminants':0,'product_discriminants':0,'cycle_groups':0,'constant_squareclasses':0,'sign_constraint_ranks':0}
for a,b in [(2,2),(2,3),(3,3),(2,5),(5,5),(3,7)]:
 d=a+b-1
 f=s.expand(sum(s.binomial(d,j)*X**j*(1-X)**(d-j) for j in range(a,d+1)))
 c=(-1)**(b-1)*comb(d-1,a-1)
 A=(-1)**(d*(d-1)//2+a-1)*d**d*c**(d-1)
 D=A*T**(a-1)*(1-T)**(b-1)
 assert s.expand(s.discriminant(f-T,X)-D)==0
 checks['discriminants']+=1
 u=s.Rational((-1)**((d+1)*(a-1))*A**(d+1),c**(d-1))
 R=d**(d*(d+1)//2)*c**(d*(d-1)//2)
 sign=(-1)**(d*(d*d-1)//2)
 assert u==sign*R**2
 if a%2 and b%2:
  eta=(-1)**((d-1)//2)*d
  h=(d*c)**((d-1)//2)*T**((a-1)//2)*(T-1)**((b-1)//2)
  assert s.expand(D-eta*h*h)==0
 if d<=9:
  prod=s.resultant(f-T,D.subs(T,X),X)/c**(d-1)
  assert s.expand(D*prod-u*(T**(a-1)*(1-T)**(b-1))**2)==0
  checks['product_discriminants']+=1
for a in range(2,11):
 for b in range(2,11):
  d=a+b-1
  sigma=Permutation([list(range(a))],size=d)
  tau=Permutation([[0]+list(range(a,d))],size=d)
  group=PermutationGroup(sigma,tau)
  assert group.order()==factorial(d)//(2 if a%2 and b%2 else 1)
  checks['cycle_groups']+=1
for a in range(2,41):
 for b in range(2,41):
  d=a+b-1
  assert (-1)**(d*(d*d-1)//2)==(1 if d%2 else (-1)**(d//2))
  checks['constant_squareclasses']+=1
for d in range(3,9):
 for n in range(2,5):
  I=(d**n-1)//(d-1)
  J=(d**(n-1)-1)//(d-1)
  rows=[]
  for v in range(J):
   row=1<<v
   for child in range(d*v+1,d*v+d+1): row^=1<<child
   rows.append(row)
  basis={}
  for row in rows:
   while row:
    j=row.bit_length()-1
    if j not in basis:
     basis[j]=row
     break
    row^=basis[j]
  assert len(basis)==J
  assert all((row.bit_count()%2)==((d+1)%2) for row in rows)
  checks['sign_constraint_ranks']+=1
print(json.dumps({'status':'passed','checks':checks,'scope':'Independent finite identity and group checks supporting the written proof audit.'},indent=2))
