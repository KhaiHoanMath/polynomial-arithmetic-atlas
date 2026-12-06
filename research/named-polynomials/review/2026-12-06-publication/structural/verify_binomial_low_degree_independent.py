"""Rebuild and certify all cubic Thue reductions for binomial degrees 4 and 5."""
import argparse
import ast
import json
import subprocess
from itertools import product
from math import gcd, prod
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--source", type=Path)
    args = parser.parse_args()
    source = args.source or Path(__file__).resolve().parent
    if args.source is None and not (source / "low-degree-thue.json").is_file():
        source = Path(__file__).resolve().parents[2] / "recovered/named-polynomial-verification/review/source-checks"
    archived = json.loads((source / "low-degree-thue.json").read_text())
    all_pairs, all_models = {}, {}
    instructions = ["default(parisizemax,800000000);", "{", "my(F,M);"]
    expected = {}
    for record in archived:
        degree = record["r"]
        primes = (2, 3) if degree == 4 else (2, 3, 5)
        difference = 2 if degree == 4 else 1
        coefficients = {prod(p**e for p, e in zip(primes, exponents))
                        for exponents in product(range(3), repeat=len(primes))}
        pairs = {(a, b) for a, b in product(coefficients, repeat=2)
                 if difference % gcd(a, b) == 0}
        models = set()
        for a, b in pairs:
            if a == b:
                continue
            common = gcd(a, b)
            A, B = sorted((a // common, b // common))
            models.add((A, B, difference // common))
        expected[degree] = {(a, b, h): {tuple(pair) for pair in solutions}
                            for a, b, h, solutions in record["equations"]}
        assert models == set(expected[degree])
        assert len(pairs) == record["coefficient_pairs"]
        all_pairs[degree], all_models[degree] = pairs, models
        for a, b, h in sorted(models):
            instructions.append(f'F=thueinit({a}*x^3-{b},1);print(["t",{degree},{a},{b},{h},thue(F,{h})]);')
        for n, (q, shape) in record["frobenius"].items():
            instructions.append(f'M=factormod(Polrev(vector({degree+1},i,binomial({n},i-1))),{q});print(["w",{degree},{n},vector(matsize(M)[1],i,[poldegree(M[i,1]),M[i,2]])]);')
    instructions.extend(["}", "quit"])
    script = Path(__file__).with_suffix(".gp")
    script.write_text("\n".join(instructions) + "\n")
    process = subprocess.run([args.gp, "-q", "-f", str(script)], capture_output=True,
                             text=True, check=True)
    if any("***" in line and "Warning:" not in line for line in process.stderr.splitlines()):
        raise RuntimeError(process.stderr)
    actual, witnesses = {4: {}, 5: {}}, {4: {}, 5: {}}
    for line in process.stdout.splitlines():
        if not line.startswith("["):
            continue
        value = ast.literal_eval(line)
        if value[0] == "t":
            _, degree, a, b, h, solutions = value
            assert (a, b, h) not in actual[degree]
            actual[degree][a, b, h] = {tuple(pair) for pair in solutions}
            assert all(a*u**3-b*v**3 == h for u,v in solutions)
        else:
            _, degree, n, factors = value
            assert all(multiplicity == 1 for _, multiplicity in factors)
            witnesses[degree][n] = sorted(d for d, _ in factors)
    assert actual == expected
    report = {"status": "passed", "pari_version": "2.19.1", "unconditional_thueinit_flag": 1,
              "degrees": []}
    for record in archived:
        degree = record["r"]
        j, difference = (1, 2) if degree == 4 else (2, 1)
        indices = set()
        for a, b in all_pairs[degree]:
            if a == b:
                continue
            common = gcd(a, b)
            A, B = a // common, b // common
            for x, y in actual[degree][*sorted((A, B)), difference // common]:
                u, v = (x, y) if A < B else (-y, -x)
                assert a*u**3-b*v**3 == difference
                if u > 0 and v > 0 and a*u**3+j >= degree+2:
                    indices.add(a*u**3+j)
        assert indices == {int(n) for n in record["frobenius"]}
        assert witnesses[degree] == {int(n): shape for n, (_, shape) in record["frobenius"].items()}
        report["degrees"].append({"degree": degree, "coefficient_pairs": len(all_pairs[degree]),
                                  "equations": len(all_models[degree]), "indices": sorted(indices),
                                  "all_solution_sets_equal_archive": True, "witnesses_checked": len(indices)})
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
