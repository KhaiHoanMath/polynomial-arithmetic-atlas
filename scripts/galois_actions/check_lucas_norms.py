"""Check the additional Lucas and Stern norm tests of Corollary 9.2.

Only the residue tables and their periods enter the proof. The integer
comparison through n = 1999 is an independent regression test.
"""
from math import gcd


def nonsquare(x, q):
    return pow(x, (q - 1) // 2, q) == q - 1


def centered(n, z, q):
    r = (n - 1) // 2
    return sum(pow(z, j, q) for j in range(-r, r + 1)) % q


def residue_table(q, length, z, w, t, u):
    assert t != u
    for root, trace in [(z, t), (w, u)]:
        assert (root + pow(root, -1, q)) % q == trace
        assert (27 * trace**2 + 248 * trace + 244) % q == 0
        assert root != 1 and pow(root, length, q) == 1
    assert pow(z, length // 2, q) == 1
    assert pow(w, length // 2, q) == q - 1
    assert pow(-27, length // 2, q) == q - 1

    def residue(n):
        return pow(-27, n // 2, q) * centered(n, z, q) * centered(n, w, q) % q

    table = {n: residue(n) for n in range(1, length, 2)}
    assert all(residue(n + length) == v for n, v in table.items())
    return table


def integer_resultants(b, c, limit):
    # For a root t of a*T^2 + b*T + c, reduce a^r D_r(t) = u + v*t.
    # Its norm is (a*u^2 - b*u*v + c*v^2)/a. Remove the scaling and
    # multiply by (-a)^r, the leading factor for the opposite quadratic.
    a = 27
    yield 1, 1
    prev_u, prev_v = 1, 0
    u, v = a, a
    denominator = a * a
    for r in range(1, limit // 2 + 1):
        value, rem = divmod((-1)**r * (a*u*u - b*u*v + c*v*v), denominator)
        assert not rem
        yield 2*r + 1, value
        prev_u, prev_v, u, v = u, v, -c*v - a*a*prev_u, a*u - b*v - a*a*prev_v
        denominator *= a


def second_shape():
    # t^2 = t - 1 in F_25. D_{-1},D_0 and D_1,...,D_12.
    values = {-1: (4, 0), 0: (1, 0)}
    for i in range(12):
        a, b = values[i]
        u, v = values[i-1]
        values[i+1] = ((-b-u) % 5, (a+b-v) % 5)
    assert [values[i] for i in (6, 8, 11, 12)] == [(4, 3), (2, 4), (1, 0), (4, 0)]
    table = {}
    for i in range(12):
        a, b = values[i]
        table[2*i+1] = pow(3, i, 5) * (a*a + a*b + b*b) % 5
    assert table[1] == 1 and table[13] == table[17] == 3
    return table


def main():
    mod17 = residue_table(17, 16, 2, 10, 11, 5)
    mod29 = residue_table(29, 28, 23, 8, 18, 19)
    mod5 = second_shape()
    assert list(mod17.values()) == [1, 11, 1, 9, 5, 14, 15, 5]
    assert [mod29[n] for n in range(1, 28, 4)] == [1, 2, 3, 18, 26, 0, 8]

    covered = []
    for n in range(1, 112, 2):
        if gcd(n, 112) != 1:
            continue
        # Theorem 8.3 evaluates the trace of 1/s by (p^2 - 1)/8.
        at_eight = (pow(5, n // 2, 8) + 4 * ((n*n - 1) // 8)) % 8
        assert (at_eight == 5) == (n % 8 in (5, 7))
        if at_eight == 5 or nonsquare(mod17[n % 16], 17) or nonsquare(mod29[n % 28], 29):
            covered.append(n)
    assert len(covered) == 47 and 1 not in covered
    assert dict(integer_resultants(248, 244, 7))[7] % 8 == 5

    # The product of consecutive residues has the same quadratic
    # character as their quotient. Both factors must be nonzero.
    for p in range(1, 112, 2):
        for e in range(2, 14):
            if p % 16 == 9 or (p % 16 in (3, 11) and e % 4 in (0, 1)):
                assert nonsquare(mod17[pow(p, e, 16)] * mod17[pow(p, e-1, 16)], 17)
            if p % 4 == 1 and p % 7 not in (0, 1):
                if 1 in (pow(p, e, 7), pow(p, e-1, 7)):
                    assert nonsquare(mod29[pow(p, e, 28)] * mod29[pow(p, e-1, 28)], 29)
    for p in (13, 17):
        assert pow(p, 2, 24) == 1
        assert nonsquare(mod5[p] * mod5[1], 5)

    for n, value in integer_resultants(248, 244, 1999):
        assert value % 17 == mod17[n % 16]
        assert value % 29 == mod29[n % 28]
    for n, value in integer_resultants(108, -148, 1999):
        assert value % 5 == mod5[n % 24]
    print("Lucas norms at 17, 29 and 5 checked, including 47 reduced classes modulo 112.")
    print("Compared 2,000 integer resultants for odd n from 1 through 1999.")


if __name__ == "__main__":
    main()
