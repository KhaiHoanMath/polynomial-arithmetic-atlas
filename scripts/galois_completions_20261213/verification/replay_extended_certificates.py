#!/usr/bin/env python3
"""Independently replay the stored square-obstruction identities in FLINT.

This verifier does not call SymPy.  It reconstructs each of the two
resultants from the recorded necessary coefficients and verifies the
recorded rational-polynomial Bezout identity by exact arithmetic.
"""
import ast
import json
import sys
from pathlib import Path
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

sys.set_int_max_str_digits(0)


def parse_polynomial(text, variables, constant):
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return constant(node.value)
        if isinstance(node, ast.Name) and node.id in variables:
            return variables[node.id]
        if isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.USub):
                return -visit(node.operand)
            if isinstance(node.op, ast.UAdd):
                return visit(node.operand)
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Pow):
                assert isinstance(node.right, ast.Constant)
                assert type(node.right.value) is int and node.right.value >= 0
                return visit(node.left) ** node.right.value
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                # Only rational scalar denominators occur in the certificate.
                assert isinstance(right, fmpq_poly) and right.degree() == 0
                return left / right[0]
        raise ValueError(f"Unsupported polynomial syntax: {ast.dump(node)}")
    return visit(ast.parse(text, mode="eval").body)


def main():
    directory = Path(__file__).parent
    records = json.loads((directory / "extended_square_certificates.json").read_text())
    ring = fmpq_mpoly_ctx.get(["a", "t"])
    a_multi, t_multi = ring.gens()
    a_uni = fmpq_poly([0, 1])
    parse_uni = lambda text: parse_polynomial(
        text, {"a": a_uni}, lambda integer: fmpq_poly([integer]))
    parse_multi = lambda text: parse_polynomial(
        text, {"a": a_multi, "t": t_multi},
        lambda integer: ring.from_dict({(0, 0): integer}))
    output = []
    expected = {14: 8, 16: 10, 18: 10, 20: 12}
    for record in records:
        n = record["degree"]
        coefficients = [parse_multi(text) for _, text in record["remainder_coefficients"]]
        resultants = []
        for pair, printed in zip(record["resultant_pairs"], record["resultants"]):
            resultant = coefficients[pair[0]].resultant(coefficients[pair[1]], 1)
            assert all(powers[1] == 0 for powers in resultant.to_dict())
            values = [fmpq(0)] * (resultant.degrees()[0] + 1)
            for powers, value in resultant.to_dict().items():
                values[powers[0]] = value
            univariate = fmpq_poly(values)
            assert univariate == parse_uni(printed), (n, "resultant mismatch")
            resultants.append(univariate)
        common = parse_uni(record["gcd"])
        assert common == (a_uni + n - 1) ** expected[n]
        first, remainder = divmod(resultants[0], common)
        assert remainder == 0
        second, remainder = divmod(resultants[1], common)
        assert remainder == 0
        bezout_u, bezout_v = map(parse_uni, record["reduced_resultant_bezout"])
        assert bezout_u * first + bezout_v * second == 1, (n, "Bezout mismatch")
        output.append({"degree": n, "resultants_reconstructed": 2,
                       "positive_gcd": f"(a+{n-1})^{expected[n]}",
                       "bezout_identity_verified": True})
        print(f"n={n}: both resultants and the complete Bezout identity passed", flush=True)
    assert {row["degree"] for row in output} == set(expected)
    (directory / "extended_certificate_independent_replay.json").write_text(
        json.dumps({"engine": "python-flint", "status": "passed", "records": output}, indent=2) + "\n")


if __name__ == "__main__":
    main()
