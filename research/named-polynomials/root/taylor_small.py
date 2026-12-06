"""Frobenius certificate for small degrees omitted by the uniform signed proof."""
import csv
from math import lcm
from pathlib import Path
from flint import nmod_poly
from check_taylor import prime_list, folded

def prove(m,d):
    q=folded(m,d)
    prim=trans=-1 if m<=2 else None
    flips={}
    for p in prime_list(170000):
        if p==2: continue
        factors=nmod_poly(q,p).factor()[1]
        if any(e!=1 or not h[0] for h,e in factors):continue
        sizes=[h.degree() for h,e in factors]
        if prim is None and m-1 in sizes: prim=p
        if trans is None and sizes.count(2)==1 and all(b==2 or b%2 for b in sizes): trans=p
        M=lcm(*sizes)
        for c in (1,-1):
            if c in flips:continue
            weight=sum(b for (h,e),b in zip(factors,sizes) if (M//b)%2 and pow(int(h[0])*(-c)**b,(p-1)//2,p)==p-1)
            if weight%2 and (weight<m or m==1):
                flips[c]=(p,weight)
        if prim is not None and trans is not None and len(flips)==2:
            return (m,d,prim,trans,*flips[1],*flips[-1])
    raise ValueError((m,d,prim,trans,flips))

if __name__=='__main__':
    rows=[prove(m,d) for m in range(1,8) for d in (0,1)]
    # For the larger exceptions only the pair group is needed; use (-1)-free p probes.
    for m in [14,15]:
        for d in (0,1):
            p1=p2=0
            for p in prime_list(10000):
                if p==2: continue
                fs=nmod_poly(folded(m,d),p).factor()[1]
                if any(e!=1 for _,e in fs): continue
                sizes=[h.degree() for h,_ in fs]
                if not p1 and m-1 in sizes: p1=p
                if not p2 and sizes.count(2)==1 and all(b==2 or b%2 for b in sizes):p2=p
                if p1 and p2:break
            assert p1 and p2
            rows.append((m,d,p1,p2,'local','local','local','local'))
    writer=csv.writer(__import__('sys').stdout,lineterminator='\n')
    writer.writerow(['m','delta','prime_m_minus_one_cycle','prime_transposition','prime_flip_positive','weight','prime_flip_negative','weight'])
    writer.writerows(rows)

    for sign in [1,-1]:
        p=13
        f=nmod_poly([folded(4,1)[j//2]*sign**(j//2) if j%2==0 else 0 for j in range(9)],p)
        z=nmod_poly([0,1],p)
        assert pow(z,13**8,f)==z and (pow(z,13**4,f)-z).gcd(f).degree()==0
