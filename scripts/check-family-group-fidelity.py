#!/usr/bin/env python3
"""Independently check the reviewed family Markdown against its HTML build input.

Only the Python standard library is required. No renderer, Pandoc, or symbolic
algebra package is imported. Stored Markdown and HTML SHA256 values are checked;
the attachment/preparation hashes are provenance, not locally stored artifacts.

The reviewed chapter, proof-file and catalogue-record inventories must match the build configuration.
All four mathematical delimiters are recognized outside code/comments. Ordered
expressions must agree exactly after HTML entity decoding and whitespace removal;
TeX commands, punctuation, braces, and TeX row breaks are never rewritten. Inline
and display delimiters are equivalent only within their respective categories.

The check also rejects duplicate IDs/tags/labels, missing explicit source IDs,
unresolved TeX references, broken links within this manifest, and clear prose
formula references. Bibliography citations and explicitly external references
are not mistaken for local equation numbers. This is a fidelity/reference gate,
not a verifier of the mathematical arguments or all prose cross-references.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = "literature/manuscripts/2026-12-12-family-groups/source-manifest.json"
OPENERS = {r"\(": (r"\)", "inline"), r"\[": (r"\]", "display"),
           "$$": ("$$", "display"), "$": ("$", "inline")}
LABEL_RE = re.compile(r"\\label\{([^{}]+)\}")
TEX_REF_RE = re.compile(r"\\(?:eqref|ref|autoref|[cC]ref)\*?\{([^{}]+)\}")
PROSE_REF_RE = re.compile(r"\(([A-Z][A-Za-z0-9]*(?:[-.][A-Za-z0-9]+)*|\d+(?:\.\d+)*[a-z]?)\)")
REF_PREFIX_RE = re.compile(
    r"\b(?:equations?|formulas?|identit(?:y|ies)|relations?|conditions?|bounds?|"
    r"by|from|using|see|in|of|with|proves?|gives?)\s*$", re.I)
BIBLIOGRAPHY_RE = re.compile(r"\b(?:sources|references|bibliography|literature|provenance|dependencies|proof inputs)\b", re.I)
EXTERNAL_CONTEXT_RE = re.compile(
    r"\b(?:in (?:the )?(?:shared|companion|cited|original|published)|"
    r"(?:shared|companion) (?:monodromy|proof|chapter)|"
    r"DLMF|Szeg[oő]|Macdonald['’]s|Milne['’]s)\b", re.I)
NAMED_CITATION_RE = re.compile(
    r"\b[A-Z][\w–—-]+,\s*(?:(?:§\s*[\d.]+|Theorem\s+[\d.]+),\s*)+equations?\b")


def blank(text: str) -> str:
    return re.sub(r"[^\n]", " ", text)


def escaped(text: str, pos: int) -> bool:
    start = pos
    while start and text[start - 1] == "\\":
        start -= 1
    return (pos - start) % 2 == 1


def markdown_without_code(text: str) -> str:
    """Mask code/comments with equal-length spaces, preserving line locations."""
    text = re.sub(r"<!--[\s\S]*?-->", lambda m: blank(m.group()), text)
    lines = text.splitlines(keepends=True)
    fence = None
    for i, line in enumerate(lines):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line.rstrip("\n"))
        if fence:
            lines[i] = blank(line)
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence = marker[1]
            lines[i] = blank(line)
    if fence:
        raise ValueError("unclosed Markdown code fence")
    text = "".join(lines)
    # Backtick spans use matching runs; backticks inside a math expression are
    # unusual here and are deliberately not treated as mathematical syntax.
    return re.sub(r"(?<!`)(`+)(?!`)([\s\S]*?)(?<!`)\1(?!`)",
                  lambda m: blank(m.group()), text)


@dataclass(frozen=True)
class Expression:
    kind: str
    tex: str
    start: int
    end: int
    line: int

    def normalized(self) -> tuple[str, str]:
        # Token boundaries matter: '\\alpha b' must not compare equal to the
        # different control word '\\alphab' merely by deleting its space.
        tokens = re.findall(r"\\[A-Za-z]+|\\[^\s]|[^\s]", html.unescape(self.tex))
        return self.kind, json.dumps(tokens, ensure_ascii=False, separators=(",", ":"))


def expressions(text: str) -> list[Expression]:
    found = []
    pos = 0
    while pos < len(text):
        opener = next((x for x in OPENERS if text.startswith(x, pos) and not escaped(text, pos)), None)
        if opener is None:
            if text.startswith((r"\)", r"\]"), pos) and not escaped(text, pos):
                raise ValueError(f"unmatched math closer at line {text.count(chr(10), 0, pos) + 1}")
            pos += 1
            continue
        closer, kind = OPENERS[opener]
        start = pos
        pos += len(opener)
        body_start = pos
        while pos < len(text):
            if text.startswith(closer, pos) and not escaped(text, pos):
                # A single-dollar pair cannot consume half a double delimiter.
                if closer != "$" or not (text.startswith("$$", pos) or (pos and text[pos - 1] == "$")):
                    break
            pos += 1
        if pos == len(text):
            raise ValueError(f"unclosed {opener!r} math delimiter at line {text.count(chr(10), 0, start) + 1}")
        tex = text[body_start:pos]
        if not tex.strip():
            raise ValueError(f"empty math expression at line {text.count(chr(10), 0, start) + 1}")
        pos += len(closer)
        found.append(Expression(kind, tex, start, pos, text.count("\n", 0, start) + 1))
    return found


class VisibleHTML(HTMLParser):
    """Read the TeX input as users see it; retain IDs, links and section spans."""
    SKIP = {"code", "pre", "script", "style"}
    BLOCK = {"p", "div", "section", "li", "tr", "td", "th", "table", "blockquote", "ul", "ol"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.length = 0
        self.hidden = []
        self.ids = []
        self.links = []
        self.open_links = []
        self.headings = []
        self.open_heading = None
        self.list_stack = []
        self.enumerations = []

    def append(self, value: str):
        self.parts.append(value)
        self.length += len(value)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if self.hidden:
            if tag in self.SKIP:
                self.hidden.append(tag)
            return
        if tag in self.SKIP:
            self.hidden.append(tag)
            self.append(" ")
            return
        if tag in self.BLOCK or re.fullmatch(r"h[1-6]", tag) or tag == "br":
            self.append("\n")
        if tag == "a":
            self.open_links.append((attrs.get("href", ""), self.length))
        if re.fullmatch(r"h[1-6]", tag):
            self.open_heading = (int(tag[1]), self.length)
        if tag in {"ol", "ul"}:
            self.list_stack.append([tag, int(attrs.get("start", "1")) - 1])
        if tag == "li" and self.list_stack and self.list_stack[-1][0] == "ol":
            self.list_stack[-1][1] += 1
            self.enumerations.append((str(self.list_stack[-1][1]), self.length))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag in self.SKIP:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if self.hidden:
            if tag == self.hidden[-1]:
                self.hidden.pop()
            return
        if tag == "a" and self.open_links:
            href, start = self.open_links.pop()
            self.links.append((href, start, self.length))
        if re.fullmatch(r"h[1-6]", tag) and self.open_heading:
            level, start = self.open_heading
            self.headings.append((level, start, self.length))
            self.open_heading = None
        if tag in self.BLOCK or re.fullmatch(r"h[1-6]", tag):
            self.append("\n")
        if tag in {"ol", "ul"} and self.list_stack:
            self.list_stack.pop()

    def handle_data(self, data):
        if not self.hidden:
            self.append(data)

    @property
    def text(self):
        return "".join(self.parts)


def duplicates(values):
    return sorted(k for k, count in Counter(values).items() if count > 1)


def short(value, limit=180):
    value = " ".join(value.split())
    return value if len(value) <= limit else value[:limit] + "…"


def math_mismatches(source, rendered):
    errors = []
    if len(source) != len(rendered):
        errors.append(f"formula count: Markdown {len(source)}; HTML {len(rendered)}")
    for i, (left, right) in enumerate(zip(source, rendered), 1):
        if left.normalized() != right.normalized():
            errors.append(f"formula {i}, Markdown line {left.line}: {left.kind} {short(left.tex)!r} != HTML {right.kind} {short(right.tex)!r}")
            if len(errors) >= 5:
                break
    return errors


def local_target(href, slug, chapters):
    url = urlsplit(href)
    if url.scheme or url.netloc:
        return None
    if not url.path:
        return chapters.get(slug)
    return chapters.get(Path(unquote(url.path)).stem)


def check_references(chapter, chapters):
    errors = []
    checked = 0
    reader = chapter["reader"]
    labels = chapter["labels"]
    tags = chapter["tags"]
    text = reader.text
    for match in TEX_REF_RE.finditer(text):
        for key in match[1].split(","):
            key = key.strip()
            checked += 1
            if key not in labels:
                errors.append(f"unresolved TeX reference {key!r}; use an actual label or an explicit cross-note link")
    for href, _, _ in reader.links:
        url = urlsplit(href)
        target = local_target(href, chapter["slug"], chapters)
        if target is not None and url.fragment:
            checked += 1
            if unquote(url.fragment) not in target["reader"].ids:
                errors.append(f"missing local/cross-note anchor: {href}")

    # Mask expressions before scanning prose: f(0), tuples, and group notation
    # are not references. Preserve positions for links and heading boundaries.
    prose = list(text)
    for item in chapter["html_math"]:
        prose[item.start:item.end] = blank(text[item.start:item.end])
    prose = "".join(prose)
    bibliography = []
    for index, (level, start, end) in enumerate(reader.headings):
        if BIBLIOGRAPHY_RE.search(text[start:end]):
            boundary = next((s for l, s, _ in reader.headings[index + 1:] if l <= level), len(text))
            bibliography.append((start, boundary))
    previous_end = -100
    for match in PROSE_REF_RE.finditer(prose):
        if any(start <= match.start() < end for start, end in bibliography):
            continue
        key = match[1]
        prefix = prose[max(0, match.start() - 90):match.start()]
        suffix = prose[match.end():match.end() + 35]
        chain = match.start() - previous_end < 15 and re.fullmatch(r"[\s,–—-]*(?:(?:and|or|through|to)\s*)?", prose[previous_end:match.start()])
        clear = key in tags or REF_PREFIX_RE.search(prefix) or re.match(r"\s+(?:with|gives|says|shows|implies|yields)\b", suffix) or chain
        if not clear:
            continue
        previous_end = match.end()
        linked = next(((href, start, end) for href, start, end in reader.links if start <= match.start() and match.end() <= end), None)
        if linked:
            href = linked[0]
            target = local_target(href, chapter["slug"], chapters)
            if target is None:
                continue  # Explicit citation to another source.
            checked += 1
            if key not in target["tags"]:
                errors.append(f"formula reference ({key}) is absent from its linked note: {href}")
            continue
        # Explicitly attributed prose references are outside the local namespace.
        paragraph_start = prose.rfind("\n\n", 0, match.start()) + 2
        paragraph_end = prose.find("\n\n", match.end())
        if paragraph_end < 0:
            paragraph_end = len(prose)
        context = prose[paragraph_start:paragraph_end]
        if EXTERNAL_CONTEXT_RE.search(context) or NAMED_CITATION_RE.search(context):
            continue
        # A linked sentence such as "The [shared proof] gives (7)--(10)"
        # attributes its numbers to that unique linked note without requiring
        # the number itself to be the hyperlink's text.
        targets = {target["slug"]: target
                   for href, start, end in reader.links
                   if paragraph_start <= start < paragraph_end
                   and (target := local_target(href, chapter["slug"], chapters)) is not None
                   and target["slug"] != chapter["slug"]}
        if len(targets) == 1:
            target = next(iter(targets.values()))
            if key in target["tags"]:
                checked += 1
                continue
        # Numbered hypotheses in a locally displayed list are not equations.
        heading_start = max((start for _, start, _ in reader.headings if start < match.start()), default=0)
        local_items = {number for number, start in reader.enumerations if heading_start <= start < match.start()}
        if key in local_items and re.search(r"\b(?:hypothesis|assumption|item|part|permutation in)\s*$", prefix, re.I):
            checked += 1
            continue
        checked += 1
        if key not in tags:
            errors.append(f"unresolved local formula reference ({key}): {short(context, 220)!r}")
    return errors, checked


def repository_path(root, value):
    path = (root / value).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f"manifest path leaves repository: {value}")
    return path


def build_inventory_errors(root: Path, records, config_path):
    """Bind the proof review to the chapters and files actually read by build."""
    errors = []
    try:
        config = json.loads(repository_path(root, config_path).read_text(encoding='utf-8'))
        configured = config['chapters']
        expected = {item['slug']: item for item in configured}
        actual = {item['slug']: item for item in records}
        if len(expected) != len(configured):
            errors.append('duplicate configured family-group chapter slug')
        if set(expected) != set(actual):
            errors.append('build/source chapter inventory mismatch: missing=' +
                          repr(sorted(set(expected) - set(actual))) + ', extra=' +
                          repr(sorted(set(actual) - set(expected))))
        for slug in sorted(set(expected) & set(actual)):
            edition = expected[slug]
            folder = repository_path(root, 'content/named-updates/' + edition['folder'])
            edition_path = repository_path(root, str(folder / edition['manifest']))
            update = json.loads(edition_path.read_text(encoding='utf-8'))
            proof_files = [repository_path(root, str(folder / name))
                           for name in update['proofFiles']]
            reviewed_file = repository_path(root, actual[slug]['html'])
            if proof_files != [reviewed_file]:
                errors.append(f'{slug}: build proofFiles differ from the reviewed HTML input')
            build_ids = [row['id'] for row in update['entries']]
            if actual[slug].get('recordIds') != build_ids:
                errors.append(f'{slug}: build entry IDs differ from reviewed recordIds')
    except (KeyError, OSError, TypeError, ValueError) as error:
        errors.append('cannot bind reviewed sources to the build inventory: ' + str(error))
    return errors


def verify(root: Path, manifest_path: Path, config_path="scripts/family-group-chapters.json"):
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    records = manifest.get("chapters", [])
    errors = build_inventory_errors(root, records, config_path)
    chapters = {}
    hashes = 0
    for key in ("slug", "markdown", "html"):
        repeated = duplicates(item.get(key, "") for item in records)
        if repeated:
            errors.append(f"duplicate manifest {key}: {repeated}")
    if not records:
        errors.append("manifest has no chapters")
    for item in records:
        slug = item.get("slug", "<missing slug>")
        try:
            texts = {}
            for kind in ("markdown", "html"):
                path = repository_path(root, item[kind])
                data = path.read_bytes()
                digest = hashlib.sha256(data).hexdigest()
                expected = item.get(kind + "Sha256", "")
                if not re.fullmatch(r"[0-9a-f]{64}", expected) or digest != expected:
                    errors.append(f"{slug}: {kind} SHA256 mismatch (expected {expected!r}, actual {digest})")
                else:
                    hashes += 1
                texts[kind] = data.decode("utf-8")
            source = markdown_without_code(texts["markdown"])
            source_math = expressions(source)
            reader = VisibleHTML()
            reader.feed(texts["html"])
            reader.close()
            html_math = expressions(reader.text)
            errors.extend(f"{slug}: {message}" for message in math_mismatches(source_math, html_math))
            repeated_ids = duplicates(reader.ids)
            if repeated_ids:
                errors.append(f"{slug}: duplicate HTML IDs {repeated_ids}")
            # Explicit IDs in raw Markdown HTML must survive the conversion.
            source_ids = re.findall(r"\bid\s*=\s*['\"]([^'\"]+)['\"]", source)
            if duplicates(source_ids):
                errors.append(f"{slug}: duplicate explicit Markdown IDs {duplicates(source_ids)}")
            missing_ids = sorted(set(source_ids) - set(reader.ids))
            if missing_ids:
                errors.append(f"{slug}: source IDs missing from HTML: {missing_ids}")
            tags = []
            labels = []
            for expression in source_math:
                tags.extend(re.findall(r"\\tag\*?\{([^{}]+)\}", expression.tex))
                labels.extend(LABEL_RE.findall(expression.tex))
            if duplicates(tags) or duplicates(labels):
                errors.append(f"{slug}: duplicate equation tags/labels: {duplicates(tags)}, {duplicates(labels)}")
            chapters[slug] = {"slug": slug, "reader": reader, "html_math": html_math,
                              "source_math": source_math, "tags": set(tags), "labels": set(labels)}
        except (KeyError, OSError, UnicodeError, ValueError) as error:
            errors.append(f"{slug}: {error}")
    reference_count = 0
    for slug, chapter in chapters.items():
        issues, checked = check_references(chapter, chapters)
        errors.extend(f"{slug}: {issue}" for issue in issues)
        reference_count += checked
    details = [{"slug": slug, "expressions": len(c["source_math"]),
                "ids": len(c["reader"].ids), "equationTags": len(c["tags"]),
                "mathSha256": hashlib.sha256("\n".join(kind + ":" + tex for kind, tex in
                    (x.normalized() for x in c["source_math"])).encode()).hexdigest()}
               for slug, c in chapters.items()]
    return {"status": "FAIL" if errors else "PASS", "chapters": len(chapters),
            "verifiedFileHashes": hashes, "mathematicalExpressions": sum(c["expressions"] for c in details),
            "checkedFormulaAndAnchorReferences": reference_count, "details": details, "errors": errors}


def self_test():
    """Mutation checks show that formula, hash and reference failures are real."""
    md = r"""# Fixture
