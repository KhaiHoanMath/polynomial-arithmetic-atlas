"""Sieve for a square discriminant in degree 13.
The square class of 13! is 3003. All primes greater than 13 occur
to even order in any single member of the length-12 interval.
"""
from itertools import product
from math import gcd, isqrt, prod

PRIMES = (2, 3, 5, 7, 11, 13)
COEFFICIENTS = [prod(p**e for p,e in zip(PRIMES,row))
                for row in product((0,1), repeat=len(PRIMES))]
MODULI = (64, 9, 25, 49, 121, 169)


def test():
    if not __debug__:
        raise RuntimeError("Use plain Python with assertions enabled")
    prefixes = [()]
    counts = []
    for j in range(12):
        candidates = []
        for row in prefixes:
            for a in COEFFICIENTS:
                if any((j-i) % gcd(a,b) != 0 for i,b in enumerate(row)):
                    continue
                if a in row[-2:]:
                    continue
                candidates.append(row+(a,))
        prefixes = candidates
        for q in MODULI:
            W = {a: {a*i*i % q for i in range(q)} for a in COEFFICIENTS}
            prefixes = [row for row in prefixes if any(
                        all((x+i) % q in W[a] for i,a in enumerate(row))
                        for x in W[row[0]])]
        print(j+1, len(prefixes))
        counts.append(len(prefixes))
    assert counts == [64,117,92,78,75,73,72,71,70,69,68,67]
    rows = [row for row in prefixes
            if isqrt(3003*prod(row))**2 == 3003*prod(row)]
    print(len(rows), rows)
    assert set(rows) == {(39,1,2,3,1,5,6,7,2,1,10,11),
                         (2,3,1,5,6,7,2,1,10,11,3,13)}
    print("Degree 13 discriminant sieve passed.")


if __name__ == '__main__':
    test()
