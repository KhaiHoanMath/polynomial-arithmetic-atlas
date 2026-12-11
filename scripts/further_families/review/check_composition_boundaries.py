"""Independent exact checks of delicate identities and scope boundaries.

These checks validate finite identities used in the audit.  They do not infer
an infinite irreducibility theorem from a finite sample, and do not import any
of the authors' verification modules.
"""
import json

if not __debug__:
    raise RuntimeError("Independent mathematical diagnostics require assertions; do not use -O.")
import sympy as s

X, Y, A, alpha, p, N, Z, c = s.symbols("X Y A alpha p N Z c")
checks = []


def record(name, ok=True, **metadata):
    assert ok, (name, metadata)
    checks.append({"check": name, "passed": True, **metadata})


def identity(name, lhs, rhs, **metadata):
    record(name, s.cancel(lhs-rhs) == 0, **metadata)


def fall(y, k):
    return s.prod(y-j for j in range(k))


def charlier(n, y, a):
    return s.expand(sum(s.binomial(n, k)*(-a)**(n-k)*fall(y, k)
                        for k in range(n+1)))


def meixner_normalized(n, y, parameter, shape):
    return s.expand(sum(s.binomial(n, k)*fall(y, k)*s.rf(shape+k, n-k)
                        *parameter**(n-k) for k in range(n+1)))


# The exact degree-two classifications depend on the constant field.
identity("Charlier degree-two discriminant", s.discriminant(charlier(2, Y, A), A), 4*Y)
lag2 = s.assoc_laguerre(2, alpha, Y)
identity("Laguerre degree-two discriminant", s.discriminant(lag2, alpha), Y+s.Rational(1, 4))
identity("Charlier square composition factors", charlier(2, X**2, A),
         (A-X**2-X)*(A-X**2+X))
identity("Laguerre square discriminant factors", lag2.subs(Y, (X**2-1)/4),
         (2*alpha-2*(X**2-1)/4+3-X)*(2*alpha-2*(X**2-1)/4+3+X)/8)
arithmetic = charlier(2, 2*X**2, A)
record("Charlier Q versus C boundary: Q irreducibility", len(s.factor_list(arithmetic)[1]) == 1)
record("Charlier Q versus C boundary: quadratic extension splits",
       len(s.factor_list(arithmetic, extension=s.sqrt(2))[1]) == 2)

# Explicit rational maps show why polynomial-only statements must stay scoped.
G = Z**3/(3*Z+2)
identity("Charlier degree-three rational-map obstruction", charlier(3, G, G+Z), 0)
D = 1+X**2
identity("Fixed cutoff Krawtchouk rational-map obstruction",
         D**2*meixner_normalized(2, 2/D, p, -2),
         2*(D*p-1-X)*(D*p-1+X))
D = 2*X**2-1
identity("Fixed positive Meixner shape rational-map obstruction",
         D**2*meixner_normalized(2, 1/D, p, 1),
         2*(D*p+1-X)*(D*p+1+X))

# Singular shapes: the exact prefactor, translated residual, and shape shift.
for n in range(1, 8):
    for j in range(n):
        identity("Meixner singular-shape complete identity",
                 meixner_normalized(n, Y, p, -j),
                 fall(Y, j+1)*meixner_normalized(n-j-1, Y-j-1, p, j+2),
                 n=n, shape=-j)

# Newton sums give the obstruction to an invariant opposite-pair system.
for n in range(3, 12):
    poly = s.Poly(charlier(n, Y, A), Y)
    a1, a2, a3 = [poly.nth(n-j) for j in range(1, 4)]
    p1 = -a1
    p2 = -a1*p1-2*a2
    p3 = -a1*p2-a2*p1-3*a3
    center = A+s.Rational(n-1, 2)
    centered_trace = p3-3*center*p2+3*center**2*p1-n*center**3
    identity("Charlier third centered trace", centered_trace,
             A*n*(n-1)*(n-2)/2, n=n)
    dY = s.diff(poly.as_expr(), Y)
    dA = s.diff(poly.as_expr(), A)
    for j in range(n):
        derivative = s.cancel(-dA.subs({Y:j, A:0})/dY.subs({Y:j, A:0}))
        identity("Charlier split-fiber branch derivative", derivative,
                 n if j == n-1 else 0, n=n, root=j)


def centered_hahn(n, r, cutoff):
    prev, current = s.Integer(1), X
    if n == 0:
        return prev
    for j in range(1, n):
        lam = s.Rational(j*(j+2*r), 4*(2*j+2*r-1)*(2*j+2*r+1)) * (
            (cutoff+r+1)**2-(j+r)**2)
        prev, current = current, s.expand(X*current-lam*prev)
    return current


for r in range(14):
    for n in range(2, 10):
        identity("Centered Hahn simple split fiber",
                 centered_hahn(n, r, n-1),
                 s.prod(X-(j-s.Rational(n-1, 2)) for j in range(n)), r=r, n=n)
for r in (3, 11):
    identity("Centered Hahn exceptional quadratic", centered_hahn(2, r, N),
             X**2-N*(N+2*r+2)/(4*(2*r+3)), r=r)

# Independent modular power witnesses for the two nonquadratic repaired fibers.
def mod_pow_x(exponent, modulus):
    value = s.Poly(1, X, modulus=modulus.get_modulus())
    base = s.Poly(X, X, modulus=modulus.get_modulus())
    while exponent:
        if exponent & 1:
            value = (value*base).rem(modulus)
        base = (base*base).rem(modulus)
        exponent >>= 1
    return value


for r, n, cutoff, prime, expected in (
    (5, 9, 9, 53, X**8+31*X**6+23*X**4+39*X**2+51),
    (10, 4, 4, 17, X**4+11*X**2+6),
):
    residual = s.cancel(centered_hahn(n, r, cutoff)/X**(n % 2))
    _, numerator = s.Poly(residual, X).clear_denoms()
    modulus = s.Poly(numerator.as_expr(), X, modulus=prime).monic()
    record("Centered Hahn repaired fiber reduction",
           modulus == s.Poly(expected, X, modulus=prime), r=r, n=n, p=prime)
    half_power = mod_pow_x(prime**(modulus.degree()//2), modulus)
    record("Centered Hahn repaired fiber Frobenius witness",
           half_power == s.Poly(-X, X, modulus=prime), r=r, n=n, p=prime)
    record("Centered Hahn repaired fiber complete Rabin check",
           mod_pow_x(prime**modulus.degree(), modulus) == s.Poly(X, X, modulus=prime)
           and s.gcd(half_power-s.Poly(X, X, modulus=prime), modulus).degree() == 0,
           r=r, n=n, p=prime)

# A one-degree counterexample makes the excluded first q-Newton node visible.
identity("Fixed-q excluded shift boundary", c**2-2*X**2,
         (c-s.sqrt(2)*X)*(c+s.sqrt(2)*X))

out = {
    "scope": "Independent finite identities, branch-trace checks, exact scope counterexamples, and two modular irreducibility witnesses; no finite-sampling proof of infinite statements.",
    "all_passed": True,
    "total_checks": len(checks),
    "checks": checks,
}
print(json.dumps({k:out[k] for k in ("all_passed", "total_checks", "scope")}))
