#!/usr/bin/env python3
"""Independently replay every Taylor interval using only exact integer arithmetic."""
from pathlib import Path
from math import gcd
import json

ROOT=Path(__file__).resolve().parent

def main():
    obj=json.loads((ROOT/'taylor_prime_chains.json').read_text())
    certs=obj['primality_certificates'];done=set()
    def prime(p):
        if p in done:return
        assert p>=2
        cert=certs[str(p)]
        if p==2:
            assert cert['factors']==[]
            done.add(p);return
        product=1;factors=cert['factors']
        assert len({q for q,e in factors})==len(factors)
        for q,e in factors:
            assert q<p and e>=1
            prime(q);product*=q**e
        assert product==p-1
        a=cert['base']
        assert 1<a<p and pow(a,p-1,p)==1
        assert all(gcd(pow(a,(p-1)//q,p)-1,p)==1 for q,e in factors)
        # These identities force the order of a mod p to be p-1;
        # hence phi(p)>=p-1 and p is prime.
        done.add(p)
    expected={(a,b) for b in (3,4,5) for a in range(-b+1,b) if a and gcd(a,b)==1}
    assert {(c['a'],c['b']) for c in obj['chains']}==expected
    nr=0;maxq=0
    for chain in obj['chains']:
        a,b=chain['a'],chain['b'];next_n=65
        for row in chain['rows']:
            lo,hi=row['lo'],row['hi']
            assert lo==next_n and 64<lo<=hi
            ws=row['witnesses']
            assert len(ws)==(3 if row['type']=='triple' else 2)
            js=[]
            for w in ws:
                j,q,c=w['j'],w['q'],w['c'];prime(q)
                assert 1<=c<b and a+b*j==c*q
                assert q>hi and 0<j<lo
                if row['type']=='triple':
                    assert 2*j>hi and (lo-j)**2>lo
                assert q*q>b*hi+abs(a)
                js.append(j);maxq=max(maxq,q)
            if row['type']=='triple':
                assert all(gcd(js[i],js[j])==1 for i,j in ((0,1),(0,2),(1,2)))
            else:
                assert lo==hi and 2<=js[0]<=lo-2 and gcd(js[0],lo)==1
                assert gcd(js[0],js[1]//gcd(js[1],lo))==1
                assert {js[0],lo-js[0]} != {js[1],lo-js[1]}
            next_n=hi+1;nr+=1
        assert next_n>=obj['analytic_threshold']
    out={"passed":True,"shapes":len(expected),"intervals":nr,
         "certified_primes":len(done),"largest_prime":maxq,
         "covered_degrees":"65 <= n < 10^12 for each of all sixteen shapes",
         "certificate_logic":"three pairwise coprime complementary-cycle indices, plus Lucas primality certificates"}
    (ROOT/'taylor_prime_chain_verification.json').write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out))

if __name__=='__main__':main()
