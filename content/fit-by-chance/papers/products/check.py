"""Reproduce the finite calculations in 'When random spectra look like products'.

Python 3.10+ with the standard library. Run python check.py (without -O).
The proofs for unbounded dimensions and for the limit are in the manuscript.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial as fact


def sign(p):
    return (-1) ** sum(x > y for x, y in combinations(p, 2))


def exact(a, b, power=1):
    """Signed Weyl expansion. The lifted powered density keeps frequencies
    divisible at every site. Zero row and column margins enforce the product."""
    acc = Counter()
    n = a * b
    for p in permutations(range(n)):
        rows = tuple(sum(p[i:i+b]) for i in range(b, n, b))
        cols = tuple(sum(p[j::b]) for j in range(1, b))
        residues = tuple(x % power for x in p) if power > 1 else ()
        acc[rows, cols, residues] += sign(p)
    return F(sum(x*x for x in acc.values()), fact(n))


def high2(b, n):
    assert n >= b
    k = max(2*b-n, 0)
    return sum(F(comb(k, j)*comb(b, j)*comb(j, j//2),
                 comb(2*b, j)*comb(2*b-j, j)) for j in range(0, k+1, 2))


def kernel(a, b):
    """Averaged evaluation kernel, exact via sums of roots of unity."""
    assert (a, b) in {(3, 4), (4, 4)}
    L = b*b
    total = comb(a, 2)*L
    hist = Counter()
    for prefix in product(range((a-1)*L+1), repeat=a-1):
        R = prefix+(total-sum(prefix),)
        sr = sorted(R)
        if all(sum(sr[:i]) >= comb(i, 2)*L for i in range(1, a)):
            hist[tuple(x % a for x in R)] += 1
    # The frequency set is centrally symmetric, so only cosines are needed.
    cosines = {3: (1, F(-1, 2), F(-1, 2)), 4: (1, 0, -1, 0)}[a]
    values = Counter()
    for p in permutations(range(a)):
        v = sum(c*cosines[sum(x*(p[i]-i) for i, x in enumerate(R)) % a]
                for R, c in hist.items())
        values[v] += 1
    return F(sum(v*k for v, k in values.items()), fact(a)), values


def det(A):
    if not A:
        return 1
    return sum((-1)**j*v*det([row[:j]+row[j+1:] for row in A[1:]])
               for j, v in enumerate(A[0]) if v)


def minors(a, b):
    # The rows of Q encode the rectangular differences against row and column 0.
    Q = []
    for i, j in product(range(1, a), range(1, b)):
        v = [0]*(a*b)
        v[0] = v[i*b+j] = 1
        v[j] = v[i*b] = -1
        Q.append(v)
    counts = Counter(abs(det([[v[j] for j in J] for v in Q]))
                     for J in combinations(range(a*b), len(Q)))
    assert set(counts) <= {0, 1} and counts[1] == a**(b-1)*b**(a-1)
    assignments = fact(a*b)//(fact(a)*fact(b)*(1+(a == b)))
    return assignments * counts[1] * 2**len(Q)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for a, b in [(2, 2), (2, 3), (2, 4), (3, 3)]:
        c = exact(a, b)
        v = minors(a, b)
        print(f"{a} x {b}: iid {v}, Haar {v*c}, ratio {c}")
        assert c > 1
        if (a, b) == (3, 3):
            assert c == F(5143, 1680)
        if a == 2:
            assert c == {2: F(5, 3), 3: F(11, 5), 4: F(2729, 840)}[b]
    for a, b in [(3, 4), (4, 4)]:
        K, counts = kernel(a, b)
        print(f"{a} x {b}: K = {K}, multiplicities {dict(counts)}")
        assert K == {(3, 4): F(815, 2), (4, 4): F(34915, 3)}[a, b]
        assert K < F(a**a, fact(a))**b
    for a in range(2, 6):
        assert F(a**a, fact(a))**5*fact(a-1) > ((a-1)*25+a)**(a-1)
    assert F(5**5, fact(5))**5*fact(4) > (5**3)**4
    for b in (2, 3, 4):
        seq = [exact(2, b, n) for n in range(1, 2*b+1)]
        print(f"2 x {b}, powers 1 through {2*b}:", *seq)
        assert seq[b-1:] == [high2(b, n) for n in range(b, 2*b+1)]
        if b == 4:
            assert seq[2:4] == [1 + F(9, 35) - F(2, 210), F(44, 35)]
    # Check the odd-cycle repair rule on every near-balanced small example.
    for q in (3, 5, 7):
        for v in product(range(6, 9), repeat=q):
            if sum(v) % 2:
                continue
            edges = [sum((-1)**s * v[(i-s) % q] for s in range(q))//2
                     for i in range(q)]
            assert min(edges) >= 0
            assert all(edges[i-1]+edges[i] == v[i] for i in range(q))
    from math import pi, log, sqrt
    lower = 3 - 2*log(pi) - log(1+1/sqrt(2))
    assert 0.1757 < lower < 0.1758
    print("One-spacing log ratio lower bound", lower)
    print("All finite checks passed.")
