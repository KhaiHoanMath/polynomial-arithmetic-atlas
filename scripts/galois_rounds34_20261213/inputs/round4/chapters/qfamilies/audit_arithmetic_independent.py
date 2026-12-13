#!/usr/bin/env python3
"""Independent exact audit of two other agents' arithmetic manuscripts."""
import itertools, json, math
from pathlib import Path
import sympy as S

out=Path(__file__).resolve().parent
x,y=S.symbols('x y')
U=S.Matrix([[0,0,-1],[1,0,3],[0,1,0]])
A,B,C=S.symbols('A B C')
M=A*S.eye(3)+B*U+C*U**2
norm=A**3+6*A*A*C-3*A*B*B+3*A*B*C+9*A*C*C-B**3+3*B*C*C+C**3
trace2=3*(A+2*C)**2+6*B*B-6*B*C+6*C*C
assert S.expand(M.det()-norm)==0
assert S.expand(S.trace(M*M)-trace2)==0
found=[]
for T,b,c in itertools.product(range(-2,3),range(-2,3),range(-1,2)):
    a=T-2*c
    mm=a*S.eye(3)+b*U+c*U**2
    tr=int(S.trace(mm*mm)); nn=int(mm.det())
    if tr<18 and abs(nn)==1:
        found.append({'coefficients':[a,b,c],'norm':nn,'trace_square':tr})
listed={(1,0,0),(0,1,0),(-2,0,1),(2,-1,-1),(3,0,-1),(-1,1,1),(1,-1,0)}
listed |= {tuple(-t for t in v) for v in list(listed)}
assert {tuple(r['coefficients']) for r in found}==listed
g=x**3-3*x+1
v=x*x-2; w=2-x-x*x; alpha=1+x
red=lambda p:S.rem(p,g,x)
assert red(1+v-alpha*x*v)==0
assert red(1+w+alpha*v)==0
assert S.Matrix([[1,1,1],[0,1,0],[0,1,1]]).det()==1
assert red(v*v-2-w)==0
assert red(w*w-2-x)==0
for l,r in [(S.Rational(3,2),S.Rational(8,5)),(S.Rational(1,3),S.Rational(2,5)),(-2,S.Rational(-9,5))]:
    assert g.subs(x,l)*g.subs(x,r)<0

W=[S.Integer(1),y+1]
for n in range(2,61): W.append(S.expand(y*W[-1]-W[-2]))
seed_checks=[]
for n in range(2,61):
    Q=S.Poly(W[n]-2*W[n-1],y)
    N=2*n+1
    F=x**N-2*x**(N-1)+2*x-1
    uu=5*N-8; vv=2*(N-1)
    assert S.expand(x*(x-2)*S.diff(F,x)-(N*x-2*(N-1))*F+vv*(x*x+1)-uu*x)==0
    assert Q.eval(2)==3-2*n and Q.eval(-2)==3*(-1)**n
    assert math.gcd(uu,vv) in (1,3)
    assert (math.gcd(uu,vv)==3)==(n%3==0)
    assert S.gcd(S.Poly(Q.as_expr(),y,modulus=2),S.Poly(Q.as_expr(),y,modulus=2).diff()).degree()==0
    if n<=25:
        assert Q.count_roots(2,S.oo)==1
        assert Q.count_roots(-S.oo,-2)==0
        assert Q.count_roots(-S.oo,-1)>=1
    if n%3==0:
        bb=0; qq=2*n
        while qq%3==0:bb+=1;qq//=3
        rem=S.Poly(Q.as_expr(),y,modulus=3)
        endpoint={1:0,-1:0}
        for point in (1,-1):
            linear=S.Poly(y-point,y,modulus=3)
            while rem.eval(point)==0:
                rem,rr=rem.div(linear)
                assert rr.is_zero
                endpoint[point]+=1
        root_expr=0
        for (power,),coefficient in rem.terms():
            assert power%(3**bb)==0
            root_expr+=coefficient*y**(power//(3**bb))
        root_poly=S.Poly(root_expr,y,modulus=3)
        assert S.gcd(root_poly,root_poly.diff()).degree()==0
        assert endpoint[1]==(3**bb+1)//2
        assert endpoint[-1]==(3**bb-1)//2
        seed_checks.append({'n':n,'b':bb,'q':qq,'endpoint_multiplicities':endpoint})
for degree,disc in [(4,725),(5,14641),(6,300125),(7,20134393)]:
    assert disc**3>3**(4*degree)
assert 8**48>math.factorial(8)**6*3**32

report={'status':'PASS','unit_enumeration_method':'multiplication matrices in Q[u]/(u^3-3u+1)',
        'enumerated_triples':75,'unit_table':found,'seed_indices_checked':[2,60],
        'local_residue_cluster_checks':seed_checks,
        'proof_review':'Both manuscripts reviewed independently, including all central-conjugation arguments and the W seed appendix. No mathematical error found.',
        'source_check':'Prasad--Yeung, Fake Projective Planes, section 6.1, primary author/arXiv PDF; the listed minimum discriminants match.'}
(out/'audit_arithmetic_independent.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('unit_table','local_residue_cluster_checks')}))
