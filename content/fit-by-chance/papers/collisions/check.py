"""Exact checks for the collision-polynomial classification. Python 3.9+.

Run python check.py to check weights 1 through 36. Add --groups to print
every nonsingleton class, or --max-weight 40 to raise the exhaustive bound.
All polynomial vectors have increasing exponents. No files are read or written.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb, isqrt


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


@lru_cache(None)
def prime_base(n):
    """The prime p if n is a positive power of p, else zero."""
    if n < 2:
        return 0
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            while n % p == 0:
                n //= p
            return p if n == 1 else 0
    return n


def partitions(n, restricted, start=1):
    if not n:
        yield ()
    for r in range(start, n + 1):
        if restricted and r != 1 and not prime_base(r):
            continue
        for rest in partitions(n - r, restricted, r):
            yield (r,) + rest


@lru_cache(None)
def degree_polynomial(r):
    """Compute A_r from X^r = sum_{d | r} A_d, including composite r."""
    poly = [0] * r + [1]
    for d in range(1, r):
        if r % d == 0:
            for i, v in enumerate(degree_polynomial(d)):
                poly[i] -= v
    return tuple(poly)


def coefficients(parts):
    poly = [1]
    seen = Counter()
    for r in parts:
        factor = list(degree_polynomial(r))
        factor[0] -= r * seen[r]
        seen[r] += 1
        product = [0] * (len(poly) + r)
        for i, f in enumerate(factor):
            if f:
                for k, c in enumerate(poly):
                    product[i + k] += c * f
        poly = product
    return tuple(poly)


def value(poly, q):
    answer = 0
    for c in reversed(poly):
        answer = q * answer + c
    return answer


def invariant(parts):
    m = Counter(parts)
    a, b = m[1], m[2]
    c = (a >= 2) + (b == 1)
    e = (a >= 3) + (b >= 2)
    order = (a > 0) + (b > 0)
    degrees = [2] if b >= 2 else []
    repeats = []
    for r in sorted(m):
        if r >= 3:
            p = prime_base(r)
            require(p, ("outside prime-power support", r))
            order += r // p
            degrees.append(r - r // p)
            if m[r] >= 2:
                repeats.append((r, m[r] - 1))
    return (max(0, a - 3), max(0, b - 2), tuple(repeats),
            c, e, order, tuple(sorted(degrees)))


def label(parts):
    return "+".join(map(str, parts))


def classify(bound, show_groups):
    total = classes = nontrivial = pairs = largest = 0
    for j in range(1, bound + 1):
        by_poly = defaultdict(list)
        by_invariant = defaultdict(list)
        for parts in partitions(j, True):
            by_poly[coefficients(parts)].append(parts)
            by_invariant[invariant(parts)].append(parts)
            total += 1
        # Compare the entire equivalence relations in both directions.
        left = {tuple(group) for group in by_poly.values()}
        right = {tuple(group) for group in by_invariant.values()}
        require(left == right, ("classification mismatch", j, left ^ right))
        classes += len(left)
        for group in by_poly.values():
            largest = max(largest, len(group))
            if len(group) > 1:
                nontrivial += 1
                pairs += comb(len(group), 2)
                if show_groups or j <= 7:
                    print(f"  j={j}  " + " = ".join(map(label, group)))
    print(f"Weights 1..{bound}, prime powers and 1")
    print(f"  {total} partitions, {classes} polynomial classes, "
          f"{nontrivial} nonsingleton classes, {pairs} equal pairs, "
          f"largest class {largest}")
    print("  Full coefficient vectors and classification agree in both directions.")


def small_weights():
    require(prime_base(6) == 0, "6 is outside the theorem")
    require(degree_polynomial(6) == (0, 1, -1, -1, 0, 0, 1), "A_6")
    require((6,) not in set(partitions(6, True)), "restricted partition generator")
    first = []
    for j in range(1, 8):
        polys = {p: coefficients(p) for p in partitions(j, False)}
        require(len(polys) == (0, 1, 2, 3, 5, 7, 11, 15)[j],
                ("unrestricted partition count", j))
        for q in (3, 5):
            buckets = defaultdict(list)
            for p, poly in polys.items():
                count = value(poly, q)
                require(0 <= count <= q ** j, ("survivors", p, q, count))
                buckets[count].append(p)
            if j in (6, 7):
                print(f"All {len(polys)} partitions, j={j}, q={q}")
            for count, group in sorted(buckets.items()):
                if j in (6, 7):
                    print(f"  {count:5}  " + " = ".join(map(label, group)))
                if count > 0 and q == 3:
                    for u, v in combinations(group, 2):
                        if polys[u] != polys[v]:
                            first.append((j, count, u, v))
            if j == 6:
                require((6,) in buckets[696 if q == 3 else 15480], ("degree 6", q))
                require((1, 1, 1, 1, 2) in buckets[0 if q == 3 else 2400], q)
    require(first == [(7, 144, (1, 1, 1, 2, 2), (1, 2, 2, 2))], first)
    print("At q=3 the first positive collision of unequal polynomials has weight 7.")


def singles_and_pairs(max_q):
    checked = 0
    for q in range(3, max_q + 1, 2):
        if not prime_base(q):
            continue
        singles, doubles = [1], [1]
        for i in range(q):
            singles.append(singles[-1] * (q - i))
            doubles.append(doubles[-1] * (q * (q - 1) - 2 * i))
        matches = []
        for j in range(1, 2*q + 2):
            buckets = defaultdict(list)
            for r in range(j % 2, min(j, q) + 1, 2):
                k = (j - r) // 2
                count = singles[r] * doubles[k]
                if count > 0:
                    for prev in buckets[count]:
                        matches.append((j, prev, r))
                    buckets[count].append(r)
        require(matches == [(2, 0, 2), (2*q + 1, 1, 3)], (q, matches))
        checked += 1
    print(f"Singles and pairs, {checked} odd prime powers up to {max_q}")
    print("  Through 2q+1 the only positive equalities are the universal pair at")
    print("  weight 2 and the field-dependent pair at 2q+1 (one vs three singles).")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--max-weight", type=int, default=36)
    parser.add_argument("--max-q", type=int, default=101)
    parser.add_argument("--groups", action="store_true")
    args = parser.parse_args()
    if args.max_weight < 1 or args.max_q < 3:
        parser.error("use --max-weight >= 1 and --max-q >= 3")
    classify(args.max_weight, args.groups)
    small_weights()
    singles_and_pairs(args.max_q)
