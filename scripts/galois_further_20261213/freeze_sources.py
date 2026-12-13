#!/usr/bin/env python3
"""Freeze reviewed proof and certificate bytes after a deliberate source audit."""
from pathlib import Path
import hashlib,json
BASE=Path(__file__).resolve().parent
ROOT=BASE.parent.parent
PUBLIC=ROOT/'content/named-updates/2026-12-13-galois-further-completions'
chapters=[]
for p in sorted(PUBLIC.glob('*.json')):
    if p.name=='chapters.json':continue
    data=json.loads(p.read_text())
    if 'proofFiles' not in data:continue
    chapters.append(dict(manifest=p.relative_to(ROOT).as_posix(),
                         new_scopes=[e['id'] for e in data['entries'] if e.get('insertBefore')]))
assert len(chapters)==10,len(chapters)
files=list(PUBLIC.glob('*.html'))+list(PUBLIC.glob('*.json'))
for directory in ['classical','combinatorial','geometric','root']:
    files += [p for p in (BASE/directory).rglob('*') if p.is_file() and p.suffix in ['.md','.py','.json','.html']]
dependencies=[
 '2026-12-13-complete-families/meixner-positive-shape-groups.html',
 '2026-12-13-complete-families/meixner-all-complex-shifts.html',
 '2026-12-13-complete-families/meixner-distinguished-shift-groups.html',
 '2026-12-13-complete-families/meixner-six-integer-shapes.html',
 '2026-12-13-galois-completions/meixner-2198-shapes-all-powers.html',
 '2026-12-12-galois-ii/charlier-laguerre-affine-actions.html',
 '2026-12-12-galois-ii/charlier-affine-powers.html',
 '2026-12-12-galois-ii/laguerre-affine-powers.html',
]
files += [ROOT/'content/named-updates'/p for p in dependencies]
checks=[]
for directory in ['classical','combinatorial','geometric','root']:
    for p in sorted((BASE/directory).glob('verify_*.py')):
        name=p.name
        if 'degree_classes' in name or 'two_prime' in name:
            role='Exhaustive finite degree-range proof certificates'
        elif 'all_input_powers' in name:
            role='Exhaustive prime-selection bridge and labelled arithmetic-group diagnostics'
        elif 'meixner' in name:
            role='Uniform symbolic square-fiber proof certificates and labelled identities'
        else:
            role='Exact bounded diagnostics of a separate uniform written proof'
        checks.append(dict(path=p.relative_to(BASE).as_posix(),role=role))
manifest=dict(date='2026-12-13',scope='Complete scopes and independent arithmetic proof supplements across eight polynomial families, with one shared method.',
              new_scope_count=sum(len(chapter['new_scopes']) for chapter in chapters),
              chapters=chapters,checks=checks,
              files=[dict(path=p.relative_to(ROOT).as_posix(),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(set(files))])
(BASE/'source_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('Frozen',len(files),'proof/source/certificate files;',len(chapters),'chapters;',len(checks),'verifiers.')
