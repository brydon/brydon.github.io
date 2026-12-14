"""Rational upper bounds for the single-average theorem. No third-party imports."""
from one import table,gap
from fractions import Fraction as F
from math import comb,isqrt,log10,ceil
from limits import row
from one import constant,weight
def grouped(q,t):
    terms=[]
    for d in range(q+1):
        zs=range(q-d,-1,-2)
        size=sum(weight(q,d,z) for z in zs)
        cost=sum(comb(q,z)*comb(q-z,(q-z+d)//2)*3**z*((2+t)/2)**(q-z) for z in zs)
        terms.append(cost*q**q/size)
    return max(terms)
def error(q,g):
    assert g>=q>=3
    j=q-2
    n=2*g+j
    H=F(q,q-1)*F(2*q+2,q)**q
    B=comb(g+q-1,q-1)
    b=H*B*(q+1)*6*(q+5)**q/q**(2*g+1)
    w=F(isqrt(q*10**8),10000)
    tail=2*(1-1/w)**(-q-1)
    D=2*(q+1)*B*((28*g*g/w if q>=7 else 72*g*g)+tail)
    t=w+F(1,10000)
    cost=grouped(q,t) if q in (7,9) else (5+t)**q
    E1=H*D*cost/q**(g-j+1)
    E2=(2*g+1)*(F(3,q**g)+2*b*q**((j+1)//2))
    E3=F(2*g*n*q**((n+5)//6),q**g)
    return b,E1+E2+E3
def prime_power(q):
    p=next((k for k in range(2,isqrt(q)+1) if q%k==0),q)
    while q%p==0:q//=p
    return q==1
if __name__=='__main__':
    for q in range(3,400,2):
        if not prime_power(q):continue
        gapval=gap(q)[0]
        assert gapval>0 and len(set(table(q).values()))==2*q+1
        if q<=25:
            for d in range(-q,q+1):
                assert table(q)[d]==constant(q)*row(q,d)[q-2]
        if q<7:
            g=33 if q==3 else 35
            b,e=error(q,g)
            assert b<1 and 2*e<gapval
            print(q,g,float(e))
            continue
        b,e=error(q,(7*q+1)//2)
        assert b<1 and 2*e<gapval
        lo,hi=q-1,(7*q+1)//2
        while lo+1<hi:
            g=(lo+hi)//2
            u,v=error(q,g)
            if u<1 and 2*v<gapval:hi=g
            else:lo=g
        g=hi
        print('q=%d  gap=%.6g  valid from g=%d  bound at ceil(7q/2) <= 10^%d'%(q,float(gapval),g,ceil(log10(e.numerator)-log10(e.denominator))))
    print('All finite comparisons passed.')
