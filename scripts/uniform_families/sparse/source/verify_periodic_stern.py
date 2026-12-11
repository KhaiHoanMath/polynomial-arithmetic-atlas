"""Exact diagnostics and small irreducibility certificates; standard library only."""
from fractions import Fraction
from math import gcd
import json
from pathlib import Path
from functools import lru_cache

def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def add(a,b):
    c=[0]*max(len(a),len(b))
    for i,v in enumerate(a):c[i]+=v
    for i,v in enumerate(b):c[i]+=v
    return trim(c)
def neg(a):return [-v for v in a]
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):c[i+j]+=u*v
    return trim(c)
def power(a,n):
    r=[1]
    while n:
        if n&1:r=mul(r,a)
        a=mul(a,a);n//=2
    return r
def scale(a,k):return [k*v for v in a]
def shift(a,k):return [0]*k+list(a)
def idiv(a,b):
    a=list(a);q=[0]*max(1,len(a)-len(b)+1)
    while len(a)>=len(b) and a!=[0]:
        assert a[-1]%b[-1]==0
        k=len(a)-len(b);v=a[-1]//b[-1];q[k]=v
        for j,c in enumerate(b):a[j+k]-=v*c
        a=trim(a)
    assert a==[0]
    return trim(q)
def divisors(n):return [d for d in range(1,n+1) if n%d==0]
@lru_cache(None)
def cyclo(n):
    f=[-1]+[0]*(n-1)+[1]
    for d in divisors(n)[:-1]:f=idiv(f,cyclo(d))
    return tuple(f)
@lru_cache(None)
def psi(n):
    f=cyclo(n);delta=(len(f)-1)//2
    D0,D1=[2],[0,1];out=[f[delta]]
    for k in range(1,delta+1):
        D=D1
        out=add(out,scale(D,f[delta+k]))
        D0,D1=D1,add(shift(D1,1),neg(D0))
    assert out[-1]==1
    return tuple(out)
def compose(f,g):
    r=[0]
    for c in reversed(f):r=add(mul(r,g),[c])
    return r
def clear_compose(f,num,den):
    n=len(f)-1;r=[0]
    for k,c in enumerate(f):r=add(r,scale(mul(power(num,k),power(den,n-k)),c))
    return r
