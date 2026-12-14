"""Exact point counts for the fixed genus-three curve. Standard library."""
from itertools import product
def field(n):
    # v^2 = -1 at n=2, v^3 = v+1 at n=3
    low=[None,[0],[2,0],[1,1,0]][n]
    V=list(product(range(3),repeat=n))
    def mul(a,b):
        p=[0]*(2*n-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):p[i+j]+=x*y
        for k in range(2*n-2,n-1,-1):
            for j,c in enumerate(low):p[k-n+j]+=c*p[k]
        return tuple(x%3 for x in p[:n])
    squares={mul(v,v) for v in V}
    def trace(f):
        S=0
        for x in V:
            v=(0,)*n
            for a in f[::-1]:
                y=mul(x,v)
                v=((y[0]+a)%3,)+y[1:]
            if any(v):S+=1-2*(v in squares)
        return S
    return trace
def data(f,tr):
    s,t,u=[T(f) for T in tr]
    a=-s
    b=-(t+s*a)//2
    c=-(u+t*a+s*b)//3
    A,B,C=a,b-9,c-6*a
    disc=A*A*B*B-4*B**3-4*A**3*C-27*C*C+18*A*B*C
    norm=(12*A+C)**2-12*(12+B)**2
    return (s,t,u),(a,b,c),(A,B,C),disc,norm
def check():
    f=[1,0,0,0,0,-1,0,1]    # x^7-x^5+1
    T=[field(i) for i in (1,2,3)]
    s,abc,p,d,r=data(f,T)
    counts=tuple(3**k+1-s[k-1] for k in (1,2,3))
    assert counts==(7,7,31)
    assert (s,abc,p,d,r)==((-3,3,-3),(3,3,1),(3,-6,-17),729,-71)
    A,B,C=p
    assert all(x**3+A*x*x+B*x+C!=0 for x in (-17,-1,1,17))
    assert all(71%j for j in range(2,9))
    assert d%71 and C%3
    print("Curve counts, traces, cubic, discriminant, norm:",counts,s,p,d,r)
if __name__=='__main__':
    check()
