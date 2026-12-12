"""Exact finite checks for the degree-six argument in the Hahn paper.

Python 3.10+, standard library only. No polynomial packages are used.
Dense polynomials in this script are in ascending order.
"""
from math import comb

if not __debug__:
    raise SystemExit("Run with assertions enabled")


class Poly:
    """Sparse polynomial in q and w over the integers."""
    def __init__(self, data):
        if isinstance(data, int):
            data = {(0, 0): data}
        self.v = {a: b for a, b in data.items() if b}

    @staticmethod
    def wrap(z):
        return z if isinstance(z, Poly) else Poly(z)

    def __add__(self, other):
        r = self.v.copy()
        for k, b in self.wrap(other).v.items():
            r[k] = r.get(k, 0) + b
        return Poly(r)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -b for k, b in self.v.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        other = self.wrap(other)
        r = {}
        for (i, j), a in self.v.items():
            for (k, l), b in other.v.items():
                ij = (i+k, j+l)
                r[ij] = r.get(ij, 0) + a*b
        return Poly(r)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n >= 0
        if n == 0:
            return Poly(1)
        if n == 1:
            return self
        h = self**(n//2)
        return h*h*(self if n % 2 else 1)

    def coeffs(self):
        """Coefficients of ascending w-powers as polynomials in q."""
        result = [{} for _ in range(1 + max(j for i, j in self.v))]
        for (i, j), a in self.v.items():
            result[j][i, 0] = a
        return [Poly(el) for el in result]

    def dense(self):
        assert all(j == 0 for i, j in self.v)
        return [self.v.get((i, 0), 0) for i in range(1 + max(i for i, j in self.v))]

    def __floordiv__(self, other):
        if isinstance(other, int):
            assert all(not a % other for a in self.v.values())
            return Poly({k: a//other for k, a in self.v.items()})
        x, y = self.dense(), other.dense()
        quot = [0] * (len(x) - len(y) + 1)
        for k in range(len(x)-len(y), -1, -1):
            assert not x[k+len(y)-1] % y[-1]
            quot[k] = x[k+len(y)-1] // y[-1]
            for j, b in enumerate(y):
                x[k+j] -= b*quot[k]
        assert not any(x)
        return Poly({(i, 0): a for i, a in enumerate(quot)})

    def jet(self, u, v, p):
        """Value, q-derivative and w-derivative modulo p."""
        a = b = c = 0
        for (i, j), t in self.v.items():
            a += t*u**i*v**j
            if i:
                b += i*t*u**(i-1)*v**j
            if j:
                c += j*t*u**i*v**(j-1)
        return a % p, b % p, c % p


q = Poly({(1, 0): 1})
w = Poly({(0, 1): 1})


def mul(f, g):
    s = [0]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            s[i+j] += x*y
    return s


def add(f, g):
    h = f + [0]*max(0, len(g)-len(f))
    for i, b in enumerate(g):
        h[i] += b
    return h


def quartic(f):
    e, d, c, b, a = f
    I = 12*a*e-3*b*d+c*c
    J = 72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3
    return (4*I**3-J*J)//27


def resultant(R, D):
    """Quadratic R. Replace a^(m-1) D by u w + v modulo R."""
    c, b, a = R.coeffs()
    f = D.coeffs()
    m = len(f)-1
    assert m == 18
    for j in range(m, 1, -1):
        lead = f.pop()
        f = [a*t for t in f]
        f[j-1] -= b*lead
        f[j-2] -= c*lead
    v, u = f
    return (a*v*v-b*u*v+c*u*u)//(a**(m-1))


def trim(f):
    while f and f[-1] == 0:
        f.pop()
    return f


def rem(x, y, p):
    z = trim([c % p for c in x])
    assert y and y[-1] % p
    t = pow(y[-1], -1, p)
    while len(z) >= len(y):
        k = len(z)-len(y)
        a = t*z[-1] % p
        for i, b in enumerate(y):
            z[i+k] = (z[i+k]-a*b) % p
        trim(z)
    return z


def gcd(x, y, p):
    x = trim([a % p for a in x])
    y = trim([a % p for a in y])
    while y:
        x, y = y, rem(x, y, p)
    return [(i*pow(x[-1], -1, p)) % p for i in x]


def power(x, n, y, p):
    a = [1]
    while n:
        if n % 2:
            a = rem(mul(a, x), y, p)
        x = rem(mul(x, x), y, p)
        n //= 2
    return a


def verify_degrees(F, p, expected):
    """DDF by gcd with X^(p^j) - X. The prescribed counts fill the degree."""
    f = trim([x % p for x in F])
    assert len(f) == 85 and sum(expected) == 84
    x = [0, 1]
    for j in range(1, max(expected)+1):
        x = power(x, p, f, p)
        deg = len(gcd(f, add(x, [0, -1]), p))-1
        assert deg == sum(l for l in expected if j % l == 0)
    sums = {0}
    for l in expected:
        sums |= {i+l for i in sums}
    return sums


def check_resultant():
    B = q*q+q+1
    L = q*q*(3*w*w-3*w+1)-3*q*w+q+1
    H = 3*q*q*w-B
    E = q**4+q**3+q*q+q+1
    V = -(q+1)**2*(q*q+1)*H**2 + q*B*E*L + q**3*B*H*(q*q-1)
    M = q**6+q**5-q**4+q**3-q**2+q+1
    R = 3*q*q*M*w*w-(q**8+5*q**7-2*q**6+q**5-q**4+q**3+7*q*q+5*q+1)*w+3*B
    # Verify the quadratic obtained by canceling the recurrence on D_0,D_1,D_2.
    # Multiply D2 - q(q+1)D1 + q^3 D0 - (q-1)^2(q+1) by q^4 B H L.
    z = (-(q-1)*(q+1)*(q*q+1)*H*H*L
         +(q-1)*(q+1)*B*E*L*L
         -q*(q-1)*(q+1)*(q*q-q+1)*B**3*H*(w-1)**3
         -(q-1)**2*(q+1)*q**4*B*H*L)
    assert not (z+q*w*w*(q-1)**3*(q+1)*R).v
    # Coefficients of the cleared quartic in the products of q^j Y-1.
    co = [q**6*(w-1)**3*B*V, -q**3*V*(q+1)*(q*q+1)*L,
          q*V*B*(q*q+1)*H, -V*B*(q+1)*(q*q+1), -B**3*H]
    # Numerators and denominators of the first four D_j.
    dnum = [-(q-1)*(q+1)*(q*q-q+1)*B**2*(w-1)**3,
            -(q-1)*E*L, -(q-1)*(q+1)*(q*q+1)*H, (q-1)*V]
    dden = [q**6*L, q**5*H, q**4*B, q**3*B*H]
    # Consecutive-coefficient identities. The cubic uses the monic
    # Newton basis and the quartic uses products of q^i Y - 1.
    cub = [q**2*(w-1)**3, -L, H, -q**2]
    for h, terms in ((3, cub), (4, co)):
        for j in range(h):
            lhs = terms[j+1]*(1-q**(j+1))*dnum[j]*q**(6+h-2*j)
            exp = j+1 if h == 3 else 1
            rhs = -terms[j]*q**exp*dden[j]*(q**(6-j)-1)*(q**(h-j)-1)
            assert not (lhs-rhs).v
    # The D_3 formula from the order-two recurrence.
    t = (dnum[3]*dden[1]*dden[2] - q*(q+1)*dnum[2]*dden[3]*dden[1]
         + q**3*dnum[1]*dden[2]*dden[3] - (q-1)**2*(q+1)*dden[1]*dden[2]*dden[3])
    assert not t.v
    f = []
    b = [1]
    for j, a in enumerate(co):
        f = add(f, [a*t for t in b])
        b = mul(b, [-1, q**j])
    D = quartic(f)
    out = resultant(R, D)
    F = (out//(3**18*q**62*(q-1)**36*B**30*E**6)).dense()
    assert len(F) == 85 and F[0] == -98415 and F[-1] == 1296
    choices = set(range(85))
    for p, degrees in [(11, [5, 9, 11, 24, 35]), (13, [6, 20, 27, 31]),
                       (17, [2, 13, 22, 47])]:
        choices &= verify_degrees(F, p, degrees)
    assert choices == {0, 84}
    r, a, b = R.jet(9, 7, 29)
    s, u, v = D.jet(9, 7, 29)
    assert r == s == 0 and (a*v-b*u) % 29
    print("Degree-84 resultant and all three factor-degree lists verified.")
    print("Jacobian at (9,7) modulo 29 =", (a*v-b*u) % 29)


def check_branch():
    p, Q, W, T, Y = 29, 9, 7, 26, 17
    inv = lambda x: pow(x, -1, p)
    U = [(W-1)**3, -(3*W*W-3*W*(1+inv(Q))+1+inv(Q)+inv(Q)**2),
         3*W-1-inv(Q)-inv(Q)**2, -1]
    D = []
    for j in range(3):
        r = -Q**(j+1)*(1-pow(Q,j-6,p))*(1-pow(Q,j-3,p))*inv(1-Q**(j+1))
        D.append((r*U[j]*inv(U[j+1])) % p)
    assert D[2] == (Q*(Q+1)*D[1]-Q**3*D[0]+(1-Q)**2*(1+Q)) % p
    for j in range(3):
        D.append((Q*(Q+1)*D[-1]-Q**3*D[-2]+(1-Q)**2*(1+Q)) % p)
    assert D == [11, 15, 3, 9, 17, 17]
    def val(f):
        return sum(x*Y**i for i, x in enumerate(f)) % p
    def deriv(f):
        return [j*f[j] % p for j in range(1, len(f))]
    f = [1]
    a, b = 1, 0
    B = [1]
    ft = 0
    for j in range(6):
        B = mul(B, [-pow(Q,-j,p), 1])
        r = -Q**(j+1)*(1-pow(Q,j-6,p))*inv((1-Q**(j+1))*D[j]) % p
        a, b = a*r*(1-T*Q**j) % p, (b*(1-T*Q**j)-a*Q**j)*r % p
        f = add(f, [a*x % p for x in B])
        ft += b*val(B)
    assert f[-1] % p and val(f) == val(deriv(f)) == 0
    assert gcd(f, deriv(f), p) == [12, 1]
    assert val(deriv(deriv(f))) and ft % p == 17
    print("At (T,Y) = (26,17) the second Y derivative is", val(deriv(deriv(f))),
          "and the T derivative is", ft % p, "modulo 29.")


def dmod(coeff, f, p):
    return rem(quartic(coeff).dense(), f, p)


def divide_in_ring(a, b, f, p):
    # Prime-field polynomial Euclidean algorithm, allowing reducible modulus.
    x, y = f, rem(b.dense(), f, p)
    s, t = [], [1]
    while y:
        z = list(x)
        v = list(s)
        while len(z) >= len(y):
            k = len(z)-len(y)
            u = z[-1]*pow(y[-1], -1, p) % p
            v = add(v, [0]*k+[-u*h for h in t])
            z = trim([(h % p) for h in add(z, [0]*k+[-u*h for h in y])])
        x, y, s, t = y, z, t, v
    assert len(x)==1
    s = rem([i*pow(x[0], -1, p) for i in s], f, p)
    vals = rem(mul(a.dense(), s), f, p)
    return Poly({(j, 0): v for j, v in enumerate(vals)})


def smaller_checks():
    # Ordinary case. Use q as the formal variable w here.
    f = [4, -12, 3]
    p = 7
    L = 3*q**2-3*q+1
    D0 = divide_in_ring(18*q**3, L, f, p)
    D1 = divide_in_ring(5*L, 3*(q-1), f, p)
    D2 = 4*(q-1)
    assert not rem((D2-2*D1+D0-2).dense(), f, p)
    D3 = 2*D2-D1+2
    co = [Poly(1)]
    r = Poly(1)
    g = [1]
    for j, v in enumerate((D0, D1, D2, D3)):
        r = divide_in_ring(-(6-j)*(4-j)*r, (j+1)*v, f, p)
        g = mul(g, [-j, 1])
        co = add(co, [r*h for h in g])
    assert dmod(co, f, p) == [2, 1]
    assert gcd(f, [2, 1], p) == [1]

    # Little q-Jacobi case, with A=q^4.
    p = 5
    f = [1, 1, -1, 1, -1, 1, 1]
    co = [Poly(1)]
    for j in range(4):
        numerator = co[-1]*q*(1-q**(6-j))*(1-q**(4-j))
        denominator = q**(10-2*j)*(1-q**(j+1))*(1-q**(j+4))
        co.append(divide_in_ring(numerator, denominator, f, p))
    v = [1, -1, -1, 0, 1, 2]
    assert dmod(co, f, p) == [x % p for x in v]
    assert gcd(f, v, p) == [1]
    print("Ordinary and little q-Jacobi discriminant residues verified.")

    # Shifted Taylor section for n=4 at T=3.
    f = [comb(i+2, i) for i in range(5)]
    g = mul(mul([5, 1], [6, 1]), [10, 8, 1])
    assert all((a-4*b) % 11 == 0 for a, b in zip(f, g))
    assert pow(19, 5, 11) == 10 and pow(8**2-40, 5, 11)==10
    print("Taylor quartic specialization verified.")


if __name__ == "__main__":
    smaller_checks()
    check_resultant()
    check_branch()
