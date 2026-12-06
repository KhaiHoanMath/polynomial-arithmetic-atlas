"""The finite range in the prime-clique windmill theorem, using exact integers."""
from math import isqrt

def check(limit=279):
    cases = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        for m in range(2, limit + 1):
            gamma = p * m**m + (m - 1)**(m - 1)
            while gamma % p == 0:
                gamma //= p
            assert isqrt(gamma)**2 != gamma, (p, m)
            cases += 1
    print(f"{cases} nonsquare integers verified")

if __name__ == "__main__":
    check()
