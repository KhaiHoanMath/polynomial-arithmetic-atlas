"""Exact diagnostics for the uniform symbolic Rudin--Shapiro proof.

These finite checks are not premises of the proof. Python standard library only.
"""
from itertools import product
import json


def multiply(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i + j] += u * v
    return c


def rudin(k):
    p = q = [1]
    for _ in range(k):
        p, q = p + q, p + [-u for u in q]
    return p, q


def minus(a):
    return [(-1)**i * u for i, u in enumerate(a)]


def main():
    if not __debug__:
        raise SystemExit("Do not run these checks with python -O.")
    diagnostic = {"normalized_sign_product_solutions": {},
                  "normalized_phase_solutions": {}}
    for k in range(5):
        p, _ = rudin(k)
        target = multiply(p, minus(p))
        solutions = []
        for tail in product((-1, 1), repeat=len(p)-1):
            u = [1, *tail]
            if multiply(u, minus(u)) == target:
                solutions.append(u)
        expected = {tuple(p), tuple(minus(p))}
        assert {tuple(u) for u in solutions} == expected
        diagnostic["normalized_sign_product_solutions"][str(k)] = len(solutions)

        target = multiply(p, p[::-1])
        solutions = []
        for tail in product((-1, 1), repeat=len(p)-1):
            u = [1, *tail]
            if multiply(u, u[::-1]) == target:
                solutions.append(u)
        expected = {tuple(p), tuple(p[-1]*v for v in p[::-1])}
        assert {tuple(u) for u in solutions} == expected
        diagnostic["normalized_phase_solutions"][str(k)] = len(solutions)

    blocks = 0
    for k in range(4, 13):
        p, _ = rudin(k)
        a = p + [0] * 8
        for r in range(1, len(p), 2):
            b = a[r]
            if [a[r+i] for i in range(4)] != [b, b, b, -b]:
                continue
            assert r % 16 == 11
            assert a[r+4] == b
            assert a[r+5] == a[r+6] == a[r+7]
            assert (a[r+5] == 0) == (r == len(p)-5)
            blocks += 1
    diagnostic["local_blocks_checked"] = blocks

    h = rudin(3)[0]
    for d4, d5, d6, d7 in product(range(-1, 2), repeat=4):
        d = [-1, -1, -1, 1, d4, d5, d6, d7]
        left = multiply(minus(h), d)
        right = multiply(h, minus(d))
        linear = [u-v for u, v in zip(left, right)]
        assert linear[1] == linear[3] == 0
        assert linear[5] == 2*(d5-d4)
        assert linear[7] == 2*(d7-d6+d5+d4+4)

    for k in range(1, 11):
        p, q = rudin(k)
        s = (-1)**(k-1)
        assert p[::-1] == [(-1)**(k+1)*u for u in minus(q)]
        half = len(p)//2
        assert all(p[-1-i] == s*(-1)**i*p[i] for i in range(half))
        # Count overlapping adjacent 11 pairs by the binary bitwise formula.
        assert all(p[j] == (-1)**((j & (j >> 1)).bit_count())
                   for j in range(len(p)))
    expansion_cases = 0
    for length in [1, 2, 4, 8]:
        for tail in product((-1, 1), repeat=length-1):
            a = [1, *tail]
            for s in [-1, 1]:
                degree = 2*length-1
                g = a + [0]*length
                for i, u in enumerate(a):
                    g[degree-i] = s*(-1)**i*u
                actual = multiply(g, g[::-1])
                predicted = [0]*(2*degree+1)
                low = multiply(a, minus(a))
                for j, u in enumerate(low):
                    predicted[j] += s*u
                    predicted[2*degree-j] += s*u
                for i, u in enumerate(a):
                    for j, v in enumerate(a):
                        predicted[degree+i-j] += (1+(-1)**(i+j))*u*v
                assert actual == predicted
                expansion_cases += 1
    diagnostic["half_length_expansions_checked"] = expansion_cases
    diagnostic["status"] = "all exact checks passed"
    print(json.dumps(diagnostic, indent=2))


if __name__ == "__main__":
    main()
