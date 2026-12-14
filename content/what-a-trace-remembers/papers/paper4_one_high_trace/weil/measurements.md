# A direct test at the third zero

## What changed with the window

I computed the lowest even finite Weil eigenvector for nine choices of \(c=e^L\) and \(N\). Write \(\epsilon\) for its eigenvalue, \(\gamma_j\) for the \(j\)-th positive zeta ordinate, \(b_j\) for the nearby transform root, and \(R_j=(b_j-\gamma_j)/\epsilon\). These are floating-point calculations in the prime-side matrix. The zeta zeros do not enter the matrix.

The proposed third limiting constant from theta autocorrelation is \(T_3\simeq8.12358\times10^9\). With \(N\) close to \(5c\), the observed ratios rise from \(0.147T_3\) to \(0.741T_3\). At a fixed window, varying the harmonic count can shift the result substantially. These values do not establish convergence.

| \(c\) | \(N\) | \(\epsilon\) | \(R_1\) | \(R_2/10^6\) | \(R_3/10^9\) | Third prediction error |
|---:|---:|---:|---:|---:|---:|---:|
| 13 | 64 | \(6.32\,10^{-59}\) | 6998.66 | 12.9287 | 1.19614 | +0.5851% |
| 19 | 95 | \(5.38\,10^{-90}\) | 8469.58 | 20.0501 | 2.23895 | +0.2138% |
| 23 | 115 | \(4.26\,10^{-110}\) | 9114.10 | 23.7286 | 2.84765 | +0.1252% |
| 29 | 145 | \(1.49\,10^{-139}\) | 9802.12 | 28.0422 | 3.61421 | +0.0630% |
| 37 | 185 | \(4.86\,10^{-178}\) | 10409.44 | 32.1879 | 4.39998 | +0.0292% |
| 53 | 265 | \(4.81\,10^{-253}\) | 11107.64 | 37.3533 | 5.44065 | +0.00826% |
| 67 | 335 | \(6.22\,10^{-317}\) | 11455.22 | 40.0864 | 6.01716 | +0.00296% |
| 31 | 78 | \(1.08\,10^{-114}\) | 12179.72 | 46.2488 | 7.39853 | −0.6266% |
| 31 | 248 | \(1.55\,10^{-155}\) | 9846.45 | 28.3327 | 3.66757 | +0.0713% |

## One scalar from the first zero

