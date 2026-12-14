"""Exact certificates for every symmetric Newton-conic shift."""
from pathlib import Path
from itertools import product
from math import gcd,lcm,prod
from hashlib import sha256
from time import monotonic
import json
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
HERE=Path(__file__).resolve().parent
start=monotonic()
y,H,T,c,kappa,B,A,D,r,s,t,x=S.symbols('y H T c kappa B A D r s t x')
report={'status':'running','symbolic_identities':0,'mixed_divisor_checks':0,
        'permutation_groups':[],'actual_constant_fields':[],
        'closure_checks':0,'function_field_irreducibility_checks':0}
G=r+c*(s-r)/(H*H+c)
assert S.cancel((H*H+c)**2*(T*T+c*(G-r)*(G-s))-((T*(H*H+c))**2-c*c*(s-r)**2*H*H))==0
R=kappa*y/(y*y+c)
rad=[(y-B)/A,(c/y-B)/A,(-y-B)/A,(-c/y-B)/A]
assert all(S.cancel(rad[j].subs(y,c/y)-rad[i])==0 for j,i in enumerate((1,0,3,2)))
for left,right,sub in [
 (rad[2],-rad[0],{B:0}),(rad[3],-rad[1],{B:0}),
 (rad[0]*rad[1],c/A**2,{B:0}),
 (rad[0]*rad[3]/rad[1]/rad[2],-1,{c:B*B}),
 (rad[0]/rad[1],-y/B,{c:B*B}),
 (rad[2]/rad[3],y/B,{c:B*B}),
 (rad[0]*rad[1]/rad[2]/rad[3],-1,{c:-B*B}),
 (rad[0]*rad[1],-B*kappa/A**2/R,{c:-B*B})]:
    assert S.cancel((left-right).subs(sub))==0
    report['symbolic_identities']+=1
def kind(c0,B0):
    if B0==0:return 'zero'
    if B0*B0==c0:return 'negative_cycle'
    if B0*B0==-c0:return 'parameter_cycle'
    return 'generic'
