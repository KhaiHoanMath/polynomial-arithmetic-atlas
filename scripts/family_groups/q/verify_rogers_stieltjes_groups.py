"""Focused exact diagnostics for the Rogers/Szego–Stieltjes/Wigert proof.

These check identities and low-parameter permutation degeneracies used in the
proof; no theorem is inferred from a finite experiment.
"""
from pathlib import Path
import json
import math
import sympy as S
from sympy.combinatorics import Permutation, PermutationGroup

q, y, x = S.symbols("q y x")
p0, p1 = S.Integer(1), x
coefficient_rows = []
for n in range(2, 11):
    p0, p1 = p1, S.expand(x*p1-(1-q**(n-1))*p0)
    m, delta = divmod(n, 2)
    f = sum(c*y**((power[0]-delta)//2)
            for power, c in S.Poly(p1, x).terms())
    a = S.Poly(f.subs(y, 4), q)
    d = S.Poly(S.discriminant(f, y), q)
    a1 = a.nth(a.degree()-1)
    d1 = d.nth(d.degree()-1) if d.degree() else 0
    assert a.LC() == d.LC() == 1
    assert a1 == (1 if delta else 3)
    assert d1 == 2*(m-1)
    coefficient_rows.append(dict(n=n, A_degree=a.degree(), A_next=int(a1),
                                 D_degree=d.degree(), D_next=int(d1)))

r0, r1 = S.Integer(1), 1+x
lucas_rows = []
for n in range(2, 15):
    r0, r1 = r1, S.expand((1+x)*r1-x*(1-q**(n-1))*r0)
    if n not in (6, 10, 14):
        continue
    ell = n-2
    difference = S.Poly(r1-(1+x**ell)*(x*x+(1+q)*x+1), x)
    cycl = S.Poly(S.cyclotomic_poly(ell, q), q)
    assert all(S.rem(S.Poly(c, q), cycl).is_zero
               for c in difference.all_coeffs())
    # The quadratic discriminant does not vanish at a primitive ell-th root.
    assert S.gcd(cycl, S.Poly((q-1)*(q+3), q)).degree() == 0
    lucas_rows.append(dict(n=n, cyclotomic_order=ell, identity=True))

def group_order(n, u, family, raw, arithmetic):
    """Build root permutations, including the extra forced-root orbit."""
    m, delta = divmod(n, 2)
    raw = raw and bool(delta)
    labels = [(i, eta, j) for i in range(m) for eta in range(2)
              for j in range(u)]
    if raw:
        labels += [('forced', j) for j in range(u)]
    positions = {a: i for i, a in enumerate(labels)}
    if family == 'rogers':
        g, e, pair_step, forced_step = 1, 1, 0, 0
        modulus = 2*u if raw else u
    elif raw:
        g = math.gcd(u, n)
        e, pair_step, forced_step = u//g, 2*g, g
        modulus = u
    else:
        g = math.gcd(u, 2*n)
        e, pair_step, forced_step = u//g, g, 0
        modulus = u

    def permutation(h=1, rotations=None, v=0, flip=None, swap=None):
        rotations = rotations or [0]*m
        result = []
        for a in labels:
            if a[0] == 'forced':
                j = a[1]
                shift = (h-1)//2 if family == 'rogers' else forced_step*v
                out = ('forced', (h*j+shift) % u)
            else:
                i, eta, j = a
                new_i = swap[1] if swap and i == swap[0] else (
                    swap[0] if swap and i == swap[1] else i)
                new_eta = 1-eta if i == flip else eta
                shift = rotations[i] if eta == 0 else pair_step*v-rotations[i]
                out = (new_i, new_eta, (h*j+shift) % u)
            result.append(positions[out])
        return Permutation(result)

    generators = [permutation()]
    for i in range(m):
        rotations = [0]*m
        rotations[i] = 1
        generators += [permutation(rotations=rotations), permutation(flip=i)]
    generators += [permutation(swap=(i, i+1)) for i in range(m-1)]
    if e > 1:
        generators.append(permutation(v=1))
    if arithmetic:
        generators += [permutation(h=h) for h in range(1, modulus)
                       if math.gcd(h, modulus) == 1]
    order = int(PermutationGroup(generators).order())
    expected = u**m * e * 2**m * math.factorial(m)
    if arithmetic:
        expected *= int(S.totient(modulus))
    assert order == expected, (n, u, family, raw, arithmetic, order, expected)
    return dict(n=n, u=u, family=family, raw=raw, arithmetic=arithmetic,
                root_count=len(labels), order=order)

group_rows = []
for n, u, family, raw in [
    (2, 2, 'rogers', False),  # inversion is trivial on C_2
    (6, 4, 'rogers', False),  # several reciprocal pairs
    (3, 4, 'rogers', True),   # extra cyclotomic constants Q(zeta_8)
    (2, 3, 'stieltjes', False),  # nontrivial common-pair-product cover
    (3, 2, 'stieltjes', False),
    (3, 2, 'stieltjes', True),   # forced binomial enlarges geometric group
    (5, 6, 'stieltjes', False),
    (5, 6, 'stieltjes', True),
]:
    for arithmetic in (False, True):
        group_rows.append(group_order(n, u, family, raw, arithmetic))

result = dict(status='passed', coefficient_identities=coefficient_rows,
              q_lucas_identities=lucas_rows, permutation_group_orders=group_rows,
              scope='Exact diagnostics of identities and finite-action edge cases; no extrapolation.')
Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
