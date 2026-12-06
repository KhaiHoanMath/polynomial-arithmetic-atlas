"""Verify discriminant squareclasses of the reduced Cauchy--Mirimanoff family."""
import argparse
from math import isqrt


def primes(bound):
    sieve = bytearray([1]) * (bound + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(bound) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((bound-p*p)//p + 1)
    return [p for p in range(3, bound+1) if sieve[p]]


def check(bound, cyclotomic=False):
    tests = []
    for p in primes(2000):
        nonsquares = set(range(1,p)) - {(a*a) % p for a in range(1,p)}
        powers = [pow(2,j,p) for j in range(p-1)]
        tests.append((p, powers, nonsquares))
    summary = {'negative':0, 'dyadic':0, 'odd_residue':0, 'exact_integer':0}
    max_prime = 0
    for n in range(9, bound + 1, 2):
        m, b = divmod((n-3)//2, 3)
        if m % 2 and not cyclotomic:
            summary['negative'] += 1
            continue
        scales = (n, 3*n) if cyclotomic else (n*3**b,)
        for scale in scales:
            if scale % 8 != 7:
                summary['dyadic'] += 1
                continue
            for p, powers, nonsquares in tests:
                if scale*(powers[(n-1)%(p-1)]-1) % p in nonsquares:
                    summary['odd_residue'] += 1
                    max_prime = max(max_prime,p)
                    break
            else:
                value = scale*((1 << (n-1))-1)
                if isqrt(value)**2 == value:
                    raise ArithmeticError(f'Square found at index {n}, scale {scale}.')
                summary['exact_integer'] += 1
    print(f'Checked every odd index 9 <= n <= {bound}.')
    print(summary)
    print('Largest odd residue witness', max_prime)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bound', type=int)
    parser.add_argument('--cyclotomic', action='store_true',
                        help='exclude every squareclass in {1,-1,3,-3}')
    args = parser.parse_args()
    check(args.bound, args.cyclotomic)
