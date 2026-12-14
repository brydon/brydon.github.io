"""Run with Python >=3.10. Standard library only, exact arithmetic throughout."""
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from math import comb as C, prod
from operator import xor
from itertools import combinations

tail6=[]
for m in (0,2,4,6):
    # Enumerate every term in degrees 5 and 6 of the two-copy polynomial.
    factors=[-3]*m+[1]*(6-m)
    last=[sum(prod(S) for S in combinations(factors,j)) for j in (5,6)]
    tail6.append(sum(last))
    print("Six qubits, m =",m,"last two coefficients",last,"sum",sum(last))
assert tail6==[7,39,135,-729]
assert [v-7 for v in tail6]==[32*c for c in [0,1,4,-23]]

def ff(a, b):
    return prod(range(a-b+1, a+1))

def p(N,k,j,s):
    return sum((-1)**i*C(j,i)*F(ff(s,j-i)*ff(k-s,i), ff(k,j-i)*ff(N-k,i))
               for i in range(j+1))

def two_checks(n,w,u):
    """Compare (1),(2) against the binomial-basis intersection eigenvalues."""
    for d in range(w+1):
        N,k=n-d,w-d
        a=[]
        for r in range(d,w+1):
            # Multiply out (1-z)^d (1+2z)^(r-d).
            poly=[1]
            for fac in [-1]*d+[2]*(r-d):
                poly=[l+fac*h for l,h in zip(poly+[0],[0]+poly)]
            a.append(3**(w-r)*sum(c*(1-u.get((r,b),0)) for b,c in enumerate(poly)))
        row=[]
        for j in range(k+1):
            val=sum(C(k,s)*C(N-k,k-s)*v*p(N,k,j,s) for s,v in enumerate(a))
            inc=sum(C(k-j,l-j)*C(N-l-j,k-l)*sum((-1)**(l-s)*C(l,s)*a[s] for s in range(l+1))
                    for l in range(j,k+1))
            assert inc==val
            assert val<=C(n,w) if j else val==C(n,w)
            row.append(val)
        yield row

u4={(1,1):F(11,8),(2,1):F(9,4),(3,1):F(5,8),(4,1):F(33,2),(3,3):3,(4,3):1}
values=list(two_checks(8,4,u4))
assert values==[[70,-236,7,-146,-20],[70,F(91,4),F(113,2),F(-535,2)],
                [70,F(-373,2),F(95,2)],[70,F(-25,8)],[70]]
for row in values:
    print(' '.join(map(str,row)))
neighbors=[(1<<((i+1)%5))|(1<<((i-1)%5))|32 for i in range(5)]+[31]
wheel=Counter((s|reduce(xor,(v for i,v in enumerate(neighbors) if s>>i&1),0)).bit_count()
              for s in range(64))
assert wheel=={0:1,4:45,6:18}
print("Wheel enumerator",sorted(wheel.items()))
for w in range(2,13):
    n=3*w*w-2*w
    t=C(n,w)
    u={(r,1):F(t,r*C(w,r)*C(n-w,w-r)) for r in range(1,w+1)}
    for d,row in enumerate(two_checks(n,w,u)):
        N,k=n-d,w-d
        for j,v in enumerate(row[1:],1):
            if d==0:
                assert v==-2*t*sum(3**(w-s)*p(n,w,j,s) for s in range(1,w+1))
            else:
                for s in range(k):
                    assert p(N,k,j,s+1)-p(N,k,j,s)==F(j*(N-j+1),k*(N-k))*p(N-2,k-1,j-1,s)
                assert 1-v/t==F(j*(N-j+1),k*(N-k))*sum(
                    3**(w-d-s)*F(C(d+s,d),C(w,d))*p(N-2,k-1,j-1,s) for s in range(k))
    print("General certificate verified at w =",w,"n =",n)
