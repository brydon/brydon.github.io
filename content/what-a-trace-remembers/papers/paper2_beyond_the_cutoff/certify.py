"""Finite part of the q=3 genus certificate. Run beside verify.py."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, isqrt
import numpy as np
from verify import primes, squarefree, values, S

patterns = list(product((-1,0,1), repeat=3))
masks = range(8)
pc = [bin(i).count('1') for i in masks]
sub = [[a for a in masks if not (a & ~b)] for b in masks]
zeros = [sum(1<<i for i,x in enumerate(p) if not x) for p in patterns]
def symbol(p, A):
    v = 1
    for i, x in enumerate(p):
        if A >> i & 1:
            v *= x
    return v
chars = [[symbol(p,A) for A in masks] for p in patterns]

@lru_cache(None)
def counts(e):
    # Squarefree inclusion-exclusion. Over F3 the symbol is the value mod 3.
    N = [0]*27
    for i in range(e//2+1):
        d = e-2*i
        for Z in masks:
            z = pc[Z]
            if i < z: continue
            w = (-1)**z*(comb(i-z+2,2)-3*comb(i-z+1,2))
            if d >= 3:
                for p in range(27):
                    if Z & ~zeros[p] == 0:
                        N[p] += w*3**(d-3+z)
            else:
                for b in product(range(3), repeat=d):
                    v = [0 if Z>>x&1 else
                         (1+x**d+sum(b[k]*x**k for k in range(d)))%3-1
                         for x in range(3)]
                    N[patterns.index(tuple(v))] += w
    assert min(N)>=0 and sum(N)==3**e-(3**(e-1) if e>=2 else 0)
    return N

def traces(e):
    # Unnormalized projective-curve power sums on squarefree J of degree e.
    h = (e-1)//2
    primes_h = primes(h)
    good = squarefree(e, primes(e//2))
    codes = sum((values(p,e)[good].astype(np.int64)+1)*3**(2-i)
                for i,p in enumerate(S[:3]))
    assert np.bincount(codes,minlength=27).tolist()==counts(e)
    one = np.ones(len(codes), dtype=np.int64)
    B = [None]+[-(e%2==0)*one for _ in range(h)]
    for p in primes_h:
        d = len(p)-1
        chi = values(p,e)[good].astype(np.int64)
        for t in range(d,h+1,d):
            B[t] -= d*chi**(1 if (t//d)%2 else 2)
    C = [one]
    for t in range(1,h+1):
        y = -sum(C[i]*B[t-i] for i in range(t))
        assert (y%t==0).all()
        C.append(y//t)
    for t in range(h+1,2*h+1):
        C.append(3**(t-h)*C[2*h-t])
    for t in range(h+1,24):
        y = -sum(C[i]*B[t-i] for i in range(1,min(2*h,t-1)+1))
        if t<=2*h: y -= t*C[t]
        B.append(y)
    out = {}
    for t in range(9,24):
        assert abs(B[t]).max()<=2*h*(1+isqrt(3**t))
        y = np.zeros(27,dtype=np.int64)
        np.add.at(y,codes,B[t])
        out[t] = y.tolist()
    return out

small = {e:traces(e) for e in range(3,12)}

@lru_cache(None)
def count_w(a,t):
    return sum((-1)**i*comb(a,i)*3**(t-i) for i in range(min(a,t)+1))

@lru_cache(None)
def G(nu,k):
    def H(l):
        return 0 if l<0 or l%2 else comb(l//2+2,2)-3*comb(l//2+1,2)
    return H(k)-nu*H(k-1)

@lru_cache(None)
def R(g,j,a,z,t):
    n = 2*g+j
    nu = int((n+a)%2==0)
    h = (n+a-1-nu)//2
    r = 2*g+1-z-t
    C = [G(nu,r-k)+(3**(h-k)*G(nu,r-2*h+k) if k<h else 0)
         for k in range(h+1)]
    if nu:
        for k in reversed(range(h)):
            C[k] += C[k+1]
    return [sum(C[l+2*w]*count_w(a,w) for w in range((h-l)//2+1))
            for l in range(h+1)]

def coeff(g,j,delta):
    # Return eight times the coefficient c for each kernel type.
    table = [[0]*27 for _ in range(g+9)]
    for p in range(27):
        if sum(patterns[p])!=delta: continue
        Z = zeros[p]
        z = pc[Z]
        for A in sub[7^Z]:
            for T in sub[7^A]:
                v = R(g,j,pc[A],z,pc[T])
                mult = (-1)**pc[T]*chars[p][A]*2**z
                for i in range(27):
                    coeff = mult*chars[i][A]
                    if not coeff: continue
                    off = pc[zeros[i]^Z^T]-pc[zeros[i]]
                    for e in range(max(0,-off),len(v)-off):
                        table[e][i] += coeff*v[e+off]
    return table

@lru_cache(None)
def prime_weight(n):
    return 3**n-sum(prime_weight(e) for e in range(1,n) if n%e==0)

def enclosure(g,j,delta):
    n = 2*g+j
    m = 2*g+1
    N = sum(X for X,p in zip(counts(m),patterns) if sum(p)==delta)
    even = int(n%2==0)
    odd_error = sum(3**(n//t) for t in range(3,n+1,2) if n%t==0)
    c = coeff(g,j,delta)
    center = c[0][26]*prime_weight(n)
    err = 0
    for e,row in enumerate(c[1:],1):
        nu = int(e%2==0)
        h2 = e-1-nu
        exact = e<=11 and n<=23
        for i,count in enumerate(counts(e)):
            if not count or not row[i]: continue
            center -= row[i]*(nu+even*3**(n//2))*count
            err += abs(row[i])*(even*e+odd_error)*count
            if exact and h2:
                center -= row[i]*small[e][n][i]
            else:
                err += abs(row[i])*h2*(1+isqrt(3**n))*count
    value = -F(center,8*3**g*N)-3**(j//2)*even
    radius = F(err,8*3**g*N)+F(odd_error+even*m,3**g)
    return value,radius

def check(g,delta):
    a,b,c = (enclosure(g,j,delta) for j in (1,2,3))
    if delta%2:
        assert abs(c[0])-c[1]>1, (g,delta,c)
        x,y = b,c
    else:
        assert abs(c[0])+c[1]<1, (g,delta,c)
        x,y = a,b
    assert abs(y[0])>y[1]
    dev = max(abs(F(3,2)*(x[0]+s*x[1])/(y[0]+t*y[1])+delta)
              for s,t in product((-1,1),repeat=2))
    assert dev<F(459,1000), (g,delta,a,b,c,dev)
    return dev


if __name__=='__main__':
    for g in range(4,33):
        err = max(check(g,d) for d in range(-3,4))
        print(g, float(err))
