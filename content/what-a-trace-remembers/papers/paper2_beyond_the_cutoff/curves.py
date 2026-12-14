"""Find and certify three elliptic curves over F_1237 using only Python 3."""
from math import isqrt

p = 1237
assert all(p % k for k in range(2, isqrt(p)+1))
leg = [-1] * p
for u in range(1, p):
    leg[u*u % p] = 1
leg[0] = 0
cube = [x*x*x % p for x in range(p)]

def trace(a, b):
    return -sum(leg[(c + a*x + b) % p] for x,c in enumerate(cube))

# Coefficients in increasing order. [] represents zero.
def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a

def P(*coeffs):
    return trim([u % p for u in coeffs])

def add(*terms):
    a = [0]*max(map(len, terms))
    for term in terms:
        for j, u in enumerate(term):
            a[j] += u
    return P(*a)

def scale(c, a):
    return P(*(c*u for u in a))

def mul(*terms):
    v = [1]
    for term in terms:
        if not term:
            return []
        z = [0]*(len(v)+len(term)-1)
        for i,c in enumerate(v):
            if c:
                for j,d in enumerate(term):
                    z[i+j] += c*d
        v = P(*z)
    return v

def rem(a, b):
    a = a.copy()
    inv = pow(b[-1], -1, p)
    while len(a) >= len(b):
        lead = a[-1]*inv % p
        offset = len(a)-len(b)
        for j,c in enumerate(b):
            a[offset+j] = (a[offset+j] - lead*c) % p
        trim(a)
    return a

def modpow(a, n, b):
    v = [1]
    while n:
        if n & 1:
            v = rem(mul(v,a), b)
        n //= 2
        if n:
            a = rem(mul(a,a), b)
    return v

def division(a, b, n):
    # d_i=psi_i for odd i, and psi_i/(2y) for even i.
    d3 = P(-a*a,12*b,6*a,0,3)
    if n == 3:
        return d3
    assert n == 9
    f = P(b,a,0,1)
    d4 = scale(2,P(-8*b*b-a**3,-4*a*b,-5*a*a,20*b,5*a,0,1))
    yy4 = scale(16,mul(f,f))
    d5 = add(mul(yy4,d4),scale(-1,mul(d3,d3,d3)))
    d6 = mul(d3,add(d5,scale(-1,mul(d4,d4))))
    d9 = add(mul(yy4,d6,d4,d4,d4),scale(-1,mul(d3,d5,d5,d5)))
    assert len(d9) == 41 and d9[-1] == 9 and not rem(d9,d3)
    return d9

def scalar(a,b,n):
    """Test Frob = [-2] on E[n] by checking both point coordinates."""
    m = division(a,b,n)
    x, f, h = [0,1], P(b,a,0,1), P(a,0,3)
    xp = modpow(x,p,m)
    # x^p = h^2/(4 f) - 2 x
    if rem(add(scale(4,mul(f,add(xp,scale(2,x)))),scale(-1,mul(h,h))),m):
        return False
    # y^p/y = 1 - h (x - x^p)/(2 f)
    quotient = modpow(f,(p-1)//2,m)
    diff = add(scale(2,mul(f,add(quotient,[-1]))),mul(h,add(x,scale(-1,xp))))
    return not rem(diff,m)

def search():
    nonsquare = leg.index(-1)
    want = {(68,True),(68,False),(-13,True)}
    def candidates():
        for a in range(1,p):
            yield a,0
            if (68,True) not in want:
                break
        # Models with j not 0,1728 and their quadratic twists.
        for k in range(1,p-1):
            a,b = 3*k % p, 2*k % p
            yield a,b
            yield a*nonsquare**2 % p,b*nonsquare**3 % p

    for a,b in candidates():
        t = trace(a,b)
        if t not in (68,-13) or not scalar(a,b,3):
            continue
        ok = scalar(a,b,9)
        if (t,ok) in want:
            print(a,b,t,ok,'j',1728*4*a**3*pow(4*a**3+27*b*b,-1,p)%p,flush=True)
            want.remove((t,ok))
        if not want:
            return
    raise AssertionError('Missing candidates')

def certify():
    for name,a,b,t,j,ok in (
        ("E1",2,0,68,491,True),
        ("E3",908,193,68,302,False),
        ("E*",314,1034,-13,1099,True)
    ):
        disc = (4*a**3 + 27*b**2) % p
        assert disc and 1728*4*a**3*pow(disc,-1,p)%p == j
        assert trace(a,b)==t and scalar(a,b,3) and scalar(a,b,9)==ok
        # Second construction: the roots of d9 outside d3 are exactly
        # those with d3(x([3]P)) = 0. Clear the denominator in d3.
        d3 = division(a,b,3)
        y2 = P(b,a,0,1)
        w = mul(d3,d3)
        h = P(a,0,3)
        v = add(mul(P(0,1),w),scale(-8,mul(y2,h,d3)),scale(64,mul(y2,y2,y2)))
        composition = add(scale(3,mul(v,v,v,v)),scale(6*a,mul(v,v,w,w)),
                          scale(12*b,mul(v,w,w,w)),scale(-a*a,mul(w,w,w,w)))
        assert mul(d3,composition) == division(a,b,9)
        print(f"{name:2}  a={a:3}  b={b:4}  trace={t:3}  points={p+1-t}  j={j:4}  "
              f"Frob=[-2] mod 3: True, mod 9: {ok}")

if __name__ == '__main__':
    import sys
    if "--search" in sys.argv:
        search()
    certify()
