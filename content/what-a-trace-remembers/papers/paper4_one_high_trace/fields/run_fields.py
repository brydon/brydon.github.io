from one import *
from pathlib import Path
from collections import Counter
import csv
root=Path(__file__).resolve().parent
def read(path):
    with path.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def direct():
    with (root/'direct_means.csv').open('w',newline='') as fp:
        w=csv.writer(fp);w.writerow('q genus count K scaled_mean one_trace original parity'.split())
        for path in sorted((root/'direct').glob('q*g*.csv'),key=lambda p:(len(p.name),p.name)):
            q,g=map(int,path.stem[1:].split('g'))
            samples=read(path)
            assert sum(int(r['count']) for r in samples)==(q-1)*q**(2*g)
            if (q,g)==(5,5):
                assert samples==read(root/'control5.csv')
            T=table(q)
            cut=min(F(weight(q,d,0),sum(weight(q,d,z) for z in range(0,q-d+1,2)))*constant(q) for d in range(1,q+1,2))/2
            yes=[0]*3; largest=0
            for row,other in zip(samples,samples[::-1]):
                K,N,l,m,t=map(int,row.values())
                assert list(map(int,other.values()))==[2*q+2-K,N,-l,m,-t]
                if not N:continue
                odd=abs(t)>cut*N*q**g
                scaled=F(l,N*q**g)
                guesses=[decode(q,scaled)+q+1]
                assert sum(abs(scaled-z)==abs(scaled-T[guesses[0]-q-1]) for z in T.values())==1
                largest=max(largest,abs(scaled-T[K-q-1]))
                lo,hi=(m,t) if odd else (l,m)
                v=q+1-F(q*lo,(q-1)*hi) if hi else None
                guesses += [round(v),2*((v-int(odd)+1)//2)+int(odd)] if hi else [None,None]
                yes=[c+int(n==K) for n,c in zip(guesses,yes)]
                w.writerow([q,g,N,K,scaled,*guesses])
            print(q,g,'models',(q-1)*q**(2*g),'scores',yes, 'labels',len(samples),'max deviation',float(largest))
if __name__=='__main__':direct()
