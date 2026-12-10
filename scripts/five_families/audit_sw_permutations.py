"""Check the two finite derangement reductions straight from the statistics.

No Gaussian binomial coefficients or generating functions are used.
Run with Python 3.10 or later. Only the standard library is needed.
"""
from math import comb
from collections import defaultdict

def derangement_at_minus_one(n):
    # State = (set of used letters, last letter, excedances).
    # The value is the sum of (-1)^(major index - excedances).
    all_letters = (1 << n) - 1
    dp = {(0, 0, 0): 1}
    for i in range(1, n + 1):
        nxt = defaultdict(int)
        for (mask, last, e), weight in dp.items():
            if not weight:
                continue
            choices = all_letters & ~(mask | (1 << (i-1)))
            while choices:
                bit = choices & -choices
                j = bit.bit_length()
                choices ^= bit
                sign = -1 if ((i-1)*(last > j) - (j > i)) % 2 else 1
                nxt[mask | bit, j, e+(j > i)] += sign * weight
        dp = nxt
    coefficients = [0]*(n+1)
    for (mask, last, e), value in dp.items():
        assert mask == all_letters
        coefficients[e] += value
    return coefficients

def check(n, prime, expected):
    # If m=(n-3)/2 then J_n(T,-1)=T(1+T) T^m P((1+T)^2/T,-1).
    j = derangement_at_minus_one(n)
    assert n % 2 and len(expected) == (n-1)//2
    recovered = [0]*(n+1)
    for i, c in enumerate(expected):
        for k in range(n-1-2*i):
            recovered[1+i+k] += c * comb(n-2-2*i, k)
    assert all((x-y) % prime == 0 for x,y in zip(recovered,j))
    # A reducible cubic or quintic has a monic factor of degree <=2.
    max_degree = (len(expected)-1)//2
    for d in range(1,max_degree+1):
        for value in range(prime**d):
            divisor = [1] + [(value // prime**i) % prime for i in range(d)]
            r = expected[:]
            for i in range(len(r)-d):
                v = r[i]
                for k,c in enumerate(divisor):
                    r[i+k] = (r[i+k] - v*c) % prime
            assert any(r)
    print(n, j, "irreducible trace reduction at", prime)

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to run this check.")
    check(9, 3, [1,1,-1,1])
    check(13, 5, [1,-1,1,1,0,1])
