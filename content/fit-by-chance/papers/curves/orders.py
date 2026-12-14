"""Exact finite checks for six conjugate phases. Python 3.10+ with no packages."""
from fractions import Fraction as F
from itertools import permutations,product,combinations
from collections import Counter
from math import gcd,prod
def forms():
    return sorted({a for i,j in product([-1,1],repeat=2) for a in permutations((2,i,j))})
def density():
    signed={}
    for perm in permutations([1,2,3]):
        sign=(-1)**sum(perm[j]<perm[i] for i,j in combinations(range(3),2))
        for s in product([-1,1],repeat=3):
            signed[tuple(a*b for a,b in zip(perm,s))]=sign*prod(s)
    out=Counter()
    for k,v in signed.items():
        for l,w in signed.items():out[tuple(a-b for a,b in zip(k,l))]+=v*w
    return out
def push(c,n):
    out={}
    for k,v in c.items():
        if not v or any(i%n for i in k): continue
        m=tuple(i//n for i in k)
        if sum(m)%2==0:out[m]=F(v,48)
    return out
def cross(u,v):
    return tuple(u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3))
def dot(u,v):return sum(a*b for a,b in zip(u,v))
def in_pair_lattice(m,u,v):
    # The two integer coefficients are unique if they exist.
    c=cross(u,v)
    if dot(m,c):return False
    j=next(i for i,x in enumerate(c) if x)
    return cross(m,v)[j]%c[j]==0 and cross(u,m)[j]%c[j]==0

def partitions(S):
    if not S:
        yield ()
        return
    for i in range(1,len(S)):
        for M in partitions(S[1:i]+S[i+1:]):
            yield ((S[0],S[i]),)+M

def check_pairings(L=17):
    V=forms()
    def norm(x):return min(x%L,(-x)%L)
    def width(x,M):
        d=[norm(x[i]-x[j]) for i,j in M]
        return max(d)-min(d)
    M=list(partitions(tuple(range(6))))
    assert len(M)==15
    for x in product(range(L),repeat=3):
        X=x+tuple(-a for a in x)
        assert min(width(X,m) for m in M)==min(norm(dot(v,x)) for v in V)
    print("Matching identity checked on grid",L)

def test():
    V=forms()
    assert len(V)==12
    P=list(combinations(V,2))
    A=list(combinations(V,3))
    T=[(u,v,w) for u,v,w in A if dot(cross(u,v),w)==0]
    assert len(T)==4 and len({a for t in T for a in t})==12
    for u,v,w in T:
        assert abs(dot(u,v))==3
        assert any(tuple(a*x+b*y for x,y in zip(u,v))==w for a,b in product([-1,1],repeat=2))
    c=density()
    assert c[(0,0,0)]==48
    assert c[(6,0,0)]==-8
    assert push(c,4)==push(c,5)
    assert push(c,6)==push(c,7)=={(0,0,0):1}
    assert [c[(2*i,i,i)] for i in range(1,4)]==[6,2,2]
    counts=Counter(abs(dot(u,v)) for u,v in P)
    assert counts=={1:24,2:6,3:12,4:12,5:12}
    answers=[]
    for n in range(1,7):
        d=push(c,n)
        single=sum(d.get((2*i,i,i),0) for i in range(-3,4))
        def H(u,v):
            return sum(a for m,a in d.items() if in_pair_lattice(m,u,v))
        values={a:{H(u,v) for u,v in P if abs(dot(u,v))==a} for a in range(1,6)}
        assert all(len(L)==1 for L in values.values())
        C=[next(iter(values[j])) for j in range(1,6)]
        slope=96*single
        quadratic=-64*dot((24,6,9,12,12),C)
        answers.append((slope,quadratic))
        print(n,"single",single,"pairs",*C,"coefficients",slope,quadratic)
    assert answers==[(136,-5584),(104,-4304),(104,-4368),(96,-3904),(96,-3904),(96,-4032)]
if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    from curve import check
    check()
    test()
    for L in (12,17):check_pairings(L)
