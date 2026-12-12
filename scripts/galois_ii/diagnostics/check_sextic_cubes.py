"""Finite sextic cube levels for the odd-radical exclusion.
Requires python-flint. This check uses exact integer factorization.
"""
from flint import fmpz_poly

X = fmpz_poly([0, 1])


def main():
    count = 0
    for A in range(2, 4097):
        for c in (-A**3, A**3):
            for sign in (-1, 1):
                for d in (1, 3):
                    f = X**(6*d) + sign*X**d - c
                    factors = f.factor()[1]
                    if len(factors) != 1 or factors[0][1] != 1:
                        raise AssertionError((A, c, sign, d, factors))
                    count += 1
    print("Verified", count, "exact irreducibility tests at all signed cube levels with 2 <= A <= 4096.")


if __name__ == "__main__":
    main()
