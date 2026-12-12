#!/usr/bin/env python3
"""Group for X^(nd) + epsilon X^d - c, assuming Article 03, Theorem 3.

Check BEFORE use that the BASE polynomial is irreducible and its group
contains A_n. This program does not test those hypotheses. Both hold for
odd prime n, epsilon=-1 and |c| a positive power of a prime.
Only d and |c| are factored, by trial division. All arithmetic is exact.
"""
from dataclasses import dataclass
from math import factorial, gcd, isqrt
from argparse import ArgumentParser


def factor(m):
    if m <= 0:
        raise ValueError("Expected a positive integer")
    factors = {}
    p = 2
    while p*p <= m:
        while m % p == 0:
            factors[p] = factors.get(p, 0) + 1
            m //= p
        p = 3 if p == 2 else p + 2
    if m > 1:
        factors[m] = 1
    return factors


def divisors(factors):
    ds = [1]
    for p, e in factors.items():
        ds = [a * p**k for a in ds for k in range(e + 1)]
    return sorted(ds, reverse=True)


def square(m):
    return m >= 0 and isqrt(m)**2 == m


def character(m, u):
    """Kronecker (m/u) for positive odd u, by quadratic reciprocity."""
    if u <= 0 or u % 2 == 0:
        raise ValueError("Expected a positive odd denominator")
    m %= u
    sign = 1
    while m:
        while m % 2 == 0:
            m //= 2
            if u % 8 in (3, 5):
                sign *= -1
        if m % 4 == u % 4 == 3:
            sign *= -1
        m, u = u % m, m
    return sign if u == 1 else 0


def contained(m, d, primes):
    """Squarefree r representing m if sqrt(m) is in Q(zeta_d), else None."""
    r = 1 if m > 0 else -1
    m = abs(m)
    for p in primes:
        while m % p == 0:
            m //= p
            r = r // p if r % p == 0 else r * p
    if not square(m):
        return None
    conductor = abs(r if r % 4 == 1 else 4*r)
    return r if d % conductor == 0 else None


@dataclass(frozen=True)
class Action:
    n: int
    epsilon: int
    c: int
    d: int
    delta: int
    kappa: int
    J: int
    order: int
    parity_class: int | None
    exponent_delta: int
    product_class: int
    twist: int

    def sum_class(self, sign, u):
        """Required sum of rotations modulo J, or None if incompatible.

        sign is +1 or -1, the sign of a permutation of the n blocks.
        The multiplier u must be a unit modulo d.
        """
        if sign not in (-1, 1) or gcd(u, self.d) != 1:
            return None
        u = u % self.d or self.d
        if u % 2 == 0:
            u += self.d
        if self.parity_class is not None and character(self.parity_class, u) != sign:
            return None
        h = sign**self.exponent_delta * character(self.product_class*self.twist, u)
        if h not in (-1, 1) or (h == -1 and self.J % 2):
            raise ArithmeticError("Inconsistent character")
        power = (u-1)//2 if self.c < 0 else 0
        if h == -1:
            power += self.J//2
        return power % self.J

    def allows(self, sigma, u, v):
        """Membership for (i,j) -> (sigma[i], u*j + v[i]), i starting at 0."""
        if sorted(sigma) != list(range(self.n)) or len(v) != self.n:
            return False
        seen = set()
        sign = 1
        for i in range(self.n):
            if i not in seen:
                seen.add(i)
                j = sigma[i]
                while j not in seen:
                    seen.add(j)
                    sign *= -1
                    j = sigma[j]
        return self.sum_class(sign, u) == sum(v) % self.J


def group(n, epsilon, c, d):
    """Return the action, assuming the two hypotheses in the module docstring."""
    if n < 3 or n % 2 != 1 or epsilon not in (-1, 1) or c == 0 or d < 1:
        raise ValueError("Require n odd >= 3, epsilon = +/-1, c nonzero and d positive")
    delta = (-1)**((n-1)//2) * (n**n * c**(n-1) + epsilon*(n-1)**(n-1))
    primes = factor(d)
    phi = d
    for p in primes:
        phi = phi // p * (p-1)
    parity_class = contained(delta, d, primes)
    kappa = 2 if parity_class is not None and parity_class != 1 else 1
    size = factorial(n) // (2 if square(delta) else 1)
    cf = factor(abs(c))
    b = gcd(*cf.values())  # zero for a unit
    A = 1
    for p, e in cf.items():
        A *= p**(e//b)
    for j in divisors(primes):
        t = j // gcd(j, b)
        if t > 2:
            continue
        a = A if t == 2 else 1
        theta = 1
        if c < 0 and j % 2 == 0 and (d//j) % 2:
            # zeta_(2j) generates Q(zeta_(2d)) over Q(zeta_d).
            # This extension comes from a quadratic field over Q
            # exactly when v2(d) is 1 or 2.
            if d % 8 == 0:
                continue
            theta = -1 if d % 4 == 2 else 2
        for e in (0, 1):
            r = contained(theta*a*delta**e, d, primes)
            if r is not None:
                order = size * phi * d**n // (kappa * j)
                return Action(n, epsilon, c, d, delta, kappa, j, order,
                              parity_class, e, r, theta)
    raise ArithmeticError("The divisor j=1 must always pass")


def display(m):
    try:
        return str(m)
    except ValueError:
        return hex(m)


if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    for param in ("n", "epsilon", "c", "d"):
        ap.add_argument(param, type=int)
    ap.add_argument("--rows", action="store_true", help="list every compatible sign and unit pair")
    opts = ap.parse_args()
    action = group(opts.n, opts.epsilon, opts.c, opts.d)
    print("Assuming the two base hypotheses in Article 03, Theorem 3")
    print("Delta =", display(action.delta))
    print("Base =", "A" if square(action.delta) else "S", action.n)
    print("kappa =", action.kappa, " J =", action.J)
    print("Group order =", display(action.order))
    if opts.rows:
        print("sign    u    sum(v) mod J")
        for s in (1, -1):
            for u in range(1, action.d+1):
                val = action.sum_class(s, u)
                if val is not None:
                    print(f"{s:4} {u:4} {val:9}")
