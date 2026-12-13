#!/usr/bin/env python3
"""Replay exact proof certificates and separately labelled diagnostics."""
from pathlib import Path
import hashlib,json,subprocess,sys

BASE=Path(__file__).resolve().parent
ROOT=BASE.parent.parent
manifest=json.loads((BASE/'source_manifest.json').read_text())
for item in manifest['files']:
    actual=hashlib.sha256((ROOT/item['path']).read_bytes()).hexdigest()
    assert actual==item['sha256'],item['path']
for chapter in manifest['chapters']:
    record=json.loads((ROOT/chapter['manifest']).read_text())
    fresh=[e['id'] for e in record['entries'] if e.get('insertBefore')]
    assert fresh==chapter['new_scopes'],chapter['manifest']
    for e in record['entries']:
        if e.get('insertBefore'):
            assert e['irreducibilityStatus']=='Proved',e['id']
            assert e['galoisStatus']=='Proved',e['id']
print('All reviewed proof, source and certificate fingerprints agree.',flush=True)
for check in manifest['checks']:
    print('\n'+check['role']+': '+check['path'],flush=True)
    subprocess.run([sys.executable,'-B',str(BASE/check['path'])],check=True)
print('\nAll exhaustive proof certificates and exact diagnostics passed.',flush=True)
print('Infinite scopes use the written arguments, not sampled checks.',flush=True)
