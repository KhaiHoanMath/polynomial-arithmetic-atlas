"""Optional tests of the lookup utility, outside the proof."""
from pathlib import Path
import sys
from fractions import Fraction
from math import isqrt
from flint import fmpz_poly
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import groups as g

if not __debug__:raise ValueError("Use ordinary python with assertions enabled")
X=fmpz_poly([0,1])
for a in [Fraction(1,2),Fraction(1),Fraction(3,2)]:
    pre,f=fmpz_poly([0]),fmpz_poly([1])
    for n in range(1,101):
        pre,f=f,(2*n-2+int(a*2))*X*f-pre
        if n==1:continue
        r=g.lommel(n,a)
        m=n//2
        assert f.degree()==n and all(f[j]==0 for j in range((n+1)%2,n+1,2))
        h=fmpz_poly([int(f[j]) for j in range(n%2,n+1,2)])
        D=(-1)**(m*(m-1)//2)*int(h.resultant(h.derivative()))//int(h[m])
        A=abs(int(h[0])*int(h[m]))
        assert D>0 and not g.square(A)
        assert r['disc_is_square']==g.square(D)
        assert r['product_times_disc_is_square']==g.square(A*D)
        assert r['degree']==2*m
print('Lommel recurrence and square tests agree through index 100 at all three orders.')
for d in range(1,16):
    assert g.truncation(d+2,d)==g.cesaro(d) or d==1
for n in range(1,301):
    expected=any(2*a*a-n in (1,2) for a in range(1,n+2,2))
    assert g.cesaro(n)==('Trivial' if n==1 else 'PGL(2,5) on six points' if n==6 else ('A_' if expected else 'S_')+str(n))
assert g.truncation(16,12)=='A_12'
assert g.truncation(7,4)=='Dihedral of order 8'
assert g.truncation(10,6)=='PGL(2,5) on six points'
for n in range(2,100):
    for p in (3,5,7,11,13,17,37,2499980317):
        D=(-1)**((n-1)*(n+2)//2)*p**(n-2)*(p*n**n+(n-1)**(n-1))
        assert g.windmill(n,p)==('A_' if g.square(D) else 'S_')+str(n)
    rv=g.eulerian(n,True)
    assert rv['degree']==n-2-n%2
    if n>=3: assert g.eulerian(n)['degree']==n-1-(n+1)%2
assert g.pencil(3,[0,1],[0])[1:]==('C2','C2')
assert g.pencil(4,[0,6],[0])[1:]==('A_4','S_4')
assert g.pencil(3,[3],[0])[1:]==('C3','S_3')
assert g.pencil(4,[2],[-2])[1:]==('Dihedral of order 8',)*2
print('Lookup examples and cross-family tests passed.')
