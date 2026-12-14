"""Exact arithmetic for A finite matrix cannot count the cycles.

Run with Python 3.8+ and no third-party packages. Every check uses integers
or fractions. This script checks coefficients, limiting polynomials, moments,
the finite Jacobian and algebraic effects of the measurement correction.
It does not integrate an orbit, prove a finite-width existence statement,
or select a safe positive width. Those steps require the paper's analysis.
"""
from fractions import Fraction as F
from math import comb


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


# Polynomials are coefficient lists, lowest power first.
def add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for p in (a, b):
        for i, x in enumerate(p):
            c[i] += x
    return c


def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def value(a, x):
    return sum(c * x**k for k, c in enumerate(a))


def integral(a):
    """Integral in the centered variable on [-1,1]."""
    return sum(F(2, k + 1) * c for k, c in enumerate(a) if k % 2 == 0)


def quotient(a, b, degree):
    """Taylor coefficients of a/b around zero by formal division."""
    out = []
    for j in range(degree + 1):
        rhs = a[j] if j < len(a) else 0
        rhs -= sum(b[k] * out[j-k] for k in range(1, min(j+1, len(b))))
        out.append(F(rhs) / b[0])
    return out


def eliminate(matrix):
    """Return determinant and inverse by rational Gauss-Jordan elimination."""
    n = len(matrix)
    rows = [[F(x) for x in r] + [F(i == j) for j in range(n)]
            for i, r in enumerate(matrix)]
    det = F(1)
    for i in range(n):
        j = next((j for j in range(i, n) if rows[j][i]), None)
        check(j is not None, "singular matrix")
        if j != i:
            rows[i], rows[j] = rows[j], rows[i]
            det *= -1
        pivot = rows[i][i]
        det *= pivot
        rows[i] = [x / pivot for x in rows[i]]
        for k in range(n):
            if k != i:
                rows[k] = [x - rows[k][i]*y for x, y in zip(rows[k], rows[i])]
    return det, [r[n:] for r in rows]


def coefficients():
    # Here the local variable is x-1. Use the original vector field.
    x = [1, 1]
    q = quotient(x, [2, 1], 3)
    phi = add(x, q)
    prey = quotient(mul(x, [6, -1]), phi, 3)
    g = quotient(add(q, [F(-1, 2)]), phi, 3)
    check((q[0], prey[0], prey[1], g[0]) == (F(1, 2), 4, 0, 0),
          "coexistence and zero trace")
    b, g2 = g[1], 2*g[2]
    f2, f3 = 2*prey[2], 6*prey[3]
    check((b, g2, f2, f3) == (F(1, 6), F(-4, 9), F(-2, 3), F(2, 3)),
          "local derivatives")
    # b*s^2/2 = integral of g, hence x-1 = s - g''/(6b) s^2 + ...
    change = [0, 1, -g2/(6*b)]
    square = mul(change, change)
    cubic = prey[2]*square[3] + prey[3]*mul(square, change)[3]
    beta = cubic * F(comb(4, 2), 4**2)
    gamma = prey[0]/phi[0]
    check((beta, gamma, b*prey[0]) == (F(-5, 72), F(8, 3), F(2, 3)),
          "beta, gamma and frequency squared")
    print("beta =", beta, " gamma =", gamma, " omega^2 =", b*prey[0])

    # Abel inverse on L(u)=u^j, without a cutoff. This checks normalization
    # only. Substituting y = sqrt(1-v/t) gives a polynomial integral.
    for j in range(13):
        kernel = 2 * sum(F((-1)**k * comb(j+1, k), 2*k+1) for k in range(j+2))
        inverse = (2*j+3) * kernel
        # The forward average of cos^(2j+2) uses only the positive half.
        forward = F(comb(2*j+2, j+1), 2 * 4**(j+1))
        check(inverse * forward == 1, "Abel constants")
    print("Abel inverse and forward constants agree through degree 12.")
    return beta


