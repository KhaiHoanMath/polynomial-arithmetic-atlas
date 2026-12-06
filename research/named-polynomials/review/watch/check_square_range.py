"""Verify all square degrees up to a prescribed square root, using python-flint."""
from argparse import ArgumentParser

from flint import fmpz
from check_logarithms import dyadic_unit, odd_unit


def check_square_range(limit):
    assert limit >= 5
    # Even square roots, plus 1, use published results.  Treat 25 with p=7
    # so every odd square above 1 has a unit witness for m X(m) as well.
    counts = {'published': limit // 2 + 1, 'dyadic': 0, 'two_terms': 0, 'p7_at_25': 1}
    assert odd_unit(25, 7) == 5
    farthest = 0
    for root in range(3, limit + 1, 2):
        n = root ** 2
        if root == 5:
            continue
        if dyadic_unit(n) != 1:
            counts['dyadic'] += 1
            continue
        # Ascending candidates in n/3 < p < n/2.  Since n is square, the
        # Legendre symbol of n is 1 whenever p does not divide root.
        low = n // 3 + 1
        p = low | 1
        while 2 * p < n:
            if p >= 5 and root % p and fmpz(p).is_prime():
                residue = 3 * (pow(2, n, p) + 1) % p
                if fmpz(residue).jacobi(p) == -1:
                    counts['two_terms'] += 1
                    farthest = max(farthest, p - low)
                    break
            p += 2
        else:
            raise AssertionError(f'No square-class witness found at {n}')
    assert sum(counts.values()) == limit
    print(f'All {limit} positive square degrees through {limit ** 2} verified.', flush=True)
    print(counts, f'Largest offset above floor(n/3)+1 was {farthest}.', flush=True)


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('maximum_root', type=int, nargs='?', default=100_000_000)
    check_square_range(parser.parse_args().maximum_root)
