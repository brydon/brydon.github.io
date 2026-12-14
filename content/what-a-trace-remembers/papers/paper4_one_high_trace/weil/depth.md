# What exponential growth of the finite Weil spectrum would measure

## Setting and result

Let \(L\to\infty\) be the full length of the log window and let \(N=N(L)\) satisfy \(N/L\to\infty\). On \([-L/2,L/2]\) take the real span of the cosines at frequencies \(\omega_k=2\pi k/L\), \(0\le k\le N\). Extend by zero. Denote the Fourier transform by \(F(z)=\int f(x)e^{izx}\,dx\), with norm \(\|F\|^2=\int_{\mathbb R} F(t)^2\,dt/(2\pi)\). Write \(Z\) for the multiset of all complex ordinates, so \(\xi(1/2+iz)=0\) for \(z\in Z\). The finite even Weil form and its eigenvalues are
\[
 Q(F,G)=\sum_{z\in Z}F(z)G(z),\qquad
 \lambda_1\le\lambda_2\le\cdots\le\lambda_{N+1}.
\]
For the uncut archimedean term this is [Groskin's finite explicit formula, Theorem 2.5](https://arxiv.org/pdf/2607.02828). In particular there is **no conjugation of the argument** in this real even formula. The sum converges absolutely by the decay \(O_{f,L}(1/|z|)\) in the strip and the classical zero count in unit height intervals. We use only this exact form. A numerical archimedean cutoff would change the argument.

Use one representative \(z\) with \(\Re z>0,\ \Im z>0\) for each **distinct** off-line quartet. Put \(b(z)=\Im z\), its distance to the line. For fixed \(j\ge1\), if at least \(j\) such quartets exist, put
\[
 \beta_j=\sup_{z_1,\ldots,z_j\ {\rm distinct}}\min_i b(z_i).
\]
This definition also handles a supremum not attained by any zero.

**Finite spectral dichotomy.** If at least \(j\) quartets exist, \(\lambda_j<0\) eventually and
\[
 \liminf_{L\to\infty}\frac{\log(-\lambda_j)}L\ge\beta_j .
\]
If additionally \(\log\log(3+N)=o(L)\), the limit exists and equals \(\beta_j\). This mild upper growth condition includes \(N\) polynomial in the prime cutoff \(e^L\). If fewer than \(j\) quartets exist, then \(\lambda_j>0\) at every window with \(N+1\ge j\), and for every \(A>0\)
\[
 \lambda_j=O_{A,j}(e^{-AL}).
\]
There is no Riemann hypothesis or simplicity assumption. This dichotomy does not decide which case holds. For instance, a finite set of exceptional zeros would supply one negative eigenvalue per quartet in every sufficiently large even truncation.

**Weak escape.** If RH is false, every sequence of unit even ground states converges weakly to zero in \(L^2(\mathbb R)\). This holds for the functions and for their transforms, for any \(N/L\to\infty\), with no upper growth restriction. Thus even one nonzero weak subsequential limit would imply RH. No such limit is assumed to exist.

## A family of exact tests

For \(M=\lfloor\kappa L\rfloor\) with fixed \(\kappa>0\) set
\[
 W_M(z)=\frac{\sin(Lz/2)}{Lz/2}
   \prod_{k=1}^M(1-z^2/\omega_k^2)^{-1}
 =\prod_{k>M}(1-z^2/\omega_k^2).
\]
It is the Fourier transform of \(\cos^{2M}(\pi x/L)\) on the window, normalized to have integral one. This follows by integrating its finite cosine expansion, or by partial fractions and its \(O_M(|t|^{-2M-1})\) decay on the real line. Consequently \(|W_M(t)|\le1\) there. Each \(W_M(z)P(z^2)\), \(\deg P\le M\), belongs to the space with \(M\) harmonics by partial fractions. The hypothesis on \(N\) makes these tests admissible eventually.

Three estimates suffice.

1. For \(|\Im z|\le1/2,\ |z|\ge R\ge\max(1,4\pi\kappa)\),
\[
 |W_M(z)|\le \frac{2e^{L/4}}{L|z|}
       \left(\frac{8\pi^2\kappa^2}{|z|^2}\right)^M .
\]
Indeed \(|1-z^2/\omega_k^2|\ge |z|^2/(2\omega_k^2)\). Given \(A>0\), choose \(R\) so large that \(\kappa\log(R^2/(8\pi^2\kappa^2))>A+2\). Separating out \((R/|z|)^{2M}\) gives, for every **fixed** \(d\),
\[
 \sum_{z\in Z,\,|z|\ge R}|W_M(z)|^2(1+|z|)^{4d}
 +\int_{|t|\ge R}|W_M(t)|^2(1+|t|)^{4d}dt
 =O_{\kappa,R,d}(e^{-2AL}).
\]
Use \(2M>2d+3\) and the zero count. The order of choices matters. First choose \(R\). A possibly huge \(d\) depending on \(R\) is then allowed as long as \(L\) tends to infinity last.
2. At a fixed off-line \(z\) of depth \(b>0\),
\[
 \liminf_{L\to\infty} L^{-1}\log |W_M(z)|
 \ge b/2-\eta_\kappa(z),\quad
 \eta_\kappa(z)=2\kappa[1+\log(1+|z|/(2\pi\kappa))].
\]
The sine has modulus at least \(\sinh(bL/2)\). Bound the denominator product by
\((M+|z|L/(2\pi))^{2M}/(M!)^2\) and use \(M!\ge(M/e)^M\). In particular \(\eta_\kappa(z)\to0\) as \(\kappa\downarrow0\).
3. For \(|t|\le1/L\), \(W_M(t)\ge \cos(1/2)>0\) by positivity of its defining integral.

## Negative eigenvalues

For any \(a<\beta_j\) with \(a>0\), choose \(j\) quartets with minimum depth greater than \(a\), and then \(\kappa>0\) small enough that all \(j\) lower exponents in estimate 2 exceed \(a/2\). Choose \(R\) exceeding the selected moduli so estimate 1 holds with \(A=1\). For \(u\in\mathbb R^j\), interpolate a polynomial \(P_u\) at the finitely many distinct squared ordinates of modulus \(|z|<R\). Specify \(P_u(z_i^2)=i u_i/W_M(z_i)\), impose conjugate data at the conjugates, and use zero elsewhere. These nodes are closed under conjugation and the selected squared ordinates are nonreal. The unique interpolant of degree below the number of nodes has real coefficients, each \(O_R(e^{-aL/2}|u|)\), by the fixed interpolation matrix.

For \(F_u(z)=W_M(z)P_u(z^2)\), estimates 1 and \(|W_M(t)|\le1\) give \(\|F_u\|^2\ll_R e^{-aL}|u|^2\). Meanwhile
\[
 Q(F_u,F_u)=-4\sum_i m_i u_i^2+o(1)|u|^2,
\]
where \(m_i\) is the multiplicity of the selected zero. These \(F_u\) span a \(j\)-dimensional real subspace. The min–max principle gives \(\lambda_j\le-c_R e^{aL}\). Let \(a\uparrow\beta_j\).

For the reverse bound, omit by linear constraints the negative contributions of all quartets strictly deeper than \(\beta_j\). There are at most \(j-1\). Each constraint \(\Im F(z)=0\) makes the contribution \(4m\Re(F(z)^2)\) nonnegative. For any \(b\in[0,1/2]\) and any unit \(F\), one has
\[
 \sum_{z\in Z,\,|\Im z|\le b}|F(z)|^2
 \ll L\log(3+N/L)e^{bL}\qquad(L\ge2).
\]
Indeed apply the disk mean-value bound to \(|F|^2\) at radius \(1/L\). Disk overlap at real part \(t\) is \(O(\log(2+|t|))\) by Riemann–von Mangoldt. For \(|y|\le b+1/L\), Plancherel gives \(\int|F(t+iy)|^2dt\le 2\pi e^{|y|L}\). Past \(T=2+4\pi N/L\) integrate each harmonic directly and apply Cauchy–Schwarz to the coefficients to get
\[
 |F(t+iy)|\ll \sqrt{(N+1)/L}\,e^{|y|L/2}/|t|
 \quad (|t|\ge T).
\]
Integrating with the logarithmic weight thus costs \(O(\log(3+N/L)e^{|y|L})\) on each horizontal line. The vertical integration has width \(O(1)\), but the integral of \(e^{|y|L}\) is \(O(e^{bL}/L)\). This proves the bound. Apply it at \(b=\beta_j\) on the constrained subspace and use min–max. The stated condition on growth removes the prefactor in the exponential rate.

## The first eigenvalue beyond the negative directions

Suppose there are \(s<j\) exceptional quartets. Impose \(\Im F(z)=0\) at all \(s\). On this codimension-at-most-\(s\) subspace, the contribution of each quartet is nonnegative. Some real ordinate must contribute strictly positively for nonzero \(F\). Indeed the real zeros of any nonzero finite transform consist of the unused sine grid plus finitely many polynomial roots. The [Hlawka equidistribution theorem, as recalled here](https://arxiv.org/pdf/1511.06814#page=1) applied with \(L/(2\pi)\) gives infinitely many ordinates outside that grid. Hence \(\lambda_j>0\).

For any \(A>0\) take \(\kappa=1\), choose \(R\) using estimate 1, and fix a real polynomial \(P\) with \(P(0)=1\) vanishing at every squared ordinate for \(|z|<R\). Test the \(j\)-dimensional space
\[
 W_M(t)P(t^2)\sum_{k=0}^{j-1}u_k t^{2k}.
\]
Its form is \(O(e^{-2AL}|u|^2)\) in absolute value. By estimate 3, continuity of \(P\) and scaling \(t=x/L\), its squared norm is at least \(c_j L^{-1-4(j-1)}|u|^2\), using positive definiteness of the Gram matrix of \(1,x^2,\ldots,x^{2j-2}\) on \([-1,1]\). Min–max proves the claim.

## Why an off-line zero would force weak escape

Assume \(\beta=\beta_1>0\). Let \(f_L\) be any unit even ground state. Take an even real Schwartz test \(h\) with compactly supported Fourier transform, and form
\[
 h_L(x)=\cos^{2\lceil L\rceil}(\pi x/L)\sum_{n\in\mathbb Z}h(x+nL)
 \quad(|x|\le L/2),
\]
extended by zero. Its periodization has only \(O_h(L)\) harmonics by its Fourier coefficients, so \(h_L\) is eventually admissible. The translates with \(n\ne0\) have negligible \(L^2\) norm on the window by Schwartz decay, and the cosine factor tends to one on compacts. Thus \(h_L\to h\) strongly.

Write \(H_L=\widehat h_L\). For \(z\in Z\), the inequality \(\cos u\le e^{-u^2/2}\) on \([-\pi/2,\pi/2]\) gives
\[
 |H_L(z)|\ll_h \frac{L}{1+|z|^2}
   \exp\!\left(\frac{\beta^2 L}{4\pi^2}+O(1)\right).
\]
To see this for large \(|z|\), integrate twice by parts. Both boundary terms vanish. The first two derivatives of the periodization are uniformly bounded, and those of the cosine power are bounded by a constant times \(\cos^{2\lceil L\rceil-2}(\pi x/L)\). Complete the square in \(\beta|x|-\pi^2(\lceil L\rceil-1)x^2/L^2\).

Cauchy–Schwarz gives \(|F_L(z)|\le\sqrt L\,e^{\beta L/2}\). The eigenvector equation now yields
\[
 |\lambda_1\langle f_L,h_L\rangle|
 =|Q(F_L,H_L)|\ll_h L^{3/2}
 e^{(\beta/2+\beta^2/(4\pi^2))L}.
\]
The exponent is strictly below \(\beta\), so the lower growth bound on \(-\lambda_1\) forces the inner product to zero. Strong convergence of the tests and density prove weak escape.

## An isolated deepest quartet would have an oscillating prefactor

Here impose the additional **hypothetical** condition that one quartet represented by \(z=\tau+ib\) has multiplicity \(m\) and all remaining zeros have depths at most \(b'<b\). The same analysis applies to an artificial quartet inserted into an all-real configuration with the usual local counting bound. Assume \(\log\log(3+N)=o(L)\) as well. Write
\[
 p_L=\frac{i e^{-i\tau L}}{z}.
\]
Then
\[
 e^{-bL}\lambda_1
 =\frac m2\left(\Re p_L-\sqrt{b^{-2}-(\Im p_L)^2}\right)+o(1).
\]
In particular a pure exponential with a constant prefactor would miss a persistent oscillation. Neither the existence of this quartet nor the depth gap is claimed for zeta.

For the proof write \(u+iv=\cos(zx)\) on the log window and project \(u,v\) orthogonally onto the even Galerkin space, obtaining \(u_N,v_N\). The quartet contributes the rank-two operator \(4m(u_N\otimes u_N-v_N\otimes v_N)\). Its nonzero eigenvalues are
\[
 2m\left(\Re C_N\pm\sqrt{A_N^2-(\Im C_N)^2}\right),
\quad A_N=\|u_N\|^2+\|v_N\|^2,\quad
 C_N=\int (u_N+iv_N)^2 dx ,
\]
by the trace and determinant on the two-dimensional span. The unprojected integrals are
\[
 A=\frac{\sinh(bL)}{2b}+\frac{\sin(\tau L)}{2\tau},
\qquad C=\frac L2+\frac{\sin(zL)}{2z}.
\]
For \(k>N\) the cosine coefficient in an orthonormal basis has size \(O_z(e^{bL/2}/(\sqrt L\,\omega_k^2))\) by the elementary cosine integral. Orthogonality gives
\[
 |A_N-A|+|C_N-C|\ll_z e^{bL}(L/N)^3.
\]
Since \(b^{-1}>|z|^{-1}\), the two eigenvalues have opposite signs and magnitudes uniformly comparable to \(e^{bL}\) for large \(L\). The remaining operator has norm \(O(L\log(3+N/L)e^{b'L})=o(e^{bL})\) by the disk estimate. This proves the expression and shows that a unit even ground vector differs in norm by \(o(1)\) from the span of \(u_N,v_N\), by projecting its eigenvector equation to the perpendicular complement.

The smallest eigenvalue of the Gram matrix of \(u_N,v_N\) is \((A_N-|C_N|)/2\gg_z e^{bL}\). Hence the two coordinates of that approximation are \(O_z(e^{-bL/2})\). One can replace \(u_N,v_N\) by \(u,v\) at cost \(o(1)\) in norm. From \(|\cos(zx)|\le e^{b|x|}\), for each fixed \(r>0\) one obtains
\[
 \limsup_{L\to\infty}
   \int_{|x|\le L/2-r}|f_L(x)|^2\,dx \ll_z e^{-2br}.
\]
Thus this scenario predicts concentration within bounded distances of the two endpoints.

## Scope

The finite explicit formula and the general link between negative indices and exceptional zeros are prior work. See [Groskin](https://arxiv.org/pdf/2607.02828) and the discussion of Bombieri and Suzuki in [Skelly](https://www.alphaxiv.org/abs/2611.localized-weil-spectral-edge.pdf#page=9). The proposed refinements here concern the depth exponent at **each fixed index**, all paths with growing band subject to the stated mild upper restriction for the equality, and weak escape of the even ground states. A targeted search did not settle priority. All arguments above concern finite trigonometric spaces. None uses a conjectured prolate eigenvalue asymptotic or an asserted ground-state limit.
