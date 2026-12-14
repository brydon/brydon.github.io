from math import comb,factorial
from fractions import Fraction as F
from functools import lru_cache
def mul(A,B):
    return [sum(A[i]*B[k-i] for i in range(k+1)) for k in range(len(A))]
def linear(A,step,x,divide=False):
    out=A.copy()
    for i in range(step,len(A)):out[i]+=x*(out[i-step] if divide else A[i-step])
    return out
def row(q,d):
    M=[0]*(q+1)
    N=0
    for z in range(q-abs(d),-1,-2):
        D=q-z;u=(D+d)//2;v=D-u
        H=[F(1)]+[F(0)]*D
        for k in range(q+1):H=linear(H,2,F(-1,q*q))
        H=linear(H,2,F(1,q),True)
        for k in range(q):H=linear(H,2,F(1,q**3),True)
        for k in range(u):
            H=linear(linear(H,1,-1),1,F(1,q),True)
        for k in range(v):
            H=linear(linear(H,1,1),1,F(-1,q),True)
        w=comb(q,z)*comb(q-z,u)*q**D*2**z
        N+=w
        for k in range(D):M[D-k]+=(-1)**(u+1)*w*H[k]
    return [F(t,N) for t in M]
if __name__=='__main__':
    for q in [3,5,7,9,11,13,17,23]:
        r=[row(q,d) for d in range(q+1)]
        for j in sorted(set([1,3,q-2])):
            print(q,j,[round(float(s[j]),4) for s in r])
