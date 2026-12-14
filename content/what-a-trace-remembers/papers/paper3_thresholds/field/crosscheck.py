"""Check projective powers against formulas that cannot access that free degree."""
from exact import load_kernels,total,group_size,read,F
def main():
    data=load_kernels(['constant.csv','small.csv','mid.csv','high.csv'])
    count=0; largest=0
    for (f,R,b),vals in sorted(data.items()):
        if R==0 or f<4:continue
        h=(f+R-2)//2
        small={k:v for k,v in data.items() if k[0]<f}
        N=group_size(h,b,R-1)
        assert N>0
        for n in range(2,2*f-4):
            # The degree outside the rational factors is at most floor((n+4)/2).
            measured=total(h,b,n,small,R-1)
            assert measured==N*vals[n],(f,R,b,n,measured,N*vals[n])
            count+=1
            if f==14:largest+=1
    print('Strictly smaller free-degree checks',count,'including',largest,'at free degree 14')
    known={(int(r['genus']),int(r['K']),j):F(r['Y'+str(j)]) for r in read('exact_means.csv') for j in range(3,6)}
    n=0
    for r in read('bridge.csv'):
        g,K,j=[int(r[x]) for x in ('genus','label','offset')]
        if g<=10:
            assert abs(known[g,K,j]-F(r['midpoint']))<=F(r['radius'])
            n+=1
    print('Exact means in bridge intervals',n)
    assert n==165
if __name__=='__main__':main()
