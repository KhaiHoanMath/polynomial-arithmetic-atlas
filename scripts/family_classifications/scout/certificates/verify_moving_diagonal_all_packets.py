"""Independent standard-library verification of all moving-diagonal packet inputs."""
from pathlib import Path
from bisect import bisect_right
from math import gcd,isqrt,lcm
from fractions import Fraction as Q
import json

HERE=Path(__file__).resolve().parent
def oddpart(n):
    while n%2==0:n//=2
    return n
def multiply(a,b,p):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]=(out[i+j]+x*y)%p
    return out
def main():
    if not __debug__:raise RuntimeError('Do not run with -O; assertions are proof checks.')
    expected=json.loads((HERE/'moving_diagonal_all_packets_bridge.json').read_text())
    cutoff=1<<20;lim=2*cutoff
    sieve=bytearray(b'\1')*(lim+1);sieve[:2]=b'\0\0'
    for p in range(2,isqrt(lim)+1):
        if sieve[p]:sieve[p*p::p]=b'\0'*(((lim-p*p)//p)+1)
    primes=[p for p in range(2,lim+1)if sieve[p]]
    badw=[];badx=[];badz=[];checks=0
    for m in range(2,cutoff):
        i=bisect_right(primes,m);gw=gx=gz=0
        while i<len(primes)and primes[i]<=2*m-1:
            q=primes[i];j=(q-1)//2;i+=1
            assert q>m and 1<=j<m and q==2*j+1 and 2*m+1<3*q and q*q>2*m+1
            vw=(m-j)//gcd(m,j);vx=2*j//gcd(2*j,m-j);vz=j//gcd(m,j)
            assert oddpart(vx)==oddpart(vz)
            gw=gcd(gw,vw);gx=gcd(gx,oddpart(vx));gz=gcd(gz,oddpart(vz));checks+=1
            if gw==gx==gz==1:break
        if gw!=1:badw.append([m,gw])
        if gx!=1:badx.append([m,gx])
        if gz!=1:badz.append([m,gz])
    actual={'cutoff':cutoff,'checked_indices':cutoff-2,'prime_records_examined':checks,
            'fold_exceptions':badw,'x_odd_exceptions':badx,'z_odd_exceptions':badz}
    assert actual==expected
    assert badw==[[5,2]] and badx==badz==[[5,3]]
    primes1=[q for q in primes if q%4==1]
    even_bad=[]
    for m in range(5,cutoff):
        q=primes1[bisect_right(primes1,m)]
        if q>2*m-1:even_bad.append(m)
    even_record={'cutoff':cutoff,'checked_indices':cutoff-5,
                 'residue_modulus':4,'prime_residue':1,'exceptions':even_bad}
    assert even_record==json.loads((HERE/'moving_diagonal_even_index_bridge.json').read_text())
    assert even_bad==[5,6]
    z_bad=[];z_even=[];z_checks=0
    for m in range(2,cutoff):
        i=bisect_right(primes,m);g=0
        while i<len(primes)and primes[i]<=2*m-1:
            q=primes[i];j=(q-1)//2;i+=1
            g=gcd(g,j//gcd(j,m));z_checks+=1
            if g==1:break
        if g!=1:z_bad.append([m,g])
        if g%2==0:z_even.append(m)
    z_record={'cutoff':cutoff,'checked_indices':cutoff-2,
              'prime_records_examined':z_checks,'full_gcd_exceptions':z_bad,
              'even_gcd_indices':z_even}
    assert z_record==json.loads((HERE/'moving_diagonal_z_full_packet_bridge.json').read_text())
    assert z_bad==[[3,2],[5,3]]and z_even==[3]

    from math import comb
    def valuation(a,p):
        x,y=a.numerator,a.denominator;e=0
        while x%p==0:x//=p;e+=1
        while y%p==0:y//=p;e-=1
        return e
    def hull(points):
        out=[]
        for point in points:
            while len(out)>1 and Q(out[-1][1]-out[-2][1],out[-1][0]-out[-2][0])>=Q(point[1]-out[-1][1],point[0]-out[-1][0]):
                out.pop()
            out.append(point)
        return out
    for m,q,vertices in ((5,7,[(0,0),(3,-1),(5,0)]),
                          (6,3,[(0,0),(4,-1),(6,0)])):
        translated=[Q(comb(m,j),2*j+1)for j in range(m+1)]
        assert hull([(j,valuation(v,q))for j,v in enumerate(translated)])==vertices

    cert=json.loads((HERE/'moving_diagonal_fold_square_certificate.json').read_text())
    assert (cert['a'],cert['b'],cert['n'],cert['p'],cert['q'])==(-11,2,5,2,31)
    c=[Q(1)]
    for k in range(5):c.append(c[-1]*Q(-11+2*k,2*(k+1)))
    c=[v/c[-1]for v in c]
    cc=[v.numerator*pow(v.denominator,-1,31)%31 for v in c]
    product=[1];symbols=[];D=lcm(*(r['degree']for r in cert['factors']))
    assert D==cert['frobenius_power']==3
    for r in cert['factors']:
        f=r['factor_ascending'];deg=r['degree']
        assert len(f)==deg+1 and f[-1]==1 and deg in (1,3)
        if deg==3:assert all(sum(v*pow(t,k,31)for k,v in enumerate(f))%31 for t in range(31))
        norm=(-1)**deg*f[0]%31;symbol=pow(norm,15*(D//deg),31)
        assert norm==r['root_norm']and symbol==r['symbol']
        product=multiply(product,f,31);symbols.append(symbol)
    assert product==cc and symbols==[1,1,30]
    # The cubic is irreducible, and its values at the two distinct linear roots are nonzero.
    assert cc[0] and len({(-r['factor_ascending'][0])%31 for r in cert['factors']if r['degree']==1})==2
    print('PASS: all 1,048,574 indices, 2,605,588 joint packet records; 2,460,374 full z-gcd records; square witness, mod4 bridge, and both root-field repairs verified.')
if __name__=='__main__':main()
