"""Independent standard-library verification; no factorization/Galois routine."""
from pathlib import Path
from fractions import Fraction
from math import comb,gcd,lcm,isqrt
import json

HERE=Path(__file__).resolve().parent

def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))

def pfactors(n):
    out=[]
    for j in range(2,isqrt(n)+1):
        if n%j==0:
            out.append(j)
            while n%j==0:n//=j
    if n>1:out.append(n)
    return out

def coeffs(u,n):
    c=[0]*(n+1);prod=1
    for j in range(n,-1,-1):
        c[j]=(-1)**(n+j)*comb(n,j)*prod
        prod*=2*j+2*u+1
    return c

def val(a,q):
    assert a
    k=0
    while a%q==0:k+=1;a//=q
    return k

def lower_hull(c,q):
    h=[]
    for j,a in enumerate(c):
        y=val(a,q)
        while len(h)>1 and (h[-1][1]-h[-2][1])*(j-h[-1][0])>=(y-h[-1][1])*(h[-1][0]-h[-2][0]):h.pop()
        h.append((j,y))
    return h

def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a

def remainder(a,b,q):
    a=trim([x%q for x in a]);b=trim([x%q for x in b]);inv=pow(b[-1],-1,q)
    while len(a)>=len(b) and a!=[0]:
        t=a[-1]*inv%q;off=len(a)-len(b)
        for j,x in enumerate(b):a[off+j]=(a[off+j]-t*x)%q
        trim(a)
    return a

def multiply(a,b,q):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%q
    return trim(c)

def difference(a,b,q):
    c=[0]*max(len(a),len(b))
    for i in range(len(c)):c[i]=((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%q
    return trim(c)

def pgcd(a,b,q):
    while b!=[0]:a,b=b,remainder(a,b,q)
    inv=pow(a[-1],-1,q)
    return [x*inv%q for x in a]

def power(a,k,f,q):
    z=[1]
    while k:
        if k&1:z=remainder(multiply(z,a,q),f,q)
        a=remainder(multiply(a,a,q),f,q);k//=2
    return z

def irreducible(f,q):
    n=len(f)-1
    if n==1:return True
    if difference(power([0,1],q**n,f,q),[0,1],q)!=[0]:return False
    return all(pgcd(f,difference(power([0,1],q**(n//ell),f,q),[0,1],q),q)==[1]
               for ell in pfactors(n))

def main():
    J=json.loads((HERE/'half_band_radical_certificates.json').read_text())
    mixed={}
    for e in J['mixed_newton_certificates']:
        u,n,q=e['u'],e['n'],e['q']
        assert -18<=u<=45 and 5<=n<94 and prime(q)
        h=lower_hull(coeffs(u,n),q)
        assert [list(t) for t in h]==e['hull']
        slopes=[Fraction(y2-y1,x2-x1) for (x1,y1),(x2,y2) in zip(h,h[1:])]
        assert len(slopes)>1 and [str(x) for x in slopes]==e['slopes']
        diff=slopes[0]-slopes[-1]
        assert abs(diff.numerator)==e['difference_numerator'] in (1,4)
        assert diff.denominator==e['difference_denominator']
        mixed[u,n]=set()
    assert len(mixed)==113
    cached_factors=set();count=0
    for e in J['kummer_frobenius_certificates']:
        u,n,p,q=e['u'],e['n'],e['p'],e['q']
        assert (u,n) in mixed and prime(p) and p<=n and prime(q) and q>2 and (q-1)%p==0
        assert p not in mixed[u,n];mixed[u,n].add(p)
        c=coeffs(u,n);assert c[0]%q
        rows=e['factors'];period=lcm(*(r['degree'] for r in rows))
        assert period==e['frobenius_power']
        product=[1];symbols=[]
        for row in rows:
            f=row['factor_ascending'];dd=row['degree']
            assert f[-1]==1 and f[0] and len(f)-1==dd
            key=(q,tuple(f))
            if key not in cached_factors:
                assert irreducible(f,q),key
                cached_factors.add(key)
            product=multiply(product,f,q)
            norm=(-1)**dd*f[0]*pow(pow(2,dd,q),-1,q)%q
            assert norm==row['root_norm']
            symbol=pow(norm,((q-1)//p)*(period//dd),q)
            assert symbol==row['symbol'] and pow(symbol,p,q)==1
            symbols.append(symbol)
            count+=1
        assert product==trim([a%q for a in c])
        deriv=[j*product[j]%q for j in range(1,len(product))]
        assert pgcd(product,trim(deriv),q)==[1]
        assert len(set(symbols))>1
    for (u,n),pp in mixed.items():
        assert pp=={p for p in range(2,n+1) if prime(p)}
    # Independently check every other finite pair in the interval.
    P=json.loads((HERE/'half_band_packet_candidates.json').read_text())
    covered=set(mixed)
    for z in P['found']:
        u,n,q,j=z['u'],z['n'],z['q'],z['j']
        assert prime(q) and q>n and 1<=j<n and val(2*j+2*u+1,q)==1
        assert (u,n) not in covered;covered.add((u,n))
    assert covered=={(u,n) for u in range(-18,46) for n in range(5,94)}
    result={'status':'passed','exceptional_pairs':len(mixed),
            'prime_witnesses':len(J['kummer_frobenius_certificates']),
            'factor_records':count,'distinct_irreducible_factors_checked':len(cached_factors),
            'complete_finite_pairs':len(covered),'uses_factorization_or_galois_routine':False}
    (HERE/'half_band_radical_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
