"""Independent stdlib sieve replay of the whole reflected Taylor packet bridge."""
from pathlib import Path
from bisect import bisect_right
from math import gcd,isqrt
import json

HERE=Path(__file__).resolve().parent
def main():
    expected=json.loads((HERE/'reflected_taylor_packet_bridge.json').read_text())
    cutoff=1<<20;lim=2*cutoff
    sieve=bytearray(b'\1')*(lim+1);sieve[:2]=b'\0\0'
    for p in range(2,isqrt(lim)+1):
        if sieve[p]:sieve[p*p::p]=b'\0'*(((lim-p*p)//p)+1)
    primes=[p for p in range(2,lim+1) if sieve[p]]
    exceptions=[];checks=0
    for n in range(4,cutoff):
        i=bisect_right(primes,n);g=0
        while i<len(primes) and primes[i]<=2*n-3:
            q=primes[i];j=(q+1)//2
            assert q>n and q==2*j-1 and 1<=j<n
            v=(n-j)//gcd(n,j);assert v>=1
            g=gcd(g,v);checks+=1
            if g==1:break
            i+=1
        if g!=1:exceptions.append(n)
    actual={'cutoff':cutoff,'checked_indices':cutoff-4,'prime_records_examined':checks,'exceptions':exceptions}
    assert actual==expected and exceptions==[]
    print('PASS: all1,048,572 indices n4..2^20−1 have normalized reflected-packet gcd1;2,425,930 prime checks; no exceptions.')
if __name__=='__main__':main()
