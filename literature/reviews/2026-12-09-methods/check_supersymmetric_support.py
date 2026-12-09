from itertools import product
import json
from pathlib import Path

def partitions(n, cap=None):
    if not n:
        yield ()
        return
    for first in range(min(n,cap if cap is not None else n),0,-1):
        for rest in partitions(n-first,first):
            yield (first,)+rest

def comps(n,d):
    if d==0:
        if n==0: yield ()
        return
    if d==1:
        yield (n,)
        return
    for a in range(n+1):
        for rest in comps(n-a,d-1): yield (a,)+rest

def hook_support(lam,k,l):
    cells=[(i,j) for i,row in enumerate(lam) for j in range(row)]
    vals={}; content=[0]*(k+l); supp=set()
    def visit(t):
        if t==len(cells):
            supp.add(tuple(content)); return
        i,j=cells[t]
        left=vals.get((i,j-1),-1); above=vals.get((i-1,j),-1)
        for v in range(max(left,above,0),k+l):
            if v==left and v>=k: continue
            if v==above and v<k: continue
            vals[i,j]=v; content[v]+=1; visit(t+1);content[v]-=1
        vals.pop((i,j),None)
    visit(0)
    return supp

def mixed(lam,k,l,c):
    aa=sorted(c[:k],reverse=True); bb=sorted(c[k:],reverse=True)
    for p in range(k+1):
        for q in range(l+1):
            rho=sum(lam[:p])+sum(min(x,q) for x in lam[p:])
            if sum(aa[:p])+sum(bb[:q])>rho: return False
    return True

checks=0; inputs=0; support_total=0
for n in range(8):
    for lam in partitions(n):
        for k,l in product(range(4),repeat=2):
            if k+l==0 and n: continue
            supp=hook_support(lam,k,l)
            for c in comps(n,k+l):
                checks+=1
                assert (c in supp)==mixed(lam,k,l,c),(lam,k,l,c,c in supp,mixed(lam,k,l,c))
            inputs+=1; support_total+=len(supp)
result={'result':'PASS','partitions_sizes':'0 through 7','alphabet_sizes':'0 through 3 independently','shape_alphabet_inputs':inputs,'content_checks':checks,'supported_contents':support_total,'method':'Direct hook-tableau enumeration versus mixed inequalities; no use of network or splitting theorem'}
print(json.dumps(result,indent=2))
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
