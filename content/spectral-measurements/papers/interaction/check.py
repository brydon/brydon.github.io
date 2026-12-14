"""Exact checks for Eight phases from four point counts. Python >= 3.8, no packages.
Run with python check.py (assertions enabled). Polynomial lists are low degree first,
except P, which is written in Horner order. All angles are in radians.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, isqrt

if not __debug__:
    raise SystemExit("Enable assertions by running without -O.")


def monics(d):
    for low in product(range(3), repeat=d):
        yield list(low) + [1]


def rem(a, m):
    a = list(a)
    while len(a) >= len(m):
        d = len(a) - len(m)
        a[d:] = [(x - a[-1] * y) % 3 for x, y in zip(a[d:], m)]
        a.pop()
    while a and a[-1] == 0:
        a.pop()
    return a


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return [x % 3 for x in c]


def count(f, k):
    m = next(m for m in monics(k)
             if all(rem(m, h) for d in range(1, k // 2 + 1) for h in monics(d)))
    field = list(product(range(3), repeat=k))
    multiplicities = Counter(tuple(rem(mul(y, y), m)) for y in field)
    total = 1  # infinity
    for x in field:
        r = []
        for c in reversed(f):
            v = mul(r, x) or [0]
            v[0] = (v[0] + c) % 3
            r = rem(v, m)
        total += multiplicities[tuple(r)]
    return total


f = [0, 1, 0, 0, 2, 1, 0, 0, 0, 1]
assert all(rem(f, mul(h, h)) for d in range(1, 5) for h in monics(d))
counts = [count(f, k) for k in range(1, 5)]
s = [3**k + 1 - n for k, n in enumerate(counts, 1)]
assert counts == [2, 14, 32, 106]
a = [1]
for k in range(1, 5):
    z = -sum(s[i - 1] * a[k - i] for i in range(1, k + 1))
    assert z % k == 0
    a.append(z // k)
P = [1, a[1], a[2] - 12, a[3] - 9 * a[1], a[4] - 6 * a[2] + 18]
assert P == [1, -2, -8, 14, 4]
print("counts", counts, "power sums", s, "a", a, "P", P)


def atan_inv(b):
    # Alternating series, 20 terms, with symmetric first-omitted-term bound.
    v = sum(Q((-1)**j, (2*j+1)*b**(2*j+1)) for j in range(20))
    return v, Q(1, 41*b**41)


T = 10**12
pi_tick = 3141592653590
angles = [553983647191, 955316618125, 1643606887567, 2461778105762]
x, dx = atan_inv(5)
y, dy = atan_inv(239)
assert abs(16*x - 4*y - Q(pi_tick, T)) + 16*dx + 4*dy < Q(1, T)
B = 10**30
root = Q(isqrt(3*B*B), B)
assert root**2 <= 3 < (root + Q(1, B))**2


def sign_at(k):
    x = Q(k, T)
    c = sum((-1)**j * x**(2*j) / factorial(2*j) for j in range(19))
    dc = x**37 / factorial(37)
    t = 2 * root * c
    dt = 2 * (root * dc + Q(1, B))  # |cos(x)| <= 1
    assert abs(t) + dt < 4
    h = 0
    for coeff in P:
        h = h * t + coeff
    derivative_bound = 256 + 48*abs(P[1]) + 8*abs(P[2]) + abs(P[3])
    assert abs(h) > derivative_bound * dt
    return 1 if h > 0 else -1


for left, right in zip([0] + angles, angles + [pi_tick]):
    assert left + 2 < right
for k in angles:
    assert sign_at(k-1) * sign_at(k+1) < 0
print("positive angles (+/- one tick)", angles, "ticks per radian", T)
levels = [-v for v in reversed(angles)] + angles


def gap(i, j):
    h = abs(levels[i] - levels[j])
    return min(h, 2*pi_tick - h)


def pairings(indices):
    if not indices:
        yield ()
        return
    for j in range(1, len(indices)):
        for rest in pairings(indices[1:j] + indices[j+1:]):
            yield ((indices[0], indices[j]),) + rest


hist = Counter(gap(i, j) for i, j in combinations(range(8), 2))
assert Counter(hist.values()) == {1: 4, 2: 12}
assert min(abs(i-j) for i, j in combinations(hist, 2)) > 8
print("gap multiplicities", dict(Counter(hist.values())))

# Tick-model score = 8 times the optimal mean absolute error.
rows = []
for pairing in pairings(tuple(range(8))):
    gaps = sorted(gap(i, j) for i, j in pairing)
    u, v, w, z = gaps
    rows.append((w+z-u-v, pairing, gaps))
assert len(rows) == 105
rows.sort()
a, b, c, d = angles
R = d-c-b+a
assert R > 4 and a+d+3 < pi_tick
expected = [
    ((0, 1), (2, 3), (4, 5), (6, 7)),
    ((0, 2), (1, 3), (4, 6), (5, 7)),
    ((0, 4), (1, 5), (2, 6), (3, 7)),
]
assert [p for score, p, g in rows[:3]] == expected
for score, pairing, gaps in rows[:3]:
    assert score == 2*R
    print("optimal matching (0-based)", pairing, "gaps", gaps)
# The three symbolic spreads coincide, as shown in the note. Each gap
# error <= 4 ticks implies each score error <= 16 ticks.
assert rows[3][0] - 16 > 2*R + 16
assert rows[3][0] - 16 > 8 * 135660000000
print("smallest score outside the three", rows[3][0])
# Each angle error <= 1 tick, hence the spread / 4 has error <= 1 tick.
print("optimal error for every p, interval in ticks", [R//4-1, R//4+2])
assert 104209561813 < R//4-1 and R//4+2 < 104209561818
