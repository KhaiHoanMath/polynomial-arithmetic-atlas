from math import comb, gcd, prod
import sympy as sp
from flint import fmpz_poly, nmod_poly
from itertools import combinations
from random import Random
r=Random(127)
def qchecks():
    count=[0,0,0]
    for L in range(1,43):
        p=next(m*L+1 for m in range(101,10000) if sp.isprime(m*L+1) and m*L>6000)
        Y=nmod_poly([0,1],p)
        q=pow(int(sp.primitive_root(p)),(p-1)//L,p)
        assert pow(q,L,p)==1 and all(pow(q,i,p)!=1 for i in range(1,L))
        D=[2+0*Y,Y]
        R=[1+0*Y,Y]
        n=3*L+2
        for i in range(2,n+1):
            D.append(Y*D[-1]-D[-2])
            R.append(Y*R[-1]-R[-2])
        R.append(0*Y)
        def recur(a,b,c,d,q):
            g=a*b*c*d %p
            A=(1-a*b)*(1-a*c)*(1-a*d)*pow((a*(1-g))%p,-1,p)%p
            fs=[1+0*Y,Y-a-pow(a,-1,p)+A]
            for j in range(1,n):
                t=pow(q,j,p);u=pow(q,j-1,p)
                B=(1-a*b*t)*(1-a*c*t)*(1-a*d*t)*(1-g*u)*pow(a*(1-g*t*u)*(1-g*t*t)%p,-1,p)%p
                C=a*(1-t)*(1-b*c*u)*(1-b*d*u)*(1-c*d*u)*pow((1-g*u*u)*(1-g*u*t)%p,-1,p)%p
                fs.append((Y-a-pow(a,-1,p)+B+C)*fs[-1]-(A*C%p)*fs[-2])
                A=B
            return fs
        for shapes in (1,2,3,4):
            for _ in range(5):
                while True:
                    a,b,c,d=xs=[r.randrange(1,p) for _ in range(shapes)]+[0]*(4-shapes)
                    if pow(prod(xs),L,p)!=1 and all(pow(x*y,L,p)!=1 for x,y in combinations(xs,2)):break
                X=[pow(x,L,p) for x in xs]
                E=(sum(X)-sum(prod(z) for z in combinations(X,3)))*pow(1-prod(X),-1,p)%p
                fs=recur(*xs,q)
                for j in range(L,n+1):
                    assert fs[j]==(D[L]-E)*fs[j-L]
                    count[0]+=1
                if shapes<4:
                    P=recur(*xs,0)
                    assert P[1]==Y-a-b-c+a*b*c%p
                    for j in range(2,n+1):
                        assert P[j]==R[j]-(a+b+c)*R[j-1]+((a*b+b*c+a*c)%p)*R[j-2]-(a*b*c%p)*R[j-3]
                        count[1]+=1
                if shapes==2 and L>1:
                    for t in set([1,L-1,(L+1)//2]):
                        b=pow(a,-1,p)*pow(q,1-t,p)%p
                        g=recur(a,b,0,0,q)
                        vals=[(u+pow(u,-1,p))%p for i in range(t) for u in [a*pow(q,i,p)%p]]
                        assert g[t]==prod(Y-j for j in vals)
                        v=prod(1-pow(q,i,p) for i in range(1,t))*(-1)**(t-1)%p
                        for i,w in enumerate(vals):
                            u=t-i-1
                            assert int(g[t-1](w))==(v*pow(a,i,p)*pow(b,u,p)*pow(q,comb(i,2)+comb(u,2),p))%p
                            count[2]+=1
    print('nonzero base, zero base, split complementary identity',count,flush=True)
def negative_roots(poly):
    """Descartes counts on rational intervals for a squarefree polynomial."""
    X = fmpz_poly([0, 1])
    todo = [fmpz_poly([int(c) for c in reversed(poly.all_coeffs())])(-X)]
    answer = 0
    while todo:
        h = todo.pop()
        signs = [c > 0 for c in h.coeffs() if c]
        variations = sum(a != b for a, b in zip(signs, signs[1:]))
        if variations < 2:
            answer += variations
            continue
        # Bijections 1+t and 1/(1+t) from t>0 onto the two open
        # intervals separated by 1. Count the separating point once.
        answer += int(h(1) == 0)
        todo.extend([h(1+X), fmpz_poly(h.coeffs()[::-1])(1+X)])
    return answer


def affine():
    y,t,Z=sp.symbols('Y t Z')
    last=sp.Integer(1);f=y-t
    for i in range(1,15):
        last,f=f,sp.expand((y-t-i)*f-i*t*last)
        n=i+1
        D=sp.Poly(sp.discriminant(f,y),t)
        assert D.degree()==comb(n,2)
        assert D.gcd(D.diff()).degree()==0
        assert negative_roots(D)==n//2
        if n<=9:
            assert D.count_roots(-sp.oo,0)==n//2
        lag=(-1)**n*f.subs({y:t+n,t:y},simultaneous=True)
        assert sp.discriminant(lag,y)==sp.expand(prod(j**j*(t+j)**(j-1) for j in range(2,n+1)))
        print('exact sign checks and Laguerre discriminant n=',n,flush=True)
    s,c,e=sp.symbols('s c e')
    for d in (2,4,6,8):
        b=d//2
        for F,B in [((y-s)**2-y,0),((y-s-2)**2-(s+2),-sp.Rational(1,4))]:
            fix=0 if B==0 else -sp.Rational(7,4)
            factors=[c**2*Z**d+a*c*Z**b-s+fix for a in [1,-1]]
            assert sp.expand(F.subs(y,B+c**2*Z**d)-prod(factors))==0
    print('exceptional quadratic identities passed',flush=True)
if __name__=='__main__':
    qchecks()
    affine()
