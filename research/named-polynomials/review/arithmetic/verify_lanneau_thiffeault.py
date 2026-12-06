"""Exact Frobenius certificates for Lanneau--Thiffeault polynomials.

Install python-flint (tested with 0.9.0). Run 'python verify_lanneau_thiffeault.py'
to replay the included certificate. Use 'make LIMIT FILE' to generate a table.
"""
from functools import cache
from math import gcd, isqrt, lcm
from pathlib import Path
import json
import sys

from flint import fmpz_poly, fmpq, nmod_poly

X = fmpz_poly([0, 1])
CYCLOTOMIC_TRACES = {6: X - 1, 10: X**2 - X - 1, 12: X**2 - 3}
SQUARE_CLASSES = (-15, -5, -3, -1, 3, 5, 15)


@cache
def divisors(n):
    return tuple(j for j in range(1, n + 1) if n % j == 0)


@cache
def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


@cache
def chebyshev(n):
    if n == 0:
        return fmpz_poly([2])
    if n == 1:
        return X
    return X * chebyshev(n - 1) - chebyshev(n - 2)


def trace_residual(a, b):
    h = chebyshev(b) - chebyshev(a) - 1
    orders = []
    for m, factor in CYCLOTOMIC_TRACES.items():
        quotient, remainder = divmod(h, factor)
        if not remainder:
            orders.append(m)
            h = quotient
            assert h % factor
    return h, orders


def signs_on_intervals(f):
    # Return two disjoint intervals exhibiting inner real roots, or one for m=2.
    required = min(2, f.degree() - 1)
    for denominator in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512):
        found = []
        prev = None
        for i in range(-2 * denominator, 2 * denominator + 1):
            value = f(fmpq(i, denominator))
            if not value:
                continue
            positive = value > 0
            if prev is not None and prev[1] != positive:
                found.append([prev[0], i, denominator])
            if len(found) == required:
                return found
            prev = (i, positive)
    raise ValueError("Insufficient real-root witnesses")


def subset_sums(parts):
    mask = 1
    for length in parts:
        mask |= mask << length
    return mask


def block_candidate(parts, size):
    degree = sum(parts)
    for index, length in enumerate(parts):
        for block_cycle in divisors(length):
            excess = size * block_cycle - length
            if excess < 0 or size * block_cycle > degree:
                continue
            suitable = [k for j, k in enumerate(parts)
                        if j != index and k % block_cycle == 0 and k <= excess]
            if subset_sums(suitable) >> excess & 1:
                break
        else:
            return False
    return True


def modular_pattern(f, p):
    g = nmod_poly([int(c) % p for c in f], p)
    if g.gcd(g.derivative()).degree():
        return None
    return sorted(fac.degree() for fac, _ in g.factor()[1])


class Witnesses:
    def __init__(self, degree):
        self.degree = degree
        self.possible_degrees = (1 << (degree + 1)) - 1
        self.block_sizes = set(divisors(degree)[1:-1])
        self.small_cycle = False
        self.odd = False

    def state(self):
        return self.possible_degrees, len(self.block_sizes), self.small_cycle, self.odd

    def feed(self, parts):
        self.possible_degrees &= subset_sums(parts)
        self.block_sizes = {d for d in self.block_sizes if block_candidate(parts, d)}
        for k in parts:
            if (k == 2 or 2 < k <= self.degree - 3) and prime(k):
                if sum(length % k == 0 for length in parts) == 1:
                    self.small_cycle = True
        self.odd |= (self.degree - len(parts)) % 2 == 1

    def symmetric(self):
        return (self.possible_degrees.bit_count() == 2 and not self.block_sizes
                and self.small_cycle and self.odd)


def q_square(n):
    return n > 0 and isqrt(n)**2 == n


def parity_fields(h, orders):
    delta = int(h.discriminant())
    pair_sign = int(h(2) * h(-2))
    assert not q_square(delta)
    assert pair_sign in (1, 5, -3)
    assert not q_square(delta * pair_sign)
    conductor = lcm(1, *orders)
    intersections = []
    for i in (0, 1):
        for j in range(1 if pair_sign == 1 else 2):
            if i == j == 0:
                continue
            d = delta**i * pair_sign**j
            for c in SQUARE_CLASSES:
                fund = c if c % 4 == 1 else 4*c
                if conductor % abs(fund) == 0 and q_square(d*c):
                    intersections.append([i, j, fund])
    return pair_sign, intersections


def prove(a, b, row=None):
    h, orders = trace_residual(a, b)
    degree = h.degree()
    assert degree >= 2 and h(2) < 0
    if row is None:
        intervals = signs_on_intervals(h)
    else:
        intervals = row['intervals']
        assert len(intervals) == min(2, degree - 1)
        previous_right = -2
        for left, right, denom in intervals:
            p, q = fmpq(left, denom), fmpq(right, denom)
            assert -2 <= previous_right <= p < q <= 2 and h(p)*h(q) < 0
            previous_right = q
    group = Witnesses(degree)
    primes = []
    candidates = range(2, 20001) if row is None else row['primes']
    for p in candidates:
        if row is None and not prime(p):
            continue
        assert prime(p)
        parts = modular_pattern(h, p)
        if parts is None:
            assert row is None
            continue
        state = group.state()
        group.feed(parts)
        if group.state() != state:
            primes.append(p)
        if group.symmetric():
            break
    if not group.symmetric():
        raise ValueError(f"Missing trace-group certificate: {(a,b)}, {group.state()}")
    pair_sign, intersection = parity_fields(h, orders)
    result = dict(a=a, b=b, degree=degree, cyclotomic=orders, pair_sign=pair_sign,
                  intersection=intersection, primes=primes, intervals=intervals)
    if row is not None:
        assert row == result
    return result


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'make':
        maximum = int(sys.argv[2])
        rows = []
        for b in range(2, maximum + 1):
            for a in range(1, b):
                if gcd(a, b) == 1:
                    rows.append(prove(a, b))
            if b % 10 == 0:
                print("completed b =", b, flush=True)
        path = Path(sys.argv[3])
        path.write_text(json.dumps(dict(max_b=maximum, rows=rows), separators=(',', ':')) + '\n')
    else:
        path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('lanneau_thiffeault.json')
        data = json.loads(path.read_text())
        pairs = [(a,b) for b in range(2, data['max_b'] + 1) for a in range(1,b) if gcd(a,b)==1]
        assert [(r['a'],r['b']) for r in data['rows']] == pairs
        for r in data['rows']:
            prove(r['a'],r['b'],r)
        print("Verified",len(pairs),"trace, residual and whole-polynomial groups.")
