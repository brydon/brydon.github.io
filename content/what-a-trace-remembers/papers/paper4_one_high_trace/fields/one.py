"""Exact single-offset dictionaries for base-field point-count groups."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
def weight(q,d,z):
    return comb(q,z)*comb(q-z,(q-z+d)//2)*2**z*q**(q-z)
def constant(q):
    return F((q+1)**q,(q-1)*q**(q-1))
def P(q,d):
    return (q*q-2*q+2)*d*d-q*(q*q+q-1)
def value(q,d):
    # Y_{q-2}(d) divided by K(0), where d=K-q-1.
    if d<0:return -value(q,-d)
    if not d:return F(0)
    z=(1-d)%2
    w=weight(q,d,z)
    den=sum(weight(q,d,a) for a in range(z,q-d+1,2))
    s=(-1)**(1+(q-z+d)//2)
    return F(w*s,den)*(F(P(q,d),2*q*q) if z==0 else F(-(q-1)*d,q))
@lru_cache(None)
def table(q):
    C=constant(q)
    return {d: C*value(q,d) for d in range(-q,q+1)}
def gap(q):
    T=table(q)
    u=sorted((x,d) for d,x in T.items())
    return min((b-a,d,e) for (a,d),(b,e) in zip(u,u[1:]))
def decode(q,x):
    D=table(q)
    return min(D,key=lambda d:abs(D[d]-x))
if __name__=='__main__':
    for q in [3,5,7,9,11,13,17,19,23,25,27,49,81,121,125,169,243,343,625]:
        s,d,e=gap(q)
        assert s>0
        print(q,d,e,float(s))
