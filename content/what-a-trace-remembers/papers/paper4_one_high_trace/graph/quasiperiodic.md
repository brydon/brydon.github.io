# Prescribing the band with a smooth deformation of a lattice

This is a strengthening of the asymptotic part of **unit_spectrum.md**. Keep its notation, full-band requirement and Fourier normalization. Let \(\lambda=(\log p)_{p<X}\) be the vector of the \(d\) prime logarithms below the cutoff.

**Theorem.** For every fixed \(\epsilon>0\) and all sufficiently large \(X\), at \(T=(1+\epsilon)\sqrt X\) the prescribed band is attained by a simple unit-mass point measure of the form
\[
 \nu=\sum_{j\in\mathbb Z}\delta_{x_j},\qquad
 x_j=y_j+H(\lambda y_j),\qquad
 y_j=(j+1/2)/a,\quad a=T/(2\pi),
\]
where \(H\) is a smooth real function on \((\mathbb R/2\pi\mathbb Z)^d\). The gaps are between \(c_\epsilon/\sqrt X\) and \(C_\epsilon/\sqrt X\). The distributional Fourier transform of \(\nu\) is a pure point measure of polynomial growth. All of its atoms belong to the finitely generated group
\[
             T\mathbb Z+\sum_{p<X}(\log p)\mathbb Z .
\]
The group may be dense. Local finiteness of the **set** of frequencies outside the prescribed band is not asserted. This missing property matters for comparison with finite quantum graphs.

## 1. A finite trigonometric density with the prescribed band

The smoothing step in **unit_spectrum.md**, taking \(R=B_\epsilon L\), gives an even density obeying
\[
 c_\epsilon\sqrt X\le\rho_0(x)\le C_\epsilon\sqrt X,\qquad
             |\rho_0'(x)|\le C_\epsilon L\sqrt X .
\]
The derivative bound follows from the same summation over intervals of length \(1/L\) with the derivative of the smoothing kernel, and by differentiating the finite correction. We first replace this density by a real even trigonometric polynomial in the phases \(\lambda x\).

Choose a sequence \(W_j\to\infty\) along which all the countably many means
\[
 c_k=\lim_j\frac1{2W_j}\int_{-W_j}^{W_j}
       \rho_0(y)e^{-i(k\cdot\lambda)y}\,dy,\qquad k\in\mathbb Z^d,
\]
exist by diagonal extraction. If \(|k\cdot\lambda|<L\), this number is the prescribed Fourier atom divided by \(2\pi\), or zero if no atom is prescribed there. To see this, convolve with a Schwartz kernel whose Fourier transform is supported in the band, equals one at that frequency and excludes all other prescribed atoms. The mean is unchanged, by boundedness of \(\rho_0\) and the finite first absolute moment of the kernel. The convolved density is a single exponential or zero.

