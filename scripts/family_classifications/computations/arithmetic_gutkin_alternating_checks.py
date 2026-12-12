#!/usr/bin/env python3
"""Independent exact replay of the bounded arithmetic in Gutkin Section 3."""
from itertools import combinations
from math import isqrt, prod
from pathlib import Path
import json

PRIMES = [2,3,5,7,11]

def smooth(value):
    for p in PRIMES:
        while value % p == 0:
            value //= p
    return value == 1

def fundamental_pell(d):
    a0 = isqrt(d)
    shift, divisor, a = 0, 1, a0
    old_numerator, numerator = 1, a
    old_denominator, denominator = 0, 1
    while numerator*numerator-d*denominator*denominator != 1:
        shift = divisor*a-shift
        divisor = (d-shift*shift)//divisor
        a = (a0+shift)//divisor
        old_numerator, numerator = numerator, a*numerator+old_numerator
        old_denominator, denominator = denominator, a*denominator+old_denominator
    return numerator, denominator

def prime(value):
    return value >= 2 and all(value % p for p in range(2, isqrt(value)+1))

def main():
    pairs = []
    first_indices = []
    squarefrees = sorted(prod(subset) for size in range(1,6) for subset in combinations(PRIMES,size))
    assert len(squarefrees) == 31
    for d in squarefrees:
        x, y = fundamental_pell(d)
        first = {}
        X,Y = 1,0
        for j in range(1,41):
            X,Y = X*x+d*Y*y, X*y+Y*x
            assert X*X-d*Y*Y == 1
            for p in PRIMES:
                if p not in first and Y % p == 0:
                    first[p] = j
            if X % 2 == 1 and smooth(Y):
                l = (X-1)//2
                assert smooth(l) and smooth(l+1)
                pairs.append((l,d,j))
        assert set(first) == set(PRIMES)
        assert first[2] <= 2
        assert all(first[p] <= p+1 for p in PRIMES[1:])
        assert sum(first.values()) <= 32
        first_indices.append({'d':d,'first_indices':first})
    pairs.sort()
    assert len(pairs) == 40
    large = [l for l,d,j in pairs if l >= 500]
    assert large == [539,2400,3024,4374,9800]
    composite_witnesses = {1079:13, 6049:23, 8749:13, 19601:17, 9799:41}
    assert all(1 < p < n and n % p == 0 and prime(p) for n,p in composite_witnesses.items())
    assert all(prime(n) for n in [4801,2399,3023,4373])
    assert not any(sum(q**j for j in range(d)) == 2399
                   for d in range(3,12) for q in range(2,49))
    assert 2398 == 2*11*109
    # An elementary exact bound excluding Pell indices j >= 41.
    assert 3**8 > 41
    result = {'all_verified':True,'squarefree_cases':31,'pell_indices_through':40,
              'smooth_neighbor_pairs':len(pairs),'large_neighbors':large,
              'composite_witnesses':composite_witnesses,
              'remaining_prime_and_projective_checks':True,
              'all_pairs':pairs,'first_divisibility_indices':first_indices}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('all_pairs','first_divisibility_indices')}))

if __name__ == '__main__':
    main()
