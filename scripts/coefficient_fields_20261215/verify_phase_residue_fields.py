#!/usr/bin/env python3
"""Exhaustive support-lemma checks with nontrivial residue involutions.

Enumerate every polynomial of degree r(N-1), with nonzero endpoints and weight
at most N, over GF(4) for N=2,4 and GF(9) for N=3, with r=1,2,3. Use the
nontrivial involution x -> x^p. The unbounded result has its written proof;
no infinite conclusion is inferred from these finite tests.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError("Run this verifier without -O or -OO.")

from itertools import combinations, product
import json
from math import comb


class QuadraticField:
    """a+p*b denotes a+b*z, where z^2=s+t*z in GF(p^2)."""

    def __init__(self, p: int, s: int, t: int):
        self.p, self.s, self.t, self.size = p, s % p, t % p, p * p
        self.add = [[self._add(a, b) for b in range(self.size)] for a in range(self.size)]
        self.mul = [[self._mul(a, b) for b in range(self.size)] for a in range(self.size)]
        self.sigma = [self.power(a, p) for a in range(self.size)]

    def _add(self, a: int, b: int) -> int:
        p = self.p
        return (a % p + b % p) % p + p * ((a // p + b // p) % p)

    def _mul(self, a: int, b: int) -> int:
        p = self.p
        a0, a1, b0, b1 = a % p, a // p, b % p, b // p
        return ((a0 * b0 + self.s * a1 * b1) % p +
                p * ((a0 * b1 + a1 * b0 + self.t * a1 * b1) % p))

    def power(self, a: int, n: int) -> int:
        result = 1
        while n:
            if n & 1:
                result = self.mul[result][a]
            a = self.mul[a][a]
            n >>= 1
        return result

    def verify_arithmetic(self) -> None:
        q, add, mul, sigma = self.size, self.add, self.mul, self.sigma
        assert sigma[self.p] != self.p, "the residue involution must be nontrivial"
        for a in range(q):
            assert sigma[sigma[a]] == a and self.power(a, q) == a
            if a:
                assert self.power(a, q - 1) == 1
            for b in range(q):
                assert add[a][b] == add[b][a] and mul[a][b] == mul[b][a]
                assert sigma[add[a][b]] == add[sigma[a]][sigma[b]]
                assert sigma[mul[a][b]] == mul[sigma[a]][sigma[b]]
                for c in range(q):
                    assert mul[a][add[b][c]] == add[mul[a][b]][mul[a][c]]
                    assert mul[mul[a][b]][c] == mul[a][mul[b][c]]


def multiply(a: tuple[int, ...] | list[int], b: tuple[int, ...] | list[int], field: QuadraticField) -> tuple[int, ...]:
    out = [0] * (len(a) + len(b) - 1)
    add, mul = field.add, field.mul
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] = add[out[i + j]][mul[x][y]]
    return tuple(out)


def polynomial_power(a: list[int], n: int, field: QuadraticField) -> tuple[int, ...]:
    out = (1,)
    for _ in range(n):
        out = multiply(out, a, field)
    return out


def check_case(field: QuadraticField, length: int, r: int) -> dict:
    degree = r * (length - 1)
    base = [field.p - 1] + [0] * (r - 1) + [1]
    target = polynomial_power(base, 2 * (length - 1), field)
    nonzero = tuple(range(1, field.size))
    norm_one = tuple(c for c in nonzero if field.mul[c][field.sigma[c]] == 1)
    assert len(norm_one) == field.p + 1
    expected = set()
    for scalar in norm_one:
        g = [0] * (degree + 1)
        for j in range(length):
            g[r * j] = scalar
        expected.add(tuple(g))
    solutions, candidates = set(), 0
    for weight in range(2, min(length, degree + 1) + 1):
        for interior in combinations(range(1, degree), weight - 2):
            support = (0,) + interior + (degree,)
            for coefficients in product(nonzero, repeat=weight):
                candidates += 1
                g = [0] * (degree + 1)
                for exponent, coefficient in zip(support, coefficients):
                    g[exponent] = coefficient
                dagger = tuple(field.sigma[value] for value in reversed(g))
                if multiply(g, dagger, field) == target:
                    solutions.add(tuple(g))
    expected_count = sum(comb(degree - 1, weight - 2) * (field.size - 1) ** weight
                         for weight in range(2, min(length, degree + 1) + 1))
    assert candidates == expected_count
    assert solutions == expected, (field.size, length, r, solutions - expected, expected - solutions)
    assert any(c >= field.p for c in norm_one), "non-prime-field solutions must be exercised"
    return {"field_size": field.size, "characteristic": field.p, "length": length,
            "input_power": r, "degree": degree, "candidates": candidates,
            "solutions": len(solutions), "norm_one_scalars": list(norm_one),
            "all_solutions_are_scalar_grids": True}


def verify() -> dict:
    # z^2+z+1 over GF(2), and z^2+1 over GF(3), are irreducible.
    fields = (QuadraticField(2, 1, 1), QuadraticField(3, -1, 0))
    cases = []
    for field in fields:
        field.verify_arithmetic()
        for length in ((2, 4) if field.p == 2 else (3,)):
            for r in (1, 2, 3):
                cases.append(check_case(field, length, r))
    return {"arithmetic": "Exact quadratic finite fields; exhaustive coefficient/support enumeration.",
            "involution": "Nontrivial Frobenius x -> x^p on GF(p^2).",
            "cases": cases, "case_count": len(cases),
            "total_candidates": sum(c["candidates"] for c in cases),
            "total_solutions": sum(c["solutions"] for c in cases),
            "checks_passed": True,
            "scope": "Finite residue-involution tests supporting the written uniform support lemma."}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
