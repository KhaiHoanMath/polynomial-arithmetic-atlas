#!/usr/bin/env python3
"""Check the preserved further-family reports against their authored HTML.

Run from any directory with Python 3; only the standard library is required.
The check is read-only and does not import or call the manuscript renderer.

Every source-delimited mathematical expression is compared in order. Only
whitespace, equivalent declared macros, equation labels/tags, empty groups and
alignment layout are normalized. Mathematical operators, indices, numbers,
array contents, punctuation and multiplicities remain part of the comparison.
Arithmetic theorem counters, equation tags and compiled-label references are
checked separately, including the overview and otherwise unlabelled statements.
The composition check uses the report's explicit \\( ... \\) and \\[ ... \\]
math conventions; it does not attempt to interpret arbitrary Markdown prose.

This guards two observed conversion failures: a leading coefficient operator
``[x^delta]`` swallowed as an alignment option, and a shared-counter remark
displayed with Pandoc's unrelated default number.
"""

from __future__ import annotations

import difflib
import html
import json
import re
from pathlib import Path

if not __debug__:
    raise RuntimeError("Render fidelity checks require assertions; run without Python -O.")

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "literature/manuscripts/2026-12-11-further"
CONFIG = json.loads((ROOT / "scripts/further-family-chapters.json").read_text())
OUTPUT = ROOT / "content/named-updates" / CONFIG["folder"]


def argument(text: str, start: int) -> tuple[str, int]:
    """Read one brace-balanced argument from these preserved source files."""
    assert text[start] == "{"
    index, depth = start + 1, 1
    while depth:
        if index >= len(text):
            raise ValueError("Unclosed TeX argument")
        if text[index] == "{":
            depth += 1
        elif text[index] == "}":
            depth -= 1
        index += 1
    return text[start + 1:index - 1], index


def math_units(text: str) -> list[str]:
    """Read explicit inline/display math and top-level AMS display environments."""
    opener = re.compile(
        r"\\\[|\\\(|(?<!\\)\$|"
        r"\\begin\{(?:equation\*?|align\*?|gather\*?|multline\*?)\}"
    )
    result, index = [], 0
    while match := opener.search(text, index):
        token = match[0]
        end = {r"\[": r"\]", r"\(": r"\)", "$": "$"}.get(token)
        if end is None:
            end = token.replace("begin", "end")
        stop = text.find(end, match.end())
        if stop < 0:
            raise ValueError("Unclosed mathematics: " + token)
        result.append(text[match.end():stop])
        index = stop + len(end)
    return result


def remove_command_argument(text: str, command: str) -> str:
    pattern = re.compile(r"\\" + command + r"\s*\{")
    while match := pattern.search(text):
        _, end = argument(text, match.end() - 1)
        text = text[:match.start()] + text[end:]
    return text


def normalized_math(text: str) -> str:
    text = html.unescape(text)
    for command in ("label", "tag"):
        text = remove_command_argument(text, command)
    macros = {
        "Q": r"\mathbb Q", "Z": r"\mathbb Z", "C": r"\mathbb C",
        "Res": r"\operatorname{Res}", "Disc": r"\operatorname{Disc}",
        "Gal": r"\operatorname{Gal}",
    }
    for macro, value in macros.items():
        text = re.sub(r"\\" + macro + r"(?![A-Za-z])", lambda _: value, text)
    for operator in ("Res", "Disc", "Gal"):
        text = text.replace(
            r"\mathop{\mathrm{" + operator + "}}",
            r"\operatorname{" + operator + "}",
        )
    text = re.sub(r"\\(?:begin|end)\{(?:split|aligned|align\*?)\}", "", text)
    text = text.replace(r"\\", "").replace("&", "").replace("{}", "")
    text = re.sub(r"\\(?:notag|nonumber)\b", "", text)
    return re.sub(r"\s+", "", text)


def compare_math(source: str, rendered: str, slug: str, problems: list) -> dict:
    left_units, right_units = math_units(source), math_units(rendered)
    left = "".join(map(normalized_math, left_units))
    right = "".join(map(normalized_math, right_units))
    if left != right:
        comparison = difflib.SequenceMatcher(a=left, b=right, autojunk=False)
        changes = [
            {"operation": kind, "source": left[a:b][:160], "html": right[c:d][:160]}
            for kind, a, b, c, d in comparison.get_opcodes() if kind != "equal"
        ]
        problems.append({"type": "mathematics", "chapter": slug, "changes": changes})
    return {"source_units": len(left_units), "source_characters": len(left)}


def compiled_labels(aux: str) -> dict[str, str]:
    labels = {}
    for match in re.finditer(r"\\newlabel\{([^}]+)\}\{", aux):
        if match[1] in labels:
            raise ValueError("Duplicate compiled label: " + match[1])
        labels[match[1]] = argument(aux, match.end())[0]
    for key in list(labels):
        value = re.sub(r"\\ref\s*\{([^}]+)\}", lambda m: labels[m[1]], labels[key])
        labels[key] = value.strip("{}")
        if not re.fullmatch(r"[A-Za-z0-9.]+", labels[key]):
            raise ValueError("Unresolved compiled label: " + key)
    return labels


def alignment_row_count(body: str) -> int:
    """Count only top-level rows, preserving line breaks inside substack groups."""
    depth, count, index = 0, 1, 0
    while index < len(body):
        if body[index:index + 2] == r"\\" and depth == 0:
            count += 1
            index += 2
            continue
        if body[index] == "\\":
            index += 2
            continue
        if body[index] == "{":
            depth += 1
        elif body[index] == "}":
            depth -= 1
        index += 1
    assert depth == 0
    return count


