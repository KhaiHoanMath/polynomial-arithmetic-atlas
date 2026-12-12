#!/usr/bin/env python3
"""Render the reviewed family Markdown with Pandoc; not required by release CI.

The independent check-family-group-fidelity.py verifies the committed build
inputs without trusting this renderer or requiring Pandoc in the build.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'literature/manuscripts/2026-12-12-family-groups/source-manifest.json'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, default=MANIFEST)
    path = ROOT / parser.parse_args().manifest
    data = json.loads(path.read_text())
    for chapter in data['chapters']:
        source = ROOT / chapter['markdown']
        rendered = subprocess.check_output([
            'pandoc', '-f', 'markdown+tex_math_single_backslash+tex_math_dollars+autolink_bare_uris',
            '-t', 'html5', '--mathjax', '--wrap=none', str(source)], text=True)
        rendered = re.sub(r'^<h1\b[^>]*>.*?</h1>\s*', '', rendered, count=1, flags=re.S)
        rendered = re.sub(r'<span class="math (?:inline|display)">(.*?)</span>',
                          r'\1', rendered, flags=re.S)
        rendered = '<!-- Reviewed family source: ' + chapter['markdown'] + ' -->\n' + rendered
        (ROOT / chapter['html']).write_text(rendered)
        chapter['markdownSha256'] = hashlib.sha256(source.read_bytes()).hexdigest()
        chapter['htmlSha256'] = hashlib.sha256(rendered.encode()).hexdigest()
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'renderedChapters': len(data['chapters'])}))

if __name__ == '__main__':
    main()
