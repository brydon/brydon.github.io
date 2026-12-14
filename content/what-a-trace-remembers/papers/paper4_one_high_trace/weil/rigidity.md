# Rigidity of possible limits of even Weil ground states

Use the notation of *What exponential growth of the finite Weil spectrum would measure*. A ground state here minimizes the **even** finite Rayleigh quotient, with unit norm and a real even transform. When the even minimum is degenerate, the local compactness statement below uses the minimizer whose numerator polynomial has least degree. Such a choice is unique up to sign. The result about any already convergent sequence does not need that choice.

The point of the argument is that even a weak form of convergence to the proposed target would settle more than RH. The missing convergence remains open.

## 1. A finite inertia calculation

Set \(x=t^2\). Write \(W_N(t)=\prod_{k>N}(1-t^2/\omega_k^2)\). The even transforms have the form \(W_N(t)P(x)\), \(\deg P\le N\). The odd transforms, after taking out a constant factor \(i\), have the form \(tW_N(t)Q(x)\), \(\deg Q\le N-1\). Both descriptions follow from partial fractions on the sine grid. They include the removable values at the retained grid points.

Shift the Weil form by the smallest even eigenvalue \(\epsilon\) times the ordinary norm. The resulting even and odd real quadratic forms are \(H(P^2)\) and \(H(xQ^2)\), for the same functional
\[
 H(R)=\sum_{z\in Z}W_N(z)^2 R(z^2)
       -\epsilon\int_{\mathbb R}W_N(t)^2R(t^2)\frac{dt}{2\pi},
 \qquad\deg R\le2N .
\]
For the odd form the two factors from opposite Fourier arguments cancel the phase \(i\). Thus \(H(P^2)\ge0\) for \(\deg P\le N\). Take a nonzero null polynomial \(P\) of least degree \(d\). Every null polynomial is orthogonal to all polynomials of degree at most \(N\) for this shifted form.

