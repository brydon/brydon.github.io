"""Exact finite checks for the three-prime autocorrelation argument.
Python 3.10 or later, no dependencies. Run python -B foldcheck.py.
"""
from collections import Counter
from itertools import combinations, product
from math import isqrt

def prime(r):
    return r >= 2 and not any(r % i == 0 for i in range(2, isqrt(r)+1))

def lags(terms):
    a = Counter()
    for (i,u),(j,v) in combinations(terms,2):
        a[abs(j-i)] += u*v
    return {j:v for j,v in a.items() if v}

def turned(terms):
    n = max(i for i,v in terms)
    return tuple(sorted((n-i, -v) for i,v in terms))

def verify(p,q,r):
    n = p*q*r-1
    f = tuple(sorted([(0,1),(p-1,-1),(q-1,-1),(r-1,-1),
                      (p*q-1,1),(p*r-1,1),(q*r-1,1),(n,-1)]))
    target = lags(f)
    hidden = 28-sum(map(abs,target.values()))
    if hidden > 10:
        raise ArithmeticError((p,q,r,hidden))
    found = set()
    def visit(terms,start,free):
        # terms contains both endpoints and any chosen outer layers.
        if len(terms) > 8 or abs(sum(v for i,v in terms)) > 8-len(terms):
            return
        done = lags(terms)
        if len(terms) == 8:
            if done == target:
                found.add(tuple(sorted(terms)))
            return
        # A new layer t changes the next lag n-t by P[n-t]-P[t].
        # No deeper layer can affect that lag. Jump to the first
        # discrepancy, unless we insert two equal, nonzero entries.
        t = min((n-j for j in target.keys() | done.keys()
                 if j*2 > n and done.get(j,0) != target.get(j,0)),default=(n+1)//2)
        if t < start:
            return
        if 2*t < n:
            delta = target.get(n-t,0) - done.get(n-t,0)
            for left in (-1,0,1):
                right = left + delta
                if abs(right) <= 1:
                    extra = ([(t,left)] if left else []) + ([(n-t,right)] if right else [])
                    visit(terms+extra,t+1,free)
        elif 2*t == n and len(terms) == 7:
            for sign in (-1,1):
                visit(terms+[(t,sign)],t+1,free)
        # Each equal pair hides four distinct edges to the endpoints.
        if free and len(terms) <= 6:
            for s in range(start,t):
                for sign in (-1,1):
                    visit(terms+[(s,sign),(n-s,sign)],s+1,free-1)
    visit([(0,1),(n,-1)],1,hidden//4)
    if found != {f,turned(f)}:
        raise ArithmeticError((p,q,r,found))
    return n

def cases():
    triples={(3,5,r) for r in (7,13,17,29)}
    triples.update((2,3,r) for r in range(5,49) if prime(r))
    for q in range(5,49):
        if not prime(q):continue
        for r in (4*q-1, (3*q-1)//2, 2*q-1, q+2, 3*q-2):
            if prime(r): triples.add((2,q,r))
    return sorted(triples)

def quintic():
    # Specialize (A_6(Y)-A_6(X))/(Y-X) at X=2 and reduce modulo 5.
    f=[2,3,2,4,2,1]
    for k in (1,2):
        for lower in product(range(5), repeat=k):
            g=list(lower)+[1]
            rem=f.copy()
            for j in range(5,k-1,-1):
                u=rem[j]
                for i,v in enumerate(g):
                    rem[j-k+i]=(rem[j-k+i]-u*v)%5
            if not any(rem):
                raise ArithmeticError(g)

if __name__ == '__main__':
    quintic()
    tests=cases()
    degrees=[verify(*triple) for triple in tests]
    print(len(tests),'triples, largest normalized degree',max(degrees))
    print('Exactly the two expected solutions in every case.')
    print('All 30 possible linear and quadratic divisors excluded modulo 5.')
