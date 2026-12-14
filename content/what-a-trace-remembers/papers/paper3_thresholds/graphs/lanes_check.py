"""Small complete check of the cyclic two-lanes-per-level construction."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from math import isqrt, log, sqrt


def primes_to(x):
    return [n for n in range(2, x + 1)
            if all(n % a for a in range(2, isqrt(n) + 1))]


X, Y = 100, 50
shell = [p for p in primes_to(X) if p > Y]
k = len(shell)
d = (k + isqrt(Y) - 1) // isqrt(Y)
assert (k, d) == (10, 2)
N, C = 2 * d + 1, 2 * d
A = list(range(d))
B = list(range(d, 2 * d))
pr = [None] * k
off = 0
for j in range(d):
    for n in range(j, k, d):
        pr[n] = shell[off]
        off += 1
D, E, H = F(3, 2), F(10001, 10000), F(X + 1)
base = [pr[j] / D for j in range(d)]
gap = [pr[n] / base[n % d] for n in range(k)]
assert min(base)**2 > X and min(base) > E**k
assert min(gap) == D and min(base) * D**(d + 1) > X
r = [p**(-0.5) for p in pr]
sa = [sqrt(r[n] / (1 - sum(r[i] for i in range(n % d, n, d))))
      for n in range(k)]
sg = [0.0] + [sqrt(r[n] / (1 - sum(r[n + d::d]))) for n in range(k)]
assert 0.0 < min(sa + sg[1:]) <= max(sa + sg[1:]) < 1.0


def scatter(n):
    # Rows are incoming channels. The rotations act on outgoing columns.
    mat = [[float(i == j) for j in range(N)] for i in range(N)]
    for b, s in [(B[n % d], sg[n]), (A[n % d], sa[n] if n < k else 0.0)]:
        c = sqrt(1 - s**2)
        for row in mat:
            x, y = row[b], row[C]
            row[b], row[C] = x*c - y*s, x*s + y*c
    return mat


M = [scatter(n) for n in range(k + 1)]
defect = max(abs(sum(x*y for x, y in zip(mat[i], mat[j])) - (i == j))
             for mat in M for i in range(N) for j in range(N))
assert defect < 1e-14
walks = Counter()
outputs = defaultdict(float)
for j in range(d):
    # No pruning. Retain every one-round path including paths too long.
    paths = [(A[j], F(1), 0, 1.0)]
    for n in range(k + 1):
        new = []
        for start, delay, count, amp in paths:
            for end, z in enumerate(M[n][start]):
                if not z:
                    continue
                price = (E * gap[n] if end == C else E) if n < k else F(1)
                new.append((end, delay * price, count + int(n < k and end == C),
                            amp * z))
        paths = new
    for end, delay, count, amp in paths:
        price = delay * base[j] / E**k
        if price <= X:
            walks['open', count] += 1
        if end == B[(j + 1) % d]:
            assert count % d == 1 % d
            walks['closed', count] += 1
            if price <= X:
                walks['kept', count] += 1
                outputs[price] += amp
assert set(outputs) == set(shell)
assert walks['open', 2] > 0 and walks['closed', 3] > 0
assert sum(v for (kind, _), v in walks.items() if kind == 'kept') == k
err = max(abs(outputs[p] + p**(-0.5)) for p in shell)
assert err < 1e-14
cost = (sum(map(log, base)) + (d+1)*log(H) + (d+1)*k*log(E)
        + sum(map(log, gap)))
print('primes in slot order', pr)
print('level capacities', [sum(r[j::d]) for j in range(d)])
print('path counts', dict(sorted(walks.items())))
print('max unitarity defect', defect, 'max coefficient error', err)
print('length', cost, 'sum log p for shell', sum(map(log, shell)))