<span id="theorem"></span>
Inline $x_1+1$; also \(a<b\).
$$x^2=1\tag{A1}$$
\[u&amp;v\]
By (A1), use [the theorem](#theorem).
Literal `\(ignored\)` and escaped \$ text.
"""
    body = r"""<span id="theorem"></span><p>Inline \(x_1+1\); also \(a&lt;b\).</p>
<p>\[ x^2 = 1\tag{A1} \]</p><div>\[u&amp;v\]</div>
<p>By (A1), use <a href="#theorem">the theorem</a>.</p>
<code>\(ignored\)</code> Literal \$ text."""
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / 'scripts').mkdir()
        inputs = root / 'content/named-updates/fixture'
        inputs.mkdir(parents=True)
        config = {'chapters': [{'slug': 'note', 'folder': 'fixture', 'manifest': 'note.json'}]}
        (root / 'scripts/family-group-chapters.json').write_text(json.dumps(config))
        edition_path = inputs / 'note.json'
        edition = {'proofFiles': ['note.html'], 'entries': [{'id': 'fixture-record'}]}
        edition_path.write_text(json.dumps(edition))
        def run(source, rendered, stale_hash=False):
            (root / "source.md").write_text(source, encoding="utf-8")
            (inputs / "note.html").write_text(rendered, encoding="utf-8")
            item = {"slug": "note", "markdown": "source.md", "html": "content/named-updates/fixture/note.html",
                    "recordIds": ["fixture-record"],
                    "markdownSha256": hashlib.sha256(source.encode()).hexdigest(),
                    "htmlSha256": "0" * 64 if stale_hash else hashlib.sha256(rendered.encode()).hexdigest()}
            path = root / "manifest.json"
            path.write_text(json.dumps({"chapters": [item]}))
            return verify(root, path)
        assert run(md, body)["status"] == "PASS"
        manifest_path = root / 'manifest.json'
        manifest_path.write_text(json.dumps({'chapters': []}))
        assert verify(root, manifest_path)['status'] == 'FAIL', 'omitted build chapter was accepted'
        edition_path.write_text(json.dumps({**edition, 'proofFiles': ['redirected.html']}))
        assert run(md, body)['status'] == 'FAIL', 'redirected proof input was accepted'
        edition_path.write_text(json.dumps({**edition, 'entries': [{'id': 'different-record'}]}))
        assert run(md, body)['status'] == 'FAIL', 'changed catalogue scope was accepted'
        edition_path.write_text(json.dumps(edition))
        for broken in (body.replace("x_1+1", "x_1-1"),
                       body.replace(r"\(a&lt;b\)", ""),
                       body.replace(r"\(x_1+1\)", r"\(a&lt;b\)").replace("also \\(a&lt;b\\)", "also \\(x_1+1\\)"),
                       body + '<span id="theorem"></span>',
                       body.replace('href="#theorem"', 'href="#missing"')):
            assert run(md, broken)["status"] == "FAIL", broken
        assert run(md, body, stale_hash=True)["status"] == "FAIL"
        # A changed reference on both sides cannot pass merely because formulas
        # and hashes still agree; the local tag inventory has to resolve it.
        assert run(md.replace("By (A1)", "By (A2)"), body.replace("By (A1)", "By (A2)"))["status"] == "FAIL"
        assert expressions(r"\[a\\[2pt]b\]")[0].tex == r"a\\[2pt]b"
        assert expressions(r"\(\alpha b\)")[0].normalized() != expressions(r"\(\alphab\)")[0].normalized()
        citation = "Dujella, §15.5, equations (15.29)–(15.31)."
        assert run(md + citation, body + "<p>" + citation + "</p>")["status"] == "PASS"
        enum_md = "\n### Hypotheses\n1. First.\n2. Second.\n\nHypothesis (2) applies."
        enum_html = "<h3>Hypotheses</h3><ol><li>First.</li><li>Second.</li></ol><p>Hypothesis (2) applies.</p>"
        assert run(md + enum_md, body + enum_html)["status"] == "PASS"
        try:
            expressions(r"\(unclosed")
        except ValueError:
            pass
        else:
            raise AssertionError("unclosed delimiter was accepted")
    return {"status": "PASS", "selfTest": "build inventory omissions/redirections/scope changes; formula mutation/deletion/order; duplicate ID, missing anchor/reference, stale hash, delimiters, code and entities"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--manifest", type=Path, default=Path(DEFAULT_MANIFEST))
    parser.add_argument("--config", default="scripts/family-group-chapters.json", help="edition inventory used by the site build")
    parser.add_argument("--json-output", type=Path)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--details", action="store_true", help="include per-note inventories in stdout")
    args = parser.parse_args()
    if args.self_test:
        print(json.dumps(self_test(), ensure_ascii=False))
        return 0
    manifest_path = args.manifest if args.manifest.is_absolute() else args.root / args.manifest
    try:
        report = verify(args.root, manifest_path, args.config)
    except (OSError, ValueError) as error:
        report = {"status": "FAIL", "errors": [str(error)]}
    if args.json_output:
        args.json_output.parent.mkdir(parents=True, exist_ok=True)
        args.json_output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    shown = report if args.details else {k: v for k, v in report.items() if k != "details"}
    print(json.dumps(shown, ensure_ascii=False, indent=2))
    return int(report["status"] != "PASS")


if __name__ == "__main__":
    sys.exit(main())
