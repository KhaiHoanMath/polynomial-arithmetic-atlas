"""Check Dickson irreducibility and splitting degrees, and the Gaussian period formula."""
from functools import reduce
from math import gcd, isqrt, lcm

import sympy as sp


X = sp.Symbol("X")


def is_square(value):
    return value >= 0 and isqrt(value) ** 2 == value


def dickson_polynomials(a, last_degree, second_kind):
    previous = sp.Poly(1 if second_kind else 2, X)
    current = sp.Poly(X, X)
    for degree in range(1, last_degree + 1):
        yield degree, current
        previous, current = current, sp.Poly(X, X) * current - a * previous


def order_up_to_sign(value, modulus):
    if modulus == 1:
        return 1
    residue = value % modulus
    for power in range(1, modulus + 1):
        if residue in (1, modulus - 1):
            return power
        residue = (residue * value) % modulus
    raise ArithmeticError("Input is not a unit")


def odd_part_at_prime(n, p):
    while n % p == 0:
        n //= p
    return n


def verify_rational_dickson():
    parameters = [-15, -4, -2, -1, 1, 2, 3, 5, 8, 12, 17]
    counts = [0, 0]
    for a in parameters:
        for n, polynomial in dickson_polynomials(a, 28, False):
            power_of_two = n & (n - 1) == 0
            expected = n == 1 or (n == 2 and not is_square(2 * a)) or (
                n >= 4 and power_of_two
            )
            assert polynomial.is_irreducible == expected, (a, n, "first")
            counts[0] += 1
        for n, polynomial in dickson_polynomials(a, 28, True):
            prime = n + 1
            square_root_in_real_cyclotomic = is_square(a) or (
                prime % 4 == 1 and is_square(a * prime)
            )
            expected = n == 1 or (sp.isprime(prime) and not square_root_in_real_cyclotomic)
            assert polynomial.is_irreducible == expected, (a, n, "second")
            counts[1] += 1
    print("Rational Dickson cases (first, second)", *counts)


def predicted_first_kind(p, a, n):
    m = odd_part_at_prime(n, p)
    if p == 2:
        return n == 1, order_up_to_sign(p, m)
    square = pow(a, (p - 1) // 2, p) == 1
    multiplier = p if square else p * (1 + 2 * m)
    degree = order_up_to_sign(multiplier, 4 * m)
    irreducible = m == n and n & (n - 1) == 0 and degree == n
    return irreducible, degree


def predicted_second_kind(p, a, n):
    m = odd_part_at_prime(n + 1, p)
    if p == 2:
        return n == 1, order_up_to_sign(p, m)

    def quadratic_degree(value):
        return 1 if pow(value, (p - 1) // 2, p) == 1 else 2

    if n == 1:
        return True, 1
    if n == 3:
        return False, quadratic_degree(2 * a)
    if p == 3 and n == 2:
        return quadratic_degree(a) == 2, quadratic_degree(a)
    half = (m - 1) // 2
    irreducible = (
        m == n + 1 and m > 2 and sp.isprime(m) and half % 2 == 1
        and quadratic_degree(a) == 2 and order_up_to_sign(p, m) == half
    )
    return irreducible, lcm(quadratic_degree(a), order_up_to_sign(p, 2 * m))


def verify_finite_dickson():
    for second, bound, predict in [
        (False, 21, predicted_first_kind),
        (True, 23, predicted_second_kind),
    ]:
        checked = 0
        for p in (2, 3, 5, 7, 11, 13, 17, 19):
            for a in range(1, p):
                for n, polynomial in dickson_polynomials(a, bound, second):
                    factors = sp.Poly(polynomial, X, modulus=p).factor_list()[1]
                    actual_irreducible = len(factors) == 1 and factors[0][1] == 1
                    actual_degree = lcm(*(int(g.degree()) for g, _ in factors))
                    assert predict(p, a, n) == (actual_irreducible, actual_degree), (
                        second, p, a, n
                    )
                    checked += 1
        print("Finite-field Dickson cases", "second" if second else "first", checked)


def character_kernels(modulus, units):
    exponent = lcm(*(int(sp.n_order(a, modulus)) for a in units))
    # A character value is an exponent of a fixed root of unity of this order.
    characters = [{1: 0}]
    for generator in units:
        known_subgroup = tuple(characters[0])
        if generator in known_subgroup:
            continue
        first_return = generator
        period = 1
        while first_return not in known_subgroup:
            first_return = first_return * generator % modulus
            period += 1
        extended = []
        for character in characters:
            for value in range(exponent):
                if (period * value - character[first_return]) % exponent:
                    continue
                extended.append({
                    pow(generator, i, modulus) * a % modulus:
                    (character[a] + i * value) % exponent
                    for i in range(period) for a in known_subgroup
                })
        characters = extended
    assert len(characters) == len(units)
    contributions = []
    for character in characters:
        kernel = {a for a in units if character[a] == 0}
        conductor = min(
            divisor for divisor in sp.divisors(modulus)
            if all(a in kernel for a in units if (a - 1) % divisor == 0)
        )
        quotient = modulus // conductor
        if sp.mobius(quotient) != 0 and gcd(quotient, conductor) == 1:
            contributions.append(kernel)
    return contributions


def subgroups_of_units(modulus, units):
    subgroups = {frozenset([1])}
    for generator in units:
        powers = {1}
        value = generator
        while value not in powers:
            powers.add(value)
            value = value * generator % modulus
        subgroups |= {
            frozenset(a * b % modulus for a in subgroup for b in powers)
            for subgroup in subgroups
        }
    return subgroups


def verify_gaussian_periods():
    checked = 0
    zero = sp.Poly(0, X)
    for modulus in range(2, 51):
        units = [a for a in range(1, modulus) if gcd(a, modulus) == 1]
        kernels = character_kernels(modulus, units)
        cyclotomic = sp.Poly(sp.cyclotomic_poly(modulus, X), X)
        powers = [sp.Poly(X**i, X) % cyclotomic for i in range(modulus)]
        for subgroup in subgroups_of_units(modulus, units):
            expected = set(units)
            for kernel in kernels:
                if subgroup <= kernel:
                    expected &= kernel
            period = sum((powers[i] for i in subgroup), zero)
            actual = {
                a for a in units
                if sum((powers[i * a % modulus] for i in subgroup), zero) == period
            }
            assert actual == expected, (modulus, subgroup)
            checked += 1
    print("Gaussian period subgroups", checked)


if __name__ == "__main__":
    verify_rational_dickson()
    verify_finite_dickson()
    verify_gaussian_periods()
