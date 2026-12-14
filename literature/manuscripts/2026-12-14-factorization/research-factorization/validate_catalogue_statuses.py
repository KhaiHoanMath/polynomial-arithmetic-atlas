"""Compare the built proposal with all original catalogue status records."""
from html.parser import HTMLParser
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent / "atlas-factorization"
KEYS = ["data-irr", "data-gal", "data-outcome", "data-review",
        "data-contribution", "data-topic", "data-family"]

class Catalogue(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = {}
    def handle_starttag(self, tag, attributes):
        a = dict(attributes)
        if tag == "article" and "data-named-entry" in a:
            identifier = a["id"][5:]
            assert identifier not in self.rows
            self.rows[identifier] = {k:a[k] for k in KEYS if k in a}

parser = Catalogue()
parser.feed((REPO / "dist/named-polynomials.html").read_text())
baseline = json.loads((ROOT / "baseline-all-statuses.json").read_text())
audit = json.loads((ROOT / "catalogue/whole-scope-audit-56.json").read_text())
expected = {r["id"] for r in audit["rows"] if r["proposedStatus"] == "Claimed"}
assert set(parser.rows) == set(baseline)
changes = [{"id":i, "old":baseline[i]["data-irr"],
            "new":parser.rows[i]["data-irr"]}
           for i in baseline
           if baseline[i]["data-irr"] != parser.rows[i]["data-irr"]]
assert {c["id"] for c in changes} == expected
assert all(c["old"] == "Partial" and c["new"] == "Claimed" for c in changes)
unchanged = ["data-gal", "data-outcome", "data-topic", "data-family"]
for i in baseline:
    for key in unchanged:
        assert baseline[i].get(key) == parser.rows[i].get(key), (i,key)
    if i not in expected:
        assert baseline[i] == parser.rows[i], i

slugs = [
    "random-factor-transfer", "kac-whole-laws", "littlewood-all-degrees",
    "multiplicative-whole-models", "iid-matrix-whole-laws",
    "jacobi-prime-mixing", "anderson-whole-laws", "dyson-whole-laws"]
organization = json.loads(
    (REPO / ".build/family-organization-audit.json").read_text())
unassigned = set(organization["unassignedNotes"])
for slug in slugs:
    page = "named-polynomials/notes/" + slug + ".html"
    assert (REPO / "dist" / page).is_file(), page
    assert page not in unassigned, page
for guide, slugs_owned in {
    "random-polynomials": ["kac-whole-laws", "multiplicative-whole-models"],
    "littlewood": ["littlewood-all-degrees"],
    "random-matrices": ["iid-matrix-whole-laws", "anderson-whole-laws",
                        "dyson-whole-laws"],
    "random-prime-average-method": ["random-factor-transfer",
                                    "jacobi-prime-mixing"],
}.items():
    html = (REPO / "dist/named-polynomials/families" / (guide + ".html")).read_text()
    for slug in slugs_owned:
        assert "../notes/" + slug + ".html" in html, (guide,slug)

result = {
    "baseline_records": len(baseline),
    "current_records": len(parser.rows),
    "all_original_ids_preserved": True,
    "changed_factorization_statuses": changes,
    "galois_status_changes": [],
    "original_outcomes_topics_and_family_assignments_preserved": True,
    "all_other_original_status_metadata_preserved": True,
    "current_partial_count": sum(r["data-irr"] == "Partial"
                                 for r in parser.rows.values()),
    "new_proved_records": sum(c["new"] == "Proved" for c in changes),
    "all_eight_notes_owned_and_linked": True,
}
(ROOT / "catalogue-status-validation.json").write_text(
    json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
