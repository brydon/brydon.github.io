"""Exact finite checks for the 2 by m tube expansion. Python 3.8+ standard library.
Use python check.py (or python check.py 7 for the slower m=7 leading term).
The enumeration is a check on finite arithmetic. The asymptotic argument is in note.md.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, gcd
import sys

if not __debug__:
    raise SystemExit("Run without -O.")


def matchings(vertices):
    """Each pairing with its sign as a permutation of the original ordered vertices."""
    if not vertices:
        yield (), 1
        return
    for j in range(1, len(vertices)):
        for tail, sign in matchings(vertices[1:j] + vertices[j + 1:]):
            yield ((vertices[0], vertices[j]),) + tail, sign * (-1)**(j - 1)


def multiplicity(sums):
    result = 1
    for n in Counter(sums).values():
        result *= factorial(n)
    return result


def paired_weight(m):
    groups = defaultdict(Counter)
    for pairs, sign in matchings(tuple(range(2*m))):
        signature = tuple(sorted(a+b for a, b in pairs))
        poly = {0: sign}
        for a, b in pairs:
            nxt = defaultdict(int)
            for exponent, c in poly.items():
                nxt[exponent+b] += c
                nxt[exponent+a] -= c
            poly = nxt
        # Counter.update adds signed coefficients, retaining negatives.
        groups[signature].update(poly)
    value = sum(multiplicity(s) * sum(c*c for c in poly.values())
                for s, poly in groups.items())
    return Q(factorial(m) * value, factorial(2*m))


def direct_weight(points):
    """Parseval by all determinant terms. Only use through eight points."""
    counts = Counter()
    n = len(points)
    for p in permutations(range(n)):
        sign = (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        signature = tuple(sum(a*b for a, b in zip(p, row)) for row in zip(*points))
        counts[signature] += sign
    return Q(sum(c*c for c in counts.values()), factorial(n))


def rank_one(rows):
    """Return a primitive normal for rank one, or None for rank at least two."""
    normal = None
    for row in rows:
        g = 0
        for x in row:
            g = gcd(g, x)
        if not g:
            continue
        if next(x for x in row if x) < 0:
            g = -g
        new = tuple(x//g for x in row)
        if normal is None:
            normal = new
        elif normal != new:
            return None
    assert normal is not None  # would be a second generic splitting
    return normal


def audit_overlaps(m):
    """Fix the oriented matching (0,1),(2,3),... and find its rank-one overlaps."""
    standard = tuple((2*i, 2*i+1) for i in range(m))
    points = [tuple(int(j == i//2) for j in range(m)) + (i % 2,)
              for i in range(2*m)]
    counts = Counter()
    for pairs, _ in matchings(tuple(range(2*m))):
        if pairs == standard:
            continue
        diffs = [tuple(y-x for x, y in zip(points[a], points[b])) for a, b in pairs]
        for signs in product((-1, 1), repeat=m-1):
            # Fix the first edge direction to kill simultaneous reversal.
            rows = (tuple(q*y-x for x, y in zip(diffs[0], edge))
                    for q, edge in zip(signs, diffs[1:]))
            key = rank_one(rows)
            if key is not None:
                counts[key] += 1
    # No extra rank-one normals, and exactly the predicted numbers.
    types = Counter((tuple(sorted(abs(x) for x in row[:-1] if x)), abs(row[-1]), n)
                    for row, n in counts.items())
    k = m*(m-1)//2
    expected = Counter({((1, 1), 0, 1): k, ((1, 1), 1, 1): 2*k})
    if m == 4:
        expected[((1, 1, 1, 1), 0, 2)] = 3
    assert types == expected, types
    return sum(counts.values())


def cube_volumes():
    # Sorted absolute coordinates. The common Jacobian and sign factor is 32.
    h = Q(1, 2)
    first = h**2/2 - 2*h**3/3 + h**4/4
    last = (1-h)**4/4
    return 64*(first+last), 32*(h**4 + 4*last)


def coefficients(m, weight, cube):
    # Single-event calculation and the three overlap types, t = 8r.
    n = factorial(2*m)//(2**m * factorial(m))
    oriented = n * 2**(m-1)
    k = m*(m-1)//2
    er = Q(m-3, m-2)
    er2 = Q(m-3, m-1)
    double = (m-2) * (Q(8, 3) - 2*er)
    chain = (m-2) * (Q(14, 3) - 6*er + 2*er2)
    iid_overlap = oriented * k * (double/2 + chain) / 2**m
    assert iid_overlap == Q(n*m*(m*m+3), 4)
    # Penultimate power, where only repeated points change the average weight.
    H = 2*m*(2*m-1)
    delta = oriented*k*(2*double+2*chain)/(2**m*H)
    assert delta == Q(n*(m*m+2), 3*(2*m-1))
    if m in (3, 4):
        assert delta == {3: 11, 4: 90}[m]
    k2, k3 = cube_volumes()
    cube_term = Q(factorial(8), 8*factorial(3))*(3*k2-k3)/16 if m == 4 else 0
    assert cube_term == 525 * (m == 4)
    return (n*m, -(m-1)*n - iid_overlap - cube_term,
            n*m*weight, -(m-1)*n*2**(m-1) - cube*cube_term)


def main(last):
    assert 4 <= last <= 7
    cube = direct_weight(tuple(product((0, 1), repeat=3)))
    assert cube == Q(1615, 168)
    assert cube_volumes() == (Q(14, 3), 4)
    print("cube Haar weight", cube, "pair and triple volumes", *cube_volumes())
    for m in (3, 4, 5):
        print("rank-one other orientations per fixed orientation", m, audit_overlaps(m))
    assert paired_weight(2) == Q(5, 3)
    print("m    paired weight    iid leading, next    Haar leading, next")
    for m in range(3, last+1):
        w = paired_weight(m)
        if m <= 4:
            points = [tuple(int(i == j) for i in range(m)) + (k,)
                      for j in range(m) for k in (0, 1)]
            assert w == direct_weight(points)
        row = coefficients(m, w, cube)
        if m == 3:
            assert row == (45, -165, 99, -120)
        if m == 4:
            assert row == (420, -2835, Q(2729, 2), -Q(60535, 8))
        print(m, w, *row)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 6)
