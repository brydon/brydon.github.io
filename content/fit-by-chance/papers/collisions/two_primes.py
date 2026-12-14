"""Finite tests for universal equalities of products of trace factors.

Run python -B two_primes.py with Python 3.10 or later. No dependencies.
The polynomial comparisons use integer vectors in increasing power order.
The final root experiment uses floating point and is illustrative only.
No finite test certifies the general theorem.
"""
from cmath import exp, phase
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, log, pi
from random import Random


def require(test, context):
    if not test:
        raise AssertionError(context)


@lru_cache(None)
def primes(r):
    factors = []
    p = 2
    while p * p <= r:
        if r % p == 0:
            factors.append(p)
            while r % p == 0:
                r //= p
        p += 1
    if r > 1:
        factors.append(r)
    return tuple(factors)


@lru_cache(None)
def terms(r):
    """Sparse A_r from the divisor identity, independent of the factorization."""
    a = Counter({r: 1})
    for d in range(1, r):
        if r % d == 0:
            a.subtract(dict(terms(d)))
    return tuple(sorted((i, v) for i, v in a.items() if v))


def attach(f, r, k):
    """Multiply f by A_r minus r times k."""
    out = [-r * k * c for c in f] + [0] * r
    for i, v in terms(r):
        for j, c in enumerate(f):
            out[i + j] += c * v
    return tuple(out)


def remove(f, r, k):
    """Exact monic division, checking the remainder."""
    rem = list(f)
    out = [0] * (len(rem) - r)
    for i in reversed(range(len(out))):
        out[i] = c = rem[i + r]
        if c:
            rem[i] += c * r * k
            for j, v in terms(r):
                rem[i + j] -= c * v
    require(out and not any(rem), ('division', r, k))
    return tuple(out)


def expand(m, shifts_only=False):
    f = (1,)
    for r, count in sorted(m.items()):
        if shifts_only and r < 3:
            continue
        for k in range(int(shifts_only), count):
            f = attach(f, r, k)
    return f


