"""Certify the windmill splitting group at every prime clique size for odd blades and blades one greater than a square."""
from argparse import ArgumentParser
from math import isqrt
from flint import fmpz, nmod_poly


def candidates(blades, a, b):
    """Candidates p when p b + a^2 is a square (and all primes at most blades)."""
    unitary_divisors = [1]
    for prime, exponent in fmpz(blades).factor():
        power = int(prime) ** (blades * int(exponent))
        if prime == 2:
            unitary_divisors = sorted({d * k for d in unitary_divisors for k in (2, power // 2)})
        else:
            unitary_divisors += [d * power for d in unitary_divisors]
    result = {prime for prime in range(3, blades + 1, 2) if fmpz(prime).is_prime()}
    for divisor in unitary_divisors:
        for other in (divisor - 2 * a, divisor + 2 * a):
            if other > 0 and divisor * other % b == 0:
                candidate = divisor * other // b
                if candidate > blades and candidate % 2:
                    result.add(candidate)
    return result


def transposition_prime(blades, candidate):
    for ell in range(3, 6000):
        if not fmpz(ell).is_prime():
            continue
        polynomial = nmod_poly([-candidate % ell] + [0] * (blades - 2) + [-1, 1], ell)
        factors = polynomial.factor()[1]
        if any(multiplicity != 1 for _, multiplicity in factors):
            continue
        even_degrees = [factor.degree() for factor, _ in factors if factor.degree() % 2 == 0]
        if even_degrees == [2]:
            return ell
    raise AssertionError(f'No transposition certificate for {(blades, candidate)}')


def verify(bound):
    assert bound >= 3
    count = witnesses = alternating = 0
    for blades in range(2, bound + 1):
        if blades % 2 == 0 and isqrt(blades - 1) ** 2 != blades - 1:
            continue
        a = isqrt((blades - 1) ** (blades - 1))
        b = blades ** blades
        for p in sorted(candidates(blades, a, b)):
            # Only a proof of compositeness discards a candidate. Every probable
            # prime receives a separate polynomial or integer-square-root check.
            if not fmpz(p).is_probable_prime():
                continue
            gamma = p * b + a * a
            if (blades - 1) % p == 0:
                assert gamma % p == 0
                gamma //= p
            if isqrt(gamma) ** 2 == gamma:
                if (blades, p) == (10, 2499980317):
                    assert fmpz(p).is_prime() and isqrt(gamma) == 4999980317
                    degrees = sorted((h.degree(), e) for h,e in
                                     nmod_poly([1] + [0] * 8 + [1,1], 2).factor()[1])
                    assert degrees == [(3, 1), (7, 1)]
                    alternating += 1
                    continue
                ell = transposition_prime(blades, p)
                print(f'm = {blades}, candidate {p}, witness prime {ell}', flush=True)
                witnesses += 1
        count += 1
    assert alternating == int(bound >= 10)
    print(f'All {count} supported blade counts in [2,{bound}] verified at every odd prime clique size; '
          f'{witnesses} extra transposition certificates and {alternating} alternating case.')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('maximum_blades', type=int, nargs='?', default=1001)
    verify(parser.parse_args().maximum_blades)
