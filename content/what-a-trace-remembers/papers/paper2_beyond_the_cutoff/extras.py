"""Additional finite checks for the low moments, variance, twists and tensor example."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from math import gcd
import csv

root=Path(__file__).resolve().parent
def read(name):
    with (root/name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
V=read("variance.csv")
high=0
for r in V:
    n=int(r['n'])
    g=int(r['g'])
    u=g-1
    B=(81*9**u-40*u+15+64*(-1)**u)//160
    A=(B+u*u-1)//2
    assert (A,B)==(int(r['count_A']),int(r['count_B']))
    for name in "AB":
        count,s,q=(int(r[k+'_'+name]) for k in ("count","sum","squares"))
        assert F(q*count-s*s,3**n*count**2)==F(r["var_"+name])
    assert F(r['var_A'])-F(r['var_B'])==F(r['diff'])
    if n==1:
        assert int(r["sum_A"])==0
        assert int(r["sum_B"])==u*(u*u-4)//3-u%2
        assert 2*int(r["squares_A"])==int(r["squares_B"])
    else:
        high+=1
        assert F(r['diff'])!=0
assert high==30
assert all({-1,1}=={1 if F(r['diff'])>0 else -1 for r in V if int(r['offset'])==j} for j in range(1,6))
print("6 pairs of exact low moments and 30 high variance differences checked")
T=read("twisted.csv")
assert len(T)==12
for r in T:
    g=int(r["g"])
    a,b,c,d=(int(r[k]) for k in ("count_up","sum_up","count_down","sum_down"))
    assert a+c==int(next(y['count_'+r['pattern']] for y in V if int(y['g'])==g))
    value=F(b+d,(a+c)*3**(g+1))
    assert F(r["scaled_mean"])==value
    assert ('A' if value < F(-160,81) else 'B')==r["pattern"]==r["decoded"]
print("12 twist means and labels checked")

def det(M):
    if len(M)==1:
        return M[0][0]
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in M[1:]]) for j,x in enumerate(M[0]))
G=[[-11,-135],[9,-2]]
for c in (1,3):
    Frob=[[34,-9*c],[9//c,34]]
    M=[[Frob[i//2][j//2]*(i%2==j%2)-G[j%2][i%2]*(i//2==j//2) for j in range(4)] for i in range(4)]
    minors=[1]
    for k in range(1,5):
        ids=list(combinations(range(4),k))
        minors.append(gcd(*(det([[M[i][j] for j in cols] for i in rows]) for cols in ids for rows in ids)))
    def ord3(n):
        assert n>0
        a=0
        while n%3==0:
            a+=1
            n//=3
        return a
    exps=[ord3(y//x) for x,y in zip(minors,minors[1:])]
    assert exps==([2,2,2,2] if c==1 else [1,1,3,3])
    value=sum(F(1,3**a) for a in exps)
    assert value==(F(4,9) if c==1 else F(20,27))
    print("conductor",c,"minor gcds",minors[1:],"3-exponents",exps,"value",value)
a,b=1,0
for n in range(1,1001):
    a,b=34*a-9*b,9*a+34*b
    assert gcd(a-1,b)==gcd(a-1,b//3)
print("1000 point-group comparisons checked")
