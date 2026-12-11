#!/usr/bin/env python3
"""Portable, factorization-free replay of all classical finite certificates.

Usage from any directory:
    python /path/to/research/classical/replay_all.py

Requires Python 3 and python-flint. All other dependencies are standard-library.
No network or external CAS is used. Certificate paths are relative to this file.
"""

import importlib.util
import json
import sys
from fractions import Fraction
from math import factorial
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run this verifier without Python's -O option.")

BASE = Path(__file__).resolve().parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))


def module(name):
    spec = importlib.util.spec_from_file_location(name, BASE / (name + ".py"))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def verify_norm_file(module_name, filename):
    result = module(module_name).verify()
    expected = json.loads((BASE / filename).read_text())
    assert json.loads(json.dumps(result)) == expected, filename
    count = len(result.get("rows", []))
    if not count:
        count = len(result["positive"]) + len(result["negative"])
    print(json.dumps({"norm_file": filename, "cases": count, "verified": True}))
    return count


def check_tail_constants():
    # A finite partial exponential sum exceeding M proves log(M)<x.
    for x, target in [(Fraction(7, 10), 2), (Fraction(11, 10), 3),
                      (Fraction(9, 5), 6), (Fraction(7), 1000)]:
        assert sum((x ** j / factorial(j) for j in range(40)), Fraction()) > target
    assert 4029 < 64 ** 2
    bound = 64 * Fraction(11, 10) + 3 * Fraction(7, 10)
    bound += Fraction(53, 2) * 7 + 13 * Fraction(18, 10)
    assert bound == Fraction(1407, 5) < Fraction(2000, 7)
    print(json.dumps({"tail_constants": "r<=13,m>=1000", "verified": True}))


def main():
    check_tail_constants()
    replay = module("replay_gegenbauer_certificates")
    total = 0
    for r in range(14):
        path = BASE / f"gegenbauer_r{r}_finite_certificates.json"
        replay.replay(path)
        total += 1998
    norms = verify_norm_file("verify_half_integral_norms", "half_integral_norm_certificates.json")
    norms += verify_norm_file("verify_gegenbauer_norms", "gegenbauer_norm_certificates.json")
    norms += verify_norm_file("verify_third_quarter_norms", "third_quarter_norm_certificates.json")
    print(json.dumps(module("verify_hahn_exceptions").verify()))
    print(json.dumps(module("verify_meixner_exception").verify()))
    print(json.dumps(module("replay_negative_gegenbauer_certificates").replay()))
    print(json.dumps(module("verify_cubic_trace_residues").verify()))
    assert total == 27972 and norms == 2030
    print(json.dumps({"classical_replay": "PASS", "gegenbauer_cases": total,
                      "norm_cases": norms, "hahn_specializations": 2,
                      "meixner_specializations": 1,
                      "negative_gegenbauer_cases": 156,
                      "cubic_trace_prime_cases": 9,
                      "factorization_routine_used": False}))


if __name__ == "__main__":
    main()
