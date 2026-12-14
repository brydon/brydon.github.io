"""Additional check over F_5 for genera 1 to 5. Run separately with verify.py beside it.

Reuses polynomial utilities and the Newton step. When 5 does not divide
2g+1 we take only polynomials with zero subleading coefficient and give
each weight 5. Translation x -> x+c changes that coefficient by (2g+1)c.
Every orbit then has a unique representative and the curve is unchanged.
"""
from pathlib import Path
import numpy as np
from fractions import Fraction as F
from math import factorial
import csv
import verify as v

q = 5

def conditioned_monic(n, penult):
    if penult is None:
        return v.monic(n)
    a = np.empty((q**(n-1), n+1),np.int16)
    a[:,:-2] = v.table(n-1)
    a[:,-2] = penult
    a[:,-1] = 1
    return a

def mask_sf(m, ps, reduce):
    length = m-int(reduce)
    good = np.ones(q**length,bool)
    for p in ps:
        d = len(p)-1
        h = np.convolve(p,p) % q
        a = conditioned_monic(m-2*d, int(-h[-2])%q if reduce else None)
        mul = np.zeros((len(a),m+1),dtype=np.int16)
        for j,c in enumerate(h):
            if c:
                mul[:,j:j+a.shape[1]] += c*a
        if reduce:
            assert not np.any(mul[:,-2]%q)
        good[(mul[:,:length]%q)@(q**np.arange(length))] = False
    assert int(good.sum())==(q-1)*q**(length-1)
    return good

def averages(g):
    m = 2*g+1
    reduce = m%q!=0
    mult = q if reduce else 1
    ps = v.primes(g)
    good = mask_sf(m,ps,reduce)
    arr = [None]+[np.zeros(len(good),np.int16) for _ in range(g)]
    for d in range(1,g+1):
        Q = q**d
        w = q**np.arange(d)
        high = conditioned_monic(m-d,0 if reduce else None)
        low = v.table(d)
        sq = np.zeros((Q,2*d-1),np.int16)
        for i in range(d):
            sq[:,i:i+d] += low[:,i,None]*low
        # A carry-free lookup for digitwise addition in (F_5)^d.
        base = 2*q-1
        ind = (low @ (base**np.arange(d))).astype(np.int32)
        decode = ((np.arange(base**d)[:,None]//(base**np.arange(d)) % base % q) @ w).astype(np.int16)
        add = decode[ind[:,None]+ind[None,:]]
        for p in ps:
            if len(p)!=d+1:
                continue
            r = np.zeros((m+1,d),np.int16)
            r[0,0]=1
            for k in range(m):
                r[k+1]=(np.r_[0,r[k,:-1]]-r[k,-1]*np.array(p[:-1]))%q
            chi = np.full(Q,-1,np.int8)
            chi[((sq @ r[:2*d-1])%q)@w] = 1
            chi[0]=0
            assert int(chi.sum())==0
            shift = ((high @ r[d:])%q) @ w
            syms = chi[add][shift,:].reshape(-1)
            for k in range(d,g+1,d):
                arr[k] -= d*(syms if k//d%2 else syms*syms)
    result = np.zeros((4,2*q+2),np.int64)
    for i in range(0,len(good),100000):
        chunk = slice(i,i+100000)
        b = [None]+[u[chunk][good[chunk]].astype(np.int64) for u in arr[1:]]
        label = q+1-b[1]
        np.add.at(result[0],label,mult)
        a=[np.ones(len(label),np.int64)]+[None]*(2*g)
        for k in range(1,g+1):
            h=-sum(a[j]*b[k-j] for j in range(k))
            assert (h%k==0).all()
            a[k] = h//k
            a[2*g-k]=a[k]*q**(g-k)
        a[2*g]=a[0]*q**g
        for k in range(g+1,2*g+q+1):
            h=-sum(a[j]*b[k-j] for j in range(1,min(k,2*g+1)))
            if k<=2*g:
                h-=k*a[k]
            b.append(h)
        for j in range(1,4):
            np.add.at(result[j],label,mult*b[2*g+q-3+j])
    assert result[0].sum()==(q-1)*q**(2*g)
    return result

def expected_lead(K):
    delta=K-q-1
    result = F(0)
    mass = F(0)
    for D in range(abs(delta),q+1,2):
        nplus=(D+delta)//2
        nminus=D-nplus
        ways=factorial(q)//(factorial(q-D)*factorial(nplus)*factorial(nminus))
        p=ways*F(1,q+1)**(q-D)*F(q,2*(q+1))**D
        mass+=p
        result=p*(-1)**(nplus+1)*F(q+1,q)**q*F(q,q-1)
    return result/mass


def round_with_parity(value, odd):
    # Nearest integer of the supplied parity. Break equal distances upward.
    if value is None:
        return None
    b = int(odd)
    return 2*((value-b+1)//2)+b

def main():
    v.q=q
    assert q==5
    minimum=min(abs(expected_lead(k)) for k in range(1,2*q+2,2))
    print("F_5 threshold",minimum/2)
    with Path('five_counts.csv').open('w',newline='',encoding='utf-8') as fp:
        csvout=csv.writer(fp)
        csvout.writerow(['genus','points','count','Y3','Y4','Y5','limiting_lead','estimate','rounded','correct','parity_rounded','parity_correct'])
        for g in range(1,6):
            result=averages(g)
            nsuccess=0
            estimates=[]
            for k in range(1,2*q+2):
                num=int(result[0,k])
                if not num:
                    continue
                obs=[F(int(t),num*q**g) for t in result[1:,k]]
                lo,hi=obs[1:] if abs(obs[-1])>minimum/2 else obs[:2]
                val=q+1-F(q,q-1)*lo/hi if hi else None
                parity_est=round_with_parity(val, abs(obs[-1])>minimum/2)
                right=val is not None and round(val)==k
                nsuccess+=int(right)
                estimates.append(round(float(val),4) if hi else None)
                csvout.writerow([g,k,num,*map(str,obs),str(expected_lead(k)),float(val) if hi else '',
                                 round(val) if hi else '',int(right),parity_est,int(parity_est==k)])
            fp.flush()
            print(g, result[0].sum(), nsuccess, estimates,flush=True)

if __name__=='__main__':
    main()
