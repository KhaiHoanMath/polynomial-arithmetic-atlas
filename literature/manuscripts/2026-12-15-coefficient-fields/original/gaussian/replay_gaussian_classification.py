#!/usr/bin/env python3
"""Exact, standard-library checks for the uniform Gaussian RS proof.

The finite-state witness proves the modulo-seven obstruction for every
remaining Mersenne level, not just a tested range. Rational irreducibility,
the reciprocal gcd, and phase descent are proved inputs in the manuscript.
"""
if not __debug__:
    raise RuntimeError("This verifier requires assertions; run Python without -O or -OO.")

from itertools import product
from pathlib import Path
import json


def mm(a, b):
    return [[sum(a[i][t] * b[t][j] for t in range(2)) % 7
             for j in range(2)] for i in range(2)]


def mv(a, b):
    return [sum(a[i][j] * b[j] for j in range(2)) % 7
            for i in range(2)]


def mpow(a, n):
    out = [[1, 0], [0, 1]]
    for _ in range(n):
        out = mm(out, a)
    return out


def ga(a, b):
    return a[0] + b[0], a[1] + b[1]


def gm(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def gc(a):
    return a[0], -a[1]


def pm(a, b):
    out = [(0, 0)] * (len(a) + len(b) - 1)
    for i, c in enumerate(a):
        for j, d in enumerate(b):
            out[i + j] = ga(out[i + j], gm(c, d))
    return out


def pd(a):
    return [gc(c) for c in reversed(a)]


def scale(a, c):
    return [gm(c, b) for b in a]


def rs(k):
    p = q = [1]
    for _ in range(k):
        p, q = p + q, p + [-a for a in q]
    return p, q


def integral(a):
    return [(x, 0) for x in a]


def state_step(state):
    # At level k: t=5^(2^k), u=2^k modulo seven.
    p, q, dp, dq, t, u = state
    derivative_term = u * t * 3 * q  # 5^(-1)=3 in F_7
    return ((p + t*q) % 7, (p - t*q) % 7,
            (dp + t*dq + derivative_term) % 7,
            (dp - t*dq - derivative_term) % 7,
            t*t % 7, 2*u % 7)


def main():
    T = [[3, 3], [6, 5]]
    U = [[1, 2], [6, 0]]
    J = [[0, 1], [0, 6]]
    jt, tj = mm(J, T), mm(T, J)
    assert all((4*jt[a][b] - tj[a][b] - 3*U[a][b]) % 7 == 0
               for a in range(2) for b in range(2))
    assert mpow(T, 3) == [[1, 5], [3, 2]]
    assert mpow(T, 4) == [[5, 0], [0, 5]]
    assert mv(mpow(T, 3), [6, 3]) == [0, 3]
    assert mv(mpow(T, 3), [5, 2]) == [1, 5]

    states = [(1, 1, 0, 0, 5, 1)]
    for _ in range(49):
        states.append(state_step(states[-1]))
    assert states[49] == states[1]
    # A deterministic recurrence and equal endpoint states certify the
    # period 48 for every k>=1; no probabilistic search is involved.
    witnesses = {}
    for k in (7, 15, 31):
        assert states[k][0] == 0 and states[k][2] != 0
        witnesses[k] = {'P': states[k][0], 'P_derivative': states[k][2]}
    assert pow(2, 4, 48) == 16
    assert 2*16 % 48 == 32 and 2*32 % 48 == 16
    # Therefore 2^b-1 is 15 or 31 mod 48 for every b>=4;
    # the remaining b=3 gives k=7.

    # Cross-check the symbolic closed derivative formula against the
    # autonomous recurrence, including its zero residue class.
    state = states[0]
    for k in range(200):
        if k % 8 == 7:
            h = (k - 7) // 8
            expected = pow(5, h, 7) * (1 + 3*pow(4, h, 7)) % 7
            assert state[0] == 0 and state[2] == expected
            assert (expected == 0) == (h % 3 == 2)
        state = state_step(state)

    one = (1, 0)
    Bp = [(0, 1), one, (-1, 0), one]
    Bm = [(0, -1), one, (-1, 0), one]
    Cp = [(0, 1), (0, 1), (0, 1), one]
    Cm = [(0, -1), (0, -1), (0, -1), one]
    p3, q3 = map(integral, rs(3))
    assert pm([one, one], pm(Bp, Bm)) == p3
    assert scale(pm([(-1, 0), one], pm(Cp, Cm)), (-1, 0)) == q3
    R = [one, (0, 1), (0, -1), one, one, (0, -1), (0, 1), one]
    assert pm(R, pd(R)) == pm(p3, pd(p3))
    assert scale(pm([one, one], pm(Bp, pd(Bm))), (0, -1)) == [gc(c) for c in R]

    units = ((1, 0), (-1, 0), (0, 1), (0, -1))
    counts = {}
    for k in (1, 2, 3):
        p = integral(rs(k)[0])
        target = pm(p, pd(p))
        found = set()
        for middle in product(units, repeat=len(p)-2):
            g = (one,) + middle + (p[-1],)
            if pm(g, pd(g)) == target:
                found.add(g)
        counts[k] = len(found)
        assert counts[k] == {1: 1, 2: 2, 3: 4}[k]
        if k == 3:
            assert found == {tuple(p3), tuple(reversed(p3)), tuple(R),
                             tuple(gc(c) for c in R)}

    report = {'modulus': 7, 'evaluation': 5, 'T': T, 'U': U, 'J': J,
              'state_preperiod': 1, 'state_period': 48,
              'state_at_1': states[1], 'state_at_49': states[49],
              'simple_root_witnesses': witnesses,
              'normalized_small_mate_counts': counts,
              'checks_passed': True,
              'scope': 'Exact small identities and a uniform finite-state covering; '
                       'not a substitute for the rational and phase-descent proofs.'}
    dest = Path(__file__).with_suffix('.json')
    dest.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
