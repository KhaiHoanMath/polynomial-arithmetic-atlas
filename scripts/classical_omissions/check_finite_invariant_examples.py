#!/usr/bin/env python3
"""Exact finite certificates for the second-round invariant-theory notes.

These verify identities, degrees, and explicit small permutation actions.  They
are not finite evidence substituted for any all-rank irreducibility theorem.
Requires only Python and SymPy.  Output: finite_invariant_examples.json.
"""
import itertools
import json
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
OUT = {"scope": "Exact identities and finite permutation actions; uniform proofs are in the accompanying HTML.", "identities": [], "groups": []}
checks = 0

def check(condition, label):
    global checks
    assert condition, label
    checks += 1

def eqmod(expr, p, variables, label):
    check(sp.Poly(sp.expand(expr), *variables, modulus=p).is_zero, label)
    OUT["identities"].append(label)

X, Y, x, y, z, w, t1, t2, t3 = sp.symbols("X Y x y z w t1 t2 t3")

for q, p in [(2, 2), (3, 3), (4, 2)]:
    g2 = X**q - X - t1
    g3 = g2**q - t1**(q-1)*g2 - t2
    claimed = X**(q*q) - (1+t1**(q-1))*X**q + t1**(q-1)*X - t2
    eqmod(g3-claimed, p, (X,t1,t2), f"unitriangular rank 3, q={q}: displayed polynomial")
    h = x**q*y+x*y**q
    numer = x**(q**3)*y+x*y**(q**3)
    transformed = (x*Y-x**(q*q))**q*(y*Y-y**(q*q)) + (x*Y-x**(q*q))*(y*Y-y**(q*q))**q
    identity = h*Y**(q+1)-h**q*Y**q-numer*Y+h**(q*q)
    eqmod(transformed-identity, p, (x,y,Y), f"Hermitian orbit identity, q={q}")

# Actual orbit products, rather than just the formal recursion.
for p in (2, 3):
    h1 = X**p-X
    tau1 = z**p-z
    h2 = sp.Poly(h1**p-tau1**(p-1)*h1,X,z,modulus=p).as_expr()
    tau2 = h2.subs(X,w)
    product = sp.prod(X-w-a-b*z for a,b in itertools.product(range(p), repeat=2))
    eqmod(product-(h2-tau2),p,(X,z,w),f"U_3({p}): product over all affine roots")

h1=X**2-X
tau1=z**2-z
h2=sp.Poly(h1**2-tau1*h1,X,z,modulus=2).as_expr()
tau2=h2.subs(X,w)
h3=sp.Poly(h2**2-tau2*h2,X,z,w,modulus=2).as_expr()
tau3=h3.subs(X,y)
product=sp.prod(X-y-a-b*z-c*w for a,b,c in itertools.product(range(2),repeat=3))
eqmod(product-(h3-tau3),2,(X,z,w,y),"U_4(2): product over all eight affine roots")

for p in (2,3):
    tau1=x**(p-1)
    h1=X**p-tau1*X
    tau2=(y**p-tau1*y)**(p-1)
    h2=sp.Poly(h1**p-tau2*h1,X,x,y,modulus=p).as_expr()
    allroots=sp.prod(X-a*x-b*y for a,b in itertools.product(range(p),repeat=2))
    shell=sp.prod(X-a*x-b*y for a in range(p) for b in range(1,p))
    eqmod(allroots-h2,p,(X,x,y),f"B_2({p}): full root-space product")
    eqmod(shell-(h1**(p-1)-tau2),p,(X,x,y),f"B_2({p}): irreducible shell product")

# Moore cofactor normalization and exact Eisenstein valuation, in two ranks.
for q,p in [(2,2),(3,3)]:
    for n in (2,3):
        xs=(x,y,z)[:n]
        D=sp.det(sp.Matrix([[a**(q**i) for a in xs] for i in range(n)]))
        augmented=sp.det(sp.Matrix([[a**(q**i) for a in xs+(X,)] for i in range(n+1)]))
        coeffX=sp.Poly(augmented,X).coeff_monomial(X)
        eqmod(coeffX-(-1)**n*D**q,p,xs,f"Moore q={q}, n={n}: coefficient of X has correct sign")
        leading=sp.Poly(D,xs[-1]).LC()
        minpow=min(m[0] for m,c in sp.Poly(leading,*xs[:-1],modulus=p).terms() if c)
        check(minpow==1,f"Moore q={q}, n={n}: leading minor has x1 valuation one")
        OUT["identities"].append(f"Moore q={q}, n={n}: leading minor valuation exactly one")

for c in (1,-1):
    disc=sp.discriminant(Y**4+t1*Y+c,Y)
    eqmod(disc-c,3,(t1,),f"quartic fixed determinant c={c}: discriminant modulo 3")

# Isotropic line orbit product for q=2 (all coefficients already in F_2).
h=x**2*y+x*y**2
projective_product=sp.prod(Y-l**3 for l in (x,y,x+y))
eqmod(h*projective_product-(h*Y**3-h**2*Y**2-(x**8*y+x*y**8)*Y+h**4),2,(X,Y,x,y),"unitary q=2: isotropic line product")

