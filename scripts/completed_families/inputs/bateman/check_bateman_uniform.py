"""Exact finite certificates for the uniform Bateman binary theorem.
Python3.8+, standard library only. Run without -O.
The infinite result is proved algebraically in the accompanying manuscript;
this checks its finite quartic base, small Galois groups, and seed discriminants.
"""
from math import factorial,comb,isqrt
from functools import lru_cache
import json,hashlib
if not __debug__:
    raise SystemExit('Exact proof assertions require Python without -O.')

def v2(a):
    return 10**9 if not a else (abs(a) & -abs(a)).bit_length()-1


@lru_cache(None)
def coefficient_bound(e,j):
    Q=1<<e
    h=(j+1)//2
    w=[min(v2(Q-s),e+1) for s in range(j)]
    return 2*sum(w[:h])+3*sum(w[h:])-j-h-v2(factorial(j))+2


def coefficients(n,degree,scale,precision):
    """Coefficients of 2^scale * 4 P_n(z)/P_n(0), modulo 2^precision."""
    modulus=1<<precision
    out=[]
    # Exact recurrence g_j/g_(j-1)=-(n-j+1)^3/[2j(2n-j+1)].
    unit=1
    valuation=2
    for j in range(degree):
        if j>n:
            out.append(0)
            continue
        if j:
            numerator=n-j+1
            denominator=2*n-j+1
            vn=v2(numerator);vd=v2(denominator);vj=v2(j)
            valuation+=3*vn-1-vd-vj
            unit=-unit*pow(numerator>>vn,3,modulus)*pow((j>>vj)*(denominator>>vd),-1,modulus)%modulus
        power=scale+valuation
        assert power>=0,(n,j,power)
        out.append((unit<<power)%modulus)
    return out


def divide(f,g,modulus):
    r=f[:]
    d=len(g)-1
    if len(r)<=d:return [],r+[0]*(d-len(r))
    q=[0]*(len(r)-d)
    for j in range(len(r)-1,d-1,-1):
        a=r[j]
        q[j-d]=a
        if a:
            for k in range(d):r[j-d+k]=(r[j-d+k]-a*g[k])%modulus
    return q,r[:d]


def expansion(f,phi,modulus,terms=3):
    ans=[]
    q=f
    for _ in range(terms):
        q,r=divide(q,phi,modulus)
        ans.append(r)
    return ans


def weight_numerator(f,L,scale):
    return min((L*(v2(a)-scale)+j for j,a in enumerate(f) if a),default=10**9)


def determinant_mod(matrix,p):
    a=[row[:] for row in matrix];value=1
    for i in range(len(a)):
        pivot=next((j for j in range(i,len(a)) if a[j][i]%p),None)
        if pivot is None:return 0
        if pivot!=i:a[i],a[pivot]=a[pivot],a[i];value=-value
        z=a[i][i]%p;value=value*z%p;inverse=pow(z,-1,p)
        for j in range(i+1,len(a)):
            multiplier=a[j][i]*inverse%p
            for k in range(i+1,len(a)):a[j][k]=(a[j][k]-multiplier*a[i][k])%p
    return value%p


