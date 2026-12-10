"""Exact checks for the geometric-sum-pencil proof.

Run with Python 3 and SymPy. The finite calculations in the text are
also reproducible directly from its displayed formulas.
"""
from itertools import combinations
import sympy as S

a, b, s, z, t, w, x = S.symbols("a b s z t w x")


def equal(left, right):
    if S.cancel(left - right) != 0:
        raise ArithmeticError((left, right))


def equal_mod(left, right, variable, prime):
    if not S.Poly(left - right, variable, modulus=prime).is_zero:
        raise ArithmeticError((prime, left, right))


def check_degree_eight():
    triples = [set((0, 1, k)) for k in range(2, 7)]
    good = [max(D) for D in triples if len({(i-j) % 7 for i in D for j in D}) == 7]
    assert good == [3, 5]
    lines = [{j, (j+1) % 7, (j+3) % 7} for j in range(7)]
    for pair in combinations(range(7), 2):
        assert sum(set(pair) <= L for L in lines) == 1
    print("Degree 8. The two possible difference triples and the seven lines agree.")


def check_pairs():
    A = sum(t**j for j in range(1, 6))
    C = A.diff(t)
    T = t*C - 6*A
    D = [1, s]
    for i in range(2, 5):
        D.append(S.expand(s*D[-1] - z*D[-2]))
    f = S.expand(sum((5-i)*D[i] for i in range(5)))
    g = S.expand(sum((5-i)*D[i]*z**(4-i) for i in range(5)))
    r = S.cancel((g-f)/(z-1))
    pair = {s: a+b, z: a*b}
    equal((a-b)*f.subs(pair), T.subs(t, b)-T.subs(t, a))
    equal((a-b)*g.subs(pair), a**5*C.subs(t, b)-b**5*C.subs(t, a))
    inverse = {s: s/z, z: 1/z}
    equal(z**4*f.subs(inverse, simultaneous=True), g)
    equal(z**4*g.subs(inverse, simultaneous=True), f)
    equal(f, s**4+2*s**3+3*(1-z)*s**2+4*(1-z)*s+z**2-3*z+5)
    equal(r, 2*s**3+3*(z+1)*s**2+4*(z**2+1)*s+5*z**3+2*z**2+2*z+5)

    P0 = s**4 + 2*s**3 + 3
    P1 = 25*w**4 + 16*w**3 - 48*w**2 - 16*w + 32
    L0 = 25*z**4 + 26*z**3 + 3*z**2 + 26*z + 25
    R = S.expand(z**4 * P1.subs(w, z+1/z))
    equal(f.subs(z, 1), P0)
    equal(S.resultant(f, r, s), L0*R)
    equal(L0, (5*z**2+9*z+5)**2 - 64*z*(z+1)**2)
    equal(L0, z**2*(25*w**2+26*w-47).subs(w, z+1/z))
    equal(S.gcd(L0*R, (L0*R).diff(z)), 1)
    assert L0.subs(z, 1) != 0 and P1.subs(w, 2) == 336 and P1.subs(w, -2) == 144
    diagonal = {s: 2*t, z: t**2}
    equal(f.subs(diagonal), -T.diff(t))
    equal(g.subs(diagonal), -t**4*T.diff(t))
    equal(L0.subs(z, t**2), T.diff(t)*T.diff(t).subs(t, -t))
    M = S.Matrix([[0, 0, 0, -z**2+3*z-5], [1, 0, 0, 4*(z-1)],
                  [0, 1, 0, 3*(z-1)], [0, 0, 1, -2]])
    Rm = sum((c*M**j for (j,), c in S.Poly(r, s).terms()), S.zeros(4))
    det = Rm.det(method="berkowitz")
    equal(det, L0*R)
    assert S.Poly(det, z).all_coeffs() == [
        625,1050,1791,2850,4179,4884,4522,4884,4179,2850,1791,1050,625]
    print("Degree 6. The two pair equations, the determinant and the diagonal factor agree.")

    for poly, rem, inv in [(P0.subs(s, x), 2*x**3-x-2, 2*x**2-4*x-4),
                           (P1.subs(w, x), -2*x**3+2*x**2-2, -x**3-5*x**2-2)]:
        equal(S.rem(x**121-x, poly, x, modulus=11), rem)
        equal(S.rem(inv*rem, poly, x, modulus=11), 1)
    print("Degree 6. The two quartics are irreducible modulo 11.")

    equal_mod(C, (1-t)*(1+t)**3, t, 3)
    equal_mod(T, t*C, t, 3)
    equal_mod(T.diff(t), (1+t)**4, t, 3)
    equal(S.rem(T+1, t**2+1, t, modulus=3), 0)
    equal_mod(P0, s**3*(s-1), s, 3)
    equal_mod(P1, (w-1)**3*(w+1), w, 3)
    for z0, s0 in [(-1, 0), (1, 1)]:
        gcd = S.gcd(f.subs(z, z0), r.subs(z, z0), s, modulus=3)
        equal(gcd, s-s0)
    print("Degree 6. The three-adic reductions of all pair labels agree.")

    U = t**2+t+1
    equal_mod(C, U**2, t, 2)
    equal_mod(T, t*U**2, t, 2)
    equal_mod(T.diff(t), U**2, t, 2)
    equal_mod(f.subs(z, 1), (s+1)**4, s, 2)
    equal_mod(U-t*U.diff(t), (t+1)**2, t, 2)
    equal(P1.subs(w, 2)*P1.subs(w, -2), 21*48**2)
    assert [S.factorint(abs(c)).get(2, 0) for c in S.Poly(P1, w).all_coeffs()] == [0,4,4,4,5]
    print("Degree 6. The two-adic reduction, valuations and square class agree.")