def two_cycles(beta):
    # v = u-2 lies in [-1,1]. D denotes the limiting normalized return.
    u = [2, 1]
    p = [F(-1, 4), 0, 1]
    nodes = [F(-1, 2), F(1, 2)]
    check(all(value(p, r) == 0 for r in nodes), "nodes")
    q_plus = [F(5, 3), F(25, 126)]
    bracket = [F(20, 3), F(-35, 36)]
    q_minus = add([1], mul([1, 0, -1], bracket))
    # Linear endpoint minima and 1-v^2 >= 0 prove strict positivity.
    for linear in (q_plus, bracket):
        check(min(value(linear, -1), value(linear, 1)) > 0, "positivity")
    laws = [mul([beta], u), mul([-1], mul(p, q_plus)), mul(p, q_minus)]
    weights = [[1], u, mul(u, u)]
    moments = [[integral(mul(d, w)) for w in weights] for d in laws]
    check(all(row[:2] == [F(-5, 18), F(-65, 108)] for row in moments),
          "first two moments of the three limiting displacements")
    check(len({row[2] for row in moments}) == 3, "third moment separation")
    for label, row in zip(("baseline", "-P Q_plus", "+P Q_minus"), moments):
        print(label, "moments j=0,1,2 =", ", ".join(map(str, row)))
    for d, expected in zip(laws[1:], [(1, -1), (-1, 1)]):
        derivative = [j*d[j] for j in range(1, len(d))]
        slopes = [value(derivative, r) for r in nodes]
        check(all(y*s > 0 for y, s in zip(slopes, expected)), "crossing signs")
        print("slopes at u=3/2,5/2 =", ", ".join(map(str, slopes)),
              "=>", ", ".join("attracting" if z < 0 else "repelling" for z in slopes))

    # Variations of D are minus the two cardinal polynomials, -P^2, -u P^2.
    p2 = mul(p, p)
    directions = [[F(1, 2), -1], [F(1, 2), 1], p2, mul(u, p2)]
    jac = [[-value(h, r) for h in directions] for r in nodes]
    jac += [[-integral(mul(h, w)) for h in directions] for w in weights[:2]]
    det, _ = eliminate(jac)
    check(det > 0, "nodal and moment Jacobian")
    print("4 by 4 limiting Jacobian determinant =", det)


def smooth_gram():
    # A concrete smooth bump for the five moment constraints at n=2.
    # Let X=sum_{k>=1} U_k/2^k for independent uniforms on [-1,1].
    # Its characteristic function is a product of sinc factors. Bounding
    # the first r factors by 2^k/|t| gives decay O_r(|t|^-r) for every r,
    # hence a smooth density. V=(13+X)/4 has support in [3,7/2], inside
    # (sqrt(3)+1,sqrt(3)+2). Use X = (U + X')/2 in distribution.
    raw = [F(1)]
    for j in range(1, 9):
        s = sum(F(comb(j, k), j-k+1)*raw[k] for k in range(j) if (j-k) % 2 == 0)
        raw.append(F(s)/(2**j - 1))
    check(raw[1] == 0 and raw[2] == F(1, 9), "bump mean and variance")
    mv = [sum(comb(j, k)*13**(j-k)*raw[k] for k in range(j+1))/4**j
          for j in range(9)]
    gram = [[mv[i+j] for j in range(5)] for i in range(5)]
    det, inv = eliminate(gram)
    check(det > 0, "bump Gram determinant")
    for i in range(5):
        for j in range(5):
            check(sum(gram[i][k]*inv[k][j] for k in range(5)) == (i == j),
                  "all moment right-hand sides")
    print("5 by 5 smooth-bump Gram matrix has an exact inverse.")


def legendre():
    # Unnormalized Legendre polynomials via Rodrigues' formula in z=x-1.
    # Integration on [0,2] becomes integration on [-1,1]. The only
    # surviving matrix entry is diagonal, so its normalization is rational.
    polys = []
    for n in range(9):
        p = [F(0)]*(n+1)
        for j in range(n+1):
            if 2*j >= n:
                p[2*j-n] = F((-1)**(n-j)*comb(n, j)*comb(2*j, n), 2**n)
        polys.append(p)
        for k, r in enumerate(polys):
            check(integral(mul(r, p)) == (F(2, 2*n+1) if k == n else 0),
                  "Legendre orthogonality")
        if n == 0:
            continue
        # x=1+delta*v. A centered monomial z^j contributes delta^(4+j)
        # times the j-th imposed profile moment. Divide by c delta^(4+2n).
        for i, r in enumerate(polys):
            for j, s in enumerate(polys):
                product = mul(r, s)
                coefficient = product[2*n] if len(product) > 2*n else 0
                check(bool(coefficient) == (i == j == n), "rank-one change")
        square = mul(p, p)
        change = square[2*n] / integral(square)
        check(change == F((2*n+1)*comb(2*n, n)**2, 2*4**n), "trace factor")
        if n == 2:
            check(change == F(45, 8), "n=2 example")
            print("M_2 unchanged. Change in tr(M_3) = (45/8) c delta^8.")
    print("Legendre displacement verified for 1 <= n <= 8.")


if __name__ == "__main__":
    two_cycles(coefficients())
    smooth_gram()
    legendre()
    print("Exact algebra only. No finite-width trajectory or threshold is certified.")
