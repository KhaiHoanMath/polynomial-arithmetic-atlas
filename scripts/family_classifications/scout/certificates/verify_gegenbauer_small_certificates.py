"""Independent exact replay for the two numerical Gegenbauer pair groups."""
import json,math
from fractions import Fraction as Q
from pathlib import Path
from verify_hahn_small_certificates import prime,divisors,mul,add,trim,gcd,irreducible,sufficient
ROOT=Path(__file__).resolve().parent
def folded_mod(n,r,p):
    a,b=[1],[0,1]
    for j in range(1,n):
      c=j*(j+2*r)*pow((2*j+2*r-1)*(2*j+2*r+1),-1,p)%p
      a,b=b,add([0]+b,[(-c*x)%p for x in a],p)
    return b[n%2::2]
def cubic_discriminant(n,r):
    a,b=[Q(1)],[Q(0),Q(1)]
    for j in range(1,n):
      c=Q(j*(j+2*r),(2*j+2*r-1)*(2*j+2*r+1))
      z=[Q(0)]+b
      for i,x in enumerate(a):z[i]-=c*x
      a,b=b,z
    f=b[n%2::2];assert len(f)==4 and f[3]==1
    d,c,b=f[:3]
    return b*b*c*c-4*c**3-4*b**3*d-27*d*d+18*b*c*d
def is_square(q):
    return q>=0 and math.isqrt(q.numerator)**2==q.numerator and math.isqrt(q.denominator)**2==q.denominator
def main():
    bridge=json.loads((ROOT/'hahn_prime_bridge.json').read_text())
    rec=json.loads((ROOT/'gegenbauer_small_certificates.json').read_text())
    assert {(a['r'],n) for a in bridge['shapes'] if a['r'] in(2,3) for n in a['exceptions']}=={(a['r'],a['n']) for a in rec}
    count=0;exceptions=[];no_packet=[]
    for a in rec:
      n,r=a['n'],a['r'];m=n//2
      cs={(2*n+2*r+1-q)//2 for q in range(n+2*r+1,2*n+2*r+1) if prime(q)}-{1}
      assert sorted(cs)==a['tame_cycles'];odd=any(c%2==0 for c in cs)
      for b in a['modular']:
        p=b['p'];assert prime(p);prod=[1];fs=b['factors']
        for f in fs:assert f[-1]==1;irreducible(f,p);prod=mul(prod,f,p)
        assert prod==folded_mod(n,r,p)
        assert gcd(prod,trim([(i*prod[i])%p for i in range(1,len(prod))]),p)==[1]
        ds=[len(f)-1 for f in fs];assert ds==b['degrees']
        cs|={d for i,d in enumerate(ds) if d>1 and all(math.gcd(d,e)==1 for j,e in enumerate(ds) if j!=i)}
        odd|=(m-len(ds))%2==1;count+=1
      if 'discriminant' in a:
        D=cubic_discriminant(n,r);assert D==Q(a['discriminant'])
        expected='A' if is_square(D) else 'S'
        assert m==3
      else:
        assert sufficient(m,cs,odd),(n,r,cs)
        expected='S'
      assert a['pair_group']==expected
      if expected=='A':exceptions.append((r,n,m))
      q=a['proper_packet_prime']
      if q is None:no_packet.append((r,n))
      else:assert prime(q) and n+2*r<q<=2*n+2*r and 0<(2*n+2*r+1-q)//2<m
      assert sorted(cs)==a['all_cycles'] and odd==a['odd']
    assert exceptions==[(2,7,3)]
    assert no_packet==[(2,2),(2,3),(3,2),(3,3),(3,5)]
    print(f'PASS: all {len(rec)} finite cases; {count} modular factorizations; only alternating case (r,n)=(2,7).')
if __name__=='__main__':main()
