"""Exact symbolic transport and seed certificates for the Bateman successor theorem.
Python3.8+, standard library only. Polynomial coefficients are exact integers.
"""
from math import comb,factorial,isqrt
import json
if not __debug__:
    raise SystemExit('Run without -O; assertions are proof checks.')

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


# Integer polynomials in two independent formal variables.
def add(*polys):
    out={}
    for p in polys:
        for mon,c in p.items():out[mon]=out.get(mon,0)+c
    return {mon:c for mon,c in out.items() if c}
def scale(p,c):return {mon:a*c for mon,a in p.items() if a*c}
def mul(p,q):
    out={}
    for (i,j),a in p.items():
        for (k,l),b in q.items():out[(i+k,j+l)]=out.get((i+k,j+l),0)+a*b
    return {mon:c for mon,c in out.items() if c}
def power(p,k):
    out={(0,0):1}
    for _ in range(k):out=mul(out,p)
    return out

def symbolic_transport():
    one={(0,0):1};n={(1,0):1};j={(0,1):1}
    q=add(j,scale(one,-1))
    A=add(scale(power(n,2),5),scale(n,4),one,
          scale(mul(add(scale(n,6),scale(one,2)),q),-1),scale(power(q,2),2))
    lhs=add(scale(power(add(n,scale(j,-1),one),3),2),mul(j,A))
    rhs=mul(power(add(n,one),2),add(scale(n,2),scale(j,-1),scale(one,2)))
    assert add(lhs,scale(rhs,-1))=={}
    # Endpoint identity A_n(n)=(n+1)^2.
    Aend=add(scale(power(n,2),5),scale(n,4),one,
             scale(mul(add(scale(n,6),scale(one,2)),n),-1),scale(power(n,2),2))
    assert add(Aend,scale(power(add(n,one),2),-1))=={}
    m=n;k=j;C=add(scale(m,4),one);l=add(m,scale(k,-1))
    U=add(scale(power(m,2),20),scale(m,8),one,
          scale(mul(m,k),-24),scale(k,-4),scale(power(k,2),8))
    assert add(U,scale(power(l,2),-4),scale(power(add(C,scale(k,-2)),2),-1))=={}
    linear=add(scale(m,-24),scale(one,-4),scale(k,16),scale(l,8))
    assert add(linear,scale(add(C,scale(k,-2)),4))=={}
    return {'generic_coefficient_transport':'identically zero difference',
            'endpoint_transport':'identically zero difference',
            'square_transport_constant':'identically zero difference',
            'square_transport_linear':'identically zero difference'}

def monic_seed(n,p):
    f=[(-1)**j*comb(n,j)*comb(n+j,j)*pow(factorial(j),-1,p)%p for j in range(n+1)]
    inv=pow(f[-1],-1,p)
    return [x*inv%p for x in f]

def seeds():
    p=131;factors=[[74,57,1],[113,81,1],[94,106,1]]
    assert all(p%d for d in range(2,isqrt(p)+1))
    product=[1]
    for g in factors:rabin(g,p);product=poly_mul(product,g,p)
    assert product==monic_seed(6,p)
    assert len({tuple(g) for g in factors})==3
    discs=[(g[1]**2-4*g[0])%p for g in factors]
    assert discs==[71,83,118] and all(pow(a,65,p)==130 for a in discs)
    f=[32,18,36,41,18,19,19,11,1]
    assert f==monic_seed(8,43);rabin(f,43)
    return [dict(prime=131,offset=6,monic_factors=factors,
                 quadratic_discriminants=discs,seed_discriminant=seed_discriminant(6,131),
                 exponents='2t+1, every t>=0'),
            dict(prime=43,offset=8,monic_irreducible_factor=f,
                 seed_discriminant=seed_discriminant(8,43),exponents='4t+2, every t>=0')]

if __name__=='__main__':
    print(json.dumps(dict(symbolic_identities=symbolic_transport(),full_symmetric_towers=seeds()),indent=2))
