"""Integer dyadic intervals for a second verification of the Borisov cover.

No third-party imports. Interval(l,h,e) represents [l,h]*2**e; all endpoints
are Python integers, with outward rounding on overflow of the mantissa.
The mathematical operations do not depend on the host floating point library.
"""
import math
from functools import lru_cache

P = 128                      # outward rounding target; exact carry 2**P allowed
Q = 192                      # fixed-point precision for Taylor series
F = 1 << Q


class Precision:
    """A compatibility slot only. The fixed mantissa is given by P above."""
    prec = P
ctx = Precision()


def pack(l, h, e):
    """Outward round an exact or enclosing pair of integer endpoints."""
    s = max(l.bit_length(), h.bit_length())-P
    if s>0:
        l >>= s
        h = -((-h)>>s)
        e += s
    assert l<=h
    out = object.__new__(Interval)
    out.lo, out.hi, out.e = l, h, e
    return out


def shift(n,s):
    """Integer floor of n * 2**s."""
    return n<<s if s>=0 else n>>(-s)


def cmp(a,e,b,f):
    """Sign of a*2**e-b*2**f."""
    return (a<<(e-f))-b if e>=f else a-(b<<(f-e))


class Interval:
    __slots__ = ('lo','hi','e')

    def __new__(cls, z):
        if isinstance(z,Interval):
            return z
        if isinstance(z,int):
            return pack(z,z,0)
        if isinstance(z,float):
            k,d=z.as_integer_ratio()
            assert d>0 and d&(d-1)==0
            return pack(k,k,1-d.bit_length())
        raise TypeError(type(z))

    def lower(self):
        return pack(self.lo,self.lo,self.e)

    def upper(self):
        return pack(self.hi,self.hi,self.e)

    def min(self,o):
        a,b=align(self,Interval(o))
        return pack(min(a[0],b[0]),min(a[1],b[1]),min(self.e,Interval(o).e))

    def max(self,o):
        a,b=align(self,Interval(o))
        return pack(max(a[0],b[0]),max(a[1],b[1]),min(self.e,Interval(o).e))

    def __lt__(self,o):
        if isinstance(o,int):
            return cmp(self.hi,self.e,o,0)<0
        o=Interval(o)
        return cmp(self.hi,self.e,o.lo,o.e)<0

    def __le__(self,o):
        if isinstance(o,int):
            return cmp(self.hi,self.e,o,0)<=0
        o=Interval(o)
        return cmp(self.hi,self.e,o.lo,o.e)<=0

    def __gt__(self,o):
        if isinstance(o,int):
            return cmp(self.lo,self.e,o,0)>0
        o=Interval(o)
        return cmp(self.lo,self.e,o.hi,o.e)>0

    def __ge__(self,o):
        if isinstance(o,int):
            return cmp(self.lo,self.e,o,0)>=0
        o=Interval(o)
        return cmp(self.lo,self.e,o.hi,o.e)>=0

    def __neg__(self):
        return pack(-self.hi,-self.lo,self.e)

    def __add__(self,o):
        o=Interval(o)
        if self.e>=o.e:
            s=self.e-o.e
            return pack((self.lo<<s)+o.lo,(self.hi<<s)+o.hi,o.e)
        s=o.e-self.e
        return pack(self.lo+(o.lo<<s),self.hi+(o.hi<<s),self.e)

    __radd__=__add__

    def __sub__(self,o):
        o=Interval(o)
        if self.e>=o.e:
            s=self.e-o.e
            return pack((self.lo<<s)-o.hi,(self.hi<<s)-o.lo,o.e)
        s=o.e-self.e
        return pack(self.lo-(o.hi<<s),self.hi-(o.lo<<s),self.e)

    def __rsub__(self,o):
        return Interval(o)-self

    def __mul__(self,o):
        if isinstance(o,int):
            if o>=0:
                return pack(self.lo*o,self.hi*o,self.e)
            return pack(self.hi*o,self.lo*o,self.e)
        o=Interval(o)
        if self.lo>=0 and o.lo>=0:
            return pack(self.lo*o.lo,self.hi*o.hi,self.e+o.e)
        products=(self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi)
        return pack(min(products),max(products),self.e+o.e)

    __rmul__=__mul__

    def __truediv__(self,o):
        if isinstance(o,int):
            assert o>0
            s=P+o.bit_length()
            return pack((self.lo<<s)//o,-((-self.hi<<s)//o),self.e-s)
        o=Interval(o)
        assert o.lo>0, (self,o)
        s=P+o.hi.bit_length()
        dl=o.hi if self.lo>=0 else o.lo
        dh=o.lo if self.hi>=0 else o.hi
        return pack((self.lo<<s)//dl,-((-self.hi<<s)//dh),self.e-o.e-s)

    def __rtruediv__(self,o):
        return Interval(o)/self

    def __pow__(self,n):
        assert isinstance(n,int)
        if n<0:
            return Interval(1)/(self**(-n))
        if n==0:
            return Interval(1)
        a=self.lo**n
        b=self.hi**n
        l = 0 if n%2==0 and self.lo<=0<=self.hi else min(a,b)
        return pack(l,max(a,b),self.e*n)

    def __float__(self):
        # Used by the imported partitioner to select auxiliary values only.
        try:
            return math.ldexp(float(self.lo+self.hi),self.e-1)
        except OverflowError:
            return math.copysign(1e300,self.lo+self.hi)

    def ceil(self):
        return pack(-shift(-self.lo,self.e),-shift(-self.hi,self.e),0)

    def floor(self):
        return pack(shift(self.lo,self.e),shift(self.hi,self.e),0)

    def unique_fmpz(self):
        assert self.e>=0 and self.lo==self.hi
        return self.lo<<self.e

    def log(self):
        assert self.lo>0
        return pack(log_point(self.lo,self.e)[0],log_point(self.hi,self.e)[1],-Q)

    def exp(self):
        return hull(exp_point(self.lo,self.e),exp_point(self.hi,self.e))

    def expm1(self):
        return hull(expm1_point(self.lo,self.e),expm1_point(self.hi,self.e))

    def sinh(self):
        return (self.expm1()-(-self).expm1())/2

    def __repr__(self):
        return f'[{self.lo},{self.hi}]*2^{self.e}'


def align(a,b):
    e=min(a.e,b.e)
    i,j=a.e-e,b.e-e
    return ((a.lo<<i,a.hi<<i),(b.lo<<j,b.hi<<j))


def hull(a,b):
    e=min(a.e,b.e)
    return pack(a.lo<<(a.e-e),b.hi<<(b.e-e),e)


# 2*atanh(t) = 2*sum_{j>=0}t^(2j+1)/(2j+1) for 0<=t<=1/3.
# Omitting terms from j=61 on gives error <= 2*(1/3)^123/(123*(1-1/9)).
assert 18*F < 8*123*3**123


def log_series(n,d):
    assert 0<=3*n<=d
    if not n:return 0,0
    l=(n<<Q)//d
    h=-((-n<<Q)//d)
    a=l*l>>Q
    b=-((-h*h)>>Q)
    lo=hi=0
    for i in range(1,123,2):
        lo+=l//i
        hi-=(-h)//i
        l=l*a>>Q
        h=-((-h*b)>>Q)
    return 2*lo,2*hi+1


LOG2=log_series(1,3)


@lru_cache(maxsize=75000)
def log_point(n,e):
    # Write n*2^e = y*2^k with 1<=y<2.
    b=n.bit_length()-1
    k=e+b
    q=1<<b
    lo,hi=log_series(n-q,n+q)
    return (lo+k*LOG2[k<0],hi+k*LOG2[k>=0])


# exp(z) on [0,1/16]: after term 30, tail <= (1/16)^31 / 31! * 16/15.
assert 16*F < 15*16**31*math.factorial(31)


@lru_cache(maxsize=75000)
def exp_point(n,e):
    if n==0:return Interval(1)
    if n<0:return Interval(1)/exp_point(-n,e)
    if cmp(n,e,1,-60)<0:
        # x<=1/2 gives 1 <= exp(x) <= 1/(1-x) <= 1+2x.
        return Interval(1)+pack(0,2*n,e)
    s=max(0,n.bit_length()+e+4)
    # z=n*2^(e-s) lies in (0,1/16]; use enclosing dyadic values.
    z0=shift(n,Q+e-s)
    z1=-shift(-n,Q+e-s)
    assert 0<=z0<=z1<=F//16
    lo=hi=l=h=F
    for i in range(1,31):
        l=(l*z0)//(i<<Q)
        h=-((-h*z1)//(i<<Q))
        lo+=l
        hi+=h
    hi+=1
    for _ in range(s):
        lo=lo*lo>>Q
        hi=-((-hi*hi)>>Q)
    return pack(lo,hi,-Q)


@lru_cache(maxsize=75000)
def expm1_point(n,e):
    if cmp(abs(n),e,1,-60)<0:
        # For |x|<1/2, 0 <= exp(x)-1-x <= x^2.
        return pack(n,n,e)+pack(0,n*n,2*e)
    return exp_point(n,e)-1
