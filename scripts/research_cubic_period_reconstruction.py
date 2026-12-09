#!/usr/bin/env python3
"""Check the two cubic-period reconstruction certificates over Q(a).

Source: Khai-Hoan Nguyen-Dang, Three cubic trinomial series for 1/pi,
Hexagon2610.00644v1 (29 October 2026), Appendix A, equations (47)--(50),
pp. 13--15: https://hexagonmath.org/pdf/2610.00644v1

This independent transcription reconstructs the connection from (47)--(48),
then checks all four components of both row identities (49) and (50) on
both curves. There are 16 exact rational-function residuals. No numerical
sampling, downloaded data, or precomputed connection matrix is used.

To eliminate square roots, use q=y^2 and v=yz. Then z^2=v^2/q,
r_j=y*R_j, and the y-connection is y*Nbar. Along either curve,
T=(q'/2)*Nbar+(v'/v-q'/(2q))*M is rational in a. All operations below are
performed in the exact fraction fields Q(q,v) and Q(a).

These checks verify the differential identities only. The real branches,
the first-curve endpoint constant, Bauer's normalization on the second
curve, and the modular specializations use the separate analytic arguments
in Sections 2--7 of the preprint and the accompanying atlas article.

Requires SymPy. Run from any directory:
    python scripts/research_cubic_period_reconstruction.py
"""

from sympy import QQ
from sympy.polys.fields import field


def row_times_matrix(row, matrix, zero):
    return [
        sum((row[k] * matrix[k][j] for k in range(4)), zero)
        for j in range(4)
    ]


def build_connection():
    """Return M and Nbar with theta_z V=M V and partial_y V=y*Nbar V."""
    rational, q, v = field("q,v", QQ)

    def theta(f):
        return v * f.diff(v)

    z_squared = v * v / q
    big_a = 1 + 4 * v + z_squared
    big_b = 2 * v + z_squared
    c = [
        v * (1 + v / q),
        v * (4 + 3 * v / q),
        2 * v * (2 + v / q),
        rational.zero,
    ]
    d = [
        -3 * v * (1 + 3 * v / q),
        -3 * v * (4 + 5 * v / q),
        -6 * v * (2 + v / q),
    ]
    # Coefficients of L in (47), ordered by increasing powers of theta_z.
    ell = [
        -v * q - 9 * v * v + z_squared,
        -6 * v * q - 33 * v * v + 3 * z_squared,
        -12 * v * q - 36 * v * v + 3 * z_squared,
        1 - 8 * v * q - 12 * v * v + z_squared,
    ]
    q_bar = -3 * v * (z_squared - 1) * (8 * v - z_squared - 1 - 3 * v / q)

    # Equation (48): r_j=y*R_j, c_j=y*c[j], d_j=y*d[j], Q=y*q_bar.
    representatives = []
    for j in range(4):
        previous_c = c[j - 1] if j else rational.zero
        numerator = (
            big_a * big_a * ell[j]
            - q * d[2] * (
                big_a * (theta(c[j]) + previous_c)
                - (theta(big_a) + big_b) * c[j]
            )
            - q * d[1] * big_a * c[j]
        )
        representatives.append(numerator / (q * q_bar))

    matrix_m = [[rational.zero for _ in range(4)] for _ in range(4)]
    for j in range(3):
        matrix_m[j][j + 1] = rational.one
    for j in range(4):
        previous_r = representatives[j - 1] if j else rational.zero
        matrix_m[3][j] = -(
            big_a * (theta(representatives[j]) + previous_r)
            + big_b * representatives[j] - c[j]
        ) / (big_a * representatives[3])

    matrix_n_bar = [[
        3 * ((rational.one if j == 1 else rational.zero) - representatives[j])
        / (q - 1)
        for j in range(4)
    ]]
    for _ in range(3):
        product = row_times_matrix(matrix_n_bar[-1], matrix_m, rational.zero)
        matrix_n_bar.append([
            theta(matrix_n_bar[-1][j]) + product[j] for j in range(4)
        ])
    return matrix_m, matrix_n_bar


