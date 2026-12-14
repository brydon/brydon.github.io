"""Four-qubit extension certificate. Run with python -B check_four.py."""
from itertools import combinations,product
from math import prod
P=257
def reduce_matrix(rows):
    a=[r[:] for r in rows]
    n=len(a[0])
    piv=[]
    for j in range(n):
        i=len(piv)
        k=next((k for k in range(i,len(a)) if a[k][j]),None)
        if k is None:continue
        piv.append(j)
        a[i],a[k]=a[k],a[i]
        c=pow(a[i][j],-1,P)
        a[i]=[x*c%P for x in a[i]]
        for k in range(len(a)):
            if k!=i and a[k][j]:
                c=a[k][j]
                a[k]=[(x-c*y)%P for x,y in zip(a[k],a[i])]
    return a,piv
def full(rows):
    for i in range(len(rows)):
        k=next((k for k in range(i,len(rows)) if rows[k][i]),None)
        if k is None:return False
        rows[i],rows[k]=rows[k],rows[i]
        inv=pow(rows[i][i],-1,P)
        r=rows[i]
        for j in range(i+1,len(rows)):
            a=rows[j]
            if a[i]:
                c=a[i]*inv%P
                for k in range(i+1,len(r)):a[k]=(a[k]-c*r[k])%P
    return True
def dot(u,v):return sum(a*b for a,b in zip(u,v))%P
def op(h,v):return [dot(r,v) for r in h]
def ham(c):
    h=[[0]*8 for i in range(8)]
    for i in range(8):
        for j,f in enumerate([1,2,4,3,6]):
            h[i][i^f]=c[j]
            h[i][i]=(h[i][i]+c[5+j]*(-1)**bin(i&f).count('1'))%P
    return h
def find_basis(h):
    spectrum={}
    for t in range(P):
        a,piv=reduce_matrix([[(z-t*(i==j))%P for j,z in enumerate(r)] for i,r in enumerate(h)])
        if len(piv)==8:continue
        if len(piv)<7:return {}
        missing=next(j for j in range(8) if j not in piv)
        v=[0]*8
        v[missing]=1
        for i,j in enumerate(piv):v[j]=-a[i][missing]%P
        assert op(h,v)==[t*x%P for x in v]
        spectrum[t]=v
    return spectrum
def resultant(forms):
    # Position j records the exponent of the second homogeneous coordinate.
    # The first homogeneous coordinate fills its complementary degree.
    n=len(forms)-1
    size=prod(range(1,n+2))
    stride=[prod(range(2,j+2)) for j in range(n)]
    marks=[sum(stride[j] for j in range(n) if (k>>j)&1) for k in range(2**n)]
    rows=[]
    for ex in product(*(range(j+1) for j in range(n))):
        offset=sum(a*b for a,b in zip(stride,ex))
        for form in forms:
            row=[0]*size
            for k,x in zip(marks,form):row[offset+k]=x
            rows.append(row)
    return full(rows)
def tensor(v):
    return [prod(t for j,t in enumerate(v) if (i>>j)&1)%P for i in range(8)]
def check(c):
    h=ham(c)
    eig=find_basis(h)
    if len(eig)!=8:return False
    v=list(eig.values())
    if not all(resultant(f) for f in combinations(v,4)):return False
    print('70 product tests passed, eigenvalues',list(eig),flush=True)
    for s in [2]:
        if any((t+s)%P in eig for t in eig):continue
        m=[]
        for t,u in eig.items():
            b=[u[i^4] for i in range(8)]
            a,piv=reduce_matrix([[((t+s)*(i==j)-z)%P for j,z in enumerate(r)]+[b[i]] for i,r in enumerate(h)])
            assert piv==list(range(8))
            w=[r[8] for r in a]
            assert [((t+s)*x-y)%P for x,y in zip(w,op(h,w))]==b
            m.append(w)
        x=tensor([1,2,3])
        y=tensor([4,5,6])
        assert dot(x,y)!=0
        # Left eigenvectors differ from transposes by nonzero row factors.
        # For a symmetric H the other Sylvester solution is -M transposed.
        triples=[[dot(x,u)*dot(y,u)%P,dot(x,u)*dot(y,w)%P,dot(x,w)*dot(y,u)%P] for u,w in zip(v,m)]
        if len(reduce_matrix(triples)[1])<3:continue
        ff=[u+w for u,w in zip(v,m)]
        if all(resultant(f) for f in combinations(ff,5)):
            print('56 augmented product tests passed. Rank of [A C D] is 3.')
            return True
    return False
if __name__=='__main__':
    if not check([113,73,32,33,176,147,211,64,46,149]):
        raise ArithmeticError('Certificate failed')
