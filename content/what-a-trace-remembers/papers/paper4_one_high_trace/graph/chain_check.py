"""Independent exact-delay path check on two shells and shared interior lines."""

from fractions import Fraction as F
from math import e, isqrt, log, prod, sqrt


X, W, B = 3000, F(5, 4), 2
Y = [X / W**(h + 1) for h in range(2)]
R = [int(2 / e * sqrt(y)) for y in Y]
P = [n for n in range(2, X + 1) if all(n % a for a in range(2, isqrt(n) + 1))]
targets = [[p for p in P if y < p <= y * W][:B*r] for y, r in zip(Y, R)]
assert R == [36, 32] and all(len(p) == B*r for p, r in zip(targets, R))
g = [W**2 * F(1001, 1000), W * F(1001, 1000)]
E, G = F(10**7+1, 10**7), F(X+1)
N, C = 2*(B+1)+1, 2*(B+1)
sines, prefix, base = {}, {}, {}
for h, r in enumerate(R):
    z = 2 / (r+1)
    u = h*(B+1)
    sines[u] = [sqrt(z)] * r
    prefix[u+B] = [F(1)] * r
    for i in reversed(range(B)):
        p = targets[h][i*r:(i+1)*r]
        prefix[u+i] = [x * F(v, p[0]) for x, v in zip(prefix[u+i+1], p)]
        base[u+i] = p[0] / prefix[u+i+1][-1]
    for i in range(B):
        p = targets[h][i*r:(i+1)*r]
        a, carry = [], 1.0
        for x in sines[u+i]:
            a.append(x * carry)
            carry *= sqrt(1 - x*x)
        b = [1 / (v * sqrt(t)) for v, t in zip(a, p)]
        back, carry = [], 1.0
        for v in reversed(b):
            back.append(v / carry)
            assert 0 < back[-1] < 1
            carry *= sqrt(1 - back[-1]**2)
        sines[u+i+1] = back[::-1]

# Each item is a vertex and a list of per-channel excess costs on its outgoing
# step. Baselines are factored out for the one-return path enumeration.
steps = []
def step(line=None, sine=0.0, extra=F(1), guard=F(1)):
    prices = [F(1)] * N
    if line is not None:
        prices[line] = extra
    prices[C] = guard
    steps.append((line, sine, prices))


for t in range(R[0]):
    step(guard=g[0])
    for h, r in enumerate(R):
        if t >= r:
            continue
        for i in range(B+1):
            j = h*(B+1)+i
            extra = prefix[j][t+1] / prefix[j][t] if t+1 < r else F(1)
            nxt = g[1] if i == B and h == 0 and t < R[1] else F(1)
            step(j, sines[j][t], extra, nxt)
k = len(steps)
assert min(base.values())**2 > X and min(base.values()) > E**k
assert all(v >= 1 for _, _, prices in steps for v in prices)
cost = sum(log(v / E**k) for v in base.values()) + 3 * log(G)
cost += N*k*log(E) + sum(log(prod(prices)) for _, _, prices in steps)
print('visits', R, 'slots', k, 'channels per slot', N)
print('total length', cost, 'sum log p', sum(log(p) for row in targets for p in row))
print('local orthogonality defect', max(abs(x*x + sqrt(1-x*x)**2 - 1)
                                        for row in sines.values() for x in row))
found = {}
for start, y in base.items():
    # Also count all nonzero paths ignoring costs by integer dynamic programming.
    counts = [int(j == start) for j in range(N)]
    # Exact backward minimum remaining cost, with X+1 for unreachable.
    future = [[F(1) if j == start+1 else F(X+1) for j in range(N)]]
    for j, s, prices in reversed(steps):
        values = [a*b for a,b in zip(future[-1], prices)]
        if j is not None:
            values[C] = values[j] = min(values[C], values[j])
        future.append(values)
    future.reverse()
    paths = [(start, y, 1.0)]
    for hstep, (j, s, prices) in enumerate(steps):
        c = sqrt(1 - s*s)
        if j is not None:
            counts[j] = counts[C] = counts[j] + counts[C]
        out = []
        for lane, amount, amp in paths:
            if lane == j:
                choices = [(lane, c), (C, s)]
            elif lane == C and j is not None:
                choices = [(j, -s), (C, c)]
            else:
                choices = [(lane, 1.0)]
            for nxt, factor in choices:
                value = amount * prices[nxt]
                if value * future[hstep+1][nxt] <= X:
                    out.append((nxt, value, amp * factor))
        paths = out
    kept = [(price, amp) for lane, price, amp in paths if lane == start+1]
    print('edge', start, 'all closed paths', counts[start+1], 'kept', len(kept))
    for price, amp in kept:
        assert price not in found
        found[price] = amp
assert set(found) == set(targets[0] + targets[1])
err = max(abs(amp + 1/sqrt(price)) for price, amp in found.items())
assert err < 1e-14
print('matched delays', len(found), 'max coefficient error', err)
