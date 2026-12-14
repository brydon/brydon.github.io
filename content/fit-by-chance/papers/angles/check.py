"""Finite checks for 'Which phase gap is hardest to fit?'

Run python check.py (Python 3.8+, standard library). The finite scans use
integer ticks and fractions. The limiting distribution uses binary64 with
analytic truncation estimates, not interval arithmetic or a limit proof.
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import exp, pi, sqrt, fsum, factorial
from random import Random


def gap(x, y, period):
    d = (x - y) % period
    return min(d, period - d)


def pairing_ranges(xs, period):
    """Enumerate the minimum and maximum gap of every labelled pairing."""
    x = xs[0]
    for i in range(1, len(xs)):
        d = gap(x, xs[i], period)
        if len(xs) == 2:
            yield d, d
        else:
            for a, b in pairing_ranges(xs[1:i] + xs[i + 1:], period):
                yield min(a, d), max(b, d)


def envelope(ranges, period):
    """Return all knots as (angle, cost) in turns. Interpolate linearly.

    The interval [a,b] costs max(theta-a,b-theta)/2 in tick units.
    A smaller contained interval dominates it everywhere. Among survivors
    both endpoints strictly increase, and adjacent switches occur at
    (a_i + b_{i+1})/2, between their respective V minima.
    """
    keep = []
    for a, b in sorted(set(ranges), key=lambda pair: (-pair[0], pair[1])):
        if not keep or b < keep[-1][1]:
            keep.append((a, b))
    keep.reverse()
    # Integer coordinates here stand for 2*period*theta and 4*period*cost.
    knots = [(0, 2 * keep[0][1])]
    for i, (a, b) in enumerate(keep):
        if i:
            left = keep[i - 1][0]
            knots.append((left + b, b - left))
        knots.append((a + b, b - a))
    knots.append((period, period - 2 * keep[-1][0]))
    return [(Fraction(t, 2 * period), Fraction(d, 4 * period))
            for t, d in sorted(set(knots))]


def exact_scan(xs, period):
    """Coordinates are integer multiples of 1/period turns. Small even N only."""
    if not xs or len(xs) % 2 or period <= 0:
        raise ValueError("Need a positive even sample size and positive period")
    return envelope(pairing_ranges(xs, period), period)


def half_turn(xs, period):
    """Opposite sorted ranks give the optimum for theta=1/2."""
    x = sorted(t % period for t in xs)
    b = len(x) // 2
    return Fraction(max(abs(2 * (x[i + b] - x[i]) - period) for i in range(b)),
                    4 * period)


def check_scan(xs, period):
    ranges = list(pairing_ranges(xs, period))
    n = len(xs)
    assert len(ranges) == factorial(n) // (2**(n // 2) * factorial(n // 2))
    knots = envelope(ranges, period)
    assert knots[-1] == (Fraction(1, 2), half_turn(xs, period))
    assert min(d for _, d in knots) == Fraction(min(b - a for a, b in ranges),
                                                4 * period)
    # Independently partition by ALL branch crossings, including inactive ones.
    # Between consecutive crossings no ordering of affine costs changes.
    ds = sorted({gap(a, b, period) for a, b in combinations(xs, 2)})
    events = {a + b for a, b in combinations_with_replacement(ds, 2)}
    events.update((0, period))
    i = 0
    for t in sorted(events):
        theta = Fraction(t, 2 * period)
        while theta > knots[i + 1][0]:
            i += 1
        x, y = knots[i]
        z, w = knots[i + 1]
        expected = min(max(t - 2*a, 2*b - t) for a, b in ranges)
        assert y + (theta - x) * (w - y) / (z - x) == Fraction(expected, 4 * period)


def check_projection(xs, period, q):
    """Check q A_q(H_N)/sqrt(N) = max absolute folded semicircle discrepancy.

    Work on a common integer grid and use left-continuous counts [0,t).
    Each projected function is constant between jumps, including at the
    right endpoint. The folding test counts arcs [s,s+1/2) directly.
    """
    assert q >= 2 and q % 2 == 0
    n = len(xs)
    L = period * q
    points = [q * (x % period) for x in xs]

    def primitive(t):
        # N L times the empirical CDF minus the uniform CDF
        u = t % L
        return L * sum(x < u for x in points) - n * u

    breaks = {(x - j*period) % L for x in points for j in range(q)}
    lhs = max(abs(sum((-1)**j * primitive(t + j*period) for j in range(q)))
              for t in breaks)
    folded = [(q // 2 * x) % L for x in points]
    edges = set(folded) | {(y - L // 2) % L for y in folded}
    rhs = L * max(abs(sum((y - s) % L < L // 2 for y in folded) - n // 2)
                  for s in edges)
    assert lhs == rhs


def z_direct(a):
    """Alternating eigenfunction expansion, with first omitted term bound."""
    vals = []
    for k in range(1, 10000):
        term = 2 * exp(-pi*pi*k*k / (8*a*a))
        if term < 1e-19:
            return fsum(vals), term
        vals.append(term if k % 2 else -term)
    raise ArithmeticError("Use the dual expansion for large arguments")


def z_dual(a):
    """Poisson-dual tail expansion. Successive ratios decrease geometrically."""
    vals = []
    for k in range(10000):
        term = 2 * sqrt(8/pi) * a * exp(-2 * (2*k+1)**2 * a*a)
        remaining = term / (1 - exp(-16 * (k+1) * a*a))
        if remaining < 1e-19:
            return 1 - fsum(vals), remaining
        vals.append(term)
    raise ArithmeticError("Use the direct expansion for small arguments")


def z_cdf(a):
    return z_direct(a) if a <= 1 else z_dual(a)


def omitted_product_bound(a):
    """Bound 1 - product_{j>=0} F_Z(2^j a), for a >= 1."""
    assert a >= 1
    # Bound each tail by its first summand times a geometric factor. On
    # doubling a the first summand changes by a factor 2*exp(-6*a*a).
    return 2 * sqrt(8/pi) * a * exp(-2*a*a) / (
        (1 - exp(-16*a*a)) * (1 - 2*exp(-6*a*a)))


def scan_cdf(x):
    """CDF of the limiting worst gap, and series/product truncation estimate."""
    if x <= 0:
        return 0.0, 0.0
    a, value, err = 2*x, 1.0, 0.0
    while a < 1 or omitted_product_bound(a) > 1e-18:
        f, rem = z_cdf(a)
        value *= f
        err += rem
        a *= 2
    return value, err + omitted_product_bound(a)


def quantile(prob):
    lo, hi = 0.0, 2.0
    assert 0 < prob < scan_cdf(hi)[0]
    for _ in range(60):
        mid = (lo + hi) / 2
        if scan_cdf(mid)[0] < prob:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the checks are enabled.")
    cases = [([0, 1, 50, 51], 100), ([0, 0, 0, 0], 17),
             ([0, 0, 1, 1, 4, 4, 7, 7], 8), ([0, 2, 5, 7, 9, 13], 15)]
    rng = Random(20261214)
    for n in range(2, 11, 2):
        for _ in range(4):
            cases.append(([rng.randrange(101) for _ in range(n)], 101))
    qs = range(2, 21, 2)
    for xs, period in cases:
        check_scan(xs, period)
        for q in qs:
            check_projection(xs, period, q)
    print(len(cases), "exact scans and half turns,", len(cases)*len(qs),
          "folded projection checks")
    knots = exact_scan(*cases[0])
    peak = max(knots, key=lambda xy: xy[1])
    assert peak == (Fraction(1, 4), Fraction(3, 25))
    print("0, .01, .50, .51: maximum at", peak[0], "of", peak[1],
          "and half-turn cost", knots[-1][1])
    for a in (0.5, 0.75, 1, 1.25, 1.5, 2):
        assert abs(z_direct(a)[0] - z_dual(a)[0]) < 2e-15
    for a in (1, 1.5, 2, 3):
        product = 1.0
        for k in range(6):
            product *= z_dual(a * 2**k)[0]
        assert 1 - product <= omitted_product_bound(a) + 2e-15
    for x in (0.25, 0.5, 0.75, 1.0):
        f, err = scan_cdf(x)
        assert err < 2e-18
        print("F({:g}) = {:.12f}".format(x, f))
    for p in (0.05, 0.5, 0.90, 0.95, 0.99):
        x = quantile(p)
        assert abs(scan_cdf(x)[0] - p) < 2e-15
        print("quantile {:2.0%} = {:.12f}".format(p, x))


if __name__ == "__main__":
    main()
