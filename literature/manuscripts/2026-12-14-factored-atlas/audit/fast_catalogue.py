from pathlib import Path
import json,re,html
base=Path('/tmp/atlas-factors-20261214');out=Path('/workspace/scratch/b0b7d3d921a9/factor_research/audit')
s=''.join(p.read_text() for p in sorted((base/'publication/named-polynomials').glob('*.html')))
records={}
for opening,body in re.findall(r'(<article\b[^>]*\bdata-named-entry[^>]*>)(.*?)</article>',s,re.S):
 a={k:html.unescape(v) for k,v in re.findall(r'([\w-]+)="([^"]*)"',opening)};ident=a['id'].removeprefix('item-');h=re.search(r'<h2[^>]*>(.*?)</h2>',body,re.S)
 records[ident]={'id':ident,'title':html.unescape(re.sub('<[^>]*>','',h[1])) if h else ident,'irreducibilityStatus':a.get('data-irr'),'galoisStatus':a.get('data-gal'),'outcome':a.get('data-outcome'),'original_body':body,'updates':[]}
for e in json.loads((out/'ordered_editions.json').read_text()):
 p=base/'content/named-updates'/e['folder']/e['manifest'];update=json.loads(p.read_text())
 for row in update['entries']:
  ident=row['id']
  if ident not in records:records[ident]={'id':ident,'irreducibilityStatus':'Proved','galoisStatus':'Proved','outcome':'Irreducible in stated scope','updates':[]}
  r=records[ident]
  for k,v in row.items():
   if k not in ['galoisStatus','irreducibilityStatus'] or row.get('galois' if k=='galoisStatus' else 'irreducibility'):r[k]=v
  r['updates'].append(str(p.relative_to(base)));r['sources']=update.get('sources',[])
selected=[r for r in records.values() if r['galoisStatus']=='Not determined']
(out/'not_determined_fast.json').write_text(json.dumps(selected,indent=2))
(out/'all_current_records_fast.json').write_text(json.dumps(list(records.values()),indent=2))
print('All',len(records),'ND',len(selected))
for r in selected:print(r['id']+' | '+r['irreducibilityStatus']+' | '+str(r.get('outcome'))+' | '+r.get('title',''))
