"""Independent planted control for comment C2. Python 3.8+, standard library.

All levels supplied to the recognizer are integers in units of 2**(-48).
Binary search uses implicit sorted rows, never a quadratic difference table.
"""

from bisect import bisect_left
from math import isqrt, sqrt
from random import Random

SCALE = 1 << 48
TOL = 4  # ticks for comparing differences. Final verification is exact.
SEED = 20261214


def sums(a, b):
    return sorted(x + y for x in a for y in b)


def recognize(levels, tol=TOL):
    """Return (factors or None, number of axis candidates).

    The only input is the multiset of levels. Factor minima sum to min(levels),
    with that entire shift put into the first list when returning the factors.
    This recognizer can reject nongeneric additive inputs.
    """
    levels = sorted(levels)
    n = len(levels)
    m = isqrt(n)
    if m < 2 or m*m != n or tol < 0:
        raise ValueError("Expected a square size >= 4 and nonnegative tolerance")
    if any(y-x <= 2*tol for x, y in zip(levels, levels[1:])):
        return None, 0  # require at most one match per row within tolerance

    def multiplicity(gap):
        # Row i contains levels[j]-levels[i], j>i, already sorted in j.
        # Its lower-bound index cannot decrease when i increases.
        low = 1
        total = 0
        for i, x in enumerate(levels):
            target = x + gap
            low = bisect_left(levels, target - tol, max(low, i+1))
            if low == n:
                break
            if levels[low] <= target + tol:
                total += 1
        return total

    zero = levels[0]
    axes = [y-zero for y in levels[1:] if multiplicity(y-zero) == m]
    k = len(axes)
    if k != 2*m-2:
        return None, k
    pivot = axes[0]
    a, b = [zero, zero+pivot], [0]
    for x in axes[1:]:
        if multiplicity(x-pivot) == m:
            a.append(zero+x)
        else:
            b.append(x)
    if len(a) != m or len(b) != m or sums(a, b) != levels:
        return None, k
    return (a, b), k


def canonical(a, b):
    """Remove the additive gauge and exchange ambiguity for comparison."""
    return sorted(sorted(x-min(row) for x in row) for row in (a, b))


def goe_levels(n, rng):
    """Approximate normalized GOE eigenvalues for a negative control only.

    Orthogonal reduction gives independent N(0,2/n) diagonal and
    chi_{n-i}/sqrt(n) subdiagonal entries for i=1,...,n-1.
    Use Sturm bisection and check the first two spectral moments.
    """
    diagonal = [rng.gauss(0, sqrt(2/n)) for _ in range(n)]
    off2 = [sum(rng.gauss(0, 1)**2 for _ in range(j))/n
            for j in range(n-1, 0, -1)]
    bound = max(map(abs, diagonal)) + 2*sqrt(max(off2)) + 1

    def below(x):
        pivot = diagonal[0] - x
        count = int(pivot < 0)
        for i, square in enumerate(off2, 1):
            pivot = diagonal[i] - x - square/(pivot or 1e-200)
            count += pivot < 0
        return count

    eig = []
    for rank in range(n):
        left, right = -bound, bound
        for _ in range(60):
            mid = (left+right)/2
            if below(mid) <= rank:
                left = mid
            else:
                right = mid
        eig.append((left+right)/2)
    assert abs(sum(eig)-sum(diagonal)) < 1e-10
    assert abs(sum(x*x for x in eig) - sum(x*x for x in diagonal)
               - 2*sum(off2)) < 1e-10
    return [round(SCALE*x) for x in eig]


def main():
    print("Gaussian factors, 48 fractional bits, difference tolerance 4 ticks")
    print("N trial axes exact_factors max_abs max/bandwidth max/mean_spacing")
    for n in (64, 256, 1024, 4096):
        for trial in range(1, 6):
            rng = Random(SEED + 100*n + trial)
            m = isqrt(n)
            a, b = [[round(SCALE*rng.gauss(0, 1)) for _ in range(m)]
                    for _ in range(2)]
            levels = sums(a, b)
            result, k = recognize(levels)
            assert result is not None, (n, trial, k)
            equal = canonical(a, b) == canonical(*result)
            errors = [abs(x-y) for x, y in zip(levels, sums(*result))]
            worst = max(errors)
            width = levels[-1] - levels[0]
            assert equal and worst == 0
            print(n, trial, k, equal, worst/SCALE, worst/width,
                  worst*(n-1)/width, flush=True)
    print("Negative controls: N, measured axis count, required count, accepted")
    for n in (64, 256):
        result, k = recognize(goe_levels(n, Random(SEED + 100*n)))
        print(n, k, 2*isqrt(n)-2, result is not None)
        assert result is None


if __name__ == "__main__":
    main()
