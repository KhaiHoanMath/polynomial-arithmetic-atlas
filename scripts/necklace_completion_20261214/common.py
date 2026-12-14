"""Elementary integer data for the complete 2pq necklace theorem."""
from __future__ import annotations
from math import gcd, isqrt


def primes_up_to(limit: int) -> list[int]:
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[:2] = b'\x00\x00'
    for d in range(2, isqrt(limit) + 1):
        if sieve[d]:
            sieve[d*d:limit+1:d] = b'\x00' * ((limit-d*d)//d+1)
    return [d for d in range(2, limit+1) if sieve[d]]


def is_prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def terms(p: int, q: int) -> list[tuple[int, int]]:
    """The eight nonzero terms (exponent, coefficient) of P_(2pq)."""
    assert p > q >= 5 and is_prime(p) and is_prime(q)
    return [(1,-1),(2,1),(q,1),(2*q,-1),(p,1),(2*p,-1),
            (p*q,-1),(2*p*q,1)]


def core_coefficients(p: int, q: int) -> list[int]:
    """P_(2pq)/X, before cyclotomic division."""
    result = [0] * (2*p*q)
    for exponent, coefficient in terms(p,q):
        result[exponent-1] = coefficient
    return result


def known_cyclotomic_degree(p: int, q: int) -> int:
    """Degree of lcm(X^(p-1)-1, X^(q-1)-1, Phi_6)."""
    return p+q-2-gcd(p-1,q-1)+2*int(p % 3 == q % 3 == 2)


def support_collides(p: int, q: int) -> bool:
    exponents = sorted(e for e,_ in terms(p,q))
    differences = [b-a for j,b in enumerate(exponents) for a in exponents[:j]]
    return len(set(differences)) != 28


def collision_pairs() -> list[tuple[int,int]]:
    primes = primes_up_to(4*127)
    return [(p,q) for q in primes if 5 <= q < 131
            for p in primes if q < p <= 4*q and support_collides(p,q)]
