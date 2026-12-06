"""Regenerate the catalogue views from families.json, without changing proof claims.

This deliberately preserves stable bibliography numbers and existing proof anchors.
Run it before rebuilding the HTML/PDF volumes, and again after pagination changes.
"""
from collections import Counter
import csv
import json
from pathlib import Path
import re
import subprocess
import unicodedata

EDITION = Path(__file__).resolve().parent
ARCHIVE = EDITION.parent
CATALOGUE = ARCHIVE / "catalogue"


def read(name):
    return json.loads((CATALOGUE / name).read_text())


def write(name, value):
    (CATALOGUE / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def sort_key(row):
    return unicodedata.normalize("NFKD", row["name"]).casefold()


def plain_inline(value):
    if isinstance(value, list):
        return "".join(plain_inline(x) for x in value)
    if not isinstance(value, dict):
        return ""
    kind, body = value.get("t"), value.get("c")
    if kind == "Str":
        return body
    if kind in {"Space", "SoftBreak", "LineBreak"}:
        return " "
    if kind == "Math":
        return "$" + body[1] + "$"
    if kind == "Code":
        return body[1]
    return plain_inline(body)


def walk_links(value):
    if isinstance(value, dict):
        if value.get("t") == "Link":
            yield value["c"][-1][0], plain_inline(value["c"][-2])
        for part in value.values():
            yield from walk_links(part)
    elif isinstance(value, list):
        for part in value:
            yield from walk_links(part)


def main():
    rows = sorted(read("families.json"), key=sort_key)
    assert len({r["id"] for r in rows}) == len(rows), "Duplicate entry ID"
    chapters = json.loads((EDITION / "chapter-index.json").read_text())
    navigation = read("proof-navigation.json")
    pages = read("proof-pages.json")
    refs = read("sources.json")
    contribution_file = CATALOGUE / "contributions.json"
    contribution_data = json.loads(contribution_file.read_text()) if contribution_file.exists() else {}
    contributions = contribution_data.get("entries", contribution_data)
    by_url = {r["url"]: r for r in refs}
    assert len(by_url) == len(refs), "Duplicate bibliography URL"

    def source(url, label, provenance=""):
        if not url.startswith(("https://", "http://")) or url in by_url:
            return
        record = {"label": label or url, "url": url,
                  "number": len(refs) + 1, "provenance": provenance}
        refs.append(record)
        by_url[url] = record

    for row in rows:
        for ref in row["sources"]:
            source(ref["url"], ref["label"])
        targets = []
        if row.get("proofSection"):
            targets.append((row["chapter"], row["proofSection"]))
        for extra in row.get("relatedProofs", []):
            targets.append((extra["chapter"], extra["section"]))
        linked = list(navigation.get(row["id"], []))
        for key, title in targets:
            matches = [s for s in chapters[key]["sections"].values() if s["title"] == title]
            assert len(matches) == 1, (row["id"], key, title, len(matches))
            target = {**matches[0], "chapter": key}
            if target["anchor"] not in {s["anchor"] for s in linked}:
                linked.append(target)
        assert linked, "Missing proof locator: " + row["id"]
        navigation[row["id"]] = linked

    proof_text = "\n\n".join((ARCHIVE / "proofs" / ch["file"]).read_text()
                                for ch in chapters.values())
    for name in ["contributions.md", "publication-review.md", "reading-the-index.md"]:
        path = ARCHIVE / "proofs" / name
        if path.exists():
            proof_text += "\n\n" + path.read_text()
    document = json.loads(subprocess.run(
        ["pandoc", "-f", "markdown+tex_math_single_backslash", "-t", "json"],
        input=proof_text, capture_output=True, text=True, check=True).stdout)
    for url, label in walk_links(document):
        source(url, label)
    for record in contributions.values():
        for ref in record.get("sourceLocators", []):
            source(ref["url"], ref.get("label", ref["url"]))
    for record in contribution_data.get("highlights", []):
        for ref in record.get("sources", []):
            source(ref["url"], ref.get("label", ref["url"]))

    statuses = ["Proved", "Claimed", "Partial", "Open", "Not determined"]
    pairs = Counter((r["irStatus"], r["gStatus"]) for r in rows)
    matrix = ["| Irreducibility / Galois group | " + " | ".join(statuses) + " | Total |",
              "|:--|" + "--:|" * 6]
    for a in statuses:
        total = sum(pairs[a, b] for b in statuses)
        if total:
            matrix.append("| " + a + " | " + " | ".join(str(pairs[a, b]) for b in statuses)
                          + " | " + str(total) + " |")
    matrix.append("| **Total** | " + " | ".join("**" + str(sum(pairs[a, b] for a in statuses))
                   + "**" for b in statuses) + " | **" + str(len(rows)) + "** |")
    summary = "\n".join(matrix) + "\n"
    (EDITION / "status-summary.md").write_text(summary)

    intro_path = ARCHIVE / "proofs" / "reading-the-index.md"
    intro = re.sub(r"contains \*\*\d+ entries\*\*", f"contains **{len(rows)} entries**",
                   intro_path.read_text())
    intro_path.write_text(intro)
    parts = ["# How to use this index\n\n" + intro, "# Open questions and proof claims\n\n" + summary]
    for field, status, title in [
        ("irStatus", "Open", "Open irreducibility or factorization questions"),
        ("gStatus", "Open", "Open Galois group questions"),
        ("irStatus", "Claimed", "Irreducibility claims in manuscripts"),
        ("gStatus", "Claimed", "Galois group claims in manuscripts"),
        ("gStatus", "Not determined", "No general Galois determination located"),
    ]:
        selected = [r for r in rows if r[field] == status]
        parts.append("**" + title + "**  \n" + " · ".join(
            f"[{r['name']}](#item-{r['id']})" for r in selected))
    parts.append("# Alphabetical directory")
    letters = sorted({r["name"][0].upper() for r in rows})
    for letter in letters:
        parts.append("**" + letter + "**  \n" + " · ".join(
            f"[{r['name']}](#item-{r['id']})" for r in rows if r["name"][0].upper() == letter))
    for topic in sorted({r["topic"] for r in rows}):
        parts.append("# " + topic)
        for r in (r for r in rows if r["topic"] == topic):
            body = [f"## {r['name']} {{#item-{r['id']}}}",
                    f"**Field** {r['field']}. {r['object']}",
                    f"**Irreducibility · {r['irStatus']}**  \n{r['irr']}",
                    f"**Galois group · {r['gStatus']}**  \n{r['group']}"]
            if r.get("note"):
                body.append(r["note"])
            contribution = contributions.get(r["id"], {})
            if contribution.get("author"):
                kinds = contribution.get("contributionType", [])
                if isinstance(kinds, str):
                    kinds = [kinds]
                body.append("**Contribution by " + contribution["author"] + "**  \n"
                            + "; ".join(kinds) + ". " + contribution.get("contribution", ""))
            if r.get("reviewStatus") and r["reviewStatus"] != "Carried forward":
                body.append("**This revision:** " + r["reviewStatus"] + ". " + r.get("reviewNote", ""))
            body.append("**References**  \n" + "  \n".join(
                f"[&#91;{by_url[s['url']]['number']}&#93;](#source-{by_url[s['url']]['number']}) "
                + s["label"] + (" · " + s["locator"] if s.get("locator") else "") + "."
                for s in r["sources"]))
            body.append("**Proof companion**  \n" + " · ".join(
                "*" + q["title"] + "*, p. " + str(pages.get(q["anchor"], "pending"))
                for q in navigation[r["id"]]) + ".")
            parts.append("\n\n".join(body))
    parts.append("# References")
    for ref in refs:
        parts.append(f"[&#91;{ref['number']}&#93;]{{#source-{ref['number']}}}  "
                     + f"[{ref['label']}](<{ref['url']}>)"
                     + (" · " + ref["provenance"] if ref.get("provenance") else ""))
    (EDITION / "catalogue.md").write_text("\n\n".join(parts) + "\n")
    write("families.json", rows)
    write("sources.json", refs)
    write("proof-navigation.json", navigation)

    with (CATALOGUE / "families.csv").open("w", newline="") as stream:
        out = csv.writer(stream)
        out.writerow(["Entry ID", "Family", "Subject", "Field", "Polynomial", "Irreducibility status",
                      "Irreducibility filter", "Irreducibility", "Galois status", "Galois group", "Scope notes",
                      "Proof chapter", "Proof section and page", "Source references and locators", "Source URLs",
                      "Revision coverage", "Revision notes", "Contribution author", "Contribution categories",
                      "Contribution", "Priority statement", "Contribution source locators"])
        for r in rows:
            contribution = contributions.get(r["id"], {})
            kinds = contribution.get("contributionType", [])
            if isinstance(kinds, str):
                kinds = [kinds]
            out.writerow([r["id"], r["name"], r["topic"], r["field"], r["object"], r["irStatus"],
                          r["outcome"], r["irr"], r["gStatus"], r["group"], r["note"],
                          chapters[r["chapter"]]["title"],
                          " | ".join(q["title"] + ", p. " + str(pages.get(q["anchor"], "pending"))
                                     for q in navigation[r["id"]]),
                          " | ".join(s["label"] + (" · " + s["locator"] if s.get("locator") else "")
                                     for s in r["sources"]),
                          " | ".join(s["url"] for s in r["sources"]),
                          r.get("reviewStatus", "Carried forward"), r.get("reviewNote", ""),
                          contribution.get("author", ""), " | ".join(kinds),
                          contribution.get("contribution", ""), contribution.get("priority", ""),
                          " | ".join(s.get("label", s["url"]) + (" · " + s["locator"] if s.get("locator") else "")
                                     + " — " + s["url"] for s in contribution.get("sourceLocators", []))])
    with (CATALOGUE / "family-sources.csv").open("w", newline="") as stream:
        out = csv.writer(stream)
        out.writerow(["Entry ID", "Family", "Reference number", "Reference as cited for this family",
                      "Locator", "Edition or publication", "URL"])
        for r in rows:
            for ref in r["sources"]:
                out.writerow([r["id"], r["name"], by_url[ref["url"]]["number"], ref["label"],
                              ref.get("locator", ""), by_url[ref["url"]].get("provenance", ""), ref["url"]])
    print(json.dumps({"entries": len(rows), "sources": len(refs), "chapters": len(chapters),
                      "statuses": {a + " / " + b: n for (a, b), n in pairs.items()}}, indent=2))


if __name__ == "__main__":
    main()
