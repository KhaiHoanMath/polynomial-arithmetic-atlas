#!/usr/bin/env python3
"""Export the current catalogue's proved scopes with incomplete groups."""
from pathlib import Path
import argparse,csv,html,json,re
BASE=Path(__file__).resolve().parent
ROOT=BASE.parent.parent
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True)
out=p.parse_args().output.resolve();out.mkdir(parents=True,exist_ok=True)
source=(ROOT/'dist/named-polynomials.html').read_text()
records=[]
for opening,body in re.findall(r'(<article\b[^>]*\bdata-named-entry[^>]*>)(.*?)</article>',source,re.S):
    attrs={k:html.unescape(v) for k,v in re.findall(r'([\w-]+)="([^"]*)"',opening)}
    if attrs.get('data-irr')!='Proved' or attrs.get('data-gal') not in ['Partial','Not determined','Open']:continue
    heading=re.search(r'<h[23]\b[^>]*>(.*?)</h[23]>',body,re.S)
    title=html.unescape(re.sub(r'<[^>]*>','',heading.group(1))).strip() if heading else attrs['id']
    ident=attrs['id'].removeprefix('item-')
    records.append(dict(id=ident,title=title,irreducibility=attrs['data-irr'],
      galois=attrs['data-gal'],outcome=attrs.get('data-outcome',''),topic=attrs.get('data-topic',''),
      url='https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-'+ident))
counts={kind:sum(r['outcome']==kind for r in records) for kind in sorted({r['outcome'] for r in records})}
data=dict(date='2026-12-13',scope='Current scoped records, not a count of mathematically distinct families. Proved factorization criteria are distinguished from proved irreducible scopes. Not-applicable Galois records are excluded.',counts=counts,records=records)
stem=out/'Galois_remaining_scopes_2026-12-13'
stem.with_suffix('.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
with stem.with_suffix('.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(records[0]));writer.writeheader();writer.writerows(records)
print(json.dumps(dict(total=len(records),by_outcome=counts),indent=2))
