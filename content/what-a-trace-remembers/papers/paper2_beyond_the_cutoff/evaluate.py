"""Frozen thresholds and metrics for two controls and two new tests."""
from fractions import Fraction as F
import csv
from pathlib import Path
from audit import counts
root=Path(__file__).resolve().parent
def read(name):
    with (root/name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
def decode(nums,q):
    low,mid,top=nums
    cut={3:F(1),5:F(324,311)}[q]
    parity=int(abs(top)>cut)
    a,b=(mid,top) if parity else (low,mid)
    v=q+1-F(q,q-1)*a/b
    return v,round(v),2*((v-parity+1)//2)+parity

def main():
    with (root/'out_of_sample.csv').open('w',newline='') as fp:
        wr=csv.writer(fp)
        wr.writerow(['q','genus','control','points','models','scaled_low','scaled_middle','scaled_high','estimate','nearest','parity_rule'])
        for q,g,control in [(3,6,True),(5,5,True),(3,8,False),(5,6,False)]:
            data=read(f'q{q}g{g}.csv')
            exact=counts(q,2*g+1)
            assert sum(exact.values())==(q-1)*q**(2*g)
            if control:
                orig={int(r['points']):r for r in read('point_counts.csv' if q==3 else 'five_counts.csv') if int(r['genus'])==g}
            n1=n2=0
            mx=F(0)
            for row in data:
                k,N,*sums=map(int,row.values())
                assert exact[k]==N
                ys=[F(v,N*q**g) for v in sums]
                if control:
                    assert ys==[F(orig[k][f'Y{j}']) for j in range(q-2,q+1)]
                if not control:
                    prime=17 if q==5 else 19
                    assert (sums[-1]-N*(q+1-k))%prime==0
                val,a,b=decode(ys,q)
                n1+=int(a==k)
                n2+=int(b==k)
                mx=max(mx,abs(val-k))
                wr.writerow([q,g,int(control),k,N,*map(str,ys),float(val),a,b])
            print(q,g,n1,n2,float(mx))
if __name__=='__main__':
    main()
