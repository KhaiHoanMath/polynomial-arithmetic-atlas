#!/usr/bin/env python3
"""Exact orbit identities and small group actions, not a proof by examples."""
import itertools
import json
from pathlib import Path
import sympy as sp

HERE=Path(__file__).resolve().parent
X,Z,x,y,z,s,u,v=sp.symbols('X Z x y z s u v')
out={'scope':'Exact certificates for the supplied all-odd-q proof.','identities':[],'groups':[]}
checks=0
def check(condition,label):
    global checks
    assert condition,label
    checks+=1
def mod(expr,p,variables):
    return sp.Poly(sp.expand(expr),*variables,modulus=p)
def eq(expr,p,variables,label):
    check(mod(expr,p,variables).is_zero,label)
    out['identities'].append(label)

for q in (3,5):
    m=(q+1)//2; r=(q-1)//2
    F=lambda Y:(s*Z**2-2*(Y+s**m)*Z+s**q)**m
    divided=sp.div(sp.Poly(sp.expand(F(u)-F(0)),u),sp.Poly(u,u))[0].as_expr()
    P=sp.expand(Z**(q+1)-v*Z+u**(q-1)-divided)
    Q=x*x-y*y+z*z
    H1=x**(q+1)-y**(q+1)+z**(q+1)
    H2=x**(q*q+1)-y**(q*q+1)+z**(q*q+1)
    D=H1-Q**m
    roots=[a*x-b*y+c*z for a,b,c in itertools.product(range(q),repeat=3)
           if (a,b,c)!=(0,0,0) and (a*a-b*b+c*c)%q==0]
    check(len(roots)==q*q-1,f'q={q}: isotropic vector count')
    prod=sp.Poly(1,X,x,y,z,modulus=q)
    for root in roots:
        prod*=sp.Poly(X-root,X,x,y,z,modulus=q)
    zz=X**(q-1)
    F0=(Q*zz**2-2*Q**m*zz+Q**q)**m
    Fu=(Q*zz**2-2*H1*zz+Q**q)**m
    rhs=D*X**(q*q-1)-(H2-Q**((q*q+1)//2))*zz+D**q-Fu+F0
    eq(D*prod.as_expr()-rhs,q,(X,x,y,z),f'q={q}: actual isotropic orbit product')
    b=s**r
    residual=Z*(Z*(Z-b)**(q-1)-(v-b**q))
    eq(P.subs(u,0)-residual,q,(Z,s,v),f'q={q}: zero orbit-product projective factorization')
    vector=X**(q-1)*((X**q-b*X)**(q-1)-(v-b**q))
    eq(P.subs({u:0,Z:X**(q-1)})-vector,q,(X,s,v),f'q={q}: zero orbit-product vector factorization')
    out['identities'].append({'q':q,'projective_polynomial':str(mod(P,q,(Z,s,u,v)).as_expr())})
    if q==3:
        claimed=Z**4+s*Z**3+(s*s-u)*Z**2+(s**3-v)*Z+u*u
        eq(P-claimed,3,(Z,s,u,v),'q=3: displayed quartic and even octic')

class Field:
    def __init__(self,q): self.q=q; self.p=3 if q==9 else q
    def add(self,a,b):
        return ((a%3+b%3)%3+3*((a//3+b//3)%3)) if self.q==9 else (a+b)%self.p
    def neg(self,a):
        return self.mul(self.p-1,a)
    def sub(self,a,b): return self.add(a,self.neg(b))
    def mul(self,a,b):
        if self.q!=9:return a*b%self.p
        a0,a1=a%3,a//3; b0,b1=b%3,b//3
        return (a0*b0-a1*b1)%3+3*((a0*b1+a1*b0)%3)
    def power(self,a,n):
        out=1
        while n:
            if n&1:out=self.mul(out,a)
            a=self.mul(a,a);n//=2
        return out
    def inv(self,a):
        assert a
        return self.power(a,self.q-2)
    def dot(self,a,b):
        t=0
        for x,y in zip(a,b):t=self.add(t,self.mul(x,y))
        return t

for q in (3,5,9):
    f=Field(q)
    def Q(a):return f.add(f.mul(a[0],a[1]),f.mul(a[2],a[2]))
    def normalize(a):
        lead=next(t for t in a if t)
        return tuple(f.mul(t,f.inv(lead)) for t in a)
    vectors=[a for a in itertools.product(range(q),repeat=3) if any(a) and Q(a)==0]
    lines=sorted({normalize(a) for a in vectors})
    check(len(vectors)==q*q-1 and len(lines)==q+1,f'q={q}: conic orbit sizes')
    mats=set()
    for a,b,c,d in itertools.product(range(q),repeat=4):
        det=f.sub(f.mul(a,d),f.mul(b,c))
        if not det:continue
        scale=f.inv(det)
        raw=((f.mul(a,a),f.neg(f.mul(b,b)),f.mul(2,f.mul(a,b))),
             (f.neg(f.mul(c,c)),f.mul(d,d),f.neg(f.mul(2,f.mul(c,d)))),
             (f.mul(a,c),f.neg(f.mul(b,d)),f.add(f.mul(a,d),f.mul(b,c))))
        M=tuple(tuple(f.mul(scale,t) for t in row) for row in raw)
        mats.add(M)
        mats.add(tuple(tuple(f.neg(t) for t in row) for row in M))
    expected=2*q*(q*q-1)
    check(len(mats)==expected,f'q={q}: O3 order from normalized symmetric squares')
    probes=((1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1))
    check(all(Q(tuple(f.dot(row,a) for row in M))==Q(a)
              for M in mats for a in probes),f'q={q}: all quadratic Gram coefficients preserved')
    vi={a:i for i,a in enumerate(vectors)};li={a:i for i,a in enumerate(lines)}
    vp=set();lp=set();vpa=set();lpa=set()
    for M in mats:
        for frob in range(2 if q==9 else 1):
            def act(a):return tuple(f.dot(row,tuple(f.power(t,f.p**frob) for t in a)) for row in M)
            pvec=tuple(vi[act(a)] for a in vectors)
            pline=tuple(li[normalize(act(a))] for a in lines)
            vpa.add(pvec);lpa.add(pline)
            if frob==0:vp.add(pvec);lp.add(pline)
    check(len(vp)==expected,f'q={q}: vector action faithful')
    check(len(lp)==expected//2,f'q={q}: projective kernel has exactly two elements')
    ext=2 if q==9 else 1
    check(len(vpa)==expected*ext,f'q={q}: arithmetic vector action')
    check(len(lpa)==expected//2*ext,f'q={q}: arithmetic projective action')
    check(len({g[0] for g in vp})==len(vectors),f'q={q}: vector transitivity')
    check(len({g[0] for g in lp})==len(lines),f'q={q}: projective transitivity')
    out['groups'].append({'q':q,'vector_degree':len(vectors),'projective_degree':len(lines),
      'geometric_vector_order':len(vp),'geometric_projective_order':len(lp),
      'arithmetic_over_prime_field_vector_order':len(vpa),
      'arithmetic_over_prime_field_projective_order':len(lpa),
      'constant_degree':ext,'projective_kernel_order':2})

out['assertions_passed']=checks;out['status']='passed'
path=HERE/'orthogonal_certificate.json'
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'passed','assertions':checks,'output':str(path)}))
