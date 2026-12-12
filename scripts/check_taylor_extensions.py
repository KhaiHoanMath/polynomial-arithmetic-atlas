"""Verify exact small identities for Catalan and central-binomial powers."""
from fractions import Fraction as Q
from math import comb, gcd
from itertools import combinations


def discriminant(f):
    """Sylvester determinant, with coefficients in ascending order."""
    n = len(f) - 1
    derivative = [i * f[i] for i in range(1, n + 1)]
    rows = []
    for coefficients, count in [(f, n - 1), (derivative, n)]:
        for i in range(count):
            row = [0] * i + coefficients[::-1] + [0] * (count - 1 - i)
            rows.append(list(map(Q, row)))
    result = Q((-1) ** (n * (n - 1) // 2), f[-1])
    for j in range(len(rows)):
        pivot = next(i for i in range(j, len(rows)) if rows[i][j])
        if pivot != j:
            rows[pivot], rows[j] = rows[j], rows[pivot]
            result = -result
        result *= rows[j][j]
        for i in range(j + 1, len(rows)):
            multiple = rows[i][j] / rows[j][j]
            rows[i] = [x - multiple * y for x, y in zip(rows[i], rows[j])]
    return result


def check_finite_fields():
    central = [comb(2 * k, k) for k in range(6)]
    catalan = [a // (k + 1) for k, a in enumerate(central)]
    assert [discriminant(catalan[:n + 1]) for n in (2, 3, 4)] == [-7, -543, 533489]
    assert discriminant(central[:3]) == -20
    assert discriminant(central[:4]) == -10 * 28**2
    # C_3 divided by its leading coefficient, reduced modulo 67.
    assert [(a * pow(20, -1, 67)) % 67 for a in central[:4]] == [
        (-7 * 11) % 67, (11 - 7 * 14) % 67, 14 - 7, 1
    ]
    assert pow(14**2 - 4 * 11, 33, 67) == 66
    assert [pow(7, 66, 67), pow(11, 33, 67)] == [1, 66]
    roots = [x for x in range(13)
             if sum(a * x**i for i, a in enumerate(central)) % 13 == 0]
    assert roots == [1, 2, 5, 8, 9]
    assert [pow(x, 4, 13) for x in roots] == [1, 3, 1, 1, 9]
    # Monic B_(1/2,4), its cubic resolvent and the affine translation.
    coeffs = [Q(a, 4**i) for i, a in enumerate(central[:5])]
    e, d, c, b, _ = [a / coeffs[-1] for a in coeffs]
    res = [4*c*e - b*b*e - d*d, b*d - 4*e, -c, Q(1)]
    assert res == [Q(20480, 1715), Q(-21504, 1715), Q(-48, 35), 1]
    scale = Q(16, 35)
    assert [sum(a * scale**(i-3) * comb(i, j) for i, a in enumerate(res))
            for j in range(4)] == [63, -63, 0, 1]


# Exact cyclotomic arithmetic in Z[T]/(T^63-1), then modulo Phi_63.
def add(*terms):
    return [sum(row) for row in zip(*terms)]


def multiply(left, right):
    out = [0] * 63
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[(i + j) % 63] += a * b
    return out


def power_sum(step):
    return [int(i == step % 63) + int(i == -step % 63) for i in range(63)]


def check_periods():
    # Phi_63(T) = (1 + T^21 + T^42)/(1 + T^3 + T^6).
    numerator = [int(i in (0, 21, 42)) for i in range(43)]
    phi = [0] * 37
    for k in reversed(range(37)):
        phi[k] = numerator[k + 6]
        for j in (0, 3, 6):
            numerator[k + j] -= phi[k]
    assert not any(numerator) and phi[-1] == 1

    def reduce(values):
        values = values.copy()
        for i in reversed(range(36, len(values))):
            factor = values[i]
            for j, a in enumerate(phi):
                values[i - 36 + j] -= factor * a
        return values[:36]

    def constant(values):
        remainder = reduce(values)
        assert all(a == 0 for a in remainder[1:])
        return remainder[0]

    a = [power_sum(7 * 2**i) for i in range(3)]
    b = [power_sum(9 * 2**i) for i in range(3)]
    u = [add(*(multiply(a[i], b[(j-i) % 3]) for i in range(3))) for j in range(3)]
    differences = [add(u[(j+1) % 3], [-value for value in u[j]]) for j in range(3)]
    for roots, expected in [(u, (0, -21, -35)), (differences, (0, -63, -63))]:
        e1 = constant(add(*roots))
        e2 = constant(add(*(multiply(x, y) for x, y in combinations(roots, 2))))
        e3 = constant(multiply(roots[0], multiply(roots[1], roots[2])))
        assert (e1, e2, e3) == expected

    def shift(z, m):
        return next(r for r in range(3) if z % m in (2**r, m - 2**r))

    action = {}
    for z in range(63):
        if gcd(z, 63) != 1:
            continue
        action[z] = (shift(z, 7) + shift(z, 9)) % 3
        for j, root in enumerate(differences):
            conjugate = [0] * 63
            for i, value in enumerate(root):
                conjugate[(i*z) % 63] = value
            assert reduce(conjugate) == reduce(differences[(j + action[z]) % 3])
    for m in (1, 3, 7, 9, 21):
        assert any(z % m == 1 % m and r != 0 for z, r in action.items())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_finite_fields()
    check_periods()
    print("PASS: Catalan and central-binomial discriminants, radical witnesses, "
          "quartic resolvent, all 36 cyclotomic actions and cubic conductor 63")
