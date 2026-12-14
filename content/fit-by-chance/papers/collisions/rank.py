"""Exact binary rank check for the trace classification.
Python 3.10 or newer. Run python -B rank.py. No dependencies.
"""
from collections import Counter
from math import prod

def radicals(limit):
    primes=[[] for i in range(limit+1)]
    for p in range(2,limit+1):
        if not primes[p]:
            for r in range(p,limit+1,p):
                primes[r].append(p)
    return primes

def logd(terms,K,mask):
    # X f'(X)/f(X) over GF(2)
    v=sum(1<<a for a in terms if a%2 and a<K)
    scale=1
    while scale<K:
        u=v
        for a in terms:
            if a and a*scale<K:
                v^=u<<(a*scale)
        v&=mask
        scale*=2
    return v

def column(r,primes,K,mask):
    # Remove the common power of 2 from all the exponents.
    d=r//prod(primes)
    nums=[1]
    for p in primes: nums.extend([v*p for v in nums])
    scale=min(((a-1)*d)&(-((a-1)*d)) for a in nums[1:])
    lo=[(a-1)*d//scale for a in nums]
    hi=[lo[-1]-a for a in lo]
    return scale,logd(lo,K,mask)^logd(hi,K,mask)

def insert(basis,row,r):
    while row:
        lead=row.bit_length()-1
        if lead not in basis:
            basis[lead]=row
            return
        row^=basis[lead]
    raise ArithmeticError(('dependency',r))

def eliminate(limit,K):
    base={}
    mask=(1<<K)-1
    P=radicals(limit)
    odds={}
    for s in range(3,limit+1,2):
        if len(P[s])>1:
            scale,row=column(s,P[s],K,mask)
            odds.setdefault(scale,[]).append((s,row))
        scale,row=column(2*s,[2]+P[s],K,mask)
        if scale!=1: raise ArithmeticError((s,scale))
        if s==5:
            if row!=column(6,[2,3],K,mask)[1]:
                raise ArithmeticError('exception')
        else:
            insert(base,row,2*s)
    print('Odd part limit',limit,'truncation',K,'base rank',len(base),flush=True)
    for scale,items in sorted(odds.items()):
        basis=base.copy()
        for s,row in items:insert(basis,row,s)
        print('Scale',scale,'additional',len(items),'rank',len(basis),flush=True)

if __name__=='__main__':
    eliminate(10000,20000)
