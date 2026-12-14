"""Finite checks for the Haar angular calculation. Python 3.10+, stdlib only.

Run python -B check.py. Deterministic. No files, downloads or random matrices.
These checks exercise identities in the proof. They do not test a probability
limit or certify its convergence rate. Fourier and width tests use binary64.
Matching costs use integer quarter-ticks. Angle knots use half-ticks.
"""
from cmath import exp
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import ceil, fsum, gcd, log, pi, sqrt
from random import Random


def check_filters():
    """A(z) = L^-1 sum (-z)^j. Test (1+z) B(z) = 2(1-A(z))."""
    checks = 0
    error = 0.0
    for L in range(2, 66, 2):
        a = [Fraction((-1)**j, L) for j in range(L)]
        b = [Fraction(2*(-1)**j*(L-1-j), L) for j in range(L-1)]
        assert sum(a) == 0 and sum((-1)**j*c for j,c in enumerate(a)) == 1
        assert [x+y for x,y in zip([0]+b,b+[0])] == [
            2*(int(j==0)-c) for j,c in enumerate(a)]
        for q in range(1,L+1):
            # Parseval for the coefficient weights grouped in residue classes.
            S = sum(sum(a[j::q])**2 for j in range(q))
            assert S <= Fraction(1,L) + (Fraction(1,q) if q%2==0 else 0)
            modes = [sum(exp(-2j*pi*k*r/q)*(-1)**r for r in range(L))/L
                     for k in range(q)]
            err = abs(fsum(abs(t)**2 for t in modes)/q-float(S))
            if L%q==0 and q%2==0:
                err = max(err, max(abs(t-int(k==q//2)) for k,t in enumerate(modes)))
            error = max(error,err)
            checks += 1
    assert error < 1e-12
    print(f"32 exact polynomial inverses. {checks} residue tests, max error {error:.3g}.")


def check_averages():
    """Compare the translated primitive to the moving average of a mode.

    With k = q/2 mod q, exp(-2*pi*i*k*p/q) = -1. For d != 0 use the
    original expression, without replacing the numerator by a sinc.
    At d = 0 the continuous extension equals one. Simpson quadrature on
    [0,1] has truncation error at most |2*pi*k*d|^4/(180*steps^4).
    """
    calls = 0
    steps = 1024
    largest = 0.
    for q in range(2,17,2):
        for p in range(1,q,2):
            if gcd(p,q)!=1:
                continue
            for j in (-3,-1,0,2):
                k = q//2+j*q
                for d in (-1/128,-1/512,1/512,1/128):
                    z = exp(-2j*pi*k*(p/q+d))
                    lhs = ((1+z)/2)*(2/d)/(2j*pi*k)
                    u = -2j*pi*k*d
                    rhs = sum((1 if i in (0,steps) else 4 if i%2 else 2)
                              *exp(u*i/steps) for i in range(steps+1))/(3*steps)
                    err = abs(lhs-rhs)
                    assert err < abs(u)**4/(180*steps**4)+2e-12
                    largest = max(largest,err)
                    calls += 1
    print(f"{calls} moving averages, max discrepancy {largest:.3g}.")


def phi(n):
    """Euler's totient by factoring n, separate from rational enumeration."""
    ans = n
    for k in range(2,n+1):
        if n%k==0:
            ans -= ans//k
            while n%k==0:
                n //= k
    return ans


def width(n,m,x):
    """Compare merged peak intervals to the predicted width for disjoint peaks."""
    s = sqrt(m)*log(n/m)/n
    # A peak contributes at positive threshold x only for q < 1/(pi*x)^2.
    parts = []
    formula = []
    for q in range(2,ceil(1/(pi*x)**2)+1,2):
        above = max(1/(pi*sqrt(q))-x,0)
        formula.append(4*phi(q)*above)
        if above==0:
            continue
        for p in range(1,q,2):
            if gcd(p,q)!=1:
                continue
            center = p/q
            radius = 2*s*above
            for k in (-1,0,1):
                lo,hi = max(0.,center+k-radius),min(1.,center+k+radius)
                if hi>lo:
                    parts.append((lo,hi))
    covered = []
    for lo,hi in sorted(parts):
        if covered and lo<=covered[-1][1]:
            covered[-1][1] = max(hi,covered[-1][1])
        else:
            covered.append([lo,hi])
    return fsum(hi-lo for lo,hi in covered)/s,fsum(formula)


def check_widths():
    tests = 0
    maxerr = 0.
    for n,m in [(2**16,1),(2**18,5),(2**20,64)]:
        for x in (.04,.06,.08,.10,.125,.15,.20,.23):
            observed,predicted = width(n,m,x)
            maxerr = max(maxerr,abs(observed-predicted))
            tests += 1
    assert maxerr < 1e-8
    # At small N a sum of individual lengths can overcount.
    observed,predicted = width(8,1,.04)
    assert observed < .95*predicted
    print(f"{tests} separated widths, max absolute scaled error {maxerr:.3g}.")
    print(f"Overlap control N=8,m=1,x=.04: union/s {observed:.6f}, sum/s {predicted:.6f}.")


@lru_cache(None)
def pairs(ids):
    if not ids:
        return ((),)
    a,*others = ids
    return tuple(((a,b),)+rest for b in others
                 for rest in pairs(tuple(i for i in others if i!=b)))


@lru_cache(None)
def pair_cost(period, separation, t):
    # Samples use full ticks and the prescribed rotation uses half-ticks.
    # In either orientation a minimizer lies halfway between the first
    # sample and the translated second sample, so quarter-ticks suffice.
    def dist(a,b):
        return abs((a-b+2*period)%(4*period)-2*period)
    return min(max(dist(0,c),dist(4*separation,c+sign*2*t))
               for c in range(4*period) for sign in (-1,1))


def check_one(x,period):
    n = len(x)
    b = n//2
    costs = []
    for t in range(period+1):
        costs.append(min(max(pair_cost(period,x[j]-x[i],t) for i,j in match)
                         for match in pairs(tuple(range(n)))))
    # All costs are measured in units 1/(4*period).
    gaps = [v-u for u,v in zip(x,x[1:]+[period+x[0]])]
    assert costs[0]==2*min(max(gaps[::2]),max(gaps[1::2]))
    assert costs[-1]==2*max(abs(x[i+b]-x[i]-period//2) for i in range(b))
    assert all(abs(a-b)<=1 for a,b in zip(costs,costs[1:]))
    # For each pairing its cost is the max of |theta-gap|/2. Gaps are
    # integer ticks, so all affine branch crossings are at half-ticks.
    # Both the minimum over pairings and the bound below are linear on
    # each intervening interval. Checking the knots suffices throughout.
    H = costs[-1]  # 4*period*D(1/2), always even
    assert H%2==0 and 0<=H<=period
    for u in range(H+1):  # u = 2*period*delta
        value = costs[period-u]
        assert H-u <= value <= max(u,H-u)
        if 2*u<=H:  # 0 <= delta <= D(1/2)
            assert value==H-u
        elif u<H:   # D(1/2) < delta < 2*D(1/2)
            assert value<H
    return H


def check_matchings():
    heights = []
    for n in (2,4,6,8):
        for x in combinations_with_replacement(range(6),n):
            heights.append(check_one(list(x),6))
    rng = Random(20261214)
    for _ in range(80):
        heights.append(check_one(sorted(rng.randrange(30) for _ in range(8)),30))
    print(f"{len(heights)} spectra: exact zero and half turns, intermediate Lipschitz tests passed.")
    print("Half-turn flank: %d equality knots, %d strict interior knots, %d zero-height cases." %
          (sum(h//2+1 for h in heights),sum(max(0,h//2-1) for h in heights),
           heights.count(0)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    check_filters()
    check_averages()
    check_widths()
    check_matchings()
