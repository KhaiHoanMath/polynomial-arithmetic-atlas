#!/usr/bin/env python3
"""Independent divisor-lattice and orbit checks for coalesced Newton poles."""
import hashlib, itertools, json, math
from pathlib import Path
from datetime import datetime, timezone
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.combinatorics import Permutation, PermutationGroup

HERE=Path(__file__).resolve().parent
INF='infinity'

def divisor(zero,pole):
    return {zero:1,pole:-1}

def divisors(B):
    B=S.Rational(B); C=2-B
    return [divisor(B,INF),divisor(1/B,0) if B else divisor(INF,0),
            divisor(C,INF),divisor(1/C,0) if C else divisor(INF,0)]

def kummer_degree(cols,moduli):
    ell=math.lcm(*moduli)
    points=list(dict.fromkeys(p for col in cols for p in col))
    matrix=S.Matrix([[col.get(p,0)*(ell//e) for col,e in zip(cols,moduli)]
                     for p in points])
    matrix=matrix.row_join(ell*S.eye(len(points)))
    snf=smith_normal_form(matrix,domain=S.ZZ)
    index=math.prod(abs(int(snf[i,i])) for i in range(len(points)))
    return ell**len(points)//index

def permutation(d,v=(0,0,0,0),top=0):
    sigma=(1,0,3,2)
    return Permutation([((sigma[i] if top else i)*d+(j+v[i])%d)
                        for i in range(4) for j in range(d)])

def phase_group(B,d,m):
    B=S.Rational(B); g=math.gcd(d,m); h=math.gcd(d,m,2)
    if B==1:
        vs=[(1,-1,1,-1),(0,g,0,g)]; top=(0,0,0,0)
    elif B in (0,2):
        active=0 if B==0 else 2; other=2-active
        w=[0]*4; w[active]=h;w[active+1]=-h
        vs=[tuple(w)]
        for i in (other,other+1):
            w=[0]*4;w[i]=1;vs.append(tuple(w))
        top=[0]*4
        if h==2: top[active]=1;top[active+1]=-1
        top=tuple(top)
    elif B in (-1,3) and h==2:
        active=0 if B==-1 else 2;other=2-active
        w=[0]*4;w[active]=w[active+1]=1;vs=[tuple(w)]
        w=[0]*4;w[active+1]=2;vs.append(tuple(w))
        for i in (other,other+1):
            w=[0]*4;w[i]=1;vs.append(tuple(w))
        top=[0]*4;top[active]=1;top=tuple(top)
    else:
        vs=[tuple(int(i==j) for i in range(4)) for j in range(4)];top=(0,0,0,0)
    return PermutationGroup([permutation(d,v) for v in vs]+[permutation(d,top,1)])

def main():
    rows=[]
    for B,d,m in itertools.product((0,1,2,-1,3,4,S.Rational(1,2)),range(1,9),range(1,9)):
        ds=divisors(B); T={S.Integer(0):1,INF:1,S.Integer(1):-2}
        joint=2*kummer_degree(ds+[T],[d]*4+[m])//m
        left=2*kummer_degree(ds[:2]+[T],[d]*2+[m])//m
        right=2*kummer_degree(ds[2:]+[T],[d]*2+[m])//m
        h=math.gcd(d,m,2);g=math.gcd(d,m)
        expected=2*d*d//g if B==1 else (2*d**3//h if B in (0,2)
                   else 2*d**4//h if B in (-1,3) else 2*d**4)
        assert joint==expected,(B,d,m,joint,expected)
        intersection=left*right//joint
        assert intersection==(joint if B==1 else 2)
        group=phase_group(B,d,m)
        assert group.order()==joint,(B,d,m,group.order(),joint)
        orbits=sorted(map(len,group.orbits()))
        expected_orbits=sorted([d,d,2*d] if B in (0,2) and h==2 else [2*d,2*d])
        assert orbits==expected_orbits
        rows.append({'B':str(B),'d':d,'m':m,'joint_degree':joint,
                     'left_degree':left,'right_degree':right,
                     'intersection_degree':intersection,'root_orbits':orbits})
    out={'status':'PASS','timestamp_utc':datetime.now(timezone.utc).isoformat(),
         'divisor_lattice_and_permutation_cases':len(rows),'cases':rows}
    for name in ('coalesced_pole_newton_conic.tex',Path(__file__).name):
        out.setdefault('sha256',{})[name]=hashlib.sha256((HERE/name).read_bytes()).hexdigest()
    (HERE/'independent_coalesced_newton_audit.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':'PASS','independent_lattices_and_groups':len(rows)}))

if __name__=='__main__':main()
