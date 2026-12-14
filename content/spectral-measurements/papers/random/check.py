"""Finite checks for the gap laws. Standard library. Optional --simulate uses NumPy."""
from decimal import Decimal as D, getcontext
from functools import lru_cache
from itertools import permutations
from collections import Counter
import sys, math
getcontext().prec = 95
pi = D('3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067982')

def sin(x):
    x %= 2*pi
    if x > pi: x-=2*pi
    term = s = x
    j=0
    while term:
        j += 2
        term *= -x*x/(j*(j+1))
        if abs(term)<D('1e-93'): break
        s += term
    return s

def elimination(A,y=None):
    # Solve a positive definite system and compute the determinant.
    n=len(A)
    if y is None: y=[D(0)]*n
    b=[row[:]+[v] for row,v in zip(A,y)]
    det=D(1)
    for j in range(n):
        d=b[j][j]
        assert d>0
        det *= d
        for i in range(j+1,n):
            a=b[i][j]/d
            for k in range(j+1,n+1):
                b[i][k]-=a*b[j][k]
    z=[D(0)]*n
    for i in range(n-1,-1,-1):
        z[i]=(b[i][n]-sum(b[i][k]*z[k] for k in range(i+1,n)))/b[i][i]
    return det,z

def gram_checks():
    count=0
    for num in [2,4,5,7,9]:
        t=D(num)/10
        @lru_cache(None)
        def c(k):
            return D(1) if k==0 else (-1)**k*sin(k*pi*t)/(k*pi*t)
        rho=[None]
        for j in range(1,18):
            H=[[c(abs(k-l)) for l in range(1,j)] for k in range(1,j)]
            _,z=elimination(H,[c(k) for k in range(1,j)])
            h=1-sum(z[k-1]*c(k) for k in range(1,j))
            v=c(j)-sum(z[k-1]*c(j-k) for k in range(1,j))
            rho.append(v/h)
            assert -1<rho[j]<0
        for m in range(1,10):
            values=[]
            for k in range(1,2*m+4):
                def moment(h):
                    return D(0) if h%k else c(abs(h)//k)
                G=[[moment(i-j)+moment(i+j) for j in range(m)] for i in range(m)]
                direct=elimination(G)[0]/2
                prediction=D(1)
                for j in range(1,(2*m-2)//k+1):
                    if k*j%2==0: prediction*=1+rho[j]
                    prediction*=(1-rho[j]**2)**(m-1-k*j//2)
                assert abs(direct/prediction-1)<D('1e-56'), (t,m,k)
                if m==3 and k%2==0:
                    assert abs(float(direct)*float(t)**3-law(k//2,float(t)))<1e-13
                values.append(direct)
                count+=1
            for k in range(1,2*m+2):
                if k<=2*m-2: assert values[k-1]<values[k+1]
                else: assert values[k-1]==values[k+1]==1
    print("Orthogonal gap determinant comparisons:",count)

def law(n,t):
    if not t: return 0
    z=math.pi*t
    u=math.sin(z)/z
    return t**3*(1 if n>=3 else (1-u)*(1 if n==2 else 1+u*math.cos(z)-2*u*u))

def fourier():
    # Independent exact Fourier check using the 576 terms of the U(4) Weyl density.
    def sign(p):
        return (-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
    coeff=Counter()
    for p in permutations(range(4)):
        for q in permutations(range(4)):
            coeff[tuple(a-b for a,b in zip(p,q))]+=sign(p)*sign(q)
    assert coeff[(0,0,0,0)]==24
    assert coeff[(3,-3,0,0)]==-2
    for n in [2,3,4]:
        got={}
        for a,v in coeff.items():
            if not v or not any(a):continue
            if all((a[0]+h)%(2*n)==0 for h in a[1:]):
                got[tuple((a[0]+h)//(2*n) for h in a[1:])]=v
        if n==2:
            assert len(got)==6 and all(sum(map(abs,r))==1 and v==4 for r,v in got.items())
        else: assert not got
    print("U(4) Fourier expansion checked")

def simulate():
    import numpy as np
    rng=np.random.default_rng(20261214)
    thresholds=np.array([.025,.05,.0625,.10])
    nobs=131072
    counts=np.zeros((4,len(thresholds)),dtype=int)
    for _ in range(nobs//1024):
        A=rng.normal(size=(1024,4,4))+1j*rng.normal(size=(1024,4,4))
        Q,R=np.linalg.qr(A)
        s=np.diagonal(R,axis1=1,axis2=2)
        U=Q*(s/np.abs(s))[:,None,:]
        x=np.angle(np.linalg.eigvals(U))/(2*np.pi)
        for i,y in enumerate((x,2*x,3*x,rng.random(size=x.shape))):
            delta=2*(y[:,0:1]+y[:,1:])-y.sum(axis=1,keepdims=True)
            dist=np.abs(delta-np.rint(delta)).min(axis=1)/4
            counts[i]+=(dist[:,None]>thresholds).sum(axis=0)
    theory=np.array([[law(i+1,1-8*r) for r in thresholds] for i in range(4)])
    print("Rows n=1,2,3,iid. Columns",thresholds)
    print("predicted\n",theory,"\nempirical\n",counts/nobs)
    print("max absolute error",np.max(np.abs(counts/nobs-theory)))

if __name__=='__main__':
    fourier()
    gram_checks()
    if '--simulate' in sys.argv: simulate()
