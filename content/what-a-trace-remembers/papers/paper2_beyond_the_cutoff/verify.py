"""Exact checks for hyperelliptic trace averages over F_3. Python 3.10+ and numpy.

Run: python verify.py --genus 7 --out trace_data.csv
Use --genus 4 for a quick test. This calculates all monic squarefree
polynomials from genus 1 up to the requested genus. No data downloads.
Polynomial coefficients are stored in ascending order, or encoded as
digits of a base-three integer (constant coefficient least significant).
"""
import argparse
import csv

from fractions import Fraction as Fr
from itertools import product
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
# S contains x, x-1, x-2, x^2+1, in that order.
S = [(0,1), (2,1), (1,1), (1,0,1)]
degs = tuple(len(p)-1 for p in S)
def enumerate_curves(g):
    m = 2*g+1
    ps = primes(max(g,2))
    good = squarefree(m,ps)
    code = np.zeros(q**m, dtype=np.int16)
    power = [None] + [np.zeros(q**m,dtype=np.int16) for _ in range(g)]
    for p in ps:
        d = len(p)-1
        v = values(p,m)
        if tuple(p) in S:
            code += (v+1)*3**S.index(tuple(p))
        for k in range(d,g+1,d):
            power[k] -= d*(v if (k//d)%2 else v*v)
    code = code[good]
    size = q**len(S)
    counts = np.bincount(code, minlength=size)
    # Reconstruct L_D(z) from the first g integer power sums and reciprocal
    # symmetry. Then extend by Newton's identities. No averaging formula here.
    totals = np.zeros((2*g+6,size), dtype=np.int64)
    power = [None]+[p[good] for p in power[1:]]
    for start in range(0,len(code),100000):
        sl = slice(start,start+100000)
        idx = code[sl]
        one = np.ones(len(idx), dtype=np.int64)
        a = [one] + [None]*(2*g)
        b = [None] + [p[sl].astype(np.int64) for p in power[1:]]
        for k in range(1,g+1):
            h = -sum(a[i]*b[k-i] for i in range(k))
            assert (h%k==0).all()
            a[k] = h//k
        for k in range(g+1,2*g+1):
            a[k] = a[2*g-k]*q**(k-g)
        for k in range(g+1,2*g+6):
            h = -sum(a[i]*b[k-i] for i in range(1,min(k,2*g+1)))
            if k<=2*g:
                h -= k*a[k]
            b.append(h)
        for k,y in enumerate(b[1:],1):
            assert max(abs(int(y.min())),abs(int(y.max()))) <= 2*g*q**(k/2)+1e-6
            np.add.at(totals[k],idx,y)
    return counts, totals


def factor(poly, step, c, inverse=False):
    """In place, multiply by (1-c*x^step) or its series inverse."""
    if inverse:
        for k in range(step,len(poly)):
            poly[k] += c*poly[k-step]
    else:
        for k in range(len(poly)-1,step-1,-1):
            poly[k] -= c*poly[k-step]

def kernel(pat, num):
    # Coefficients of C_S(x), up to and including x^num.
    p = [Fr(1)] + [Fr(0)]*num
    factor(p,2,Fr(1,q*q))
    factor(p,2,Fr(1,q),True)
    for d,v in zip(degs,pat):
        if v is None:
            continue
        p[0:] = [a*(1+Fr(1,q**d)) for a in p]
        factor(p,2*d,Fr(1,q**(2*d)))
        factor(p,2*d,Fr(1,q**(3*d)),True)
    return [a*Fr(q,q-1) for a in p]

def euler(pat):
    D = sum(d for d,v in zip(degs,pat) if v)
    h = [1]+[0]*D
    for d,v in zip(degs,pat):
        if v:
            factor(h,d,v)
    return h

def prediction(pat, low=-4, high=5):
    # Exact limit after multiplying the normalized trace by q^(j/2).
    h = euler(pat)
    D = len(h)-1
    p = kernel(pat,D-low)
    for d,v in zip(degs,pat):
        if v:
            factor(p,d,v)
            factor(p,d,Fr(v,q**d),True)
    return {j: -h[-1]*p[D-j] if j<=D else Fr(0) for j in range(low,high+1)}

def recover(marked, measured):
    """Use only known places (not their signs) and positive-j scaled means."""
    s = sum(d for d,x in zip(degs,marked) if x is not None)
    c = kernel(marked,s)
    D = max((j for j in range(1,s+1) if abs(measured[j]) > c[0]/2),default=0)
    if not D:
        return [1]
    sign = -1 if measured[D]>0 else 1
    arr = [Fr(1)]+[-measured[D-k]/(sign*c[0]) for k in range(1,D)]
    # Divide by C_S(x)/C_S(0).
    for k in range(1,D):
        arr[k] -= sum(c[i]/c[0]*arr[k-i] for i in range(1,k+1))
    h = [1]
    for k in range(1,D):
        v = sum(arr[k-i]*Fr(h[i],q**i) for i in range(k))
        h.append(round(v/(1-Fr(1,q**k))))
    return h+[sign]

def label(pat):
    return ''.join({None:'*',1:'+',-1:'-',0:'0'}[v] for v in pat)

def report(g,counts,totals,writer):
    extreme,exact,available = 0.,0,0
    examples = {}
    for pat in product([None,0,1,-1],repeat=len(S)):
        idx = [i for i in range(len(counts)) if all(s is None or s==x-1
               for s,x in zip(pat,digits(i,len(S))))]
        number = int(counts[idx].sum())
        if not number:
            continue
        theory = prediction(pat)
        obs = {}
        for j in range(max(-4,1-2*g),6):
            n = 2*g+j
            total = int(totals[n,idx].sum())
            obs[j] = Fr(total,number*q**g)
            err = float(abs(obs[j]-theory[j]))*q**(-j/2)
            extreme = max(extreme,err)
            writer.writerow([g,label(pat),number,j,n,total,str(obs[j]),str(theory[j]),
                            f'{float(obs[j])*q**(-j/2):.10f}',f'{float(theory[j])*q**(-j/2):.10f}',
                            f'{err:.10f}'])
        known = [None if v is None else 0 for v in pat]
        exact += int(recover(known,obs)==euler(pat))
        available += 1
        examples[label(pat)] = (number,obs,theory)
        if all(v is not None for v in pat[:3]):
            assert int(totals[1,idx].sum()) == -sum(pat[:3])*number
    print(f'g={g} curves={counts.sum()} recovered={exact}/{available} max_abs_err={extreme:.7f}',flush=True)
    if '++-*' in examples:
        number,o,p = examples['++-*']
        print(f'  ++-* count={number} means(j=2,3)={float(o[2])/q:.8f}, {float(o[3])/q**1.5:.8f}')
    return examples

def point_report(g,counts,totals,writer):
    """Group by point count and give the decoder only the three scaled means."""
    num_ok = 0
    for k in range(1,8):
        idx = [i for i in range(len(counts)) if 1+sum(digits(i,3))==k]
        number = int(counts[idx].sum())
        if not number:
            continue
        obs = [Fr(int(totals[2*g+j,idx].sum()),number*3**g) for j in range(1,4)]
        pats = [p+(None,) for p in product([-1,0,1],repeat=3) if 4+sum(p)==k]
        wt = [Fr(3,8)**(3-p.count(0))*Fr(1,4)**p.count(0) for p in pats]
        target = [sum(w*prediction(p)[j] for w,p in zip(wt,pats))/sum(wt) for j in range(1,4)]
        d0 = 3 if k%2 else 2
        assert target[d0-1] != 0 and 4-Fr(3,2)*target[d0-2]/target[d0-1]==k
        pred = decode_count(*obs)
        parity_est = round_with_parity(pred, abs(obs[-1])>1)
        correct = pred is not None and round(pred)==k
        num_ok += int(correct)
        writer.writerow([g,k,number,*map(str,obs),*map(str,target),float(pred) if pred is not None else '',
                         round(pred) if pred is not None else '',int(correct),parity_est,int(parity_est==k)])
    print(f'  point-count groups recovered={num_ok}/7',flush=True)

def decode_count(y1,y2,y3):
    hi,lo = (y3,y2) if abs(y3)>1 else (y2,y1)
    return 4-Fr(3,2)*lo/hi if hi else None


def round_with_parity(value, odd):
    # Nearest integer of the supplied parity. Break equal distances upward.
    if value is None:
        return None
    b = int(odd)
    return 2*((value-b+1)//2)+b

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--genus', type=int, choices=range(1,8), default=7)
    cli.add_argument('--out', type=Path, default=Path('trace_data.csv'))
    args = cli.parse_args()
    assert prediction((1,-1,None,0))==prediction((0,0,None,1))
    path2 = args.out.with_name("point_counts.csv")
    if path2.resolve() == args.out.resolve():
        cli.error("Please use another filename for the trace CSV.")
    with args.out.open("w",newline="",encoding="utf-8") as fp, path2.open("w",newline="",encoding="utf-8") as fp2:
        writer2 = csv.writer(fp2)
        writer2.writerow(["genus","points","count","Y1","Y2","Y3","limit1","limit2","limit3","estimate","rounded","correct","parity_rounded","parity_correct"])
        writer = csv.writer(fp)
        writer.writerow(['genus','pattern','count','j','n','sum_unnormalized','scaled_mean_exact',
                         'scaled_limit_exact','normalized_mean','normalized_limit','absolute_error'])
        for g in range(1,args.genus+1):
            counts,totals = enumerate_curves(g)
            report(g,counts,totals,writer)
            point_report(g,counts,totals,writer2)

if __name__=='__main__':
    main()
