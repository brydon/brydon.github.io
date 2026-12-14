"""Certify both endpoints of every interval, with strict margins against all rivals."""
from one import table,gap
from fractions import Fraction as F
from pathlib import Path
import csv
root=Path(__file__).resolve().parent
def read(f):
    with (root/f).open(encoding="utf-8-sig") as fp:return list(csv.DictReader(fp))
def check(q):
    threshold=3 if q==3 else 4
    last=32 if q==3 else 34
    T=table(q)
    results={}
    def add(g,d,x,r=0):
        if g<threshold-1:return
        assert r>=0
        # The signed distance to the nearest decision boundary within the target cell.
        margin=min((1 if t>T[d] else -1)*((t+T[d])/2-x)-r for l,t in T.items() if l!=d)
        row=results.setdefault(g,{})
        assert d not in row
        row[d]=(margin,abs(x-T[d])+r)
    if q==3:
        for row in read('point_counts.csv'):
            add(int(row['genus']),int(row['points'])-4,F(row['Y1']))
        for row in read('q3g8.csv'):
            k,N,y,*_=map(int,row.values());add(8,k-4,F(y,N*3**8))
        for row in read('intervals.csv'):
            if row['j']=='1' and int(row['g'])>8:
                add(int(row['g']),int(row['K'])-4,F(row['center_exact']),F(row['radius_exact']))
    else:
        for row in read('exact_means.csv'):
            add(int(row['genus']),int(row['K'])-6,F(row['Y3']))
        for row in read('bridge.csv'):
            if row['offset']=='3' and int(row['genus'])>=11:
                add(int(row['genus']),int(row['label'])-6,F(row['midpoint']),F(row['radius']))
        from certificate5 import enclosure
        for g in range(13,35):
            for d in range(-5,6):add(g,d,*enclosure(g,3,d))
    assert set(results)==set(range(threshold-1,last+1))
    margins=[]
    for g in sorted(results):
        labels=results[g]
        assert set(labels)==set(T)
        failures=sorted(d+q+1 for d,(m,b) in labels.items() if m<0)
        assert all(m for m,b in labels.values())
        if g<threshold:
            assert failures==([2,6] if q==3 else [3,5,7,9])
            print('q',q,'preceding genus',g,'wrong labels',failures)
        else:
            assert not failures
            margins.extend((m,g,d+q+1) for d,(m,b) in labels.items())
    m,g,K=min(margins)
    print('q',q,'gap',float(gap(q)[0]),'through genus',last,'tested cells',len(margins),
          'min margin',float(m),'at genus',g,'K',K)
if __name__=='__main__':
    for q in (3,5):check(q)
