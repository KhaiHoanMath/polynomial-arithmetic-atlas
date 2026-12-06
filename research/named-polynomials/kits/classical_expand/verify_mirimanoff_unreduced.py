"""Determine whether the discarded cubic roots enlarge the full wreath-product field."""
import argparse
import json
from math import isqrt
from flint import fmpz_poly, nmod_poly
from verify_mirimanoff import primes, quotient


def parameters(n):
    h, critical = quotient(n)
    m = len(h) - 1
    b = (n - 3*(n % 2))//2 - 3*m
    return h, (-1)**m * critical * h[-1], b


def square_mod(x, q):
    return pow(int(x) % q, (q - 1)//2, q) == 1


def witness(h, total_disc, q):
    return (q >= 5 and q % 3 == 2 and h[-1] % q
            and square_mod(total_disc, q)
            and square_mod(nmod_poly(h, q).discriminant(), q))


def rational_square(x):
    return x >= 0 and isqrt(x)**2 == x


def search(n):
    h, total_disc, b = parameters(n)
    if not b:
        return [n, 'no removed cubic roots']
    for q in primes(2000):
        if witness(h, total_disc, q):
            return [n, q]
    disc = int(fmpz_poly(h).discriminant())
    for name, x in [('total', total_disc), ('quotient', disc), ('both', total_disc*disc)]:
        if rational_square(-3*x):
            return [n, name]
    raise ArithmeticError(f'No witness found within the search bound for {n}')


def verify(records, bound):
    assert [r[0] for r in records] == [n for n in range(6, bound+1) if n != 7]
    for n, result in records:
        h, total_disc, b = parameters(n)
        if not b:
            assert result == 'no removed cubic roots'
        elif isinstance(result, int):
            assert result in primes(result) and witness(h, total_disc, result)
        else:
            disc = int(fmpz_poly(h).discriminant())
            values = {'total': total_disc, 'quotient': disc, 'both': total_disc*disc}
            assert result in values and rational_square(-3*values[result])


def main():
    if not __debug__:
        raise RuntimeError('Run without -O or -OO.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['search','verify'])
    parser.add_argument('file')
    parser.add_argument('--bound', type=int, required=True)
    args = parser.parse_args()
    if args.action == 'search':
        records = []
        for n in range(6, args.bound+1):
            if n != 7:
                records.append(search(n))
        with open(args.file, 'w') as target:
            json.dump(records,target,indent=1)
    else:
        with open(args.file) as data:
            records = json.load(data)
    verify(records, args.bound)
    print(f'Verified {len(records)} unreduced-polynomial records.')
    print('Cyclotomic-field containment exceptions:',[r for r in records if r[1] in ('total','quotient','both')])


if __name__ == '__main__':
    main()