def signature(m):
    """Old invariant on the prime powers, plus all mixed multiplicities."""
    a, b = m[1], m[2]
    z = (a >= 1) + (b >= 1)
    d = [2] if b >= 2 else []
    extra, repeated = [], []
    for r, count in sorted(m.items()):
        if r < 3:
            continue
        factors = primes(r)
        if len(factors) >= 2:
            extra.append((r, count))
        else:
            p, = factors
            z += r // p
            d.append(r - r // p)
            if count > 1:
                repeated.append((r, count - 1))
    return (max(a - 3, 0), max(b - 2, 0), (a >= 2) + (b == 1),
            (a >= 3) + (b >= 2), z, tuple(sorted(d)),
            tuple(repeated), tuple(extra))


def classify(limit):
    """Generate each partition once, expanding the added factor at each step."""
    allowed = [r for r in range(1, limit + 1) if r % 4 == 2 or len(primes(r)) <= 2]
    require(allowed == list(range(1, limit+1)), 'expected all parts at this limit')
    by_vector, by_data = {}, {}
    least = Counter()
    beyond = Counter()
    m = Counter()

    def visit(start, weight, f):
        for i in range(start, len(allowed)):
            r = allowed[i]
            if r + weight > limit:
                break
            g = attach(f, r, m[r])
            m[r] += 1
            key = signature(m)
            least[len({primes(r)[0] for r, count in key[-1]})] += 1
            beyond[any(s % 4 == 2 and count > s // 2 for s, count in key[-1])] += 1
            require(by_vector.setdefault(g, key) == key, ('necessity', m))
            require(by_data.setdefault(key, g) == g, ('sufficiency', m))
            visit(i, weight + r, g)
            m[r] -= 1
            if not m[r]:
                del m[r]

    visit(0, 0, (1,))
    print(f'Weights 1..{limit}: {sum(least.values())} partitions, '
          f'{len(by_vector)} polynomial classes')
    print(f'{least[0]} plain, {least[1]} with one least prime among mixed '
          f'parts, {sum(least.values()) - least[0] - least[1]} with several')
    print(f'{beyond[True]} partitions exceed the first-coefficient bound')


def first_odd(f):
    """First odd coefficient of the monic polynomial reversed at infinity."""
    return next(((j, -f[-1-j]) for j in range(1, len(f), 2) if f[-1-j]), None)


def read_shifts(f):
    """Use reflections alone in the subfamily m_{2s} <= s for odd s >= 3."""
    found = {}
    scale = 1
    while f != (1,):
        require(f[0] and f[-1] == 1 and (len(f)-1) % scale == 0, 'bad block')
        pair = first_odd(f[::scale])
        if pair is None:
            scale *= 2
            continue
        s, amount = pair
        if scale == 1:
            tri, rest = divmod(amount, s)
            h = (isqrt(8 * tri + 1) - 1) // 2
            require(s >= 3 and h * (h + 1) // 2 == tri, ('triangular', s))
            blocks = [(s, h), (2*s, rest)]
        else:
            blocks = [(2*scale*s, amount)]
        require(amount > 0, ('sign', s, amount))
        for r, h in blocks:
            if h:
                require(r not in found, ('duplicate', r))
                found[r] = h
                for k in range(1, h + 1):
                    f = remove(f, r, k)
    return found


def reflections():
    rng = Random(20261214)
    cases = [Counter(), Counter({3: 3, 6: 3, 12: 4, 24: 4, 48: 4})]
    for s in (3, 5, 7, 9, 11, 15, 21):
        for count in (s - 1, s):
            cases.append(Counter({s: 4, 2*s: count, 4*s: 2, 8*s: 2}))
        # One above the cap, the first reflected coefficient alone is ambiguous.
        left = expand({2*s: s + 1}, True)
        right = expand({s: 2}, True)
        require(first_odd(left) == first_odd(right) == (s, s) and left != right,
                ('above cap', s))
    for _ in range(200):
        m = Counter()
        for r in rng.sample(range(3, 65), 7):
            bound = min(5, r // 2) if r % 4 == 2 else 5
            m[r] = rng.randint(1, bound)
        cases.append(m)
    for m in cases:
        expected = {r: n-1 for r, n in m.items() if n > 1}
        require(read_shifts(expand(m, True)) == expected, ('reflection', m))
    print(f'{len(cases)} shifted products recovered, 7 first-coefficient '
          'ambiguities one above the cap')


def presence_tests():
    """Recover unshifted degrees twice an odd number by reflection."""
    cases = [(3, 7, 8, 30, 105), (4, 5, 9, 30, 105),
             (15, 30, 42, 60, 90, 105, 210, 420, 462),
             (4, 9, 11, 15, 60, 105), (6, 30, 150, 210, 330, 2310)]
    rng = Random(20261215)
    cases.extend(tuple(rng.sample(range(3, 128), 9)) for _ in range(100))
    for parts in cases:
        f = expand(Counter(parts))
        found = []
        while (entry := first_odd(f)) is not None:
            s, value = entry
            require(value == 1 and s >= 3, ('visibility', parts, entry))
            found.append(2*s)
            f = remove(f, 2*s, 0)
        require(sorted(r for r in parts if r % 4 == 2) == found, parts)
    print(f'{len(cases)} unshifted products, visible degrees recovered')

    for extra in [(30,), (30, 105, 105), (15, 21, 45, 30, 105, 105),
                  (60, 60, 66, 78, 210), (30, 210, 420, 420)]:
        a = Counter(extra + (4, 5, 9))
        b = Counter(extra + (3, 7, 8))
        require(expand(a) == expand(b) and signature(a) == signature(b),
                ('mixed equality', extra))
    print('Five further mixed equalities, including the weight-258 example')


def lags(a, b, n):
    """Positive-lag autocorrelation of 1-X^a-X^b+X^n, with multiplicities."""
    support = [(0, 1), (a, -1), (b, -1), (n, 1)]
    coeffs = Counter()
    for i, c in support:
        for j, d in support:
            if i > j:
                coeffs[i-j] += c*d
    return tuple(sorted((i, c) for i, c in coeffs.items() if c))


def reversals(limit):
    # Any potential partner also has two internal terms, both negative.
    tests = 0
    for n in range(3, limit + 1):
        candidates = {}
        for a in range(1, n):
            for b in range(a+1, n):
                candidates.setdefault(lags(a, b, n), set()).add((a, b))
        for a in range(1, n):
            for b in range(a+1, (n+1)//2):
                require(candidates[lags(a, b, n)] == {(a, b), (n-b, n-a)},
                        ('reversal partner', n, a, b))
                tests += 1
    print(f'{tests} autocorrelations with 0 < a < b < N/2 through N={limit}')


def identify(r):
    """Read a, b and N from the first three nonconstant terms of f/f*."""
    poly = terms(r)
    d0 = poly[0][0]
    f = dict((j-d0, c) for j, c in poly)
    degree = max(f)
    den = [(degree-j, c) for j, c in f.items() if j < degree]
    require(f[0] == f[degree] == 1, ('normalization', r))
    quotient = [1]
    hits = []
    for i in range(1, degree+1):
        v = f.get(i, 0) - sum(c*quotient[i-j] for j, c in den if j <= i)
        quotient.append(v)
        if v:
            hits.append((i, v))
            if len(hits) == 3:
                break
    (a, u), (b, v), (t, w) = hits
    require((u, v, w) == (-1, -1, 1), ('quotient coefficients', r))
    n = b+t
    d, rem = divmod(a*b, n-a-b)
    require(rem == 0 and a % d == b % d == 0, ('degree extraction', r))
    require((a//d + 1, b//d + 1) == primes(r) and n+d == r, ('degree', r))


def factor_tests():
    degrees = {r for r in range(2, 501) if len(primes(r)) == 2}
    for p, others in [(2, (3, 5, 7)), (3, (5, 7, 11)),
                      (5, (7, 13)), (7, (11, 13))]:
        for q in others:
            for d in (1, p, q, p*q):
                r = p*q*d
                exps = [d*(q-1+j*(p-1)) for j in range(q)]
                period = gcd(*exps)
                require(period == d*gcd(p-1, q-1), ('period', r))
                for prime in primes(period):
                    if prime < p:
                        while period % prime == 0:
                            period //= prime
                require(period == d, ('strip small primes', r))
                prod = Counter()
                for i, val in [(d, 1), (d*p, -1)]:
                    prod[i] += val
                    for j in exps:
                        prod[i+j] -= val
                require(prod == Counter(dict(terms(r))), ('factorization', r))
                degrees.add(r)
    for r in sorted(degrees):
        identify(r)
    for parts in [(15, 21, 45, 45), (6, 6, 6, 10, 12, 12, 20),
                  (35, 55, 175, 175), (77, 91, 91, 119),
                  (6, 6, 6, 10, 15, 21, 35, 45, 45, 77),
                  (6,)*6 + (10,)*8 + (15, 21, 35)]:
        a = Counter(parts + (4, 5, 9))
        b = Counter(parts + (3, 7, 8))
        require(expand(a) == expand(b) and signature(a) == signature(b),
                ('extended equality', parts))
    print(f'{len(degrees)} degrees recovered by reversal quotients, '
          '40 factorizations and root periods, 6 extended equalities')


def ratio_prefix(r, end):
    """Normalize A_r at both ends, then divide at zero over the integers."""
    poly = terms(r)
    start, sign = poly[0]
    num = {j-start: c*sign for j, c in poly}
    den = [(r-j, c) for j, c in poly if j < r]
    result = []
    for i in range(end+1):
        result.append(num.get(i, 0) - sum(v*result[i-k] for k, v in den if k <= i))
    return tuple(result)


def mixed_ratios(limit):
    # Comparing to degree 2*limit suffices by cross-multiplying two quotients.
    seen = {}
    for r in range(2, limit+1):
        if len(primes(r)) < 2:
            continue
        q = ratio_prefix(r, 2*limit)
        require(q[0] == 1 and any(q[1:]), ('reciprocity', r))
        require(q not in seen, ('equal quotients', r, seen.get(q)))
        seen[q] = r
    for r, first in [(60, 8), (84, 12), (420, 8)]:
        a, b = ratio_prefix(15, first), ratio_prefix(r, first)
        require(a[:-1] == b[:-1] and a[-1] != b[-1], ('walkthrough', r))
    print(f'{len(seen)} distinct mixed reversal quotients through degree {limit}')


def witness(r, k):
    """Newton iteration in w = r log(z), starting one turn above the real log."""
    target = r*k
    w = log(target) + 2j*pi
    for _ in range(20):
        f, df = -target, 0
        for j, sign in terms(r):
            term = sign * exp(w * (j/r))
            f += term
            df += term * (j/r)
        if abs(f) < 1e-14*target:
            break
        w -= f/df
    z = exp(w/r)
    require(abs(z) > 1 and 2*pi/r - 1e-13 <= phase(z) < 2*pi/(r-1),
            ('root sector', r, k, z))
    return z


def root_experiment(limit):
    """Check one numerical witness for every sampled maximal k/r.

    For each other degree d the closest eligible shift is the nearest
    integer to Re(A_d(z))/d, clipped to 1..floor(k*d/r). At the same
    degree only the immediately smaller shift k-1 can be closest.
    """
    degrees = range(3, limit+1)
    roots = comparisons = 0
    worst = 0.0
    smallest = 1.0
    for r in degrees:
        for k in range((r+1)//2, 2*r+1):
            z = witness(r, k)
            roots += 1
            powers = [z**i for i in range(limit+1)]
            for d in degrees:
                value = sum(c*powers[j] for j, c in terms(d))
                top = k*d//r
                if d == r:
                    worst = max(worst, abs(value-r*k)/(r*k))
                    top -= 1
                if not top:
                    continue
                j = max(1, min(top, round(value.real/d)))
                comparisons += 1
                smallest = min(smallest, abs(value-d*j)/(abs(value)+d*j))
    require(worst < 1e-11 and smallest > 1e-8, ('numerical check', worst, smallest))
    print(f'Floating point through degree {limit}: {roots} witnesses, '
          f'{comparisons} nearest competing shifts')
    print(f'Max relative residual {worst:.3g}, min normalized gap {smallest:.3g}')


if __name__ == '__main__':
    factor_tests()
    reversals(64)
    reflections()
    mixed_ratios(500)
    presence_tests()
    classify(36)
    root_experiment(120)
