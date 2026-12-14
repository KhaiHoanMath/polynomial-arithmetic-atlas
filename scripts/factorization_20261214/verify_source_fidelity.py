#!/usr/bin/env python3
"""Keep every original analytic proof expression, anchor and reference link."""
from pathlib import Path
import html
import json
import re
ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'literature/manuscripts/2026-12-14-factorization/research-factorization'
TARGET = ROOT / 'content/named-updates/2026-12-14-factorization'
NOTES = {'random-factor-transfer':'atlas', 'kac-whole-laws':'arithmetic/atlas',
 'littlewood-all-degrees':'arithmetic/atlas', 'multiplicative-whole-models':'atlas',
 'iid-matrix-whole-laws':'atlas', 'jacobi-prime-mixing':'combinatorial/atlas',
 'anderson-whole-laws':'combinatorial/atlas', 'dyson-whole-laws':'combinatorial/atlas'}
def expressions(text):
    return re.findall(r'\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]', html.unescape(text))
def main():
    counts = {'notes':0, 'original_expressions':0, 'original_anchors':0, 'original_links':0}
    for slug, directory in NOTES.items():
        before = (SOURCE / directory / (slug+'.html')).read_text()
        after = (TARGET / (slug+'.html')).read_text()
        old, new = expressions(before), iter(expressions(after))
        for expression in old:
            assert any(candidate == expression for candidate in new), (slug, expression)
        for attribute, key in [('id','original_anchors'),('href','original_links')]:
            old_attrs = re.findall(r'\b'+attribute+r'="([^"]+)"', before)
            new_attrs = re.findall(r'\b'+attribute+r'="([^"]+)"', after)
            assert set(old_attrs) <= set(new_attrs), (slug, attribute)
            if attribute == 'id': assert len(set(new_attrs)) == len(new_attrs), (slug,'duplicate anchor')
            counts[key] += len(old_attrs)
        counts['notes'] += 1
        counts['original_expressions'] += len(old)
    print(json.dumps({'status':'passed', **counts}, indent=2))
if __name__ == '__main__':
    main()
