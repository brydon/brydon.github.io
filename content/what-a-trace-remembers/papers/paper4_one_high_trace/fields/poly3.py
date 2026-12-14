"""Finite-field utilities extracted from the original verify.py."""
from functools import lru_cache
from pathlib import Path
import numpy as np

q = 3

def digits(x, n):
    return [(x // q**i) % q for i in range(n)]

def table(n):
    return (np.arange(q**n)[:,None] // q**np.arange(n) % q).astype(np.int16)

def divides(f, p):
    a = list(f)
    d = len(p) - 1
    for i in range(len(a)-1, d-1, -1):
        c = a[i]
        for j in range(d):
            a[i-d+j] = (a[i-d+j] - c*p[j]) % q
    return not any(a[:d])

def primes(n):
    found = []
    for d in range(1, n+1):
        for k in range(q**d):
            p = digits(k,d) + [1]
            if not any(divides(p,r) for r in found if 2*(len(r)-1)<=d):
                found.append(p)
    return found

def monic(n):
    return np.column_stack((table(n), np.ones(q**n, dtype=np.int16)))

def squarefree(m, ps):
    mask = np.ones(q**m, dtype=bool)
    for p in ps:
        d = len(p)-1
        if 2*d>m:
            break
        h = np.convolve(p,p) % q
        # Erase every monic multiple of p^2.
        a = monic(m-2*d)
        mul = np.zeros((len(a),m+1),dtype=np.int16)
        for j,c in enumerate(h):
            if c:
                mul[:, j:j+a.shape[1]] += c*a
        mask[(mul[:,:m] % q) @ (q**np.arange(m))] = False
    assert mask.sum() == (q-1)*q**(m-1)
    return mask

@lru_cache(maxsize=9)
def add_table(d):
    # Add base-three digits in base five so there are no carries.
    x = (table(d) @ (5**np.arange(d))).astype(np.int32)
    trans = ((np.arange(5**d)[:,None]//(5**np.arange(d)) % 5 % 3)
             @ (3**np.arange(d))).astype(np.int16)
    return trans[x[:,None]+x[None,:]]

def values(p, m):
    """Legendre symbol (D/p) for all monic D of degree m, via residue tables."""
    d = len(p)-1
    Q = q**d
    weights = q**np.arange(d)
    # rows of R represent x^i mod p
    R = np.zeros((m+1,d), dtype=np.int16)
    R[0,0] = 1
    for i in range(m):
        R[i+1] = (np.r_[0,R[i,:-1]] - R[i,-1]*np.array(p[:-1])) % q
    low = table(d)
    sq = np.zeros((Q,2*d-1),dtype=np.int16)
    for i in range(d):
        sq[:,i:i+d] += low[:,i,None]*low
    chi = np.full(Q, -1, dtype=np.int8)
    chi[((sq @ R[:2*d-1]) % q) @ weights] = 1
    chi[0] = 0
    assert int(chi.sum()) == 0
    # For each high part translate the low d digits in the residue field.
    high = monic(m-d)
    shift = ((high @ R[d:]) % q) @ weights
    return chi[add_table(d)][shift,:].reshape(-1)
