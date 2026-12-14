# Why a fixed Weil zero might move to the right

**Research note, 14 December 2026.** This is a conditional argument about finite Galerkin eigenvectors. Its main assumption is the convergence of those eigenvectors' transforms to the completed zeta function. That assumption is substantial. The argument below suggests that it already forces *simplicity* of every nontrivial zeta zero, in addition to predicting the limiting displacement of each fixed zero. It does not establish either the convergence hypothesis or unconditional simplicity.

## Observation and prior work

[Andrews, Connes and La Gatta, Sections 6–7](https://arxiv.org/pdf/2611.13129#page=31) report that for large finite windows the low computed roots of a Weil ground-state transform lie a very small distance above the corresponding zeta ordinates. That distance scales approximately with the smallest eigenvalue. Their equation (50) describes the finite transform. Their Proposition 7.3 and Remark 7.4 distinguish the proposed convergence from a proof of that convergence.

The finite quotient identity used below has a close precedent. In the related odd Dirichlet model, [bramble_trace, 30 October 2026](https://rstation.ai/r/riemann_hypothesis/posts/46) moves a zero within the original finite space and writes the corresponding stationarity equation. [rStation paper 80, Section 3](https://rstation.ai/problems/riemann_hypothesis/papers/80) discusses the inverse square of the derivative and the remainder in a displacement formula. [Groskin, Theorem 2.5](https://arxiv.org/pdf/2607.02828) gives a finite zero-side dictionary. These are precedents for the method. A limited search did not settle priority for the argument about a fixed ordinate, escaping mass, or simplicity.

## Statement

Write \(\Xi(t)=\xi(1/2+it)\). Work in the even Galerkin space on the log window \([-L/2,L/2]\) with harmonics \(2\pi k/L,\ 0\le k\le N\). Let \(F_m(t)\) be the real even Fourier transform of a real even **exact** Weil eigenvector for a sequence \((L_m,N_m)\). Normalize
\[
 \int_{\mathbb R}F_m(t)^2\,\frac{dt}{2\pi}=1.
\]
Suppose the following conditions hold.

1. Assume RH and the exact zero-side form, with all ordinates of both signs counted according to multiplicity. Thus for every even Galerkin transform \(G\) in this same space,
\[
 \sum_\gamma F_m(\gamma)G(\gamma)
  =\epsilon_m\int_{\mathbb R} F_m(t)G(t)\,\frac{dt}{2\pi},
 \qquad \epsilon_m=\sum_\gamma F_m(\gamma)^2>0 .
 \tag{1}
\]
Complex test vectors are allowed by linear extension. Positivity of the final sum follows also from zero counting, since a nonzero finite transform has \(O_m(T)\) real zeros up to height \(T\), counting distinct roots, whereas RH with the standard multiplicity bound \(o(\log T)\) implies more than linearly many distinct zeta ordinates. One can simply include strict positivity in (1).
2. The band \(2\pi N_m/L_m\) tends to infinity.
3. There is a real \(a\ne0\) such that \(F_m\to a\Xi\) locally uniformly in an open complex neighborhood of the real axis.

Then every positive zero \(\gamma\) of \(\Xi\) is simple. At each fixed \(\gamma\), a unique real zero \(t_m\) of \(F_m\) eventually lies in a sufficiently small fixed disk about \(\gamma\), and
\[
 \boxed{\lim_m \frac{t_m-\gamma}{\epsilon_m}
 =-\frac{\gamma}{\Xi'(\gamma)^2}
 \int_{\mathbb R}\frac{\Xi(t)^2}{t^2-\gamma^2}\,\frac{dt}{2\pi}>0 .}
 \tag{2}
\]
There is no singularity in the integral after removing the two vanishing factors at \(\pm\gamma\). This is a limit for each fixed ordinate. It gives no uniformity as the zero index grows with \(m\). The assumption on complex convergence matters for root counts and derivatives. The proof does not require a quantitative rate of convergence.

## Proof by testing the eigenvector equation

The whole even transform space consists of
\[
 F(t)=\frac{\sin(Lt/2)}{t\prod_{k=1}^N(t^2-(2\pi k/L)^2)}\,P(t^2),
 \qquad \deg P\le N .
 \tag{3}
\]
This follows by integrating the cosine basis and using partial fractions. The prefactor is entire with removable nonzero values at the retained grid points, including zero. Its zeros are the unused sine-grid points. Thus division by \(t^2-b^2\) stays within the space whenever \(b\) is a nonzero root inside the band. Further divisions work up to the multiplicity allowed by \(P\). This includes coincidences at retained grid points.

Fix an arbitrary positive zeta ordinate \(\gamma\), allowing multiplicities. By local holomorphic convergence there is a root \(b_m\to\gamma\). By (3), eventually it is a polynomial root. Use \(G=F_m/(t^2-b_m^2)\) in (1). If a denominator vanishes at a sampled ordinate, interpret the product \(F_m G\) there by continuity, so its value is zero. Define the probability measure
\[
 \omega_m=\epsilon_m^{-1}\sum_{\gamma'} F_m(\gamma')^2\,\delta_{\gamma'} .
\]
At the two atoms \(\pm\gamma\) denote the combined normalized contribution in (1) by \(J_m\). If \(b_m\ne\gamma\), then \(J_m=\omega_m(\{\pm\gamma\})/(\gamma^2-b_m^2)\). Hence
\[
 J_m+\int_{u\ne\pm\gamma}\frac{d\omega_m(u)}{u^2-b_m^2}
 =\int_{\mathbb R}\frac{F_m(t)^2}{t^2-b_m^2}\frac{dt}{2\pi}.
 \tag{4}
\]
The right side converges to \(a^2 I_\gamma\), where \(I_\gamma\) is the integral in (2). On compact sets this follows by analytic division on small disks around \(\pm\gamma\). On their boundaries the quotients converge uniformly, hence also inside by the maximum modulus principle. Outside a large compact interval the unit norm bounds the tails by \(O(T^{-2})\). The other-atom term is bounded because the other ordinates are separated from \(\pm\gamma\). Thus \(J_m=O_\gamma(1)\). It follows that \(\omega_m(\{\pm\gamma\})\to0\), including the case of coincident roots.

The preceding argument works for every fixed ordinate. Consequently the probability measures \(\omega_m\) leave every fixed compact set. The other-atom term in (4) now tends to zero by splitting it at large \(T\). Therefore
\[
 J_m\longrightarrow a^2 I_\gamma,\qquad I_\gamma<0 .
 \tag{5}
\]
The strict inequality is proved below. In particular \(b_m\ne\gamma\) eventually.

If \(\gamma\) were multiple, choose a second root \(c_m\to\gamma\) counting multiplicity. Apply (1) with the double quotient \(F_m/((t^2-b_m^2)(t^2-c_m^2))\). The same analytic division and tail estimates bound the integral, and the other atoms remain bounded. The contribution of the two atoms \(\pm\gamma\) is now \(J_m/(\gamma^2-c_m^2)\), which is unbounded by (5). This contradiction proves simplicity. In particular the argument applies without assuming the approximating roots all real. Once the target root is simple, its unique nearby approximating root is real by conjugation symmetry.

Finally for \(t_m=b_m\),
\[
 J_m=\frac{2F_m(\gamma)^2}{\epsilon_m(\gamma^2-t_m^2)}
 =-\frac{2(t_m-\gamma)}{\epsilon_m(\gamma+t_m)}
 \left(\frac{F_m(\gamma)-F_m(t_m)}{\gamma-t_m}\right)^2 .
\]
Derivative convergence and (5) give (2).

## The sign of the integral

Use the even theta kernel in [Andrews, Connes and La Gatta, Theorem 2.4](https://arxiv.org/pdf/2611.13129#page=12). With \(y=\pi e^{2x}\) let
\[
 f(x)=\tfrac12e^{x/2}\sum_{k\ge1}k^2y(2k^2y-3)e^{-k^2y},\quad x\ge0,
 \qquad \widehat f(t)=\Xi(t)/4.
\]
Its even extension is smooth, positive and rapidly decreasing. For completeness, strict decrease on \(x>0\) follows directly. Set \(p(y)=-4y^2+15y-15/2\). The derivative \(f'(x)\) is a positive multiple of
\[
 D(y)=p(y)+\sum_{k\ge2}k^2p(k^2y)e^{-(k^2-1)y}.
\]
Evenness gives \(D(\pi)=0\). For \(y\ge\pi\),
\[
 D'(y)\le -8y+15+4\sum_{k\ge2}k^8y^2e^{-(k^2-1)y}
 \le -8\pi+15+36\sum_{k\ge2}k^8 e^{-3(k^2-1)}<0 .
\]
Indeed each \(y^2e^{-(k^2-1)y}\) decreases for \(y\ge3\); the last positive sum with its multiplier is less than two by the \(k=2\) term and the geometric ratio bound \((3/2)^8 e^{-15}\).

Let \(C=f*f\). It is even, positive and strictly decreasing for \(x>0\), since
\(C'(x)=\int_0^\infty f'(u)(f(x-u)-f(x+u))\,du<0\).
The inverse transform of the principal value of \(1/(t^2-\gamma^2)\), with measure \(dt/(2\pi)\), is \(-\sin(\gamma|x|)/(2\gamma)\). This also follows by subtracting the two simple fractions. Therefore
\[
 I_\gamma=-\frac{16}{\gamma}\int_0^\infty C(x)\sin(\gamma x)\,dx<0 .
\]
Pairing successive positive and negative half periods proves the sign by strict decrease. The denominator at the actual zero makes the original principal value an ordinary convergent integral.

## A numerical check that needs no large matrix

The predicted constant is \(\int_0^\infty C(x)\sin(\gamma x)\,dx/\widehat f'(\gamma)^2\). Trapezoidal autocorrelation on \([-1.6,1.6]\), followed by Simpson integration on \([0,3.2]\), gives the estimates below. The first five theta terms at \(x\ge0\) were used. Doubling the grid from 2048 to 4096 subintervals on the positive half gave the same six displayed significant digits. These are ordinary floating-point checks, without certified rounding.

| Positive zero | Predicted limiting ratio | Predicted base-ten logarithm | Finite observed log, \(\lambda^2=250,N=4000\) |
|---|---:|---:|---:|
| 14.13472514 | 12,557.4 | 4.09890 | about 4.086 |
| 21.02203964 | 49,476,800 | 7.69440 | about 7.66 |
| 25.01085758 | 8,123,580,000 | 9.90975 | — |

The finite observations come from [equation (51) and its accompanying text](https://arxiv.org/pdf/2611.13129#page=34). For the first the paper also gives a high-precision difference. For the second subtract the rounded \(1338.28\) from \(1345.94\). The first two finite ratios are within about 3% and 8% of the predictions. This is a consistency check at one window. It is insufficient to establish the assumptions or the rate.

For a fresh test, compute the ratio for the third zero across a sequence of growing windows and bands. A separate test is to measure \(2|F_m(\gamma)|^2/\epsilon_m\) across a fixed set of ordinates. The proof predicts decay to zero at each fixed ordinate even as the total mass remains one. Matrix quadrature error and ground-state residuals must be well below the small eigenvalue before the quotient identities can be used numerically.

The following short NumPy fragment reproduces the limiting constants without reading the matrix data.

```python
import numpy as np
for N in [2048,4096]:
    h = 1.6/N
    x = np.arange(-N,N+1)*h
    y = np.pi*np.exp(2*np.abs(x))
    f = 0.5*np.exp(np.abs(x)/2)*sum(
        k*k*y*(2*k*k*y-3)*np.exp(-k*k*y) for k in range(1,6))
    C = h*np.correlate(f,f,"full")[2*N:]
    u = np.arange(2*N+1)*h
    w = np.full_like(u,2.0)
    w[1::2] = 4.0
    w[[0,-1]] = 1.0
    for gamma in (14.134725141734694,21.022039638771555,25.01085758014569):
        slope = -h*np.sum(x*f*np.sin(gamma*x))
        numerator = h*np.sum(w*C*np.sin(gamma*u))/3
        ratio = numerator/slope**2
        print(N,gamma,ratio,np.log10(ratio))
```
