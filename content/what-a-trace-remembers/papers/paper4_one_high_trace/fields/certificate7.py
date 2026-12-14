"""Conductor interval certificate over F7."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, isqrt
from collections import Counter
q=7
@lru_cache(None)
def C(n,k):
    return comb(n,k) if n>=k>=0 else 0
def pcount(n):return C(n+q-1,q-1)
@lru_cache(None)
def B(a,b,k):
    return sum((-1)**i*C(a,i)*C(b,k-i) for i in range(a+1))
@lru_cache(None)
def low_counts(d):
    # Only degrees 0,...,6. Each evaluation profile is used at all higher degrees.
    assert 0 <= d < q
    out=Counter()
    chi=[pow(i,(q-1)//2,q) for i in range(q)]
    for co in product(range(q),repeat=d):
        nz=pos=0
        for x in range(q):
            y=1
            for a in co:
                y=(y*x+a)%q
            nz += (y==0)
            pos += (chi[y]==1)
        out[nz,pos]+=1
    assert sum(out.values())==q**d
    return out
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
                for (zero,plus),num in low_counts(d).items():
                    for k in range(zero+1):
                        for l in range(plus+1):
                            b=z-k-l
                            out[zero+z-k,plus-l]+=num*mult*C(zero,k)*C(plus,l)*C(q-zero-plus,b)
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
def RR(m,n,a,z,t):
    nu=int((n+a)%2==0)
    h=(n+a-1-nu)//2
    l=m-z-t
    c=[G(nu,l-k)+(q**(h-k)*G(nu,l-2*h+k) if k<h else 0) for k in range(h+1)]
    if nu:
        for k in reversed(range(h)):
            c[k]+=c[k+1]
    return [sum(c[e+2*w]*Q(a,w) for w in range((h-e)//2+1))
            for e in range(h+1)]
@lru_cache(None)
def KK(m,n,r,a,z):
    v=[0]*(n+3*q)
    for k in range(min(z,r)+1):
        b=C(r,k)*C(q-r-a,z-k)
        if not b:continue
        u=r+z-2*k
        for t in range(q-a+1):
            s=RR(m,n,a,z,t)
            for l in range(min(t,u)+1):
                h=b*(-1)**t*C(u,l)*C(q-a-u,t-l)
                if not h:continue
                off=u+t-2*l-r
                for e in range(max(r,-off),len(s)-off):
                    v[e]+=h*s[e+off]
    return v
@lru_cache(None)
def conductor(m,n,r,p,z0,p0):
    # 2^q times (B) for the exact profile z0,p0 of the input polynomial.
    v=[0]*(n+3*q)
    for a in range(min(q-r,q-z0)+1):
        c=B(q-r-p,p,a)*2**z0*(-1)**a*B(a,q-z0-a,p0)
        if not c:continue
        for e,x in enumerate(KK(m,n,r,a,z0)):
            v[e]+=c*x
    return v
@lru_cache(None)
def coeff(g,delta,r,p):
    m=2*g+1
    n=2*g+5
    v=[0]*(n+3*q)
    for z in range(q-abs(delta)+1):
        if (q-z+delta)%2:continue
        for e,x in enumerate(conductor(m,n,r,p,z,(q-z+delta)//2)):
            v[e]+=x
    # Add an exact zero identity for one auxiliary family.
    if abs(delta)==6 and g in (11,12):
        a=(378 if g==12 else 112)*(1 if delta>0 else -1)
        for e,x in enumerate(conductor(17,n,r,p,1,6)):
            v[e]+=a*x
        if (r,p)==(1,6):v[17]-=a*2**q
    return v
@lru_cache(None)
def prime_weight(n):
    return q**n-sum(prime_weight(e) for e in range(1,n) if n%e==0)
def projective(g,delta):
    def c(r,p,e):return coeff(g,delta,r,p)[e]
    total=F(0)
    for D in range(4,g+22,2):
        for R in range(q+2):
            for P in range(q+2-R):
                M=q+1-R-P
                if P<=M:continue
                x=2*P*c(R,P-1,D)
                if R:x+=R*(c(R-1,P,D-1)-c(R-1,M,D-1))
                if M:x-=2*M*c(R,M-1,D)
                if x:total+=F(abs(x)*(D-2)*counts(D).get((R,P-1),0),2*P)
    return total
def enclosure(g,delta):
    n=2*g+5
    m=2*g+1
    N=sum(X for (r,p),X in counts(m).items() if 2*p+r-q==delta)
    assert N>0
    odd_error=sum(q**(n//t) for t in range(3,n+1,2) if n%t==0)
    center=coeff(g,delta,0,q)[0]*prime_weight(n)
    err=0
    for e in range(1,g+3*q):
        nu=int(e%2==0)
        for (r,p),count in counts(e).items():
            c=coeff(g,delta,r,p)[e]
            if not c:continue
            center-=c*nu*count
            err+=abs(c)*odd_error*count
    err+=projective(g,delta)*(1+isqrt(q**n))
    denom=2**q*q**g*N
    return -F(center,denom),F(err,denom)+F(odd_error,q**g)

# Exact offset-five dictionary. This is the formula in one.py.
def weight(q,d,z):
    return comb(q,z)*comb(q-z,(q-z+d)//2)*2**z*q**(q-z)
def constant(q):
    return F((q+1)**q,(q-1)*q**(q-1))
def P(q,d):
    return (q*q-2*q+2)*d*d-q*(q*q+q-1)
def value(q,d):
    # Y_{q-2}(d) divided by K(0), where d=K-q-1.
    if d<0:return -value(q,-d)
    if not d:return F(0)
    z=(1-d)%2
    w=weight(q,d,z)
    den=sum(weight(q,d,a) for a in range(z,q-d+1,2))
    s=(-1)**(1+(q-z+d)//2)
    return F(w*s,den)*(F(P(q,d),2*q*q) if z==0 else F(-(q-1)*d,q))
@lru_cache(None)
def table(q):
    C=constant(q)
    return {d: C*value(q,d) for d in range(-q,q+1)}
def gap(q):
    T=table(q)
    u=sorted((x,d) for d,x in T.items())
    return min((b-a,d,e) for (a,d),(b,e) in zip(u,u[1:]))
def decode(q,x):
    D=table(q)
    return min(D,key=lambda d:abs(D[d]-x))

@lru_cache(None)
def check(g,d):
    x,r=enclosure(g,d)
    y=table(q)[d]
    margins=[(abs(alt-y)/2-(x-y)*(1 if alt>y else -1)-r,dt)
             for dt,alt in table(q).items() if dt!=d]
    return min(margins),x,r
def tail(g=25):
    # Specialization of bounds.py at q=7.
    j=5
    n=2*g+j
    H=F(q,q-1)*F(2*q+2,q)**q
    b0=comb(g+q-1,q-1)
    b=H*b0*(q+1)*6*(q+5)**q/q**(2*g+1)
    w=F(isqrt(q*10**8),10000)
    D=2*(q+1)*b0*(28*g*g/w+2*(1-1/w)**(-q-1))
    t=w+F(1,10000)
    cost=[]
    for d in range(q+1):
        zs=range(q-d,-1,-2)
        size=sum(weight(q,d,z) for z in zs)
        v=sum(comb(q,z)*comb(q-z,(q-z+d)//2)*3**z*((2+t)/2)**(q-z) for z in zs)
        cost.append(v*q**q/size)
    E1=H*D*max(cost)/q**(g-j+1)
    E2=(2*g+1)*(F(3,q**g)+2*b*q**((j+1)//2))
    E3=F(2*g*n*q**((n+5)//6),q**g)
    return b,E1+E2+E3

if __name__=='__main__':
    b,E=tail()
    assert b<1 and 2*E<gap(q)[0]
    print('tail at genus 25:',float(E))
    print('minimum separation:',gap(q),float(gap(q)[0]))
    print('g  failed labels  worst labels  min signed margin  max absolute deviation')
    for g in range(6,25):
        rows={d:check(g,d) for d in range(-q,q+1)}
        worst=min((m[0],d,m[1]) for d,(m,x,r) in rows.items())
        bad=[d for d,(m,x,r) in rows.items() if m[0]<=0]
        dev=max(abs(x-table(q)[d])+r for d,(m,x,r) in rows.items())
        if g>=12:assert not bad and worst[0]>F(33,1000)
        print(g,bad,worst[1:],float(worst[0]),float(dev),flush=True)
