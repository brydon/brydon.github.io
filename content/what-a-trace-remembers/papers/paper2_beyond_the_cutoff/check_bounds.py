"""Compare the certificate to the original and fresh data; bound the analytic tail."""
from math import comb
from fractions import Fraction as F
import csv
from pathlib import Path
from certify import enclosure,check
from functools import lru_cache
root=Path(__file__).resolve().parent
cached=lru_cache(None)(enclosure)
def read(name):
    with (root/name).open(encoding="utf8") as f:
        return list(csv.DictReader(f))
def compare(g,k,values):
    for j,y in enumerate(values,1):
        center,error=cached(g,j,k-4)
        assert abs(y-center)<=error,(g,k,j,y,center,error)
count=0
for r in read("point_counts.csv"):
    g,k=int(r["genus"]),int(r["points"])
    if g<4:continue
    compare(g,k,[F(r[f"Y{j}"]) for j in range(1,4)])
    count+=3
for r in read("q3g8.csv"):
    k,N,*s=map(int,r.values())
    compare(8,k,[F(y,N*3**8) for y in s])
    count+=3
print("Direct scaled means lying within the certificate:",count)
assert count==105
with (root/"intervals.csv").open("w",newline="") as fp:
    wr=csv.writer(fp)
    wr.writerow(["g","K","j","center_exact","radius_exact","error_estimate_upper_exact"])
    worst=F(0)
    for g in range(4,33):
        for k in range(1,8):
            err=check(g,k-4)
            worst=max(worst,err)
            for j in range(1,4):
                mid,rad=cached(g,j,k-4)
                wr.writerow([g,k,j,str(mid),str(rad),str(err)])
    print("Largest ratio error bound for 4 to 32:",float(worst))
    assert worst<F(459,1000)
# Every term decreases past 33 by monotonicity of g^k / 3^g, k<=4,
# and of 3^(-(g-3)/3). The endpoint exponent is integral.
g=33
m=2*g+1
D=64*comb(g+2,2)*((2*g+5)*(18*g+77)+100)
b=F(96*64*416*comb(m+2,2),3**m)
U=F(55296*D,3**g)+13*g*(F(3,3**g)+2*b)+F(m,3**g)+F(3,2*3**10)
print("Tail error bound at 33:",float(U))
assert U<F(1811,100000) and F(34,33)**4<3
ratio=F(9,2)*F(1,50)/(F(32,13)-F(1,50))
assert ratio<F(37,1000)
print("Tail ratio error:",float(ratio))
