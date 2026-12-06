"""Independently reconstruct and verify finite Frobenius certificates.
Requires only Python's standard library and the accompanying
atlas4_euler_verify.py with its finite-field implementation.
Run: python atlas4_seq_verify.py atlas4_seqcert_*.csv
"""
from csv import DictReader
from functools import cache
from math import comb,factorial,gcd
from pathlib import Path
import sys
from atlas4_euler_verify import exact_divide,shape,stirling
def coefficients(fam,n):
    if fam=='Rudin':
        a=[(-1)**((j & (j>>1)).bit_count()) for j in range(2**n)]
        return exact_divide(a,[1,1]) if n%2 else a
    if fam=='SternMinus3':
        return [2]*(n-2)+[1]
    if fam=='Fubini':
        # 2^(n-1) times [F_n(X)/X] evaluated at (Y-1)/2. Remove Y in even n.
        a=[0]*n
        for k in range(1,n+1):
            c=factorial(k)*stirling(n,k)*2**(n-k)
            for j in range(k):
                a[j]+=c*comb(k-1,j)*(-1)**(k-1-j)
        d=n-1
        assert not any(a[1-d%2::2])
        a=a[d%2::2]
    else:
        assert fam in ('StirlingPlus','StirlingMinus')
        @cache
        def signed(i,j):
            if i==0:
                return int(j==0)
            if j<0 or j>i:
                return 0
            return signed(i-1,j-1)-(i-1)*signed(i-1,j)
        # 2^n (falling factorial at (2Y+n-1)/2 +/-1).
        a=[sum(signed(n,k)*2**(n-k)*comb(k,j)*(n-1)**(k-j)*2**j
               for k in range(j,n+1)) for j in range(n+1)]
        a[0]+=(1 if fam=='StirlingPlus' else -1)*2**n
        if n%2:
            return a
        assert not any(a[1::2])
        a=a[::2]
    c=gcd(*a)
    return [v//c for v in a]

def verify(row):
    fam,n=row['family'],int(row['n'])
    c=coefficients(fam,n);d=len(c)-1
    assert int(row['degree'])==d
    full=[0]*(2*d+1);full[::2]=c
    if fam=='StirlingPlus' and n==4:
        assert len(c)==3 and c[1]**2==4*c[0]*c[2]
        return
    if fam=='Rudin' and n==3:
        assert c==[1,0,1,-2,3,-2,1]
        assert shape(c,3)==[6] # The remaining group determination is in the proof.
        return
    paired=fam=='Fubini' or fam.startswith('Stirling') and n%2==0
    keys=['cyc']+(['twotrans','transp'] if d>2 else [])
    if paired:
        if fam=='StirlingMinus' and n==6:
            assert c==[-289,1036,-560,64] and shape(full,5)==[2,4]
        else:
            keys.append('flip')
    for key in keys:
        peg=int(row[key]);deg=shape(full if key=='flip' else c,peg)
        ok=(deg==[d] if key=='cyc' else deg==[1,d-1] if key=='twotrans'
            else deg.count(2)==1 and all(v==2 or v%2 for v in deg))
        assert ok,(fam,n,key,peg,deg)
if __name__=='__main__':
    for f in sys.argv[1:]:
        rows=list(DictReader(Path(f).open()))
        for r in rows:
            verify(r)
            if r['family']=='Rudin':print('Rudin',r['n'],'verified',flush=True)
        print(Path(f).name,len(rows),'verified',flush=True)
