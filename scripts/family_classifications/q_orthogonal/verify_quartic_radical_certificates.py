"""Independent quartic replay: standard library only, no factorization routine."""
from pathlib import Path
from fractions import Fraction
from math import lcm
import json
from verify_half_band_radical_certificates import prime,coeffs,val,lower_hull,trim,multiply,irreducible,pgcd
H=Path(__file__).resolve().parent
J=json.loads((H/'quartic_radical_certificates.json').read_text())
covered=set()
for z in J['proper_packets']:
    u,n,q,j=z['u'],z['n'],z['q'],z['j']
    assert n==4 and -18<=u<=45 and prime(q) and q>n and 1<=j<n
    assert val(2*j+2*u+1,q)==1 and u not in covered
    covered.add(u)
assert len(covered)==62
mixed={}
for z in J['mixed_newton_certificates']:
    u,n,q=z['u'],z['n'],z['q']
    assert n==4 and q==3 and u not in covered
    h=lower_hull(coeffs(u,n),q)
    assert [list(t) for t in h]==z['hull']
    slopes=[Fraction(y2-y1,x2-x1) for (x1,y1),(x2,y2) in zip(h,h[1:])]
    assert [str(t) for t in slopes]==z['slopes']
    diff=slopes[0]-slopes[-1]
    assert abs(diff.numerator)==z['difference_numerator'] in (1,2)
    assert diff.denominator==z['difference_denominator']
    mixed[u]=set();covered.add(u)
assert set(mixed)=={-3,-2} and covered==set(range(-18,46))
factor_count=0
for z in J['kummer_frobenius_certificates']:
    u,n,p,q=z['u'],z['n'],z['p'],z['q']
    assert u in mixed and n==4 and p in (2,3) and prime(q) and q>2 and (q-1)%p==0
    assert p not in mixed[u];mixed[u].add(p)
    c=coeffs(u,n);assert c[0]%q
    period=lcm(*(r['degree'] for r in z['factors']))
    assert period==z['frobenius_power']
    product=[1];symbols=[]
    for row in z['factors']:
        f=row['factor_ascending'];degree=row['degree']
        assert len(f)-1==degree and f[-1]==1 and f[0] and irreducible(f,q)
        product=multiply(product,f,q)
        norm=(-1)**degree*f[0]*pow(pow(2,degree,q),-1,q)%q
        assert norm==row['root_norm']
        symbol=pow(norm,((q-1)//p)*(period//degree),q)
        assert symbol==row['symbol'] and pow(symbol,p,q)==1
        symbols.append(symbol);factor_count+=1
    assert product==trim([x%q for x in c])
    deriv=trim([i*product[i]%q for i in range(1,len(product))])
    assert pgcd(product,deriv,q)==[1] and len(set(symbols))>1
assert all(pp=={2,3} for pp in mixed.values())
R={'status':'passed','quartic_seeds':len(covered),'proper_tame_packets':62,
   'mixed_newton_seeds':2,'frobenius_witnesses':4,'factor_records':factor_count,
   'maximum_frobenius_prime':max(z['q'] for z in J['kummer_frobenius_certificates']),
   'uses_factorization_or_galois_routine':False}
(H/'quartic_radical_verification.json').write_text(json.dumps(R,indent=2)+'\n')
print(json.dumps(R,indent=2))
