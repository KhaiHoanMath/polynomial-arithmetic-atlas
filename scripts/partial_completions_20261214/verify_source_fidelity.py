#!/usr/bin/env python3
"""Check the seven public proof notes against the immutable supplied patch.

Every post-upload repair must match an exact, documented correction. The
source archive and the complete TeX remain unchanged.
"""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PATCH = ROOT / 'literature/manuscripts/2026-12-14-partial-completions/polynomial_atlas_partial_completions_2026-12-14.patch'
FOLDER = 'content/named-updates/2026-12-14-partial-completions/'


def main():
    originals = {}
    for part in re.split(r'(?m)^diff --git ', PATCH.read_text())[1:]:
        match = re.search(r'(?m)^\+\+\+ b/(.+)$', part)
        if not match or 'new file mode ' not in part:
            continue
        path = match[1]
        if not path.startswith(FOLDER) or not path.endswith('.html'):
            continue
        lines = part.splitlines(keepends=True)
        start = next(i for i, line in enumerate(lines) if line.startswith('@@ '))
        if any(line.startswith((' ', '-')) for line in lines[start+1:]):
            raise ValueError('Expected a complete new-file hunk: ' + path)
        originals[path] = ''.join(line[1:] for line in lines[start+1:] if line.startswith('+'))
    if len(originals) != 7:
        raise ValueError('Expected seven supplied proof notes')
    corrections = json.loads((HERE / 'public-edition-corrections.json').read_text())
    for correction in corrections:
        path = correction['file']
        if not correction.get('id') or not correction.get('reason') or path not in originals:
            raise ValueError('Invalid correction record')
        before, after = correction['before'], correction['after']
        if before == after or originals[path].count(before) != correction.get('occurrences', 1):
            raise ValueError('Correction does not match exactly: ' + correction['id'])
        originals[path] = originals[path].replace(before, after)
    for path, expected in originals.items():
        if (ROOT / path).read_text() != expected:
            raise ValueError('Undocumented proof change: ' + path)
    print('All seven proof notes match the supplied edition plus documented repairs.')


if __name__ == '__main__':
    main()
