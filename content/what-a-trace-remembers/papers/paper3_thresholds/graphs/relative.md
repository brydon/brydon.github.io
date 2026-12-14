# Subtracting two quantum graphs

## What subtraction buys

For a finite cutoff \(X\), a difference of spectra can reproduce all the specified prime harmonics through length \(\log X\) and the leading smooth zeta density at the reference height \(2\pi X\). The two scattering matrices are energy-independent. Three facts qualify this statement.

1. **Exact mean, integer labels.** For all sufficiently large integer \(X\), the sharp minimum of the sum of the two graph lengths is
\[
 2\vartheta(X)-2\log P_X+\log X \sim 2X.
\]
Here \(\vartheta(X)=\sum_{p\le X}\log p\), and \(P_X\) is specified below. Both positive and negative graphs have length asymptotic to \(X\) at this minimum. The same sharp bound applies to \(2\pi\) times the mean total variation of the signed spectrum, **after canceling all coincident eigenvalues**.
2. **Approximate mean.** With integer labels, exact prime harmonics and an error of \(O(\log X/X)\) in the net length, the sharp minimum total length drops to \(\vartheta(X)\sim X\). Just one channel per prime suffices. The same method gives the exact mean with one extra unrestricted channel above the cutoff and total length \(\vartheta(X)+\log X+o(1)\).
3. **Positivity.** A net length of \(\log X\) forces contributions of negative multiplicity, even after coincident eigenvalues are canceled. Their lower uniform density is at least \(0.000955\) times the net density for sufficiently large cutoffs. The obstruction holds for arbitrary lengths if the entire frequency band is prescribed. The threshold for a nonnegative measure with these data is asymptotic to \(\sqrt X\) in the length normalization. This is a different question from minimizing graph length.

Every construction here depends on the cutoff. On a fixed finite pair of graphs, the net smooth density is constant in energy. Matching it at a reference height does not give the full Riemann–von Mangoldt law.

## Normalizations and prior work

Each directed interval has length \(\ell_b=\log n_b\), with integer \(n_b\ge2\) unless a different assumption is stated. The outgoing amplitudes at the common vertex are obtained from the incoming amplitudes by a fixed unitary \(U\). The self-adjoint first-order operator on the intervals is \(-i\,d/dx\). Its eigenvalues on the full real line solve
\[
 \det(I-\operatorname{diag}(e^{iE\ell_b})U)=0.
\]
Eigenphases advance at rates given by expectations of the positive diagonal length matrix, with sum \(\sum_b\ell_b\). Expanding the periodic delta at the phase crossings gives the smooth spectral density \(\sum_b\ell_b/(2\pi)\). The nonzero frequency coefficients can equivalently be extracted from
\[
 -\log\det(I-\operatorname{diag}(n_b^{-s})U)
 =\sum_{k\ge1}\frac{\operatorname{tr}((\operatorname{diag}(n_b^{-s})U)^k)}k
 =\sum_{n\ge2}c_n n^{-s}.
\]
This identity may be used formally up to any finite length. The coefficient of \(e^{iE\log n}\) in the density is \((\log n)c_n/(2\pi)\), with its conjugate at the negative frequency. To justify the expansion, one may first insert an Abel factor \(\rho^{|k|}\), \(0<\rho<1\), in the Fourier series of each periodic delta. The resulting Poisson kernels, multiplied by the respective phase speeds, converge to the crossing measures as \(\rho\uparrow1\). Their masses on unit intervals are uniformly bounded by monotonicity and bounded phase speeds, so convergence also holds on Schwartz tests. The positive \(k\) term summed over eigenphases is \(\rho^k/(2\pi i k)\) times the energy derivative of the trace of the \(k\)th power of the evolution matrix. On any bounded frequency interval only finitely many \(k\) contribute, since the minimum channel length is positive. This gives the coefficient formula.

