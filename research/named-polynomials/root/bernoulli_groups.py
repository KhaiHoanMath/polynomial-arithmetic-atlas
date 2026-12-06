"""Frobenius and factor certificates for Bernoulli/Norlund and Eulerian polynomials."""
from fractions import Fraction
from functools import cache
from math import factorial, comb, gcd, lcm, isqrt
from pathlib import Path
import csv, sys
from flint import fmpz_poly,nmod_poly
from check_taylor import prime_list
@cache
def bern(n):
    if n==0: return Fraction(1)
    return -sum(comb(n+1,k)*bern(k) for k in range(n))/(n+1)
@cache
def central(n):
    T=fmpz_poly([0,1])
    if n<2:return T**n
    return central(n-2)*(T*T-(n-1)**2)
@cache
def eul(n):
    if n==1:return fmpz_poly([1])
    X=fmpz_poly([0,1])
    return (1+(n-1)*X)*eul(n-1)+X*(1-X)*eul(n-1).derivative()
def folded_family(name,n):
    if name=='Bernoulli':
        v=[comb(n,j)*(2-2**(n-j))*bern(n-j) for j in range(n%2,n+1,2)]
    elif name=='Norlund':
        poly=central(n)
        v=[sum(Fraction(int(poly[k])*comb(k,j),k-j+1) for k in range(j,n+1,2)) for j in range(n%2,n+1,2)]
    elif name=='Eulerian':
        ts=fmpz_poly([-1,1]);us=fmpz_poly([1,1]);g=eul(n)
        A=sum((int(g[i])*ts**i*us**(n-1-i) for i in range(n)),fmpz_poly([]))
        v=[Fraction(int(A[j])) for j in range((n-1)%2,n,2)]
    else: raise ValueError(name)
    scale=lcm(*(x.denominator for x in v))
    a=[int(scale*x) for x in v]
    f=fmpz_poly([x//gcd(*a) for x in a])
    if n%2 and name=='Bernoulli':f,rem=divmod(f,fmpz_poly([-1,1]));assert rem==0
    return f
def prove(name,n,primes):
    f=folded_family(name,n);m=f.degree()
    if m<=0:return [name,n,m,'constant','','','','','']
    content,ff=f.factor()
    if len(ff)!=1 or ff[0][1]!=1:
        return [name,n,m,'reducible',str([(g.degree(),e) for g,e in ff]),'','','','']
    w=[0 if m<3 else None, 0 if m<3 else None,None,None]
    even_case=name=='Norlund' and n%2==1 and isqrt(n)**2==n
    # irreducibility of the folded polynomial is verified by exact factorization.
    for p in primes:
        a=nmod_poly([int(x)%p for x in f],p)
        if p==2 or a.degree()!=m or a[0]==0:continue
        factors=a.factor()[1]
        if any(e>1 for h,e in factors):continue
        sizes=[h.degree() for h,e in factors]
        if w[3] is None and sizes==[m]: w[3]=p
        if w[0] is None and m-1 in sizes:w[0]=p
        if w[1] is None and sizes.count(2)==1 and all(b%2 or b==2 for b in sizes): w[1]=p
        if w[2] is None:
            M=lcm(*sizes)
            weight=sum(b for (h,_),b in zip(factors,sizes) if (M//b)%2 and pow((-1)**b*int(h[0]),(p-1)//2,p)==p-1)
            if weight>0 and (weight<m or m==1) and (even_case or weight%2):w[2]=(p,weight)
        if None not in w:break
    return [name,n,m,('even' if even_case else 'full') if None not in w else 'incomplete',w[3],w[0],w[1],*(w[2] or ('',''))]
if __name__=='__main__':
    name,limit=sys.argv[1],int(sys.argv[2]);primes=prime_list(int(sys.argv[3]) if len(sys.argv)>3 else 3500)
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['family','index','folded_degree','result','prime_irreducible','prime_m_minus_one','prime_two_cycle','prime_odd_flip','weight'])
    for n in range(2 if name!='Eulerian' else 3,limit+1):
        out.writerow(prove(name,n,primes));sys.stdout.flush()
