#!/usr/bin/env python3
"""Replay the exact finite inputs to the complete Catalan-section theorem.

Sources: S. Seki, arXiv:2609.10526v1, Lemma 2.1, Proposition 2.3 and
Theorem 1.1; K.-H. Nguyen-Dang, hexagon:2610.00527v3, Lemma 5.3,
Tables 3--4 and Sections 5.1--5.7.  This verifies finite proof inputs,
not the infinite arguments.  It reconstructs all Catalan coefficients;
modular irreducibility is verified by Rabin's exact criterion, and the
small Galois witnesses by Frobenius gcd degrees, without a factorization
or Galois-group black box.  python-flint supplies only exact arithmetic.
"""
from pathlib import Path
from fractions import Fraction
from math import comb, gcd, isqrt, prod
from functools import reduce
from bisect import bisect_right
import argparse,json,time
from flint import nmod_poly, fmpz_poly

PRIME_BRIDGE = [
 (33,39,[41,43]),(40,45,[47,53]),(46,57,[59,61]),
 (55,69,[71,73]),(67,81,[83,89]),(82,105,[107,109]),
 (105,135,[137,139]),(136,177,[179,181]),(172,225,[227,229]),
 (220,281,[283,293]),(280,357,[359,373]),(348,459,[461,463]),
 (451,597,[599,601]),(598,785,[787,797]),(775,1029,[1031,1033]),
 (1030,1365,[1367,1373]),(1359,1787,[1789,1811]),
 (1788,2379,[2381,2383]),(2377,3165,[3167,3169]),
 (3165,4215,[4217,4219]),(4194,5571,[5573,5591]),
 (5514,7347,[7349,7351]),(7344,9779,[9781,9787,9791]),
 (9757,13005,[13007,13009]),(13000,17325,[17327,17333])]

# n, prime giving (1,n-1), prime giving one 2-cycle and only odd others,
# complete factor-degree partition at the latter prime.
SMALL_GROUPS = [
 (3,5,5,[1,2]),(4,2,7,[1,1,2]),(5,3,53,[2,3]),
 (6,5,19,[1,2,3]),(7,23,53,[2,5]),(8,47,29,[1,1,1,2,3]),
 (9,41,23,[1,1,2,5]),(10,61,7,[1,2,7]),(11,37,7,[1,1,2,7]),
 (12,103,37,[2,5,5]),(13,53,37,[1,1,1,1,2,7]),
 (14,53,37,[1,2,11]),(15,47,107,[1,2,3,9]),(16,211,127,[1,2,13]),
 (17,53,7,[1,2,3,11]),(18,53,7,[1,1,2,3,11]),
 (19,59,13,[1,2,3,13]),(20,191,13,[1,1,2,3,13]),
 (21,73,7,[1,2,9,9]),(22,139,59,[1,2,5,7,7]),
 (23,83,97,[1,1,2,5,7,7]),(24,73,79,[2,7,15]),
 (25,127,83,[1,1,2,21]),(26,13,59,[1,1,1,2,21]),
 (27,421,5,[1,2,3,21]),(28,281,5,[1,1,2,3,21]),
 (29,97,13,[1,1,2,25]),(30,379,179,[2,9,19]),
 (31,113,149,[2,29]),(32,311,97,[1,2,29])]

ODD_INERTIA = {5:7,7:11,9:11,11:19,13:19,15:19,17:19,19:23,21:23,
 23:31,25:31,27:31,29:31,31:43,8:13,10:13,12:17,14:17,
 16:29,18:29,20:29,22:29,24:29,26:29,28:37,30:37,32:37}
DISCRIMINANTS = [(2,-7,7),(3,-543,181),(4,533489,4409),
 (6,-1318026434480736,181)]

def prime(n):
 return n>=2 and (n==2 or n%2 and all(n%d for d in range(3,isqrt(n)+1,2)))

