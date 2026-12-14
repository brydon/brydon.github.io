"""Exact polynomial-model trace totals via finite-prime inversion and projective pooling.
Standard-library Python. Integers and rationals throughout.
"""
from bridge import *
from functools import lru_cache
from itertools import product
from bound5 import B

def mobius(n):
    out=1
    for i in range(2,n+1):
        if n%i==0:
            n//=i
            if n%i==0:return 0
            out=-out
    return out

# Distribution algebra on the five ordered residue signs.
sgns=list(product((-1,0,1),repeat=5))
pos={x:i for i,x in enumerate(sgns)}
labels=[(x.count(0),x.count(1)) for x in sgns]
sq=[pos[tuple(v*v for v in x)] for x in sgns]
times=[[pos[tuple(a*b for a,b in zip(x,y))] for y in sgns] for x in sgns]
def pw(A,k):
    if k%2:return A
    c=Counter()
    for i,n in A.items():c[sq[i]]+=n
    return c
def accumulate(D,A,B,scale):
    for i,v in A.items():
        if not v:continue
        t=times[i];z=scale*v
        for j,w in B.items():D[t[j]]+=z*w
def collapse(A):
    c=Counter()
    for i,v in A.items():
        if v:c[labels[i]]+=v
    return +c if min(c.values(),default=0)>=0 else c
@lru_cache(None)
def all_monic(e):
    if e>=5:return {i:5**(e-5)*2**(5-l[0]) for i,l in enumerate(labels)}
    c=Counter()
    for co in product(range(5),repeat=e):
        s=tuple((0,1,-1,-1,1)[(x**e+sum(v*x**i for i,v in enumerate(co)))%5] for x in range(5))
        c[pos[s]]+=1
    return c
@lru_cache(None)
def sf(e):
    c=Counter(all_monic(e))
    for i in range(1,e//2+1):accumulate(c,sf(e-2*i),pw(all_monic(i),2),-1)
    assert min(c.values())>=0 and dict(collapse(c))==counts(e)
    return +c
@lru_cache(None)
def logarithm(n):
    # n times the degree n coefficient of log of the series of all monics.
    c=Counter({i:v*n for i,v in all_monic(n).items()})
    for i in range(1,n):accumulate(c,logarithm(i),all_monic(n-i),-1)
    assert min(c.values())>=0 and sum(c.values())==5**n
    return +c
@lru_cache(None)
def prime(n):
    c=Counter(logarithm(n))
    for d in range(1,n):
        if n%d==0:
            for i,v in pw(prime(d),n//d).items():c[i]-=v*d
    assert min(c.values())>=0 and all(v%n==0 for v in c.values())
    assert sum(c.values())==prime_weight(n)
    return {i:v//n for i,v in c.items() if v}
@lru_cache(None)
def removed(e,t):
    # Sum of degrees of primes dividing each model with degree dividing t.
    c=Counter()
    for d in range(1,min(e,t)+1):
        if t%d:continue
        for k in range(1,e//d+1):
            accumulate(c,pw(prime(d),k),sf(e-k*d),d*(-1)**(k-1))
    assert min(c.values(),default=0)>=0
    return collapse(c)
def group_size(g,delta,zeros=None):
    return sum(N for (r,p),N in counts(2*g+1).items() if (zeros is None or zeros==r) and 2*p+r-5==delta)
def u(n,g,delta,entries,zeros=None):
    # Total U_n over the requested original group.
    if n==1:return delta*group_size(g,delta,zeros)
    v=coeff(g,n-2*g,delta,0,5,zeros)[0]*prime_weight(n)
    factors=[(n//k,mobius(k)) for k in range(1,n+1,2) if n%k==0 and mobius(k)]
    pooled=Counter()
    for e in range(1,g+15):
        for (r,p),N in counts(e).items():
            c=coeff(g,n-2*g,delta,r,p,zeros)[e]
            if not c:continue
            R=r+e%2
            beta=2*p+r-5+int(e%2==0)
            for t,mu in factors:
                v-=mu*c*(N*int(e%2==0)+(N*5**(t//2)-removed(e,t//2)[r,p] if t%2==0 else 0))
            if n%2 and beta==0:continue
            pooled[e-r,R,abs(beta)]+=c*N*(-1 if n%2 and beta<0 else 1)
    for key,scale in pooled.items():
        if not scale or sum(key[:2])<=2:continue
        if key not in entries:raise KeyError((g,n,key))
        vals=entries[key]
        v-=scale*sum(mu*vals[t] for t,mu in factors)
    assert v%(32*n)==0,(g,n,delta,v)
    return int(v//32)
def total(g,delta,n,entries,zeros=None):
    # B_n = -sum of odd-index contributions - even powers.
    m=2*g+1
    y=-sum(u(n//k,g,delta,entries,zeros) for k in range(1,n+1,2) if n%k==0)
    if n%2==0:
        y-=5**(n//2)*group_size(g,delta,zeros)
        y+=sum(v for (r,p),v in removed(m,n//2).items() if (zeros is None or zeros==r) and 2*p+r-5==delta)
    return y
def compute(entries,lo=2,hi=10):
    old={}
    for r in read('five_counts.csv'):
        g=int(r['genus']); K=int(r['points']); N=int(r['count'])
        old[g,K]=[N]+[F(r[f'Y{j}'])*N*5**g for j in range(3,6)]
    for r in read('q5g6.csv'):
        k,*v=map(int,r.values());old[6,k]=v
    checks=0
    allrows=[]
    for g in range(lo,hi+1):
        m=2*g+1
        sf(m)
        err=0
        ok=0
        par=0
        sums={}
        for K in range(1,12):
            d=K-6
            N=group_size(g,d)
            if not N:continue
            nums=[total(g,d,2*g+j,entries) for j in range(3,6)]
            if g<=6:
                assert [N,*nums]==old[g,K],(g,K,N,nums,old[g,K])
                checks+=3
            sums[K]=nums
            if K>=6:assert nums==[-sums[12-K][0],sums[12-K][1],-sums[12-K][2]]
            ys=[F(x,N*5**g) for x in nums]
            odd=abs(ys[2])>F(324,311)
            a,b=ys[1:] if odd else ys[:2]
            if b==0:continue
            v=6-F(5,4)*a/b
            err=max(err,abs(v-K))
            near=round(v)
            parity=2*((v-int(odd)+1)//2)+int(odd)
            ok+=int(near==K);par+=int(parity==K)
            allrows.append((g,K,N,*nums,*ys,v,float(v),near,parity))
        print(g,'ordinary',ok,'parity',par,'worst',float(err),flush=True)
        if g>=6:assert ok==par==11 and err<F(1,2)
    print(checks,'direct totals match exactly')
    return allrows
if __name__=='__main__':
    import sys
    entries=load_kernels(['constant.csv','small.csv','mid.csv','high.csv'])
    r=compute(entries,1,int(sys.argv[1]) if len(sys.argv)>1 else 10)
    with (root/'exact_means.csv').open('w',newline='') as fp:
        writer=csv.writer(fp)
        writer.writerow(['genus','K','N','sum3','sum4','sum5','Y3','Y4','Y5','estimate_exact','estimate_decimal','nearest','parity'])
        writer.writerows(r)