def check_curve(column, matrix_m, matrix_n_bar):
    rational_a, a = field("a", QQ)
    if column == 1:
        h = (a*a - 4*a - 1) / (5*a*a - 1)
        w = -(5*a*a - 1)**3 / (8*(a-1)**2*(a+1)**3*(3*a+1))
        b = -(5*a+1)/(a+1)
        s = 2*a/(3*a+1)
        u0 = 3*(3*a+1)*(3*a*a+1)*(5*a*a+2*a+1)/(8*(a+1)*(5*a*a-1)**2)
        u1 = -(a-1)*(3*a+1)*(a*a+6*a+1)/(8*(5*a*a-1))
        rho = (
            -20*a/(5*a*a-1) + 2*(5*a+1)/(5*a*a+2*a+1)
            + 3/(2*(3*a+1)) + 1/(a+1) + 1/(a-1) - 1/(2*a)
        )
        p = (6*s*s - 6*s + 1)/(2*s*(s-1)*(2*s-1))
        q_ode = 1/(4*(2*s-1)**2)
    elif column == 2:
        h = -(a*a + 4*a - 1)/(3*a*a+1)
        w = (3*a*a+1)**3/(8*(a-1)**3*(a+1)**3)
        b = (3*a-1)/(a+1)
        s = 2*a/(1-a)
        u0 = (a+1)*(3*a+1)*(7*a*a-4*a+1)/(4*(3*a*a+1)**2)
        u1 = -a*(a-1)**2*(a+1)/(2*(3*a*a+1))
        rho = -12*a/(3*a*a+1) + 3/(3*a+1) + 3/(2*(a+1)) + 3/(2*(a-1))
        p = (2*s+1)*(s*s+s-1)/(s*(s-1)*(s+1)*(s+2))
        q_ode = (4*s*s+4*s-1)/(16*s*(s-1)*(s+1)*(s+2))
    else:
        raise ValueError("The source has exactly two certificate columns.")

    q_a = h*h/(h*h-1)
    v_a = h*w*(h*h-1)

    def substitute(f):
        def polynomial(poly):
            return sum(
                (rational_a(coefficient)*q_a**i*v_a**j
                 for (i, j), coefficient in poly.terms()),
                rational_a.zero,
            )
        return polynomial(f.numer)/polynomial(f.denom)

    m = [[substitute(entry) for entry in row] for row in matrix_m]
    n_bar = [[substitute(entry) for entry in row] for row in matrix_n_bar]
    tangent = [[
        q_a.diff(a)/2*n_bar[i][j]
        + (v_a.diff(a)/v_a - q_a.diff(a)/(2*q_a))*m[i][j]
        for j in range(4)
    ] for i in range(4)]

    # Equation (50), which gives the first-order normal derivative relation.
    normal_row = [
        (rational_a.one if j == 1 else rational_a.zero)
        + (u0 if j == 0 else rational_a.zero) + u1*tangent[0][j]
        for j in range(4)
    ]
    product = row_times_matrix(normal_row, tangent, rational_a.zero)
    for j in range(4):
        residual = normal_row[j].diff(a) + product[j] - rho*normal_row[j]
        assert residual == 0, f"Column {column}, equation (50), component {j}"

    # Equation (49), the symmetric-square equation for the restricted period.
    log_k_derivative = -a/(1-a*a) - (b+a*b.diff(a))/(1+a*b)
    rows = [[rational_a.one, rational_a.zero, rational_a.zero, rational_a.zero]]
    for _ in range(3):
        product = row_times_matrix(rows[-1], tangent, rational_a.zero)
        rows.append([
            (rows[-1][j].diff(a) - log_k_derivative*rows[-1][j] + product[j])
            / s.diff(a)
            for j in range(4)
        ])
    for j in range(4):
        residual = (
            rows[3][j] + 3*p*rows[2][j]
            + (p.diff(a)/s.diff(a) + 4*q_ode + 2*p*p)*rows[1][j]
            + (2*q_ode.diff(a)/s.diff(a) + 4*p*q_ode)*rows[0][j]
        )
        assert residual == 0, f"Column {column}, equation (49), component {j}"
    print(f"Curve {column}: 4 normal and 4 symmetric-square residuals vanish in Q(a).")
    return 8


def main():
    matrix_m, matrix_n_bar = build_connection()
    checked = sum(check_curve(column, matrix_m, matrix_n_bar) for column in (1, 2))
    assert checked == 16
    print("PASS: all 16 exact differential-certificate residuals vanish.")


if __name__ == "__main__":
    main()