def expected_equation_tags(source: str, section: int, labels: dict) -> list[str]:
    events, counter = [], 0
    for match in re.finditer(r"\\begin\{(equation|align)\}([\s\S]*?)\\end\{\1\}", source):
        if re.search(r"\\(?:tag|notag|nonumber)\b", match[2]):
            raise ValueError("A changed numbered display needs an explicit numbering review")
        count = alignment_row_count(match[2]) if match[1] == "align" else 1
        for row in range(count):
            counter += 1
            events.append((match.start() + row / 10, f"{section}.{counter}"))
    for match in re.finditer(r"\\tag\{", source):
        value = argument(source, match.end() - 1)[0]
        value = re.sub(r"\\ref\s*\{([^}]+)\}", lambda m: labels[m[1]], value)
        value = value.replace(r"\(", "").replace(r"\)", "")
        events.append((match.start(), value))
    return [value for _, value in sorted(events)]


def check_arithmetic(problems: list) -> dict:
    source = (SOURCE / "arithmetic.tex").read_text()
    source = re.sub(r"(?<!\\)%[^\n]*", "", source)
    chapters = [row for row in CONFIG["chapters"] if row["source"] == "arithmetic"]
    pages = {row["slug"]: (OUTPUT / (row["slug"] + ".html")).read_text() for row in chapters}
    sections = list(re.finditer(r"\\section\{", source))
    assert len(sections) + 1 == len(chapters)
    labels = compiled_labels((SOURCE / "arithmetic.aux").read_text())
    overview = re.search(r"\\section\*\{How to read this memorandum\}", source)
    assert overview is not None
    counts = compare_math(source[overview.start():sections[0].start()], pages[chapters[0]["slug"]], chapters[0]["slug"], problems)
    statements = tags = 0
    for number, start in enumerate(sections, 1):
        end = sections[number].start() if number < len(sections) else len(source)
        fragment = source[start.start():end]
        slug = chapters[number]["slug"]
        rendered = pages[slug]
        kinds = re.findall(r"\\begin\{(theorem|lemma|proposition|corollary|remark|definition|example)\}", fragment)
        expected = [(kind.title(), f"{number}.{index}") for index, kind in enumerate(kinds, 1)]
        actual = re.findall(r"<(?:strong|em)>(Theorem|Lemma|Proposition|Corollary|Remark|Definition|Example) ([0-9.]+)</(?:strong|em)>", rendered)
        if actual != expected:
            problems.append({"type": "theorem_counter", "chapter": slug, "expected": expected, "actual": actual})
        statements += len(expected)
        expected_tags = expected_equation_tags(fragment, number, labels)
        actual_tags = re.findall(r"\\tag\{([^}]+)\}", rendered)
        if expected_tags != actual_tags:
            problems.append({"type": "equation_tags", "chapter": slug, "expected": expected_tags, "actual": actual_tags})
        tags += len(expected_tags)
        row = compare_math(fragment, rendered, slug, problems)
        for key, value in row.items():
            counts[key] += value

    owners = {}
    for slug, body in pages.items():
        for identifier in re.findall(r'id="([^"]+)"', body):
            owners.setdefault(identifier, []).append(slug)
    references = 0
    for label, number in labels.items():
        identifier = "ffi-" + re.sub(r"[^A-Za-z0-9-]", "-", label).lower()
        candidates = owners.get(identifier, [])
        if len(candidates) != 1:
            problems.append({"type": "label_anchor", "label": label, "owners": candidates})
            continue
        owner = candidates[0]
        for slug, body in pages.items():
            for match in re.finditer(r'<a href="([^"]*#' + re.escape(identifier) + r')">([^<]*)</a>', body):
                href = ("#" if owner == slug else owner + ".html#") + identifier
                if match[1] != href or match[2].strip("()") != number:
                    problems.append({"type": "reference", "chapter": slug, "label": label, "expected_href": href, "expected_number": number, "actual": match.groups()})
                references += 1
    return {"chapters": len(chapters), "numbered_statements": statements, "equation_tags": tags, "compiled_labels": len(labels), "references": references, **counts}


def check_composition(problems: list) -> dict:
    source = (SOURCE / "composition.md").read_text()
    chapters = [row for row in CONFIG["chapters"] if row["source"] == "composition"]
    starts = list(re.finditer(r"^# .+$", source, re.M))
    assert len(starts) == len(chapters)
    counts = {"source_units": 0, "source_characters": 0}
    supplements = []
    supplement_files = {
        "meixner-polynomial-compositions": "krawtchouk-rational-boundary.html",
    }
    for index, start in enumerate(starts):
        end = starts[index + 1].start() if index + 1 < len(starts) else len(source)
        fragment = source[start.start():end]
        slug = chapters[index]["slug"]
        rendered = (OUTPUT / (slug + ".html")).read_text()
        if slug in supplement_files:
            filename = supplement_files[slug]
            supplement = (SOURCE / filename).read_text()
            # An explicitly preserved addition has its own source. Require
            # exact inclusion once; never silently discard an unknown formula.
            if not supplement or rendered.count(supplement) != 1:
                problems.append({"type": "supplement", "chapter": slug, "source": filename, "exact_occurrences": rendered.count(supplement)})
            else:
                rendered = rendered.replace(supplement, "", 1)
            supplements.append({"source": filename, "source_units": len(math_units(supplement))})
        row = compare_math(fragment, rendered, slug, problems)
        for key, value in row.items():
            counts[key] += value
    return {"chapters": len(chapters), **counts, "separately_preserved_supplements": supplements}


def main() -> int:
    problems = []
    arithmetic = check_arithmetic(problems)
    composition = check_composition(problems)
    result = {"all_checks_pass": not problems, "arithmetic": arithmetic, "composition": composition, "problems": problems}
    print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
