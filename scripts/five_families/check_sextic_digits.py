"""Independent check of the last p-adic step in the sextic argument.

Only the standard library is needed. Work in the quotient modulo 47^2
and the displayed quintic. Compute [N] by projective doubling and mixed
addition, then use the local parameter -XZ/Y. Check the group order by
Hasse's bound, the tangent ranks, every rational residue, and back-substitution.
This calculation assumes the global point and rank bounds in Section 2.
"""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("Run without -O")

p = 47
q = p**5
M = p**2
L = 57337001
N = 4 * L
assert all(L % d for d in range(2, isqrt(L)+1))
assert (N-q-1)**2 <= 4*q and L**2 > 16*q


class R(tuple):
    """Power basis 1,z,...,z^4 with z^5 = 5z^3 - 10z + 4."""

    def __new__(cls, t):
        if isinstance(t, (int, F)):
            t = (t.numerator * pow(t.denominator, -1, M), 0, 0, 0, 0)
        return super().__new__(cls, (v % M for v in t))

    def __neg__(self):
        return R(-u for u in self)

    def __add__(self, t):
        return R(u+v for u,v in zip(self,R(t)))

    __radd__ = __add__

    def __sub__(self, t):
        return self + (-R(t))

    def __rsub__(self, t):
        return (-self) + t

    def __mul__(self, t):
        if isinstance(t,int):
            return R(x*t for x in self)
        out = [0]*9
        for i,u in enumerate(self):
            for j,v in enumerate(R(t)):
                out[i+j] += u*v
        for j in range(8,4,-1):
            out[j-5] += 4*out[j]
            out[j-4] -= 10*out[j]
            out[j-2] += 5*out[j]
        return R(out[:5])

    __rmul__ = __mul__

    def __pow__(self,e):
        assert e >= 0
        t,v = R(1), self
        while e:
            if e % 2:
                t *= v
            e //= 2
            if e:
                v *= v
        return t

    def unit(self):
        return any(x % p for x in self)

    def __truediv__(self, t):
        t = R(t)
        u = t**(p*(q-1)-1)
        assert t*u == R(1)
        return self*u

    def sqrt(self):
        assert self.unit()
        t = self**((p*(q-1)+2)//4)
        assert t*t == self
        return t

    def digit(self):
        assert not self.unit()
        return [v//p for v in self]


z = R((0,1,0,0,0))
# Over F_p the quintic divides T^(p^5)-T and has no linear factor.
assert not (z**q-z).unit()
assert all((t**5-5*t**3+10*t-4) % p for t in range(p))
alpha = (27*z**4 + 18*z**3 - 123*z**2 - 82*z + 242)/40
lam = (z**4 - 6*z**3 + z**2 + 54*z - 104)/40
mu = (z**4 + 2*z**3 - 15*z**2 - 2*z + 24)/20
gens = [(-3*z**4+17*z**2+4*z-34)/2, z-1, (z**4-5*z**2+8)/2,
        z**4+z**3-4*z**2-4*z+5, -z**3+2*z**2+z-3, z**3-z**2-2*z+1, R(-1)]


def D(k):
    v = R(1)
    for i,t in enumerate(gens):
        if k & (64 >> i):
            v *= t
    return v


def g(s):
    return -20*s**5 + 125*s**4 - 160*s**3 + 40*s**2 + 16


assert g(alpha) == R(0)


class Curve:
    def __init__(self,c):
        self.c = c
        self.a = c*(2*alpha+lam)
        self.b = c*c*(alpha**2+lam*alpha+mu)
        assert self.b.unit() and (self.a**2-4*self.b).unit()
        self.hasse = False

    def check(self,X,Y,Z):
        assert (X.unit() or Y.unit() or Z.unit())
        assert Y**2 == X*(X**2+self.a*X*Z**2+self.b*Z**4)

    def double(self,X,Y,Z):
        m = 3*X**2+2*self.a*X*Z**2+self.b*Z**4
        Z3 = 2*Y*Z
        U = 4*X*Y**2
        X3 = m**2 - self.a*Z3**2 - 2*U
        Y3 = m*(U-X3)-8*Y**4
        return X3,Y3,Z3

    def mixed(self,X,Y,Z,x,y):
        if not Z.unit():
            # Translate (x,y) by the tangent at infinity, modulo p^2.
            t = -X*Z/Y
            return x+2*y*t,y+(3*x*x+2*self.a*x+self.b)*t,R(1)
        U = x*Z**2
        H = U-X
        J = y*Z**3-Y
        assert H.unit() or J.unit()
        Z3 = Z*H
        X3 = J**2 - (U+X)*H**2 - self.a*Z3**2
        Y3 = J*(X*H**2-X3) - Y*H**3
        return X3,Y3,Z3

    def point_digit(self,x):
        y = (x*(x**2+self.a*x+self.b)).sqrt()
        P = x,y,R(1)
        Q = P
        for bit in bin(N)[3:]:
            Q = self.double(*Q)
            if bit == '1':
                Q = self.mixed(*Q,x,y)
            self.check(*Q)
        X,Y,Z = Q
        assert not Z.unit()
        if self.double(*self.double(*P))[2].unit():
            self.hasse = True
        return (-X*Z/Y).digit(), self.c / (2*y)


def rank(vectors):
    rows = [[u % p for u in row] for row in vectors]
    r = 0
    for j in range(5):
        i = next((i for i in range(r,len(rows)) if rows[i][j]),None)
        if i is None:
            continue
        rows[r],rows[i] = rows[i],rows[r]
        inv = pow(rows[r][j],-1,p)
        for i in range(r+1,len(rows)):
            b = rows[i][j]*inv
            rows[i] = [(x-b*y) % p for x,y in zip(rows[i],rows[r])]
        r += 1
    return r


EXTRA = {101:(295*z**4+90*z**3-2535*z**2+3110*z-470)/2,
         103:(391*z**4-646*z**3+793*z**2-3002*z+3338)/32}
ROWS = [(0,0,2,[-1,1]), (5,7,2,[2,F(-14,9)]), (7,2,3,[0,4,F(4,5)]),
        (101,52,2,[-2]), (103,49,3,[F(6,5),F(-2,9)])]


def verify(k,j,r,fibre):
    E = Curve(-20*D(j))
    abscissas = [E.c*(R(s)-alpha) for s in fibre]
    if k in EXTRA:
        abscissas.append(EXTRA[k])
    V = [E.point_digit(t)[0] for t in abscissas]
    assert rank(V) == r
    assert rank(V+[R(1)/D(j).sqrt()]) == r+1
    survivors = []
    for a in range(p):
        assert g(a) % p
        if pow(g(a),(p-1)//2,p) != 1:
            continue
        digit, direction = E.point_digit(E.c*(a-alpha))
        if rank(V+[direction,digit]) == rank(V+[direction]):
            assert rank(V+[direction]) == r+1
            survivors.append(a)
    assert survivors == sorted(R(s)[0] % p for s in fibre)
    # [N] kills all these reductions and [4] does not kill one.
    # Thus L divides the order, and N is its unique possible multiple.
    assert E.hasse
    print("class",k,"rank",r,"residues",survivors)


def back_substitution():
    values = set()
    for _,_,_,fibre in ROWS:
        for s in map(F,fibre):
            t = g(s)
            b = F(isqrt(t.numerator),isqrt(t.denominator))
            assert b > 0 and b*b == t
            if not s:
                continue
            for sign in (1,-1):
                u = (4+5*s*s+sign*b)/(10*s*s)
                if u in (-1,0,1):
                    continue
                A = 16*(u/s-1)**2
                B = A-15*(u+1)*(u-1)**2
                if A and B:
                    values.add(A/B)
    squares = {x for x in values if x > 0 and
               isqrt(x.numerator)**2 == x.numerator and
               isqrt(x.denominator)**2 == x.denominator}
    assert len(values)==11 and squares=={4,9,25,49}
    assert {x for x in values if x>=25} == {25,49}
    print("finite nonzero m values",len(values),"rational squares",sorted(map(int,squares)))


if __name__ == "__main__":
    for row in ROWS:
        verify(*row)
    back_substitution()
    print("PASS. Order, leading digits, all residue disks and reconstruction.")
