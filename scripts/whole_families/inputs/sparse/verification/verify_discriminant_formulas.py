"""Exact transcription checks for the proved discriminant identities.

These selected examples verify signs, constants, and the printed signed
example. They do not replace the uniform arguments in the proof report.
Requires SymPy; no numerical root approximations are used.
"""
from pathlib import Path
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
x, t = s.symbols("X T")

def necklace(n):
    return sum(int(s.mobius(d)) * x ** (n // d) for d in s.divisors(n))

records = []
for n in (2, 3, 4, 6, 9, 12):
    m = int(s.prod(s.factorint(n)))
    u = n // m
    core = s.discriminant(necklace(m) - t, x)
    sign_exp = n * (n - 1) // 2 + (n + 1) * (u - 1) + u * m * (m - 1) // 2
    expected = (-1) ** sign_exp * u ** n * t ** (u - 1) * core ** u
    actual = s.discriminant(necklace(n) - t, x)
    assert s.expand(actual - expected) == 0
    records.append({"n": n, "radical": m, "power": u,
                    "core_discriminant": str(s.expand(core)),
                    "identity_passed": True})

f = x + x**2 + x**3 - x**6
quartic = 46656*t**4 + 58320*t**3 + 33804*t**2 + 9423*t + 1150
assert s.expand(s.discriminant(f-t, x) - (2-t)*quartic) == 0

output = {"purpose": __doc__.splitlines()[0],
          "arithmetic": "Exact symbolic integer polynomial arithmetic",
          "necklace_discriminant_checks": records,
          "full_signed_example_passed": True,
          "status": "All exact checks passed."}
path = ROOT / "verification" / "discriminant_identity_checks.json"
path.parent.mkdir(exist_ok=True)
path.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({"status": output["status"], "checks": len(records)+1,
                  "output": str(path)}, indent=2))
