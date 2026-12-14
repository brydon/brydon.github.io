# One prime seen through three geometric proposals

## What actually agrees

An unramified prime \(p\) has a return time \(L=\log p\) and a permutation of the sheets above it. Knowing both gives a local trace formula. Knowing just the time misses the splitting information.

* [Deninger, Theorem 4.2](https://arxiv.org/pdf/2301.11643#page=11) constructs a compact family of periodic orbits for a prime, all of period \(L\), after an admissibility condition. His [longer treatment](https://arxiv.org/pdf/1807.06400#page=2) describes the parameter group. At \(p\) it is \(\prod_{\ell\ne p}\mathbf Z_\ell^\times/\overline{\langle p\rangle}\).
* [Connes and Consani, §3](https://arxiv.org/pdf/2501.06560#page=15) identify the monodromy in finite abelian covers with arithmetic Frobenius at unramified primes. [Morishita, Theorems 2.3.2 and 3.6](https://arxiv.org/pdf/2508.15971#page=21) relates the Deninger and adelic models. The comparison reverses flow time. To compare characters one must orient the return map explicitly.
* [Scholze, Geometry and Higher Category Theory, Lecture IX, pp. 85–86](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf#page=85) writes the desired local suspension using Frobenius and multiplication by \(p^{-1}\). In a particular geometric setting rescaling the norm gives a real semigroup action. On the characteristic \(p\) part its time-\(\log p\) action is naturally equivalent to the identity via Frobenius. This is a statement about a geometric object with extra structure. It does not identify this object with either of the topological spaces above.

The following calculation concerns the intrinsic suspension of a **single** finite unramified cover, with the orientation fixed by arithmetic Frobenius. It needs no conjectural cohomology.

## Proposition 1. The local trace and its weights

Let \(G\) be a finite abelian group and \(F\in G\) the arithmetic Frobenius. Make a space \(Y\) by identifying
\[
(g,t+L)\sim(Fg,t)\qquad(g\in G,\ t\in\mathbf R).
\]
Use translation in \(t\). If \(F\) has order \(d\), each cycle has \(d\) sheets. Thus \(Y\) has \(|G|/d\) circles of length \(dL\). In the sector of a character \(\chi\), write functions as \(\chi(g)h(t)\). They satisfy \(h(t+L)=\chi(F)h(t)\). For \(U(s)h(t)=h(t+s)\), one obtains, for any smooth compactly supported \(b\),
\[
\operatorname{Tr}_{\chi}\!\left(\int_{\mathbf R}b(s)U(s)\,ds\right)
=L\sum_{k\in\mathbf Z}\chi(F)^k b(kL).
\]

Indeed, if \(\chi(F)=e^{i\theta}\), an orthogonal basis has frequencies \((\theta+2\pi n)/L\) with \(n\in\mathbf Z\). The integrated operator is trace class by rapid Fourier decay. Its trace is the sum of the Fourier transforms over that frequency lattice, giving the displayed formula by Poisson summation. Alternatively the translation kernel on one interval has diagonal \(\sum_k b(kL)\chi(F)^k\), which integrates over length \(L\). The coefficient of the \(k\)th return uses the primitive length \(L\), even when \(k>1\).

The positive-return measure has Laplace transform, for \(\Re s>0\),
\[
L\sum_{k\ge1}\chi(F)^k p^{-ks}
=-\frac{d}{ds}\log (1-\chi(F)p^{-s})^{-1}.
\]
Summing over all characters gives weight \(|G|L\) on returns with \(d\mid k\) and zero otherwise, exactly the sum of the circle traces. Reversing the time direction conjugates the positive-return character weights.

**Example.** In \(\mathbf Q(\zeta_{15})\) take \(p=2\). On the units modulo 15, multiplication by 2 has cycles \((1,2,4,8)\) and \((7,14,13,11)\). The whole cover has two circles of length \(4\log 2\). The character induced from the order-four character modulo 5 sending 2 to \(i\) has successive positive weights \(i,-1,-i,1\) times \(\log 2\). On reversing the flow the first return has weight \(-i\log2\). At \(4\log2\) the eight characters each contribute \(\log2\), in agreement with the two circles. A quadratic character would miss the orientation test.

## Proposition 2. What can be interpolated

The suspension matters. A continuous family of permutations of a finite discrete set starting at the identity is constant. A nontrivial Frobenius permutation can be a first return on a section of the suspension, but it cannot arise through such a family on the section alone.

One may also ask for a single real frequency \(\omega_\chi\) for each character, satisfying both
\[
e^{iL\omega_\chi}=\chi(F),\qquad \omega_{\chi\psi}=\omega_\chi+\omega_\psi.
\]
This is possible exactly when \(F=1\). Every additive map from the finite character group to \(\mathbf R\) vanishes, and characters separate elements. Conversely all zero frequencies work for \(F=1\). In the example the selected frequency would have to satisfy both \(4\omega_\chi=0\) and \(e^{iL\omega_\chi}=i\).

The full frequency lattices do add correctly. Products of modes in sectors \(\chi,\psi\) lie in the \(\chi\psi\) sector with frequency equal to the sum. This is an ordinary tensor statement about one-dimensional local systems and pointwise products. It neither constructs absolute shtukas nor identifies a relation to arithmetic tensor geometry. The finite obstruction does not apply to Scholze's geometric framework.

## Proposition 3. A local normalization and a global obstruction

Take a finite quotient \(B\) of the compact parameter group of Deninger's family. In a model with one copy of the same suspension for each element of \(B\), the ordinary trace multiplies the desired answer by \(|B|\). The unique translation-invariant probability on \(B\) is uniform, so averaging the trace over \(B\) gives exactly Proposition 1 and is compatible with all further finite quotients. This is a possible local normalization. It is a choice of which trace to use. An invariant trace on the ambient geometry with these local restrictions remains a further problem. In particular, if an infinite parameter space acts by a tensor factor \(I\) on its infinite-dimensional \(L^2\), then \(I\otimes A\) for \(A\ne0\) is never compact. Averaging over the parameter is different from taking the ordinary Hilbert-space trace.

Even with this normalization, a bare sum of the positive prime contributions cannot be the whole trace. For real \(a\) define the locally finite positive measure
\[
\mu_a=\sum_p\sum_{k\ge1}(\log p)p^{-ak}\,\delta_{k\log p}.
\]
Then \(\mu_a\) is tempered exactly for \(a\ge1\). For \(a\ge1\) its mass up to time \(T\) is bounded by \(\sum_{n\le e^T}(\log n)/n=O((1+T)^2)\). For \(a<1\), a smooth function vanishing near and below zero and equal to \(e^{-(1-a)t}\) for \(t\ge1\) is Schwartz. The integral against the first returns alone diverges as \(\sum_p(\log p)/p\), by divergence of the reciprocal prime sum. Smooth compactly supported cutoffs tending to this test in Schwartz topology give the contradiction.

At \(a=1/2\) neither sign of this measure can be the full positive-time part of the Fourier transform of a polynomial-growth real spectral counting measure. The latter is tempered. The cutoff argument is supported away from zero, so adding a term supported only at zero cannot repair the problem. This places no restriction on a full explicit formula with pole terms that cancel growth, a regularized trace, or a formula on a smaller class of test functions. In particular it does not refute the Berry–Keating analogy.

## Scope of the recent claims

[Scholze's February account](https://mathoverflow.net/a/508426) identifies the continuous Frobenius action as evidence for the programme and explains the missing problem of changing additive structure with controlled multiplication. [His December 10 answer and December 12 edit](https://mathoverflow.net/a/519575) explain that he understood Alpöge's terminology to refer to the same hoped-for object, while explicitly withholding judgment on the actual construction and results. He described the OpenAI papers on abc and Vojta as apparently unrelated to his work. His remark concerns those particular papers. It cannot establish or rule out other links to tensor geometry.

The [December 10 AI-generated note on prime fibres](https://hexagonmath.org/pdf/2612.00489v2) raises caveats about finite-kernel assumptions, ambient versus intrinsic topologies and dense orbits at infinite level. This is an unreviewed preprint. The proof above is elementary on the stated finite intrinsic suspensions and makes no use of a global homeomorphism, any infinite-level identification of orbits with connected components, or the correctness of that note.
