"""Exact finite checks for Recovering an elliptic trace. Python 3.10+, no packages."""
from math import gcd, isqrt
from itertools import combinations

def prime_powers(limit):
    for p in range(2, limit + 1):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        q, f = p, 1
        while q <= limit:
            yield q, p, f
            q, f = p*q, f+1

def attainable(q,p,f,t):
    """Waterhouse, theorem 4.1. Input must already be in the Hasse interval."""
    if t%p:
        return True
    if t==0:
        return f%2==1 or p%4!=1
    if f%2==0:
        return t*t==4*q or (p%3!=1 and t*t==q)
    return p in (2,3) and t*t==p*q

def powers(t,q,limit):
    v=[2,t]
    for _ in range(2,limit+1):
        v.append(t*v[-1]-q*v[-2])
    return v

def orders(q,t,u):
    a,b=t*t+u*u,t*u
    return tuple(d for d,ok in (
        (2,t==-u), (3,a+b==3*q), (4,a==4*q), (6,a-b==3*q),
        (8,b==0 and a==2*q), (12,b==0 and a==q)
    ) if ok)

def distance(q,p,f,ns,ordinary=False):
    o=sum(n%2 for n in ns)
    c=sum(n%3!=0 for n in ns)
    if ordinary:
        return min(o,c) if p%3==1 else o
    if q%3==2:
        return o
    if p==3 and f%2==1:
        return sum(gcd(n,6)==1 for n in ns)
    return min(o,c)

def curve(p,A,B):
    """Trace of y^2=x^3+Ax+B for our examples in odd characteristic."""
    assert (4*A**3+27*B**2)%p
    return p-sum((x**3+A*x+B-y*y)%p==0 for x in range(p) for y in range(p))

def probes():
    # Distinct positions allow repeated degrees. Includes all sublists.
    basis=(2,3,4,5,6,8,9,12,2,3)
    for m in range(1,1<<len(basis)):
        yield m,tuple(n for i,n in enumerate(basis) if m>>i & 1),basis

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions by removing the -O option.")
    assert [curve(7,0,b) for b in (5,6,2)]==[1,4,-1]
    assert curve(7,3,5)==1
    assert [curve(3,-1,b) for b in (1,-1)]==[-3,3]
    assert [powers(t,7,3)[2:] for t in (1,4,-1)]==[[-13,-20],[2,-20],[-13,20]]
    assert [powers(t,3,3)[2:] for t in (-3,3)]==[[3,0],[3,0]]
    for q,t,u,d in [(7,1,-1,2),(7,1,4,3),(5,2,4,4),(7,-1,4,6),(2,0,2,8),(4,0,2,12)]:
        assert orders(q,t,u)==(d,)
    assert orders(3,-3,3)==(2,3)
    kfields=kpairs=kmasks=0
    sets=list(probes())
    basis=sets[0][2]
    for q,p,f in prime_powers(256):
        kfields+=1
        h=isqrt(4*q)
        v={t:powers(t,q,48) for t in range(-h,h+1)}
        masks=[set(),set()]
        for t,u in combinations(v,2):
            kpairs+=1
            ds=orders(q,t,u)
            for n in range(1,49):
                assert (v[t][n]==v[u][n])==any(n%d==0 for d in ds), (q,t,u,n,ds)
            if attainable(q,p,f,t) and attainable(q,p,f,u):
                mask=sum((v[t][n]!=v[u][n])<<i for i,n in enumerate(basis))
                masks[0].add(mask)
                if t%p and u%p:
                    masks[1].add(mask)
        for ordinary,classes in enumerate(masks):
            for m,ns,_ in sets:
                actual=min((m&mask).bit_count() for mask in classes)
                assert actual==distance(q,p,f,ns,ordinary), (q,ns,ordinary,actual)
                kmasks+=1
    print(f"{kfields} prime powers through 256")
    print(f"{kpairs} unordered integer Hasse pairs, each at degrees 1 through 48")
    print(f"{kmasks} minimum distances, covering all curves and ordinary curves")
    print("Explicit point counts and all checks passed.")

if __name__=="__main__":
    main()
