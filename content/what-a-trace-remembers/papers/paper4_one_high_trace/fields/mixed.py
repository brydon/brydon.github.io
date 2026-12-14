"""Direct enumeration of high and low mixed moments. Requires NumPy, Python 3.10+."""
from poly3 import primes,squarefree,values,q,np
from fractions import Fraction as F
from math import prod
from collections import Counter
from pathlib import Path
import csv
from functools import lru_cache
root=Path(__file__).resolve().parent
def partitions(k,r=1):
    if k==0:yield ()
    for a in range(r,k+1):
        for tail in partitions(k-a,a):yield (a,)+tail
@lru_cache(None)
def irreducibles(field,r):
    return (field**r-sum(d*irreducibles(field,d) for d in range(1,r) if r%d==0))//r
def mainterm(field,j,part):
    if sum(part)<j:return F(0)
    assert sum(part)==j
    return -F(field,field-1)*prod(F(d*(irreducibles(field,d)-i),field**d)
        for d,m in Counter(part).items() for i in range(m))
def enumerate_mixed(g):
    assert 4<=g<=7
    m=2*g+1
    ps=primes(g)
    good=squarefree(m,ps)
    power=[None]+[np.zeros(q**m,dtype=np.int16) for _ in range(g)]
    for p in ps:
        d=len(p)-1
        v=values(p,m)
        for k in range(d,g+1,d):
            power[k]-=d*(v if (k//d)%2 else v*v)
    power=[None]+[a[good] for a in power[1:]]
    N=int(good.sum())
    totals={(j,p):0 for j in range(1,7) for k in range(j,-1,-2) for p in partitions(k)}
    # All intermediate integer products and sums fit, including chunk totals.
    chunk=20000
    assert (2*g)**7*q**(g+6)*chunk<2**63
    for start in range(0,N,chunk):
        b=[None]+[p[start:start+chunk].astype(np.int64) for p in power[1:]]
        a=[np.ones_like(b[1])]+[None]*(2*g)
        for k in range(1,g+1):
            h=-sum(a[i]*b[k-i] for i in range(k))
            assert (h%k==0).all()
            a[k]=h//k
        for k in range(g+1,2*g+1):a[k]=a[2*g-k]*q**(k-g)
        for k in range(g+1,2*g+7):
            h=-sum(a[i]*b[k-i] for i in range(1,min(k,2*g+1)))
            if k<=2*g:h-=k*a[k]
            b.append(h)
        for j,p in totals:
            totals[j,p]+=int((b[2*g+j]*prod(b[r] for r in p)).sum())
    for (j,p),t in totals.items():
        observed=F(t,N*q**(g+(j+sum(p))//2))
        yield [q,g,j,'+'.join(map(str,p)) or '0',t,observed,mainterm(q,j,p),-int(j==sum(p))]
if __name__=='__main__':
    with (root/'mixed.csv').open('w',newline='') as fp:
        writer=csv.writer(fp)
        writer.writerow('q genus j partition numerator observed leading Haar'.split())
        for g in range(4,8):
            writer.writerows(enumerate_mixed(g))
            print('Completed genus',g,flush=True)
