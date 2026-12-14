"""Exact checks for the scaled Monod return. Only the final printed decimals are rounded."""
from fractions import Fraction as Q
from math import comb, sqrt

N = 22
vmax, smax = Q(1,100), Q(1,10)
# Bound all omitted terms of G, dG/dv and d²(sG)/ds² together.
def major(k):
    return 100*k*(k+1)*comb(k+2,2)*comb(2*k+3,3)*Q(21,50)**(2*k)
assert major(N+2) < major(N+1)/2  # successive ratios decrease
tail = 2*major(N+1)
assert tail < Q(3,10**6)

# Power coefficients after mapping v and s to [0,1].
G = {}
for l in range(N+1):
    for m in range(l+1):
        n = l-m
        G[m,n] = ( (-1)**l * comb(l+2,2) * comb(2*l+3,2*m)
                   * Q(8*comb(2*n+4,n+2),3*4**(n+2)) * vmax**m * smax**n )
assert G[0,0] == 1

def certify(what, p, cap):
    # Bernstein convex-hull bound on the whole square (degrees N,N).
    B = [[Q(comb(i,m),comb(N,m)) for m in range(N+1)] for i in range(N+1)]
    aux = [[sum(B[i][m]*p.get((m,n),0) for m in range(i+1))
            for n in range(N+1)] for i in range(N+1)]
    upper = max(sum(B[j][n]*aux[i][n] for n in range(j+1))
                for i in range(N+1) for j in range(N+1))
    print(what, float(upper), '+ tail <', cap)
    assert upper + tail < cap

certify('G_v(v,0)', {(m-1,0):m*c/vmax for (m,n),c in G.items() if m and not n}, -26)
certify('G(.01,0)', {(0,0):sum(c for (m,n),c in G.items() if not n)}, Q(721,1000))
certify('G(v,.10)', {(m,0):sum(G[m,n] for n in range(N+1-m)) for m in range(N+1)}, Q(789,1000))
certify('(sG)_ss', {(m,n-1):n*(n+1)*c/smax for (m,n),c in G.items() if n}, -2)

# Location of the positive Bautin endpoint in z, via W'''(z).
def endpoint(z):
    v = z*z
    return (1-24*v+45*v*v-10*v**3)/(1+v)**6 - Q(5,6)
def midpoint_fold(s):
    return (1-Q(3,2)*s)**2-Q(25,36)*(1+s)**7
def isolate(f):
    lo,hi=Q(0),Q(1,10)
    assert f(lo)>0>f(hi)
    for _ in range(80):
        x=(lo+hi)/2
        if f(x)>0: lo=x
        else: hi=x
    return lo,hi
print('positive endpoint z', float(isolate(endpoint)[0]))
s=float(isolate(midpoint_fold)[0])
print('midpoint R and kappa',sqrt(s),s*(1.25-1.5*(1+s)**(-2.5)))
