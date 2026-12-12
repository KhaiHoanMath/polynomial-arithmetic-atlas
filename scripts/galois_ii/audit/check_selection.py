"""Compare the catalogue status snapshot with the 110-row audit."""
import csv
from pathlib import Path
from collections import Counter
directory=Path(__file__).resolve().parent
def records(name):
    with open(directory/name,encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))
status=records('status_selection.csv')
assert len(status)==len({r['id'] for r in status})==658
proved=[r for r in status if r['irreducibility_or_factorization']=='Proved']
assert len(proved)==584
assert Counter(r['group'] for r in proved)=={
   'Proved':469,'Partial':39,'Not applicable':5,'Open':2,'Not determined':69}
candidates=[(r['id'],r['group']) for r in proved if r['group'] in ('Open','Partial','Not determined')]
index=records('Galois_audit.csv')
assert [(r['id'],r['original']) for r in index]==candidates
assert len(index)==110
print('All 110 IDs and initial statuses agree.')
print(Counter(r['outcome'] for r in index))
