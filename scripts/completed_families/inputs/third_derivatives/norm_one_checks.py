"""Exact identities and finite certificates for the complete m | p+1 theorem.

Requires SymPy and python-flint. Run without -O.
No numerical root approximation or Galois-group oracle is used.
"""
from pathlib import Path
import json
import sympy as s
from flint import fmpz_poly
from third_certificates import verify_case

if not __debug__:
    raise RuntimeError("Run this verifier without -O.")

ROOT = Path(__file__).resolve().parent
z, u = s.symbols("z u")
phi = [
    (z-1)*(2*z*z-7*z+11)/6,
    -(z-1)*(z*z-5*z-2)/(6*z),
    (z-1)*(2*z*z+5*z-1)/(6*z*z),
    (z-1)*(11*z*z-7*z+2)/(6*z*z*z),
]
B = [s.factor(1-z*s.diff(h,z)) for h in phi]
Q = [4*u**3+8*u**2+33*u-36, u**2+3*u+36]
trace = 2-z-1/z
for j in range(4):
    c = 1 if j in (0,3) else 3
    assert s.factor(B[j]*B[j].subs(z,1/z)-trace**3/c**2) == 0
    sign = 1 if j in (0,1) else -1
    den = 36 if j in (0,3) else 108
    q = Q[0 if j in (0,3) else 1].subs(u,trace)
    lhs = phi[j].subs(z,1/z)**2*B[j]-phi[j]**2*B[j].subs(z,1/z)
    rhs = sign*(z-1)**5*(z+1)*q/(den*z**3)
    assert s.factor(lhs-rhs) == 0

def ipoly(h):
    q = s.Poly(h,u)
    return fmpz_poly([int(q.nth(i)) for i in range(q.degree()+1)])

R0 = int(ipoly(Q[0]).resultant(ipoly(u**3-64)))
R1 = int(ipoly(Q[1]).resultant(ipoly(u**3-64)))
assert R0 == -3893760 == -(2**9)*(3**2)*5*(13**2)
assert R1 == 31744 == (2**10)*31
assert 35937-16*1377 == 13905 == 3**3*5*103
assert 4 not in s.divisors(99) and 5 not in s.divisors(99)
assert 4 not in s.divisors(102) and 5 not in s.divisors(102)
assert all((m-1)%3 for m in s.divisors(14) if m%2 == 0)
assert 28%3 and 29%3
print("Verified all norm, character-line, resultant, and exceptional-prime identities.")

data = json.loads((ROOT/"dependencies"/"third_certificates.json").read_text())
by_n = {c["n"]:c for c in data}
needed = {m*p+j for p in (3,5,7,11)
          for m in s.divisors(p+1) if m >= 2 for j in range(4)}
needed.remove(10)
groups = {n:verify_case(by_n[n])[:2] for n in sorted(needed)}
assert max(needed) == 135
assert all((g == "A") == (n in (16,36,64,100))
           for n,(g,degree) in groups.items())
print("Verified",len(needed),"nonsextic cases for p=3,5,7,11; largest n =",max(needed))
print("Alternating cases:",[n for n,(g,degree) in groups.items() if g == "A"])
print("Run exception10.py for the separately certified exceptional sextic.")
