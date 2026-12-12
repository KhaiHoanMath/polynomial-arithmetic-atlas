"""Replay all finite group supplements without a factorization oracle."""
import json,math
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def add(a,b,p):
    z=[0]*max(len(a),len(b))
    for i,x in enumerate(a):z[i]=(z[i]+x)%p
    for i,x in enumerate(b):z[i]=(z[i]+x)%p
    return trim(z)
def mul(a,b,p):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
      for j,y in enumerate(b):z[i+j]=(z[i+j]+x*y)%p
    return trim(z)
def rem(a,b,p):
    a=a[:];iv=pow(b[-1],-1,p)
    while len(a)>=len(b) and a!=[0]:
      c=a[-1]*iv%p;k=len(a)-len(b)
      for j,x in enumerate(b):a[j+k]=(a[j+k]-c*x)%p
      trim(a)
    return a
def gcd(a,b,p):
    while b!=[0]:a,b=b,rem(a,b,p)
    return [x*pow(a[-1],-1,p)%p for x in a]
def modpow(a,k,f,p):
    b=[1]
    while k:
      if k&1:b=rem(mul(b,a,p),f,p)
      a=rem(mul(a,a,p),f,p);k//=2
    return b
def prime(n):return n>=2 and all(n%d for d in range(2,math.isqrt(n)+1))
def divisors(n):return [i for i in range(1,n+1) if n%i==0]
def irreducible(f,p):
    e=len(f)-1;z=[0,1];xp=z
    checks={e//q for q in divisors(e) if prime(q)}
    for k in range(1,e+1):
      xp=modpow(xp,p,f,p)
      if k in checks:assert gcd(f,add(xp,[0,p-1],p),p)==[1]
    assert rem(add(xp,[0,p-1],p),f,p)==[0]
def folded(n,r,N,p):
    a,b=[1],[0,1];T=(N+r+1)**2%p
    for j in range(1,n):
      c=j*(j+2*r)*(T-(j+r)**2)*pow(4*(2*j+2*r-1)*(2*j+2*r+1),-1,p)%p
      a,b=b,add([0]+b,[(-c*x)%p for x in a],p)
    assert all(b[j]==0 for j in range(1-n%2,n+1,2))
    return b[n%2::2]
def sufficient(m,cs,odd):
    if m<=2:return True
    if any(not any(c>b and c%b for c in cs) for b in divisors(m) if 1<b<m):return False
    if 2 in cs:return True
    return odd and (m<=3 or (m==4 and 3 in cs) or any(2<=c<=m-3 for c in cs))

def main():
    bridge=json.loads((ROOT/'hahn_prime_bridge.json').read_text())
    records=json.loads((ROOT/'hahn_small_certificates.json').read_text())
    assert {(a['r'],n) for a in bridge['shapes'] for n in a['exceptions']}=={(a['r'],a['n']) for a in records}
    count=0
    for a in records:
      n,r=a['n'],a['r'];m=n//2
      cs={(2*n+2*r+1-q)//2 for q in range(n+2*r+1,2*n+2*r+1) if prime(q)}-{1}
      assert sorted(cs)==a['tame_cycles'];odd=any(c%2==0 for c in cs)
      for b in a['modular']:
        p=b['p'];assert prime(p);fs=b['factors'];prod=[1]
        for f in fs:
          assert f[-1]==1;irreducible(f,p);prod=mul(prod,f,p)
        assert prod==folded(n,r,b['N'],p)
        assert gcd(prod,trim([(i*prod[i])%p for i in range(1,len(prod))]),p)==[1]
        ds=[len(f)-1 for f in fs];assert ds==b['degrees']
        cs|={d for i,d in enumerate(ds) if d>1 and all(math.gcd(d,e)==1 for j,e in enumerate(ds) if j!=i)}
        odd|=(m-len(ds))%2==1;count+=1
      assert sufficient(m,cs,odd),(n,r,cs)
      assert sorted(cs)==a['all_cycles'] and odd==a['odd']
    print(f'PASS: {len(records)} exceptional indices, {count} modular factorizations, all factors proved irreducible by Frobenius/gcd.')
if __name__=='__main__':main()
