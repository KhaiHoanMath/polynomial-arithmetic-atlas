#!/usr/bin/env python3
"""Package the explicitly authorized public catalogue, notes and verification files.

Run refresh_catalogue.py and rebuild.py first. This script never uploads files;
it writes the exact export allowlist and SHA-256 values checked by npm run check.
The verification ZIP omits its own outer release manifest to avoid self-hashing.
"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import json

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "research" / "named-polynomials"
DESTINATION = ROOT / "static" / "named-polynomials"
DATE = "2026-12-06"
AUTHOR = "Khai-Hoan Nguyen-Dang"


def digest(path):
    raw = path.read_bytes()
    return {"bytes": len(raw), "sha256": sha256(raw).hexdigest()}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--pdf-dir", type=Path, required=True)
    args = parser.parse_args()
    DESTINATION.mkdir(parents=True, exist_ok=True)
    entries = json.loads((ARCHIVE / "catalogue/families.json").read_text())
    sources = json.loads((ARCHIVE / "catalogue/sources.json").read_text())
    chapters = json.loads((ARCHIVE / "edition/chapter-index.json").read_text())
    exports = []
    for name, label in [
        ("named-polynomial-catalogue.pdf", "Catalogue PDF"),
        ("named-polynomial-proofs.pdf", "Proof notes PDF"),
        ("families.csv", "Catalogue CSV"),
        ("families.json", "Catalogue JSON"),
        ("contributions.json", "Contributions JSON"),
    ]:
        source = args.pdf_dir / name if name.endswith(".pdf") else ARCHIVE / "catalogue" / name
        target = DESTINATION / name
        copyfile(source, target)
        record = {"path": name, "label": label, **digest(target)}
        if name.endswith(".pdf"):
            import fitz
            with fitz.open(target) as document:
                assert document.metadata.get("author") == AUTHOR, "Missing PDF authorship"
                record["pages"] = len(document)
                record["label"] += " (" + str(len(document)) + " pages)"
        exports.append(record)

    release = {"author": AUTHOR, "date": DATE, "scope": "Public research edition; historical priority is qualified in each contribution record.",
               "entries": len(entries), "chapters": len(chapters), "sourceURLs": len(sources),
               "statuses": {field: dict(Counter(r[field] for r in entries)) for field in ["irStatus", "gStatus"]}}
    excluded_parts = {"node_modules", "__pycache__", ".git", "rebuilt"}
    excluded_paths = {"catalogue/public-release.json", "SHA256SUMS", "PUBLICATION.json"}
    files = [(p.relative_to(ARCHIVE).as_posix(), p.read_bytes()) for p in sorted(ARCHIVE.rglob("*"))
             if p.is_file() and not excluded_parts.intersection(p.relative_to(ARCHIVE).parts)
             and p.relative_to(ARCHIVE).as_posix() not in excluded_paths
             and p.suffix not in {".pyc", ".pyo"}]
    files.append(("PUBLICATION.json", (json.dumps({**release, "exports": exports}, ensure_ascii=False, indent=2) + "\n").encode()))
    checksums = "".join(sha256(raw).hexdigest() + "  " + name + "\n" for name, raw in files)
    files.append(("SHA256SUMS", checksums.encode()))
    zip_path = DESTINATION / "named-polynomial-verification.zip"
    with ZipFile(zip_path, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for name, raw in files:
            info = ZipInfo("named-polynomial-verification/" + name, date_time=(2026, 12, 6, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, raw, compress_type=ZIP_DEFLATED, compresslevel=9)
    exports.append({"path": zip_path.name, "label": "Verification archive", "files": len(files), **digest(zip_path)})
    release["exports"] = exports
    (ARCHIVE / "catalogue/public-release.json").write_text(json.dumps(release, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(release, indent=2))


if __name__ == "__main__":
    main()
