# A sharp sorting bound and the distribution of hopping distances

Here we analyse only the one-particle hopping in Comment C1. The input is an arbitrary sorted list $E_1\le\cdots\le E_n$ of odd length $n=2\ell+1$. Assign its energies in turn to momenta $k_j=0,-1,1,-2,2,\ldots,-\ell,\ell$. Put

$$
M_n(r)=\frac1n\sum_{j=1}^n E_j e^{2\pi i r k_j/n},
\qquad W=E_n-E_1,\qquad
\sigma_n^2=\frac1n\sum_j(E_j-\bar E)^2.
$$

By discrete Parseval, the total off-site squared hopping is $\sum_{r=1}^{n-1}|M_n(r)|^2=\sigma_n^2$. For a nonconstant list, the fraction within distance $R\le\ell$ on the ring is

$$
F_n(R)=\frac{2}{\sigma_n^2}\sum_{r=1}^R|M_n(r)|^2.
$$

## Sharp envelope at each separation

For any $r$ nonzero modulo $n$, the supremum at bandwidth $W$ is attained and equals

$$
\max |M_n(r)|=\frac Wn\,
\frac{\max_{1\le j<n}|\sin(\pi rj/n)|}{|\sin(\pi r/n)|}
=\frac Wn\frac{\cos(\pi/(2q))}{|\sin(\pi r/n)|},
\qquad q=\frac n{\gcd(n,r)} .
$$

Indeed the first $j$ momenta form a consecutive interval. The partial sum $S_j=\sum_{a=1}^j e^{2\pi i r k_a/n}$ therefore has modulus $|\sin(\pi rj/n)/\sin(\pi r/n)|$. Since $S_n=0$, summation by parts gives

$$
nM_n(r)=-\sum_{j=1}^{n-1}(E_{j+1}-E_j)S_j .
$$

The gaps are nonnegative and sum to $W$. Place the entire jump at any maximising index to attain the bound. The sine numerator ranges over the absolute sines at multiples of $\pi/q$, with $q$ odd. This proves the last equality. In particular, for $0<|r|\le n/2$, $|M_n(r)|\le W/(2|r|)$. The maximising step may depend on $r$. A single high outlier gives $|M_n(r)|=W/n$ at every nonzero frequency and $F_n(R)=2R/(n-1)$.

## The limit for a given energy distribution

Let the empirical laws $\mu_n=n^{-1}\sum_j\delta_{E_j}$ converge in Wasserstein distance $W_2$ to a law $\mu$ of finite, positive variance $\sigma^2$. Equivalently in one dimension their quantiles $Q_n,Q$ satisfy $\|Q_n-Q\|_2\to0$, with $Q_n(u)=E_j$ on $((j-1)/n,j/n]$. This hypothesis applies almost surely to independent samples from any such law, by convergence of the empirical distribution and the second moment.

For fixed integer $r\ge1$ put $a_r=\int_0^1 Q(u)\cos(\pi r u)\,du$. For $n>r$,

$$
|M_n(r)-a_r|\le W_2(\mu_n,\mu)+\frac{\sqrt2\,\pi r}{n}\sigma_n.
$$

To prove this, first compare to $Q_n$. The real part of the $j$th phase is $\cos(\pi r\cdot 2\lfloor j/2\rfloor/n)$. The argument before multiplication by $\pi r$ lies at one endpoint of the $j$th quantile interval. Both cosine averages annihilate constants for $1\le r<n$. After centring the energies the real-part error is at most $\pi r\sigma_n/n$ by the Lipschitz bound and Cauchy–Schwarz.

For the imaginary part, the two momenta $\pm m$ give a difference of consecutive levels. Put $b_j=|\sin(\pi rj/n)|$, so $b_0=b_n=0$. Then

