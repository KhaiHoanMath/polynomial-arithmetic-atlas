"""Exact certificates for the complete coalesced-pole conic theorem."""
from pathlib import Path
from itertools import product
from math import gcd,lcm,prod
from hashlib import sha256
from time import monotonic
import ast,json
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
HERE=Path(__file__).resolve().parent
start=monotonic()
y,H,T,k,kappa,B,A,D,r,s,t,x=S.symbols('y H T k kappa B A D r s t x')
report={'status':'running','symbolic_identities':0,'mixed_divisor_checks':0,
        'permutation_groups':[],'actual_constant_fields':[],
        'closure_checks':0,'function_field_factorization_checks':0}
# Reuse the already independently audited exact arithmetic helpers, without
# executing either companion verifier's tests.
for filename,names in [
 ('verify_symmetric_newton_conic.py',{'divisors','degree','group_check'}),
 ('verify_newton_conic_joint_groups.py',{'rational_data','disc','relations','lattice_delta','signed_degree','constant_actions'})]:
    tree=ast.parse((HERE/filename).read_text())
    funcs=[z for z in tree.body if isinstance(z,ast.FunctionDef) and z.name in names]
    assert {z.name for z in funcs}==names
    exec(compile(ast.Module(body=funcs,type_ignores=[]),filename,'exec'))
R=kappa*y/(y-k)**2
rad=[(y-B)/A,(k*k/y-B)/A,(2*k-B-y)/A,(2*k-B-k*k/y)/A]
G=r+k*k*(s-r)/(H-k)**2
f=T*T-2*k*(G-r)*T+k*k*(G-r)*(G-s)
assert S.cancel((H-k)**4*f-(T*(H-k)**2-k*k*(s-r)*H)*(T*(H-k)**2-k*k*(s-r)*(2*k-H)))==0
assert all(S.cancel(rad[j].subs(y,k*k/y)-rad[i])==0 for j,i in enumerate((1,0,3,2)))
for left,right,sub in [
 (rad[0]*rad[1],k*k/A**2,{B:0}),
 (rad[2]*rad[3],k*k/A**2,{B:2*k}),
 (rad[0]/rad[1],y/k,{B:-k}),
 (rad[2]/rad[3],y/k,{B:3*k}),
 (rad[2],-rad[0],{B:k}),(rad[3],-rad[1],{B:k}),
 (rad[0]*rad[1],-k*kappa/(A*A*R),{B:k})]:
    assert S.cancel((left-right).subs(sub))==0
    report['symbolic_identities']+=1
assert S.cancel((y-k)*(k*k/y-k)*R/D+k*kappa/D)==0
def row(k0,B0):
    if B0==k0:return 'center'
    if B0==0:return 'zero'
    if B0==2*k0:return 'two'
    if B0==-k0:return 'minus'
    if B0==3*k0:return 'three'
    return 'generic'
def kernel_size(kind,d,m):
    if kind=='center':return d*d//gcd(d,m)
    if kind in ('zero','two'):return d**3//gcd(d,m,2)
    if kind in ('minus','three'):return d**4//gcd(d,m,2)
    return d**4
