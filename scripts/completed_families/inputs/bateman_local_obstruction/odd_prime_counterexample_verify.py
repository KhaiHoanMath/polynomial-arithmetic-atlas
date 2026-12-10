"""Exact certificate for a false proposed Bateman local-divisibility rule."""
from fractions import Fraction
from math import factorial

def v3fact(n):
    ans=0
    while n:
        n//=3;ans+=n
    return ans

def s3(n):
    ans=0
    while n:ans+=n%3;n//=3
    return ans

def polygon(n):
    pts=[]
    for j in range(n+1):
        a=v3fact(n+j)-v3fact(n-j)-3*v3fact(j)
        assert 2*a==-j+s3(n-j)+3*s3(j)-s3(n+j)
        while len(pts)>1 and (pts[-1][1]-pts[-2][1])*(j-pts[-1][0]) >= (a-pts[-1][1])*(pts[-1][0]-pts[-2][0]):
            pts.pop()
        pts.append((j,a))
    return pts

n=366
assert polygon(n)==[(0,0),(243,-121),(324,-161),(351,-174),(360,-178),(366,-175)]
b=[]
for j in range(n+1):
    a=v3fact(n+j)-v3fact(n-j)-3*v3fact(j)
    bj=2*a+716-j
    assert bj>=0
    b.append(bj)
assert [j for j in range(n+1) if b[j]==0]==[360,362,366]
assert b[351:]==[17,18,17,14,15,14,9,12,11,0,1,0,5,6,5,0]
for j in [360,362,366]:
    a=v3fact(n+j)-v3fact(n-j)-3*v3fact(j)
    c=Fraction((-1)**j*factorial(n+j),factorial(n-j)*factorial(j)**3)
    unit=c*3**(-a)
    assert unit.numerator%3 and unit.denominator%3
    assert unit.numerator*pow(unit.denominator,-1,3)%3==1
assert (1+1+1)%3==0
assert (360+362+366)%3==2
assert polygon(1095)==[(0,0),(729,-364),(972,-485),(1053,-525),(1080,-538),(1089,-542),(1091,-541),(1095,-538)]
print('PASS: exact 366/1095 Newton polygons, all coefficient bounds, three normalized factorial units.')
print('The proof in bateman_local_counterexample.tex constructs a root of Z_366 in Q_3(sqrt(3)) with valuation -1/2.')
