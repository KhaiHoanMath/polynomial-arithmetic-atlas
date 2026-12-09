#!/usr/bin/env python3
"""Exact checks of the line-Fano proof's binary multiplication templates.

This checks the local constructions and the degree table. It does not prove the
all-degree theorem by testing a range: the uniform argument is in the companion
chapter. The skew-line coprimality step is a polynomial-ring argument, not a
numerical rank inference.
"""

import sympy as sp

X, Y = sp.symbols("X Y")


def templates(degrees):
    degrees = tuple(degrees)
    assert all(d >= 2 for d in degrees)
    assert sum(d + 1 for d in degrees) % 2 == 0
    rows = len(degrees)
    columns = []
    starts = {}
    odd = [i for i, d in enumerate(degrees) if d % 2]
    even = [i for i, d in enumerate(degrees) if d % 2 == 0]
    selected = odd[0] if odd else next(
        (i for i in even if degrees[i] >= 4), None
    )
    if selected is not None and selected in even:
        even.remove(selected)
        even.insert(0, selected)
    assert len(even) % 2 == 0

    def add(entries):
        col = [sp.Integer(0)] * rows
        for i, exponent in entries.items():
            col[i] = X ** (degrees[i] - 1 - exponent) * Y ** exponent
        columns.append(col)
        return len(columns) - 1

    for i in odd:
        for j in range(0, degrees[i], 2):
            starts[i, j] = add({i: j})
    even_blocks = []
    for k in range(0, len(even), 2):
        i, j = even[k:k + 2]
        block_start = len(columns)
        for a in range(0, degrees[i], 2):
            starts[i, a] = add({i: a})
        for b in range(1, degrees[j], 2):
            starts[j, b] = add({j: b})
        add({i: degrees[i] - 1, j: 0})
        even_blocks.append((i, j, list(range(block_start, len(columns)))))
    assert len(columns) * 2 == sum(d + 1 for d in degrees)
    return columns, starts, selected, even_blocks


def multiplication_matrix(degrees, columns):
    vectors = []
    for col in columns:
        for factor in (X, Y):
            vector = []
            for d, h in zip(degrees, col):
                p = sp.Poly(sp.expand(h * factor), X, Y)
                vector.extend(
                    p.coeff_monomial(X ** (d - a) * Y ** a)
                    for a in range(d + 1)
                )
            vectors.append(vector)
    return sp.Matrix.hstack(*(sp.Matrix(v) for v in vectors))


def check_templates(degrees):
    columns, starts, selected, even_blocks = templates(degrees)
    good = multiplication_matrix(degrees, columns)
    dimension = good.rows
    assert good.cols == dimension
    assert abs(good.det()) == 1
    bad_columns = [list(col) for col in columns]
    kernel = [sp.Integer(0)] * dimension
    if selected is not None:
        first, second = starts[selected, 0], starts[selected, 2]
        d = degrees[selected]
        bad_columns[first][selected] = X ** (d - 2) * Y
        kernel[2 * first + 1] = 1
        kernel[2 * second] = -1
        quadratic = (kernel[2 * second] * X +
                     kernel[2 * second + 1] * Y) ** 2 * X ** (d - 2)
        assert sp.expand(quadratic) == X ** d
        # These two columns may be assigned to the directions toward a skew
        # second line. Every quadratic row then has zero shared coefficients.
        assert all(
            columns[c][i] == 0
            for i, di in enumerate(degrees) if di == 2
            for c in (first, second)
        )
    else:
        assert all(d == 2 for d in degrees)
        selected, _, block = even_blocks[0]
        first, second, third = block
        bad_columns[first][selected] = Y
        kernel[2 * first + 1] = 1
        kernel[2 * second] = 1
        kernel[2 * third + 1] = -1
        quadratic = (kernel[2 * second] * X +
                     kernel[2 * second + 1] * Y) ** 2
        assert sp.expand(quadratic) == X ** 2
    bad = multiplication_matrix(degrees, bad_columns)
    assert bad.rank() == dimension - 1
    assert bad * sp.Matrix(kernel) == sp.zeros(dimension, 1)
    missing = sum(d + 1 for d in degrees[:selected])
    assert bad.row(missing) == sp.zeros(1, dimension)
    assert quadratic == X ** degrees[selected]
    return dimension


def check_quadratic_shared_template():
    a, b, c, d, e, f, g, h = sp.symbols("a b c d e f g h")
    shared = [
        [a * X + b * Y, e * X + f * Y],
        [c * X + d * Y, g * X + h * Y],
        [Y, X],
    ]
    matrix = multiplication_matrix((2, 2), shared)
    determinant = sp.expand(matrix.det())
    assert determinant != 0
    assert sp.Poly(determinant, a, b, c, d, e, f, g, h).total_degree() == 4
    specialization = {a: 1, b: 0, c: 0, d: 0,
                      e: 0, f: 0, g: 0, h: 1}
    assert abs(determinant.subs(specialization)) == 1
    print("Shared two-quadric 6x6 determinant:", determinant)


def line_count(degrees):
    n = 1 + sum(d + 1 for d in degrees) // 2
    polynomial = sp.Poly(
        (X - Y) * sp.prod(
            j * X + (d - j) * Y
            for d in degrees for j in range(d + 1)
        ), X, Y
    )
    return n, int(polynomial.coeff_monomial(X ** n * Y ** (n - 1)))


def main():
    # Both parity constructions, exceptional local folds, mixed cases, and the
    # all-quadrics case with two disjoint designated equation pairs.
    cases = [
        (3,), (2, 2), (5,), (3, 3), (2, 4), (2, 2, 3),
        (2, 2, 2, 2), (3, 5), (4, 4), (2, 2, 2, 2, 2, 2),
        (2, 2, 2, 4), (2, 4, 6, 8), (3, 2, 2, 5),
    ]
    for degrees in cases:
        dimension = check_templates(degrees)
        print("Verified invertible and fold templates:", degrees,
              "matrix dimension", dimension)
    check_quadratic_shared_template()
    counts = {
        (3,): (3, 27), (2, 2): (4, 16),
        (5,): (4, 2875), (3, 3): (5, 1053), (2, 4): (5, 1280),
        (2, 2, 3): (6, 720), (2, 2, 2, 2): (7, 512),
        (3, 5): (6, 136125), (4, 4): (6, 111616),
    }
    for degrees, expected in counts.items():
        assert line_count(degrees) == expected
    print("All local block identities and cited enumerative degrees verified.")


if __name__ == "__main__":
    main()
