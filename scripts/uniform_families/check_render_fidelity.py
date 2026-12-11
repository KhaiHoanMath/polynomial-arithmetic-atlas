#!/usr/bin/env python3
"""Compare every equation in the two uploaded TeX files with the proof pages.

This independent, read-only check does not call or import the renderer and
does not require Pandoc. It checks the original source hashes, the ordered
mathematical expressions, all chapter anchors and the per-chapter digest.
The sole layout adaptation is an unsupported array intercolumn space.
"""
from pathlib import Path
import hashlib
import html
import json
import re

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'literature/manuscripts/2026-12-11-uniform-families'
CONFIG = json.loads((ROOT / 'scripts/uniform-family-chapters.json').read_text())
OUTPUT = ROOT / 'content/named-updates' / CONFIG['folder']


def expressions(text):
    return [a or b for a, b in re.findall(r'\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)', text)]


def normalized(text, equivalent_symbols=True):
    text = html.unescape(text)
    for macro in ('Disc', 'Res'):
        text = re.sub(r'\\' + macro + r'(?![A-Za-z])',
                      lambda _: r'\operatorname{' + macro + '}', text)
    text = text.replace(r'{c|l@{\qquad}c|l}', '{c|lc|l}')
    if equivalent_symbols:
        text = text.replace(r'\smallsetminus', r'\setminus')
    return re.sub(r'\s+', '', text)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    manifest = json.loads((SOURCE / 'source-manifest.json').read_text())
    for item in manifest['reports']:
        data = (SOURCE / item['path']).read_bytes()
        require(hashlib.sha256(data).hexdigest() == item['sha256'], 'Source hash: ' + item['path'])
        require(len(data) == item['bytes'], 'Source length: ' + item['path'])
    portrait = json.loads((SOURCE / 'dynamical-portraits-provenance.json').read_text())
    data = (ROOT / portrait['stored_path']).read_bytes()
    require(hashlib.sha256(data).hexdigest() == portrait['sha256'], 'Dynamical manuscript source hash')
    require(len(data) == portrait['bytes'], 'Dynamical manuscript source length')
    totals = {}
    for report in ('uniform', 'round2'):
        expected = expressions((SOURCE / (report + '.tex')).read_text())
        actual = []
        chapters = [c for c in CONFIG['chapters'] if c['source'] == report]
        for chapter in chapters:
            body = (OUTPUT / (chapter['slug'] + '.html')).read_text()
            units = expressions(body)
            anchors = re.findall(r'\bid="([^"]+)"', body)
            require(len(anchors) == len(set(anchors)), 'Duplicate anchor: ' + chapter['slug'])
            require(anchors == chapter['anchors'], 'Anchor inventory: ' + chapter['slug'])
            require(len(units) == chapter['math_count'], 'Formula count: ' + chapter['slug'])
            digest = hashlib.sha256('\n'.join(normalized(x, False) for x in units).encode()).hexdigest()
            require(digest == chapter['math_sha256'], 'Chapter formula digest: ' + chapter['slug'])
            actual.extend(units)
        require(len(expected) == len(actual), 'Source formula count: ' + report)
        for index, (left, right) in enumerate(zip(expected, actual), 1):
            require(normalized(left) == normalized(right),
                    f'{report}, formula {index}: {left[:150]!r} != {right[:150]!r}')
        totals[report] = {'chapters': len(chapters), 'expressions': len(expected)}
    print(json.dumps({'status': 'PASS', 'source_hashes': len(manifest['reports']) + 1,
                      'reports': totals, 'total_expressions': sum(v['expressions'] for v in totals.values())}))


if __name__ == '__main__':
    main()
