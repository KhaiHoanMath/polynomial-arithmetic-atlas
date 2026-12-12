"""Standard-library replay of every half-integral Laguerre group supplement."""
import json,math
from pathlib import Path
from verify_hahn_small_certificates import prime,divisors,mul,trim,gcd,irreducible
ROOT=Path(__file__).resolve().parent
BRIDGE=ROOT.parent.parent/'root'/'half_band_prime_bridge.json'
def coefficients(n,a):
    cs=[0]*(n+1);prod=1
    for k in range(n,-1,-1):
      cs[k]=(-1)**(n-k)*math.comb(n,k)*prod
      if k:prod*=a+2*k
    return cs
def discrim(n,a):
    d=2**(n*(n-1)//2)
    for j in range(2,n+1):d*=j**j*(a+2*j)**(j-1)
    return d
def alternating(n,cs):
    primitive=all(any(c>b and c%b for c in cs) for b in divisors(n) if 1<b<n)
    return primitive and (2 in cs or any(2<=c<=n-3 for c in cs))
def main():
    bridge=json.loads(BRIDGE.read_text());rec=json.loads((ROOT/'half_band_laguerre_group_certificates.json').read_text())
    assert {(a['a'],n) for a in bridge['shapes'] for n in a['exceptions']}=={(a['a'],a['n']) for a in rec}
    count=0;alts=[]
    for row in rec:
      a,n=row['a'],row['n'];cs=set()
      for t in row['tame']:
        q,j=t['q'],t['j'];v=a+2*j
        assert t['value']==v and prime(q) and q>n and 1<=j<n
        assert v%q==0 and v%(q*q)!=0
        if j>1:cs.add(j)
      for t in row['modular']:
        p=t['p'];assert prime(p);fs=t['factors'];prod=[1]
        for f in fs:assert f[-1]==1;irreducible(f,p);prod=mul(prod,f,p)
        assert prod==[x%p for x in coefficients(n,a)]
        assert gcd(prod,trim([(i*prod[i])%p for i in range(1,len(prod))]),p)==[1]
        ds=[len(f)-1 for f in fs];assert ds==t['degrees']
        cs|={d for i,d in enumerate(ds) if d>1 and all(math.gcd(d,e)==1 for j,e in enumerate(ds) if j!=i)}
        count+=1
      assert alternating(n,cs),(a,n,cs)
      assert sorted(cs)==row['all_cycles']
      D=discrim(n,a);sq=D>=0 and math.isqrt(D)**2==D
      assert sq==row['discriminant_square']
      if sq:alts.append((a,n))
    expected=[(-35,32),(-33,32),(-27,24),(-27,25),(-25,24),(-25,25),(-19,16),(-17,16),(-11,8),(-11,9),(-9,8),(-9,9)]
    assert alts==expected
    print(f'PASS: {len(rec)} exceptional cases, {count} modular factorizations, all irreducible factors certified; exactly12alternating cases.')
if __name__=='__main__':main()
