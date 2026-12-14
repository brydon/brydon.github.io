"""Check the sharp single-jump bound and the finite pooled calculation."""
from itertools import permutations
from math import pi, sin
from cmath import exp
from statistics import mean
def roots(n,r):return [exp(2j*pi*r*((-1)**j*((j+1)//2))/n) for j in range(n)]
def prefix(xs):
    v=0
    for x in xs[:-1]:
        v+=x
        yield v
def share(x,R):
    n=len(x)
    var=mean((v-mean(x))**2 for v in x)
    return 2*sum(abs(sum(v*w for v,w in zip(x,roots(n,r)))/n)**2 for r in range(1,R+1))/var
for n in range(3,26,2):
    for r in range(1,n):
        measured=max(abs(a) for a in prefix(roots(n,r)))/n
        predicted=max(abs(sin(pi*r*j/n)) for j in range(1,n))/(n*abs(sin(pi*r/n)))
        assert abs(measured-predicted)<1e-12
assert abs(mean(share(x,1) for x in permutations(range(5)))-0.5)<1e-12
for n in (11,101):
    v=0
    for r in (1,2):
        sums=list(prefix(roots(n,r)))
        v+=2*(abs(sum(sums))**2+sum(abs(t)**2 for t in sums))/(n*n*(n+1)*(n+2))
    f=v/((n-1)/(12*n))
    assert round(f,6)=={11:.958379,101:.981179}[n]
    print(n,'pooled ratio',f)
for n in (101,1001):print(n,'equally spaced',share(list(range(n)),2))
print('Uniform limit',96/pi**4)