class FF:
    """Prime field or quadratic extension, with exact small integer encodings."""
    def __init__(self,p,quadratic=None,binary_modulus=None):
        self.p=p; self.quadratic=quadratic
        self.binary_modulus=binary_modulus
        self.q=(1 << (binary_modulus.bit_length()-1)) if binary_modulus else (p if quadratic is None else p*p)
    def add(self,a,b):
        if self.binary_modulus: return a^b
        if self.quadratic is None: return (a+b)%self.p
        return (a%self.p+b%self.p)%self.p+self.p*((a//self.p+b//self.p)%self.p)
    def neg(self,a):
        if self.binary_modulus: return a
        if self.quadratic is None: return -a%self.p
        return (-a%self.p)+self.p*((-(a//self.p))%self.p)
    def sub(self,a,b): return self.add(a,self.neg(b))
    def mul(self,a,b):
        if self.binary_modulus:
            out=0
            while b:
                if b&1: out^=a
                a<<=1; b>>=1
                if a&self.q: a^=self.binary_modulus
            return out
        if self.quadratic is None: return a*b%self.p
        a0,a1=a%self.p,a//self.p; b0,b1=b%self.p,b//self.p
        c0,c1=self.quadratic # u^2+c1*u+c0=0
        return (a0*b0-c0*a1*b1)%self.p+self.p*((a0*b1+a1*b0-c1*a1*b1)%self.p)
    def pow(self,a,n):
        out=1
        while n:
            if n&1: out=self.mul(out,a)
            a=self.mul(a,a); n//=2
        return out
    def inv(self,a):
        assert a
        return self.pow(a,self.q-2)
    def dot(self,a,b):
        out=0
        for x,y in zip(a,b): out=self.add(out,self.mul(x,y))
        return out

def determinant(F,A):
    n=len(A); out=0
    for pi in itertools.permutations(range(n)):
        v=1
        for i in range(n): v=F.mul(v,A[i][pi[i]])
        parity=sum(pi[i]>pi[j] for i in range(n) for j in range(i+1,n))%2
        out=F.sub(out,v) if parity else F.add(out,v)
    return out

def action(F,A,v,frob=0):
    return tuple(F.dot(row,tuple(F.pow(a,F.p**frob) for a in v)) for row in A)

def projective(F,v):
    a=next(x for x in v if x)
    inv=F.inv(a)
    return tuple(F.mul(x,inv) for x in v)

def permutation(F,A,roots,frob=0,projectivize=False):
    positions={v:i for i,v in enumerate(roots)}
    return tuple(positions[projective(F,action(F,A,v,frob)) if projectivize else action(F,A,v,frob)] for v in roots)

def permparity(pi):
    return sum(pi[i]>pi[j] for i in range(len(pi)) for j in range(i+1,len(pi)))%2

def compose(a,b): return tuple(a[b[i]] for i in range(len(a)))

def generated(gens,degree):
    ident=tuple(range(degree)); seen={ident}; queue=[ident]
    for a in queue:
        for g in gens:
            b=compose(g,a)
            if b not in seen: seen.add(b); queue.append(b)
    return seen

def record(label,perms,expected,gens=None):
    perms=set(perms)
    check(len(perms)==expected,label+": exact permutation-image order")
    degree=len(next(iter(perms)))
    transitive=len({pi[0] for pi in perms})==degree
    row={"label":label,"degree":degree,"order":len(perms),"transitive":transitive,
         "all_permutations_even":all(permparity(pi)==0 for pi in perms)}
    if gens is not None:
        group=generated(gens,degree)
        check(group==perms,label+": stated generators give entire image")
        row["generators_zero_based"]=gens
    OUT["groups"].append(row)
    return perms

def all_GL(F,n,detvalue=None):
    out=[]
    for flat in itertools.product(range(F.q),repeat=n*n):
        A=tuple(tuple(flat[i*n+j] for j in range(n)) for i in range(n))
        d=determinant(F,A)
        if d and (detvalue is None or d==detvalue): out.append(A)
    return out

for F,n in [(FF(3),2),(FF(2,(1,1)),2),(FF(2),3)]:
    q=F.q
    vectors=list(itertools.product(range(q),repeat=n)); vectors.remove((0,)*n)
    lines=sorted({projective(F,v) for v in vectors})
    GL=all_GL(F,n); SL=[A for A in GL if determinant(F,A)==1]
    orderGL=sp.prod(q**n-q**i for i in range(n)); orderSL=int(orderGL//(q-1))
    check(len(GL)==orderGL,f"GL_{n}({q}) matrix count")
    check(len(SL)==orderSL,f"SL_{n}({q}) matrix count")
    record(f"SL_{n}({q}) nonzero vectors",[permutation(F,A,vectors) for A in SL],orderSL)
    d=sp.gcd(n,q-1)
    projected=record(f"PSL_{n}({q}) projective points",[permutation(F,A,lines,projectivize=True) for A in SL],orderSL//int(d))
    check(len({pi[0] for pi in projected})==len(lines),f"PSL_{n}({q}) is transitive")
    if q==3:
        record("fixed determinant c=-1 over F3: GL2(3)",[permutation(F,A,vectors) for A in GL],48)
        record("fixed determinant c=-1 over F3: PGL2(3)=S4",[permutation(F,A,lines,projectivize=True) for A in GL],24)
    if q==4:
        record("PSL2(4) semilinear descent to F2: S5",[permutation(F,A,lines,j,True) for A in SL for j in (0,1)],120)

def triangular(F,n,unit):
    positions=[(i,j) for i in range(n) for j in range(i,n)]
    options=[range(F.q) if i<j else ([1] if unit else range(1,F.q)) for i,j in positions]
    for entries in itertools.product(*options):
        A=[[0]*n for _ in range(n)]
        for (i,j),a in zip(positions,entries): A[i][j]=a
        yield tuple(tuple(row) for row in A)

for F,n in [(FF(2),3),(FF(2),4),(FF(3),3),(FF(2,(1,1)),3)]:
    q=F.q
    affine=[v+(1,) for v in itertools.product(range(q),repeat=n-1)]
    matrices=list(triangular(F,n,True))
    expected=q**(n*(n-1)//2)
    unitperms=record(f"U_{n}({q}) affine root action",[permutation(F,A,affine) for A in matrices],expected)
    if q==2 and n==3:
        ident=tuple(range(4))
        involutions=[a for a in unitperms if a!=ident and compose(a,a)==ident]
        order_four=[a for a in unitperms if compose(a,a)!=ident and compose(compose(a,a),compose(a,a))==ident]
        check(len(involutions)==5 and len(order_four)==2,"U_3(2) is D8: five involutions and two order-four elements")
        OUT["groups"][-1]["order_four_elements_zero_based"]=order_four
        OUT["groups"][-1]["involutions_zero_based"]=involutions
    if q==4:
        record("U_3(4) relative semilinear action over F2",[permutation(F,A,affine,j) for A in matrices for j in (0,1)],2*expected)
    if q in (2,3):
        shell=[v+(a,) for v in itertools.product(range(q),repeat=n-1) for a in range(1,q)]
        matrices=list(triangular(F,n,False))
        expected=(q-1)**n*q**(n*(n-1)//2)
        record(f"B_{n}({q}) top shell",[permutation(F,A,shell) for A in matrices],expected)

def hermitian(F,q,v,w):
    return F.add(F.mul(F.pow(v[0],q),w[1]),F.mul(F.pow(v[1],q),w[0]))

for q,F in [(2,FF(2,(1,1))),(3,FF(3,(1,0))),(4,FF(2,binary_modulus=0b10011))]:
    vectors=[v for v in itertools.product(range(q*q),repeat=2) if v!=(0,0) and hermitian(F,q,v,v)==0]
    lines=sorted({projective(F,v) for v in vectors})
    U=[]
    for A in all_GL(F,2):
        columns=tuple(tuple(A[i][j] for i in range(2)) for j in range(2))
        if all(hermitian(F,q,columns[i],columns[j])==int(i!=j) for i in range(2) for j in range(2)):
            U.append(A)
    expected=q*(q-1)*(q+1)**2
    check(len(U)==expected,f"U_2({q}) exact matrix count")
    check(len(vectors)==(q*q-1)*(q+1),f"U_2({q}) isotropic vector count")
    check(len(lines)==q+1,f"U_2({q}) isotropic line count")
    vp=[permutation(F,A,vectors) for A in U]
    pp=[permutation(F,A,lines,projectivize=True) for A in U]
    record(f"U_2({q}) isotropic vectors",vp,expected)
    record(f"PGU_2({q})=PGL_2({q}) isotropic lines",pp,q*(q*q-1))
    # Full descent to the prime field. For q=4 the vector constants have degree
    # four, while projective constants have degree two; this checks genuine
    # nonprime-q semilinear arithmetic as well as quadratic unitary descent.
    extension_degree=4 if q==4 else 2
    vpa=[permutation(F,A,vectors,j) for A in U for j in range(extension_degree)]
    ppa=[permutation(F,A,lines,j,True) for A in U for j in range(extension_degree)]
    raw=record(f"U_2({q}) semilinear arithmetic over F_{F.p}",vpa,extension_degree*expected)
    record(f"unitary projective descent to F_{F.p}, q={q}",ppa,(extension_degree//2)*q*(q*q-1))
    # Extract a small, fully certified generating list for the raw action.
    gens=[]; have={tuple(range(len(vectors)))}
    for pi in sorted(raw):
        if pi not in have:
            gens.append(pi); have=generated(gens,len(vectors))
        if have==raw: break
    check(have==raw,f"unitary q={q}: generator closure")
    OUT["groups"][-2]["generators_zero_based"]=gens
    OUT["groups"][-2]["labels"]=vectors

OUT["assertions_passed"]=checks
OUT["status"]="passed"
path=HERE/"finite_invariant_examples.json"
path.write_text(json.dumps(OUT,indent=2)+"\n")
print(json.dumps({"status":"passed","assertions":checks,"identities":len(OUT["identities"]),"groups":len(OUT["groups"]),"output":str(path)}))
