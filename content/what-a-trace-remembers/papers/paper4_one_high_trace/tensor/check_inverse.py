"""Exact checks for inverse.md. Python 3.8+, standard library only."""
from itertools import combinations, product
from math import gcd, isqrt, prod


def factor(n):
    assert n > 0
    d, f = 2, {}
    while d*d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0)+1
            n //= d
        d += 1
    if n > 1:
        f[n] = 1
    return f


def v(n, p):
    if n == 0:
        return float("inf")
    a = 0
    while n % p == 0:
        a += 1
        n //= p
    return a


def divisors(n):
    P = factor(n)
    return sorted(prod(p**e for p, e in zip(P, exps))
                  for exps in product(*(range(a+1) for a in P.values())))


def parameters(q, t):
    """Frobenius A+B*w, where w^2-tr*w+norm=0 in the maximal order."""
    assert gcd(t, q) == 1 and t*t < 4*q
    delta = 4*q-t*t
    conductor = prod(p**(a//2) for p, a in factor(delta).items())
    squarefree = -delta//(conductor**2)
    tr = int(squarefree % 4 == 1)
    if tr:
        norm = (1-squarefree)//4
    else:
        assert conductor % 2 == 0
        conductor //= 2
        norm = -squarefree
    B = conductor
    A = (t-B*tr)//2
    assert 2*A+B*tr == t and A*A+A*B*tr+B*B*norm == q
    return A, B, tr, norm


def powers(A, B, tr, norm, limit):
    a, b = 1, 0
    for _ in range(limit):
        a, b = A*a-B*b*norm, A*b+B*a+B*b*tr
        yield (a, b)


def thresholds(A, B):
    caps, odd_lcm = {}, 1
    for l, b in factor(B).items():
        if l == 2:
            caps[l] = min(b, max(v(A-1, l), v(A+1, l)))
        else:
            m = next(k for k in range(1, l) if pow(A, k, l) == 1)
            caps[l] = min(b, v(A**m-1, l))
            odd_lcm *= m//gcd(odd_lcm, m)
    return caps, odd_lcm


def point_code(B, caps, f):
    return tuple(min(v(B//f, l), h) for l, h in caps.items())


def candidates(q, t, p, M):
    return [t+j*M for j in (-1, 1, -2, 2)
            if (t+j*M)**2 < 4*q and (t+j*M) % p]


def check_towers(q, t):
    A, B, tr, norm = parameters(q, t)
    if B == 1:
        return 0, 0
    caps, N = thresholds(A, B)
    if B % 4 == 0 and N % 2:
        N *= 2
    seq = list(powers(A, B, tr, norm, max(48, N)))
    a2, b2 = seq[1]
    two_needed = B % 4 == 2 and N % 2 == 0 and v(a2-1, 2) < v(b2, 2)
    by_code, by_samples, by_n = {}, {}, {}
    for f in divisors(B):
        code = point_code(B, caps, f)
        groups = tuple(gcd(a-1, b//f) for a, b in seq)
        samples = (groups[N-1], groups[0] if two_needed else 0)
        assert by_code.setdefault(code, groups) == groups
        assert by_samples.setdefault(samples, code) == code
        by_n[code] = groups[N-1]
    assert len(by_code) == prod(h+1 for h in caps.values())
    assert (len(set(by_n.values())) < len(by_code)) == two_needed
    hidden = {l: b for l, b in factor(B).items() if caps[l] < b}
    if hidden:
        p = next(iter(factor(q)))
        n = 2 if 2 not in hidden else 3
        a, b = seq[n-1]
        M = prod(l**(2*(exp+v(n, l))) for l, exp in hidden.items())
        assert candidates(q**n, 2*a+tr*b, p, M)
    return int(two_needed), int(bool(hidden))


def determinant(M):
    if len(M) == 1:
        return M[0][0]
    return sum((-1)**j*x*determinant([r[:j]+r[j+1:] for r in M[1:]])
               for j, x in enumerate(M[0]))


def smith_diagonal(F, G):
    # Matrix on X in row-major order, followed by gcds of all minors.
    D = [[F[i][k]*(j == l)-G[l][j]*(i == k)
          for k, l in product(range(2), repeat=2)]
         for i, j in product(range(2), repeat=2)]
    old, diagonal = 1, []
    for k in range(1, 5):
        g = 0
        for rows, cols in product(combinations(range(4), k), repeat=2):
            g = gcd(g, determinant([[D[i][j] for j in cols] for i in rows]))
        if not g:
            break
        assert g % old == 0
        diagonal.append(g//old)
        old = g
    return diagonal


def pair_test(q, t, a, b, f, u, modulus_root, tr=0, norm=1):
    # Unknown in Z+fwZ; reference in Z[(pi'-a)/modulus_root].
    k = modulus_root
    assert t == 2*a+b*tr and a*a+a*b*tr+b*b*norm == q
    assert b % f == 0 and (u-t) % (k*k) == 0
    assert (q-a*u+a*a) % (k*k) == 0
    F = [[a, -b*f*norm], [b//f, a+b*tr]]
    G = [[a, -(q-a*u+a*a)//k], [k, u-a]]
    assert determinant(F) == determinant(G) == q
    diagonal = smith_diagonal(F, G)
    for l in (2, 3, 5):
        d, e, r = v(b//f, l), v(k, l), v(t-u, l)
        s = min(d, e, r//2)
        assert [v(x, l) for x in diagonal] == [s, s, r-s, r-s]
    return diagonal[0]


def check_sharp():
    q, t = 3240169, 26
    assert factor(q) == {q: 1}
    A, B, tr, norm = parameters(q, t)
    assert (A, B, tr, norm) == (13, 1800, 0, 1)
    caps, _ = thresholds(A, B)
    assert caps == {2: 2, 3: 1, 5: 1}
    fs = [f for f in divisors(B) if point_code(B, caps, f) == point_code(B, caps, 1)]
    assert fs == divisors(30)
    seq = list(powers(A, B, tr, norm, 480))
    for a, b in seq:
        assert len({gcd(a-1, b//f) for f in fs}) == 1
    costs = [64, 81, 625]
    assert all(not candidates(q, t, q, x*y) for x, y in combinations(costs, 2))
    table = []
    for f in fs:
        first = []
        for M in costs:
            u = t-M
            assert u in candidates(q, t, q, M)
            first.append(pair_test(q, t, A, B, f, u, isqrt(M)))
        table.append(first)
    assert len(set(map(tuple, table))) == len(fs)
    a2, b2 = seq[1]
    assert abs(2*a2)+2*q == (2*B)**2
    assert not candidates(q*q, 2*a2, q, (2*B)**2)
    a3, b3 = seq[2]
    M3 = (3*B)**2
    u3 = 2*a3+M3
    assert u3 in candidates(q**3, 2*a3, q, M3)
    cubic = [pair_test(q**3, 2*a3, a3, b3, f, u3, 3*B) for f in fs]
    assert cubic == [3*B//f for f in fs]
    print("q =", q, "conductors", fs, "equal gcds through degree 480")
    print("First Smith factors for three base partners:", table)
    print("Cubic reference trace", u3, "first Smith factors", cubic)


def check_fixed():
    # Direct matrix test for extension observations including small odd primes and 2.
    A, B, tr, norm = parameters(3240169, 26)
    actual = list(powers(A, B, tr, norm, 480))
    count = 0
    for u in (-26, -38, -55, -599, 25, 27, 30, 10, 42, -7, 11):
        C, D, tau, k = parameters(3240169, u)
        ref = list(powers(C, D, tau, k, 480))
        for f in divisors(D):
            for l, low in ((2, 2), (3, 1), (5, 1)):
                b = v(B, l)
                for depth in range(low, b+1):
                    def observable(n):
                        x, y = actual[n-1]
                        z, w = ref[n-1]
                        a = min(v(y, l)-b+depth, v(w//f, l), v(x-z, l))
                        return a-v(n, l)
                    best = observable(480)
                    assert best == max(observable(n) for n in range(1, 481))
                    count += 1
    print("Fixed-partner local sequences checked:", count)


def check_extended():
    q, t = 2444161, 238
    assert factor(q) == {q: 1}
    A, B, tr, norm = parameters(q, t)
    assert (A, B, tr, norm) == (-781, 1800, 1, 1)
    caps, _ = thresholds(A, B)
    assert caps == {2: 2, 3: 1, 5: 1}
    seq = list(powers(A, B, tr, norm, 100))
    for a, b in seq:
        assert len({gcd(a-1, b//f) for f in divisors(30)}) == 1
    m = 64*81
    assert (m-abs(t))**2 > 4*q
    t2 = t*t-2*q
    assert 2*q+abs(t2) < 4*B*B
    a3, b3 = seq[2]
    t3 = 2*a3+b3
    u3 = t3+9*B*B
    assert u3 in candidates(q**3, t3, q, 9*B*B)
    for f in divisors(30):
        for M in (64, 81, 625):
            assert t-M in candidates(q, t, q, M)
            pair_test(q, t, A, B, f, t-M, isqrt(M), tr, norm)
        assert pair_test(q**3, t3, a3, b3, f, u3, 3*B, tr, norm) == 3*B//f
    print("q =", q, "largest degree-two displacement", 2*q+abs(t2),
          "required modulus", 4*B*B, "cubic trace", u3)


if __name__ == "__main__":
    count = need_two = hidden = 0
    for q in range(2, 1001):
        if len(factor(q)) != 1:
            continue
        bound = isqrt(4*q-1)
        for t in range(-bound, bound+1):
            if gcd(t, q) == 1:
                x, y = check_towers(q, t)
                count += 1
                need_two += x
                hidden += y
    print("Ordinary classes through q=1000:", count,
          "two degrees required:", need_two, "hidden coordinates:", hidden)
    assert check_towers(31, 4)[0]
    assert check_towers(73, 6)[1] and not candidates(73, 6, 73, 64)
    check_sharp()
    check_fixed()
    check_extended()
