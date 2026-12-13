#!/usr/bin/env python3
"""Replay exact diagnostics for the complete written continuation proofs."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

BASE=Path(__file__).resolve().parent
PUBLIC=BASE.parent.parent/'content/named-updates/2026-12-13-galois-continuation'
manifest=json.loads((BASE/'source_manifest.json').read_text())
for chapter in manifest['chapters']:
 for proof in chapter['proofs']:
  assert hashlib.sha256((PUBLIC/proof['path']).read_bytes()).hexdigest()==proof['sha256'],proof['path']
 actual=json.loads((PUBLIC/chapter['manifest']).read_text())
 assert [e['id'] for e in actual['entries'] if e.get('insertBefore')]==chapter['new_scopes']
print('All frozen public proof fingerprints and scoped identifiers agree.',flush=True)
CHECKS=(
 'classical/verify_cyclotomic_perron.py',
 'classical/verify_common_sixteen.py',
 'geometric/verify_geometric_round2.py',
 'geometric/verify_perfect_parameter_cover.py',
 'combinatorial/verify_binomial_tree.py',
 'combinatorial/verify_binomial_units.py',
 'eulerian/verify_eulerian.py',
)
for relative in CHECKS:
 print('Checking '+relative,flush=True)
 subprocess.run([sys.executable,'-B',str(BASE/relative)],check=True)
print('All continuation diagnostics passed. Uniform claims use the written proofs.',flush=True)
