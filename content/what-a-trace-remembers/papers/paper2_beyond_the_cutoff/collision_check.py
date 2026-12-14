"""Verify the F_3 twist by mapping to smooth models of genera g+1 and g-1."""
import csv
import sys
from pathlib import Path
from fractions import Fraction
from itertools import product
import numpy as np

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root))
import verify as v

v.S = [(0, 1), (2, 1), (1, 0, 1), (2, 1, 1)]
with (root / 'trace_data.csv').open(encoding='utf-8') as f:
    original = {(int(r['genus']), r['pattern']):int(r['count']) for r in csv.DictReader(f)}

orig = ['+-*0','00*+']
trans = [(-1,-1,0),(0,0,-1)]
def ind(signs):
    return sum((s+1)*3**j for j,s in enumerate(signs))

pieces = {}
for h in range(1, 8):
    cnt, tot = v.enumerate_curves(h)
    for name,t in zip(orig,trans):
        for g,X in [(h-1,[0]),(h+1,[-1,1])]:
            if not 1<=g<=6:
                continue
            indxs=[ind(t+(s,)) for s in X]
            pieces[g,name,h] = (int(cnt[indxs].sum()), int(tot[2*g+3,indxs].sum()))
for g in range(2,7):
    for name in orig:
        a,t=pieces[g,name,g+1]
        if g==1:
            b,u=original[g,name]-a,0
        else:
            b,u=pieces[g,name,g-1]
        assert a+b==original[g,name]
        rat=Fraction(t+u,(a+b)*3**(g+1))
        with (root/'twisted.csv').open() as tf:
            row=next(r for r in csv.DictReader(tf) if int(r["g"])==g and r["pattern"]=="AB"[orig.index(name)])
            assert (a,t,b,u)==tuple(int(row[x]) for x in ("count_up","sum_up","count_down","sum_down"))
            assert rat==Fraction(row["scaled_mean"])
        print(g,name,(a,b),t,u,rat,float(rat))