def primes_upto(n):
 s=bytearray(b'\1')*(n+1);s[:2]=b'\0\0'
 for p in range(2,isqrt(n)+1):
  if s[p]:s[p*p:n+1:p]=b'\0'*((n-p*p)//p+1)
 return [p for p in range(2,n+1) if s[p]]

def catalan(n):return comb(2*n,n)//(n+1)

def qcoeff(n):return [catalan(j) for j in range(n,-1,-1)]

def rabin_irreducible(f,p):
 n=f.degree(); assert n>=1 and int(f[n])==1
 checks={n//q for q in range(2,n+1) if n%q==0 and prime(q)}
 x=nmod_poly([0,1],p)%f;h=x
 for j in range(1,n+1):
  h=h.pow_mod(p,f)
  if j in checks and f.gcd(h-x).degree()!=0:return False
 return h==x

def check_factor_degrees(n,p,degrees):
 assert prime(p) and sum(degrees)==n
 f=nmod_poly(qcoeff(n),p)
 assert f.degree()==n and f.gcd(f.derivative()).degree()==0,(n,p,'not squarefree')
 x=nmod_poly([0,1],p);h=x
 # Every expected degree is <=n; gcds with X^(p^j)-X specify each multiplicity.
 for j in range(1,n+1):
  h=h.pow_mod(p,f)
  expected=sum(d for d in degrees if j%d==0)
  assert f.gcd(h-x).degree()==expected,(n,p,j,expected)

def check_small_irreducibility(path):
 rows=json.loads(path.read_text())
 assert [r['n'] for r in rows]==list(range(1,320))
 for row in rows:
  n,p=row['n'],row['prime'];assert prime(p)
  assert rabin_irreducible(nmod_poly(qcoeff(n),p),p),(n,p)
 return len(rows)

def check_seki_inputs():
 n=320;rho=Fraction(31,8);cs=[catalan(j) for j in range(n+2)]
 delta=rho**(n+1)+sum(Fraction(6*cs[n-j],n-j+2)*rho**j for j in range(1,n+1))
 assert delta<4*cs[n]
 assert Fraction(cs[n+1],cs[n])==Fraction(641,161)
 assert rho*(8-Fraction(641,161))<4*Fraction(641,161)
 assert 16-rho*rho<1 and 7**2<2**6
 assert (3*n*(n+1))**5 < 2**(6*n)
 # Rosser--Schoenfeld Theorem 4 applies past 563. For n>=8192,
 # log(n+1),log(2n)>9 and .693<log(2)<.694 give the displayed lower bound.
 assert Fraction(5,6)-Fraction(19,18*8192)>Fraction(6,5)*Fraction(347,500)
 ps=primes_upto(16384)
 for n in range(320,8192):
  z=prod(ps[bisect_right(ps,n+1):bisect_right(ps,2*n)])
  assert z**5>2**(6*n),n
 return 7872

def check_prime_bridge():
 covered=set()
 for low,high,ps in PRIME_BRIDGE:
  assert all(prime(p) for p in ps)
  assert all(high+1<p and 3*p<=4*low for p in ps)
  assert reduce(gcd,((p-1)//2 for p in ps))==1
  assert {p%4 for p in ps}=={1,3}
  covered.update(range(low,high+1))
 assert covered==set(range(33,17326))
 # Rational end-point estimates in Lemma 5.3 and Section 5.4.
 assert Fraction(4144,1000)**2*Fraction(4,3)<Fraction(24,5)**2<25
 assert Fraction(1000,6)-Fraction(1,2)-5*32>0
 assert Fraction(30,31)*(Fraction(1,3)-Fraction(1,16384)-Fraction(3,80))==Fraction(72689,253952)>Fraction(2,7)
 assert Fraction(5,18)<Fraction(2,7)
 assert 16384**2>40**5
 assert 10*(Fraction(1,40)+Fraction(1,16384))==Fraction(2053,8192)<Fraction(2,7)
 return len(PRIME_BRIDGE)

def check_local_finite_identities():
 count=0
 for n in range(2,65):
  for p in primes_upto(2*n):
   if p<=n+1:continue
   k=(p-1)//2;d=n-k
   assert 1<=d<n/2
   f=nmod_poly(qcoeff(n),p);g=nmod_poly(qcoeff(k),p);x=nmod_poly([0,1],p)
   assert f==x**d*g
   assert 2*g==x**(k+1)-(x-4)**(k+1)
   assert g.gcd(g.derivative()).degree()==0
   assert (x**p+x-4)%g==0
   assert catalan(n)%p==0 and catalan(n)%(p*p)!=0
   count+=1
 return count

def check_small_groups():
 assert [r[0] for r in SMALL_GROUPS]==list(range(3,33))
 for n,p,q,ds in SMALL_GROUPS:
  assert ds.count(2)==1 and all(d%2 or d==2 for d in ds)
  check_factor_degrees(n,p,[1,n-1]);check_factor_degrees(n,q,ds)
 for n,p in ODD_INERTIA.items():
  assert prime(p) and n+1<p<=2*n
  d=n-(p-1)//2;assert d>=2 and d%2==0
 assert set(ODD_INERTIA)|{n for n,_,_ in DISCRIMINANTS}==set(range(2,33))
 for n,D,p in DISCRIMINANTS:
  actual=int(fmpz_poly(qcoeff(n)).discriminant())
  assert actual==D and prime(p) and p>n and D%p==0 and D%(p*p)!=0
 return 60

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--groups-only',action='store_true')
 parser.add_argument('--certificates',type=Path,default=Path(__file__).resolve().parents[1]/'content'/'named-updates'/'2026-12-09-continuation'/'catalan-small-irreducibility.json')
 args=parser.parse_args();t=time.monotonic()
 counts={'prime_interval_rows':check_prime_bridge(),'small_group_reductions':check_small_groups(),
  'local_identity_checks':check_local_finite_identities()}
 if not args.groups_only:
  counts['small_irreducibility_witnesses']=check_small_irreducibility(args.certificates)
  counts['prime_product_bridge']=check_seki_inputs()
 print(json.dumps({'status':'passed','checks':counts,'seconds':round(time.monotonic()-t,3)},indent=2))

if __name__=='__main__':main()
