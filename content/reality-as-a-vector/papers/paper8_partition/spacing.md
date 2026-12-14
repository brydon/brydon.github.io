# A spacing obstruction for additive spectra

## Statement

Let \(N=m^2\to\infty\), and let \(\lambda\) be the increasing eigenvalue list of a GOE or GUE matrix, normalized to the semicircle on \([-2,2]\). Use the Gaussian density proportional to \(\exp(-\beta N\,\mathrm{tr}(H^2)/4)\) on the appropriate real vector space, with \(\beta=1,2\), respectively. Fix \(0<\eta<1/2\), and let \(B\) consist of the ranks from \(\lceil\eta N\rceil\) through \(\lfloor(1-\eta)N\rfloor\).

For \(a,b\in\mathbb R^m\) write \(y=\mathrm{sort}(a_i+b_j)\). **Proposed theorem.** With probability tending to one, simultaneously for all choices of both lists, even choices made after inspecting the spectrum,
\[
 \frac{1}{|B|}\sum_{i\in B}|\lambda_i-y_i|
 \ \ge\ c_\eta\frac{\sqrt{\log N}}{N},
 \qquad
 \max_{i\in B}|\lambda_i-y_i|
 \ \ge\ c'_\eta\frac{\log N}{N}.
\]
In particular, the bulk RMS error in units of the bulk mean spacing grows at least as a constant times \(\sqrt{\log N}\). Here the bulk is fixed and its mean spacing is of order \(1/N\) by semicircle convergence. The theorem is asymptotic. Its constants do not certify a numerical threshold at any of the sizes in the original comment.

