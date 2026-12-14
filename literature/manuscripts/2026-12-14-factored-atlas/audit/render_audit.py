from pathlib import Path
from collections import Counter
import json,re,csv
from html import escape
from lxml import html
p=Path('/workspace/scratch/b0b7d3d921a9/factor_research/audit')
rows=json.loads((p/'not_determined_records.json').read_text())
def clean(el):
 if el is None:return ''
 for k in el.xpath('.//span[contains(concat(" ",normalize-space(@class)," ")," katex ")]'):
  tex=k.xpath('.//annotation[@encoding="application/x-tex"]/text()')
  if tex:k.clear();k.text='\\('+tex[0]+'\\)'
 return re.sub(r'\s+',' ',' '.join(el.itertext())).strip()
out=[]
for r in rows:
 protected=re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]',lambda m:escape(m[0]),r['body'],flags=re.S)
 t=html.fromstring('<article>'+protected+'</article>');a=r['attrs'];res=t.xpath('.//div[@class="named-result"]');de=t.xpath('.//div[@class="named-definition"]')[0]
 h=de.xpath('.//h2')[0]
 d={'id':a['id'].removeprefix('item-'),'title':clean(h),'irreducibility_status':a['data-irr'],'galois_status':a['data-gal'],'outcome':a['data-outcome'],'definition':clean(de),'irreducibility_factorization':clean(res[0]),'galois_statement':clean(res[1]),'link':'https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#'+a['id']}
 out.append(d)
(p/'not_determined_clean.json').write_text(json.dumps(out,indent=2,ensure_ascii=False))
counts=Counter(r['outcome'] for r in out);print(counts)
text=['# Audit of current “Not determined” catalogue records','','Snapshot: 14 December 2026; repository commit `684a27f6a021f1de66c8d5445e5537216de23592`.','','The catalogue has 839 scoped records. Exactly 28 have Galois status “Not determined”: 27 with proved irreducibility/factorization and one probability entry with partial irreducibility. Statuses were checked by replaying the 582 ordered source manifests and independently by running the actual HTML updater with only mathematical typesetting replaced by the identity. The two selections agree.','','| Outcome | Count |','|---|---:|']
text += [f'| {k} | {v} |' for k,v in counts.items()]
text+=['','“Factored as specified” is a factorization conclusion, while “Factorization criterion” can include irreducible and reducible instances. Neither label by itself asserts that the full joint splitting field is unknown in every smaller subcase. The current Galois statements below retain all already completed subscopes.','','## Complete factorization entries']
for criterion,label in [('Factored as specified',''),('Factorization criterion','## Factorization-criterion entries'),('Irreducible in stated scope','## Other proved entries with undetermined broad scope'),('Probability or sampled field','## Excluded probability entry')]:
 if label:text+=['',label]
 for r in out:
  if r['outcome']!=criterion:continue
  text+=['',f"### {r['title']}",'',f"Stable ID: `{r['id']}`. [Catalogue record]({r['link']}).",'',r['definition'],'',r['irreducibility_factorization'],'',r['galois_statement']]
(p/'current_not_determined_audit.md').write_text('\n'.join(text)+'\n')
with (p/'not_determined_audit.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
