"""Generate or replay finite-field certificates for the named families in the proof notes.

Requires python-flint 0.9.0 or compatible. A certificate is a list of good primes from
which all conclusions are recomputed. Run from this directory with Python assertions enabled.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import count
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path
import csv
import sys
from flint import fmpz_poly, nmod_poly

X = fmpz_poly([0, 1])
ONE = fmpz_poly([1])
FAMILIES = ("LommelHalf", "LommelThreeHalves", "LommelOne", "BorosMoll",
            "Bateman", "BatemanZ", "TypeB", "Secant", "Sylvester", "CesaroOne")

def primes(bound):
    sieve = bytearray([1]) * (bound + 1)
    sieve[:2] = [0, 0]
    for p in range(2, isqrt(bound)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes(len(range(p*p, bound+1, p)))
    return [i for i in range(3, bound+1) if sieve[i]]

def primitive(coeffs):
    den = lcm(*(x.denominator for x in coeffs))
    nums = [int(den*x) for x in coeffs]
    common = gcd(*nums)
    return fmpz_poly([v//common for v in nums])

@lru_cache(None)
def polynomial(family, n):
    if family.startswith("Lommel"):
        a = {"LommelHalf": Fraction(1,2), "LommelThreeHalves": Fraction(3,2), "LommelOne": Fraction(1)}[family]
        # Reciprocal signed variable. Products (a+j)_{n-2j} give the same field.
        return primitive([(-1)**j*comb(n-j,j)*prod((a+t for t in range(j,n-j)), start=Fraction(1)) for j in range(n//2+1)])
    if family=="BorosMoll":
        # Translate a to X-1 and omit the nonzero rational prefactor.
        return primitive([Fraction(2**k*comb(2*n-2*k,n-k)*comb(n+k,k)) for k in range(n+1)])
    if family=="BatemanZ":
        return primitive([Fraction((-1)**j*comb(n,j)*comb(n+j,j),factorial(j)) for j in range(n+1)])
    if family=="Bateman":
        # Clear the common denominator of the defining terminating hypergeometric series.
        h=ONE
        a=factorial(n)*2**n
        result=a*ONE
        for j in range(1,n+1):
            h=h*(X+2*j-1)
            b=(-1)**j*comb(n,j)*comb(n+j,j)*(a//(2**j*factorial(j)))
            result+=b*h
        assert all(not result[j] for j in range(1-n%2,n+1,2))
        return primitive([Fraction(int(result[j])) for j in range(n%2,n+1,2)])
    if family in ("TypeB","Secant"):
        # Secant derivative recurrence; the type-B transform differs by the imaginary twist.
        if n==0:return ONE
        parent=polynomial("secant_full",n)
        sign=-1 if family=="TypeB" else 1
        return primitive([Fraction(sign**j*int(parent[2*j+n%2])) for j in range(n//2+1)])
    if family=="secant_full":
        if n==0:return ONE
        parent=polynomial(family,n-1)
        return X*parent+(1+X*X)*parent.derivative()
    if family=="Sylvester":
        # n! phi_n(X); take out its simple zero at X=0.
        if n==0:return ONE
        result=fmpz_poly([])
        rising=ONE
        for j in range(n+1):
            result+=comb(n,j)*rising*X**(n-j)
            rising*=X+j
        assert result[0]==0 and result[1]==factorial(n-1) if n>1 else result[1]==2
        return primitive([Fraction(int(result[j])) for j in range(1,n+1)])
    if family=="CesaroOne":
        return fmpz_poly(list(range(n+1,0,-1)))
    raise ValueError(family)

def is_signed(family):
    return family.startswith("Lommel") or family in ("Bateman","TypeB","Secant")

def sq(x):
    return x>=0 and isqrt(x)**2==x

def square_fraction(v):
    return sq(v.numerator) and sq(v.denominator)

def inspect(f,p,signed):
    h=nmod_poly([int(v)%p for v in f],p)
    m=f.degree()
    if h.degree()!=m or h[0]==0:return {}
    fs=h.factor()[1]
    if any(e!=1 for _,e in fs):return {}
    degrees=[v.degree() for v,e in fs]
    tags={}
    if m in degrees:tags['transitive']=p
    if m>=3 and m-1 in degrees:tags['two_transitive']=p
    for d in degrees:
        if 2*d>m and d<m and d in PRIMESET:tags['primitive']=p
        if d in PRIMESET or d==2:
            if sum(j%d==0 for j in degrees)==1:
                if d==2:tags['transposition']=p
                if d<=m-3:tags['jordan']=p
    if signed:
        power=lcm(*degrees)
        weight=sum(v.degree() for v,e in fs if (power//v.degree())%2 and pow(int(v[0])*(-1)**v.degree(),(p-1)//2,p)==p-1)
        if 0<weight<m:tags['proper_flip']=p
        if weight%2:tags['odd_flip']=p
    return tags

PRIMES=primes(15000)
PRIMESET=set(PRIMES)

class Case:
    def __init__(self,family,n):
        self.family=family
        self.n=n
        self.f=polynomial(family,n)
        self.m=self.f.degree()
        self.signed=is_signed(family)
        self.tags={}
        self.disc=None
        self.norm=Fraction((-1)**self.m*int(self.f[0]),int(self.f[self.m]))
        self.factor=None
    def status(self):
        m=self.m
        if m==0:return 'unit'
        if m==1:
            if not self.signed:return 'S'
            return 'split' if square_fraction(self.norm) else 'W'
        t=self.tags
        if not t.get('transitive') and self.factor!='irreducible':return None
        if m==2: base='S'
        else:
            prim=bool(t.get('two_transitive') or t.get('primitive') or m in PRIMESET)
            if not prim:return None
            if t.get('transposition'):base='S'
            elif t.get('jordan'):
                if self.disc is None:self.disc=int(self.f.discriminant())
                base='A' if sq(self.disc) else 'S'
            else:return None
        if not self.signed:return base
        if not t.get('proper_flip'):return None
        if t.get('odd_flip'):return 'W' if base=='S' else 'WA'
        if self.disc is None:self.disc=int(self.f.discriminant())
        if square_fraction(self.norm):return 'even' if base=='S' else 'evenA'
        if base=='S' and square_fraction(self.norm*self.disc):return 'coupled'
        return 'W' if base=='S' else 'WA'
    def exact_sextic(self):
        if self.signed or self.m!=6:
            return None
        import sympy as sp
        from sympy.combinatorics.galois import S6TransitiveSubgroups
        z=sp.symbols("z")
        h=sp.Poly(sum(int(v)*z**j for j,v in enumerate(self.f)),z)
        if not h.is_irreducible:
            return None
        name,_=sp.polys.numberfields.galois_group(h,by_name=True)
        return "PGL2(5)" if name==S6TransitiveSubgroups.PGL2F5 else None
    def add(self,p):
        for k,v in inspect(self.f,p,self.signed).items():self.tags.setdefault(k,v)
    def factorize(self):
        factors=self.f.factor()[1]
        if len(factors)==1 and factors[0][1]==1:self.factor='irreducible'
        else:self.factor='x'.join(str(f.degree())+'^'+str(e) for f,e in factors)
    def generate(self,bound=3500):
        for i,p in enumerate(PRIMES):
            if p>bound:break
            self.add(p)
            if self.status():break
            if i==120 and 'transitive' not in self.tags:
                self.factorize()
                if self.factor!='irreducible':break
        return (self.family,self.n,self.m,self.status() or self.exact_sextic() or 'unclassified',
                self.factor or '',','.join(map(str,sorted(set(self.tags.values())))))
    def verify(self,row):
        family,n,m,status,fac,ps=row
        assert int(m)==self.m
        if fac:self.factorize();assert self.factor==fac
        for s in ps.split(','):
            if s:
                p=int(s);assert p in PRIMESET;self.add(p)
        actual=self.status() or self.exact_sextic() or 'unclassified'
        assert actual==status,(row,self.tags,actual)

if __name__=='__main__':
    if sys.argv[1]=='make':
        family=sys.argv[2];assert family in FAMILIES
        limit=int(sys.argv[3]);bound=int(sys.argv[4]) if len(sys.argv)>4 else 3500
        out=csv.writer(sys.stdout,lineterminator='\n');out.writerow(['family','index','degree','group','factor','primes'])
        for n in range(1,limit+1):out.writerow(Case(family,n).generate(bound));sys.stdout.flush()
    elif sys.argv[1]=='verify':
        for path in sys.argv[2:]:
            with open(path) as f:
                rows=list(csv.reader(f))[1:]
            for row in rows:Case(row[0],int(row[1])).verify(row)
            print(path,len(rows),'replayed')
    else:raise SystemExit('run make FAMILY LIMIT or verify FILE...')
