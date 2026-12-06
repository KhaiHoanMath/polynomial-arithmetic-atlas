"""Integer Frobenius certificates and independent rational tests for Brioschi's quintic.

Requires Python 3, python-flint and SymPy. Run in this directory.
Generate: python verify_brioschi.py make
Replay:   python verify_brioschi.py check
"""
from itertools import permutations
from pathlib import Path
from collections import Counter
import csv,sys
import sympy as sp
from flint import nmod_poly

DIR=Path(__file__).resolve().parent
X,C,T,U,S,P,V=sp.symbols("X C T U S P V")
B=X**5-10*C*X**3+45*C**2*X-C**2
h=(5-U)*(U**2+20)**2
s=4+20*T/(5-T**2)
w=10*(5+T**2)/(5-T**2)
p=(3*s**2-10*s+40+s*w)/2
pair=64*(T**2-5*T-5)**2*(3*T**2+10*T+10)*(3*T**2+10*T+35)**2/(T**2-5)**5
j=(V**2+10*V+5)**3/V
def cycles(pi):
    lengths=[];visited=set()
    for v in range(len(pi)):
        if v in visited:continue
        start=len(visited)
        while v not in visited:visited.add(v);v=pi[v]
        lengths.append(len(visited)-start)
    return sorted(lengths)
def identities():
    assert sp.factor(sp.discriminant(B,X))==sp.factor(5**5*C**8*(1728*C-1)**2)
    assert sp.rem(sp.together(h.subs(U,5-X**2/C)-1/C).as_numer_denom()[0],B,X).expand()==0
    assert sp.factor(B.subs({X:1/(U**2+20),C:1/h}))==0
    assert sp.factor(sp.rem(h,U**2-S*U+P,U).subs({S:s,P:p})-pair)==0
    assert sp.factor(j-1728-(V**2+4*V-1)**2*(V**2+22*V+125)/V)==0
    cycle=(1,2,3,4,0,5)
    pairs=[]
    for a in permutations(range(6)):
        if a[5]!=0 or cycles(a)!=[3,3]:continue
        b=tuple(a.index(c) for c in cycle)
        if cycles(b)==[1,1,2,2]:pairs.append(a)
    assert pairs==[(4,2,3,1,5,0)]
def shape(c,prime):
    F=nmod_poly([-c*c,45*c*c,0,-10*c,0,1],prime)
    factors=F.factor()[1]
    if any(e!=1 for _,e in factors):return ()
    return tuple(sorted(g.degree() for g,_ in factors))
def integer_rows(write):
    primes=list(sp.primerange(2,2000));filename=DIR/'brioschi-integers.csv'
    values=[c for c in range(-2048,2049) if c]
    if write:
        rows=[]
        for c in values:
            a=b=0
            for prime in primes:
                ds=shape(c,prime)
                if ds==(5,) and not a:a=prime
                if 3 in ds and not b:b=prime
                if a and b:break
            assert a and b,c
            rows.append((c,a,b))
        with filename.open("w",newline="") as f:
            w=csv.writer(f);w.writerow(("c","prime_for_5_cycle","prime_for_3_cycle"));w.writerows(rows)
    with filename.open() as f:
        rows=[tuple(map(int,line)) for line in list(csv.reader(f))[1:]]
    assert [r[0] for r in rows]==values
    for c,a,b in rows:
        assert sp.isprime(a) and sp.isprime(b) and shape(c,a)==(5,) and 3 in shape(c,b)
    print(len(rows),'integral specializations with independent S5 witnesses')
def rational_root(f,v):
    return any(g.degree()==1 for g,e in sp.factor_list(sp.Poly(f,v))[1])
def quartic_group(f):
    a,b,c,d=f.monic().all_coeffs()[1:]
    resolvent=V**3-b*V**2+(a*c-4*d)*V+4*b*d-a*a*d-c*c
    if not rational_root(resolvent,V):return 24
    return 4 if len(sp.factor_list(f.as_expr(),extension=sp.sqrt(5))[1])>1 else 8
def rational_cases():
    qs={sp.Rational(a,b) for a in range(-5,6) for b in range(1,6)}
    params=set(qs)
    params.add((1/h).subs(U,sp.Rational(-9,11)))
    for r in qs:
        for expr,variable in [(1/h,U),(1/pair,T),(1/(1728-j),V)]:
            val=expr.subs(variable,r)
            if val.is_Rational:params.add(val)
    counts=Counter();examples={}
    for c in sorted(params-{0,sp.Rational(1,1728)}):
        F=sp.Poly(B.subs(C,c),X);fs=[d for d,e in F.factor_list()[1]];deg=tuple(sorted(z.degree() for z in fs))
        if deg==(5,):
            J=1728-1/c;order=20 if rational_root((V**2+10*V+5)**3-J*V,V) else 120
            assert F.galois_group()[0].order()==order
        elif deg==(1,4):
            Q=next(f for f in fs if f.degree()==4);order=quartic_group(Q);assert Q.galois_group()[0].order()==order
        elif deg==(2,3):
            a,b=sorted(fs,key=lambda x:x.degree());assert b.galois_group()[0].order()==6
            assert a.discriminant()<0 and b.discriminant()<0 and not sp.sqrt(a.discriminant()*b.discriminant()).is_Rational;order=12
        else:
            assert deg==(1,2,2);D=[q.discriminant() for q in fs if q.degree()==2]
            assert max(D)<0 and not sp.sqrt(D[0]*D[1]).is_Rational;order=4
        counts[deg,order]+=1
        if (deg,order) not in examples or (max(abs(c.p),c.q),c.q)<(max(abs(examples[deg,order].p),examples[deg,order].q),examples[deg,order].q):examples[deg,order]=c
    print('Rational factor degrees and independently verified orders',sorted(counts.items()))
    assert len(examples)==7 and set(k for d,k in examples)=={4,8,12,20,24,120}
    print('Small examples (order, parameter):',sorted(examples.items()))
if __name__=='__main__':
    assert sys.argv[1:] in (['make'],['check'])
    identities();integer_rows(sys.argv[1]=='make');rational_cases()
