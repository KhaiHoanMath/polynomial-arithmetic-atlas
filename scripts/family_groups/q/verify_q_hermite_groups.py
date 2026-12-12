"""Reproduce the finite boundary checks used in the q-Hermite proof audit."""
from pathlib import Path
import json
import math
import sympy as S

q, Y = S.symbols("q Y")
root_product_checks = 0
for r in range(-8, 9):
    for s in range(1, 9):
        for n in (2, 3):
            a1 = q**r * (1 - q**s)
            c = a1 if n == 2 else S.expand(a1 + q**(2*r)*(1-q**(2*s)))
            low = min(int(t.as_powers_dict().get(q, 0))
                      for t in S.Add.make_args(S.expand(c)))
            f = S.Poly(S.expand(c*q**(-low)), q)
            multiplicities = [e for _, e in S.sqf_list(f)[1]]
            assert math.gcd(*multiplicities) == 1, (r, s, n, f)
            root_product_checks += 1

chains = {
    0: [13,17,29,53,101,197,389,773,1493,2969,5897,11789,
        23561,47093,94169,188333],
    1: [7,11,19,31,59,107,211,419,827,1627,3251,6491,
        12979,25951,51899,103787,207563],
}
for delta, primes in chains.items():
    lower = 8 if delta == 0 else 4
    for p in primes:
        assert S.isprime(p) and p % 4 == 1 + 2*delta
        k = (p + 1 - 2*delta)//2
        assert 0 < k < lower < p
        lower = p
    assert lower > 106706

def hermite_fold(m, delta):
    N = 2*m + delta
    return S.Poly(sum(
        (-1)**(m-j)*S.factorial(N)
        // (S.factorial(m-j)*S.factorial(2*j+delta))*Y**j
        for j in range(m+1)), Y)

rows = [(1,0,3,[2]), (2,0,5,[3,4]), (3,0,23,[4,12,14]),
        (1,1,7,[6]), (3,1,241,[145,166,213])]
for m, delta, p, roots in rows:
    f = hermite_fold(m, delta)
    assert len(set(roots)) == m and all(r % p for r in roots)
    assert all(int(f.eval(r)) % p == 0 for r in roots)
    assert sum(S.legendre_symbol(r, p) == -1 for r in roots) == 1

def squarefree_part(z):
    return math.prod(int(p) for p, e in S.factorint(int(z)).items() if e % 2)

classes = []
for m in (5, 6, 7):
    d = S.factorial(2*m)//S.factorial(m)
    D = S.discriminant(hermite_fold(m, 0))
    classes.append([m, squarefree_part(d), squarefree_part(D)])
assert classes == [[5,210,35], [6,1155,770], [7,30030,110]]

result = {
    "status": "passed",
    "q_hermite_low_index_root_product_checks": root_product_checks,
    "hermite_prime_chain_lengths": {str(k): len(v) for k,v in chains.items()},
    "hermite_frobenius_rows": len(rows),
    "hermite_final_squareclasses": classes,
    "scope": "Exact finite checks of displayed proof inputs; no extrapolation.",
}
out = Path(__file__).with_suffix(".json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
