"""Finite whole-graph lengths. All channel exponentials are rational.
Checks the level hypotheses by integer arithmetic. Floating point for logs only.
"""
from math import isqrt,log,fsum
from fractions import Fraction as F
from bisect import bisect_right
def sieve(n):
    a=bytearray(b'\1')*(n+1)
    for k in range(2,isqrt(n)+1):
        if a[k]:a[k*k:n+1:k]=b'\0'*((n-k*k)//k+1)
    return [k for k in range(2,n+1) if a[k]]
def rounds(p,X):
    i=0
    while X>=p:i+=1;X//=p
    return i
def graph(X,primes):
    T=log(X);hi=X
    cost=[];levels=0;cyclic=0;bonds=0
    while hi//4>=2*isqrt(X):
        Y=hi//4
        shell=primes[bisect_right(primes,Y):bisect_right(primes,hi)]
        k=len(shell)
        M=isqrt(Y);d=max(2,(k+M-1)//M)
        # Smallest grid value D>1 with Y*D^d > X.
        D0=10**8
        l=D0;r=2*D0
        bound=X*D0**d
        while Y*r**d<=bound:r*=2
        while r>l+1:
            m=(r+l)//2
            if Y*m**d>bound:r=m
            else:l=m
        # For a too-small shell, fall back to the single-prime solution.
        if k<d or Y*Y*D0**2<=X*r*r:break
        assert Y*r**d>bound and (Y*D0)**2>X*r**2
        # e^lambda = r/D0, e^G=X+1, e^epsilon=1+1/k^2.
        # e^(k epsilon) < e < 3 < sqrt(X), so every short return is positive.
        step=log(r/D0)
        toll=log(1+1/k**2)
        idx=0
        for j in range(d):
            n=(k-1-j)//d+1
            v=shell[idx:idx+n];idx+=n
            # n/sqrt(v[0]) < 1 and all lambda delays are bounded below by step.
            assert n<=M and n*n<v[0] and v[0]>Y
            beta=log(v[0])-step
            cost.append(beta+fsum(log(p)-beta for p in v))
        assert idx==k
        cost.append((d+1)*(log(X+1)+k*toll))
        levels+=d;cyclic+=k;bonds+=3*(k+1)
        hi=Y
    # Equal-length single-prime rotations from berry.md for every remaining prime.
    simple=primes[:bisect_right(primes,hi)]
    cost.append(2*fsum(rounds(p,X)*log(p) for p in simple))
    bonds+=2*sum(rounds(p,X) for p in simple)
    n=bisect_right(primes,X)
    assert cyclic+len(simple)==n
    psi=fsum(rounds(p,X)*log(p) for p in primes[:n])
    length=fsum(cost)
    return n,cyclic,levels,bonds,psi,length,length/X**0.5
if __name__=="__main__":
    ps=sieve(10**7)
    print('X,pi,large_primes,levels,channels,psi,length,length_over_sqrtX')
    for x in (10**4,10**5,10**6,10**7):
        print(x,*graph(x,ps),sep=',')
