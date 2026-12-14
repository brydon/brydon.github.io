# One fold connects the two Hopf endpoints

The numerical calculation in *Jet order* suggests a question about the whole arc. A local Bautin theorem produces a fold at each end. Why should the two pieces join? For the rational Monod family in that paper, a rescaled return map answers this for **every sufficiently small positive width**. The argument gives the leading location, shape and width of the bistable strip. It does not certify a numerical upper bound on the allowed width, so the particular continuation at \(10^{-3}\) remains numerical.

Two other consequences of the calculation illustrate how much freedom survives the restrictions on a feeding curve. In a compact range of rescaled amplitudes one can prescribe the limiting graph of enrichment against cycle amplitude, even keeping the original response unchanged around coexistence. A separate smooth construction produces infinitely many hyperbolic cycles for a single response and a single parameter pair.

## 1. A return calculation that keeps the full perturbation

Fix \(a>0,c\ge0\) and consider the planar equations
\[
 \dot x=\phi(x)(F(x)-y),\qquad \dot y=y(aq(x)-D),\quad
 \phi=cx+aq,\quad F=x(K-x)/\phi .
\]
A response is smooth on the nonnegative half-line, vanishes at zero, increases to 1 and has \(q'>0,\ q''<0\) for \(x>0\). Choose a baseline \(q_0\) and a density \(e_0>0\). Set
\[
 P=q-xq',\qquad K_H(q,e)=e+\frac{e\phi(e)}{aP(e)},\quad D=aq(e).
\]
At \(K=K_H\) the equilibrium has zero trace and height \(e^2/(aP(e))\). Unless otherwise indicated, a star refers to the baseline at \(e_0\) with these parameters. Write
\[
 Y=F_*,\quad b=g'_*,\quad g=(aq-D)/\phi,\quad
 \omega=\sqrt{Yb},\qquad
 \alpha=\frac{aP_*}{2\phi_*^2},\quad
 \beta=\frac{F'''_*-F''_*g''_*/b}{16},\quad
 \gamma=\frac{aY}{\phi_*}.
\]
Here \(F\) and \(g\) are differentiated at fixed parameters. In particular \(\alpha,\gamma,b>0\).

Use the scales
\[
 q_\delta(x)=q_0(x)+\delta^3 W_\delta((x-e_0)/\delta),\quad
 e=e_0+\delta z,\quad D=aq_\delta(e),\quad
 K=K_H(q_\delta,e)+\delta^2\kappa .
\]
Assume \(W_\delta(u)\) is jointly smooth down to \(\delta=0\) on bounded \(u\)-sets and put \(W=W_0\). We need no convergence of a response Taylor series. Let \(p(R)\) be the return to \(y=F(e)\) after a full turn, using \(R=(x-e)/\delta>0\) on this section.

**Return formula.** On compact sets of \(z,\kappa,R\) there is the smooth expansion
\[
 \frac{\omega}{2\pi\delta^2}\left(\frac{p(R)}{R}-1\right)
 =\mathcal D(z,\kappa,R^2)+O(\delta),
\]
\[
 \mathcal D(z,\kappa,R^2)
 =\alpha\kappa+\beta R^2-\frac{\gamma}{R}
 \left\langle \cos\theta\,
 [W(z+R\cos\theta)-W(z)-R\cos\theta\,W'(z)]\right\rangle .
 \tag{1}
\]
The brackets denote the mean over \(0\le\theta\le 2\pi\). Removable quotients at zero use smooth continuation. Remainders hold with any fixed number of derivatives in the displayed variables \(z,\kappa,R\).

**Proof.** Divide the vector field by \(\phi>0\) and write \(Y_e=F(e)\), \(b_e=g'(e)\). In the coordinates
\[
 X=(x-e)/\delta,\qquad V=\sqrt{Y_e/b_e}\,\log(y/Y_e)/\delta
\]
the limiting linear part is \((-\omega V,\omega X)\). The scaled field extends smoothly to \(\delta=0\) by divided differences. Polar angle therefore increases uniformly on bounded disks, and the angular differential equation for signed radius is smooth through radius zero.

Compare with the baseline at the **same** \(e\) and its own Hopf parameters, using its corresponding normalization. The height and \(b_e\) change by \(O(\delta^2)\). The skew linear frequency change has zero radial projection. The new \(X\) equation has an additional linear term \(2\alpha\delta^2\kappa X+O(\delta^3)\) because \(F'_K=aP/\phi^2\). For its nonlinear prey term, subtract the value and linear Taylor polynomial at \(e\) before dividing by \(\delta\). The smooth shift of \(K\) is \(O(\delta^2)\), hence contributes \(O(\delta^3)\) after that subtraction. Differentiating \(F\) with respect to the response value gives \(-aF/\phi\), so the other additional term is
\[
 -\delta^2\gamma[W(z+X)-W(z)-XW'(z)]+O(\delta^3).
\]
The nonlinear exponential in \(V\) changes only at order three. In the \(V\) equation the remaining order-two change depends only on \(X\), hence has zero mean radial projection by integration of \(\sin\theta\,f(R\cos\theta)\). For the difference of the two return maps at order two, smooth dependence of the angular equation allows evaluation on the unperturbed circle. Its radial velocity vanishes at order zero, so changing angular velocity gives no additional term at that order.

The baseline return divided by initial amplitude has quadratic coefficient \(2\pi\beta/\omega\) at \(e_0\). For a quick derivation introduce the signed coordinate \(s\) by \(bs^2/2=\int_{e_0}^x g\), with \(s'(e_0)=1\). Multiplication by \(dx/ds\) gives \(\dot s=F(x(s))-Ye^\eta,\ \dot\eta=bs\), where \(\eta=\log(y/Y)\). The even part of \(F(x(s))\) gives a reversible center under \(s\mapsto-s\). Indeed small orbits starting on \(s=0\) return to that line in half a turn and close by reflection. The cubic coefficient is \((F'''_*-F''_*g''_*/b)/6\), and the mean projection is \(\langle\cos^4\theta\rangle=3/8\). The tangent-to-identity section change preserves the leading cubic displacement. Evaluating the baseline at the drifting \(e\) changes this coefficient by only \(O(\delta)\). This proves (1).

### A squared-amplitude equation valid at zero

A full return need not be an odd function. To work smoothly in squared amplitude, let \(h\) send a signed section coordinate to its signed value after the next half turn. Thus \(p=h\circ h\) and \(h(R)=-R+O(\delta)\). Use a signed radius in the angular equation from angle 0 to angle \(\pi\), and negate its final value to recover the section coordinate. Negative initial data thereby describe turns starting on the opposite side. This gives a single smooth map through zero. Solve
\[
 \tfrac12[h(m+r)+h(m-r)]=m
\]
for \(m\) near zero by the implicit function theorem. The derivative of the left side minus the right side at \(\delta=0\) is \(-2\). The solution is smooth, even in \(r\), and \(m(0)=0\). Set
\[
 d=1+\frac{h(m+r)-h(m-r)}{2r},\qquad
 B_\delta(z,\kappa,r^2)=-\frac{\omega}{\pi\delta^2}d .
\]
Indeed for \(x=m+r\),
\[
 p(x)-x=rd\left(\int_0^1 h'(m-r+trd)\,dt-1\right).
\]
The parenthesis tends to \(-2\), and \(x/r\to1\) smoothly. Thus \(d\) is smoothly divisible by \(\delta^2\), and \(B_\delta=\mathcal D+O(\delta)\). This time the expansion holds in every fixed \(C^k\) norm in \(z,\kappa,u=r^2\), including at zero. A smooth even function is smooth in \(r^2\) up to zero by Taylor expansion with remainder, also with smooth parameters. For \(r>0\) these equations describe precisely the nearby cycles, since \(r\mapsto m+r\) is increasing. The sign of \(B_\delta\) equals that of the full displacement. At zero \(B_\delta(z,0,0)=0\) exactly because the linear half-return is \(-1\) at Hopf.


## 2. An actual fold connecting the endpoints

Take \(a=c=e_0=1,\ q_0=x/(1+x)\) and the paper's rational perturbation
\[
 q_\delta=q_0-\frac{x(x-1)^3}{12(1+((x-1)/\delta)^2)^3}.
\]
This is an admissible response for all sufficiently small positive \(\delta\). On \([0,2]\) its difference has \(C^2\) norm \(O(\delta)\) by rescaling. For \(x\ge2\) the differences in orders \(j=0,1,2\) are \(O(\delta^6 x^{-2-j})\), by factoring \((x-1)^6/\delta^6\) from the denominator. These estimates preserve both strict derivative signs. The endpoint values are exact.

Here \(W(t)=-t^3/[12(1+t^2)^3]\), \(Y=4,\ b=1/6,\ \alpha=1/18,\ \beta=-5/72,\ \gamma=8/3\). Put \(v=z^2\). Equation (1) becomes
\[
 \mathcal D=\kappa/18+(u/12)[G(v,u)-5/6],
\]
\[
 G(v,u)=\sum_{m,n\ge0}(-1)^{m+n}
 \binom{m+n+2}{2}\binom{2m+2n+3}{2m}
 \frac{8}{3}\frac{\binom{2n+4}{n+2}}{4^{n+2}}v^m u^n .
 \tag{2}
\]
Expand the rational response in powers of \(z+R\cos\theta\) and integrate termwise. The subtraction removes the linear term and only powers \(2n+3\) of \(R\cos\theta\) contribute. The series is absolutely convergent on \(0\le v\le 1/100,\ 0\le u\le1/10\).

**Certificate.** On this rectangle
\[
 G(0,0)=1,\qquad G_v(v,0)<-26,\qquad G(.01,0)<.721,\qquad
 G(v,.1)<.789,\qquad (uG)_{uu}<-2 .
 \tag{3}
\]
The companion file `check.py` checks these with rational arithmetic. Here is enough detail to reproduce the bounds. Truncate at \(m+n=22\). The absolute sum at degree \(l\) is at most
\(\binom{l+2}2\binom{2l+3}3(21/50)^{2l}\), since \(\binom{2l+3}{2m}\le\binom{2l+3}3\binom{2l}{2m}\), the normalized cosine moment is at most one and \(\sqrt v+\sqrt u<.42\). Multiplying this bound by \(100l(l+1)\) covers both differentiated tails by bounding each monomial at the upper corner. Successive majorant ratios are decreasing and less than \(1/2\) from \(l=23\) onward, so each omitted tail is under \(3\cdot10^{-6}\). Scale the rectangle to the unit square. A monomial \(t^m\) has Bernstein coefficient \(\binom i m/\binom{22}m\) at index \(i\) in degree 22. Take products in the two variables and bound by the largest coefficient, since the basis is nonnegative and sums to one. The four upper bounds before tails are, rounded upwards, \(-26.0423,.72019,.78799,-2.0680\).

**Conclusion.** For all sufficiently small positive \(\delta\), there is a single fold arc in this scaled neighborhood joining the two local Bautin points. At each intervening dilution the region between this fold and Hopf contains a stable equilibrium, a smaller repelling cycle and a larger attracting cycle. These are the only cycles in the specified amplitude window there. No global exclusion outside the window is intended.

In fact \(B_{\delta,\kappa}>0\), so the cycle equation is \(\kappa=k_\delta(z,u)\). Use any fixed compact \(\kappa\)-interval containing all the limiting graphs in its interior. Smooth implicit inversion on the compact box gives
\[
 k_\delta(z,u)=\tfrac32 u[5/6-G(z^2,u)]+O(\delta)
\]
with all fixed derivatives. By (3) this graph is strictly convex in \(u\), is zero at \(u=0\), and is positive at \(u=.1\). Its initial slope has exactly two simple zeros in \(|z|\le.1\), and is negative between them by persistence from the limit. The initial slope is the cubic displacement test up to a nonzero smooth factor. At a zero, the nonzero second \(u\)-derivative gives a nonzero quintic displacement. These are genuine Bautin points because \(D'(z)=\delta a q_\delta'(e)>0\) and \(K\) crosses Hopf transversely. The unique interior minimum for each intervening \(z\) is a nondegenerate fold, tending to zero amplitude at both ends. The displacement sign is that of \(\kappa-k_\delta\), giving the stated stability on each side of the minimum. All selected cycles are in the physical simplex for small widths by the strict margin at \((1,4)\).

For the endpoints, \(G(v,0)=(1-24v+45v^2-10v^3)/(1+v)^6\) gives \(e=1\pm0.0760555458\ldots\,\delta+O(\delta^2)\). At \(D=1/2\) one has exactly \(z=0\) and \(G(0,u)=(1+u)^{-5/2}\) by the binomial series. The minimizing \(u\) solves \((1-3u/2)/(1+u)^{7/2}=5/6\). Returning to the original prey section gives
\[
 r_{\rm prey}=0.1913352611\ldots\,\delta+O(\delta^2),\qquad
 K_{\rm fold}-7=-0.00443158048\ldots\,\delta^2+O(\delta^3).
\]
Thus the small enrichment width and much larger prey amplitude in the numerical experiment come from different powers of the perturbation width.


## 3. Prescribing cycles while keeping the response unchanged near the equilibrium

Return to an arbitrary baseline. Fix a compact squared-amplitude interval \([u_1,u_2]\subset(0,\infty)\). On this interval let \(f(u)\) be any smooth target, defined on a neighborhood. There are smooth admissible responses \(q_\delta\) with \(\|q_\delta-q_0\|_{C^2}=O(\delta)\) such that at \(D=D_*\) their cycle graphs are
\[
 K=K_*+\delta^2[f(u)+O(\delta)].
\]
The remainder inside the brackets holds in every fixed \(C^k\) norm. For each \(\delta\) the response agrees **identically** with the baseline in a neighborhood of \(e_0\), whose size can shrink with \(\delta\). Its change is supported entirely on the right of \(e_0\) in an arbitrarily short interval.

Indeed take a profile \(W\) compactly supported in \((0,\infty)\) and independent of width. At \(z=0\), the averaged term in (1) before multiplication by \(-\gamma\) is
\[
 L(u)=\frac{1}{2\pi u}\int_0^u \frac{W(\sqrt t)}{\sqrt{u-t}}\,dt .
\]
Choose \(L=(\beta u+\alpha f)/\gamma\) on the desired interval and extend smoothly with compact support in \((0,\infty)\). Set
\[
 W(\sqrt t)=2\frac{d}{dt}\int_0^t\frac{vL(v)}{\sqrt{t-v}}\,dv .
\]
This smooth function vanishes near zero. Cut it off smoothly beyond \(t>u_2\) and put \(W=0\) on the negative half-line. The inversion follows by applying the Abel integral twice and using \(\int_v^u[(u-t)(t-v)]^{-1/2}\,dt=\pi\). Differentiation commutes with this convolution since the input vanishes near zero. Now \(\mathcal D=\alpha(\kappa-f(u))\). The shape inequalities hold by the compact support and \(C^2\) bound. The conclusion follows by implicit inversion.

In particular, take \(f(u)=\pm\prod_{i=1}^N(u-u_i)\) with distinct \(u_i\) inside the interval. For **the original parameter pair** \(D_*,K_*\) there are at least \(N\) nested hyperbolic cycles, with displacements \(\delta\sqrt{u_i}+O(\delta^2)\). Each cycle is attracting when \(f'(u_i)>0\) and repelling when \(f'(u_i)<0\). All the equilibrium derivatives, including any nonzero first Lyapunov coefficient, are exactly the original ones. Nondegenerate critical points of \(f\) likewise give prescribed folds upon varying \(K\). Smallness in \(C^2\) leaves a strict nullcline maximum intact near \(e_0\) when the baseline has one. At a nondegenerate baseline Hopf point this freedom disappears locally under small \(C^3\) changes preserving the zero trace and equilibrium. To see this, write the flow from initial data \((r,0)\) in fixed linear coordinates as \((X(t,r),V(t,r))\). It is \(C^3\)-close on a fixed time interval about a revolution. The crossing equation \(V(t,r)/r=0\) is \(C^2\)-close by divided differences and transverse in \(t\) at zero. Hence the quotient of returned to initial radius is \(C^2\)-close. Its value and first derivative at zero are 1 and 0 by the zero trace and the square of the signed half map with derivative \(-1\). Its second derivative keeps strict sign on a common interval, excluding nonzero fixed points there.

### Rational versions with a single nullcline peak

For the Monod baseline the finite-cycle conclusion holds with rational responses agreeing to **any prescribed finite jet** at \(e_0\), and having just one nullcline maximum at \(K_*\). First fix the smooth construction with enough room in the error budget. Its \(H=x^2q''+2(q-xq')\) is strictly positive everywhere because the change is supported close to \(e_0\) and \(H_0=2x^3/(1+x)^3\). In the coordinate \(t=x/(1+x)\), the smooth law becomes \(t+w(t)\) with \(w\) supported away from \(0,1,t_0=e_0/(1+e_0)\). Divide \(w\) by \(t^3(1-t)(t-t_0)^{M+1}\) with \(M\ge2\) the desired jet order. Approximate the smooth quotient in \(C^3[0,1]\) by polynomials (approximate its third derivative uniformly and integrate three times). Restore the factors. The resulting \(Q(t)\) gives a rational response preserving the jet and endpoint values. Positive slope and negative curvature follow from strict positivity of \(Q'\) and strict negativity of \((1-t)Q''-2Q'\) on the compact interval for the original smooth construction. The global \(C^2\) error in \(x\) tends to zero. Near zero use \(H'=x^2q'''\) and positivity of the baseline third derivative there. On the remainder, including \(t=1\), use uniform convergence of
\[
 H=t^2(1-t)[(1-t)Q''-2Q']+2[Q-t(1-t)Q'].
\]
Thus \(K_H'(x)=\phi H/(aP^2)>0\). At \(K_*\) the only stationary point is the retained maximum. The selected hyperbolic cycles persist under sufficiently close approximation at those same parameters. No uniform degree bound is claimed.

## 4. One smooth response with infinitely many isolated cycles

For this conclusion one must allow the equilibrium germ to change if the baseline is a nondegenerate Hopf point. We keep its **two-jet** and can stay arbitrarily close in \(C^2\). In fact, two smooth admissible laws can agree to every order at coexistence while one gives a center and the other has infinitely many nested hyperbolic cycles accumulating there.

**Make a center.** Keep \(D_*,K_*\) fixed and put \(N=x(K_*-x)\), \(h_0=(cx+D_*)/N\). The identity \(g=1-h_0 F\) removes the apparent dependence between the two nonlinearities. Solve the regular linear equation
\[
 F'=\lambda(1-h_0 F),\qquad F(e_0)=Y,\qquad
 \lambda=F''_*/b .
\]
It gives \(F'(e_0)=0\) and \(F''(e_0)=F''_*\), since \(b=-h_0'(e_0)Y\). Recover \(q=(N/F-cx)/a\). This law matches the original two-jet. The difference is \(O((x-e_0)^3)\) with corresponding Taylor bounds on its first two derivatives. Gluing to the baseline by a cutoff on a small interval thus costs arbitrarily little in \(C^2\) and preserves the shape restrictions. On a smaller interval, use the signed coordinate defined earlier. Integration gives exactly \(F=Y+\lambda b s^2/2\), hence a reversible center.

**Insert cycles on successively smaller scales.** The following local insertion works for any law agreeing with this center sufficiently near coexistence. Choose a nonnegative nonzero smooth bump \(w\) supported in \((1/4,1/2)\). Let
\[
 A_j(R)=\int_0^{R}\frac{t^j w(t)}{\sqrt{R^2-t^2}}\,dt,\qquad
 W(t)=w(t)\big[t-A_2(1)/A_1(1)\big].
\]
Near \(R=1\), \(A_2/A_1\) has strictly negative derivative. Indeed it is the mean of \(t\) under the probability density proportional to \(tw(t)/\sqrt{R^2-t^2}\), and the derivative of that mean is the covariance of \(t\) with the strictly decreasing function \(-R/(R^2-t^2)\). Thus the mean \(\langle\cos\theta W(R\cos\theta)\rangle\) has a simple zero at \(R=1\).

Now add \(\tau\rho W((x-e_0)/\rho)\) to the response, with fixed small \(\rho>0\) and variable small \(\tau\). In the scaled coordinates of Section 1 at \(\delta=\rho,z=0,\kappa=0\), the return minus the initial radius vanishes identically near \(R=1\) at \(\tau=0\) because the trajectories lie in the center neighborhood. Its derivative in \(\tau\), as \(\rho\to0\), tends smoothly to
\[
 -\frac{2\pi\gamma}{\omega}\langle\cos\theta\,W(R\cos\theta)\rangle .
\]
This follows directly by differentiating the scaled vector field. The \(X\)-component changes at leading order by \(-\gamma W(X)\), the \(V\)-component by a function of \(X\) alone, and the unperturbed scaled trajectories limit to circles. The support avoids the equilibrium, so all centering parameters are unchanged. For small fixed \(\rho\) the derivative has a simple zero near 1. Divide the displacement by \(\tau\) smoothly and apply the implicit function theorem. Any sufficiently small nonzero \(\tau\) creates a hyperbolic cycle near that radius, with stability selected by its sign. At fixed \(\rho\) the perturbation can be arbitrarily small in every specified finite norm.

Repeat on successively smaller scales, always inside the unchanged center neighborhood and inside all earlier cycles. Choose disjoint shrinking annuli for the cycles in fixed physical coordinates, using the positive limiting aspect ratio of the ellipses. At step \(j\) make the change smaller than \(2^{-j}\) in \(C^{j+2}\), and reserve a positive \(C^1\) persistence radius for each cycle inside its annulus. For instance, require each later step \(k>j\) to cost less than \(2^{j-k-1}\) times that radius in \(C^1\). These finitely many restrictions at each step are compatible with the insertion. Take a similarly summable \(C^2\) budget for the shape and distance requirements. The limit is smooth, retains every derivative of the center law at \(e_0\), and preserves a hyperbolic cycle in each annulus. An infinite sequence of hyperbolic cycles accumulating at the equilibrium is impossible for an analytic response by analyticity of its signed return. This last construction uses genuine smooth flatness.

## Context and reproducibility

[Zegeling and Kooij](https://doi.org/10.1007/s12346-021-00501-w) discuss multiple-cycle mechanisms in generalized predator–prey systems. [Zhenyu Sun’s preprint](https://hexagonmath.org/pdf/2611.00397v1) gives closely related germ-preserving and infinite-cycle results when prey per-capita growth varies and predation is fixed and linear. Here logistic prey growth and physical parameters can stay fixed while the increasing, strictly concave, saturating feeding law changes. Its simultaneous appearance in both equations is essential in the derivation of (1) and the center equation. No priority or exact global cycle-count claim is intended.

Run `python check.py` with the standard library for the rational polynomial certificate in Section 2. The small-width conclusions follow from smooth dependence and compactness. An independent numerical check in `return_check.py` uses a 40-digit decimal fourth-order Runge–Kutta integration of the original field in angular coordinates. It compares the full return with (1) at three settings and widths \(0.001,0.0005,0.00025\). In each sample the discrepancy in the scaled return approximately halves at each step. Changing from 256 to 512 angular steps changes that return by less than \(4\cdot10^{-12}\). This checks normalization numerically and does not establish a rigorous finite-width error bound.