def gamma(n):
    if n%2:
        f=list(psi(n));delta=len(f)-1
        g=scale(mul(f,[v*(-1)**k for k,v in enumerate(f)]),(-1)**delta)
        assert all(g[k]==0 for k in range(1,len(g),2))
        return compose(g[::2],[4,0,1])
    if n%8==0:
        f=list(psi(n));delta=len(f)-1
        assert delta%2==0 and all(f[k]==0 for k in range(1,len(f),2))
        return [v*((-1)**((delta-k)//2)) if k%2==0 else 0 for k,v in enumerate(f)]
    assert n%4==0 and n>=12
    m=n//4;f=list(psi(m));delta=len(f)-1
    g=scale(mul(f,[v*(-1)**k for k,v in enumerate(f)]),(-1)**delta)
    assert all(g[k]==0 for k in range(1,len(g),2))
    return scale(compose(g[::2],[0,0,-1]),(-1)**delta)
def product(fs):
    r=[1]
    for f in fs:r=mul(r,f)
    return r
def rem(a,b,p):
    a=trim([v%p for v in a]); b=trim([v%p for v in b])
    while len(a)>=len(b) and a!=[0]:
        k=len(a)-len(b); c=a[-1]*pow(b[-1],-1,p)%p
        for i,v in enumerate(b):a[i+k]=(a[i+k]-c*v)%p
        a=trim(a)
    return a
def pmul(a,b,f,p):return rem(mul(a,b),f,p)
def ppow(a,n,f,p):
    r=[1]
    while n:
        if n&1:r=pmul(r,a,f,p)
        a=pmul(a,a,f,p);n//=2
    return r
def pgcd(a,b,p):
    while b!=[0]:a,b=b,rem(a,b,p)
    return [v*pow(a[-1],-1,p)%p for v in a] if a!=[0] else a
def prime_divisors(n):
    out=[];p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:out.append(n)
    return out
def rabin(f,p):
    n=len(f)-1;x=[0,1]
    final=rem(add(ppow(x,p**n,f,p),neg(x)),f,p)
    assert final==[0]
    rows=[]
    for ell in prime_divisors(n):
        r=rem(add(ppow(x,p**(n//ell),f,p),neg(x)),f,p)
        g=pgcd(f,r,p)
        assert len(g)==1 and g[0]%p==1
        rows.append({'degree_prime_divisor':ell,'frobenius_remainder':r,'gcd':g})
    return {'prime':p,'degree':n,'coefficients_ascending':f,'final_remainder':final,'proper_divisor_checks':rows}

def stern(n):
    a,b=[0],[1]
    for bit in bin(n)[2:]:
        if bit=='0':a,b=shift(a,1),add(a,b)
        else:a,b=add(a,b),shift(b,1)
    return a
def lucas(k,T,B):
    a,b=[0],[1]
    for _ in range(k):a,b=b,add(mul(T,b),neg(mul(B,a)))
    return a
def matrix_mul(A,B):
    return [[add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j])) for j in range(2)]for i in range(2)]
M0=[[[0,1],[0]],[[1],[1]]]
M1=[[[1],[1]],[[0],[0,1]]]
I=[[[1],[0]],[[0],[1]]]
def word_matrix(r,b):
    M=I
    for bit in f'{b:0{r}b}':M=matrix_mul(M1 if bit=='1' else M0,M)
    return M

def main():
    A=[1,2,1]
    B3=add(power(A,2),neg([0,0,0,1]))
    B5=add(add(power(A,4),scale(shift(power(A,2),3),-3)),[0]*6+[1])
    B7=add(add(add(power(A,6),scale(shift(power(A,4),3),-5)),scale(shift(power(A,2),6),6)),[0]*9+[-1])
    certs={3:rabin(B3,2),5:rabin(B5,17),7:rabin(B7,2)}
    transfer=[]
    for r in range(1,5):
        for b in range(1,2**r):
            M=word_matrix(r,b);T=add(M[0][0],M[1][1]);B=[0]*r+[1]
            assert add(mul(M[0][0],M[1][1]),neg(mul(M[0][1],M[1][0])))==B
            assert M[0][1]==stern(b)
            for k in range(1,13):
                N=(2**(r*k)-1)//(2**r-1)
                assert stern(b*N)==mul(stern(b),lucas(k,T,B)),(r,b,k)
            transfer.append({'period':r,'digit':b,'trace':T,'initial':stern(b)})
    identity_checks=0
    for k in range(1,25):
        # All octal blocks, with the complete exceptional d=2 factor.
        octal=product([clear_compose(psi(d),[1,4,6,2,1],[0,0,0,1]) for d in divisors(k) if d>=3])
        if k%2==0:octal=mul(octal,[1,2,1])
        assert octal==lucas(k,[1,2,1],[0,0,0,1]);identity_checks+=1
        # The new cubic class of all hexadecimal word repetitions.
        cubic=product([clear_compose(psi(d),[1,2,1,1],[0,0,1]) for d in divisors(2*k) if d>2])
        assert cubic==lucas(k,[1,2,1,1],[0,0,0,0,1]);identity_checks+=1
        # The sine-orbit hexadecimal class.
        ds=[d for d in divisors(k) if d>1 and d%2]+[d for d in divisors(4*k) if d%4==0 and d>=8]
        sine=product([clear_compose(gamma(d),[1,1],[0,1]) for d in ds])
        assert sine==lucas(k,[1,2,3],[0,0,0,0,1]);identity_checks+=1
        # The alternating hexadecimal class.
        alternate=product([clear_compose(psi(d),[1,2],[0,1]) for d in divisors(4*k) if d>2 and d!=4])
        assert alternate==lucas(k,[1,4,2],[0,0,0,0,1]);identity_checks+=1
        # The base-four class.
        quaternary=product([clear_compose(psi(d),[1,2],[0,1]) for d in divisors(2*k) if d>2])
        assert quaternary==lucas(k,[1,2],[0,0,1]);identity_checks+=1
    for d in range(3,49):
        P=list(psi(d))
        C=lambda e:clear_compose(psi(e),[1,0,2,0,1],[0,0,0,1])
        B=clear_compose(P,[1,4,6,2,1],[0,0,0,1])
        rhs=C(2*d) if d%2==0 else mul(C(d),C(2*d))
        assert compose(B,[0,0,1])==rhs;identity_checks+=1
    out={'status':'PASS','small_irreducibility_certificates':certs,'transfer_matrices':transfer,'transfer_identity_checks':12*len(transfer),'factorization_identity_checks':identity_checks}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':'PASS','small_irreducibility_certificates':len(certs),'transfer_identity_checks':out['transfer_identity_checks'],'factorization_identity_checks':identity_checks},indent=2))
if __name__=='__main__':main()
