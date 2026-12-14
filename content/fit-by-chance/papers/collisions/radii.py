"""Exact separation of normalized first positive necklace roots.

Run python -B radii.py [limit]. Requires only Python 3.10 or newer.
Only mixed squarefree radicals M <= limit are enumerated. The default
is 1,000,000 and checks 529,427 roots. Every bound used to certify
separation is an integer multiple of 2**(-BITS).
"""
import argparse
from functools import cmp_to_key
from math import gcd, prod


BITS = 96
UNIT = 1 << BITS
GRID = 47


def radicals(limit):
    primes = [[] for _ in range(limit + 1)]
    for p in range(2, limit + 1):
        if not primes[p]:
            for m in range(p, limit + 1, p):
                primes[m].append(p)
    for m, ps in enumerate(primes):
        if len(ps) >= 2 and prod(ps) == m:
            yield m, ps


def polynomial(ps):
    # The first 2**j terms give the polynomial for the first j primes,
    # always normalized with the gcd for the entire list.
    g = gcd(*(p - 1 for p in ps))
    divs = [(1, 1)]
    for p in ps:
        divs.extend([(d * p, -s) for d, s in divs])
    return [((d - 1) // g, s) for d, s in divs]


def power(x, n):
    """Lower bound on UNIT*(x/UNIT)**n. Error at most max(0,n-1).

    Each rounded multiplication of numbers in [0,1] adds at most
    one unit to the sum of the two errors. Expand the squaring tree
    to count n-1 internal nodes. Multiplication by 1 is exact.
    """
    y = UNIT
    while n:
        if n & 1:
            y = (y * x) >> BITS
        n >>= 1
        x = (x * x) >> BITS
    return y


def location(poly, x):
    """Return -1 below the first root, +1 above, 0 if inconclusive.

    All prefixes strictly positive proves "below" by the first-root
    recursion. Any negative prefix proves "above" by inclusion.
    """
    low = high = 0
    positive = True
    for i, (e, s) in enumerate(poly, 1):
        v = power(x, e)
        error = max(0, e - 1)
        low += s * v - (error if s < 0 else 0)
        high += s * v + (error if s > 0 else 0)
        if i & (i - 1) == 0:
            if high < 0:
                return 1
            if low <= 0:
                positive = False
    return -1 if positive else 0


def bracket(m, poly):
    # Floating point proposes a grid cell only. Correctness rests
    # solely on the two exact location tests below.
    a, b = 0, 1 << GRID
    while b - a > 1:
        mid = (a + b) // 2
        x = mid / (1 << GRID)
        total = 0.0
        for i, (e, s) in enumerate(poly, 1):
            total += s * x**e
            if i & (i - 1) == 0 and total <= 0:
                b = mid
                break
        else:
            a = mid
    for j in range(GRID):
        lo = (a - (1 << j)) << (BITS - GRID)
        hi = (b + (1 << j)) << (BITS - GRID)
        if lo <= 0 or hi >= UNIT:
            break
        if location(poly, lo) == -1 and location(poly, hi) == 1:
            return lo, hi, m, poly
    raise ArithmeticError(("root bracket failed", m))


def sign(poly, lo, hi):
    """Bound a polynomial over [lo,hi] after removing its initial power."""
    shift = min(e for e, c in poly.items() if c)
    low = high = 0
    for e, c in poly.items():
        if not c:
            continue
        n = e - shift
        a = power(lo, n)
        b = power(hi, n) + max(0, n - 1)
        low += c * (a if c > 0 else b)
        high += c * (b if c > 0 else a)
    return int(low > 0) - int(high < 0)


def order(p, q, lo, hi):
    """Prove a strict order of first roots using R = A*P - B*Q.

    A and B start as 1. Cancel a leading term by adding one monomial
    to either multiplier. Use only a certificate positive in both.
    If R is negative at Q's first root, P's first root is earlier.
    If R is positive at P's first root, Q's first root is earlier.
    """
    def subtract(rem, poly, shift, c):
        diff = rem.copy()
        for e, s in poly:
            diff[e + shift] = diff.get(e + shift, 0) - c * s
        return diff

    def search(rem, a, b, steps):
        direction = sign(rem, lo, hi)
        if direction and sign(a, lo, hi) == sign(b, lo, hi) == 1:
            return direction
        if not steps:
            return 0
        shift = min(e for e, c in rem.items() if c)
        c = rem[shift]
        return (search(subtract(rem, q, shift, c), a, b | {shift: c}, steps - 1)
                or search(subtract(rem, p, shift, c), a | {shift: -c}, b, steps - 1))

    return search(subtract(dict(p), q, 0, 1), {0: 1}, {0: 1}, 5)


def separate(cluster, lo, hi):
    """Sort by first root and verify every adjacent comparison."""
    def compare(left, right):
        if left[2] == right[2]:
            return 0
        p, q = left[3], right[3]
        direction = order(p, q, lo, hi)
        if not direction:
            raise ArithmeticError(("difference unresolved", left[2], right[2]))
        return direction

    cluster.sort(key=cmp_to_key(compare))
    for left, right in zip(cluster, cluster[1:]):
        if compare(left, right) != -1:
            raise ArithmeticError(("order failed", left[2], right[2]))


def certify(limit):
    intervals = sorted(bracket(m, polynomial(ps)) for m, ps in radicals(limit))
    i = groups = largest = adjacent = 0
    while i < len(intervals):
        lo, hi = intervals[i][:2]
        j = i + 1
        while j < len(intervals) and intervals[j][0] <= hi:
            hi = max(hi, intervals[j][1])
            j += 1
        if j - i >= 2:
            separate(intervals[i:j], lo, hi)
            groups += 1
            largest = max(largest, j - i)
            adjacent += j - i - 1
        i = j
    print("Radical limit", limit, "certified distinct roots", len(intervals))
    print("Overlapping clusters", groups, "largest", largest,
          "adjacent comparisons", adjacent)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int, nargs="?", default=1_000_000)
    certify(parser.parse_args().limit)
