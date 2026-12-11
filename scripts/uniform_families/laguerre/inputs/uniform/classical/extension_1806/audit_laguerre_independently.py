#!/usr/bin/env python3
"""Independent replay of the local certificates and large-degree finite bridge.

Uses factorial valuations rather than the generator's incremental valuations.
Only Python's standard library is needed. The numerical bound on consecutive
41-smooth numbers remains the explicitly cited published Lehmer input.
"""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError('Run without -O')

PARAMETER_BOUND=1806
DATA=Path(__file__).resolve().parent


def factorial_vp(n,p):
    out=0
    while n:
        n//=p
        out+=n
    return out


def relative_coefficient_vp(n,a,j,p):
    return (factorial_vp(n,p)-factorial_vp(j,p)-factorial_vp(n-j,p)
            -factorial_vp(a+j,p)+factorial_vp(a,p))


def hull(points):
    h=[]
    for point in points:
        while len(h)>=2:
            left,middle=h[-2:]
            if Fraction(middle[1]-left[1],middle[0]-left[0]) >= Fraction(point[1]-middle[1],point[0]-middle[0]):
                h.pop()
            else:
                break
        h.append(point)
    return h


def replay_certificate(c):
    n,a,k,p=(c[s] for s in ['n','a','k','p'])
    assert n>=2*k and 51<=a<=PARAMETER_BOUND and 2<=k<=(5 if PARAMETER_BOUND<=1332 else 6)
    assert p in ([2,3,5,7,11,13,17,19,23,29,31] if PARAMETER_BOUND<=1332 else [2,3,5,7,11,13,17,19,23,29,31,37,41])
    if c['truncated']:
        assert p>=k+2
        J=min(n,149)
    else:
        J=n
    poly_hull=hull([(j,relative_coefficient_vp(n,a,j,p)) for j in range(J+1)])
    segments=[]
    for left,right in zip(poly_hull,poly_hull[1:]):
        width=right[0]-left[0]
        height=left[1]-right[1]
        if height>0 and Fraction(height,width)>=Fraction(1,k):
            segments.append([width,height,width//gcd(width,height)])
    assert segments==c['edges'],(n,a,k,p,'edges')
    # In a monic Laguerre polynomial, any coefficient at least p places
    # from the leading coefficient contains p in its product factor.
    constant_v=factorial_vp(n+a,p)-factorial_vp(a,p)
    first_unit=min(j for j in range(max(0,n-p+1),n+1)
                   if relative_coefficient_vp(n,a,j,p)+constant_v==0)
    units=n-first_unit
    assert units==c['units'],(n,a,k,p,'units')
    possible={0}
    for width,height,denom in segments:
        possible={a+b for a in possible for b in range(0,min(width,k)+1,denom)
                  if a+b<=k}
    possible={a+b for a in possible for b in range(min(units,k)+1) if a+b<=k}
    assert sorted(possible)==c['allowed_degrees']
    assert k not in possible


def main():
    data=json.loads((DATA/'higher_local_certificates.json').read_text())
    assert data['remaining_count']==0
    expected_counts={1000:7027,1332:10290,1806:21103}
    assert len(data['certificates'])==data['certified']==expected_counts[PARAMETER_BOUND]
    seen=set()
    for c in data['certificates']:
        key=tuple(c[s] for s in ['n','a','k'])
        assert key not in seen
        seen.add(key)
        replay_certificate(c)
    candidates=json.loads((DATA/'higher_factor_candidates.json').read_text())
    assert seen=={tuple(c) for c in candidates['triples']}

    # Independent sieve of greatest prime factors through the maximum
    # possible shifted endpoint, rather than the generator's factorizer.
    if PARAMETER_BOUND==1000:
        bound,kmax,offset,expected_bridge=(1410,199,12,85449)
    elif PARAMETER_BOUND==1332:
        bound,kmax,offset,expected_bridge=(1880,266,16,158862)
    else:
        bound,kmax,offset,expected_bridge=(2550,361,22,295970)
    gpf=[1]*(bound+1)
    for p in range(2,bound+1):
        if gpf[p]!=1:
            continue
        for multiple in range(p,bound+1,p):
            gpf[multiple]=p
    count=0
    margin=10**9
    for k in range(18 if PARAMETER_BOUND<=1332 else 22,kmax+1):
        for M in range(7*k+1,2*k+PARAMETER_BOUND+offset+1):
            largest=max(gpf[t] for t in range(M-k+1,M+1))
            assert largest>2*k+offset-1,(M,k,largest)
            margin=min(margin,largest-(2*k+offset-1))
            count+=1
    assert count==expected_bridge
    # Six-term smooth blocks in the bounded part relevant after n<=36.
    if PARAMETER_BOUND<=1332:
        assert [M for M in range(6,bound+1) if max(gpf[M-5:M+1])<=31]==list(range(6,37))
    else:
        assert [M for M in range(7,bound+1) if max(gpf[M-6:M+1])<=41]==list(range(7,43))
    output={'status':'independent audit passed','parameter_bound':PARAMETER_BOUND,'local_certificates':len(seen),
            'prime_block_checks':count,'minimum_prime_margin':margin,
            'method':'Legendre valuations, Fraction hulls, independent Eratosthenes sieve',
            'remaining_external_input':'Lehmer complete bound for consecutive '+('31' if PARAMETER_BOUND<=1332 else '41')+'-smooth integers'}
    (DATA/'independent_audit_report.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__=='__main__':
    main()