for k0 in [S.Rational(1),S.Rational(-1),S.Rational(2),S.Rational(-1,9)]:
    for B0 in [0,k0,2*k0,-k0,3*k0,4*k0,k0/2]:
        sub={k:k0,B:B0,A:1,kappa:1}
        dv=[divisors(z.subs(sub)) for z in rad];pd=divisors(R.subs(sub));kind=row(k0,B0)
        for d in range(1,13):
            for m in [1,2,3,4,6,8]:
                joint=degree(dv+[pd],[d]*4+[m])//m
                assert joint==kernel_size(kind,d,m)
                plus=degree(dv[:2]+[pd],[d,d,m])//m
                minus=degree(dv[2:]+[pd],[d,d,m])//m
                inter=2*plus*minus//joint
                assert inter==(2*d*d//gcd(d,m) if kind=='center' else 2)
                report['mixed_divisor_checks']+=2
print('Every mixed divisor row and exact intersection: PASS',flush=True)

def field_data(pars,d,m):
    k0,B0,A0,k0p,D0=map(S.Rational,pars);kind=row(k0,B0);g=gcd(d,m);h=gcd(d,m,2)
    N=d;values=[];chars=[]
    if kind=='center':
        N=2*d;rr=-k0*k0p/(A0*A0*D0)
        values=[rr**(N//g)];chars=[('eta',S.Rational(-1),d),('lambda',rr,g)]
    elif kind in ('zero','two') and h==1:
        values=[(k0/A0)**2];chars=[('gamma',(k0/A0)**2,d)]
    elif kind in ('zero','two'):
        sign=1 if kind=='zero' else -1
        rr=sign*k0/A0;ss=sign*D0/(A0*k0p)
        values=[rr*rr,ss**(d//2)];chars=[('gamma',rr,d//2),('lambda',ss,2)]
    elif kind in ('minus','three') and h==2:
        rr=D0/(k0*k0p);values=[rr**(d//2)];chars=[('lambda',rr,2)]
    return kind,N,values,chars
def constants(pars,d,m):
    kind,N,values,chars=field_data(pars,d,m);h=gcd(d,m,2)
    raw=constant_actions('general',values,chars,N)
    out=set()
    for u,images in raw:
        chi={name:value for (name,_,_),value in zip(chars,images)}
        gamma=chi.get('gamma',0)
        if kind in ('zero','two') and h==2:gamma*=2
        out.add((u%d,chi.get('eta',0),gamma,chi.get('lambda',0)))
    assert len(out)==signed_degree(values,N),(pars,d,m,len(out),signed_degree(values,N))
    return out
def allowed(kind,v,eps,eta,gamma,lam,d,m):
    h=gcd(d,m,2);g=gcd(d,m)
    if kind=='center':return (v[2]-v[0]-eta)%d==0 and (v[3]-v[1]-eta)%d==0 and (v[0]+v[1]-lam)%g==0
    if kind in ('zero','two'):
        i=0 if kind=='zero' else 2
        return (v[i]+v[i+1]-gamma)%d==0 and (h==1 or (v[i]-lam-eps)%2==0)
    if kind in ('minus','three') and h==2:
        i=0 if kind=='minus' else 2
        return (v[i]-v[i+1]-lam-eps)%2==0
    return True
samples=[(1,0,1,1,1),(1,0,1,1,-1),(2,0,1,1,3),(2,0,1,1,2),
         (1,2,1,1,1),(2,4,1,1,3),(1,1,1,1,1),(1,1,1,3,1),
         (1,-1,1,1,1),(1,-1,1,1,2),(1,3,1,1,1),(1,4,1,1,1)]
for pars in samples:
    kind=row(pars[0],pars[1])
    for d,m in [(1,1),(2,1),(2,2),(3,2),(4,1),(4,2),(4,4),(6,2)]:
        cc=constants(pars,d,m);universe=set();geo=set();ntop=0
        identity=tuple(range(4*d));h=gcd(d,m,2)
        for u,eta,gamma,lam in cc:
            for eps in (0,1):
                for v in product(range(d),repeat=4):
                    if not allowed(kind,v,eps,eta,gamma,lam,d,m):continue
                    perm=tuple((i^eps)*d+(u*j+v[i])%d for i in range(4) for j in range(d))
                    universe.add(perm)
                    if u%d==1%d and eta==gamma==lam==0:
                        geo.add(perm)
                        if eps and tuple(perm[perm[j]] for j in range(4*d))==identity:ntop+=1
        order=2*kernel_size(kind,d,m)
        assert len(geo)==order and len(universe)==order*len(cc)
        ng=group_check(universe);group_check(geo)
        assert (ntop==0)==(kind in ('minus','three') and h==2)
        for i in (0,2):
            active=h==2 and ((kind=='zero' and i==0) or (kind=='two' and i==2))
            assert len({p[i*d] for p in geo})==(d if active else 2*d)
            lam_rational=all(lam==0 for _,_,_,lam in cc)
            assert len({p[i*d] for p in universe})==(d if active and lam_rational else 2*d)
        report['permutation_groups'].append({'parameters':list(map(str,pars)),'row':kind,'d':d,'m':m,
          'geometric_order':order,'arithmetic_order':len(universe),'constant_degree':len(cc),
          'generators':ng,'order_two_seed_lifts':ntop})
print('Every phase action, nonsplitting and arithmetic factor orbit: PASS',flush=True)

actual_cases=[((1,0,1,1,1),2,2),((1,0,1,1,-1),2,2),
 ((2,0,1,1,3),4,2),((2,0,1,1,2),4,2),((2,4,1,1,3),4,2),
 ((2,0,1,-1,1),6,2),((2,-2,1,3,5),4,2),
 ((1,1,1,1,1),4,4),((1,1,1,2,1),4,2),((1,1,1,3,1),4,4),
 ((1,1,1,1,1),6,3),((1,4,1,1,1),3,2),((2,0,1,1,1),4,1),((2,0,1,1,1),3,1)]
for pars,d,m in actual_cases:
    kind,N,values,chars=field_data(pars,d,m)
    generators=[S.exp(2*S.pi*S.I/N)]
    for name,rr,j in chars:
        generators.append((S.exp(S.pi*S.I/j) if rr<0 else 1)*abs(rr)**S.Rational(1,j))
    polynomial,_=S.primitive_element(generators,x)
    actual=int(S.degree(polynomial,x));expected=signed_degree(values,N)
    assert actual==expected,(pars,d,m,actual,expected)
    report['actual_constant_fields'].append({'parameters':list(map(str,pars)),'d':d,'m':m,
       'degree':actual,'primitive_polynomial':str(polynomial)})
    print('Actual constant field:',kind,d,m,actual,flush=True)

for pars in samples:
    k0,B0,A0,kp,D0=map(S.Rational,pars);kind=row(k0,B0)
    for d,m in [(1,2),(2,1),(2,2),(3,2),(4,4)]:
        hh=A0*x**d+B0;tv=D0*t**m
        cc=constants(pars,d,m);lam_rational=all(lam==0 for _,_,_,lam in cc)
        for which,polynomial in enumerate([tv*(hh-k0)**2-kp*hh,tv*(hh-k0)**2-kp*(2*k0-hh)]):
            _,factors=S.Poly(polynomial,x,domain=S.QQ.frac_field(t)).factor_list()
            assert all(mul==1 for _,mul in factors)
            active=gcd(d,m,2)==2 and ((kind=='zero' and which==0) or (kind=='two' and which==1))
            expected=[d,d] if active and lam_rational else [2*d]
            assert sorted(fac.degree() for fac,_ in factors)==expected,(pars,d,m,which,factors)
            report['function_field_factorization_checks']+=1

q,a0=S.symbols('q a0')
shape=(3*q+1)/(q*q*(1-q))
bb=q*(q+1)/(1-a0*q);cc=q**4/((1-a0*q)*(1-a0*q*q))
kk=q*q*(q-1)/(2*(q+1))
assert S.cancel(bb.subs(a0,shape)-2*kk)==0
assert S.cancel(cc.subs(a0,shape)-kk*kk)==0
assert shape.subs(q,-S.Rational(1,3))==0
assert kk.subs(q,-S.Rational(1,3))==-S.Rational(1,9)
assert (kk*kk*(1/q-1)).subs(q,-S.Rational(1,3))==-S.Rational(4,81)
report['symbolic_identities']+=5
report['status']='PASS';report['runtime_seconds']=monotonic()-start
report['source_sha256']=sha256((HERE/'coalesced_pole_newton_conic.tex').read_bytes()).hexdigest()
report['verifier_sha256']=sha256(Path(__file__).read_bytes()).hexdigest()
report['helper_source_sha256']={name:sha256((HERE/name).read_bytes()).hexdigest() for name in
 ['verify_symmetric_newton_conic.py','verify_newton_conic_joint_groups.py']}
report['qualification']='The exact finite computations check identities and constructions; the written proof establishes every stated parameter and exponent.'
(HERE/'coalesced_pole_conic_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS:',report['mixed_divisor_checks'],'divisor/intersection checks;',len(report['permutation_groups']),
 'complete arithmetic groups;',len(report['actual_constant_fields']),'actual constant fields;',
 report['function_field_factorization_checks'],'factorization checks over Q(t).',flush=True)
