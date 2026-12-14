# An unweighted point spectrum at the positivity threshold to leading order

Use the Fourier convention \(\widehat\mu(t)=\int e^{-itx}\,d\mu(x)\). Let \(L=\log X>0\) and let \(A_L\) act on \(L^2(0,L)\) by zero-extended shifts,
\[
 A_L g(u)=\sum_{2\le n<X}\frac{\Lambda(n)}{\sqrt n}
       (g(u+\log n)+g(u-\log n)).
\]
Write \(T_*=\|A_L\|\). We prescribe on the **whole open band** \((-L,L)\) the distribution
\[
 \widehat\mu=T\delta_0-\sum_{2\le n<X}\frac{\Lambda(n)}{\sqrt n}
                    (\delta_{\log n}+\delta_{-\log n}).
 \tag{1}
\]
Only prime powers have nonzero weights. The target is frozen at a constant mean, with no pole or archimedean corrections.

**Theorem.** Whenever \(T>T_*+\pi L\), there is a strictly increasing bi-infinite sequence \((x_j)\) with gaps bounded above and bounded away from zero, such that the **unit-mass** measure
\[
                    \mu=\sum_{j\in\mathbb Z}\delta_{x_j}
\]
has exactly the data (1). The sequence may also be chosen invariant as a set under reflection. Consequently the infimum for such simple spectra lies in \([T_*,T_*+\pi L]\), and is \((1+o(1))\sqrt X\).

For every fixed \(\epsilon>0\), at \(T=(1+\epsilon)\sqrt X\) and sufficiently large \(X\), the gaps can all be kept between \(c_\epsilon/\sqrt X\) and \(C_\epsilon/\sqrt X\), for positive constants independent of the cutoff. To include the endpoint at integer \(X\) one may use \(\log(X+1/2)\) as the bandwidth.

The result leaves open a sharper bound on the additive cost. It also leaves open realization by a quantum graph. It shows that positivity, integer multiplicities, simplicity and two-sided control of the spacings at any fixed positive relative slack are jointly compatible with the leading constant 1. A larger universal leading constant for graphs would require further properties of graphs.

## 1. Passing from a positive measure to a bounded density

