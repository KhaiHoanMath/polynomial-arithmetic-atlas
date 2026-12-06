"""Concrete witnesses for the finite-place theorem, using integer and local arithmetic.

The modulus M obliges all listed odd places to be squares.  The binary window
does so at 2, and a prime outside the list proves the group is symmetric.
"""
from math import gcd, isqrt, lcm
from flint import nmod_poly
from check_logarithms import dyadic_unit, odd_unit, xy


def ceil_sqrt(x):
    return 1 + isqrt(x - 1)


def example(local_primes, q, witness):
    modulus = 2
    for prime in local_primes:
        if prime != 2:
            exponent = lcm(*range(1, prime - 1))
            modulus = lcm(modulus, prime * (prime ** exponent - 1))
    assert gcd(q, modulus) == 1 and witness > max(local_primes)
    assert pow(2, q, witness) == 1 and pow(3, (witness - 1)//2, witness) == witness - 1
    # s = 1 mod modulus and witness; s = 0 mod q.
    step = lcm(modulus, witness)
    initial = 1 + step * (-pow(step, -1, q) % q)
    step *= q
    power = witness
    while True:
        j = (2 * power).bit_length() - 1
        low = max(2 * power, 3 * (1 << j) // 2)
        high = min(3 * power, 7 * (1 << j) // 4)
        start = ceil_sqrt(low)
        root = start + (initial - start) % step
        if root * root < high:
            n = root * root
            assert n % modulus == 1 and dyadic_unit(n) == 1
            for prime in local_primes:
                if prime != 2:
                    assert pow(odd_unit(n, prime), (prime - 1)//2, prime) == 1
            assert pow(odd_unit(n, witness), (witness - 1)//2, witness) == witness - 1
            return root
        power *= witness


def rational_residue(value, prime):
    return value.numerator * pow(value.denominator, -1, prime) % prime


def check_ramified_squares():
    cases = [(9, 11, 1), (9, 13, 1), (9, 17, 1), (9, 19, 1), (9, 37, 1),
             (25, 29, 1), (25, 31, 1), (25, 37, 1)]
    for m, prime, exponent in cases:
        r = prime ** (2 * exponent)
        n = m * r
        # Reduce every coefficient of r F_n separately, including its constant.
        polynomial = [r % prime]
        for j in range(1, n + 1):
            common = gcd(j, r)
            polynomial.append(r // common * pow(j // common, -1, prime) % prime)
        geosum = nmod_poly([1] * n, prime)
        actual = m * int(geosum.resultant(nmod_poly(polynomial, prime))) % prime
        x, y = xy(m)
        expected = m * pow(rational_residue(x, prime), r, prime)
        expected *= pow(rational_residue(y, prime), r - 1, prime)
        assert actual == expected % prime, (m, prime, actual, expected % prime)
    assert rational_residue(xy(9)[0], 11) == 10
    assert rational_residue(7 ** 24 * 25 * xy(25)[0], 7) == 5
    print(f"Verified {len(cases)} full finite-field resultants at square degrees.")


if __name__ == '__main__':
    check_ramified_squares()
    assert dyadic_unit(49) == 1 and odd_unit(49, 3) == 1
    assert 3 * 49 * (pow(2, 49, 19) + 1) % 19 == 18
    for places, q, witness in [((2,3),7,127), ((2,3,5),11,89)]:
        root = example(places,q,witness)
        print(f"Degree {root}^2: square at {places}, nonsquare at {witness}.")
