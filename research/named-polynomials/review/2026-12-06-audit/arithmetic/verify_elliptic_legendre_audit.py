"""Independent finite matrix checks of the elliptic/Legendre audit.

This deliberately does not use the archive's division-polynomial recurrences.
It checks all invertible 2-by-2 matrices at small levels, including the exceptional
composite indices 4 and 6 and the first excluded prime-square/mixed indices.
The written proof, rather than these finite checks, establishes the all-level
statements.
"""

from itertools import product
from math import gcd


def mm(a, b, n):
    return ((a[0]*b[0]+a[1]*b[2]) % n,
            (a[0]*b[1]+a[1]*b[3]) % n,
            (a[2]*b[0]+a[3]*b[2]) % n,
            (a[2]*b[1]+a[3]*b[3]) % n)


def mp(a, e, n):
    b = (1, 0, 0, 1)
    while e:
        if e & 1:
            b = mm(b, a, n)
        a = mm(a, a, n)
        e //= 2
    return b


def act(a, v, n):
    return ((a[0]*v[0]+a[1]*v[1]) % n,
            (a[2]*v[0]+a[3]*v[1]) % n)


def signed(v, n):
    return min(v, tuple((-x) % n for x in v))


def signed_matrix(a, n):
    return min(a, tuple((-x) % n for x in a))


def roots(n):
    return {signed((a, b), n) for a, b in product(range(n), repeat=2)
            if gcd(gcd(a, b), n) == 1}


def gl(n):
    return [a for a in product(range(n), repeat=4)
            if gcd(a[0]*a[3]-a[1]*a[2], n) == 1]


def prime_divisors(n):
    out = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def primitive_quadratic(t, d, p):
    # Irreducibility is tested directly, not through matrix cycle lengths.
    if any((x*x-t*x+d) % p == 0 for x in range(p)):
        return False
    companion = (0, -d % p, 1, t)
    order = p*p-1
    return all(mp(companion, order//r, p) != (1, 0, 0, 1)
               for r in prime_divisors(order))


def predicted_transitive(a, n):
    t = (a[0]+a[3]) % n
    d = (a[0]*a[3]-a[1]*a[2]) % n
    if len(prime_divisors(n)) == 1 and prime_divisors(n)[0] == n:
        return primitive_quadratic(t, d, n)
    if n == 4:
        return t % 2 == 1 and d == 3
    if n == 6:
        return gcd(t, 6) == 1 and d == 5
    return False


def transitive(a, n, root_set):
    first = min(root_set)
    seen = {first}
    current = signed(act(a, first, n), n)
    while current != first:
        assert current not in seen  # invertible permutation
        seen.add(current)
        current = signed(act(a, current, n), n)
    return len(seen) == len(root_set)


def check_finite_field_criterion():
    total = 0
    for n in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 16):
        rr = roots(n)
        matrices = gl(n)
        count = 0
        for a in matrices:
            actual = transitive(a, n, rr)
            assert actual == predicted_transitive(a, n), (n, a, actual)
            count += actual
        total += len(matrices)
        print(f"N={n}: {len(matrices)} matrices; {len(rr)} signed primitive roots; "
              f"{count} single cycles; criterion agrees")
    print(f"Finite-field classification checked on {total} invertible matrices.")


def check_legendre_kernels():
    for n in (4, 6, 8, 10, 12, 14, 16):
        rr = roots(n)
        block = {v for v in rr if v[0] % 2 == 1 and v[1] % 2 == 0}
        h = [a for a in gl(n) if tuple(x % 2 for x in a) == (1, 0, 0, 1)]
        kernels = {}
        for geometric in (False, True):
            group = [a for a in h if not geometric or
                     (a[0]*a[3]-a[1]*a[2]) % n == 1]
            kernel = {signed_matrix(a, n) for a in group
                      if all(signed(act(a, v, n), n) == v for v in block)}
            if n % 4 == 0:
                predicted = {signed_matrix((1, e*n//2, 0, (1+d*n//2) % n), n)
                             for e in (0, 1) for d in ((0,) if geometric else (0, 1))}
            else:
                predicted = {signed_matrix((1, 0, 0, 1), n)}
            assert kernel == predicted, (n, geometric, kernel, predicted)
            orbit = {signed(act(a, (1, 0), n), n) for a in group}
            assert orbit == block, (n, geometric, len(orbit), len(block))
            kernels['geometric' if geometric else 'arithmetic'] = len(kernel)
        print(f"Legendre N={n}: parity block size {len(block)}; "
              f"kernels arithmetic={kernels['arithmetic']}, geometric={kernels['geometric']}; "
              "each action transitive")


if __name__ == '__main__':
    check_finite_field_criterion()
    check_legendre_kernels()
    print('All elliptic/Legendre matrix checks passed.')