Put \(S=\int\Xi^2dt/(2\pi)\), \(I_j=\int \Xi^2/(t^2-\gamma_j^2)\,dt/(2\pi)\), \(H_j=-S/I_j\) and \(T_j=-\gamma_j I_j/\Xi'(\gamma_j)^2\). The same independent theta quadrature as in *Why a fixed Weil zero might move to the right* gives
\[
 (H_1,H_2,H_3)\simeq(188.24846,431.22180,614.99723),\qquad
 (T_1,T_2,T_3)\simeq(12557.438,49476775.8,8123581443).
\]
For that quadrature one adds the line \(H_j=\gamma_j C(0)/\int_0^\infty C(x)\sin(\gamma_j x)\,dx\).

Here is a heuristic for the last column. Replace the limiting shape by \(F_\eta(t)=(1+\eta t^2)\Xi(t)\), with irrelevant common scalar. At \(\eta=0\), differentiate the logarithm of the ratio
\[
 -\frac{\gamma_j}{F_\eta'(\gamma_j)^2}
 \int \frac{F_\eta(t)^2}{t^2-\gamma_j^2}\frac{dt}{2\pi}.
\]
The numerator's log derivative is \(2(S+\gamma_j^2 I_j)/I_j\), and the denominator's is \(2\gamma_j^2\). Thus the log derivative of the ratio is \(-2H_j\). This suggests a one-scalar approximation, with the scalar calibrated solely from the first ratio,
\[
 \widehat R_j=T_j\exp\left(-\frac{H_j}{H_1}\log\frac{T_1}{R_1}\right).
\]
The table reports \(\widehat R_3/R_3-1\). The calculation of the derivative is exact. Applying the resulting rule to the finite matrices is empirical. In particular, the eigenvector approximation and higher-order terms have no bound here. The finite remainder from all the other ordinates is also omitted. If that remainder is nearly constant for the first few zeros, its leading relative correction likewise scales approximately as \(H_j\), so the observed fit alone cannot distinguish these effects.

The two \(c=31\) runs were chosen after observing the other seven. Before computing them I specified a target of less than 0.5% relative error for the third prediction in both bands. The lower band **misses** this target. The upper band meets it. These are two exploratory checks, without a claim of a statistical error guarantee.

## Matrix and root computation

For reproducibility the accompanying program uses only Python's standard library and Decimal arithmetic. Take the unnormalized basis \(\cos(\omega_k x)\), \(\omega_k=2\pi k/L\), and the mass matrix \(D=\operatorname{diag}(L,L/2,\ldots,L/2)\). On \(0\le x\le L\) the correlations have diagonal \(L-x\) for \(k=0\), \(((L-x)\cos(\omega_k x)-\sin(\omega_k x)/\omega_k)/2\) for \(k>0\), and off-diagonal
\[
 C_{ij}(x)=(-1)^{i+j}
 \frac{\omega_j\sin(\omega_jx)-\omega_i\sin(\omega_ix)}
 {\omega_i^2-\omega_j^2}.
\]
Use the even extension, zero outside the interval. By the explicit formula, for each such correlation \(C\) the entry is
\[
 4\int_0^L C(x)\cosh(x/2)\,dx
 -2\sum_{p^m\le c}\frac{\log p}{p^{m/2}}C(m\log p)
 +(\psi(1/4)-\log\pi)C(0)
 +2\int_0^\infty\frac{(C(0)-C(x))e^{-x/2}}{1-e^{-2x}}dx .
\]
This is equivalent to [Andrews, Connes and La Gatta, Appendix D](https://arxiv.org/pdf/2611.13129#page=54). The code evaluates the two source functions \(\sin(\omega x)\) and \((L-x)\cos(\omega x)\) using digamma and trigamma by recurrence and asymptotic series, plus the exponentially decreasing tail at exponents \(2r+1/2\). It checks the signed and normalized pole-neutral example of [Groskin, Section 2.3](https://arxiv.org/pdf/2607.02828#page=7) against the independent contraction \(0.049968414571096979730\).

Inverse iteration uses a decimal \(LDL^\mathsf T\) solve. Positivity of the even matrix and a count of one negative pivot after shifting by \(2\epsilon D\) are numerical checks. The zeta ordinates are computed separately using Euler–Maclaurin and secant iteration, checking both the real and imaginary components. For cosine coefficients \(x_k\), the transform is
\[
 F(t)=2t\sin(Lt/2)\sum_k\frac{(-1)^k x_k}{t^2-\omega_k^2}.
\]
The root is solved on the rational factor near each ordinate. The final rational residual is checked. All three observed shifts have positive signs.

At a nontabulated root \(b\) the quotient \(F/(t^2-b^2)\) has cosine coefficients \(x_k/(\omega_k^2-b^2)\) by cancellation of the rational remainder. Hence the reported normalized integral and residual are
\[
 I(b)=\frac{\sum D_{kk} x_k^2/(\omega_k^2-b^2)}{\sum D_{kk}x_k^2},
 \qquad
 W(b)= I(b)-\frac{2F(\gamma)^2}
 {\|F\|^2\epsilon(\gamma^2-b^2)} .
\]
Under RH and exact arithmetic this residual is the contribution of the other samples in the stationary quotient identity. The computed magnitude \(|W(b_3)/I(b_3)|\) falls from 1.246% at \(c=13\) to 0.121% at \(c=67\). Most of the remaining discrepancy with \(T_3\) in these runs is therefore in the finite shape, especially the slope.

## Reproduction

Run from this directory with Python 3.10 or later and assertions enabled. Redirect as UTF-8 or UTF-16 with BOM. The three files used in the table are included.

```
python experiment.py 415 --strict 13,64 19,95 23,115 29,145 37,185 > strict415.txt
python experiment.py 392 53,265 67,335 > run392.txt
python experiment.py 230 31,78 31,248 > heldout230.txt
python experiment.py 400 --dual 31,78 31,248 67,335 53,265 > dual400.txt
python predict.py
```

The first five runs with \(N\) near \(5c\) were repeated at 415 digits with the maximum residual component below \(10^{-23}\epsilon^2\) for the vector with first coefficient one. They agree with an earlier 232-digit pass at all 14 displayed significant digits of the ratios. At 392 digits the final two large cases use a relative residual below \(10^{-23}\) in units of the eigenvalue. The 230-digit held-out cases use the same ordinary tolerance. Precision, pole-neutral control, eigenvalue, absolute component residual divided by \(\epsilon\), iteration count, elapsed time and the observables at each of the first three roots appear in the logs. One can add the optional flag `--dual` to report a numerical sensitivity diagnostic.

In orthonormal coordinates let \(A=D^{-1/2}QD^{-1/2}\), let \(u\) represent evaluation at the ordinate, and let \(v\) be an approximate eigenvector with residual \(r=(A-\epsilon)v\). If the second eigenvalue of \(A\) exceeds \(2\epsilon>0\), the contribution of the component orthogonal to the exact lowest vector to the evaluation is at most \(2\|A^{-1}u\|\,\|r\|\). Indeed on every higher eigenvalue \(\lambda\), \(\lambda/(\lambda-\epsilon)\le2\). The diagnostic reports \(\|A^{-1}u\|\). This distinguishes sensitivity of the sampled transform from sensitivity of the whole vector.

The extra 400-digit run reproduced all printed ratios in both held-out bands and the two larger windows. The third-ordinate dual norms in these four cases were between \(1.22\times10^4\) and \(1.75\times10^4\). For example at \(c=67,N=335\), the component residual divided by \(\epsilon\) is about \(2.16\times10^{-29}\). In orthonormal coordinates the norm of that residual divided by \(\epsilon\) is at most \(\sqrt{2(N+1)/L}\) times the component figure. Thus, treating the computed matrix and its eigenvalue separation as exact, the resulting higher-mode contribution to \(F(\gamma_3)/\epsilon\) is below \(10^{-22}\).

These checks do not certify the rounding of the matrix entries, all special-function truncations, the eigenvalue isolation, or the shift. The finite results are numerical evidence only.
