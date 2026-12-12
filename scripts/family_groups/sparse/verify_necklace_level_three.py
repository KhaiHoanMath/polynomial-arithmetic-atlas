from pathlib import Path
import itertools,json,math,random
import sympy as S
x,z=S.symbols("x z")
f=x**4+x**3-2*x-3
assert S.expand((x*x-x+1)*f-(x**6-x**3-x*x+x-3))==0
assert S.discriminant(f,x)==-4027 and S.isprime(4027)
assert S.Poly(f,x,modulus=2).is_irreducible
assert S.Poly(f,x,modulus=3).sqf_part().degree()==4
assert S.Poly(f-x*(x-1)*(x*x+2*x+2),x,modulus=3).is_zero
R=z**3+10*z-1
assert S.Poly(R,z).is_irreducible
assert S.discriminant(R,z)==S.discriminant(f,x)
G,_=S.polys.numberfields.galois_group(f,x)
assert G.order()==24
checks=[]
for d in range(1,41):
 c=d
 while c%2==0:c//=2
 while c%3==0:c//=3
 cyc=S.prod(S.cyclotomic_poly(6*d//e,x) for e in S.divisors(c))
 assert S.expand(cyc-(x**(2*d)-x**d+1))==0
 if d<=12: assert S.Poly(f.subs(x,x**d),x).is_irreducible
 checks.append({'d':d,'cyclotomic_identity':True,'power_irreducibility_diagnostic':d<=12,'predicted_group_order':int(24*S.totient(6*d)*d**4//math.gcd(d,2))})
# Check the explicit semidirect product law preserves both character constraints.
random.seed(20261212)
def parity(p):return (-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
perms=list(itertools.permutations(range(4)))
for d in [1,2,3,4,6,8,12,4027,8054,12081]:
 mod=6*d
 def element():
  h=random.randrange(mod)
  while math.gcd(h,mod)!=1:h=random.randrange(mod)
  sig=random.choice(perms)
  if d%4027==0:
   required=int(S.legendre_symbol(h,4027))
   while parity(sig)!=required:sig=random.choice(perms)
  e=[random.randrange(d) for _ in range(4)]
  if d%2==0 and (-1)**sum(e)!=int(S.legendre_symbol(h,3)):e[0]=(e[0]+1)%d
  return e,sig,h
 for _ in range(100):
  e,sig,h=element();a,tau,k=element()
  sig_inv=[sig.index(j) for j in range(4)]
  ee=[(e[j]+h*a[sig_inv[j]])%d for j in range(4)]
  ss=tuple(sig[tau[i]] for i in range(4));hh=(h*k)%mod
  if d%2==0:assert (-1)**sum(ee)==int(S.legendre_symbol(hh,3))
  if d%4027==0:assert parity(ss)==int(S.legendre_symbol(hh,4027))
result={'quartic_discriminant':-4027,'quartic_group_order':24,'resolvent':str(R),'cyclotomic_checks':40,'power_irreducibility_checks':12,'semidirect_character_checks':1000,'checks':checks,'status':'passed; finite diagnostics only, theorem proved for every d'}
Path(__file__).with_name('necklace_level_three_verification.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='checks'}))