def size(row,d,m):
    return {'zero':d,'negative_cycle':d**3,'parameter_cycle':d**3//gcd(d,m),'generic':d**4}[row]
def divisors(fun):
    n,e=S.fraction(S.cancel(fun));out={}
    for pol,sgn in [(n,1),(e,-1)]:
        for fac,mul in S.factor_list(pol,y)[1]:
            fac=S.Poly(fac,y).monic().as_expr()
            out[fac]=out.get(fac,0)+sgn*int(mul)
    out={k:v for k,v in out.items() if v}
    out['infinity']=-sum(int(S.degree(k,y))*v for k,v in out.items())
    return out
def degree(divs,exps):
    N=lcm(*exps);places=sorted(set().union(*(set(v) for v in divs)),key=str)
    mat=S.Matrix([[v.get(p,0)*(N//e) for v,e in zip(divs,exps)] for p in places])
    nf=smith_normal_form(mat,domain=S.ZZ)
    return prod(N//gcd(N,abs(int(nf[i,i]))) for i in range(min(nf.shape)))
for c0,B0 in [(1,0),(-1,0),(4,0),(1,1),(1,-1),(4,2),(4,-2),
               (-1,1),(-1,-1),(-4,2),(-4,-2),(1,2),(-1,2),(2,1)]:
    sub={c:c0,B:B0,A:1,kappa:1}
    divs=[divisors(w.subs(sub)) for w in rad];pdiv=divisors(R.subs(sub))
    row=kind(c0,B0)
    for d in range(1,17):
        for m in [1,2,3,4,6,8,12]:
            joint=degree(divs+[pdiv],[d]*4+[m])//m
            assert joint==size(row,d,m),(c0,B0,d,m,joint)
            plus=degree(divs[:2]+[pdiv],[d,d,m])//m
            minus=degree(divs[2:]+[pdiv],[d,d,m])//m
            inter=2*plus*minus//joint
            want=2*d if row in ('zero','negative_cycle') else 2*d//gcd(d,m) if row=='parameter_cycle' else 2
            assert inter==want
            report['mixed_divisor_checks']+=2
print('Mixed divisor degrees and both factor intersections: PASS',flush=True)

def radical_data(N,h,r0):
    r0=S.Rational(r0);fac={int(p):int(v) for p,v in S.factorint(abs(r0.p)).items()}
    for p,v in S.factorint(r0.q).items():fac[int(p)]=fac.get(int(p),0)-int(v)
    fac={p:v for p,v in fac.items() if v}
    a=gcd(h,*fac.values()) if fac else h
    h0=h//a;HH=prod(p for p,v in fac.items() if (v//a)%2)
    dh=HH if HH%4==1 else 4*HH
    reduction=h0%2==0 and N%dh==0
    e=h0//2 if reduction else h0
    acts=[]
    for u in range(1,N):
        if gcd(u,N)!=1:continue
        for z in range(h0):
            if reduction and (-1)**z!=int(S.kronecker_symbol(dh,u)):continue
            chi=((int(bool(r0<0))*(u-1)//2)+a*z)%h
            acts.append((u,chi))
    assert len(acts)==int(S.totient(N))*e
    return e,acts
def constant_actions(row,c0,B0,A0,k0,D0,d,m):
    if row=='generic':return [(u,0,0) for u in range(1,d+1) if gcd(u,d)==1]
    if row=='negative_cycle':return [(u%d,(u-1)//2%d,0) for u in range(1,2*d) if gcd(u,2*d)==1]
    h=d if row=='zero' else gcd(d,m)
    rr=c0/A0**2 if row=='zero' else -B0*k0/A0**2/D0
    e,acts=radical_data(2*d,h,rr)
    return [(u%d,(u-1)//2%d,chi) for u,chi in acts]
def allowed(row,v,eps,eta,theta,d,m):
    p=v[0]+v[1];q=v[2]+v[3]
    if row=='generic':return True
    if row=='zero':return (v[2]-v[0]-eta)%d==0 and (v[3]-v[1]-eta)%d==0 and (p-theta)%d==0
    if row=='negative_cycle':return (v[0]+v[3]-v[1]-v[2]-eta-eps)%d==0
    return (p-q-eta)%d==0 and (p-theta)%gcd(d,m)==0
def group_check(universe):
    identity=tuple(range(len(next(iter(universe)))));reached={identity};gens=[]
    for p in sorted(universe):
        if p in reached:continue
        gens.append(p);queue=list(reached)
        while queue:
            h=queue.pop()
            for g0 in gens:
                v=tuple(h[g0[i]] for i in range(len(h)))
                assert v in universe
                report['closure_checks']+=1
                if v not in reached:reached.add(v);queue.append(v)
    assert reached==universe
    return len(gens)
samples=[(1,0,1,1,1),(-1,0,1,1,1),(2,0,1,1,1),(4,0,2,1,1),
         (1,1,1,1,1),(4,-2,1,1,1),(-1,1,1,1,1),(-4,2,1,1,-1),
         (-1,-1,1,2,1),(1,2,1,1,1)]
for pars in samples:
    c0,B0,A0,k0,D0=map(S.Rational,pars);row=kind(c0,B0)
    for d,m in [(1,1),(2,1),(2,2),(3,2),(4,1),(4,4),(6,3)]:
        const=constant_actions(row,c0,B0,A0,k0,D0,d,m)
        assert len(const)==len(set(const))
        universe=set();geo=set();top_involutions=0
        identity=tuple(range(4*d))
        for u,eta,theta in const:
            for eps in (0,1):
                for v in product(range(d),repeat=4):
                    if not allowed(row,v,eps,eta,theta,d,m):continue
                    perm=tuple(((i^eps)*d+(u*j+v[i])%d) for i in range(4) for j in range(d))
                    universe.add(perm)
                    if u%d==1%d and eta==theta==0:
                        geo.add(perm)
                        if eps and tuple(perm[perm[j]] for j in range(4*d))==identity:top_involutions+=1
        expect=2*size(row,d,m)
        assert len(geo)==expect,(row,d,m,len(geo),expect)
        assert len(universe)==expect*len(const)
        ng=group_check(universe)
        group_check(geo)
        if row=='negative_cycle':assert (top_involutions>0)==(d%2==1)
        for begin in (0,2*d):
            orbit={p[begin] for p in geo}
            assert len(orbit)==2*d
        report['permutation_groups'].append({'parameters':list(map(str,pars)),'row':row,'d':d,'m':m,
          'geometric_order':expect,'arithmetic_order':len(universe),'constant_degree':len(const),
          'generators':ng,'top_involutions':top_involutions})
print('Complete geometric/arithmetic permutation groups and nonsplitting: PASS',flush=True)

actual_cases=[(2,1,-1),(4,2,2),(8,4,2),(8,4,-4),(12,6,-27),
              (12,6,2),(16,8,2),(24,6,S.Rational(-4,9)),
              (24,12,16),(24,12,-64),(8,2,-2),(12,3,S.Rational(8,27)),(16,4,9)]
for N,h,rr in actual_cases:
    rr=S.Rational(rr);e,acts=radical_data(N,h,rr)
    root=(S.exp(S.pi*S.I/h) if rr<0 else 1)*abs(rr)**S.Rational(1,h)
    polynomial,_=S.primitive_element([S.exp(2*S.pi*S.I/N),root],x)
    actual=int(S.degree(polynomial,x));expected=int(S.totient(N))*e
    assert actual==expected,(N,h,rr,actual,expected)
    report['actual_constant_fields'].append({'N':N,'h':h,'r':str(rr),'degree':actual,'primitive_polynomial':str(polynomial)})
    print('Actual constant field:',N,h,rr,actual,flush=True)

for pars in samples:
    c0,B0,A0,k0,D0=map(S.Rational,pars)
    for d,m in [(1,2),(2,1),(2,2),(3,2)]:
        z=A0*x**d+B0;tv=D0*t**m
        for polynomial in [tv*(z*z+c0)-k0*z,tv*(z*z+c0)+k0*z]:
            _,fac=S.Poly(polynomial,x,domain=S.QQ.frac_field(t)).factor_list()
            assert len(fac)==1 and fac[0][1]==1 and fac[0][0].degree()==2*d
            report['function_field_irreducibility_checks']+=1

U=[S.Integer(1),y-T-1]
for n in range(1,12):
    U.append(S.expand((y-(T+1)*(-1)**n)*U[-1]+T*(-1)**(n-1)*(1-(-1)**n)*U[-2]))
for n in range(1,7):assert S.expand(U[2*n]-(y*y-T*T-1)**n)==0
report['symbolic_identities']+=6

report['status']='PASS'
report['runtime_seconds']=monotonic()-start
report['source_sha256']=sha256((HERE/'symmetric_newton_conic_boundary.tex').read_bytes()).hexdigest()
report['verifier_sha256']=sha256(Path(__file__).read_bytes()).hexdigest()
report['qualification']='Finite exact checks verify algebra and group constructions; the written proofs establish every stated parameter and exponent.'
(HERE/'symmetric_newton_conic_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS:',report['mixed_divisor_checks'],'mixed divisor/intersection checks;',len(report['permutation_groups']),
      'complete arithmetic groups;',len(report['actual_constant_fields']),'actual constant fields;',
      report['function_field_irreducibility_checks'],'irreducibility checks over Q(t).',flush=True)
