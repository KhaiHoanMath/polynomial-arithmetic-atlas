#!/usr/bin/env python3
"""Build the complete dossier from its independently numbered proof articles.

Requires Python 3, PyMuPDF, and tectonic on PATH. Run with --compile to
recompile every article. The overview is always rebuilt. No network data
are needed after TeX dependencies have been cached by tectonic.
"""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import fitz

ROOT = Path(__file__).resolve().parents[1]
ARTICLES = [
    ("Graph Kummer relations and exact constants", "report/graph_kummer_method"),
    ("Every quadratic rational map and rational full orbits", "quadratic_maps/quadratic_zero_shape"),
    ("Cyclic rational maps and every power boundary", "cyclic_maps/cyclic_zero_shape"),
    ("Dickson compositions and full rational orbits", "dickson/dickson_joint_groups"),
    ("Rational Morse fibers and all rational trinomial shifts", "morse/morse_scaled_fibers"),
    ("Singular Meixner: integer grids and retained positive-shape proofs", "graph/meixner_singular_joint_groups"),
    ("Signed rational radicals and all affine singular Meixner shifts", "signed_kummer/signed_rational_meixner"),
    ("Al-Salam--Carlitz blocks and joint fields", "tutte/carlitz_joint_all_shifts"),
    ("Alternative q-Charlier at base minus one", "tutte/alternative_q_charlier_minus_one_joint"),
    ("Alternative q-Charlier at every higher root of unity", "tutte/alternative_q_charlier_higher_root_blocks"),
    ("The quadratic Newton boundary with signed coefficients", "newton/newton_quadratic_joint_groups"),
]

def compile_tex(stem):
    source = ROOT / (stem + ".tex")
    result = subprocess.run(
        ["tectonic", "--keep-logs", source.name], cwd=source.parent,
        text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    if result.returncode:
        raise RuntimeError(result.stdout)
    log = source.with_suffix(".log").read_text(errors="replace")
    problems = [s for s in log.splitlines()
                if "Overfull" in s or "undefined references" in s
                or "Citation" in s and "undefined" in s]
    return problems

def latex_escape(text):
    return text.replace("&", r"\&").replace("_", r"\_")

def preserve_named_links(merged, article, offset):
    """Resolve TeX named destinations before merging; insert_pdf omits them."""
    for local_page, page in enumerate(article):
        for link in page.get_links():
            if link.get("kind") != fitz.LINK_NAMED:
                continue
            name = link.get("nameddest")
            if not name:
                raise RuntimeError("A source named link has no destination name")
            target_page, x, y = article.resolve_link("#" + name)
            if not 0 <= target_page < len(article):
                raise RuntimeError("Unresolved source destination: " + name)
            merged[offset + local_page].insert_link({
                "kind": fitz.LINK_GOTO,
                "from": link["from"],
                "page": offset + target_page,
                "to": fitz.Point(x, y),
                "zoom": link.get("zoom", 0.0),
            })

def make_index(front_pages, counts):
    lines = [r"\begin{longtable}{@{}p{.86\linewidth}r@{}}",
             r"\toprule Article & Page\\\midrule\endhead"]
    offset = front_pages
    for (title, stem), count in zip(ARTICLES, counts):
        lines.append(latex_escape(title) + " & " + str(offset + 1) + r"\\[3pt]")
        offset += count
    lines += [r"\bottomrule\end{longtable}", ""]
    (ROOT / "report/article_index.tex").write_text("\n".join(lines))

def global_page_numbers(doc):
    """Preserve local contents numbers; add distinct global dossier numbers."""
    for number, page in enumerate(doc, 1):
        page.insert_textbox(
            fitz.Rect(page.rect.width-150, page.rect.height-42,
                      page.rect.width-48, page.rect.height-25),
            "Dossier " + str(number), fontsize=8, fontname="Times-Roman",
            align=2, color=(0.35,0.35,0.35),
        )

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--compile", action="store_true")
    parser.add_argument("--output", type=Path,
                        default=ROOT.parent / "output/Factored_Atlas_Galois_groups_2026-12-14.pdf")
    args = parser.parse_args()
    warnings = {}
    if args.compile:
        for _, stem in ARTICLES:
            warnings[stem] = compile_tex(stem)
    counts = []
    for _, stem in ARTICLES:
        with fitz.open(ROOT / (stem + ".pdf")) as doc:
            counts.append(len(doc))
    front_pages = 0
    for _ in range(4):
        make_index(front_pages, counts)
        warnings["report/overview"] = compile_tex("report/overview")
        with fitz.open(ROOT / "report/overview.pdf") as doc:
            new_count = len(doc)
        if new_count == front_pages:
            break
        front_pages = new_count
    else:
        raise RuntimeError("Overview pagination did not stabilize")

    merged = fitz.open()
    toc = []
    sections = [("Overview and exact scope audit", "report/overview")] + ARTICLES
    section_index = []
    for title, stem in sections:
        offset = len(merged)
        with fitz.open(ROOT / (stem + ".pdf")) as article:
            merged.insert_pdf(article, links=True, annots=True)
            preserve_named_links(merged, article, offset)
            toc.append([1, title, offset+1])
            for level, subtitle, pageno in article.get_toc():
                if pageno > 0:
                    toc.append([level+1, subtitle, offset+pageno])
            section_index.append({"title": title, "source": stem+".tex",
                                  "first_page": offset+1, "pages": len(article)})
    merged.set_toc(toc)
    global_page_numbers(merged)
    merged.set_metadata({"title": "Joint Galois groups of factored Atlas families",
                         "author": "Research dossier for the Polynomial Arithmetic Atlas",
                         "subject": "Complete function-field classifications with exact scope audit",
                         "keywords": "Galois groups, Kummer theory, orthogonal polynomials, Meixner"})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    merged.save(args.output, garbage=4, deflate=True)
    merged.close()
    with fitz.open(args.output) as checked:
        bad_links = [(i+1, link) for i,p in enumerate(checked) for link in p.get_links()
                     if link.get("kind") == fitz.LINK_GOTO
                     and not 0 <= link.get("page", -1) < len(checked)]
        assert not bad_links, bad_links
        info = {"pdf": args.output.name, "pages": len(checked),
                "bookmarks": len(checked.get_toc()), "sections": section_index,
                "invalid_internal_links": bad_links, "compile_warnings": warnings,
                "sha256": hashlib.sha256(args.output.read_bytes()).hexdigest()}
    (ROOT / "report/dossier_build.json").write_text(json.dumps(info, indent=2)+"\n")
    print(json.dumps(info, indent=2))

if __name__ == "__main__":
    main()