def seed_discriminant(a,p):
    assert all(p%d for d in range(2,isqrt(p)+1))
    f=[(-1)**j*comb(a,j)*comb(a+j,j)*pow(factorial(j),-1,p)%p for j in range(a+1)]
    g=[j*f[j]%p for j in range(1,a+1)]
    f=f[::-1];g=g[::-1]
    matrix=[]
    for shift in range(a-1):matrix.append([0]*shift+f+[0]*(a-2-shift))
    for shift in range(a):matrix.append([0]*shift+g+[0]*(a-1-shift))
    resultant=determinant_mod(matrix,p)
    discriminant=(-1)**(a*(a-1)//2)*resultant*pow(f[0],-1,p)%p
    assert pow(discriminant,(p-1)//2,p)==p-1
    return dict(offset=a,prime=p,discriminant_mod_p=discriminant,
                euler_criterion=pow(discriminant,(p-1)//2,p))


def verify_quartic():
    e=2;Q=4;L=2;D=24;scale=4;precision=14
    bounds=[coefficient_bound(e,j) for j in range(D)]
    assert min(bounds)==-4
    assert min(L*b+j for j,b in enumerate(bounds))==4
    rows=[]
    for t in range(32):
        n=4+8*t
        phi=[10 if t%2==0 else 2,4,1]
        hs=expansion(coefficients(n,D,scale,precision),phi,1<<precision)
        assert [x%2048 for x in hs[0]]==[0,1024]
        assert [x%512 for x in hs[1]]==[256,256]
        assert [x%32 for x in hs[2]]==[16,0]
        ws=[weight_numerator(h,L,scale) for h in hs]
        assert ws==[13,8,0],(n,ws)
        rows.append([n,phi,ws])
    return dict(Q=Q,D=D,period=256,representatives=32,scale=scale,
                modulus_exponent=precision,weight_numerators=[13,8,0],
                weight_denominator=L,
                sha256=hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest())



def trim(f):
    f=f[:]
    while f and f[-1]==0:f.pop()
    return f

def poly_mul(f,g,p):
    a=[0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):a[i+j]=(a[i+j]+x*y)%p
    return trim(a)

def poly_mod(f,g,p):
    a=trim([x%p for x in f]);g=trim([x%p for x in g])
    inv=pow(g[-1],-1,p)
    while len(a)>=len(g):
        shift=len(a)-len(g);c=a[-1]*inv%p
        for j,b in enumerate(g):a[shift+j]=(a[shift+j]-c*b)%p
        a=trim(a)
    return a

def poly_gcd(f,g,p):
    while g:f,g=g,poly_mod(f,g,p)
    if not f:return []
    inv=pow(f[-1],-1,p)
    return [a*inv%p for a in f]

def poly_pow(f,k,g,p):
    a=[1]
    while k:
        if k&1:a=poly_mod(poly_mul(a,f,p),g,p)
        f=poly_mod(poly_mul(f,f,p),g,p);k//=2
    return a

def sub_x(f,p):
    f=f+[0]*max(0,2-len(f));f[1]=(f[1]-1)%p
    return trim(f)

def rabin(f,p):
    d=len(f)-1
    assert f[-1]==1
    if d==1:return
    divisors=[q for q in range(2,d+1) if d%q==0 and all(q%u for u in range(2,isqrt(q)+1))]
    assert not sub_x(poly_pow([0,1],p**d,f,p),p),(p,f,'Frobenius')
    for q in divisors:
        assert poly_gcd(sub_x(poly_pow([0,1],p**(d//q),f,p),p),f,p)==[1],(p,f,q)

def verify_small_groups():
    rows=[
      (3,11,[[4,1],[9,8,1]]),
      (4,11,[[6,1,6,3,1]]),
      (4,17,[[5,1],[16,10,4,1]]),
      (5,19,[[15,13,1],[6,1,3,1]]),
      (6,19,[[2,1],[1,4,1],[11,11,14,1]]),
      (7,89,[[76,61,1],[68,30,40,27,48,1]])]
    answer=[]
    for n,p,factors in rows:
        assert all(p%a for a in range(2,isqrt(p)+1))
        f=[(-1)**j*comb(n,j)*comb(n+j,j)*pow(factorial(j),-1,p)%p for j in range(n+1)]
        a=pow(f[-1],-1,p);f=[a*b%p for b in f]
        product=[1]
        for g in factors:
            rabin(g,p);product=poly_mul(product,g,p)
        assert product==f
        derivative=[j*f[j]%p for j in range(1,len(f))]
        assert poly_gcd(f,derivative,p)==[1]
        answer.append(dict(n=n,prime=p,monic_coefficients=f,
                           irreducible_factors=factors,degrees=[len(g)-1 for g in factors]))
    return answer

if __name__=='__main__':
    print(json.dumps(dict(quartic_base=verify_quartic(),
        small_groups=verify_small_groups(),
        full_symmetric_towers=[seed_discriminant(a,p) for a,p in
                              [(15,113),(31,97),(63,257),(127,257)]]),indent=2))
