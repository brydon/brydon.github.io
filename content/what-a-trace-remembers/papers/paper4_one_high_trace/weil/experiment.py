"""Even finite Weil Galerkin experiment. Python 3.10+, standard library only.
Arbitrary decimal precision. Checks residuals and an independent matrix value.
This is floating-point evidence, not interval arithmetic.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction
from math import comb
from time import perf_counter
import sys
def atan(x):
    k=0; t=x; total=x
    while True:
        k+=2; t*=-x*x; y=total+t/(k+1)
        if total==y:return y
        total=y
def init(p):
    global prec,pi,lp,bs,fac
    prec=p
    getcontext().prec=p
    pi=16*atan(D(1)/5)-4*atan(D(1)/239)
    lp=pi.ln()
    B=[Fraction(1)]
    for n in range(2,2*(p//2+10)+1,2):
        B.append((Fraction(n+1,2)-sum(comb(n+1,2*k)*a for k,a in enumerate(B)))/(n+1))
    bs=[D(x.numerator)/x.denominator for x in B]
    fac=[1]
    for n in range(1,2*len(bs)+1):fac.append(n*fac[-1])
def sc(x):
    x=(x-(x/(2*pi)).to_integral_value()*2*pi)/8
    s=x; a=x; b=-x*x; k=1
    while True:
        a=a*b/((k+1)*(k+2));k+=2
        t=s+a
        if t==s:break
        s=t
    c=(1-s*s).sqrt()
    for _ in range(3):s,c=2*s*c,1-2*s*s
    return s,c
def mul(x,y):
    a,b=x;c,d=y
    return a*c-b*d,a*d+b*c
def psi(w):
    """Real and imaginary digamma and real trigamma at z=1/4-iw/2."""
    M=max(prec,int(2*w)+1);x=D(M)+D('.25');y=-w/2
    d=x*x+y*y
    u=(x/d,-y/d)
    a=d.ln()/2-u[0]/2
    b=atan(y/x)-u[1]/2
    v=w2=mul(u,u)
    c=u[0]+w2[0]/2
    for k,h in enumerate(bs[1:],1):
        z=h/(2*k)
        a-=z*v[0];b-=z*v[1]
        c+=h*(v[0]*u[0]-v[1]*u[1])
        if abs(v[0]*z)+abs(v[1]*z)<D(10)**(-prec-2):break
        v=mul(v,w2)
    for j in range(M):
        x-=1; d=1/(x*x+y*y)
        a-=x*d;b+=y*d;c+=(x*x-y*y)*d*d
    return a,b,c
def primes(c):
    out=[]
    for p in range(2,c+1):
        if any(p%d==0 for d in range(2,p)):continue
        m=p
        while m<=c:
            out.append((D(m).ln(),-2*D(p).ln()/D(m).sqrt()))
            m*=p
    return out
def matrix(c,N):
    """Matrix in unnormalized cosine basis. W_s = W(sin(wx)), W_l = W((L-x)cos(wx))."""
    L=D(c).ln(); w=[i*(2*pi/L) for i in range(N+1)]
    W_s=[]; W_l=[]
    pole=2*(2-D(c).sqrt()-1/D(c).sqrt())
    A=primes(c)
    tail=[]; v=1/D(c).sqrt();r=D('.5')
    while v>D(10)**(-prec):
        tail.append((r,2*v));v/=c*c;r+=2
    for t in w:
        T=t*t
        a,b,g=psi(t)
        d=1/(T+D('.25'))
        S=b+pole*t*d
        H=L*(a-lp)+g/2+pole*(T-D('.25'))*d*d
        for r,p in tail:
            x=r*r; d=p/(x+T)
            S+=t*d
            H-=(x-T)*d/(x+T)
        for x,p in A:
            s,k=sc(t*x)
            S+=p*s
            H+=p*(L-x)*k
        W_s.append(S); W_l.append(H)
    R=[[None]*(N+1) for _ in w]
    for i,t in enumerate(w):
        R[i][i]=(W_l[i]-W_s[i]/t)/2 if i else W_l[i]
        for j in range(i):
            u=w[j]
            R[i][j]=R[j][i]=(-1)**(i+j)*(u*W_s[j]-t*W_s[i])/(t*t-u*u)
    return R,w,[L]+[L/2]*N
def factor(R,weight,shift=D(0)):
    """LDL^T without pivoting. Returns lower triangle and diagonal."""
    L=[]; H=[];diag=[]
    for i,row in enumerate(R):
        l=[];h=[]
        for j in range(i):
            x=row[j]-sum(a*b for a,b in zip(h,L[j]))
            h.append(x);l.append(x/diag[j])
        diag.append(row[i]-weight[i]*shift-sum(a*b for a,b in zip(h,l)))
        L.append(l);H.append(h)
    return L,diag
def solve(ld,rhs):
    L,d=ld; y=[]
    for i,row in enumerate(L):y.append(rhs[i]-sum(a*b for a,b in zip(row,y)))
    for i in reversed(range(len(d))):
        y[i]=y[i]/d[i]-sum(y[j]*L[j][i] for j in range(i+1,len(d)))
    return y
def ground(R,wt):
    ld=factor(R,wt)
    assert min(ld[1])>0
    x=[D(1)]+[D(0)]*(len(R)-1)
    strict='--strict' in sys.argv
    for k in range(100):
        y=solve(ld,[a*b for a,b in zip(wt,x)])
        e=1/y[0];x=[v*e for v in y]
        norm=sum(t*z*z for t,z in zip(wt,x))
        resid=max(abs(sum(a*b for a,b in zip(row,x))-t*z*e) for row,t,z in zip(R,wt,x))/abs(e)
        if resid<D('1e-26')*(e if strict else 1):break
    assert resid<D('1e-23')*(e if strict else 1),(resid,e)
    # There is one eigenvalue below twice the reported estimate.
    assert sum(v<0 for v in factor(R,wt,2*e)[1])==1
    return x,e,norm,resid,k+1,ld
def dual_norm(t,w,wt,ld):
    # Norm ||A^-1 u|| for A the matrix in orthonormal coordinates
    # and u the corresponding real evaluation vector at t.
    x=2*t*sc(t*wt[0]/2)[0]
    d=solve(ld,[x*(-1)**k/(t*t-a*a) for k,a in enumerate(w)])
    return sum(a*b*b for a,b in zip(wt,d)).sqrt()
def zetaprep():
    M=prec
    return [(D(i).ln(),1/D(i).sqrt()) for i in range(1,M+1)]
def zeta(t,A):
    """Euler-Maclaurin at 1/2+it."""
    M=len(A);a=b=D(0)
    for x,y in A[:-1]:
        s,c=sc(t*x);a+=c*y;b-=s*y
    x,y=A[-1];s,c=sc(t*x)
    h=D('.5')
    d=M/(t*t+h*h)
    u,v=h-h*d,-t*d
    r=(h,t)
    for k,g in enumerate(bs[1:],1):
        d=g/(fac[2*k]*M**(2*k-1))
        u+=d*r[0];v+=d*r[1]
        if abs(d*r[0])+abs(d*r[1])<D(10)**(-prec-2):break
        r=mul(r,mul((2*k-h,t),(2*k+h,t)))
    return a+y*(u*c+v*s),b+y*(v*c-u*s)
def zero(start,A):
    t=D(start); u=t+D('1e-8')
    f=zeta(t,A)
    for _ in range(18):
        g=zeta(u,A)
        if abs(g[0])+abs(g[1])<D(10)**(8-prec):return u
        t,u,f=u,u-g[0]*(u-t)/(g[0]-f[0]),g
    raise ArithmeticError(g)
def measure(t,x,w,eps,L,norm):
    # F(t) = 2 t sin(Lt/2) times the rational function below.
    co=[(-1)**j*a for j,a in enumerate(x)]
    def terms(v):
        a=b=D(0)
        for z,s in zip(co,w):
            d=1/(v*v-s*s);a+=z*d;b-=2*v*z*d*d
        return a,b
    y,z=terms(t)
    root=t
    for i in range(4):
        a,b=terms(root);root-=a/b
    assert abs(terms(root)[0])<D(10)**(8-prec)
    factor=2*t*sc(L*t/2)[0]
    mass=2*(y*factor)**2/(eps*norm)
    ratio=(root-t)/eps
    slope=z*factor/norm.sqrt()
    integral=sum(a*a*L/(2 if j else 1)/(s*s-root*root) for j,(a,s) in enumerate(zip(x,w)))/norm
    other=integral-mass/(t*t-root*root)
    return ratio,ratio.log10(),mass,slope,integral,other
def control():
    # Groskin, arXiv:2607.02828 v3 section 2.3, c=13,N=4.
    R,w,wt=matrix(13,4)
    a=D('.25')
    x=[0,D(2),-1,0,3]
    # Impose vanishing at endpoints and imaginary frequency i/2.
    x[1]=(2-a*(x[2]/(a+w[2]**2)+x[4]/(a+w[4]**2)))/(1-a/(a+w[1]**2))
    x[0]=x[1]-2
    x=[v/wt[0].sqrt() for v in x]
    val=sum(a*b*z for a,row in zip(x,R) for b,z in zip(x,row))
    assert abs(val-D('0.049968414571096979730'))<D('1e-20'),(val,x)
    print('control',format(val,'.23f'),flush=True)
def run(p,pairs):
    start=perf_counter()
    init(p);control()
    A=zetaprep()
    zeros=[zero(a,A) for a in ('14.13472514','21.02203964','25.01085758')]
    print('precision',p,'zeros',[format(t,'.34f') for t in zeros],flush=True)
    print('c N epsilon relative_residual iterations sec  (shift/epsilon log10(ratio) sample_mass slope integral other) x 3',flush=True)
    for c,N in pairs:
        R,w,wt=matrix(c,N)
        x,e,norm,resid,nit,ld=ground(R,wt)
        if '--dual' in sys.argv:
            print('dual',c,N,*[format(dual_norm(t,w,wt,ld),'.10E') for t in zeros],flush=True)
        result=[measure(t,x,w,e,wt[0],norm) for t in zeros]
        print(c,N,format(e,'.14E'),format(resid,'.3E'),nit,round(perf_counter()-start,2),*[' '.join(format(v,'.13E') for v in z) for z in result],flush=True)
if __name__=='__main__':
    p=int(sys.argv[1]) if len(sys.argv)>1 else 120
    pairs=[tuple(map(int,a.split(','))) for a in sys.argv[2:] if not a.startswith('--')] or [(13,32),(13,64),(17,64),(19,90)]
    run(p,pairs)