Write \(F_m\) for the product Fejér kernel of order \(m\) on the torus with normalized Haar integral one. Take the same subsequential averages of \(\rho_0(y)F_m(\theta-\lambda y)\). This yields a polynomial in \(\theta\) with coefficients \(c_k\widehat F_m(k)\). Since \(F_m\ge0\) and the average of \(F_m(\theta-\lambda y)\) is 1 by rational independence of the prime logarithms, the same upper and lower bounds hold everywhere on the torus. Integration by parts shows that the derivative in direction \(\lambda\) is bounded by \(\|\rho_0'\|_\infty\). As \(m\to\infty\), restore the missing portions of the finitely many nonzero in-band coefficients by adding a trigonometric polynomial whose sup norm and directional derivative norm tend to zero at fixed \(X\). No unintended in-band coefficient appears, by the mean calculation.

We obtain an even polynomial \(\rho(\theta)\) with constant \(a\), with these bounds after adjusting constants, and with \(\rho(\lambda x)\) giving exactly the prescribed band. Nonzero \(k\) satisfy \(k\cdot\lambda\ne0\), so there is a real odd trigonometric polynomial \(P\) on the torus such that
\[
                 \lambda\cdot\nabla P=\rho-a .
\]
We require no bound uniform in \(X\) on \(P\) itself.

## 2. Quantile rounding as a contraction

Fix a real even Schwartz function \(K_0\) with \(\widehat K_0=1\) on \([-1,1]\), supported in Fourier space in \([-2,2]\), and put \(K(x)=L K_0(Lx)\). For phases \(\theta\) in the prime torus and \(\eta\in\mathbb R/\mathbb Z\), put
\[
 U(x)=ax+\eta+P(\theta+\lambda x)+g(x),\qquad
 \mathcal F_{\theta,\eta}(g)=K*D(U),\qquad
 D(v)=v-\lfloor v+1/2\rfloor .
\]
Use any real lift of \(\eta\), since changing it by an integer leaves the map unchanged. Work in the real Banach space of bounded continuous functions with distributional Fourier support in \([-2L,2L]\) and the sup norm. It is closed under uniform limits. Convolution with a Schwartz cutoff equal to one on that interval gives, for every \(j\ge1\),
\[
              \|g^{(j)}\|_\infty\le C_jL^j\|g\|_\infty .
\]
These identities also hold when a distribution has mass at a boundary by choosing the cutoff equal to one on a neighborhood.

The map takes the ball of radius \(1+\|K_0\|_1\) into its interior, since \(|D|\le1/2\). Uniformly there for sufficiently large \(X\),
\[
         m:=\inf U'\gg_\epsilon\sqrt X,\quad
         \sup U'\ll_\epsilon\sqrt X,\quad
         \|U''\|_\infty\ll_\epsilon L\sqrt X .
\]
Write \(x_j=U^{-1}(j+1/2)\) temporarily for the moving crossings. The derivative of the map with respect to \(g\) in direction \(h\) is
\[
          \int K(x-y)h(y)\,dy-
          \sum_j\frac{K(x-x_j)h(x_j)}{U'(x_j)} .
 \tag{1}
\]
This follows by differentiating the continuous part and the moving jumps. A detailed justification of smoothness is given below.

Make the substitution \(v=U(y)\) in the integral. Equation (1) is its midpoint-rule error on the unit intervals in \(v\). Bounding the error by the integral of the absolute derivative of the integrand gives
\[
 \begin{split}
   |(1)| &\le\int_\mathbb R
         \left|\frac{d}{dy}\frac{K(x-y)h(y)}{U'(y)}\right|\,dy\\
       &\le
       \left(\frac{\|K'\|_1}{m}
         +\frac{\|K\|_1\|U''\|_\infty}{m^2}\right)\|h\|_\infty
          +\frac{\|K\|_1}{m}\|h'\|_\infty
       \ll_\epsilon \frac{L}{\sqrt X}\|h\|_\infty .
 \end{split}
\]
The derivative bound tends to zero. Hence the map is a strict contraction on the ball, uniformly in the phases, with a unique fixed point \(g_{\theta,\eta}\).

**Smoothness detail.** At any fixed phases and function, write \(x_j=y_j+z_j\) with \(z\in\ell^\infty(\mathbb Z)\), as \(P,g\) are bounded. The equations
\[
        az_j+\eta+P(\theta+\lambda(y_j+z_j))+g(y_j+z_j)=0
\]
form a smooth map into \(\ell^\infty\), using the bounded derivatives of \(P\) and the derivative estimates on the Banach space of \(g\). Taylor remainders are uniform in \(j\). The derivative with respect to \(z\) is diagonal with entries \(U'(x_j)\ge m\), hence invertible. By the implicit function theorem the crossings depend smoothly as a bounded displacement sequence. For a nearby configuration \(x_j'\), the change in the convolved negative staircase equals
\[
                    \sum_j\int_{x_j}^{x'_j}K(x-y)\,dy .
\]
All derivatives in the displacements exist in sup norm. Indeed the crossing points are separated, so the sums of translates of the absolute values of every Schwartz derivative, even after small independent shifts, are bounded uniformly in \(x\). This controls the Taylor remainders after summation. Together with the smooth linear and trigonometric parts this proves smoothness of the map and (1). Its values remain in the closed bandlimited subspace. Since the derivative in \(g\) has norm less than one, the implicit function theorem applied to the fixed-point equation gives smooth dependence of \(g_{\theta,\eta}\) on the phases.

## 3. Recovering the lattice and its Fourier transform

Translation of the fixed-point equation and uniqueness imply
\[
      g_{\theta,\eta}(x)=\Gamma(\theta+\lambda x,\eta+ax),
      \qquad \Gamma(\theta,\eta)=g_{\theta,\eta}(0).
\]
Take phases \(0,0\). The equation \(g=K*D(U)\) gives \(\widehat{g'}=\widehat{D(U)'}\) on the band. Since \(D(U)'=\rho(\lambda x)+g'(x)-\nu\), this proves the prescribed data for the unit-mass measure of the crossings. The two-sided gap bound follows by integrating \(U'\) between crossings. Writing \(x_j=y_j+h\) gives
\[
            ah+P(\theta+\lambda h)
             +\Gamma(\theta+\lambda h,1/2+ah)=0,
             \qquad \theta=\lambda y_j .
\]
For every \(\theta\) the left side is strictly increasing in \(h\), with derivative at least \(m\) by the same translation identity applied to phases \(\theta,1/2\). It tends to opposite infinities at the two ends. The unique solution \(h=H(\theta)\) is smooth by the implicit function theorem.

Finally expand
\[
          e^{-itH(\theta)}=\sum_{k\in\mathbb Z^d} b_k(t)e^{ik\cdot\theta}.
\]
On compact \(t\)-intervals all fixed-order \(t\)-derivatives of the coefficients decay faster than every power of \(1+|k|\), by integration by parts in \(\theta\). Poisson summation for the shifted lattice gives
\[
  \widehat\nu=
    T\sum_{k\in\mathbb Z^d}\sum_{n\in\mathbb Z}
       (-1)^n b_k(k\cdot\lambda+nT)\,\delta_{k\cdot\lambda+nT} .
\]
Indeed for each compactly supported smooth test in \(t\), two integrations by parts against \(e^{-ity_j}\) justify summation over \(j,k\) before Poisson summation. The displayed measure converges absolutely on compact intervals. There are \(O_X(1+R)\) possible \(n\) per \(k\) in \([-R,R]\), and \(d+2\) integrations by parts give \(|b_k(t)|\ll_X(1+R)^{d+2}(1+|k|)^{-d-2}\) there. The total variation has polynomial growth in \(R\) at fixed cutoff. At coincident frequencies the weights add.

For context, [Baake, Spindeler and Strungaru](https://link.springer.com/article/10.1007/s11005-020-01337-2) study modulated crystals and almost periodic measures. The display above is for the Fourier transform of the point measure itself. A finite graph has additional restrictions, in particular finitely many frequencies on every bounded interval, from its finite collection of positive path lengths. The argument imposes no such restriction away from the original band.
