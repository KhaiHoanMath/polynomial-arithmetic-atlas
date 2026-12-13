#!/usr/bin/env python3
"""Exact certificates for the saturated-cutoff appendix; not its proof."""
from pathlib import Path
import itertools,json,math
import sympy as S
Y,p,t,A,D=S.symbols('Y p t A D')
checks={'integer_grid_norms':0,'coprime_gcd_and_intersections':0,
        'symbolic_normalizations':0,'translation_character_counts':0}
examples=[]
for n in range(2,25):
    Q=S.expand(sum(S.binomial(n,k)*S.ff(Y,k)*S.rf(-n+k,n-k)*p**(n-k)
                   for k in range(n+1)))
    for j in range(n+1):
        norm=(-1)**n*S.factorial(n)*p**(n-j)*(p-1)**j
        assert S.expand(Q.subs(Y,j)-norm)==0
        checks['integer_grid_norms']+=1
        if not (0<j<n and math.gcd(n,j)==1):continue
        for m in range(1,41):
            for r in range(1,41):
                direct=math.gcd(m,j,r*(n-j))
                transformed=math.gcd(m,n,r*(n-j))
                assert direct==math.gcd(m,j,r)
                assert transformed==math.gcd(m,n,r)
                dd=max(e for e in S.divisors(m) if j%e==0 and r%e==0)
                dt=max(e for e in S.divisors(m) if n%e==0 and r%e==0)
                assert direct==dd and transformed==dt
                checks['coprime_gcd_and_intersections']+=1
        if n<=9:
            U=S.factorial(n)/A**n*p**(n-j)*(p-1)**j
            for m,r in [(2,2),(3,3),(4,6),(6,4),(12,12),(5,10)]:
                jd=math.gcd(m,j,r*(n-j));jt=math.gcd(m,n,r*(n-j))
                kd=S.factorial(n)*(-1)**j*D**(n-j)/A**n
                kt=S.factorial(n)*D**(n-j)/A**n
                rd=t**(r*(n-j)//jd)*(1-D*t**r)**(j//jd)
                rt=t**(r*(n-j)//jt)/(D*t**r-1)**(n//jt)
                assert S.cancel(U.subs(p,D*t**r)-kd*rd**jd)==0
                assert S.cancel(U.subs(p,D*t**r/(D*t**r-1))-kt*rt**jt)==0
                checks['symbolic_normalizations']+=2
                if jd>1 or jt>1:
                    examples.append({'n':n,'j':j,'m':m,'r':r,'direct_J':jd,'transformed_J':jt})
for n in (2,3,5):
    for m in range(1,7):
        for J in S.divisors(m):
            counts=[0]*J
            for v in itertools.product(range(m),repeat=n):counts[sum(v)%J]+=1
            assert counts==[m**n//J]*J
            checks['translation_character_counts']+=1
report={'status':'PASS','checks':checks,
        'scope':'Every saturated cutoff with coprime interior j; all-shift prime-degree corollary uses main-manuscript inputs.',
        'nontrivial_index_examples':examples,
        'sign_check':'Q(j,p)=(-1)^n n! p^(n-j)(p-1)^j; shifted-root norm is n! A^(-n) p^(n-j)(p-1)^j.',
        'direct_constant':'n! (-1)^j D^(n-j) / A^n',
        'transformed_constant':'n! D^(n-j) / A^n'}
path=Path(__file__).with_suffix('.json')
path.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':checks,'path':str(path)}))
