"""Numerical checks of the two finite unitary constructions in berry.md.

Python 3.8+, standard library only. All phases are in radians.
"""
from cmath import exp
from math import cos, fsum, isqrt, log, pi, sqrt
from collections import Counter, defaultdict


def primes_to(X):
    return [n for n in range(2, X+1) if all(n % d for d in range(2, isqrt(n)+1))]


def repetitions(p, X):
    t, m = 1, 0
    while t * p <= X:
        t *= p
        m += 1
    return m


def rotation_block(labels):
    """Each label is a prime and the desired phase of its diagonal entry."""
    a = [p**(-0.5) for p, phase in labels]
    h = len(a)
    c = -(1 + fsum(a))/(h-1)
    assert h in (3, 5) and -1 <= c <= -max(a)
    s = sqrt(1-c*c)
    v = [sqrt((-t-c)/(1-c)) for t in a]
    # A Householder basis with first vector -v. Rotate each other pair.
    w = [x + (i == 0) for i, x in enumerate(v)]
    norm = fsum(x*x for x in w)
    Q = [[(i == j)-2*w[i]*w[j]/norm for j in range(h)] for i in range(h)]
    U = []
    for i, (p, phase) in enumerate(labels):
        row = []
        for j in range(h):
            x = Q[i][0] * Q[j][0]
            for k in range(1, h, 2):
                b, d = Q[i][k:k+2]
                e, f = Q[j][k:k+2]
                x += c*(b*e+d*f)+s*(b*f-d*e)
            row.append(-exp(1j*phase)*x)
        U.append(row)
    return U


def mixed(X):
    primes = primes_to(X)
    small = [p for p in primes if p*p <= X]
    large = [p for p in primes if p*p > X]
    sizes = {p: repetitions(p, X) for p in primes}
    small_bonds = sum(sizes[p] for p in small)
    helpers = sum(2*p > X for p in large)
    assert helpers >= 2*small_bonds
    blocks = []
    for p in small:
        R = sizes[p]
        for k in range(1, R+1):
            blocks.append([(p, 2*pi*k/(R+1)), (large.pop(), pi), (large.pop(), pi)])
    remaining = len(large)
    assert remaining >= 8
    while large:
        h = 5 if len(large) % 3 else 3
        blocks.append([(p, pi) for p in large[:h]])
        del large[:h]
    vals = defaultdict(list)
    unit_err = diag_err = moment_err = 0
    min_pair = X*X
    for labels in blocks:
        U = rotation_block(labels)
        for i, (p, phase) in enumerate(labels):
            vals[p].append(U[i][i])
            diag_err = max(diag_err, abs(U[i][i] - p**(-0.5)*exp(1j*phase)))
            for j, (q, _) in enumerate(labels):
                if i != j:
                    min_pair = min(min_pair, p*q)
                e = sum(x*y.conjugate() for x, y in zip(U[i], U[j])) - (i == j)
                unit_err = max(unit_err, abs(e))
    assert min_pair > X
    assert {p: len(x) for p, x in vals.items()} == sizes
    for p in primes:
        for m in range(1, sizes[p]+1):
            moment_err = max(moment_err, abs(sum(x**m for x in vals[p])+p**(-m/2)))
    psi = fsum(k*log(p) for p, k in sizes.items())
    length = fsum(log(p) for b in blocks for p, _ in b)
    assert max(unit_err, diag_err, moment_err) < 1e-12 and abs(psi-length)<1e-10
    print('X, primes, small primes, small bonds, helpers, left',
          X, len(primes), len(small), small_bonds, helpers, remaining)
    print('blocks, min product, number of bonds, total length',
          dict(Counter(map(len, blocks))), min_pair, sum(sizes.values()), length)
    print('max unitarity, diagonal, power-sum errors', unit_err, diag_err, moment_err)


def equal_length(p, R):
    r = p**(-0.5)
    def h(t):
        return 2*cos(R*t)-2*r*cos((R+1)*t)-(1-r*r)*r**R
    phases = []
    for j in range(R):
        left, right = pi*j/R, pi*(j+1)/R
        assert h(left)*h(right) < 0
        for _ in range(60):
            mid = (left+right)/2
            if (-1)**j*h(mid)>0:
                left = mid
            else:
                right = mid
        phases.append((left+right)/2)
    def error(m):
        return 2*fsum(cos(m*t) for t in phases)+r**m
    max_error = max(abs(error(m)) for m in range(1, R+1))
    target = -(R+1)*r**(R-1)*(1-r*r)
    assert max_error < 1e-10 and abs(error(R+1)-target)<1e-10
    print('p, R, max moment error, first missed residual, prediction',
          p, R, max_error, error(R+1), target)


if __name__ == '__main__':
    mixed(1024)
    mixed(10000)
    equal_length(2, 2)
    equal_length(2, 30)
