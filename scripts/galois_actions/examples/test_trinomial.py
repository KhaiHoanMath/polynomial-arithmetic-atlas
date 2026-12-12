"""Regression tests for the examples in Article 03. No third-party imports."""
from trinomial import group
from math import factorial
from itertools import product, permutations


def check():
    if not __debug__:
        raise SystemExit("Run without -O or -OO")
    # The two examples on p. 6 of the volume.
    plus, minus = group(7, -1, -3, 6), group(7, -1, 3, 6)
    assert plus.order == 1410877440 and plus.J == 2
    assert minus.order == 2821754880 and minus.J == 1
    for s in (1, -1):
        assert (plus.sum_class(s, 1), plus.sum_class(s, 5)) == (0, 1)
        assert (minus.sum_class(s, 1), minus.sum_class(s, 5)) == (0, 0)
    # A quadratic relation between block parity and the multiplier.
    a = group(3, -1, 1, 23)
    assert a.kappa == 2 and a.J == 23 and a.order == 3*22*23**2
    for u in range(1, 23):
        s = 1 if pow(u, 11, 23) == 1 else -1
        assert a.sum_class(s, u) == 0 and a.sum_class(-s, u) is None
    # A fourth root of -4 is 1+i. Conjugation acts by the factor -i.
    a = group(5, -1, -4, 4)
    assert a.J == 4 and a.sum_class(1, 3) == 3
    assert a.allows([1, 2, 3, 4, 0], 3, [1, 2, 0, 0, 0])
    assert not a.allows([1, 2, 3, 4, 0], 3, [0]*5)
    assert group(5, -1, -4, 8).J == 4
    # sqrt(-2)=sqrt(-26)/sqrt(13) up to sign.
    a = group(3, -1, -2, 26)
    assert a.J == 2 and a.kappa == 1
    for u in range(1, 26, 2):
        if u != 13:
            for s in (1, -1):
                assert (-1)**a.sum_class(s, u) == s*(1 if pow(u, 6, 13)==1 else -1)
    for c, d in product((1, -1, 2, -2, 4, -4), range(1, 7)):
        a = group(3, -1, c, d)
        count = sum(a.allows(p, u, v)
                    for p in permutations(range(3)) for u in range(1, d+1)
                    for v in product(range(d), repeat=3))
        assert count == a.order
    cases = 0
    for n, c, d in product((3, 5, 7), (1,-1,2,-2,3,-3,4,-4,27,-27,64,-64), range(1, 32)):
        a = group(n, -1, c, d)
        pairs = {(s, u%d): a.sum_class(s, u)
                 for s in (1, -1) for u in range(1, d+1)
                 if a.sum_class(s, u) is not None}
        assert len(pairs)*factorial(n)*d**n == 2*a.J*a.order
        for (s, u), b in pairs.items():
            for (t, v), e in pairs.items():
                assert pairs[s*t, u*v % d] == (b+u*e) % a.J
        cases += 1
    print("Examples, 36 enumerations and", cases, "compatibility tables passed.")


if __name__ == "__main__":
    check()
