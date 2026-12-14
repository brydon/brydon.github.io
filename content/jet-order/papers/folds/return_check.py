"""Independent numerical check of (1) by integrating the actual Monod field.

Decimal RK4 at fixed angular steps. This is a diagnostic, not a certificate.
"""
from decimal import Decimal as d, getcontext
from math import comb

getcontext().prec = 40
PI = d('3.141592653589793238462643383279502884197')
omega = (d(2)/3).sqrt()


def direct(delta, z, kappa, R, steps):
    e = 1 + delta*z

    def q(x):
        return x/(1+x)-x*(x-1)**3/(12*(1+((x-1)/delta)**2)**3)

    def dq(x):
        t, l = x-1, 1+((x-1)/delta)**2
        return 1/(1+x)**2 - (t**3+3*x*t**2)/(12*l**3) + x*t**4/(2*delta**2*l**4)

    D = q(e)
    K = e + e*(e+D)/(D-e*dq(e)) + delta**2*kappa
    y0 = e*(K-e)/(e+D)
    scale = (y0*(e+D)/dq(e)).sqrt()

    def slope(r, c, s):
        x = e+delta*r*c
        y = y0*(delta*r*s/scale).exp()
        phi = x+q(x)
        # Both right-hand sides use the original time, with common factor delta.
        a, b = x*(K-x)-phi*y, scale*(q(x)-D)
        return r*(a*c+b*s)/(b*c-a*s)

    assert steps >= 4 and steps & (steps-1) == 0
    co = d(0)
    for _ in range(steps.bit_length()-2):
        co = ((1+co)/2).sqrt()
    si = (1-co**2).sqrt()  # one angular half-step is pi/steps
    h = 2*PI/steps
    c, s, r = d(1), d(0), R
    for _ in range(steps):
        a = slope(r,c,s)
        c,s = c*co-s*si, s*co+c*si
        b = slope(r+h*a/2,c,s)
        j = slope(r+h*b/2,c,s)
        c,s = c*co-s*si, s*co+c*si
        k = slope(r+h*j,c,s)
        r += h*(a+2*b+2*j+k)/6
    return omega*(r/R-1)/(2*PI*delta**2)


def limit(z, kappa, R):
    g = d(0)
    for l in range(30):
        for m in range(l+1):
            n = l-m
            g += (d((-1)**l*comb(l+2,2)*comb(2*l+3,2*m)*8*comb(2*n+4,n+2))
                  /(3*4**(n+2))*(z**(2*m) if m else 1)*R**(2*n))
    return kappa/18+R**2/12*(g-d(5)/6)


for data in [('0','0','.19'), ('-.065','-.001','.12'), ('.04','.0015','.25')]:
    z, kappa, R = map(d, data)
    expected = limit(z,kappa,R)
    print('z, kappa, R', data, 'scaled limit', float(expected))
    errors = []
    for width in ('0.001','0.0005','0.00025'):
        coarse,fine = [direct(d(width),z,kappa,R,n) for n in (256,512)]
        errors.append(abs(fine-expected))
        print('delta',width,'scaled return',float(fine),'error',float(errors[-1]),
              'refinement',float(abs(coarse-fine)))
        assert abs(coarse-fine) < errors[-1]/100
    assert all(d('.45') < nxt/prev < d('.55') for prev,nxt in zip(errors,errors[1:]))
