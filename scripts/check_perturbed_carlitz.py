#!/usr/bin/env python3
"""Independent finite checks for monomial perturbations of Carlitz polynomials.

The integer recurrence reconstructs all coefficients. Descent enumeration
provides a separate check through n=8. The mixed initial forms are computed
by substituting in those coefficients. Sample p-adic lifts use the original
integer polynomials, not just their residual quadratics. The last check
computes a Sylvester determinant over the dual numbers at finite-field points.
These calculations check the proof in bounded ranges. They are not the
argument for all indices, exponents and algebraic-integer coefficients.

Run with Python 3.9 or later. Only the standard library is needed.
From the repository root, python scripts/check_perturbed_carlitz.py prints
the counts. Add --output perturbed_carlitz.json for the full witness data.
"""

import argparse
from collections import Counter
from itertools import permutations
import json
from math import comb, factorial, gcd, isqrt
from pathlib import Path


def check(value, *context):
    if not value:
        raise AssertionError(context)


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def valuation(a, p):
    check(a, "zero valuation input", p)
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def rows(bound):
    row = [[1]]
    for n in range(2, bound + 1):
        target = [[0] * (n*k - k*(k+1)//2 + 1) for k in range(n)]
        for k, poly in enumerate(row):
            for d, c in enumerate(poly):
                if c:
                    for t in range(k+1):
                        target[k][d+t] += c
                    for t in range(k+1, n):
                        target[k+1][d+t] += c
        row = target
        if n >= 3:
            yield n, row


def check_coefficients(n, row, count):
    D, N = n-1, comb(n, 2)
    check(sum(map(sum, row)) == factorial(n), "mass", n)
    for k, poly in enumerate(row):
        e = comb(k+1, 2)
        top = n*k - e
        check(not any(poly[:e]) and poly[e] == comb(D, k), "low", n, k)
        check(len(poly) == top+1 and poly[top] == comb(D, k), "high", n, k)
        check(poly[e:] == poly[e:][::-1], "symmetry", n, k)
        check(row[D-k][e+N-n*k:] == poly[e:], "reciprocity", n, k)
        count["coefficient_polynomials"] += 1
    if n <= 8:
        reference = Counter()
        for perm in permutations(range(n)):
            desc = [i for i in range(1, n) if perm[i-1] > perm[i]]
            reference[len(desc), sum(desc)] += 1
        actual = {(k, d): c for k, poly in enumerate(row)
                  for d, c in enumerate(poly) if c}
        check(reference == actual, "permutation enumeration", n)
        count["permutations"] += factorial(n)


def exponents(n, j):
    D, N = n-1, comb(n, 2)
    check(gcd(j, D) == 1, "noncoprime label", n, j)
    lower = max(j*D, N-D+j)
    # gcd(j,D-j)=1 ensures infinitely many admissible exponents.
    for S in range(lower+1, lower+2*j*(D-j)+1):
        if gcd(j, S) == gcd(D-j, S-N) == 1:
            yield S


def check_infinity(n, row, j, S, count):
    D, N = n-1, comb(n, 2)
    points = [len(poly)-1 for poly in row]
    check(points[j] < S, "leading term", n, j, S)
    points[j] = S
    check(all(j * points[k] < S*k for k in range(1, j)),
          "left edge", n, j, S)
    check(all((D-j)*points[k] < S*(D-k) + N*(k-j) for k in range(j+1, D)),
          "right edge", n, j, S)
    check(gcd(j, S) == gcd(D-j, S-N) == gcd(j, D-j) == 1,
          "cycle lengths", n, j, S)
    count["two_edge_polygons"] += 1


def mixed_polynomial(row, p, i, mirror=False, full=False):
    """Return V q^(binom(i,2)-1) C_n(q^(-i) U,q) at q=pV.

    For mirror=True replace U by U^(-1) and multiply by U^D.
    Keys are (power of U, power of V). Terms are derived separately
    from the actual polynomial, including the two powers with q^(-1).
    """
    D = len(row)-1
    out = {}
    for k, poly in enumerate(row):
        for d, c in enumerate(poly):
            if not c:
                continue
            power = d-i*k+comb(i, 2)-1
            u = D-k if mirror else k
            check(power >= -1, "pole order", D, i, k, d)
            if power == -1:
                check(c % p == 0, "nonintegral coefficient", D, i, k, d, p)
                value = c//p
            elif full:
                value = c * p**power
            elif power == 0:
                value = c
            else:
                continue
            if not full:
                value %= p
            if value:
                out[u, power+1] = value
    return out


def check_mixed(n, row, p, count):
    r, a, b = n-p, n-p+1, p-1
    left = mixed_polynomial(row, p, a)
    right = mixed_polynomial(row, p, b, mirror=True)
    form = {(r-1, 1): 1, (r, 0): pow(r, -1, p), (r, 1): p-1,
            (r+1, 0): (-pow(r*(r+1), -1, p)) % p}
    check(left == right == form, "mixed initial forms", n, p, left, right)
    # After removing U^(r-1), the discriminant as a polynomial in V
    # has constant term 1/r^2, leading coefficient 1 and linear term L.
    L = (-2*form[r, 0] - 4*form[r+1, 0]) % p
    constant = form[r, 0]**2 % p
    check(constant and (L*L-4*constant) % p, "discriminant", n, p)
    check((form[r, 0]**2 + L*form[r, 0] + constant) % p,
          "boundary cancellation at a double root", n, p)
    # Compute the actual Gauss heights before evaluating V at the branch.
    heights = []
    for k, poly in enumerate(row):
        height = min(d+valuation(c, p) for d, c in enumerate(poly) if c)
        heights.append(height)
        terms = [(d, (c//p**(height-d)) % p) for d, c in enumerate(poly)
                 if c and d <= height and d+valuation(c, p) == height]
        if k in (r, p-1):
            check(len(terms) == 2 and terms[1][0] == terms[0][0]+1
                  and (terms[0][1] + form[r, 0]*terms[1][1]) % p == 0,
                  "cancellation locus", n, p, k)
        else:
            check(len(terms) == 1, "unexpected cancellation", n, p, k)
    slopes = [y-x for x, y in zip(heights, heights[1:])]
    repeats = [i for i in range(1, n-1) if slopes[i-1] == slopes[i]]
    check(slopes == sorted(slopes) and repeats == [r, p-1],
          "slope collisions", n, p, slopes)
    for j in range(1, n-1):
        if gcd(j, n-1) != 1:
            continue
        S = next(exponents(n, j))
        check(S > heights[j], "perturbation changes slopes", n, p, j, S)
        ea, eb = (S-i*j+comb(i, 2)-1 for i in (a, b))
        check(min(ea, eb) > 0 and ea != eb, "separation", n, p, j, S)
        count["mixed_exponent_pairs"] += 1
    count["mixed_prime_pairs"] += 1
    count["mixed_initial_forms"] += 2
    return [v for v in range(1, p) if (v*v+L*v+constant) % p == 0]


def check_five(row, count):
    # q=9V and T=3^(-5)U, with overall multiplier 3^3.
    heights, form = [], {}
    for k, poly in enumerate(row):
        heights.append(min(2*d+valuation(c, 3) for d, c in enumerate(poly) if c))
        for d, c in enumerate(poly):
            if c:
                shift = 3+2*d-5*k
                check(shift+valuation(c, 3) >= 0, "n=5 integral form")
                value = c*3**shift if shift >= 0 else c//3**(-shift)
                if value % 3:
                    form[k, d] = value % 3
    check(heights == [0, 2, 7, 12, 20], "n=5 heights", heights)
    check(form == {(1, 1): 1, (2, 3): 2, (3, 6): 1}, "n=5 form", form)
    f, fu, fv, fuu, _ = derivatives(form, 2, 1, 3)
    check(f == fu == 0 and fv*fuu % 3, "n=5 transverse double root")
    for j in (1, 3):
        S = next(exponents(5, j))
        check(2*S > heights[j] and 3+2*S-5*j > 0, "n=5 perturbation", j)
    count["five_central_crossings"] += 1


def derivatives(poly, u, v, modulus):
    """Evaluate F, F_U, F_V, F_UU and F_UV on the unit torus."""
    up, vp = {0: 1}, {0: 1}
    f = fu = fv = fuu = fuv = 0
    for (k, l), c in poly.items():
        if k not in up:
            up[k] = pow(u, k, modulus)
        if l not in vp:
            vp[l] = pow(v, l, modulus)
        z = c * up[k] * vp[l] % modulus
        f += z
        fu += k*z
        fv += l*z
        fuu += k*(k-1)*z
        fuv += k*l*z
    iu, iv = pow(u, -1, modulus), pow(v, -1, modulus)
    return tuple(x % modulus for x in (f, fu*iu, fv*iv, fuu*iu*iu, fuv*iu*iv))


def lift_double(poly, u, v, p, digits):
    f, fu, fv, fuu, _ = derivatives(poly, u, v, p)
    check(f == fu == 0 and fv*fuu % p, "nonsingular lifting input", p, u, v)
    precision = 1
    while precision < digits:
        precision = min(2*precision, digits)
        modulus = p**precision
        f, fu, fv, fuu, fuv = derivatives(poly, u, v, modulus)
        inv = pow(fu*fuv-fv*fuu, -1, modulus)
        u = (u - inv*(f*fuv-fu*fv)) % modulus
        v = (v - inv*(fu*fu-fuu*f)) % modulus
    check(derivatives(poly, u, v, p**digits)[:2] == (0, 0), "lift output", p)
    return v


def check_lifts(n, row, p, v, count):
    r = n-p
    u = (1-r*v)*(r+1)*pow(2, -1, p) % p
    a, b = r+1, p-1
    original = mixed_polynomial(row, p, a, full=True)
    check(original == mixed_polynomial(row, p, b, mirror=True, full=True),
          "full mirror", n, p)
    for j in range(1, n-1):
        if gcd(j, n-1) != 1:
            continue
        S = next(exponents(n, j))
        c = -p if j % 2 else 1
        orders = [S-i*j+comb(i, 2)-1 for i in (a, b)]
        digits = max(orders) + valuation(c, p) + 2
        v0 = lift_double(original, u, v, p, digits)
        values = []
        for k, e in zip((j, n-1-j), orders):
            tilted = original.copy()
            key = k, e+1
            tilted[key] = tilted.get(key, 0) + c*p**e
            vv = lift_double(tilted, u, v, p, digits)
            check(valuation(vv-v0, p) == e+valuation(c, p),
                  "individual shift", n, p, j, S, k)
            values.append(vv)
        check(valuation(values[0]-values[1], p) == min(orders)+valuation(c, p),
              "mirror separation", n, p, j, S)
        count["lifted_branch_pairs"] += 1


def dual_resultant_at_zero(poly, derivative, p):
    """Return d/dq Res_T(P,P_T) at a singular point or None otherwise.

    Use two Sylvester matrices, for the value and the first q derivative.
    Apply the same constant row and column operations to each. At a
    corank-one value the only contributing cofactor is the last diagonal
    one. The derivative is zero when the corank is at least two.
    """
    D = len(poly)-1
    size = 2*D-1

    def sylvester(a):
        f = a[::-1]
        g = [(D-i)*c % p for i, c in enumerate(f[:-1])]
        return ([[0]*i+f+[0]*(D-2-i) for i in range(D-1)] +
                [[0]*i+g+[0]*(D-1-i) for i in range(D)])

    value, jet = sylvester(poly), sylvester(derivative)
    multiplier = 1
    for i in range(size):
        pivot = next(((r, c) for c in range(i, size)
                      for r in range(i, size) if value[r][c]), None)
        if pivot is None:
            return (multiplier * jet[i][i] % p) if i == size-1 else 0
        r, c = pivot
        if r != i:
            multiplier = -multiplier
            for mat in (value, jet):
                mat[i], mat[r] = mat[r], mat[i]
        if c != i:
            multiplier = -multiplier
            for mat in (value, jet):
                for line in mat:
                    line[i], line[c] = line[c], line[i]
        multiplier = multiplier * value[i][i] % p
        inv = pow(value[i][i], -1, p)
        for r in range(i+1, size):
            z = value[r][i] * inv % p
            if z:
                for mat in (value, jet):
                    for c in range(size):
                        mat[r][c] = (mat[r][c] - z*mat[i][c]) % p
        for c in range(i+1, size):
            z = value[i][c] * inv % p
            if z:
                # The value matrix has zeros above and below this pivot.
                value[i][c] = 0
                for r in range(size):
                    jet[r][c] = (jet[r][c] - z*jet[r][i]) % p
    return None


def mod_gcd_degree(a, p):
    b = [i*a[i] % p for i in range(1, len(a))]
    while b:
        inv = pow(b[-1], -1, p)
        while len(a) >= len(b):
            z = a[-1] * inv % p
            for i in range(1, len(b)+1):
                a[-i] = (a[-i]-z*b[-i]) % p
            while a and not a[-1]:
                a.pop()
        a, b = b, a
    return len(a)-1


def branch_witness(n, row, j, S, c):
    D = n-1
    for p in range(n+1, 251):
        if not prime(p) or not c % p:
            continue
        for q in range(1, p):
            f, fq = [], []
            for coeffs in row:
                a = b = 0
                for z in reversed(coeffs):
                    a, b = (q*a+z) % p, (q*b+a) % p
                f.append(a)
                fq.append(b)
            f[j] = (f[j]+c*pow(q, S, p)) % p
            fq[j] = (fq[j]+c*S*pow(q, S-1, p)) % p
            if mod_gcd_degree(f.copy(), p) != 1:
                continue
            slope = dual_resultant_at_zero(f, fq, p)
            check(slope is not None, "Sylvester sign check", n, j, p, q)
            if slope:
                slope = (-1)**comb(D, 2) * slope * pow(f[-1], -1, p) % p
                return dict(n=n, j=j, S=S, c=c, prime=p, q=q,
                            discriminant=0, discriminant_q=slope)
    raise AssertionError(("missing modular simple branch", n, j, S, c))


def run():
    count, samples, witnesses, small_primes = Counter(), [], [], {}
    for n, row in rows(40):
        check_coefficients(n, row, count)
        for j in range(1, n-1):
            if gcd(j, n-1) != 1:
                continue
            sequence = exponents(n, j)
            S, next_s = next(sequence), next(sequence)
            for s in (S, next_s):
                check_infinity(n, row, j, s, count)
            if n <= 14:
                c = -3 if j % 2 else 5
                witnesses.append(branch_witness(n, row, j, S, c))
        if n == 5:
            check_five(row, count)
        if n >= 6:
            m = (n-1)//2
            primes = [p for p in range(n-m+1, n) if prime(p)]
            check(primes, "missing prime", n)
            if n <= 12:
                small_primes[n] = primes
            for p in primes:
                roots = check_mixed(n, row, p, count)
                if roots and n <= 14:
                    for v in roots:
                        check_lifts(n, row, p, v, count)
                    samples.append(dict(n=n, p=p, residues=roots))
    count["simple_discriminant_zeros"] = len(witnesses)
    return dict(counts=dict(count), mixed_examples=samples,
                small_primes=small_primes, discriminant_witnesses=witnesses)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write complete JSON witnesses")
    options = parser.parse_args()
    result = run()
    if options.output:
        options.output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result["counts"], sort_keys=True))