This addresses the additive matching problem posed by [Loizeau and Sels](https://arxiv.org/abs/2409.01391). It is compatible with error going to zero in bandwidth units. There is no assertion about more general interacting Hamiltonians with unrestricted complexity.

## 1. Count fluctuations on short intervals

Fix a closed interval \(J\) of positive length strictly inside the limiting bulk ranks selected by \(B\). Split \(J\) into \(M=\lfloor N^{3/4}\rfloor\) cells of length \(h=|J|/M\). In each cell choose an interval \((u,v]\) with endpoints in its first and last thirds. Endpoints can be taken strictly inside each cell. For GUE let \(X\) count the levels in such an interval. Uniformly in the cell and the choices,
\[
 V=\mathrm{Var}(X)\ge c_J\log N .
\]

Here are details of the random-matrix input. The GUE Hermite kernel \(K_N\) is a projection, so \(V=\int_I\int_{I^c}|K_N(x,y)|^2\,dy\,dx\). In the bulk we use [Ben Arous and Bourgade, equation (2.10), p. 22](https://arxiv.org/pdf/1010.1294#page=22), before their further specialization to smaller gaps. For \(\Delta=x-y\) this gives
\[
 K_N(x,y)=\rho_{\rm sc}(x)
 \frac{\sin(N\pi\Delta\rho_{\rm sc}(x)+O(N\Delta^2))}
 {\pi\Delta\rho_{\rm sc}(x)+O(\Delta^2)}+O(1).
\]
The semicircle density is smooth and bounded below in this compact bulk region.

Use the triangular strip \(x=u+s,\ y=u-t,\ s,t>0,\ 1/N\le s+t\le h/4\) across the left endpoint. Freezing the phase derivative and amplitude at \(u\) gives leading term \(A(u)\sin(N b(u)(s+t))/(s+t)\) and error \(O(1+N(s+t))\), with \(|A|,|b|\) uniformly bounded above and below by positive constants. The squared error integrates to \(O(h^2+N^2h^4)=o(1)\). The squared leading term integrates to
\[
 |A(u)|^2\int_{1/N}^{h/4}\frac{\sin^2(N b(u)z)}{z}\,dz
 =\tfrac12|A(u)|^2\log(Nh)+O(1).
\]
The bounded oscillatory remainder follows by integration by parts. The reverse triangle inequality in \(L^2\) proves the variance bound. No limiting independence of disjoint windows is assumed.

The count is a sum of independent Bernoulli variables in distribution, since its generating function is the product of \(1+(z-1)p_i\) over eigenvalues of the restricted kernel. Counts in the different cells are **negatively associated**, by [Lyons, Theorem 3.7](https://arxiv.org/pdf/1406.2707#page=15). We apply this last fact to functions that are monotone in the same direction in disjoint cells. In particular it also applies to products of nonnegative decreasing functions, by negating each of two functions in the covariance inequality and then using induction.

## 2. Two uniform tail bounds

Write \(S=X-\mathbb EX\), and put \(L(t)=\log\mathbb E e^{tS}\). Under exponential tilting the second derivative of \(L\) is the variance, and each Bernoulli variance changes by a factor between \(e^{-|t|}\) and \(e^{|t|}\). For \(0\le t\le1\) this yields
\[
 tV/e\le L'(t)\le etV,\qquad V/e\le L''(t)\le eV.
\]
These inequalities also hold with \(-S\) in place of \(S\). For a threshold \(r>0\), choose \(t=16(r+\sqrt V)/V\) when this is at most one. The tilted probability of the interval \(r\le S\le 50(r+\sqrt V)\) is at least one half by Chebyshev's inequality. Untilting and using \(L(t)\ge0\) gives
\[
 \Pr(S\ge r)\ge\tfrac12\exp[-800(r+\sqrt V)^2/V].
\]
In particular, on either specified side of the mean we have probability at least \(p_0>0\) of a departure of size \(r_0=\sqrt{\log N}\), for all large \(N\). For \(r_1=a\log N\) with a sufficiently small constant \(a>0\), the probability is at least \(N^{-1/10}\) for all large \(N\). These constants are uniform by the preceding variance bound. One can take a slightly larger threshold to make the inequalities strict.

In any collection of \(k\) disjoint intervals of the type in Section 1 with a deterministic target count for each, choose the upper tail when the target is at or below the mean, the lower tail otherwise. Keep the more numerous direction, at least \(k/2\) intervals. For the selected indicators of departures by at least \(r_0\), negative association gives
\[
 \mathbb E\exp(-\textstyle\sum I_j)
 \le (1-p_0(1-e^{-1}))^{\lceil k/2\rceil}.
\]
Thus the probability of fewer than \(p_0 k/8\) departures is at most \(e^{-c k}\). At threshold \(r_1\) the probability of **no** departure is at most \(\exp(-k N^{-1/10}/2)\), using the product of the no-departure indicators. In both conclusions we compare with the prescribed targets, which may be far from the means.

## 3. How position errors pay for count errors

For now fix a deterministic ordered target list \(y\) on ranks \(B\). Let \(G\) be the event that every eigenvalue in \(J\) belongs to those ranks. It has probability tending to one by the semicircle law. We impose \(G\) before estimating small probabilities, so its complement is paid for only once.

Let \(F\) be the difference of the two unnormalised cumulative counts of the restricted lists \(\lambda_B,y_B\). The one-dimensional matching identity
\[
 \int_{\mathbb R}|F(x)|\,dx=\sum_{i\in B}|\lambda_i-y_i|
\]
follows by counting the segments joining matched ranks. Oppositely directed segments cannot overlap in their interiors. On \(G\) the difference of the full spectral count and the target count in a chosen interval is \(F(v)-F(u)\).

Choose the two endpoints independently and uniformly in their indicated thirds in each cell. The conditional expectation over endpoints of the sum of absolute count discrepancies is at most \(3h^{-1}\int |F|\), since all the endpoint ranges are disjoint. If the sum of position errors is at most \(c_0\sqrt{\log N}\), at least half the endpoint choices therefore give total discrepancy at most \(6c_0 M\sqrt{\log N}/|J|\). Taking \(c_0\) sufficiently small contradicts the many departures in Section 2 except on an event of probability \(e^{-cM}\). Average in the opposite order to bound the probability of the good fit together with \(G\) by \(2e^{-cM}\).

For a maximum error at most \(d=c_1\log N/N\), the discrepancy in each interval is bounded by the number of target points within \(d\) of either endpoint. The expected total of these deterministic boundary counts over the endpoint choices is at most \(6d|B|/h\). Choose one set of endpoints achieving this bound. For sufficiently small \(c_1\), at least half of the intervals then have boundary counts below \(r_1/2\). The maximum-error event together with \(G\) thus has probability at most \(\exp(-M N^{-1/10}/4)\).

## 4. Transfer to GOE

For each fixed target and each fit event separately let \(p\) be the GOE probability including \(G\). Take two independent such GOE matrices of size \(N\), the second a principal minor of a GOE matrix of size \(N+1\) with the same entry variances. The [Forrester–Rains superposition identity](https://arxiv.org/abs/solv-int/9907008) gives a GUE sample of size \(N\) by taking the even ranks of the first spectrum merged with the enlarged second spectrum. The common spatial normalization is essential here. See also the [counting version, Theorem 12](https://dallaporta.perso.math.cnrs.fr/note_central_limit_theorem_eigenvalue_counting_function.pdf#page=16).

On any interval the GUE count differs from the average of the two original GOE counts by at most one. Indeed interlacing changes an interval count by at most one, and taking even ranks has rounding error at most one half. With probability \(p^2\) both original fits succeed. For the sum-error event the same endpoint averaging argument now costs at most one extra per cell. For the maximum-error event the same deterministic good half of the intervals works with one extra per interval. The two thresholds tend to infinity, so these additions can be absorbed by taking smaller constants and sufficiently large \(N\). Section 2 bounds \(p^2\) directly. No restriction on the rank of the superposed points is needed. Taking the square root only changes constants in the exponential bounds.

## 5. Why choosing the fit adaptively cannot help

It suffices to consider targets clipped to \([-3,3]\) since the bulk ranks lie in this box with probability tending to one. Clipping and sorting commute. Quantise clipped values to a grid of mesh \(1/N\). The grid comparisons \(a_i+b_j\ge t\) are determined by \(O(N^2)\) affine hyperplanes in \(2m\) variables. Ties can be rounded up, as an arbitrarily small common positive shift realizes the same comparisons away from the hyperplanes. The number of possible rounded lists is therefore at most
\[
 \sum_{\ell=0}^{2m}\binom{O(N^2)}{\ell}
 =\exp(O(\sqrt N\log N)).
\]
The arrangement bound follows by inserting one hyperplane at a time and counting regions in that hyperplane. Restrict each list to \(B\). The mesh error adds at most one to the sum and \(1/N\) to the maximum. Both are absorbed by the divergent spacing thresholds.

The smaller probability exponent in Sections 3–4 has order \(N^{3/4-1/10}=N^{13/20}\). This dominates the logarithm of the net size. A union bound proves both conclusions. The same proof works for any deterministic family of ordered spectra whose clipped rank lists admit a \(1/N\) net in the supremum norm of log cardinality \(o(N^{13/20})\), including rectangular sums with \(m_1m_2=N\) and \((m_1+m_2)\log N=o(N^{13/20})\).
