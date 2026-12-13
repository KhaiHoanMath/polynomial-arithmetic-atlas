#!/usr/bin/env python3
"""Finite identities supplement, and do not replace, the general proof."""
import itertools
import json
from pathlib import Path
import sympy as s

T = s.Symbol('T')
checks = []

def modzero(expr, variables, p):
    return s.Poly(s.expand(expr), *variables, modulus=p).is_zero

def permutation_sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))

G = list(itertools.permutations(range(3)))
idx = {g:i for i,g in enumerate(G)}
def compose(g,h): return tuple(g[h[i]] for i in range(3))
def inverse(g): return tuple(g.index(i) for i in range(3))
x = s.symbols('x0:6')
M = s.Matrix(6,6,lambda i,j:x[idx[compose(G[i],inverse(G[j]))]])
D = M.charpoly(T).as_expr()
reps = []
for g in G:
    reps.append(s.Matrix(2,2,lambda i,j:int(g[j]==i)-int(g[2]==i)))
A = s.zeros(2)
for a,R in zip(x,reps): A += a*R
P2 = A.charpoly(T).as_expr()
plus = sum(x)
minus = sum(a*permutation_sign(g) for a,g in zip(x,G))
assert s.expand(D-(T-plus)*(T-minus)*P2**2)==0
checks.append('S3: universal integral 6x6 regular characteristic polynomial factors 1+1+2+2')
assert modzero(D-(T-plus)**2*P2**2, (T,*x),2)
checks.append('S3 characteristic 2: composition multiplicities 2,2')
assert modzero(P2-(T-plus)*(T-minus),(T,*x),3)
assert modzero(D-(T-plus)**3*(T-minus)**3,(T,*x),3)
checks.append('S3 characteristic 3: composition multiplicities 3,3')

def rank_mod(rows,p):
    a = [[int(v)%p for v in row] for row in rows]
    r = 0
    for j in range(len(a[0])):
        h = next((h for h in range(r,len(a)) if a[h][j]), None)
        if h is None: continue
        a[r],a[h] = a[h],a[r]
        c = pow(a[r][j],-1,p)
        a[r] = [(v*c)%p for v in a[r]]
        for h in range(len(a)):
            if h != r:
                c=a[h][j]
                a[h]=[(v-c*w)%p for v,w in zip(a[h],a[r])]
        r += 1
    return r
rows = [[1]*6]+[[R[i,j] for R in reps] for i in range(2) for j in range(2)]
assert rank_mod(rows,2)==5
checks.append('S3 characteristic 2: quotient map onto independent 1x1 and 2x2 blocks has rank 5')

for n,p in [(2,2),(3,3),(4,2),(5,5)]:
    y=s.symbols(f'y0:{n}')
    C=s.Matrix(n,n,lambda i,j:y[(i-j)%n])
    assert modzero(C.charpoly(T).as_expr()-(T-sum(y))**n,(T,*y),p)
    checks.append(f'C{n} in characteristic {p}: exact augmentation power')

y=s.symbols('y0:3')
C=s.Matrix(3,3,lambda i,j:y[(i-j)%3])
ss=sum(y); a=y[0]+y[2]; b=y[1]+y[2]
q=T*T+b*T+a*a+a*b+b*b
assert modzero(C.charpoly(T).as_expr()-(T+ss)*q,(T,*y),2)
w=s.Symbol('w')
rem=s.rem(s.Poly(q.subs(T,a+b*w),w,*y,modulus=2),s.Poly(w*w+w+1,w,*y,modulus=2))
assert rem.is_zero
checks.append('C3 over F2: exact F4 constant quadratic and explicit root a+b*omega')

# Quaternion basis: signed 1,i,j,k encoded (sign,index).
Q=[(sign,i) for i in range(4) for sign in (1,-1)]
qidx={g:i for i,g in enumerate(Q)}
def qmul(g,h):
    a,i=g; b,j=h
    if i==0:return(a*b,j)
    if j==0:return(a*b,i)
    if i==j:return(-a*b,0)
    positive={(1,2):3,(2,3):1,(3,1):2}
    if (i,j) in positive:return(a*b,positive[i,j])
    return(-a*b,positive[j,i])
def qinv(g): return g if g[1]==0 else (-g[0],g[1])
for values in [(0,1,2,3,4,5,6,7),(2,-1,3,0,-2,4,7,-3),(1,3,5,7,11,13,17,19)]:
    QM=s.Matrix(8,8,lambda i,j:values[qidx[qmul(Q[i],qinv(Q[j]))]])
    u=[values[2*i]-values[2*i+1] for i in range(4)]
    quadratic=T*T-2*u[0]*T+sum(v*v for v in u)
    linear=s.Integer(1)
    for aa,bb in itertools.product((-1,1),repeat=2):
        lam=values[0]+values[1]+aa*(values[2]+values[3])+bb*(values[4]+values[5])+aa*bb*(values[6]+values[7])
        linear*=T-lam
    assert s.expand(QM.charpoly(T).as_expr()-linear*quadratic**2)==0
checks.append('Q8: three exact integer regular-matrix checks of rational Schur-index-two formula')

out={'status':'PASS','checks':checks,'warning':'These finite identities do not replace the all-group proof in group_determinants_all_fields.html.'}
path=Path(__file__).with_name('check_group_determinants.json')
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
