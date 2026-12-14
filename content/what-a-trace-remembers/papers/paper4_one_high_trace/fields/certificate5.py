"""Conductor interval certificate over F5."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, isqrt
from collections import Counter
q=5
@lru_cache(None)
def C(n,k):
    return comb(n,k) if n>=k>=0 else 0
def pcount(n):return C(n+q-1,q-1)
@lru_cache(None)
def B(a,b,k):
    return sum((-1)**i*C(a,i)*C(b,k-i) for i in range(a+1))
@lru_cache(None)
def counts(e):
    # Model counts by number r of rational zeros and number p of split linear places.
    out=Counter()
    for i in range(e//2+1):
        d=e-2*i
        for z in range(min(i,q)+1):
            mult=(-1)**z*(pcount(i-z)-q*pcount(i-z-1))
            if d>=q-z:
                for r in range(z,q+1):
                    for p in range(q-r+1):
                        out[r,p]+=mult*C(q,z)*C(q-z,r-z)*C(q-r,p)*((q-1)//2)**(q-r)*q**(d-q+z)
            else:
                for co in product(range(q),repeat=d):
                    m=Counter(pow((x**d+sum(a*x**k for k,a in enumerate(co)))%q,(q-1)//2,q) for x in range(q))
                    for k in range(m[0]+1):
                        for l in range(m[1]+1):
                            b=z-k-l
                            out[m[0]+z-k,m[1]-l]+=mult*C(m[0],k)*C(m[1],l)*C(m[q-1],b)
    out={k:m for k,m in out.items() if m}
    assert min(out.values())>0 and sum(out.values())==q**e-(q**(e-1) if e>=2 else 0)
    return out
@lru_cache(None)
def Q(a,t):
    return sum((-1)**i*C(a,i)*q**(t-i) for i in range(min(a,t)+1))
@lru_cache(None)
def G(nu,k):
    def H(l):return 0 if l<0 or l%2 else pcount(l//2)-q*pcount(l//2-1)
    return H(k)-nu*H(k-1)
@lru_cache(None)
def R(g,j,a,z,t):
    n=2*g+j
    nu=int((n+a)%2==0)
    h=(n+a-1-nu)//2
    l=2*g+1-z-t
    c=[G(nu,l-k)+(q**(h-k)*G(nu,l-2*h+k) if k<h else 0) for k in range(h+1)]
    if nu:
        for k in reversed(range(h)):
            c[k]+=c[k+1]
    return [sum(c[e+2*w]*Q(a,w) for w in range((h-e)//2+1))
            for e in range(h+1)]
@lru_cache(None)
def K(g,j,r,a,z):
    v=[0]*(g+3*q)
    for k in range(min(z,r)+1):
        b=C(r,k)*C(q-r-a,z-k)
        if not b:continue
        u=r+z-2*k
        for t in range(q-a+1):
            s=R(g,j,a,z,t)
            for l in range(min(t,u)+1):
                h=b*(-1)**t*C(u,l)*C(q-a-u,t-l)
                if not h:continue
                off=u+t-2*l-r
                for e in range(max(r,-off),len(s)-off):
                    v[e]+=h*s[e+off]
    return v
@lru_cache(None)
def coeff(g,j,delta,r,p):
    v=[0]*(g+3*q)
    for a in range(q-r+1):
        c=B(q-r-p,p,a)
        if not c:continue
        for z in range(q-a+1):
            if (q-z+delta)%2: continue
            b=c*2**z*(-1)**a*B(a,q-z-a,(q-z+delta)//2)
            if not b: continue
            t=K(g,j,r,a,z)
            for e,k in enumerate(t):
                v[e]+=b*k
    return v
@lru_cache(None)
def prime_weight(n):
    return q**n-sum(prime_weight(e) for e in range(1,n) if n%e==0)
def enclosure(g,j,delta):
    n=2*g+j
    m=2*g+1
    N=sum(X for (r,p),X in counts(m).items() if 2*p+r-q==delta)
    even=int(n%2==0)
    odd_error=sum(q**(n//t) for t in range(3,n+1,2) if n%t==0)
    center=coeff(g,j,delta,0,q)[0]*prime_weight(n)
    err=0
    for e in range(1,g+3*q):
        nu=int(e%2==0)
        h2=e-1-nu
        for (r,p),count in counts(e).items():
            c=coeff(g,j,delta,r,p)[e]
            if not c:continue
            center-=c*(nu+even*q**(n//2))*count
            err+=abs(c)*(even*e+odd_error)*count
            err+=abs(c)*h2*(1+isqrt(q**n))*count
    denom=2**q*q**g*N
    value=-F(center,denom)-q**(j//2)*even
    radius=F(err,denom)+F(odd_error+even*m,q**g)
    return value,radius
def check(g,d):
    X=[enclosure(g,j,d) for j in (3,4,5)]
    y,z=X[-1][:2]
    if d%2:
        ok=abs(y)-z>F(324,311)
        x,y=X[1],X[2]
    else:
        ok=abs(y)+z<F(324,311)
        x,y=X[0],X[1]
    if abs(y[0])<=y[1]: ok=False
    dev=max(abs(F(q,q-1)*(x[0]+s*x[1])/(y[0]+t*y[1])+d) for s,t in product((-1,1),repeat=2)) if ok else 99999
    return dev,X
def tail(g=35):
    m=2*g+1
    L=5*6**5*4**4
    D=384*C(g+4,4)*((2*g+9)*32*(4*g+21)+100)
    b=F(L*781*192*C(m+4,4),5**m)
    # Round down the exponent in the denominator of the last term.
    return F(625*L*D,5**g)+120*g*(F(3,5**g)+2*b)+F(m,5**g)+F(5,4*5**((g-5)//3))

if __name__=='__main__':
    assert tail()<F(28,1000)
    print('Tail at g=35:',float(tail()))
    for g in range(13,35):
        err=max(check(g,d)[0] for d in range(-5,6))
        assert err < F(366,1000)
        print(g, float(err))
