"""Independent exact replay of all nonmiddle low negative Gegenbauer groups."""
from pathlib import Path
from fractions import Fraction as Q
from math import lcm
import json
from verify_gegenbauer_band_groups import folded,discriminant,square,contains_alternating,verify_factors

HERE=Path(__file__).resolve().parent
def main():
    records=json.loads((HERE/'negative_gegenbauer_group_certificates.json').read_text())
    expected={(r,n) for r in range(1,14) for n in range(2,2*r) if n not in (r-1,r)}
    assert {(r['r'],r['n']) for r in records}==expected and len(records)==len(expected)==133
    count=0;witnesses=0;alts=[];special=[];aug0=[];augs=[]
    for row in records:
        r,n=row['r'],row['n'];m=n//2;f=folded(n,-r)
        assert f==list(map(Q,row['coefficients']))
        D=discriminant(f);norm=(-1)**m*f[0]
        assert D==Q(row['discriminant']) and norm==Q(row['norm']) and D!=0
        if m==1:
            assert row['pair_group']=='S' and row['square_kernel']=='linear' and not square(norm)
            continue
        cycles=set()
        for cert in row['modular']:
            p=cert['p'];ds,cs=verify_factors(cert['factors'],p,folded(n,-r,p))
            assert ds==cert['degrees'];cycles|=cs;count+=1
        assert sorted(cycles)==row['all_cycles']
        if (r,n)==(12,13):
            assert {4,5,6}<=cycles and row['pair_group']=='PGL2_5'
        else:
            assert contains_alternating(m,cycles),(r,n,cycles)
            assert row['pair_group']==('A' if square(D) else 'S')
        if row['pair_group']=='A':alts.append((r,n))
        if (r,n) in {(4,6),(10,8)}:
            assert row['square_kernel']==('diagonal_S3xC2' if r==4 else 'diagonal_GL2_3')
            special.append((r,n));continue
        cert=row['square_witness'];p=cert['p']
        ds,_=verify_factors(cert['factors'],p,folded(n,-r,p))
        assert ds==cert['degrees'];period=lcm(*ds);assert period==cert['period']
        syms=[pow((-1)**dd*g[0]%p,((p-1)//2)*(period//dd),p) for g,dd in zip(cert['factors'],ds)]
        assert syms==cert['symbols'] and len(set(syms))>1
        assert all(s in(1,p-1) for s in syms);witnesses+=1
        if (r,n)==(12,13):
            assert sum(d for d,s in zip(ds,syms) if s==p-1)==3
            expected_kernel='full'
        elif square(norm):expected_kernel='augmentation_trivial';aug0.append((r,n))
        elif row['pair_group']=='S' and square(norm*D):expected_kernel='augmentation_sign';augs.append((r,n))
        else:expected_kernel='full'
        assert row['square_kernel']==expected_kernel
    assert alts==[(5,9),(7,11),(13,9),(13,18),(13,25)]
    assert special==[(4,6),(10,8)]
    assert aug0==[(5,9),(9,10),(13,25)]
    assert augs==[(5,8),(9,16),(9,17),(13,8),(13,17),(13,24)]
    print(f'PASS: all133 nonmiddle low cases; {count} pair factorizations; {witnesses} independent square-kernel witnesses; exact exception and parity tables.')
if __name__=='__main__':main()
