#!/usr/bin/env python3
"""Exact finite certificates for the Krawtchouk conic theorem."""
import hashlib, itertools, json, math, pathlib
from datetime import datetime, timezone
import sympy as S
from sympy.combinatorics import Permutation, PermutationGroup
from sympy.polys.numberfields import primitive_element
HERE=pathlib.Path(__file__).resolve().parent

def valuations(x):
    x=abs(S.Rational(x))
    a={int(p):int(e) for p,e in S.factorint(x.p).items()}
    for p,e in S.factorint(x.q).items(): a[int(p)]=-int(e)
    return {p:e for p,e in a.items() if e}

def disc(x):
    x=S.Rational(x); sf=-1 if x<0 else 1
    for p,e in valuations(x).items():
        if e%2: sf*=p
    return sf if sf%4==1 else 4*sf

def units(n): return [u for u in range(n) if math.gcd(u,n)==1]
def char(r,u): return int(S.kronecker_symbol(disc(r),u))

def constants(N,d,m,A,D):
    h=math.gcd(d,m); M=2*d; k=-1/(S.Rational(A)**2*S.Rational(D))
    g=math.gcd(h,*valuations(k).values()); H=h//g; R=abs(k)**S.Rational(1,g)
    assert R.is_Rational
    C=1-N
    e=2 if H%2==0 and M%abs(disc(R))==0 else 1
    base=M%abs(disc(C))==0
    mixed=H%2==0 and e==1 and M%abs(disc(C*R))==0
    eC=1 if base or mixed else 2
    tuples=[]
    for u,v,de in itertools.product(units(M),range(H),(1,-1)):
        if e==2 and (-1)**v!=char(R,u): continue
        if base and de!=char(C,u): continue
        if not base and mixed and de*(-1)**v!=char(C*R,u): continue
        nu=(g*v+(1 if k<0 else 0)*(u-1)//2)%h
        tuples.append((u,v,de,nu))
    degree=int(S.totient(M))*H//e*eC
    assert len(tuples)==degree
    return dict(h=h,M=M,kappa=k,g=g,H=H,R=R,e=e,eC=eC,degree=degree,tuples=tuples)

def p4(d,u=1,de=1,swap=False,w=(0,0,0,0)):
    out=[]
    for ep in (1,-1):
        for i in range(2):
            for j in range(d):
                q=(0 if ep==1 else 2)+i
                ep2=de*ep; i2=1-i if swap else i
                q2=(0 if ep2==1 else 2)+i2
                out.append(q2*d+(u*j+w[q])%d)
    return Permutation(out)

def p0(d,u=1,de=1,swap=False,w=(0,0)):
    c=(1-de)//2
    return Permutation([((1-i) if swap else i)*2*d+(u*j+c+2*w[i])%(2*d)
                        for i in range(2) for j in range(2*d)])

def check_groups(geo,arith,d,g,a):
    assert geo.order()==g,(geo.order(),g)
    assert arith.order()==a,(arith.order(),a)
    assert sorted(map(len,geo.orbits()))==[2*d,2*d]
    assert arith.is_transitive()

def generic(N,d):
    gens=[]
    for q in range(4):
        w=[0]*4; w[q]=1; gens.append(p4(d,w=w))
    gens.append(p4(d,swap=True)); geo=PermutationGroup(gens)
    C=1-N; base=d%abs(disc(C))==0
    autos=[(u,de) for u in units(d) for de in (1,-1)
           if not base or de==char(C,u)]
    arith=PermutationGroup(gens+[p4(d,u=u,de=de) for u,de in autos])
    g=2*d**4; a=g*len(autos); check_groups(geo,arith,d,g,a)
    return dict(case='generic',N=N,d=d,geometric_order=g,constant_degree=len(autos),arithmetic_order=a)

def zero(N,d,m,A,D):
    data=constants(N,d,m,A,D); h=data['h']
    gens=[p0(d,w=(1,-1)),p0(d,w=(0,h)),p0(d,swap=True)]
    geo=PermutationGroup(gens)
    arith=PermutationGroup(gens+[p0(d,u=u,de=de,w=((nu-(1-de)//2)%h,0))
                                for u,v,de,nu in data['tuples']])
    g=2*d*d//h; a=g*data['degree']; check_groups(geo,arith,d,g,a)
    return dict(case='zero',N=N,d=d,m=m,A=str(A),D=str(D),h=h,H=data['H'],
                e=data['e'],eC=data['eC'],geometric_order=g,constant_degree=data['degree'],arithmetic_order=a)

def unit(N,d):
    ell=4 if N==2 else 6
    gens=[p4(d,w=(1,0,0,1)),p4(d,w=(0,1,0,1)),p4(d,w=(0,0,1,-1)),p4(d,swap=True)]
    geo=PermutationGroup(gens); extra=[]
    for u in units(ell*d):
        de=1 if u%ell==1 else -1
        assert u%ell==de%ell
        extra.append(p4(d,u=u,de=de,w=((u-de)//ell,0,0,0)))
    arith=PermutationGroup(gens+extra)
    g=2*d**3; degree=int(S.totient(ell*d)); a=g*degree
    check_groups(geo,arith,d,g,a)
    return dict(case='unit',N=N,d=d,geometric_order=g,constant_degree=degree,arithmetic_order=a)

def symbolic():
    N,c,z,y,be,A=S.symbols('N c z y beta A')
    P=(N-1)*(c*z*z-1)**2+(c-1)**2*z*z
    G=-N/(z*z-1); p=c/(c-1)
    K2=1-2*G/(N*p)+G*(G-1)/(N*(N-1)*p*p)
    assert S.cancel((N-1)*c*c*(z*z-1)**2*K2-P)==0
    fp=be*(c*z*z-1)+(c-1)*z; fm=be*(c*z*z-1)-(c-1)*z
    assert S.Poly(P+fp*fm,be).rem(S.Poly(be*be+N-1,be)).is_zero
    iy=(be*y-1)/(y-be); R=(be-y)/(y*(be*y-1))
    assert S.cancel(iy.subs(y,iy)-y)==0
    assert S.cancel(R+1/(y*iy))==0
    for q in (y,iy): assert S.cancel(be*(R*q*q-1)-(R-1)*q)==0
    rad=[(y-1)/A,(iy-1)/A,(-y-1)/A,(-iy-1)/A]
    assert S.cancel(rad[0]*rad[1]/(rad[2]*rad[3])-(be-1)/(be+1))==0
    mat=((1,0,0,1),(0,1,1,0),(0,-1,0,-1),(-1,0,-1,0))
    assert S.Matrix(mat).rank()==3
    for d in range(1,13):
        ker={v for v in itertools.product(range(d),repeat=4)
             if all(sum(a*b for a,b in zip(row,v))%d==0 for row in mat)}
        assert ker=={(j,j,-j%d,-j%d) for j in range(d)}
    for d in range(1,21):
        for m in range(1,21):
            h=math.gcd(d,m)
            rel={(e,f) for e in range(d) for f in range(d) if e==f and m*e%d==0}
            assert rel=={(j*d//h,j*d//h) for j in range(h)}
    return dict(symbolic_identities=7,unit_divisor_rank=3,unit_moduli=12,zero_relation_pairs=400)

def actual_fields():
    x=S.Symbol('x'); rows=[]
    tests=[(2,1,1,1,1),(3,2,2,1,-S.Rational(1,2)),(3,4,4,1,-S.Rational(1,2)),
           (4,3,3,1,1),(4,3,3,1,-S.Rational(1,2)),(5,2,2,1,S.Rational(1,2)),
           (7,2,2,1,S.Rational(1,2)),(2,4,4,1,-S.Rational(1,2)),
           (2,6,6,1,-S.Rational(1,8)),(3,6,6,2,S.Rational(1,4))]
    for N,d,m,A,D in tests:
        dat=constants(N,d,m,A,D)
        z=S.exp(2*S.pi*S.I/(2*d)); rho=dat['R']**S.Rational(1,dat['H']); be=S.sqrt(1-N)
        poly,_=primitive_element([z,rho,be],x)
        deg=int(S.degree(poly,x))
        assert deg==dat['degree'],(N,d,m,A,D,deg,dat)
        rows.append(dict(N=N,d=d,m=m,A=str(A),D=str(D),H=dat['H'],e=dat['e'],eC=dat['eC'],predicted=deg,actual=deg))
    return rows

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    out=dict(status='running',symbolic=symbolic())
    (HERE/'verification_progress.json').write_text(json.dumps(out,indent=2))
    groups=[]
    for N in (2,3,4,5,7,10):
        for d in range(1,9): groups.append(generic(N,d))
    for N in (2,4):
        for d in range(1,13): groups.append(unit(N,d))
    for N in (2,3,4,5,7,10):
        for d,m in ((1,1),(2,1),(2,2),(3,3),(4,2),(4,4),(5,10),(6,4),(6,6),(8,8)):
            for A,D in ((1,1),(1,-S.Rational(1,2)),(2,S.Rational(1,2)),(-1,-S.Rational(1,8))):
                groups.append(zero(N,d,m,A,D))
    out.update(permutation_groups=groups,group_count=len(groups))
    (HERE/'verification_progress.json').write_text(json.dumps(out,indent=2))
    out['actual_constant_fields']=actual_fields()
    out.update(status='pass',utc=datetime.now(timezone.utc).isoformat(),
               source_sha256=sha(HERE/'krawtchouk_conic_joint_groups.tex'),
               script_sha256=sha(pathlib.Path(__file__)),sympy_version=S.__version__)
    (HERE/'verify_krawtchouk_conic.json').write_text(json.dumps(out,indent=2))
    print(json.dumps({k:out[k] for k in ('status','group_count','source_sha256')}))
    print('Actual number fields checked:',len(out['actual_constant_fields']))

if __name__=='__main__': main()
