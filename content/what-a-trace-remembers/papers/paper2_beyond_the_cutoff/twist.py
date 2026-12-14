"""Direct test of twisting the two groups by Q, with common factors removed.
Uses only the original f indices. Compare with the separate genus-strata computation.
"""
import numpy as np
from pathlib import Path
from fractions import Fraction
import csv
from functools import lru_cache
import verify as v

Q=[2,1,1]  # x^2+x+2

@lru_cache(None)
def sq_low(d):
    low=v.table(d)
    sq=np.zeros((3**d,2*d-1),dtype=np.int16)
    for i in range(d):
        sq[:,i:i+d]+=low[:,i,None]*low
    return sq

def character(f,m,p):
    d=len(p)-1
    R=np.zeros((max(m+1,2*d-1,3),d),np.int16)
    R[0,0]=1
    for i in range(1,len(R)):
        R[i]=(np.r_[0,R[i-1,:-1]]-R[i-1,-1]*np.array(p[:-1]))%3
    weights=3**np.arange(d)
    N=3**d
    chi=np.full(N,-1,np.int8)
    chi[((sq_low(d)@R[:2*d-1])%3)@weights]=1
    chi[0]=0
    assert int(chi.sum())==0
    twist=int(chi[((Q@R[:3])%3)@weights])
    idx=f//N
    high=v.monic(m-d) if d<=m else None
    if high is not None:
        sh=((high@R[d:m+1])%3)@weights
        vals=chi[v.add_table(d)[sh[idx],f%N]]
    else:
        vals=chi[f+3**m]
    return twist,vals

def power(g,first,n):
    """Integer power sums for the smoothed genus-g model."""
    if g==0:return 0
    a=[np.ones(len(first[1]),dtype=np.int64)]+[None]*(2*g)
    b=[None]+first[1:g+1]
    for k in range(1,g+1):
        h=-sum(a[i]*b[k-i] for i in range(k))
        assert (h%k==0).all()
        a[k]=h//k
    for i in range(g):
        a[2*g-i]=a[i]*3**(g-i)
    for k in range(g+1,n+1):
        h=-sum(a[i]*b[k-i] for i in range(1,min(k,2*g+1)))
        if k<=2*g:h-=k*a[k]
        b.append(h)
    return int(b[n].sum())

def direct(g):
    m=2*g+1
    ps=v.primes(g+1)
    good=v.squarefree(m,[p for p in ps if len(p)<=g+1])
    x,y,z=[v.values(p,m) for p in [[0,1],[2,1],[1,0,1]]]
    A=good&(x==1)&(y==-1)&(z==0)
    B=good&(x==0)&(y==0)&(z==1)
    f=np.flatnonzero(A|B)
    isA=A[f]
    del x,y,z,A,B,good
    first=[None]+[np.zeros(len(f),np.int64) for _ in range(g+1)]
    for p in ps:
        d=len(p)-1
        t,raw=character(f,m,p)
        signs=raw*t
        if p==Q:
            shared=(raw==0)
            # For Q|f, the smoothed twist is f/Q. Divide out Q explicitly.
            h=np.column_stack(((f[shared,None]//(3**np.arange(m)))%3,np.ones(shared.sum(),np.int64)))
            for i in range(m,1,-1):
                h[:,i-2:i]=(h[:,i-2:i]-h[:,i,None]*np.array(Q[:2]))%3
            assert (h[:,:2]==0).all()
            quotient=h[:,2:m]@(3**np.arange(m-2))
            signs[shared]=character(quotient,m-2,Q)[1]
            assert (signs[shared]!=0).all()
        for k in range(d,g+2,d):
            first[k]-=d*(signs if k//d%2 else signs*signs)
    for tag,mask in [('A',isA),('B',~isA)]:
        data=[]
        for lower in [False,True]:
            idx=mask&(shared==lower)
            genus=g-1 if lower else g+1
            num=int(idx.sum())
            total=power(genus,[None]+[a[idx] for a in first[1:]],2*g+3)
            data.extend([num,total])
        value=Fraction(data[1]+data[3],(data[0]+data[2])*3**(g+1))
        yield [g,tag,*data,str(value),float(value),('A' if value<Fraction(-160,81) else 'B')]

if __name__=='__main__':
    with Path(__file__).with_name("twisted.csv").open("w",newline="") as fp:
        out=csv.writer(fp)
        out.writerow(["g","pattern","count_up","sum_up","count_down","sum_down","scaled_mean","decimal","decoded"])
        for g in range(2,8):
            for row in direct(g):
                out.writerow(row)
                print(row,flush=True)
            fp.flush()
