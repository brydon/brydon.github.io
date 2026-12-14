"""Independent checks of the published CSV tables. Python standard library."""
import csv
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
from functools import lru_cache

HERE=Path(__file__).resolve().parent

def rows(name):
    with (HERE/name).open(encoding="utf8") as stream:
        return list(csv.DictReader(stream))

def mu_weight(q,d,k):
    # For a prescribed set of k distinct linear factors, and no other
    # linear factors, sum mu(h) in degree d. The generating function is
    # (-u)^k (1-qu)/(1-u)^q.
    def c(i):
        return comb(i+q-1,q-1) if i>=0 else 0
    return (-1)**k*(c(d-k)-q*c(d-k-1))

@lru_cache(None)
def rational_values(q,b):
    # For monic residual polynomial B of degree b >= q use independent
    # evaluations. Lower degrees are enumerated without a sieve.
    squares={x*x%q for x in range(q)}
    def chi(x):
        return 0 if x%q==0 else (1 if x%q in squares else -1)
    for_vals=[]
    for coeff in product(range(q),repeat=min(b,q)):
        if b>=q:
            values=coeff
        else:
            values=[x**b+sum(c*x**i for i,c in enumerate(coeff)) for x in range(q)]
        for_vals.append(tuple(map(chi,values)))
    return for_vals

def counts(q,m):
    # 1_squarefree(f) = sum_{h^2 | f} mu(h). In f=h^2 B, h only
    # changes the contribution of roots it has on the base field.
    out=Counter()
    for d in range(m//2+1):
        b=m-2*d
        for keep in product([0,1],repeat=q):
            weight=mu_weight(q,d,q-sum(keep))*q**max(0,b-q)
            if not weight: continue
            for v in rational_values(q,b):
                K=q+1+sum(i*j for i,j in zip(keep,v))
                out[K]+=weight
    return {k:n for k,n in out.items() if n}

def check_counts(q,name):
    cases=rows(name)
    for g in sorted(set(int(r['genus']) for r in cases)):
        data={int(r['points']):r for r in cases if int(r['genus'])==g}
        assert counts(q,2*g+1)=={k:int(v['count']) for k,v in data.items()}
        for k,r in data.items():
            for j in [q-2,q-1,q]:
                field=f'Y{j}'
                assert Fraction(r[field])==(-1)**j*Fraction(data[2*q+2-k][field])
            u,v,w=[Fraction(r[f'Y{j}']) for j in [q-2,q-1,q]]
            odd=abs(w)>(1 if q==3 else Fraction(324,311))
            lo,hi=(v,w) if odd else (u,v)
            if hi:
                raw=q+1-Fraction(q,q-1)*lo/hi
                assert round(raw)==int(r['rounded'])
                b=int(r['parity_rounded'])
                assert b%2==int(odd) and abs(b-raw)<=1
        print(f'q={q} g={g} groups={len(data)} ordinary={sum(int(r["correct"]) for r in data.values())} parity={sum(int(r["parity_correct"]) for r in data.values())}')

def check_traces():
    table=rows("trace_data.csv")
    ix={(int(r["genus"]),r["pattern"],int(r["j"])):r for r in table}
    for (g,pat,j),r in ix.items():
        assert Fraction(r["scaled_mean_exact"])==Fraction(int(r["sum_unnormalized"]),int(r["count"])*3**g)
        for i,c in enumerate(pat):
            if c!='*': continue
            children=[ix.get((g,pat[:i]+v+pat[i+1:],j)) for v in "0+-"]
            for field in ["count","sum_unnormalized"]:
                assert int(r[field])==sum(int(t[field]) for t in children if t)
            if all(children):
                Q = 3 if i < 3 else 9
                avg=sum(w*Fraction(t["scaled_limit_exact"]) for w,t in zip([2,Q,Q],children))/(2*(Q+1))
                assert Fraction(r["scaled_limit_exact"])==avg
    print("Checked trace rows",len(ix))
    # Empirical mixed moments reconstructed solely from point-count groups.
    for j in [-3,-1,1,3]:
        den=2*3**14
        numerator=sum((4-int(r["points"]))*Fraction(r[f'Y{j}'])*int(r["count"])
            for r in rows("point_counts.csv") if r["genus"]=="7") if j>0 else None
        cov=sum(-sum({"-":-1,"+":1,"0":0}[x] for x in p[:3])*int(r["sum_unnormalized"])
            for (g,p,k),r in ix.items() if g==7 and p[3]=="*" and "*" not in p[:3] and j==k)
        if numerator is not None: assert numerator*3**7==cov
        print("mixed moment",j, float(Fraction(cov,den*3**((15+j)//2))))

if __name__=="__main__":
    check_counts(3,"point_counts.csv")
    check_counts(5,"five_counts.csv")
    check_traces()
