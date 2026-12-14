"""Orbit representatives of unramified factors of homogeneous binary forms over F5."""
from itertools import product
from math import comb
from pathlib import Path
from collections import Counter
from functools import lru_cache
base=Path(__file__).resolve().parent
@lru_cache(None)
def group(R):
    br=set([5]+list(range(R-1))) if R else set()
    group=[]
    for a,b,c,d in product(range(5),repeat=4):
        if (a*d-b*c)%5==0 or next(x for x in (a,b,c,d) if x)!=1:
            continue
        perm=[];scale=[]
        for i in range(6):
            x,y=((i,1) if i<5 else (1,0))
            p,q=(a*x+b*y)%5,(c*x+d*y)%5
            perm.append((p*pow(q,-1,5))%5 if q else 5)
            scale.append(q or p)
        if {perm[i] for i in br}==br: group.append((perm,scale))
    assert len(group)*comb(6,R)==120
    return group
def sign(y):
    return (0,1,-1,-1,1)[y%5]
def legendre_group(r,R):
    u=0 if R>0 else 1
    for x in range(max(0,R-1),5):
        y=r[x]
        for i in range(R-1):y*=x-i
        u+=sign(y)
    return u
def interpolate(r):
    a=[0]*5
    for i,v in enumerate(r[:5]):
        a[0]+=v
        for k in range(5):a[k]-=v*comb(4,k)*(-i)**(4-k)
    return tuple(x%5 for x in a)
def orbits(f,R):
    seen=set()
    for w in product(range(1,5),repeat=5):
        y=w+(1,)
        if y in seen:continue
        orb=set()
        for perm,scale in group(R):
            v=tuple(a**(f%4)*y[b]%5 for a,b in zip(scale,perm))
            z=tuple((x*pow(v[-1],-1,5))%5 for x in v)
            orb.add(z)
        assert y in orb and not seen.intersection(orb)
        seen.update(orb)
        u=legendre_group(y,R)
        assert all(abs(legendre_group(z,R))==abs(u) for z in orb)
        a=interpolate(y)
        if f<5 and (a[f]!=1 or any(a[f+1:])):continue
        yield [f,R,len(orb),u,*a]
    assert len(seen)==1024
def pairs():
    for f in range(0,15):
        for R in range(f%2,7,2):
            if not 4<=f+R<=16:continue
            yield f,R
if __name__=='__main__':
    with (base/'residues.csv').open('w') as fp:
        fp.write('free,branch,weight,delta,c0,c1,c2,c3,c4\n')
        for f,R in pairs():
            orbs=list(orbits(f,R))
            for v in orbs: fp.write(','.join(map(str,v))+'\n')
            if f>=8:
                print(f,R,len(orbs),sum(x[2] for x in orbs),len(orbs)*5**max(0,f-5))