For clarity, the known positive-measure threshold follows by testing (1) against autocorrelations of \(g\in C^\infty_c(0,L)\). The resulting quadratic form is \(T\|g\|_2^2-\langle A_Lg,g\rangle\). Its positivity is equivalent to \(T\ge T_*\), using \(|\langle A_Lg,g\rangle|\le\langle A_L|g|,|g|\rangle\). The one-dimensional extension theorem for positive definite distributions and Bochner–Schwartz give a positive tempered measure \(\sigma\) at \(T_*\). See [Jorgensen and Tian, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/1712.07264#page=4). Replace \(\sigma\) by its symmetrization.

For reference, \(T_*\sim\sqrt X\) follows from the prime number theorem and the weighted Schur test with \(b(u)=e^{-u/2}+e^{-(L-u)/2}\). Indeed
\[
 (A_Lb)(u)=e^{-u/2}[\psi(e^u)+m(e^{L-u})]
   +e^{-(L-u)/2}[\psi(e^{L-u})+m(e^u)]
\]
almost everywhere, with \(\psi(y)=\sum_{n\le y}\Lambda(n)\) and \(m(y)=\sum_{n\le y}\Lambda(n)/n\). Substituting \(y\) for \(\psi(y)\) and zero for \(m(y)\) gives \(\sqrt X\,b\). The error is \(o(\sqrt X)b\) uniformly up to null sets by \(|\psi(y)-y|\le\eta y+C_\eta\) for arbitrary \(\eta>0\), and \(m(y)=O(\log X)\). Schur's test yields the upper bound and the Rayleigh quotient of \(b\) gives the lower bound. See also [the preceding prime-operator estimate, Lemma 2](https://rstation.ai/problems/riemann_hypothesis/papers/144).

The measure \(\sigma\) has uniformly bounded mass on unit intervals at fixed \(L\). More quantitatively, for large \(X\),
\[
       \sup_x\sigma([x-1/L,x+1/L])\ll \sqrt X/L .
 \tag{2}
\]
Choose a nonnegative Schwartz function \(\psi_0\ge1\) on \([-1,1]\) whose Fourier transform is compactly supported in \((-1,1)\), for example a suitably rescaled square of a real bandlimited Schwartz function nonzero at zero. Integrating \(\psi_0(L(\cdot-x))\) against \(\sigma\) and using (1) bounds the result by
\[
       \frac{\|\widehat{\psi_0}\|_\infty}{2\pi L}
       \left(T_*+2\sum_{2\le n<X}\frac{\Lambda(n)}{\sqrt n}\right).
\]
The sum is \(O(\sqrt X)\) by partial summation. The displayed bound also proves translation boundedness at each fixed cutoff.

Choose an even nonnegative Schwartz function \(\varphi\) of integral 1 and set \(\varphi_R(x)=R\varphi(Rx)\). The convolution \(\varphi_R*\sigma\) is nonnegative, smooth and bounded for each \(R\). Its Fourier data are those of \(\sigma\) multiplied by \(\widehat\varphi(t/R)\). Restore the finitely many nonconstant prescribed coefficients by adding
\[
 p_R(x)=-\frac1\pi\sum_{2\le n<X}\frac{\Lambda(n)}{\sqrt n}
            (1-\widehat\varphi((\log n)/R))\cos(x\log n).
\]
At fixed \(X\) one has \(\|p_R\|_\infty\to0\). Therefore
\[
        \rho=\varphi_R*\sigma+p_R+(T-T_*)/(2\pi)
\]
is bounded, even, has the prescribed Fourier data and satisfies \(\inf\rho>L/2\) for large enough \(R\). For \(T=(1+\epsilon)\sqrt X\) one can take \(R=B_\epsilon L\) with a sufficiently large fixed \(B_\epsilon\), since the sum of weights is \(O(\sqrt X)\). Estimate (2) and Schwartz decay, summed over intervals of length \(1/L\), then give
\[
           c'_\epsilon\sqrt X\le \rho(x)\le C'_\epsilon\sqrt X .
 \tag{3}
\]

## 2. A derivative kernel with small total variation

For every \(L>0\) and \(\eta>0\) there is a real odd kernel \(J\in L^1(\mathbb R)\) satisfying
\[
         \widehat J(t)=it\quad (|t|<L),\qquad \|J\|_1\le L+\eta .
 \tag{4}
\]
The lower bound \(L\) for this kernel norm follows immediately from \(|\widehat J|\le\|J\|_1\). To construct it, start with the [Riesz interpolation formula](https://encyclopediaofmath.org/wiki/Riesz_interpolation_formula). In the convention used here its derivative measure at bandwidth \(a\) is
\[
        J_a=\sum_{k\in\mathbb Z}
             \frac{(-1)^{k+1}a}{\pi^2(k+1/2)^2}
             \delta_{\pi(k+1/2)/a}.
\]
Indeed, the Fourier coefficients of \(it\) on \([-a,a]\) in the basis \(e^{-i\pi(k+1/2)t/a}\) are the displayed coefficients by one integration by parts. They are absolutely summable and their absolute values sum to \(a\). Average these measures over \(a\in(L,L+\eta)\) using a smooth probability density there. Each atom moves with nonzero velocity as a function of \(a\). Its average is absolutely continuous, and the series converges in total variation. The resulting density \(J\) satisfies (4). In particular \(\eta\) can be chosen so that \(\|J\|_1/2<\inf\rho\).

## 3. Rounding without changing the band

We prove the general statement that every even bounded continuous density \(\rho\) with \(\inf\rho>L/2\) admits a symmetric unit-mass replacement agreeing on the full band. Without the evenness hypothesis the same proof gives the nonsymmetric version.

Write \(M=\|J\|_1/2\). For a real even continuous function \(\alpha\) of sup norm at most \(M\), let
\[
 U_\alpha(x)=\int_0^x(\rho(y)+\alpha(y))\,dy,\qquad
 D_\alpha(x)=U_\alpha(x)-\lfloor U_\alpha(x)+1/2\rfloor.
\]
The derivative of \(U_\alpha\) lies between the positive constants \(\inf\rho-M\) and \(\sup\rho+M\). Hence \(U_\alpha\) is an increasing bijection onto \(\mathbb R\). Put \(x_j(\alpha)=U_\alpha^{-1}(j+1/2)\). The resulting gaps satisfy
\[
 \frac1{\sup\rho+M}\le x_{j+1}(\alpha)-x_j(\alpha)
             \le\frac1{\inf\rho-M}.
 \tag{5}
\]
In distributions the sawtooth discrepancy satisfies
\[
 D_\alpha'=\rho+\alpha-\sum_j\delta_{x_j(\alpha)},\qquad
 |D_\alpha|\le1/2.
\]
The function \(D_\alpha\) is odd up to a countable set. Define \(\mathcal F(\alpha)=J*D_\alpha\). This is real, even, bounded by \(M\), and obeys the uniform modulus of continuity
\[
          |\mathcal F(\alpha)(x+h)-\mathcal F(\alpha)(x)|
          \le\tfrac12\|J(\cdot+h)-J\|_1 .
\]
Consider the set of even continuous real functions bounded by \(M\) satisfying this same modulus. It is nonempty, convex and compact for local uniform convergence by Arzelà–Ascoli and a diagonal subsequence. It is mapped to itself. If \(\alpha_i\to\alpha\) locally uniformly then \(U_{\alpha_i}\to U_\alpha\) locally uniformly and \(D_{\alpha_i}\to D_\alpha\) almost everywhere, with exceptional points only at the half-integer crossings of the limit. Dominated convergence implies pointwise convergence of \(\mathcal F(\alpha_i)\), and the common modulus upgrades this to locally uniform convergence. The Schauder–Tychonoff theorem now gives a fixed point \(\alpha=J*D_\alpha\).

On \((-L,L)\) one has \(\widehat\alpha=\widehat{D_\alpha'}\). To justify this locally without any general multiplication of a distribution by a continuous function, test against \(\chi\in C_c^\infty(-L,L)\). Swapping the \(J\) integral with the integral of \(D_\alpha\) against the translated Schwartz test is legitimate by \(J\in L^1,\ D_\alpha\in L^\infty\). The resulting test on \(D_\alpha\) is the Fourier transform of \(\widehat J\,\chi=it\chi\). This is exactly the derivative pairing. Consequently \(\widehat{\sum_j\delta_{x_j(\alpha)}}=\widehat\rho\) in the band, as required. Bound (5) together with (3) gives the claimed uniform control of spacings.

The zero-frequency coefficient really is the uniform density times \(2\pi\). Convolve the final measure with a Schwartz kernel of integral one supported in Fourier space strictly inside the gap around zero. This gives the constant \(T/(2\pi)\). Integrating over an interval changes the original point count by \(O_X(1)\), by translation boundedness and the finite first absolute moment of the kernel.

## Context and limits

Related constructions of deformed lattices with a Fourier gap use a fixed point, as in [Kolountzakis and Lev's presentation of Kargaev's construction](https://arxiv.org/pdf/1505.06833#page=3). Equal-weight integration rules are often called Chebyshev-type quadratures, see [Gilboa and Peled](https://arxiv.org/abs/1507.01505). The argument above prescribes a nonconstant band on the whole line. No priority claim is made. In particular it does not establish that the Fourier transform remains a measure with locally finite support outside this band. Such global spectral structure is a strong extra condition, as illustrated by [Olevskii and Ulanovskii's result on unit-mass Fourier quasicrystals](https://arxiv.org/abs/2009.12810).
