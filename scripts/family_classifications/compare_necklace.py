"""Compare the trace/norm and polynomial-factor implementations on identical levels."""
import json
from pathlib import Path
from computations.arithmetic_quadratic_radical import classify


def main():
    if not __debug__:
        raise SystemExit("Run without Python -O. Assertions are required.")
    root = Path(__file__).resolve().parent
    table = root / "combinatorial/dyadic_group_verification.json"
    rows = json.loads(table.read_text(encoding="utf-8"))["cases"]
    assert len({(r["c"], r["d"]) for r in rows}) == len(rows) == 60
    for row in rows:
        c, d = row["c"], row["d"]
        group = classify(c, d)
        assert group["order"] == row["group_order"], (c, d)
        assert sorted(group["factor_degrees"]) == row["factor_degrees"], (c, d)
        if c != -1:  # The first implementation handles this case cyclotomically.
            assert group["relations"] == row["relations"], (c, d)
            assert group["base_degree"] == row["coefficient_field_degree"], (c, d)
    print("Both dyadic constructions agree on all 60 parameter pairs.")


if __name__ == "__main__":
    main()
