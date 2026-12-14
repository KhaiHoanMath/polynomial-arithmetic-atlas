#!/usr/bin/env python3
"""Independent targeted checks: signed conductor boundaries and norm phases."""
from pathlib import Path
from itertools import product
from math import gcd, lcm, prod
from hashlib import sha256
import json
import sympy as S

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / 'signed_kummer'
x = S.symbols('x')
report = {'status': 'running', 'actual_fields': [], 'norm_phase_checks': 0,
          'signed_relations': 0, 'checks': 0}

def supported(values):
    qs = list(map(S.Rational, values))
    primes = sorted(set().union(*(set(S.factorint(abs(q.p))) |
                                 set(S.factorint(q.q)) for q in qs)))
    cols = []
    for q in qs:
        f = S.factorint(abs(q.p)); g = S.factorint(q.q)
        cols.append((1 if q < 0 else 0, tuple(int(f.get(p,0)-g.get(p,0)) for p in primes)))
    return qs, primes, cols

def class_degree(values, d, N):
    qs, primes, cols = supported(values)
    moduli = ([2] if d % 2 == 0 else []) + [d] * len(primes)
    zero = tuple(0 for _ in moduli)
    B = {zero}
    for sign, es in cols:
        c = ((sign,) if d % 2 == 0 else ()) + tuple(e % d for e in es)
        old = tuple(B)
        B = {tuple((a+k*b) % m for a,b,m in zip(v,c,moduli))
             for v in old for k in range(lcm(*moduli) if moduli else 1)}
    R = {zero}
    if d % 2 == 0:
        for bits in product((0,1), repeat=len(primes)):
            h = prod(p for p,b in zip(primes,bits) if b)
            Dh = h if h % 4 == 1 else 4*h
            for sign in (0,1):
                permitted = (N % Dh == 0) if (not sign or N % (2*d) == 0) else \
                    (2*N % Dh == 0 and N % Dh != 0)
                if permitted:
                    R.add((sign,) + tuple((d//2)*b for b in bits))
    report['signed_relations'] += len(R)
    return int(S.totient(N))*len(B)//len(B & R)

cases = [
    ([-4],4,4,2), ([-4,-9],4,12,8), ([-9],4,8,8),
    ([-9],4,24,8), ([-27,125],6,30,8), ([-343],6,42,12),
    ([-16],8,8,8), ([-16],8,24,16), ([-64],12,12,4),
    ([-64],12,60,16), ([-1,-8],3,9,6),
]
for values,d,N,expected in cases:
    predicted = class_degree(values,d,N)
    assert predicted == expected, (values,d,N,predicted,expected)
    generators = [S.exp(2*S.pi*S.I/N)] + [
        S.exp(S.pi*S.I/d)*abs(S.Rational(q))**S.Rational(1,d)
        if q < 0 else S.Rational(q)**S.Rational(1,d) for q in values]
    polynomial, coefficients = S.primitive_element(generators,x)
    actual = int(S.degree(polynomial,x))
    assert actual == expected, (values,d,N,actual,expected)
    report['actual_fields'].append({'d':d,'N':N,'radicands':list(map(str,values)),
        'degree':actual,'minimal_polynomial':str(polynomial)})
    report['checks'] += 2
    print('verified actual field',values,d,N,actual,flush=True)

# Directly compare the proposed phase of lambda with the phase of its
# dth-power encoding, especially when the encoding loses a negative sign.
for d in range(1,25):
    for J in S.divisors(d):
        for sign in (0,1):
            for exponent in (-3,-1,0,1,2,4):
                # kappa=(-1)^sign * 3^exponent; auxiliary phase v is formal.
                enc_sign = sign*(d//J) % 2
                enc_exp = exponent*(d//J)
                offset = (sign*(d//J)-enc_sign)//2
                for u in range(1,2*d,2):
                    if gcd(u,2*d) != 1: continue
                    for v in range(d):
                        chi = (sign*((u-1)//2)+exponent*v) % J
                        encoded = (enc_sign*((u-1)//2)+enc_exp*v) % d
                        # lambda differs from the canonical encoded radical
                        # by zeta_d^offset, whose phase is (u-1)*offset.
                        assert ((d//J)*chi-encoded-(u-1)*offset) % d == 0
                        report['norm_phase_checks'] += 1
                        report['checks'] += 1

# Explicit exceptional radical in Q(zeta_12): its twelfth power is -64.
alpha = (S.sqrt(3)+1+S.I*(S.sqrt(3)-1))/2
assert S.simplify(S.expand(alpha**12)+64) == 0
assert S.expand((1+S.I)**4) == -4
report['checks'] += 2
report['source_hashes'] = {name:sha256((ROOT/name).read_bytes()).hexdigest()
    for name in ('signed_rational_meixner.tex','meixner_seed_nongrid_appendix.tex',
                 'meixner_distinguished_appendix.tex')}
report['status'] = 'passed'
(HERE/'audit_signed_rational_kummer.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS', report['checks'], 'independent signed checks',flush=True)
