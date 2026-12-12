"""Independent standard-library replay of the thirteen positive pair groups."""
from pathlib import Path
from fractions import Fraction as Q
import math,json
from verify_hahn_small_certificates import prime,divisors,mul,trim,gcd,irreducible

HERE=Path(__file__).resolve().parent
def folded(n,r,p=None):
    a,b=[Q(1)],[Q(0),Q(1)]
    for j in range(1,n):
        c=Q(j*(j+2*r),(2*j+2*r-1)*(2*j+2*r+1))
        z=[Q(0)]+b
        for i,x in enumerate(a):z[i]-=c*x
        a,b=b,z
    cs=b[n%2::2]
    return [x.numerator*pow(x.denominator,-1,p)%p for x in cs] if p else cs
def remainder(a,b):
    a=list(map(Q,a));b=list(map(Q,b))
    while len(a)>=len(b) and a!=[0]:
        t=a[-1]/b[-1];shift=len(a)-len(b)
        for i,x in enumerate(b):a[shift+i]-=t*x
        while len(a)>1 and a[-1]==0:a.pop()
    return a
def resultant(a,b):
    a,b=list(map(Q,a)),list(map(Q,b));out=Q(1)
    while len(b)>1:
        m,n=len(a)-1,len(b)-1;r=remainder(a,b)
        if r==[0]:return Q(0)
        k=len(r)-1;out*=(-1)**(m*n)*b[-1]**(m-k);a,b=b,r
    return out*b[0]**(len(a)-1)
def discriminant(cs):
    n=len(cs)-1
    if n<=1:return Q(1)
    return (-1)**(n*(n-1)//2)*resultant(cs,[i*cs[i] for i in range(1,n+1)])/cs[-1]
def square(a):
    a=Q(a);return a>=0 and math.isqrt(a.numerator)**2==a.numerator and math.isqrt(a.denominator)**2==a.denominator
def contains_alternating(m,cs):
    if m<=3:return True
    primitive=all(any(c>b and c%b for c in cs) for b in divisors(m) if 1<b<m)
    # The degree-five 3-cycle case is used only by the negative companion.
    return primitive and (2 in cs or (m in (4,5) and 3 in cs) or any(2<=c<=m-3 for c in cs))
def verify_factors(fs,p,expected):
    assert prime(p);prod=[1]
    for f in fs:assert f[-1]==1;irreducible(f,p);prod=mul(prod,f,p)
    assert prod==expected
    assert gcd(prod,trim([i*prod[i]%p for i in range(1,len(prod))]),p)==[1]
    ds=[len(f)-1 for f in fs]
    return ds,{d for i,d in enumerate(ds) if d>1 and all(math.gcd(d,e)==1 for j,e in enumerate(ds) if j!=i)}
def main():
    bridge=json.loads((HERE/'hahn_prime_bridge.json').read_text())
    rec=json.loads((HERE/'gegenbauer_band_group_certificates.json').read_text())
    assert {(r['r'],n) for r in bridge['shapes'] if r['r'] in range(1,14) for n in r['exceptions']}=={(r['r'],r['n']) for r in rec}
    count=0;alt=[];split=[];missing=[]
    for r in rec:
        R,n=r['r'],r['n'];m=n//2
        cs={(2*n+2*R+1-q)//2 for q in range(n+2*R+1,2*n+2*R+1) if prime(q)}-{1}
        assert sorted(cs)==r['tame_cycles']
        q=r['proper_packet_prime']
        if q is None:
            assert not any(0<(2*n+2*R+1-p)//2<m for p in range(n+2*R+1,2*n+2*R+1) if prime(p))
            assert m<=3;missing.append((R,n))
        else:assert prime(q) and n+2*R<q<=2*n+2*R and 0<(2*n+2*R+1-q)//2<m
        if r['pair_group']=='reducible':
            assert (R,n) in {(5,9),(10,4)};assert list(map(Q,r['coefficients']))==folded(n,R);split.append((R,n));continue
        for a in r['modular']:
            ds,cc=verify_factors(a['factors'],a['p'],folded(n,R,a['p']));assert ds==a['degrees'];cs|=cc;count+=1
        assert contains_alternating(m,cs),(R,n,cs)
        assert sorted(cs)==r['all_cycles']
        if m==1:expected='S'
        else:
            D=discriminant(folded(n,R));assert D==Q(r['discriminant']);expected='A' if square(D) else 'S'
        assert r['pair_group']==expected
        if expected=='A':alt.append((R,n))
    assert alt==[(2,7)] and split==[(5,9),(10,4)]
    print(f'PASS: {len(rec)} positive-band finite cases, {count} exact factorizations, sole alternating pair case (2,7), two split folds, all missing packets degree <=3.')
if __name__=='__main__':main()
