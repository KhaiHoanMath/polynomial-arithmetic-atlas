"""Exact certificates for Borisov polynomials with 3 <= a <= 150.
Run 'python3 small_check.py' with small_witnesses.txt beside this file.
Only standard-library Python 3.9+ is used. No floating-point arithmetic.
"""
from collections import Counter
from itertools import permutations
from math import gcd, isqrt
from pathlib import Path
from struct import Struct


def check(condition, *where):
    if not condition:
        raise ArithmeticError(where)


def prime(q):
    return q >= 2 and all(q % i for i in range(2, isqrt(q) + 1))


def coefficients(a, b):
    c = a - b
    return [min(c*(i+1), b*(a-i-1)) for i in range(a-1)]


def subset_degrees(lengths, n):
    check(sum(lengths) == n)
    possible = {0}
    for d in lengths:
        possible |= {k+d for k in possible}
    return possible


def local_candidates(a, b):
    """A rational factor must be a union of inertia orbits at each prime."""
    c = a-b
    n = a-2
    out = set(range(1, n//2+1))
    for T, R in ((a, 0), (b, c), (c, b)):
        m = T
        for p in range(2, T+1):
            if m % p:
                continue
            r = 0
            while m % p == 0:
                r += 1
                m //= p
            q = T // p**r
            parts = [p-2] + [p]*(q-1)
            for i in range(1, r):
                parts += [(p-1)*p**i]*q
            if R:
                h = gcd(r, R)
                parts += [R//h]*h
            out &= subset_degrees(parts, n)
    return out


def gcd_degree(f, g, p):
    """Euclidean algorithm over F_p, with coefficients in increasing order."""
    def trim(h):
        while h and h[-1] == 0:
            h.pop()
        return h
    f, g = trim([v % p for v in f]), trim([v % p for v in g])
    while g:
        u = pow(g[-1], -1, p)
        while len(f) >= len(g):
            start = len(f)-len(g)
            lead = f[-1]*u % p
            for j, v in enumerate(g):
                f[start+j] = (f[start+j]-lead*v) % p
            trim(f)
        f, g = g, f
    return len(f)-1


def frobenius(a, b, p, steps):
    """Yield gcd degrees for X^(p^j)-X, 1 <= j <= steps.
    Arithmetic for powering can use the sparse multiple F=(X-1)^2 f.
    A packed nonnegative integer in base 2^32 stores residues in each digit.
    """
    c = a-b
    check(prime(p) and (2*a*b*c) % p != 0)
    check(a*(p-1)**2 < 2**32)
    nbytes = 4*a
    one = Struct('<' + str(a) + 'I')
    two = Struct('<' + str(2*a) + 'I')
    f = coefficients(a,b)
    u, v = a*pow(b, -1, p) % p, -c*pow(b, -1, p) % p

    def pack(values):
        return int.from_bytes(one.pack(*values), 'little')

    def multiply(s, t):
        # X^a = u X^b + v. Each coefficient of the raw convolution
        # is below 2^32, so integer multiplication produces no carries.
        h = list(two.unpack((s*t).to_bytes(2*nbytes, 'little')))
        for i in range(2*a-2, a-1, -1):
            h[i-c] += u*h[i]
            h[i-a] += v*h[i]
        return pack([z % p for z in h[:a]])

    x, power = 1 << 32, 1
    for bit in bin(p)[2:]:
        power = multiply(power, power)
        if bit == '1':
            power = multiply(power, x)
    columns = [1]
    for _ in range(a-1):
        columns.append(multiply(columns[-1], power))
    w = [0, 1]+[0]*(a-2)
    for j in range(1, steps+1):
        # The same no-carry bound applies to the matrix-vector product.
        y = sum(t*s for t, s in zip(w, columns))
        w = [z % p for z in one.unpack(y.to_bytes(nbytes, 'little'))]
        if j == 1 or j == steps or steps == a-2:
            h = w.copy()
            h[1] -= 1
            yield gcd_degree(f, h, p)


def cycle_type(a, b, p):
    degrees = []
    for d, count in enumerate(frobenius(a,b,p,a-2), 1):
        new = count - sum(j for j in degrees if d % j == 0)
        check(new >= 0 and new % d == 0)
        degrees.extend([d]*(new//d))
    check(sum(degrees) == a-2)
    return degrees


def invariant_orbit():
    """The 30 monomials of the Atlas invariant and its six translates."""
    tau = (1,2,3,4,0,5)
    inv = (5,2,1,4,3,0)
    group = {tuple(range(6))}
    while True:
        larger = group | {tuple(g[i] for i in h)
                          for g in (tau,inv) for h in group}
        if larger == group:
            break
        group = larger
    check(len(group) == 120)

    def act(g, M):
        i,j,k,l = M
        return tuple(sorted((g[i],g[j]))) + tuple(sorted((g[k],g[l])))

    phi = {act(g, (0,5,1,4)) for g in group}
    orbit = {tuple(sorted(act(g,M) for M in phi))
             for g in permutations(range(6))}
    check(len(phi) == 30 and len(orbit) == 6)
    return orbit


def evaluate(coeffs, x):
    y = 0
    for t in reversed(coeffs):
        y = x*y+t
    return y


def sextic_values(b, p, orbit):
    """Compute the invariant at all labellings over Z/p^18."""
    check(prime(p) and p > 1000)
    f = coefficients(8,b)
    # T(X) = b^5 f(X/b); its roots are algebraic integers.
    T = [t*b**(5-i) for i,t in enumerate(f[:-1])] + [1]
    deriv = [i*T[i] for i in range(1,7)]
    roots = [x for x in range(p) if evaluate(T,x) % p == 0]
    check(len(roots) == 6)
    modulus = p
    for _ in range(17):
        new_roots = []
        for x in roots:
            d = (-evaluate(T,x)//modulus)*pow(evaluate(deriv,x), -1, p) % p
            new_roots.append(x + modulus*d)
        roots = new_roots
        modulus *= p
    check(all(evaluate(T,x) % modulus == 0 for x in roots))
    values = [sum(roots[i]**2*roots[j]**2*roots[k]*roots[l]
                  for i,j,k,l in terms) % modulus for terms in orbit]
    return values, modulus


def check_sextics():
    orbit = invariant_orbit()
    for b, p, z in ((1,1013,66), (3,1453,-2430)):
        check(cycle_type(8,b,13) == [1,5])
        check(cycle_type(8,b,19) == [1,1,4])
        values, modulus = sextic_values(b,p,orbit)
        check(values.count(z % modulus) == 1)
        check(modulus > (abs(z)+30*15**6)**6)


def triple_products():
    """Alternative sextic certificate, via Newton sums over Q."""
    from fractions import Fraction as F

    def power_sums(coeffs, length):
        # coeffs in descending order. coeffs[0] = 1.
        n = len(coeffs)-1
        s = [F(n)]
        for j in range(1, length+1):
            x = sum(coeffs[h]*s[j-h] for h in range(1,min(n,j-1)+1))
            s.append(-x-(j*coeffs[j] if j<=n else 0))
        return s

    for b in (1,3):
        rho = F(8-b,b)
        if b == 1:
            d = [(1,0), (2,0), (3,14), (4,56), (-86,42), (-540,0)]
        else:
            d = [(1,0), (2,4), (-5,10), (-20,0), (F(-10,3),F(-70,3)), (F(700,27),0)]
        for h in range(4,-1,-1):
            v = rho**(5-h)
            d.append((v*d[h][0],-v*d[h][1]))
        product = [F(0)]*21
        for j,(u,v) in enumerate(d):
            for k,(x,y) in enumerate(d):
                product[j+k] += u*x+v*y
        check(product[0]==1)
        left = power_sums([F(x,b) for x in reversed(coefficients(8,b))],60)
        right = power_sums(product,20)
        for j in range(1,21):
            check(6*right[j]==left[j]**3-3*left[j]*left[2*j]+2*left[3*j],b,j)
    print('PASS  Both triple-product factorizations over Q(i)')


def verify():
    stats = Counter()
    data = Path(__file__).with_name('small_witnesses.txt')
    lines = iter(data.read_text(encoding='ascii').splitlines())
    for a in range(3,151):
        for b in range(1,(a+1)//2):
            if gcd(a,b) != 1:
                continue
            n = a-2
            A,B,p,q,*extra = map(int, next(lines).split())
            check((A,B)==(a,b))
            stats['representatives'] += 1
            degrees = local_candidates(a,b)
            if degrees:
                stats['need_more_for_transitivity'] += 1
            for ell in extra:
                degrees &= subset_degrees(cycle_type(a,b,ell),n)
                stats['extra_reductions'] += 1
            check(not degrees,a,b,degrees)
            if n <= 3 or n == 6:
                check(p == q == 0)
            else:
                check(prime(q) and 3*q > n and q < n)
                f1, fq = frobenius(a,b,p,q)
                check(fq-f1 == q,a,b,p,q)
                if n == 4:
                    check(q == 3)
                elif n in (5,7):
                    check(q <= n-3)
                else:
                    check(n//2 < q <= n-3)
                stats['cycle_witnesses'] += 1
                stats['largest_prime'] = max(p,stats['largest_prime'])
            disc = (-1)**(n//2)*2*a**(a-3)*(b*(a-b))**(a-4) if a>=4 else 1
            square = disc>0 and isqrt(disc)**2==disc
            stats['PGL2(5)' if n==6 else ('square' if square else 'nonsquare')] += 1
    check(next(lines,None) is None)
    check_sextics()
    triple_products()
    for k, v in sorted(stats.items()):
        print(k, v)


if __name__ == '__main__':
    verify()
