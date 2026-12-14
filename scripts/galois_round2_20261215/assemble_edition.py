#!/usr/bin/env python3
"""Assemble reviewed family records and common proof guides."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
OUT=ROOT/'content/named-updates/2026-12-15-galois-round2'
read=lambda p:json.loads(p.read_text())
full=read(HERE/'full-proof-chapters.json');cover=read(HERE/'cover-integration.json')
blocks=read(HERE/'root-block-integration.json');conic=read(HERE/'conic-integration.json')
chapters=full+cover+blocks['chapters']+conic['chapters']
(OUT/'chapters.json').write_text(json.dumps({'date':'2026-12-15','chapters':chapters},ensure_ascii=False,indent=2)+'\n')
families={}
def add(f):
 old=families.setdefault(f['id'],{'id':f['id'],'primary':[],'currentProofs':[],'entryIds':[],'shared':[]})
 for key,value in f.items():
  if key=='id':continue
  if isinstance(value,list):old[key]=list(dict.fromkeys(old.get(key,[])+value))
  else:old[key]=value
for f in conic['families']:add(f)
for c in cover:
 family='big-q-laguerre' if c['slug'].startswith('big-q-') else ('krawtchouk' if c['slug'].startswith('krawtchouk-') else 'meixner')
 entries=read(OUT/c['manifest'])['entries']
 add({'id':family,'primary':[c['slug']],'currentProofs':[c['slug']],'entryIds':[r['id'] for r in entries],'shared':['scaled-rational-cover-method' if family=='big-q-laguerre' else 'reciprocal-conic-joint-method']})
for c in blocks['chapters']:
 family=next(f for f in blocks['familyEntries'] if c['slug'].startswith(f+'-'))
 add({'id':family,'primary':[c['slug']],'currentProofs':[c['slug']],'entryIds':blocks['familyEntries'][family],'shared':['al-salam-carlitz-joint-block-method'] if family.startswith('al-salam') else []})
add({'id':'alternative-q-charlier','primary':['alternative-q-charlier-quadratic-joint','alternative-q-charlier-cubic-joint'],'currentProofs':['alternative-q-charlier-quadratic-joint','alternative-q-charlier-cubic-joint']})
add({'id':'newton-polynomials','shared':['newton-conic-joint-method']})
shared=[
 {'id':'scaled-rational-cover-method','title':'Scaled rational covers: joint monodromy and constants','primary':['scaled-rational-cover-groups'],'currentProofs':['scaled-rational-cover-groups'],'entryIds':[],'shared':[],'introHtml':'<p>Discriminant squareclasses, private inertia and exact constants determine simultaneous scaled covers. Named big q-Laguerre applications have separate statements.</p>'},
 {'id':'newton-conic-joint-method','title':'Smooth Newton conics: all shifts and coefficient boundaries','primary':['newton-conic-distinct-poles','newton-conic-symmetric-boundary','newton-conic-coalesced-poles'],'currentProofs':['newton-conic-distinct-poles','newton-conic-symmetric-boundary','newton-conic-coalesced-poles'],'entryIds':[],'shared':[],'introHtml':'<p>Three proofs cover every middle coefficient, distinct nodes, nonzero final coefficient and powered affine parametrization. They include coincident poles, further splitting, nonsplit extensions and exact constants. Each named q-family application has its own normalization.</p>'},
 {'id':'reciprocal-conic-joint-method','title':'Reciprocal conics: Krawtchouk and Meixner fields','primary':['krawtchouk-reciprocal-conic-proof','krawtchouk-unit-shift-arithmetic'],'currentProofs':['krawtchouk-reciprocal-conic-proof','krawtchouk-unit-shift-arithmetic'],'entryIds':[],'shared':[],'introHtml':'<p>The shared reciprocal-conic calculation covers every cutoff, rational shift and both powers. Unit-shift arithmetic for general cutoffs is a terminating exact procedure.</p>'},
 {'id':'al-salam-carlitz-joint-block-method','primary':['carlitz-quadratic-residual-joint','carlitz-cubic-residual-joint'],'currentProofs':['carlitz-quadratic-residual-joint','carlitz-cubic-residual-joint'],'entryIds':[],'shared':[]}
]
review='<section id="galois-round2-20261215"><h2>Joint Galois classifications and grouped browsing</h2><p>The 15 December edition retains the complete supplied proofs and gives separate statements for each named family. Symmetric, alternating and cyclic rational covers, every cubic and primitive quartic cover, powered Newton conics and reciprocal Krawtchouk compositions have precise independent scopes. Carlitz I, Carlitz II and alternative q-Charlier have complete all-index families at primitive orders three and four; larger residual ranges remain explicit.</p><p>All fifteen encompassing arbitrary-composition records retain their previous group status. The necklace completion remains proved for factorization with a partial Galois determination. Fixed-degree conic examples and partial group statements stay in their family guides. The first-glance selection adds only substantial complete scopes.</p></section>'
org={'date':'2026-12-15','policy':'Separate named normalizations; retain shared proofs once. Complete subscopes do not upgrade unresolved parents.','families':list(families.values()),'shared':shared,'currentReviewHtml':review}
(ROOT/'content/family-organization-galois-round2-20261215.json').write_text(json.dumps(org,ensure_ascii=False,indent=2)+'\n')
print('Assembled',len(chapters),'chapters;',sum(len(read(OUT/c['manifest'])['entries']) for c in chapters),'records;',len(families),'family updates.')
