"""Finite checks for rare angular peaks. Python 3.10+, standard library only.

Run python -B check.py, with assertions enabled. No input files needed.
The filter, folded-count and matching checks use integers. Cosine sums use
binary64 arithmetic. The conditional-height examples test consequences of
the proposed limiting formula, not the probability limit itself.
"""
from cmath import exp
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import cos, fsum, gcd, lcm, pi, sin, sqrt
from random import Random


def shared(q, Q):
    """Fraction of the frequencies of Q selected by q."""
    return Fraction(Q, lcm(q, Q)) if (q & -q) == (Q & -Q) else Fraction(0)


def shifts(q, Q):
    """Integer numerator of the convolution of two alternating filters.

    The projection operators have coefficients (-1)^j/q and (-1)^i/Q.
    The returned coefficients, divided by q*Q, are on a grid of size L.
    """
    L = lcm(q, Q)
    terms = [0] * L
    for j in range(q):
        for i in range(Q):
            terms[(j*(L//q) + i*(L//Q)) % L] += 1 - 2*((j+i) % 2)
    return terms


def check_filters():
    pairs = disjoint = 0
    for Q in range(2, 65, 2):
        for q in range(2, 65, 2):
            pairs += 1
            L = lcm(q, Q)
            a = shifts(q, Q)
            common = [k for k in range(Q//2, L, Q) if k % q == q//2]
            # A full common period counts each mode with equal weight.
            assert Fraction(len(common), L//Q) == shared(q, Q)
            if common:
                assert common == [L//2]
                assert a == [(-1)**j*gcd(q, Q) for j in range(L)]
            else:
                assert not any(a)
                disjoint += 1
            # If x^2 pi^2 = z, the proposed squared height times pi^2 is
            # max(1/q, z * shared(q,Q)^2). Check the switch threshold
            # independently through the signed spatial filter at shift 0.
            for multiplier in (1, 2, 3, 5, 9, 17):
                z = Fraction(multiplier, Q)
                forced = z*Fraction(a[0], q)**2
                predicted = max(Fraction(1, q), z*shared(q, Q)**2)
                assert predicted == max(Fraction(1, q), forced)
                changed = bool(common) and multiplier*gcd(q,Q)**2 > q*Q
                assert (predicted > Fraction(1, q)) == changed
    print(f"{pairs} filter pairs, {disjoint} disjoint, {6*pairs} height comparisons.")


def check_covariances():
    """Compare spatial and spectral formulas for the truncated log kernel.

    The irrelevant common prefactor is omitted. Distances are in turns.
    A translation by 1/L flips the sign. Beyond the first frequency K,
    the geometric-sum bound gives 1/(K |sin(pi L t)|) off the grid.
    """
    worst = 0.
    tests = 0
    for Q in (2, 4, 6, 8, 12, 20):
        for q in range(2, 25, 2):
            L = lcm(q, Q)
            weights = shifts(q, Q)
            for first, last in ((1, 48), (49, 512)):
                ks = range(first, last+1)
                modes = [k for k in ks if k % Q == Q//2 and k % q == q//2]
                for u in (0., .125, .375, .5, 1.):
                    t = u/L
                    direct = fsum(
                        w * fsum(cos(2*pi*k*(t+j/L))/k for k in ks)
                        for j, w in enumerate(weights) if w)/(q*Q)
                    spectral = fsum(cos(2*pi*k*t)/k for k in modes)
                    worst = max(worst, abs(direct-spectral))
                    if 0 < u < 1:
                        assert abs(spectral) <= 1/(first*abs(sin(pi*u))) + 2e-12
                    # A finite progression is a geometric sum, including
                    # the alternating sign at neighboring resonant centers.
                    z = exp(2j*pi*u)
                    if modes:
                        series = len(modes) if u in (0., 1.) else (1-z**len(modes))/(1-z)
                        geometric = exp(2j*pi*t*modes[0])*series
                        assert abs(sum(exp(2j*pi*k*t) for k in modes)-geometric) < 2e-10
                    if u in (0., 1.):
                        assert abs(spectral-(-1)**int(u)*fsum(1/k for k in modes)) < 2e-12
                    tests += 1
    assert worst < 2e-12
    print(f"{tests} band covariances, max absolute discrepancy {worst:.3g}.")


def check_folding():
    """Use half-open arcs, with ties and endpoints deliberately included."""
    rng = Random(20261214)
    count = 0
    for q in range(2, 65, 2):
        period = 8*q
        for n in (6, 30, 62):
            x = [0, 0, period//2, period-1] + [rng.randrange(period) for _ in range(n-4)]
            H = [period*sum(y < t for y in x)-n*t for t in range(period)]
            folded = [(q//2*y) % period for y in x]
            for t in range(period):
                projection = sum((-1)**j*H[(t-j*(period//q)) % period] for j in range(q))
                left = q//2*t-period//2
                excess = sum((y-left) % period < period//2 for y in folded)-n//2
                assert projection == period*excess
                count += 1
    print(f"{count} exact folded semicircle counts.")


def check_conditional_peaks():
    """At Q=4 only q=4r, r odd, can inherit a peak.

    In squared units z=pi^2*x^2, inheritance raises the ordinary height
    exactly when z>r/4. The half-turn baseline is z=1/2.
    """
    for z, expected in ((Fraction(1,2), [4]), (Fraction(3,4), [4]),
                        (Fraction(751,1000), [4,12]), (Fraction(5,4), [4,12]),
                        (Fraction(3,2), [4,12,20])):
        # q > 16*z cannot rise since shared(q,4) <= 4/q.
        changed = [q for q in range(2, 130, 2) if z*shared(q,4)**2 > Fraction(1,q)]
        assert changed == expected and 16*z < 130
        print(f"pi^2*x^2 = {str(z):>8}, increased denominators {changed}.")
    c2, c4 = 1/(pi*sqrt(2)), 1/(2*pi)
    assert abs(sqrt(3)*c4/3 - 1/(pi*sqrt(12))) < 1e-15
    # At margin u the proposed field peaks at x=c2+u. At u=0 the
    # limiting heights at 1/2 and 1/4 tie, even for strict finite upsets.
    for u in (0., .01, .05, .1, .25, 1.):
        x = c2+u
        h = {q: max(1/(pi*sqrt(q)), x*float(shared(q,4))) for q in range(2,130,2)}
        assert abs(max(h.values())-h[2]-u) < 1e-14
        assert abs(h[4]-x) < 1e-14
        assert abs(h[12]-max(1/(pi*sqrt(12)), x/3)) < 1e-14
        assert (h[12] > 1/(pi*sqrt(12))) == (x > sqrt(3)*c4)


@lru_cache(None)
def pairings(ids):
    if not ids:
        return ((),)
    i, *rest = ids
    return tuple(((i,j),)+extra for j in rest
                 for extra in pairings(tuple(k for k in rest if k != j)))


def match_scan(x, period):
    """Compare two exact computations of the maximum over all angles.

    Input phases are integer ticks on a dial of given period. Use half-tick
    angles and quarter-tick costs. Every pairing has affine branches with
    slopes +1 or -1 and even intercepts in these units. Thus all changes
    occur at integer angle indices, and checking every knot is exact.
    """
    n = len(x)
    d = [[min(abs(a-b), period-abs(a-b)) for a in x] for b in x]
    intervals = set()
    for pairs in pairings(tuple(range(n))):
        ds = [d[i][j] for i,j in pairs]
        intervals.add((min(ds),max(ds)))
    # For a fixed interval [a,b], scaled cost at t is max(t-2a,2b-t).
    # Keep only intervals with no strict subinterval from another fit.
    frontier = []
    for a,b in sorted(intervals):
        while frontier and frontier[-1][1] >= b:
            frontier.pop()
        if not frontier or a != frontier[-1][0]:
            frontier.append((a,b))
    candidates = [(0,2*frontier[0][1]), (period, period-2*frontier[-1][0])]
    candidates += [(a+b,b-a) for (a,_),(_,b) in zip(frontier,frontier[1:])]

    @lru_cache(None)
    def fit(mask, t):
        if not mask:
            return 0
        first = mask & -mask
        i = first.bit_length()-1
        rest = mask ^ first
        return min(max(abs(2*d[i][j]-t), fit(rest ^ (1<<j),t))
                   for j in range(n) if rest & (1<<j))

    costs = [fit((1<<n)-1,t) for t in range(period+1)]
    assert all(costs[t] == v for t,v in candidates)
    folded = [2*u % period for u in x]
    def deficit(i,j):
        diff = abs(folded[i]-folded[j])
        return period-2*min(diff,period-diff)
    via_fold = min(max(deficit(i,j) for i,j in pairs) for pairs in pairings(tuple(range(n))))
    assert via_fold == 2*costs[period//2]
    ordered = sorted(folded)
    line = ordered+[v+period for v in ordered]
    b=n//2
    span=min(line[i+b]-line[i] for i in range(n))
    assert 2*costs[period//2] == period - 2*span
    for i in range(n):
        if line[i+b]-line[i]!=span: continue
        g=min(line[i+1]-line[i],line[i+b]-line[i+b-1])
        assert 2*(max(costs)-costs[period//2]) >= g
    half = costs[-1]
    other = max(v for t,v in candidates if t < period)
    assert max(costs) == max(half,other)
    assert {i for i,v in enumerate(costs) if v == max(costs)} == {
        t for t,v in candidates if v == max(costs)}
    for delta in range(half+1):
        c = costs[period-delta]
        assert half-delta <= c <= max(half-delta,delta)
        if 2*delta <= half:
            assert c == half-delta
        if 0 < delta < half:
            assert c < half
    return (other > half)-(other < half)


def check_offsets():
    # Squared height costs in units of the typical half-turn height.
    from fractions import Fraction as F
    for pct in range(1, 81):
        x = 1 + F(pct, 100)
        for j in range(241):
            offset = F(j, 100)
            quarter = 2*(x+offset/2)**2
            eighth = 4*x*x
            # Direct minimization over the eligible denominator classes.
            assert min(quarter, eighth) == min(quarter, *(q*x*x/2 for q in range(8,65,4)))
            assert (quarter < eighth) == ((1+offset/(2*x))**2 < 2)
    print("19280 comparisons of the two predicted offset rates.")


def check_upsets():
    counts = {-1:0, 0:0, 1:0}
    for n in (2,4,6,8):
        for x in combinations_with_replacement(range(6),n):
            counts[match_scan(x,6)] += 1
    print(f"{sum(counts.values())} exact scans on a six-tick dial. "
          f"Half turn alone {counts[-1]}, tied {counts[0]}, beaten {counts[1]}.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    check_filters()
    check_covariances()
    check_folding()
    check_conditional_peaks()
    check_offsets()
    check_upsets()