**Claim.** The roots of \(P\) are real and simple as roots in \(x\). The odd block has exactly \(\#\{\alpha<0:P(\alpha)=0\}\) eigenvalues below \(\epsilon\), and exactly \(N-d+\mathbf 1_{P(0)=0}\) equal to \(\epsilon\).

If \(P=((x-a)^2+b^2)S\) for real \(a,b\), including \(b=0\), then
\[
 0=H(PS)=H(((x-a)S)^2)+b^2H(S^2).
\]
This contradicts minimal degree. Next, \(x^kP\) is null whenever \(d+k\le N-1\), by iterating \(H((xU)^2)=H(U\cdot x^2 U)=0\) for null \(U\) of degree at most \(N-2\). Consequently all multiples of \(P\) of degree at most \(N-1\) are in the radical of \(H(xQQ')\), since \(xQ'\) has degree at most \(N\). On the remainders of degree less than \(d\) use the basis \(S_\alpha=P/(x-\alpha)\). For distinct roots \(H(S_\alpha S_\nu)=0\) by divisibility by \(P\), and
\[
 H(x S_\alpha S_\nu)=\alpha H(S_\alpha S_\nu).
\]
Thus the diagonal entries are \(\alpha H(S_\alpha^2)\), where every \(H(S_\alpha^2)>0\). This proves both counts, also when \(d=0\).

Pure-axis localization in a parity sector is already known. See [rStation paper 89](https://rstation.ai/problems/riemann_hypothesis/papers/89) and the closely related simple-eigenvalue index law in [Oltu](https://akifoltu-ui.github.io/papers/cvs-odd-sector.html). The purpose of the calculation here is a direct singular-Hankel proof, including degeneracy, with the nullity at the opposite parity made explicit.

## 2. A compactness test on a small real set

Let \(F_m\) be unit even ground transforms with the least-degree choice just described, \(L_m\to\infty\). Write \(G_m(x)=F_m(\sqrt x)\), an entire function of \(x\). Its zeros, including the unused grid, are all real. It is a constant times a finite polynomial times a convergent product of linear factors, with the reciprocals of the nonzero roots absolutely summable for each \(m\).

**Compactness lemma.** Suppose \(|F_m|\) converges in measure on a measurable real set of positive measure to a finite function positive on a subset of positive measure. Every subsequence has a further subsequence on which \(F_m\) converges locally uniformly on \(\mathbb C\) to a nonzero entire function. This statement makes no assumption about complex convergence or the growth of \(N_m\).

Here is a proof. By restricting to a bounded set away from zero and using evenness, change variables to \(x=t^2>0\). After restricting further, the limiting magnitude has logarithm within \(0.01\) of some fixed \(c\). By the density theorem choose a fixed interval \(J\) on which this subset occupies at least \(99.9\%\) of the length. For all sufficiently large \(m\), the good set where
\[
 |\log|G_m(x)|-c|<0.02
\]
occupies at least \(99.8\%\) of \(J\).

On a gap \((a,b)\) between two consecutive distinct zeros of \(G_m\) within \(J\), put \(s=b-a\). Then \(h=\log |G_m|\) satisfies
\[
 h''(x)=-\sum_r(x-r)^{-2}\le -8/s^2 .
\]
At least \(10\%\) of this gap must be bad. Otherwise the relative subintervals \((0.10,0.20),(0.45,0.55),(0.80,0.90)\) each contain a good point \(x_1<x_2<x_3\). At \(x_2\) the excess above the chord between \(x_1,x_3\) is at least \(4(x_2-x_1)(x_3-x_2)/s^2\ge 1/4\), whereas goodness permits at most \(0.04\). Adding the gaps shows that all zeros inside \(J\) span at most \(0.02|J|\). After passing to a subsequence one fixed outer quarter \(I\) of \(J\) is free of zeros.

Choose three good points in \(I\) at the same relative positions as above, and center at the middle point \(y_m\). Concavity and the two secant bounds give \(|h'(y_m)|=O_J(1)\). For every \(u\in[x_1,x_3]\) and every root \(r\) outside \(I\), \(|u-r|\le 4|y_m-r|\). Therefore the same chord estimate, now applied to the full sum in the second derivative, gives \(\sum_r(y_m-r)^{-2}=O_J(1)\). Finally
\[
 \frac{G_m(y_m+z)}{G_m(y_m)}
 =e^{h'(y_m)z}\prod_r
 \left(1+\frac z{y_m-r}\right)e^{-z/(y_m-r)} .
\]
Use \(|(1+w)e^{-w}|\le e^{|w|^2/2}\). This yields a uniform bound on every compact set. Montel's theorem gives convergence along a subsequence, and the lower bound at \(y_m\) excludes the zero limit.

In practice the proof needs even less for the existence of a nonzero limit. If on a fixed interval in \(x\) at least \(99.8\%\) of the points have \(|\log|G_m(x)|-c|<0.02\) for infinitely many windows and one fixed \(c\), the conclusion holds along a subsequence. Nothing here establishes that numerical-looking condition for infinitely many windows.

## 3. Every nonzero local limit has the distinct zeta zeros, all simple

Let any sequence of unit even ground transforms converge locally uniformly on \(\mathbb C\) to \(F\not\equiv0\). No parity ordering, simplicity or least-degree choice is required in this section.

The band \(2\pi N_m/L_m\) must tend to infinity. Otherwise along a subsequence the unused sine grid would become dense in a fixed real interval, forcing \(F=0\). The limit is a nonzero weak limit in real \(L^2(dt/(2\pi))\), by local convergence, the unit norm and a compact-support approximation. Weak escape from the companion note rules out RH failure. In particular \(\epsilon_m>0\) tends to zero by the spectral dichotomy, and \(|F_m(\gamma)|^2\le\epsilon_m\) gives \(F(\gamma)=0\) at every zeta ordinate.

Define probability measures
\[
 d\nu_m=\epsilon_m^{-1}\sum_\gamma F_m(\gamma)^2\,\delta_\gamma ,
\]
with both signs counted with multiplicity. They escape all compact sets. To see this fix \(\gamma>0\), select a root \(b_m\to\gamma\) by Hurwitz, and test stationarity with \(F_m/(t^2-b_m^2)\), in the same space since the grid tail lies beyond any fixed compact. The right side after division by \(\epsilon_m\) is
\[
 \int_{\mathbb R}\frac{F_m(t)^2}{t^2-b_m^2}\frac{dt}{2\pi}.
\]
It converges by analytic division near the two roots, using uniform convergence on surrounding circles and the maximum principle, and by the unit norm for the tails. The sum over other ordinates stays bounded by separation. Hence \(\nu_m(\{\pm\gamma\})=O_\gamma(|\gamma^2-b_m^2|)\), also true at coincidence when the two masses vanish. This proves escape.

For any squared root \(\alpha\) of the limit, choose a corresponding root \(\alpha_m\to\alpha\) in the variable \(x=t^2\). If \(\alpha\ne\gamma^2\) for every ordinate, test **minimality** with \(U_m(t)=F_m(t)/(t^2-\alpha_m)\). It gives
\[
 \|U_m\|^2\le\epsilon_m^{-1}\sum_\gamma |U_m(\gamma)|^2
 =\int |u^2-\alpha_m|^{-2}\,d\nu_m(u)\longrightarrow0.
\]
The left side stays bounded below on a compact interval by quotient convergence. Complex tests are allowed by complexification of a real symmetric matrix. This excludes all extraneous roots, including zero.

If a squared root \(\gamma^2\) of the limit is repeated, let \(\alpha_m,\alpha'_m\to\gamma^2\) be two roots counting multiplicity. Use
\[
 U_m(t)=\frac{(t^2-\gamma^2)F_m(t)}
 {(t^2-\alpha_m)(t^2-\alpha'_m)} .
\]
The two samples at \(\pm\gamma\) vanish exactly, even at coincidence after analytic cancellation. The other samples divided by \(\epsilon_m\) again have sum of squares tending to zero, by separation and escape. The norm has a positive lower bound as before. This proves simplicity of **the limit's zeros**. Deducing simplicity for zeta itself requires the additional identification in Section 4.

When the even minimum is global and the least-degree choice is made, the possible limits thus have the form
\[
 F(t)=C e^{-a t^2}\prod_{\gamma>0\ {\rm distinct}}(1-t^2/\gamma^2),
 \qquad C\ne0,\quad a\ge0 .
\]
Indeed Section 1 excludes negative squared roots. The sums of their reciprocals are bounded by convergence of the quadratic Taylor coefficient at zero of \(F_m/F_m(0)\). For roots with \(\alpha>T\), \(\sum\alpha^{-2}\le T^{-1}\sum\alpha^{-1}\), so after extracting the linear term in \(x\) the product tail has vanishing log remainder as \(T\to\infty\). The leftover reciprocal sum is \(a\). The same conclusion holds if the number of lower odd eigenvalues stays bounded. Any negative squared roots then escape and their total reciprocal contribution tends to zero.

## 4. Consequences for the proposed target and fixed shifts

In Section 2 suppose the limiting magnitude on a positive-measure set is \(c|\Xi(t)|\), where \(c>0\) and \(\Xi(t)=\xi(1/2+it)\). Each locally uniform subsequential limit \(F\) satisfies \(F^2=c^2\Xi^2\) on a set of positive measure, hence everywhere. After choosing the sign \(F_m(0)>0\) eventually, the entire sequence converges to \(c\Xi\). Section 3 consequently forces both RH and simplicity of every nontrivial zero. Thus a statement even about convergence in measure of **magnitudes on one small real set** implies these conclusions. The assumption is substantial and is not established here.

The stationary quotient in Section 3 also gives the shift. Let \(b_m\) be the unique positive root near a fixed \(\gamma>0\), real eventually by conjugation. The other-atom sum now tends to zero by escape. Thus
\[
 \frac{2F_m(\gamma)^2}{\epsilon_m(\gamma^2-b_m^2)}
 \longrightarrow c^2 I_\gamma,\qquad
 I_\gamma=\int\frac{\Xi(t)^2}{t^2-\gamma^2}\frac{dt}{2\pi}.
\]
At coincidence the stationary contribution is interpreted as zero. As proved by the decreasing theta-kernel autocorrelation in *Why a fixed Weil zero might move to the right*, \(I_\gamma<0\). Therefore coincidence is eventually impossible. Dividing the difference quotient by the limiting derivative gives
\[
 \lim_m\frac{b_m-\gamma}{\epsilon_m}
 =-\frac{\gamma I_\gamma}{\Xi'(\gamma)^2}>0 .
\]
For a general nonzero limit \(F\) from Section 3, write \(m_\gamma\) for the multiplicity of the zeta zero. Section 3 gives a simple zero of \(F\) there. The two atoms in the stationary sum now contribute \(2m_\gamma F_m(\gamma)^2\) before division. Consequently
\[
 \lim_m\frac{b_m-\gamma}{\epsilon_m}
 =-\frac{\gamma}{m_\gamma F'(\gamma)^2}
    \int_{\mathbb R}\frac{F(t)^2}{t^2-\gamma^2}\frac{dt}{2\pi}.
\]
There is no sign assertion in this generality. If the integral vanishes the ratio tends to zero, including along any coincidences.

Returning to \(F=c\Xi\), the sample mass at each simple zeta ordinate obeys
\[
 \lim_m\frac{\nu_m(\{\pm\gamma\})}{\epsilon_m}
 =2c^2\Xi'(\gamma)^2
     \left(\frac{\gamma I_\gamma}{\Xi'(\gamma)^2}\right)^2.
\]

## 5. A necessary bandwidth

For the previous \(\Xi\) target, using the least-degree choice, one necessarily has
\[
 N/L^{4/3}\longrightarrow\infty .
\]
If the number of odd eigenvalues strictly below the even minimum is bounded, one necessarily has the stronger \(N/L^2\to\infty\).

Indeed all squared roots \(\alpha\) are real. The coefficient of \(t^4\) in \(-2\log(F_m(t)/F_m(0))\) is \(\sum\alpha^{-2}\). The limiting coefficient is the sum of the same terms over the positive ordinates by the even Hadamard product for the order-one function \(\Xi\), since Section 4 gives RH and simplicity. Every finite subset of these roots is already accounted for by local convergence. Nonnegativity therefore forces the extra grid tail
\[
 \left(\frac L{2\pi}\right)^4\sum_{k>N}k^{-4}
 \sim\frac{L^4}{3(2\pi)^4N^3}
\]
to vanish. With bounded odd index the same argument uses the coefficient of \(t^2\) in \(-\log(F_m/F_m(0))\), since the boundedly many negative roots escape. The corresponding tail is asymptotic to \(L^2/(4\pi^2N)\). More generally this last tail forces \(a\ge\limsup L^2/(4\pi^2N)\) for any limit of the product form in Section 3 with bounded odd index. These are necessary conditions only. The finite-window observations at \(N\) on the scale of \(e^L\) easily meet the growth requirements.
