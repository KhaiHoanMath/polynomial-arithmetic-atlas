"""Independent certified replay of the sextic five-cycle reduction.

Uses only Python's standard library and PARI/GP.  It rebuilds the coefficient
models, calls thueinit(...,1), checks every returned solution and compares the
complete solution sets with the archived certificate.  Polynomial cycle
degrees are recomputed by the separate standard-library Frobenius-gcd code.
"""
import argparse
import ast
import importlib.util
import json
import subprocess
from itertools import product
from math import gcd
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--source", type=Path,
                        help="directory containing sextic-thue.json and sextic_replay.py")
    args = parser.parse_args()
    task_root = Path(__file__).resolve().parents[2]
    source = args.source
    if source is None:
        source = Path(__file__).resolve().parent
        if not (source / "sextic-thue.json").is_file():
            source = task_root / "recovered/named-polynomial-verification/review/source-checks"
    archive = json.loads((source / "sextic-thue.json").read_text())
    moduli = (25, 11, 31, 41, 61, 71, 101, 151, 181, 191, 211,
              241, 251, 271, 281, 311, 331, 401, 1201, 125, 243, 64)
    coefficients = {2**i * 3**j * 5**k for i, j, k in product(range(5), repeat=3)}
    assert len(coefficients) == 125
    pairs = {(a, b) for a, b in product(coefficients, repeat=2) if 4 % gcd(a, b) == 0}
    for modulus in moduli:
        fifths = {pow(x, 5, modulus) for x in range(modulus)}
        allowed = {}
        for coefficient in coefficients:
            allowed[coefficient] = {coefficient * x % modulus for x in fifths}
        pairs = {(a, b) for a, b in pairs
                 if any((x - 4) % modulus in allowed[b] for x in allowed[a])}
    equations = set()
    for a, b in pairs:
        if a == b:
            continue
        g = gcd(a, b)
        A, B = sorted((a // g, b // g))
        equations.add((A, B, 4 // g))
    expected = {(A, B, r): {tuple(pair) for pair in solutions}
                for A, B, r, solutions in archive["equations"]}
    assert equations == set(expected)
    assert len(pairs) == 362 and len({(a, b) for a, b, _ in equations}) == 148
    assert len(equations) == 180
    commands = ["default(parisizemax,800000000);", "{", "my(F,sol);"]
    previous = None
    for A, B, r in sorted(equations):
        if previous != (A, B):
            commands.append(f"F=thueinit({A}*x^5-{B},1);")
            previous = (A, B)
        commands.append(f"sol=thue(F,{r});print([{A},{B},{r},sol]);")
    commands.extend(["}", "quit"])
    script = Path(__file__).with_suffix(".gp")
    script.write_text("\n".join(commands) + "\n")
    proc = subprocess.run([args.gp, "-q", "-f", str(script)], capture_output=True,
                          text=True, check=True)
    if any("***" in line and "Warning:" not in line for line in proc.stderr.splitlines()):
        raise RuntimeError(proc.stderr)
    actual = {}
    for line in proc.stdout.splitlines():
        if not line.startswith("["):
            continue
        A, B, r, solutions = ast.literal_eval(line)
        assert (A, B, r) not in actual
        actual[A, B, r] = {tuple(pair) for pair in solutions}
        assert all(A * x**5 - B * y**5 == r for x, y in actual[A, B, r])
    assert actual == expected
    indices = set()
    for a, b in pairs:
        if a == b:
            continue
        g = gcd(a, b)
        A, B = a // g, b // g
        for x, y in actual[*sorted((A, B)), 4 // g]:
            u, v = (x, y) if A < B else (-y, -x)
            assert a * u**5 - b * v**5 == 4
            if u > 0 and v > 0 and a * u**5 + 1 >= 8:
                indices.add(a * u**5 + 1)
    assert sorted(indices) == [9, 10, 11, 13, 17, 21, 25, 37, 41, 55, 65, 101, 325]
    spec = importlib.util.spec_from_file_location("sextic_replay", source / "sextic_replay.py")
    replay = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(replay)
    assert {n for n, _ in archive["five_cycles"]} == indices
    for n, prime in archive["five_cycles"]:
        assert replay.factor_shape(n % prime, prime) == (1, 5)
    assert replay.factor_shape(17, 5) == (6,)
    report = {"status": "passed", "pari_version": "2.19.1", "unconditional_thueinit_flag": 1,
              "ordered_pairs": len(pairs), "primitive_forms": 148, "equations": 180,
              "all_solution_sets_equal_archive": True, "indices": sorted(indices),
              "five_cycle_witnesses_checked": len(indices),
              "prime_five_check": {"n": 17, "coefficients_ascending_mod_5": [1, 2, 1, 0, 0, 3, 1],
                                   "squarefree_factor_degrees": [6]}}
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