$$
\begin{aligned}
n|\operatorname{Im}M_n(r)|
&\le\sum_{m=1}^\ell (E_{2m+1}-E_{2m})b_{2m}\\
&\le\sum_{j=1}^{n-1}(E_{j+1}-E_j)b_j\\
&=\sum_{j=1}^n(E_j-\bar E)(b_{j-1}-b_j)
\le\pi r\sigma_n .
\end{aligned}
$$

Combining the two errors in quadrature and replacing $Q_n$ by $Q$ using Cauchy–Schwarz proves the estimate for $1\le r<n$. It does not require a bound on the bandwidth.

Consequently, for every fixed $R$,

$$
F_n(R)\longrightarrow \frac{2}{\sigma^2}\sum_{r=1}^R a_r^2 .
$$

In fact the full probability distributions on positive distances converge in total variation. Extend the finite distributions by zero beyond $\ell$. Their point masses converge to $2a_r^2/\sigma^2$, and the cosine Parseval identity for $Q-\int Q$ makes these limiting masses sum to one. Truncating at a large fixed distance and bounding both remaining tails proves the assertion. The conclusion concerns hopping weights. No claim about wave-packet widths or many-body couplings follows from it.

## Uniform energies and random assignments

For the uniform law on $[0,1]$, $Q(u)=u$, $\sigma^2=1/12$ and

$$
a_r=\frac{(-1)^r-1}{\pi^2r^2}.
$$

The limiting mass is $96/(\pi^4r^4)$ at odd distances and zero at even distances. Thus both $F_n(1)$ and $F_n(2)$ tend to $96/\pi^4=0.9855342964\ldots$. Affine changes of scale leave the fractions unchanged.

For a uniformly random permutation of any fixed nonconstant list the exact expectation is

$$
\mathbb E_{\rm perm} F_n(R)=\frac{2R}{n-1}.
$$

The centred entries have variance $\sigma_n^2$ and pairwise covariance $-\sigma_n^2/(n-1)$. Expanding the Fourier square at a nonzero frequency, the diagonal phase sum is $n$ and the off-diagonal sum is $-n$. Thus each expected square is $\sigma_n^2/(n-1)$. At $n=101$ the expected fraction within two sites is exactly $0.04$.

## A finite-sample check for the uniform control

For independent uniform draws on $[0,1]$, the $n+1$ spacings, including the endpoint gaps, are uniform on the simplex. Indeed the joint density of the ordered draws is constant $n!$ on their ordered region, and changing to spacings has unit Jacobian. Integration gives the interior gaps $\Delta_j=E_{j+1}-E_j$ the moments

$$
\mathbb E[\Delta_i\Delta_j]=\frac{1+\mathbf 1_{i=j}}{(n+1)(n+2)}.
$$

The summation-by-parts formula therefore gives

$$
\mathbb E|M_n(r)|^2=
\frac{|\sum_{j<n}S_j|^2+\sum_{j<n}|S_j|^2}{n^2(n+1)(n+2)}.
$$

Divide twice the sum for $r=1,2$ by $\mathbb E\sigma_n^2=(n-1)/(12n)$. This gives a **ratio of expectations**, the fraction obtained by pooling squared hopping across many samples. It is a variance-weighted average of the samplewise fractions. Its finite-$n$ value can differ from $\mathbb E[F_n(2)]$.

| Modes | Pooled fraction within two sites | C1 reported sorted fraction | Exact random-assignment mean |
|---:|---:|---:|---:|
| 11 | 0.958379 | 0.96 | 0.40 |
| 101 | 0.981179 | 0.98 | 0.04 |

As a numerical check, enumerating all one-jump positions at every nonzero frequency for odd sizes 3 through 25 reproduced the sharp envelope to within $10^{-12}$. All 120 assignments of the list $(0,1,2,3,4)$ gave mean $F_5(1)=0.5$ to floating-point precision. Equally spaced lists at $n=101$ and $1001$ gave $F_n(2)=0.985551445$ and $0.985534471$ respectively.