def check_quartic():
    C = 1+2*t+3*t**2
    D = C*(3+2*t+t**2)
    equal(D, 3+8*t+14*t**2+8*t**3+3*t**4)
    equal(S.discriminant(D, t), 2**14*3**2)
    for p, count in [(11,16), (23,24)]:
        assert pow(3, (p-1)//2, p) == 1
        assert 2+sum((y*y-int(D.subs(t,h)))%p == 0
                     for h in range(p) for y in range(p)) == count
    coeffs = [1]
    for i in range(1,16):
        v = int(S.expand(D).coeff(t,i)) * pow(3,-1,7)
        v -= sum(coeffs[j]*coeffs[i-j] for j in range(1,i))
        coeffs.append(v*pow(2,-1,7)%7)
    assert coeffs == [1,6,3,2,5,6,3,3,1,5,5,4,4,5,3,3]
    assert S.Matrix(7,7, lambda i,j: coeffs[i+j+3]).det()%7 == 1
    print("Degree 4. Good reductions, point counts and Hankel determinant agree.")

    V = 3*S.I/S.sqrt(2)*(t**2+4*t/3+1)
    U = S.sqrt(6)/2
    equal(V**2+D*U**2, 4*t**2)
    T = -t*(3+2*t+t**2)
    equal(4*t**3+C*6*T/4, t*V**2)
    F = x**4+6*z*(x**3+x**2+x+z)
    equal(S.discriminant(F, x), -432*z**4*(54*z**2-38*z+9)**2)
    equal(S.rem((x**2-s*x+1)**2-x**4+2*s*(x+x**2+x**3)-1,
                s**2+2*s+2, s), 0)
    print("Degree 4. Norm equation, double-pair constraint and discriminant agree.")


def check_constants():
    m, c, d = S.symbols('m c d')
    coeffs = [1,c/m]
    for j in (1,2,3,4):
        coeffs.append(((c-1)*(j-1)*coeffs[j-1]-
                       ((c-2)*j-c/m)*coeffs[j])/(j+1))
    equal(6*m*coeffs[3]/c, 6-6*(1-1/m)*c+(2-1/m)*(1-1/m)*c**2)
    equal((6*m*coeffs[3]/c).subs(c, 4*m/(2*m-3)), 2*(4*m*m-1)/(2*m-3)**2)
    equal(16*coeffs[3].subs(m,2), c*(c**2-4*c+8))
    equal(S.rem((x**2+c*x/2+1)**2-1-x**4-c*(x+x**2+x**3),
                c**2-4*c+8, c), 0)
    K = 3*d*d-8*d+1
    beta = K/(K-8)
    alpha = (d+1)*beta/(d-1)
    equal((beta-alpha)*(2*(d-2)/beta-4/(beta-1)),3*(d-3))
    print("Constant coefficients. Series conditions and fixed-point identities agree.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions when running this check.")
    check_degree_eight()
    check_pairs()
    check_quartic()
    check_constants()
