"""Standard-library replay: every Taylor base group in degrees 5 through64."""
from pathlib import Path
from fractions import Fraction as Q
from math import gcd
import json
from verify_hahn_small_certificates import prime
from verify_gegenbauer_band_groups import contains_alternating,square,verify_factors

HERE=Path(__file__).resolve().parent
SHAPES=[(a,b) for b in(3,4,5) for a in range(1-b,b) if a and gcd(a,b)==1]
def coefficients(a,b,n):
    raw=[Q(1)]
    for k in range(n):raw.append(raw[-1]*Q(a+b*k,b*(k+1)))
    return [c/raw[-1] for c in raw],raw[-1]
def main():
    records=json.loads((HERE/'binomial_taylor_group_certificates.json').read_text())
    scope={(a,b,n) for a,b in SHAPES for n in range(5,65)}
    assert {(r['a'],r['b'],r['n']) for r in records}==scope and len(records)==960
    count=0;alternating=[];maxp=0
    for row in records:
        a,b,n=row['a'],row['b'],row['n'];cs,an=coefficients(a,b,n);cycles=set()
        for v in row['tame']:
            q,j=v['q'],v['j'];z=a+b*j
            assert prime(q) and q>n and 1<=j<n and gcd(j,n)==1
            assert z%q==0 and z%(q*q)!=0
            assert [i for i in range(n) if (a+b*i)%q==0]==[j]
            cycles|={j,n-j}-{1}
        for v in row['modular']:
            p=v['p'];expected=[x.numerator*pow(x.denominator,-1,p)%p for x in cs]
            ds,cy=verify_factors(v['factors'],p,expected)
            assert ds==v['degrees'];cycles|=cy;count+=1;maxp=max(maxp,p)
        assert sorted(cycles)==row['all_cycles']
        assert contains_alternating(n,cycles),(a,b,n,cycles)
        s=Q(a,b);D=(-1)**(n*(n-1)//2)*s*(s+n)**(n-1)/an**n
        sq=square(D);assert sq==row['discriminant_square']
        assert row['group']==('A' if sq else 'S')
        if sq:alternating.append((a,b,n))
    expected=[(1,3,8),(1,3,16),(1,3,40),(1,3,56),(2,3,16),(2,3,32),
      (1,4,12),(1,4,20),(1,4,56),(3,4,36),(3,4,60),
      (-3,5,6),(-3,5,30),(-2,5,26),(-2,5,58),(-1,5,10),(-1,5,34),(-1,5,58),
      (1,5,16),(1,5,24),(2,5,32),(2,5,48),(3,5,48),(4,5,12),(4,5,28),(4,5,64)]
    assert alternating==expected
    print(f'PASS: all960 Taylor seeds n5..64, {count} exact modular factorizations, maximum prime{maxp}, exactly26 alternating groups and no smaller groups.')
if __name__=='__main__':main()
