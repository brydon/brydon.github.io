"""Run with Python 3.10+ and assertions enabled. No packages or network needed.
These finite exercises complement the proofs for arbitrary phases in main.pdf.
"""
from itertools import combinations, combinations_with_replacement
from math import gcd, lcm
from fractions import Fraction
from collections import Counter

def primes(n):
    p = 2
    while p*p <= n:
        if n % p == 0:
            yield p
            while not n % p:
                n //= p
        p += 1
    if n > 1:
        yield n

def tau(schedule):
    if 1 in schedule:
        return float("inf")
    factors = set().union(*(set(primes(n)) for n in schedule))
    for k in range(len(factors)+1):
        for group in combinations(factors,k):
            if all(any(n % p == 0 for p in group) for n in schedule):
                return k
    raise AssertionError(schedule)

def split_known(schedule):
    return any(n%2 for n in schedule) and tau([n//gcd(2,n) for n in schedule]) > 2

def reports(A,L,S):
    return tuple(tuple(sorted(n*x % L for x in A)) for n in S)

def discrepancy(A,L):
    # Integer score is 4L times the maximum matched distance in turns.
    t = sum(A)
    return min(min(y,L-y) for j in range(1,4)
               for y in [(2*(A[0]+A[j])-t) % L])

def audit(S,d):
    # The proofs predict that a failure always has witnesses on this grid.
    L = lcm(*S)
    decoded, seen_zero = {}, {}
    unique = know = decide = True
    num = 0
    for A in combinations_with_replacement(range(L),d):
        code = reports(A,L,S)
        score = discrepancy(A,L) if d == 4 else 0
        if code in decoded:
            unique = False
            if score != decoded[code]:
                know = False
            if (score == 0) != seen_zero[code]:
                decide = False
        else:
            decoded[code] = score
            seen_zero[code] = score == 0
        num += 1
    assert unique == (tau(S) > d.bit_length()), (S,d,unique)
    if d == 4:
        assert know == decide == split_known(S), (S,know,decide)
    return num

def example():
    A = (0,32,15,47)
    B = (20,12,15,47)
    assert discrepancy(A,60) == 0
    assert Fraction(discrepancy(B,60),240) == Fraction(1,12)
    for n in range(1,61):
        assert (reports(A,60,[n]) == reports(B,60,[n])) == (n%3==0 or n%5==0)
    # (20,47) vs (12,15) has signed discrepancy -20. Move each by five.
    assert discrepancy((25,7,10,52),60) == 0
    print("A and B at 3 and 5:",reports(A,60,[3,5]),"hidden angle: 30 degrees")

if __name__ == '__main__':
    example()
    tested = Counter()
    for S in [(1,), (2,), (3,), (2,3), (3,5), (2,4,8), (4,6), (4,3),
              (3,4,6), (6,10,15), (2,3,5), (3,5,6,10), (2,3,4,6), (2,3,5,6,10,15),
              (3,5,15), (3,6,9), (2,5,10), (4,5)]:
        for d in (1,2,3,4):
            tested[d] += audit(S,d)
    # Three odd primes first fail full recovery at four levels. Exhibit both lists.
    P = (3,5,7)
    even,odd = [],[]
    for k in range(4):
        for g in combinations(P,k):
            (odd if k%2 else even).append(sum(105//p for p in g)%105)
    assert set(even).isdisjoint(odd)
    assert reports(even,105,P)==reports(odd,105,P)
    assert 0 < discrepancy(even,105)==discrepancy(odd,105)
    print("Multisets tested by dimension:",sorted(tested.items()))
    print("Total across grids and schedules:",sum(tested.values()))
