"""Independently check the finite Zernike grid from its CSV using PARI/GP."""
import argparse
import csv
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("csv", type=Path, nargs="?", default=ROOT / "../../root/zernike.csv")
parser.add_argument("--gp", default="gp", help="PARI/GP executable (defaults to gp on PATH)")
args = parser.parse_args()
with args.csv.open(newline="") as stream:
    rows = list(csv.DictReader(stream))
assert [(int(row["k"]), int(row["a"])) for row in rows] == [
    (k, a) for k in range(1, 13) for a in range(151)
]
instructions = [(ROOT / "zernike_grid.gp").read_text()]
counts = {}
for row in rows:
    k, a = int(row["k"]), int(row["a"])
    shape = [int(value) for value in row["folded_factor_degrees"].split(".")]
    witnesses = [int(row[column]) for column in (
        "prime_irreducible", "prime_k_minus_one", "prime_transposition", "prime_flip")]
    status = row["signed_group_status"]
    assert status in {"full", "undetermined", "reducible"}
    assert (shape != [k]) == (status == "reducible")
    counts[status] = counts.get(status, 0) + 1
    instructions.append(f"check({k},{a},{shape},{int(status == 'full')},{witnesses});")
assert counts == {"full": 1793, "undetermined": 12, "reducible": 7}
message = "Verified independently all 1812 rows via Bernstein sums and signed-polynomial factorization"
instructions.append(f'print("{message}");')
result = subprocess.run([args.gp, "-fq"], input="\n".join(instructions) + "\n",
                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, check=True)
if result.stdout.strip() != message:
    raise SystemExit(result.stdout)
print(message)
