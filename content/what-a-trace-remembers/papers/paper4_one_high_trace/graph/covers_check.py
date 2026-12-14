"""Check the two tame S_6 examples by exact permutation arithmetic and CRT."""
from itertools import permutations
from collections import Counter
from math import prod


def mul(g, h):
    return tuple(g[i] for i in h)


def inv(g):
    return tuple(g.index(i) for i in range(len(g)))


G = list(permutations(range(6)))
one, a = G[0], (1, 0, 3, 2, 4, 5)
I = {one, a}
f = (2, 3, 0, 1, 4, 5)
h = (1, 0, 2, 3, 5, 4)
S = [x for x in G if x < mul(x, a)]
assert len(S) == 360


def twisted(F):
    # For each coset xI, solve g x F I = x I for g in G.
    return Counter(mul(mul(mul(x, t), inv(F)), inv(x)) for x in S for t in I)


def mark(F):
    return sum(mul(mul(inv(x), a), x) in I and
               mul(mul(mul(inv(x), f), x), F) in I for x in S)


assert twisted(f) == twisted(h) and (mark(f), mark(h)) == (8, 0)
print('odd powers', Counter(twisted(f).values()))
print('even powers', Counter(twisted(one).values()))
print('joint counts', mark(f), mark(h))


def polynomial(*factors):
    p = [1]
    for factor in factors:
        r = [0]*(len(p)+len(factor)-1)
        for i, x in enumerate(p):
            for j, y in enumerate(factor):
                r[i+j] += x*y
        p = r
    return p


p0 = polynomial([-1,0,-4,0,1], [0,1], [-1,1])
p1 = polynomial([-10,0,1], [-4,-2,1], [-2,0,1])
spec = [[-3,0,0,0,0,0,1], [0,-2,0,0,0,0,1],
        polynomial([-2,0,1],[0,1],[-1,1],[-2,1],[-3,1])]
mod = [125,7,11,13]
M = prod(mod)
for p in [p0, p1]:
    values = [p] + spec
    poly = []
    for row in zip(*values):
        s = sum(v*(M//m)*pow(M//m,-1,m) for v,m in zip(row,mod))
        poly.append((s+M//2)%M-M//2)
    assert all((poly[i]-v[i]) % m == 0 for v,m in zip(values,mod) for i in range(7))
    print('coefficients low to high', poly)
    # Least h for which x^(17^h)=x in the reduction. This also proves squarefreeness.
    x=[0,1,0,0,0,0]
    def mulmod(a,b):
        c=polynomial(a,b)
        for k in range(len(c)-1,5,-1):
            for j,v in enumerate(poly):c[k-6+j]-=v*c[k]
        return [t%17 for t in c[:6]]
    y=x
    for h in range(1,7):
        u=y
        for _ in range(4):u=mulmod(u,u)
        y=mulmod(u,y)
        if y==x:break
    assert y==x and h==(6 if p==p0 else 4)
    print('Order of Frobenius at 17',h)
    if p==p1:
        assert all((a-b)%17==0 for a,b in zip(poly,polynomial([-11,1],[-15,1],[14,11,11,8,1])))
