"""Finite checks for relative.md. Python 3.8+, standard library only."""
from math import exp, fsum, isqrt, log, pi, sqrt
from cmath import exp as cexp
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction


def primes_through(x):
    good = bytearray([1]) * (x+1)
    for d in range(2, isqrt(x)+1):
        if good[d]:
            good[d*d::d] = bytes((x-d*d)//d+1)
    return [j for j in range(2, x+1) if good[j]]


def exponents(p,x):
    a, k, h = p, 0, 0
    while a <= x:
        h += 1
        if x % a == 0:
            k += 1
        a *= p
    return h,k


def unitary(entries):
    """Householder basis for the rotation orthogonal to the fixed vector."""
    h = len(entries)
    a = list(map(abs,entries))
    c = -(1+fsum(a))/(h-1)
    assert -1<=c<=-max(a) and h in (3,5)
    s = sqrt(1-c*c)
    w = [sqrt((-ai-c)/(1-c))+(i==0) for i,ai in enumerate(a)]
    norm = fsum(x*x for x in w)
    Q = [[(i==j)-2*w[i]*w[j]/norm for j in range(h)] for i in range(h)]
    U = []
    for i in range(h):
        row = []
        for j in range(h):
            z = Q[i][0]*Q[j][0]
            for t in range(1,h,2):
                x,y = Q[i][t:t+2]
                v,w1 = Q[j][t:t+2]
                z += c*(x*v+y*w1)+s*(y*v-x*w1)
            row.append(-z*(entries[i]/a[i] if a[i] else 1))
        U.append(row)
    err = max(abs(sum(z*w.conjugate() for z,w in zip(row,col))-(i==j))
              for i,row in enumerate(U) for j,col in enumerate(U))
    assert err < 1e-12
    assert max(abs(U[i][i]-v) for i,v in enumerate(entries)) < 1e-12
    return U,err


def blocks(side,x):
    low = [v for v in side if v[0]**2<=x]
    high = sorted([v for v in side if v[0]**2>x],key=lambda a:a[0])
    assert len(high)-2*len(low)>=8
    for item in low:
        yield [item,high.pop(),high.pop()]
    while high:
        h = 5 if len(high)%3 else 3
        yield [high.pop() for i in range(h)]


def exact(primes,x):
    pos,neg = [],[]
    exceptional = 1
    for p in primes:
        R,k = exponents(p,x)
        if k == R:
            assert exceptional == 1
            exceptional = p
            for a in range(1,R+1):
                pos.append((p,cexp(2j*pi*a/(R+1))/sqrt(p)))
        else:
            pos.append((p**(k+1),0))
            neg.append((p,1/sqrt(p)))
    return pos,neg,exceptional


def approximate(primes,x):
    """Finite examples use greedy balancing followed by best pair swaps."""
    count = sum(p*p<=x for p in primes)
    neg = set(primes[:count]+primes[-2*count:])
    assert min(primes[-2*count:])>x/2
    rest = primes[count:-2*count]
    pos = set()
    diff = -fsum(log(p) for p in neg)-log(x)
    for p in reversed(rest):
        if diff<0:
            pos.add(p)
            diff+=log(p)
        else:
            neg.add(p)
            diff-=log(p)
    # Only alter primes in the freely assignable region.
    for _ in range(5):
        diff = fsum(log(p) if p in pos else -log(p) for p in primes)-log(x)
        best = abs(diff)
        pair = None
        options = [p for p in rest if p in neg]
        for p in sorted(pos):
            a = bisect_left(options,p*exp(-diff/2))
            for t in options[max(0,a-1):a+1]:
                d = abs(diff+2*log(t/p))
                if d<best:
                    best,pair=d,(p,t)
        if not pair:
            break
        pos.symmetric_difference_update(pair)
        neg.symmetric_difference_update(pair)
    assert pos.isdisjoint(neg) and pos.union(neg)==set(primes)
    return [(p,-1/sqrt(p)) for p in pos],[(p,1/sqrt(p)) for p in neg]


def verify(primes,x,pos,neg,exceptional=None):
    coeff = defaultdict(complex)
    lengths = []
    maxerr = 0.
    ratio = Fraction(1)
    for sign,side in ((1,pos),(-1,neg)):
        lengths.append(fsum(log(p) for p,y in side))
        for block in blocks(side,x):
            U,err = unitary([y for p,y in block])
            maxerr = max(maxerr,err)
            # This check rules out all mixed-channel walks at once.
            b = sorted(p for p,y in block)
            assert b[0]*b[1]>x
            for i,(p,y) in enumerate(block):
                assert p<=x
                if exceptional is not None:
                    ratio *= p if sign>0 else Fraction(1,p)
                a,k = p,1
                while a<=x:
                    coeff[a] += sign*U[i][i]**k/k
                    a,k=a*p,k+1
    for p in primes:
        a,k=p,1
        while a<=x:
            coeff[a] += 1/(k*sqrt(a))
            a,k=a*p,k+1
    err = max(map(abs,coeff.values()))
    assert err<1e-12
    theta = fsum(log(p) for p in primes)
    P,N = lengths
    if exceptional is not None:
        assert ratio==x
        assert abs(N-theta+log(exceptional))<1e-9
        assert abs(P-N-log(x))<1e-9
    else:
        assert abs(P+N-theta)<1e-9
        assert len(pos)+len(neg)==len(primes)
    print(' exact ' if exceptional is not None else ' approx',
          'P_X',exceptional,'channels',len(pos)+len(neg),
          'gross',f'{P+N:.9f}','net error',f'{P-N-log(x):.5g}',
          'unit err',f'{maxerr:.3g}','coefficient err',f'{err:.3g}')


def witness(primes,x):
    L = log(x)
    def corr(t):
        return (2*exp(-t/2)*(1-exp(t-L))+
                (L-t)*(exp((t-L)/2)+exp(-(t+L)/2)))
    def terms():
        for p in primes:
            a = p
            while a<x:
                yield log(p)*corr(log(a))/sqrt(a)
                a*=p
    R=2*fsum(terms())
    mass=(R-L*corr(0))/16
    assert mass>0
    print(' witness length lower bound',f'{R/corr(0):.9f}',
          'weighted negative mass >=',f'{mass:.9f}')


if __name__ == '__main__':
    for x in (1024,10000,10007,65536):
        print('X',x)
        primes=primes_through(x)
        verify(primes,x,*exact(primes,x))
        verify(primes,x,*approximate(primes,x))
        witness(primes,x)
