"""Exact five-qubit step via the Galois action on the old four-site spectrum.
Use 64-bit Python 3.10+ with NumPy. Keep assertions enabled."""
import numpy as np
from math import prod,lcm
from itertools import product
fac=[1,2,4,8,3,6,12]
def ham(c):
    h=np.zeros((16,16),np.int64)
    for i in range(16):
        for j,f in enumerate(fac):
            h[i,i^f]=c[j]
            h[i,i]+=c[7+j]*(-1)**((i&f).bit_count())
    return h
def char(h,p):
    a=np.eye(16,dtype=np.int64)
    h=h%p
    coeff=[1]
    for i in range(1,17):
        a=(a@h)%p
        u=(-int(np.trace(a))*pow(i,-1,p))%p
        a.flat[::17]+=u
        coeff.append(u)
    assert not (a%p).any()
    return coeff[::-1]
# Polynomials are in ascending order.
def trim(a):
    while a and not a[-1]:a.pop()
    return a
def rem(f,g,p):
    a=f[:]
    inv=pow(g[-1],-1,p)
    while len(a)>=len(g):
        y=a[-1]*inv%p
        j=len(a)-len(g)
        for i,b in enumerate(g):a[i+j]=(a[i+j]-b*y)%p
        trim(a)
    return a
def gd(a,b,p):
    while b:a,b=b,rem(a,b,p)
    return len(a)-1
def power(x,p,f):
    y=[1]
    for bit in bin(p)[2:]:
        for a in ([y,x] if bit=='1' else [y]):
            z=[0]*(len(y)+len(a)-1)
            for i,u in enumerate(y):
                for j,v in enumerate(a):z[i+j]=(z[i+j]+u*v)%p
            y=rem(trim(z),f,p)
    return y
def shape(h,p):
    f=char(h,p)
    if gd(f,trim([j*f[j]%p for j in range(1,17)]),p):return []
    x=[0,1]
    parts=[]
    for k in range(1,9):
        x=power(x,p,f)
        v=x+[0,0]
        v[1]=(v[1]-1)%p
        r=gd(f,trim(v),p)-sum(a for a in parts if k%a==0)
        assert r%k==0
        parts.extend([k]*(r//k))
    if sum(parts)<16:parts.append(16-sum(parts))
    return parts
def roots(f,p):
    x=np.arange(p,dtype=np.int64)
    v=0
    for a in f[::-1]:v=(v*x+a)%p
    return list(map(int,np.flatnonzero(v==0)))
def reduce_mod(a,p):
    a=np.array(a,dtype=np.int64)%p
    piv=[]
    for j in range(a.shape[1]):
        i=len(piv)
        nz=np.flatnonzero(a[i:,j])
        if not len(nz):continue
        k=i+nz[0]
        a[[k,i]]=a[[i,k]]
        a[i]=a[i]*pow(int(a[i,j]),-1,p)%p
        v=a[:,j:j+1].copy()
        v[i]=0
        a=(a-v*a[i])%p
        piv.append(j)
    return a,piv
def full(a,p):
    for i in range(len(a)):
        nz=np.flatnonzero(a[i:,i])
        if not len(nz):return False
        k=i+nz[0]
        a[[i,k]]=a[[k,i]]
        ix=i+nz[1:]
        v=(a[i,i:]*pow(int(a[i,i]),-1,p))%p
        if len(ix):a[ix,i:]=(a[ix,i:]-a[ix,i:i+1]*v)%p
    return True
def mac(forms,p):
    d=len(forms)-1
    stride=[prod(range(2,j+2)) for j in range(d)]
    marks=np.array([sum(stride[j] for j in range(d) if k>>j&1) for k in range(2**d)])
    sz=prod(range(1,d+2))
    a=np.zeros((sz,sz),np.int64)
    for j,ex in enumerate(product(*(range(i+1) for i in range(d)))):
        offset=sum(t*u for t,u in zip(stride,ex))
        a[j*(d+1):(j+1)*(d+1),marks+offset]=forms
    return full(a,p)
def tensor(r):
    return np.array([prod(t for j,t in enumerate(r) if (i>>j)&1) for i in range(16)],np.int64)
def witness(h,p,s):
    f=char(h,p)
    assert gd(f,char(h+s*np.eye(16,dtype=np.int64),p),p)==0
    assert gd(f,[j*f[j]%p for j in range(1,17)],p)==0
    values=roots(f,p)[:6]
    assert len(values)==6
    print('roots',values,flush=True)
    v=[];aug=[];cols=[]
    x,y=tensor([1,2,3,4]),tensor([5,6,7,8])
    assert x@y%p
    for t in values:
        a,piv=reduce_mod(h-t*np.eye(16,dtype=np.int64),p)
        assert len(piv)==15
        k=next(j for j in range(16) if j not in piv)
        u=np.zeros(16,np.int64)
        u[k]=1
        u[piv]=-a[:,k][:15]%p
        assert not ((h@u-t*u)%p).any()
        g=(t+s)*np.eye(16,dtype=np.int64)-h
        r,ip=reduce_mod(np.column_stack((g,u[np.arange(16)^8])),p)
        assert ip==list(range(16))
        m=r[:,-1]
        assert not ((g@m-u[np.arange(16)^8])%p).any()
        v.append(u)
        aug.append(np.r_[u,m])
        cols.append([x@u*(y@u)%p,x@u*(y@m)%p,x@m*(y@u)%p])
    assert len(reduce_mod(cols,p)[1])==3
    assert mac(v[:5],p)
    print('Rank three and order 120 passed',flush=True)
    assert mac(aug,p)
    print('Order 720 passed',flush=True)


if __name__=='__main__':
    assert __debug__
    c=[10,64,35,98,34,47,63,80,78,91,37,35,93,52]
    h=ham(c)
    for p,ans in [(29,[1,15]),(31,[16]),(37,[1,2,13]),(101,[1,1,1,1,1,1,10])]:
        typ=shape(h,p)
        print(p,typ)
        assert typ and (ans is None or ans==typ)
    witness(h,101,2)
