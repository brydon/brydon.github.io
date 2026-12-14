"""Separate even radicals with five from those without, both omitting three.

Run python -B five.py. All arithmetic is integral. The candidate first
roots are restricted to [0, CAP / UNIT] by the radical containing five.
"""
from functools import lru_cache
from math import isqrt


K = 192
BITS = 112
UNIT = 1 << BITS
CAP = 755 * UNIT // 1000
PRIMES = [q for q in range(5, K + 1)
          if all(q % d for d in range(2, isqrt(q) + 1))]


@lru_cache(maxsize=None)
def bracket(selected, p):
    """Bound every candidate with exactly these odd primes through p."""
    coeff = {1: 1, 2: -1}
    for q in selected:
        coeff.update({d * q: -s for d, s in coeff.items() if d * q <= K})
    future = [q for q in PRIMES if q > p]

    def bisect(lower):
        a, b = 0, CAP
        for _ in range(64):
            m = (a + b) // 2
            w = [UNIT]
            for _ in range(K):
                w.append((w[-1] * m) >> BITS)
            f = sum(s * w[d - 1] for d, s in coeff.items())
            error = K * K + 10 * (w[K] + K)
            if lower:
                if f - sum(w[q - 1] for q in future) > error:
                    a = m
                else:
                    b = m
            else:
                if f < -error:
                    b = m
                else:
                    a = m
        return a if lower else b

    return bisect(True), bisect(False)


def certify():
    pairs = [((5,), ())]
    counts = []
    for p in PRIMES[1:]:
        survivors = []
        for left, right in pairs:
            for first in (left, left + (p,)):
                a, b = bracket(first, p)
                for second in (right, right + (p,)):
                    c, d = bracket(second, p)
                    if max(a, c) <= min(b, d):
                        survivors.append((first, second))
        pairs = survivors
        counts.append(len(pairs))
        if not pairs:
            print("Separated through prime", p)
            print("Surviving pairs", counts)
            return
    raise ArithmeticError("Unresolved pairs", pairs)


if __name__ == "__main__":
    certify()
