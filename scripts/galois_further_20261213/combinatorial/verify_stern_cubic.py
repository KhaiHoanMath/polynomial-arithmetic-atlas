"""Exact finite diagnostics for the uniform proof; these are not its proof.

Only integer, rational, Eisenstein-integer and finite-field arithmetic is used.
"""
from __future__ import annotations
import json
from math import gcd, isqrt
from pathlib import Path
import sympy as S

X=S.Symbol('X')
ONE=(1,0); OMEGA=(0,1); LAMBDA=(1,-1)
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def mul(x,y):
    a,b=x;c,d=y
    return (a*c-b*d,a*d+b*c-b*d)
def conj(x): return (x[0]-x[1],-x[1])
def norm(x): return x[0]*x[0]-x[0]*x[1]+x[1]*x[1]
def power(x,n):
    y=ONE
    while n:
        if n&1:y=mul(y,x)
        x=mul(x,x);n//=2
    return y
def divide(x,y):
    n=norm(y);a,b=mul(x,conj(y))
    return (a//n,b//n) if a%n==b%n==0 else None
def prime_element(q):
    assert q%3==1
    for b in range(1,2*isqrt(q)+3):
        z=4*q-3*b*b
        if z<0: break
        t=isqrt(z)
        if t*t==z and (b+t)%2==0:
            a=(b+t)//2
            assert norm((a,b))==q
            return (a,b)
    raise AssertionError(q)
def reduce_cubes(R):
    remaining=R;z=ONE;factors=[]
    for q in map(int,S.factorint(norm(R))):
        if q==3:pis=[LAMBDA]
        elif q%3==2:pis=[(q,0)]
        else:
            pi=prime_element(q);pis=[pi,conj(pi)]
        for pi in pis:
            e=0
            while True:
                quotient=divide(remaining,pi)
                if quotient is None:break
                remaining=quotient;e+=1
            if e:
                z=mul(z,power(pi,e//3));factors.append((q,pi,e%3,e))
    assert norm(remaining)==1
    R0=remaining
    for q,pi,r,e in factors:R0=mul(R0,power(pi,r))
    assert mul(power(z,3),R0)==R
    return R0,z,remaining,factors
def powmod_pair(a,n,q):
    def mm(x,y):
        z=mul(x,y);return(z[0]%q,z[1]%q)
    x=(a[0]%q,a[1]%q);y=ONE
    while n:
        if n&1:y=mm(y,x)
        x=mm(x,x);n//=2
    return y
def cyclic_data(p,c):
    a=p+2-c;b=2*p-c
    delta=int(S.discriminant(X**3+a*X**2+b*X+p,X));k=isqrt(delta)
    assert k*k==delta
    P=a*a-3*b;Q=2*a**3-9*a*b+27*p
    R=((-Q+3*k)//2,3*k)
    assert 4*P**3==Q**2+27*k*k and norm(R)==P**3
    R0,z,unit,factors=reduce_cubes(R)
    tame=1
    for q in sorted({q for q,pi,r,e in factors if r}):
        assert q%3==1;tame*=q
    lam3=power(LAMBDA,3)
    eps=0 if any(divide(add(R0,(-s,0)),lam3) is not None for s in (1,-1)) else 1
    F=tame*9**eps
    assert k%F==0
    return dict(p=p,c=c,delta=delta,P=P,Q=Q,R=R,R0=R0,z=z,unit=unit,
                factors=factors,conductor=F,index=k//F,epsilon3=eps)
def char_prime(data,q,alternate=False):
    assert q!=3 and data['conductor']%q
    R0=data['R0']
    if q%3==1:
        roots=[int(x) for x in range(q) if (x*x+x+1)%q==0]
        w=roots[-1] if alternate else roots[0]
        residue=pow((R0[0]+R0[1]*w)%q,(q-1)//3,q)
        return [1,w,w*w%q].index(residue)
    residue=powmod_pair(R0,(q*q-1)//3,q)
    roots=[(1,0),(0,1),((q-1)%q,(q-1)%q)]
    return 2*roots.index(residue)%3
def char_integer(data,r):
    assert r>0 and gcd(r,data['conductor'])==1 and r%3
    return sum(e*char_prime(data,int(q)) for q,e in S.factorint(r).items())%3
def character(data,h):
    F=data['conductor'];r=h%F or F
    while r%3==0:r+=F
    return char_integer(data,r)

def main():
    counts=dict(seed_pairs=0,bad_prime_checks=0,cyclic_seeds=0,
                exceptional_seeds=0,character_comparisons=0,
                frobenius_comparisons=0,matrix_checks=0,
                actual_sextic_groups=0)
    examples=[]
    for p in S.primerange(3,250):
        p=int(p)
        for c in range(1,p-1):
            a=p+2-c;b=2*p-c;v=c*(p-c)
            f=X**3+a*X**2+b*X+p
            delta=int(S.discriminant(f,X))
            assert delta==v*v+(10*p-4)*v-4*p**3+13*p*p-32*p
            assert delta%4==1 and delta
            assert not any(f.subs(X,r)==0 for r in (1,-1,p,-p))
            counts['seed_pairs']+=1
            if (c*c+4)%p==0:
                assert delta%p==0 and delta%(p*p)!=0
                counts['bad_prime_checks']+=1
            t=isqrt(p-1)
            exceptional=t*t==p-1 and c==(t-1)**2
            if exceptional:
                assert S.expand(f-(X*(X+t+1)**2+p))==0
                assert (c*c+4)%p==0
                counts['exceptional_seeds']+=1
            if delta>0 and isqrt(delta)**2==delta:
                counts['cyclic_seeds']+=1;data=cyclic_data(p,c)
                F=data['conductor'];values={}
                for h in range(1,min(F,120)):
                    if gcd(h,F)!=1:continue
                    values[h]=character(data,h)
                    r=h
                    while r%3==0:r+=F
                    r2=r+F
                    while r2%3==0:r2+=F
                    assert char_integer(data,r)==char_integer(data,r2)
                    counts['character_comparisons']+=1
                for q in S.primerange(2,80):
                    q=int(q)
                    if q==3 or F%q==0:continue
                    j=char_prime(data,q)
                    if q%3==1:assert j==char_prime(data,q,True)
                    if delta%q:
                        degrees=sorted(g.degree() for g,e in S.Poly(f,X,modulus=q).factor_list()[1] for _ in range(e))
                        assert degrees==([1,1,1] if j==0 else [3]),(p,c,q,j,degrees)
                        counts['frobenius_comparisons']+=1
                if len(examples)<16:examples.append(data)
    for u in range(1,25):
        outputs={((sum(e)-2*e[0])%u,(sum(e)-2*e[1])%u,(sum(e)-2*e[2])%u)
                 for e in __import__('itertools').product(range(u),repeat=3)}
        assert len(outputs)==u**3//gcd(2,u)**2
        if u%2==0:assert all(e[0]%2==e[1]%2==e[2]%2 for e in outputs)
        counts['matrix_checks']+=1
    from sympy.polys.numberfields import galois_group
    sextics=[]
    for p,c,wanted in [(3,1,48),(5,1,12),(5,2,48),(13,6,24),
                       (17,7,24),(17,9,12),(37,25,12)]:
        f=X**6+(p+2-c)*X**4+(2*p-c)*X**2+p
        group,alternating=galois_group(f,X)
        assert group.order()==wanted
        sextics.append(dict(p=p,c=c,degree=6,order=int(group.order())))
        counts['actual_sextic_groups']+=1
    result=dict(status='passed',scope='Finite exact diagnostics only; the Markdown proof is uniform.',counts=counts,cyclic_examples=examples,actual_sextic_groups=sextics)
    out=Path(__file__).with_name('stern_cubic_checks.json');out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='passed',counts=counts,examples=[{k:d[k] for k in ('p','c','delta','conductor','index','R0','unit')} for d in examples]),indent=2))

if __name__=='__main__':main()
