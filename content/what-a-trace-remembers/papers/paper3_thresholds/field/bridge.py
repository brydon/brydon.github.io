"""Verify the q=5 effective certificate using exact smaller Frobenius kernels."""
from pathlib import Path
import csv
from collections import defaultdict,Counter
from math import comb,isqrt
from fractions import Fraction as F
from bound5 import counts,coeff,prime_weight
root=Path(__file__).resolve().parent
def read(name):
    with (root/name).open(encoding='utf-8-sig') as fp:return list(csv.DictReader(fp))

def load_kernels(names):
    entries={}
    for name in names:
        for row in read(name):
            f,R,b,N=(int(row[x]) for x in ('f','R','abs','count'))
            assert f+R>=4 and (f+R)%2==0
            k=f,R,b
            assert k not in entries
            v=[0]+[int(row['b'+str(i)]) for i in range(1,30)]
            assert v[1]==-b*N
            assert all(z*z<=N*N*(f+R-2)**2*5**i for i,z in enumerate(v))
            # Match the entire orbit size independently via the odd/even counts.
            e=f+max(R-1,0)
            n=sum(m for (r,p),m in counts(e).items() if
              r==max(R-1,0) and abs(2*p+r-5+int(R==0))==b)
            assert n==N*comb(5,max(R-1,0)),(k,n,N)
            if N:entries[k]=[F(x,N) for x in v]
    return entries

def weil(n):
    # Rational upper bound rounded up at precision 1e-8.
    return F(1+isqrt(5**n*10**16),10**8)

def enclose(g,j,delta,entries,show_unknown=False):
    n=2*g+j
    m=2*g+1
    N=sum(v for (r,p),v in counts(m).items() if 2*p+r-5==delta)
    assert N>0
    even=int(n%2==0)
    V=coeff(g,j,delta,0,5)[0]*prime_weight(n)
    E=0
    odd_error=sum(5**(n//t) for t in range(3,n+1,2) if n%t==0)
    pooled=Counter()
    for e in range(1,g+15):
        for (r,p),count in counts(e).items():
            c=coeff(g,j,delta,r,p)[e]*count
            if not c:continue
            R=r+e%2
            beta=2*p+r-5+int(e%2==0)
            if n!=27:
                V-=c*(int(e%2==0)+even*5**(n//2))
                E+=abs(c)*(even*e+odd_error)
            if n%2 and beta==0:continue
            pooled[e-r,R,abs(beta)]+=c*(-1 if n%2 and beta<0 else 1)
    for k,c in pooled.items():
        if not c:continue
        f,R,b=k
        if k in entries:
            v=entries[k]
            V-=c*(v[n]-(v[9] if n==27 else 0))
        else:
            E+=abs(c)*(f+R-2)*(weil(n)+(weil(9) if n==27 else 0))
            if show_unknown and f+R>=4:print("unknown",g,j,delta,k,c)
    den=32*5**g*N
    value=-F(V,den)-even*5**(j//2)
    err=F(E,den)+F(2*g*weil(9) if n==27 else (odd_error+even*m),5**g)
    return value,err

def check(g,d,entries):
    data=[enclose(g,j,d,entries) for j in (3,4,5)]
    z,e=data[-1]
    cut=F(324,311)
    margin=(abs(z)-e-cut if d%2 else cut-abs(z)-e)
    (x,a),(y,b)=data[1:] if d%2 else data[:2]
    err=max(abs(F(5,4)*(x+i*a)/(y+j*b)+d) for i in (-1,1) for j in (-1,1)) if abs(y)>b else F(999)
    return data,margin,err

def compare(entries):
    n=0
    for name,g in [('q5g5.csv',5),('q5g6.csv',6)]:
        if not (root/name).exists():continue
        for v in read(name):
            k,N,*sums=map(int,v.values())
            for j,raw in enumerate(sums,3):
                x,w=enclose(g,j,k-6,entries)
                observed=F(raw,N*5**g)
                assert abs(observed-x)<=w,(g,k,j,float(x),float(w),float(observed))
                n+=1
    print(n,'control means enclosed')
    return n
if __name__=='__main__':
    import sys
    test='--partial' in sys.argv
    names=['small.csv','mid.csv','high.csv']
    if test:names=[x for x in names if (root/x).exists()]
    entries=load_kernels(names)
    print(len(entries),'kernel signatures')
    checked=compare(entries)
    if not test:assert checked==66
    rows=[]
    for g in range(6,13):
        res=[]
        for d in range(-5,6):
            bounds,margin,err=check(g,d,entries)
            if not test:assert margin>0 and err<F(1,2),(g,d,float(margin),float(err))
            res.append((err,margin))
            for j,(x,w) in enumerate(bounds,3):
                rows.append((g,d+6,j,x,w,margin,err))
        print('genus',g,'max error',float(max(t[0] for t in res)), 'threshold margin', float(min(t[1] for t in res)),'errors',[round(float(r[0]),5) for r in res[5:]])
    if not test:
        with (root/'bridge.csv').open('w',newline='') as fp:
            w=csv.writer(fp)
            w.writerow(['genus','label','offset','midpoint','radius','threshold_margin','error_upper'])
            w.writerows(rows)
