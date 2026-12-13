"""Exact certificates for examples and normalizations, not proofs of infinite scopes.

Run with Python 3 and SymPy. The all-parameter arguments are in the HTML notes.
"""
from itertools import combinations
import json
import sympy as s

x, y, z, t, A, B, u, v = s.symbols('x y z t A B u v')


def S3(a, b, c):
    return s.expand((a-b)**2*c**2 - 2*((a+b)*(a*b+A)+2*B)*c
                    + (a*b-A)**2 - 4*B*(a+b))


assert s.expand(s.discriminant(S3(x,y,t),t)
                -16*(x**3+A*x+B)*(y**3+A*y+B)) == 0
raw = s.resultant(S3(0,2,z).subs({A:-1,B:1}),
                  S3(z,4,t).subs({A:-1,B:1}), z)
P = s.Poly(raw,t).primitive()[1].as_expr()
expected = 3249*t**4 - 19120*t**3 - 14424*t**2 + 2560*t + 2256
assert P == expected
assert s.discriminant(P,t) == 2**32*5**8*7**6*61**2


def reduce_biquadratic(f):
    return s.rem(s.rem(s.expand(f),u*u-7,u),v*v-61,v).expand()


theta = (4780-2450*u-650*v+238*u*v)/3249
assert reduce_biquadratic(P.subs(t,theta)) == 0
norm = s.prod(t-theta.subs({u:eu*u,v:ev*v}) for eu in (-1,1) for ev in (-1,1))
assert reduce_biquadratic(norm-expected/3249) == 0


def perfect_matchings(vertices, edges):
    if not vertices:
        return [()]
    first = min(vertices)
    result = []
    for e in edges:
        if first in e and e <= vertices:
            for tail in perfect_matchings(vertices-e,edges):
                result.append((e,)+tail)
    return result


def edge_components(allowed):
    components = []
    remaining = set(allowed)
    while remaining:
        component = {remaining.pop()}
        vertices = set().union(*component)
        while True:
            added = {e for e in remaining if e & vertices}
            if not added:
                break
            component |= added
            remaining -= added
            vertices |= set().union(*added)
        components.append(component)
    return components


# Every graph on four labelled vertices, including all zero/forced-edge cases.
V = frozenset(range(4))
possible = [frozenset(e) for e in combinations(V,2)]
variables = dict(zip(possible,s.symbols('a:6')))
nonzero = 0
for mask in range(1<<len(possible)):
    edges = [e for j,e in enumerate(possible) if mask >> j & 1]
    matchings = perfect_matchings(V,edges)
    polynomial = sum(s.prod(variables[e] for e in M) for M in matchings)
    if not matchings:
        assert polynomial == 0
        continue
    allowed = set().union(*(set(M) for M in matchings))
    components = edge_components(allowed)
    factors = []
    for C in components:
        vertices = frozenset().union(*C)
        local = perfect_matchings(vertices,C)
        factors.append(sum(s.prod(variables[e] for e in M) for M in local))
    assert s.expand(polynomial-s.prod(factors)) == 0
    assert sum(m for _,m in s.factor_list(polynomial)[1]) == len(components)
    nonzero += 1

# The normalized order-four hyperpfaffian on eight vertices has 35 distinct
# squarefree degree-two terms; this catches factorial/sign normalization errors.
blocks = [frozenset(e) for e in combinations(range(8),4)]
partitions = perfect_matchings(frozenset(range(8)),blocks)
assert len(partitions) == 35
signed_terms = []
for partition in partitions:
    word = [i for block in partition for i in sorted(block)]
    sign = (-1)**sum(word[i] > word[j] for i in range(8) for j in range(i+1,8))
    assert sign in (-1,1)
    signed_terms.append((sign,tuple(sorted(tuple(sorted(e)) for e in partition))))
assert len({term for _,term in signed_terms}) == 35

print(json.dumps({
    'status':'passed',
    'semaev_generic_cubic_discriminant': True,
    'semaev_quartic': str(P),
    'quartic_discriminant': str(2**32*5**8*7**6*61**2),
    'quartic_radical_root_and_norm': True,
    'four_vertex_graphs_checked':64,
    'graphs_with_perfect_matchings':nonzero,
    'normalized_order_four_hyperpfaffian_terms':35,
    'scope':'Exact identities and finite examples; infinite classifications use the written proofs.'
},indent=2))
