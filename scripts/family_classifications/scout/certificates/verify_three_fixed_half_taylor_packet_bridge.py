"""Independent standard-library replay of three entire fixed-half Taylor bridges."""
from pathlib import Path
from bisect import bisect_right
from math import gcd,isqrt
import json

HERE=Path(__file__).resolve().parent
def main():
    if not __debug__:raise RuntimeError('Assertions are essential proof checks; do not use -O.')
    expected=json.loads((HERE/'three_fixed_half_taylor_packet_bridge.json').read_text())
    cutoff=1<<20;lim=2*cutoff+5
    sieve=bytearray(b'\1')*(lim+1);sieve[:2]=b'\0\0'
    for p in range(2,isqrt(lim)+1):
        if sieve[p]:sieve[p*p::p]=b'\0'*(((lim-p*p)//p)+1)
    primes=[p for p in range(2,lim+1)if sieve[p]]
    rows=[]
    for a in (-1,3,5):
        exceptions=[];checks=0
        for n in range(4,cutoff):
            i=bisect_right(primes,n);g=0
            while i<len(primes)and primes[i]<=2*n+a-2:
                q=primes[i];j=(q-a)//2;i+=1
                if not 1<=j<n:continue
                assert q>n and a+2*j==q and q*q>a+2*n
                assert a>-q and a+2*n<3*q
                v=j//gcd(n,j);assert v>=1
                g=gcd(g,v);checks+=1
                if g==1:break
            if g!=1:exceptions.append([n,g])
        rows.append({'a':a,'checked_indices':cutoff-4,'prime_records_examined':checks,'exceptions':exceptions})
    actual={'cutoff':cutoff,'rows':rows}
    assert actual==expected
    assert [x['exceptions']for x in rows]==[[[4,3],[5,4],[6,2],[7,6]],[[5,2]],[]]
    print('PASS: 3,145,716 complete indices; 7,312,361 prime-packet records; exactly five exceptional seeds.')
if __name__=='__main__':main()