Write \(\mu=\mu_+-\mu_-\) for the difference of two such counting measures. Let \(L_+,L_-\) be the lengths of the two graphs, \(T=L_+-L_-\) their difference and \(B=L_++L_-\) their sum. Require the complex coefficient differences, including the absence of spurious harmonics,
\[
 c_n^+-c_n^-=
 \begin{cases}
 -p^{-m/2}/m& n=p^m\le X,\\
 0&2\le n\le X\text{ otherwise}.
 \end{cases}                                                   \tag{1}
\]
Then the target smooth coefficient is \(T/(2\pi)\), where \(T=\log X\) corresponds to the leading term \(\log(E/(2\pi))/(2\pi)\) at \(E=2\pi X\). This is a finite coefficient problem and requires no convergence of the Euler product on the critical line.

[Berry and Keating, equations (2.5)–(2.13)](https://empslocal.ex.ac.uk/people/staff/mrwatkin/zeta/berry-keating1.pdf) give the underlying density comparison. [Kuipers, Hummel and Richter, pp. 4–5](https://arxiv.org/pdf/1307.6055#page=4) explicitly discuss subtracting a divergent smooth part, the constant Weyl term and the possibility of sharing bonds. [Endres and Steiner](https://arxiv.org/abs/0912.3183) analyze the Weyl obstruction for compact graphs. [Connes](https://arxiv.org/abs/math/9811068) develops an absorption interpretation in an adelic framework. Here the subtracted object is itself the complete counting measure of another finite graph. No priority claim is made for the resulting optimization problem.

## 1. Exact target in the integer model

Set \(R_p=\lfloor\log X/\log p\rfloor\) and \(k_p=v_p(X)\) for primes \(p\le X\). Each \(p^{R_p}>\sqrt X\), since otherwise \(p^{R_p+1}\le X\). Thus at most one prime satisfies \(p^{R_p}\mid X\). Define \(P_X\) as that prime if it exists, and 1 otherwise.

**Theorem 1.** For integer \(X\ge2\), any pair of integer-labeled graphs satisfying (1) and \(T=\log X\) obeys
\[
 L_-\ge\vartheta(X)-\log P_X,\qquad
 L_+\ge\vartheta(X)-\log P_X+\log X.
\]
Both bounds can be attained simultaneously for every sufficiently large \(X\), using only channel labels at most \(X\).

**Lower bound.** Put \(N_\pm=\prod_{b\in G_\pm} n_b\) for graphs \(G_+,G_-\). Exact matching of the smooth term says \(N_+=X N_-\). If \(p\nmid N_-\), all the repetitions of \(p\) must come entirely from the positive graph. Any walk of product \(p^m\) visits only channels labeled by powers of \(p\). Compress the positive scattering matrix to those channels, denoting the principal submatrix by \(U_p\). It need not be unitary. With \(n_b=p^{a_b}\), let
\[
 D_p(z)=\det(I-\operatorname{diag}(z^{a_b})U_p).
\]
Since \(-\log D_p(z)\) has initial coefficients \(-p^{-m/2}/m\), one gets
\[
 D_p(z)\equiv(1-p^{-1/2}z)^{-1}\pmod{z^{R_p+1}} .
\]
In particular \(v_p(N_+)\ge\sum a_b\ge\deg D_p\ge R_p\). But \(p\nmid N_-\) also implies \(v_p(N_+)=k_p\le R_p\). Hence only \(P_X\) can be absent from \(N_-\). Taking logarithms gives the result. This proof allows arbitrary coupling, redundant channels and composite labels.

**Construction.** Use the following diagonal entries inside mixed unitary blocks.

* For \(p\ne P_X\), put one channel of label \(p\) on the negative graph with diagonal entry \(p^{-1/2}\). On the positive graph use one channel of label \(p^{k_p+1}\) with diagonal entry zero. Here \(k_p+1\le R_p\).
* For \(p=P_X>1\), put \(R_p\) channels of label \(p\) on the positive graph. Prescribe diagonal entries \(p^{-1/2}\exp(2\pi i a/(R_p+1))\) for \(1\le a\le R_p\). No negative channel is needed for this prime.

In each graph put these channels in blocks where the product of the labels of any two distinct channels exceeds \(X\). Every contributing walk then repeats a single diagonal entry. In the first case the negative graph gives the required sign and **all** repetitions from one compressed entry. In the second, the omitted-root sum gives \(\sum_{a=1}^{R_p}e^{2\pi i am/(R_p+1)}=-1\) for \(1\le m\le R_p\). The product valuations are exactly those required for equality in the lower bound.

**Completing the blocks.** Give each channel labeled at most \(\sqrt X\) two unused helpers labeled by primes greater than \(X/2\), making a triple. Such helper primes have \(k_p=0\) except for a possible single exception, which can be left out. Their number is asymptotic to \(X/(2\log X)\) by the prime number theorem, while the number of small channels is \(O(\sqrt X+\log X)\). Group the remaining large labels into triples and blocks of five. Every integer at least 8 is a sum of threes and fives. All pair products exceed the cutoff.

For completeness, in a block of odd size \(h=3,5\), prescribe diagonal \(a_i e^{i\phi_i}\), allowing \(a_i=0\). Put
\[
 c=-\frac{1+\sum a_i}{h-1},\qquad v_i=\sqrt{\frac{-a_i-c}{1-c}} .
\]
For \(-1\le c\le-\max a_i\) this gives a real unit vector. Fix \(v\), rotate each mutually orthogonal two-plane in \(v^\perp\) by \(\arccos c\), then multiply row \(i\) by \(-e^{i\phi_i}\). The rotation has symmetric part \(cI+(1-c)vv^\top\), hence diagonal \(-a_i\). This gives the required unitary. In small triples the sum of the three moduli is at most \(1/\sqrt2+2\sqrt{2/X}<1\) for large \(X\). Also \(2\max a_i\le1+\sum a_i\). In the remaining blocks all moduli are at most \(X^{-1/4}\), so the inequalities hold for large \(X\).

## 2. The cost of approximating the target

**Theorem 2.** For every sufficiently large \(X\) and any specified \(T_0=O(\log X)\), (1) is achievable using exactly \(\pi(X)\) channels of total length \(B=\vartheta(X)\) and
\[
 |T-T_0|=O(\log X/X).
\]
Both the number of channels and total length are minimal even with no constraint on \(T\). With arbitrary additional lengths allowed strictly above \(\log X\), the exact target \(T=\log X\) for integer \(X\) has infimum between \(\vartheta(X)+\log X\) and \(\vartheta(X)+\log X+O(\log X/X)\) for all sufficiently large \(X\).

**Proof.** A nonzero coefficient at each prime in the integer model requires an actual channel with that label somewhere. This proves the elementary lower bounds. Give each prime exactly one channel. Put primes at most \(\sqrt X\) on the negative side with two unused helpers above \(X/2\) per prime. For every remaining large prime either side is possible. Use \(+p^{-1/2}\) on the negative side or \(-p^{-1/2}\) on the positive side. Only the first repetition matters for these large primes. The block construction above works as long as enough large primes remain on each side.

Here are details of the sign allocation, to make the rate independent of any short-interval prime conjecture. In a pair \(a<b\) of primes assigned opposite signs, exchanging them changes \(T\) by \(2\log(b/a)\) in either direction by a suitable initial choice. Reserve the following disjoint families. Constants are absolute and \(L=\log X\).

1. **Small steps.** Use consecutive disjoint pairs in \([X/4,X/3]\). There are \(\gg X/L\) of them. Their gaps sum to at most \(X\), so discarding those with gap greater than \(C L\) leaves \(\gg X/L\) pairs for large enough fixed \(C\). The remaining swap sizes are \(O(L/X)\) and their sum is \(\gg 1/L\).
2. **Intermediate steps.** In \([X/8,X/6]\), form blocks of \(2k\) consecutive primes with \(k=\lceil L\rceil\), discarding any last incomplete block. Pair each prime in a first half with its counterpart \(k\) ranks later. The sum of gaps is at most \(kX\), because each adjacent spacing occurs at most \(k\) times. Discard gaps greater than \(C' L^2\) for sufficiently large fixed \(C'\). There remain \(\gg X/L\) pairs, each with gap at least \(k\). Their swap sizes are \(O(L^2/X)\) and their sum is at least some fixed \(c_0>0\).
3. **Constant steps.** Pick two disjoint short fixed subintervals of \((1/3,1/2)\) with a positive gap so small that every pair across them has \(2\log(b/a)<c_0/2\) after scaling by \(X\). Each step is bounded below by a positive constant as well. Reserve \(O(L)\) such pairs of primes so their total step exceeds \(4L\). The prime number theorem provides enough primes in both intervals.

For the constant steps use two such batches, one initially oriented to increase \(T\), the other to decrease it. Orient the intermediate and small steps to increase \(T\). The sum of the absolute initial contributions of these reserved pairs is \(O(L)\), by the gap bounds above. The fixed small-prime triples contribute \(O(\sqrt X\,L)\). Assign all other primes greedily, choosing the sign that minimizes the resulting absolute discrepancy from \(T_0\). The available total weight is \(\gg X\) and each step is at most \(L\). The discrepancy falls by the full weight at each step until it is at most \(L\), then stays at most \(L\). Each side has \(\gg X/L\) large primes since the final net is \(O(L)\).

Use one batch of constant steps to put \(T\) at or just below \(T_0\), with shortfall less than \(c_0/2\). If initially above \(T_0\), cross it using decreasing steps. If below, stop before overshooting. Next use increasing intermediate steps without overshooting, obtaining a shortfall \(O(L^2/X)\). Finally do the same with the small steps, whose sum exceeds that shortfall for large \(X\). This proves the theorem. Only opposite-sign pairs were swapped, so group sizes remain unchanged.

For the unrestricted-length supplement, the small-step error bound is uniform for \(|T_0|\le3L\). Aim first at \(T_0=2L+C''L/X\) with \(C''\) larger than that error constant. A single negative channel of length \(T-L>L\) can now remove the discrepancy exactly without affecting the tested coefficients. Conversely, if no unrestricted channel is used, Theorem 1 gives a larger lower bound for large \(X\). If one is used, its length exceeds \(L\) in addition to the compulsory integer-labeled prime channels. This last assertion concerns **only** the model where the extra unrestricted lengths must exceed the cutoff.

### 2.1. The sharp costs survive spectral cancellation

Consider the Jordan decomposition \(\mu=\mu^{\rm pos}-\mu^{\rm neg}\) after removing every common occurrence of an eigenvalue. Denote the two uniform densities in length units by
\[
 \widetilde L_\pm=2\pi \lim_{W\to\infty}
    \frac{\mu^{\rm pos/neg}([a,a+W])}{W},
\]
where the limit is uniform in \(a\). These are spectral quantities, independent of the particular pair of graphs representing the signed measure.

**Corollary.** For every pair of integer-labeled graphs satisfying (1), these limits exist and
\[
 \widetilde L_+-\widetilde L_-=T,\qquad
 \widetilde L_++\widetilde L_-\ge\vartheta(X).
\]
If \(X\) is an integer and \(T=\log X\), then also
\[
 \widetilde L_-\ge\vartheta(X)-\log P_X,\qquad
 \widetilde L_+\ge\vartheta(X)-\log P_X+\log X .
\]
The constructions in Theorems 1 and 2 attain their respective sharp bounds for sufficiently large \(X\). Thus even the most favorable possible matching of eigenvalues between the two graphs leaves negative mass of mean density asymptotic to at least \(X/(2\pi)\) in the exact integer setting. In the approximate setting with \(T\sim\log X\), the sharp leading minimum is \(X/(4\pi)\).

**Proof.** Use a variable \(z_p\) for each prime dividing some label, a total of \(d\) variables. Replace \(n^{-s}\) in each secular determinant by \(z^{v(n)}=\prod_p z_p^{v_p(n)}\), obtaining polynomials \(D_\pm(z)\). Both have constant term 1, and both are Lee–Yang polynomials. Indeed if all \(|z_p|<1\), the product of the diagonal matrix with the scattering matrix is a strict contraction. If all \(|z_p|>1\), its inverse is a strict contraction. In either case the secular determinant is nonzero.

Factor \(D_\pm=Q F_\pm\), where \(Q\) is their polynomial greatest common divisor with \(Q(0)=1\). Then \(F_\pm\) are coprime Lee–Yang polynomials, possibly constants. Set
\[
 M_\pm=\prod_p p^{\deg_{z_p} F_\pm}.
\]
The original multidegrees are \(v(N_\pm)\), since the term of the full determinant has nonzero coefficient \(\pm\det U_\pm\) and dominates all other exponent vectors coordinatewise. Degrees add in each coordinate under multiplication, so \(\log(M_+/M_-)=T\). Also,
\[
 -\log D_++\log D_-=-\log F_++\log F_-
\]
as formal series at zero. Each prime \(p\le X\) therefore divides at least one of \(M_\pm\) by the nonzero linear coefficient of \(z_p\). For exact \(T=\log X\), if \(p\nmid M_-\) then setting every variable except \(z_p\) to zero gives \(F_-=1\). The one-variable argument of Theorem 1 yields \(\deg_{z_p}F_+\ge R_p\), forcing \(p=P_X\). This proves the claimed inequalities for \(\log M_\pm\).

It remains to identify \(\widetilde L_\pm=\log M_\pm\). Put \(\omega=(\log p)_p\). The zeros of \(Q(e^{iE\omega})\) cancel with their full common multiplicity. By [Alon and Vinzant, Theorem 1.9 and §5](https://arxiv.org/pdf/2307.13498#page=25) the number of zeros of \(F_\pm(e^{iE\omega})\) in \([a,a+W]\), with multiplicities, is \(W\log M_\pm/(2\pi)+O_{F_\pm}(1)\) uniformly in \(a,W\). A constant polynomial contributes zero.

Additional coincidences have zero uniform density. Indeed the common zero set \(S\) of \(F_+,F_-\) on the torus has real dimension at most \(d-2\) by [Alon and Vinzant, Lemma 4.1(2)](https://arxiv.org/pdf/2307.13498#page=20), applied to each irreducible factor. For \(d=1\) it is empty. Its saturation \(K=\{ze^{it\omega}:z\in S,\ |t|\le1\}\) is compact and Haar null. To see the measure assertion, stratify the real algebraic set \(S\) into smooth pieces, take their products with \([-1,1]\), and use that the map to the torus is smooth from dimension at most \(d-1\). The flow \(e^{iE\omega}\) is uniformly equidistributed by rational independence of the prime logarithms. Continuous majorants of \(1_K\) with arbitrarily small integral show that the time in \(K\) is \(o(W)\) uniformly in the initial point. Each unit interval containing a coincidence lies entirely in that time set and has bounded zero count. Partitioning into unit intervals proves the assertion. This concludes the identification of the two uniform densities. Since \(\widetilde L_\pm\le L_\pm\), the original minimizing constructions give equality also after cancellation.

## 3. Why negative spectral mass survives

This part is independent of integer channel labels. Fix \(L=\log X\). Suppose a tempered signed spectral measure \(\mu\) on the full real line has exactly the following Fourier data on the open interval \((-L,L)\), using \(\widehat\mu(t)=\int e^{-itE}\,d\mu(E)\) in the distributional sense,
\[
 \widehat\mu=T\delta_0-\sum_{2\le n<X}
 \frac{\Lambda(n)}{\sqrt n}\big(\delta_{\log n}+\delta_{-\log n}\big).
                                                               \tag{2}
\]
Here \(\Lambda(p^m)=\log p\) and vanishes elsewhere. A difference of finite graph spectra as above has these data. Endpoint coefficients may also be specified, since the lower bound ignores the endpoints.

For \(g\in L^2(0,L)\) extended by zero, put
\[
 (A_Lg)(u)=\sum_{2\le n<X}\frac{\Lambda(n)}{\sqrt n}
 \left(g(u+\log n)+g(u-\log n)\right),\qquad
 h_g(E)=\left|\int_0^L g(u)e^{iEu}\,du\right|^2.
\]
For smooth \(g\) compactly supported in \((0,L)\), equation (2) yields
\[
 \int h_g\,d\mu=T\|g\|_2^2-\langle g,A_Lg\rangle .               \tag{3}
\]
The operator is bounded self-adjoint and sends nonnegative functions to nonnegative functions. Its largest Rayleigh quotient equals its norm since \(|\langle g,A_Lg\rangle|\le\langle |g|,A_L|g|\rangle\).

**Theorem 3.** A nonnegative tempered measure with the open-band data (2) exists if and only if \(T\ge\|A_L\|\), and
\[
 \|A_L\|=(1+o(1))\sqrt X .
\]
For a signed difference of finite graph spectra with \(T=O(\log X)\), the negative part after all eigenvalue cancellations satisfies
\[
 \int \frac{h_b(E)}{16}\,d\mu^{\rm neg}(E)
 \ \ge\ (1/8+o(1))\sqrt X,\qquad
 b(u)=e^{-u/2}+e^{-(L-u)/2},\quad 0\le u\le L .
\]
The weight \(h_b/16\) lies between zero and one. This is a weighted mass bound, with no assertion that every negative atom lies inside a fixed energy interval.

**Proof of the threshold.** Necessity follows from (3) and density. For sufficiency the distribution on the right of (2) is locally positive definite exactly when its pairing with every autocorrelation of a test function supported in an interval of length \(L\) is nonnegative. Translation puts the test function in \((0,L)\), where this is (3). The one-dimensional extension theorem for positive-definite distributions and the Bochner–Schwartz theorem, as stated in [Jorgensen and Tian, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/1712.07264#page=4), give the required measure. This step alone gives no graph realization. For a closed cutoff at an integer \(X\), taking \(L'=\log(X+1/2)\) in the upper construction includes the endpoint with the same leading asymptotic cost.

**Proof of the norm estimate.** The weighted Schur argument already appears for prime cutoffs in [*Source-weighted resolvent bounds for the truncated Weil prime operator*, §2, Lemma 2](https://rstation.ai/problems/riemann_hypothesis/papers/144). We include it to identify a witness for (3). Set \(\psi(y)=\sum_{n\le y}\Lambda(n)\) and \(m(y)=\sum_{n\le y}\Lambda(n)/n\). At almost every \(u\) one has
\[
 (A_L b)(u)=e^{-u/2}\{\psi(e^u)+m(e^{L-u})\}
 +e^{-(L-u)/2}\{\psi(e^{L-u})+m(e^u)\}.
\]
The prime number theorem gives \(|\psi(y)-y|\le\epsilon y+C_\epsilon\) uniformly for \(y\ge1\), and partial summation gives \(m(y)=O(\log X)\) on this range up to \(X\). Replacing \(\psi(y)\) by \(y\) and dropping \(m\) gives exactly \(\sqrt X b(u)\). Consequently \(A_L b/b=(1+o(1))\sqrt X\) uniformly up to null sets. The upper bound follows from the weighted Schur test, and pairing against \(b\) gives the matching lower bound.

**Proof of the mass estimate.** For the finite graphs, the number of eigenvalues in every unit interval is bounded at fixed cutoff, by monotonicity and bounded speed of the finitely many eigenphase branches. Approximate \(b\) by smooth compactly supported functions with uniformly bounded variation, converging in \(L^1\) and \(L^2\). Their squared Fourier transforms are bounded by \(C_L/(1+E^2)\), so (3) holds for \(b\) by dominated convergence. Since
\[
 \|b\|_2^2=2(1-X^{-1})+2L/\sqrt X,\qquad
 \|b\|_1=4(1-X^{-1/2}),
\]
the preceding estimate gives \(\int h_b\,d\mu=-(2+o(1))\sqrt X\) for the stated \(T\). Dropping the positive part and dividing by 16 gives the claim. For exact numerical evaluation the autocorrelation for \(0\le t\le L\) is
\[
 C_b(t)=2e^{-t/2}(1-e^{-(L-t)})
 +(L-t)(e^{-(L-t)/2}+e^{-(L+t)/2}),
\]
so the integral equals \(T C_b(0)-2\sum_{2\le n<X}\Lambda(n)n^{-1/2} C_b(\log n)\).

**Scope.** The witness is centered at energy zero. It tests the entire real line with a frozen mean and no additional low frequencies. The actual explicit formula includes pole and archimedean terms, as in [Connes and Consani, §1](https://arxiv.org/pdf/2106.15715#page=5). This calculation does not rule out a high-energy approximation in a moving window or imply a contradiction for the zeta zeros.

## 4. Negative mass at high energies

The previous mass estimate uses a single test at energy zero. Translating the test across the spectrum gives a separate statement. Assume the signed measure is translation bounded, meaning that its total variation is bounded uniformly on unit intervals at each fixed cutoff. This holds for the graph differences above. Define the lower uniform density of its negative part by
\[
 D^-(\mu^{\rm neg})=\liminf_{W\to\infty}\inf_{a\in\mathbb R}
 \frac{\mu^{\rm neg}([a,a+W])}{W}.
\]

**Theorem 4.** Suppose (2) holds and \(T/L\to\tau\) for fixed finite \(\tau\) as \(X\to\infty\). With \(\phi,\Phi\) the standard normal density and distribution function, respectively,
\[
 \liminf_{X\to\infty}\frac{2\pi D^-(\mu^{\rm neg})}{L}
 \ \ge\ \frac{\phi(\sqrt6\,\tau)}{\sqrt6}
             -\tau\Phi(-\sqrt6\,\tau).
\]
At \(T\sim\log X\) the right side is \(0.0009557563\ldots\). The order of limits matters. For each fixed cutoff the averaging windows become arbitrarily long before the cutoff increases. There is no assertion about a window of a prescribed length near \(2\pi X\).

**Proof.** Let \(f\in L^2(0,1)\) have norm one, extend it by zero and write
\[
 C(t)=\int f(s+t)\overline{f(s)}\,ds,\qquad
 g(u)=L^{-1/2}f(u/L).
\]
Then \(\int h_g=2\pi\) by Plancherel. Applying (2) to the translates of \(h_g\) gives
\[
 (h_g*\mu)(E)=T-F_L(E),\qquad
 F_L(E)=2\operatorname{Re}\sum_{2\le n<X}
 \frac{\Lambda(n)}{\sqrt n}C(\log n/L)e^{iE\log n}.
\]
This identity extends from smooth interior tests to the stated \(g\). Indeed for \(G(E)=\int_0^L g(u)e^{iEu}\,du\),
\[
 \sum_{j\in\mathbb Z}\sup_{[j,j+1]} |G|^2
 \le \|G\|_2^2+2\|G\|_2\|G'\|_2
 \le 2\pi(1+2L)\|g\|_2^2.
\]
The first bound follows by integrating the derivative of \(|G|^2\) on each interval. Apply it also to differences of transforms and use Cauchy–Schwarz. Thus \(L^2\) approximation gives uniform convergence after convolution with a translation-bounded measure.

Positivity of the kernel implies
\[
 h_g*\mu^{\rm neg}\ \ge\ (F_L-T)_+ .
\]
Integrating this over any interval \(I\) of length \(W\) gives \(2\pi\mu^{\rm neg}(I)+o_X(W)\) on the left, uniformly in its location. Indeed, in the convolution integral the difference between \(\mu^{\rm neg}(I-y)\) and \(\mu^{\rm neg}(I)\) is \(O_X(\min(W+1,|y|+1))\). Use dominated convergence after dividing by \(W\).

The logarithms of distinct primes are rationally independent by unique factorization. Thus the mean on the right, uniformly in the initial point, equals the expectation on the torus obtained by replacing \(e^{iE\log p}\) by independent uniform unit complex variables \(Z_p\). This follows first for characters by integration and then for continuous functions by uniform trigonometric approximation. Writing \(\mathcal F_L\) for the resulting random variable,
\[
 2\pi D^-(\mu^{\rm neg})\ge
 \mathbb E[(\mathcal F_L-T)_+].
\]

The contribution of prime powers of exponent at least two has bounded second moment by orthogonality, since
\(\sum_p\sum_{m\ge2}(\log p)^2/p^m<\infty\).
For the prime terms of \(\mathcal F_L/L\) the summands are independent, centered and uniformly \(O(1/L)\). Their total variance tends to
\[
 V(f)=2\int_0^1 t\,|C(t)|^2\,dt
\]
by the prime number theorem and partial summation, since
\(\sum_{p\le y}(\log p)^2/p\sim(\log y)^2/2\)
and \(C\) is continuous. The triangular-array central limit theorem now gives convergence in distribution to \(N(0,V(f))\). Bounded second moments give uniform integrability for the positive parts. Taking \(f=1\) on \((0,1)\) gives \(C(t)=1-t\) for \(0\le t\le1\), so \(V(f)=1/6\). Integrating the positive part of the shifted normal gives the claim.

The variance integral also occurs in [Hughes and Rudnick's study of linear statistics of zeta zeros](https://arxiv.org/abs/math/0208220). Their critical-scale theorem recovers a restricted set of Gaussian moments. The full central limit theorem above uses the separate infinite-time average at each finite cutoff.

**Optimality within the fixed-profile test family.** The constant test maximizes this Gaussian variance. Let \(r(s)=|f(s)|^2\). By Cauchy–Schwarz,
\[
 |C(t)|^2\le (1-t)\int_0^{1-t} r(s+t)r(s)\,ds,\quad 0<t<1.
\]
Consequently
\[
 V(f)\le \int_0^1\!\int_0^1 |u-v|(1-|u-v|)r(u)r(v)\,du\,dv
 =\frac16-\sum_{k\ge1}
 \frac{\left|\int_0^1e^{2\pi i k u}r(u)\,du\right|^2}{\pi^2 k^2}
 \le\frac16.
\]
The equality uses the absolutely convergent cosine series for \(x(1-x)\) on \([0,1]\). The expected positive part of a shifted centered normal increases with its standard deviation. Thus every fixed \(f\) in this method gives a constant no larger than the one in Theorem 4. The optimal bound over all methods remains open here.

## 5. Finite computations

Run **python check_relative.py** with Python 3.8 or later. The standard-library script verifies the exact target by rational arithmetic on the products of channel labels. It checks each full unitary block, every within-block pair inequality, and the remaining Fourier coefficients by floating-point arithmetic. The approximate runs use a greedy assignment followed by improving pair exchanges, independently of the asymptotic allocation proof.

| Cutoff \(X\) | \(P_X\) | Exact gross length | Approximate gross length | Approximate \(\lvert T-\log X\rvert\) | Witness bound on \(T\) for nonnegative spectra |
|---:|---:|---:|---:|---:|---:|
| 1,024 | 2 | 1,973.421 | 983.938 | 0.001496 | 35.301 |
| 10,000 | 1 | 19,801.193 | 9,895.991 | 0.00000704 | 105.736 |
| 10,007 | 10,007 | 19,801.194 | 9,905.202 | 0.00000235 | 105.772 |
| 65,536 | 2 | 130,358.228 | 65,174.262 | 0.00000075 | 263.751 |

Across these runs both the largest absolute coefficient residual and the largest entrywise unitarity residual were below \(1.4\times10^{-15}\). The witness column gives the single Rayleigh quotient \(\langle b,A_Lb\rangle/\|b\|_2^2\), a lower bound on the full norm. For instance at \(X=10{,}000\), \(T=\log X\) is about \(9.210\), while the witness gives a weighted negative mass of at least \(13.175\) by the inequality preceding the scope discussion.
