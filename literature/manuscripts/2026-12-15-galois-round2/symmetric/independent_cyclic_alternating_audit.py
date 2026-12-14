#!/usr/bin/env python3
"""Independent exact constants, signed actions, and odd discriminants."""
import hashlib,itertools,json,math,pathlib,sys
import sympy as S
from sympy.polys.numberfields import primitive_element
from sympy.combinatorics import Permutation,PermutationGroup
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'krawtchouk'))
from verify_krawtchouk_conic import disc,units,valuations

def primitive_degree(values):
    x=S.Symbol('x'); p,_=primitive_element(values,x)
    return int(S.degree(p,x))

def cyclic_constants():
    rows=[]
    for d,D in [(3,-3),(3,5),(4,-1),(4,2),(5,5),(5,-5),
                (7,-7),(8,-1),(8,2),(6,-3),(12,-3),(12,3)]:
        z=S.exp(2*S.pi*S.I/d)
        actual=primitive_degree([z+1/z,S.sqrt(D)*(z-1/z)])
        contained=d%abs(disc(D))==0
        H={int(S.kronecker_symbol(disc(D),u))*u%d for u in units(d)} if contained else set(units(d))
        expected=int(S.totient(d))//(2 if contained and D<0 else 1)
        assert actual==expected==len(H),(d,D,actual,expected,H)
        assert all(a*b%d in H for a in H for b in H)
        rows.append(dict(d=d,D=D,actual_degree=actual,multiplier=sorted(H)))
    return rows

def span(gens,mods):
    zero=tuple(0 for _ in mods); out={zero}; todo=[zero]
    while todo:
        a=todo.pop()
        for b in gens:
            c=tuple((x+y)%m for x,y,m in zip(a,b,mods))
            if c not in out:out.add(c);todo.append(c)
    return out

def pure_case(d,s,a,q,n=2):
    a,q=S.Rational(a),S.Rational(q); g=math.gcd(d,s); e=d//g
    pp=sorted(set(valuations(a))|(set(valuations(q)) if n>1 else set()))
    even=d%2==0; mods=([2] if even else [])+[d]*len(pp)
    def col(r):
        vv=valuations(r)
        return tuple(([1 if r<0 else 0] if even else [])+[vv.get(p,0)%d for p in pp])
    cols=[col(a**e)]+([col(q)] if n>1 else [])
    R=[]
    if even:
        v2=0;dd=d
        while dd%2==0:v2+=1;dd//=2
        for k,p in enumerate(pp):
            sig=None
            if v2==1 and p!=2 and d%p==0:sig=(p-1)//2%2
            elif v2==2 and p!=2 and d%p==0:sig=0
            elif v2==2 and p==2:sig=1
            elif v2>=3 and d%p==0:sig=0
            if sig is not None:
                v=[0]*len(pp);v[k]=d//2;R.append(tuple([sig]+v))
    rel=span(R,mods); total=span(R+cols,mods)
    predicted=int(S.totient(d))*len(total)//len(rel)
    # Independently compare table with the quadratic-conductor relation test.
    expected_rel=set()
    for v in itertools.product(*(range(m) for m in mods)):
        sig=v[0] if even else 0; exps=v[1:] if even else v
        if any(2*j%d for j in exps):continue
        h=math.prod(p for p,j in zip(pp,exps) if j)
        ok=(not sig and d%abs(disc(h))==0) or (sig and 2*d%abs(disc(h))==0 and d%abs(disc(h))!=0)
        if ok:expected_rel.add(v)
    assert rel==expected_rel
    av,qv=valuations(a),valuations(q)
    autos=set()
    for u in units(2*d):
        for vp in itertools.product(range(d),repeat=len(pp)):
            if even:
                good=True
                for mask in range(1<<len(pp)):
                    h=math.prod(p for k,p in enumerate(pp) if mask>>k&1)
                    if 2*d%abs(disc(h))==0:
                        parity=sum(vp[k] for k in range(len(pp)) if mask>>k&1)%2
                        if (-1)**parity!=int(S.kronecker_symbol(disc(h),u)):good=False;break
                if not good:continue
            r0=((1 if a<0 else 0)*(u-1)//2+sum(av.get(p,0)*v for p,v in zip(pp,vp)))%g
            r1=((1 if q<0 else 0)*(u-1)//2+sum(qv.get(p,0)*v for p,v in zip(pp,vp)))%d if n>1 else 0
            autos.add((u%d,r0,r1))
    assert len(autos)==predicted
    def perm(u,v,r1):return Permutation([j*d+(u*k+v+j*r1)%d for j in range(n) for k in range(d)])
    group=PermutationGroup([perm(1,g,0)]+[perm(u,r0,r1) for u,r0,r1 in autos])
    assert group.order()==e*predicted
    for j in range(n):
        small=PermutationGroup([Permutation([(u*k+r0+j*r1)%g for k in range(g)]) for u,r0,r1 in autos])
        smallsizes=sorted(e*len(o) for o in small.orbits())
        rootsizes=sorted(len(o) for o in group.orbits() if min(o)//d==j)
        assert smallsizes==rootsizes
    z=S.exp(2*S.pi*S.I/d)
    eta=S.exp(S.pi*S.I/g if a<0 else 0)*abs(a)**S.Rational(1,g)
    beta=S.exp(S.pi*S.I/d if q<0 else 0)*abs(q)**S.Rational(1,d)
    actual=primitive_degree([z,eta]+([beta] if n>1 else []))
    assert actual==predicted,(d,s,a,q,actual,predicted)
    return dict(d=d,s=s,a=str(a),q=str(q),n=n,g=g,e=e,
                matrix_degree=predicted,actual_degree=actual,
                action_count=len(autos),arithmetic_order=int(group.order()),
                factor_orbit_sizes=sorted(map(len,group.orbits())))

def main():
    out=dict(status='running',cyclic_constants=cyclic_constants())
    cases=[(2,2,-1,-2,2),(3,1,2,3,2),(3,3,2,3,2),(4,2,-1,2,2),
           (4,4,4,-4,2),(6,3,-1,2,2),(6,6,-8,4,2),(8,4,-4,-2,2),
           (5,2,-2,3,1),(4,2,2,3,1)]
    out['pure_power_cases']=[]
    for c in cases:
        row=pure_case(*c);out['pure_power_cases'].append(row)
        print('pure',c,row['actual_degree'],flush=True)
    x,z=S.symbols('x z'); dd=[]
    for d in (5,7,9,11):
        L=(d-1)*(d-2);P=L*x**d-2*d*(d-2)*x**(d-1)+d*(d-1)*x**(d-2)
        assert S.expand(S.diff(P,x)-d*L*x**(d-3)*(x-1)**2)==0
        assert P.subs(x,1)==2
        actual=S.discriminant(P-z,x)
        expected=(-1)**((d-1)//2)*d**d*L**(d-1)*z**(d-3)*(z-2)**2
        assert S.expand(actual-expected)==0
        dd.append(d)
    out['alternating_exact_discriminants']=dd;out['status']='pass'
    for name in ('cyclic_scaled_covers.tex','alternating_scaled_covers.tex'):
        out[name+'_sha256']=hashlib.sha256((HERE/name).read_bytes()).hexdigest()
    (HERE/'independent_cyclic_alternating_audit.json').write_text(json.dumps(out,indent=2))
    print('PASS',len(out['cyclic_constants']),len(cases),dd)
if __name__=='__main__':main()
