"""Exact conditional variance of the original high trace by direct enumeration."""
from fractions import Fraction as F
import numpy as np
import csv
from pathlib import Path
from twist import character
import verify as v

root=Path(__file__).resolve().parent
with (root/"trace_data.csv").open() as f:
    old={(int(r['genus']),r['pattern'],int(r['j'])):r for r in csv.DictReader(f)}

def sample(g):
    m=2*g+1
    ps=v.primes(g)
    good=v.squarefree(m,ps)
    x,y,z=[v.values(p,m) for p in [[0,1],[2,1],[1,0,1]]]
    A=good&(x==1)&(y==-1)&(z==0)
    B=good&(x==0)&(y==0)&(z==1)
    idx=np.flatnonzero(A|B)
    isA=A[idx]
    del x,y,z,A,B,good
    b=[None]+[np.zeros(len(idx),np.int64) for i in range(g)]
    for p in ps:
        d=len(p)-1
        chi=character(idx,m,p)[1]
        for k in range(d,g+1,d):
            b[k]-=d*(chi if k//d%2 else chi*chi)
    a=[np.ones(len(idx),np.int64)]+[None]*(2*g)
    for k in range(1,g+1):
        num=-sum(b[k-i]*a[i] for i in range(k))
        assert (num%k==0).all()
        a[k]=num//k
    for k in range(g):
        a[2*g-k]=a[k]*3**(g-k)
    for k in range(g+1,2*g+6):
        y=-sum(a[i]*b[k-i] for i in range(1,min(2*g+1,k)))
        if k<=2*g:y-=k*a[k]
        b.append(y)
    for k in [1]+list(range(2*g+1,2*g+6)):
        var=[]
        for name,mask in [('+-*0',isA),('00*+',~isA)]:
            y=b[k][mask]
            N=len(y)
            assert N*(2*g)**2*3**k<2**63
            assert int(abs(y).max())**2 <= (2*g)**2*3**k
            S=int(y.sum())
            Q=int((y*y).sum())
            if k>1:
                prev=old[g,name,k-2*g]
                assert (int(prev['count']),int(prev['sum_unnormalized']))==(N,S)
            var.append((N,S,Q,F(Q*N-S*S,3**k*N*N)))
        diff=var[0][-1]-var[1][-1]
        yield [g,k,k-2*g,*var[0],*var[1],diff,float(diff)]
if __name__=="__main__":
    with (root/"variance.csv").open("w",newline="") as f:
        w=csv.writer(f)
        w.writerow("g n offset count_A sum_A squares_A var_A count_B sum_B squares_B var_B diff exact_diff_decimal".split())
        for g in range(2,8):
            for line in sample(g):
                w.writerow(line)
                print(*line[:3],float(line[6]),float(line[10]),line[-1],flush=True)
            f.flush()
