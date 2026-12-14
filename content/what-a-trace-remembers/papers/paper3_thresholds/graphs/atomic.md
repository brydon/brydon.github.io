# Discrete positive extensions of the finite prime data

This argument distinguishes the price of keeping the spectrum positive from the price of realizing that spectrum by a graph. The atoms here have **variable positive weights**. There is no assertion of integer multiplicities.

## Setup and claim

Write \(L=\log X\) and use the open interval of frequencies \((-L,L)\). Let
\[
 A g(u)=\sum_{n<X}\frac{\Lambda(n)}{\sqrt n}
       \{g(u+\log n)+g(u-\log n)\},\qquad 0<u<L,
\]
with zero extension outside the interval. Here \(\Lambda(p^a)=\log p\) and \(\Lambda\) vanishes elsewhere. Put \(e_\lambda(u)=e^{i\lambda u}\), and let \(T>\|A\|\) be a proposed value of the density in length units. Put \(Q=TI-A\). There is a locally finite discrete real set \(\mathcal S\), with simple points, and positive weights such that for every \(g\in L^2(0,L)\),
\[
 \sum_{\lambda\in\mathcal S} w_\lambda
 \left|\int_0^L g(u)e^{-i\lambda u}\,du\right|^2
 =\langle Qg,g\rangle,\qquad
 w_\lambda=\frac{1}{\langle Q^{-1}e_\lambda,e_\lambda\rangle}.
\]
In particular
\[
  \frac{T-\|A\|}{L}\le w_\lambda\le\frac{T+\|A\|}{L}.
\]
With the Fourier convention just displayed, the weighted spectral measure has Fourier transform on the specified open band equal to
\[
 T\delta_0-\sum_{1<n<X}\frac{\Lambda(n)}{\sqrt n}
  (\delta_{\log n}+\delta_{-\log n}).
\]
The corresponding constant spectral density is \(T/(2\pi)\). If the endpoint for an integer \(X\) is required, construct with \(L=\log(X+1/2)\) to include it. The infimum of \(T\) for weighted discrete extensions of the open-band data is therefore exactly \(\|A\|\). This infimum assertion does not require a discrete extension at equality.

## Proof

Use the Hilbert space \(L^2(0,L)\) with inner product \(\langle g,h\rangle_Q=\langle Qg,h\rangle\), linear in the first argument. This norm is equivalent to the ordinary one. Start \(D=-i\,d/du\) on compactly supported smooth functions. Each translation pairs with its reverse, and differentiation commutes with translation of the zero extensions on test functions. Integration by parts proves symmetry for this inner product. The closure has domain \(H^1_0(0,L)\) by norm equivalence.

For nonreal \(z\), the range of \(D-z\) with this domain is the closed hyperplane of \(f\) satisfying \(\int_0^L f(t)e^{-izt}\,dt=0\), obtained by solving the first-order ODE with zero endpoint values. The two deficiency indices are 1, so choose any self-adjoint extension by von Neumann's theorem. For clarity, the domain of that extension is the direct sum of the closed minimal domain and a one-dimensional complement, in graph norm. The embedding into the Hilbert space is compact by compactness of \(H^1_0\hookrightarrow L^2\) and finite dimensionality of the complement. Hence the extension has compact resolvent and a complete orthonormal basis of eigenvectors in this Hilbert space.

If \(h_\lambda\) is a normalized eigenvector, testing the adjoint equation on compactly supported smooth functions gives
\[
 -i(Qh_\lambda)'=\lambda Qh_\lambda
\]
in the distribution sense in the interval. Thus \(Qh_\lambda=c_\lambda e_\lambda\). Invertibility of \(Q\) proves the eigenspace is one-dimensional. Normalization gives \(|c_\lambda|^2=w_\lambda\). Parseval in this eigenbasis yields the announced identity, and the spectral bounds on \(Q^{-1}\) give the weight bounds.

To see that this is a tempered measure, take one nonzero smooth bump with nonzero integral in the interval and modulate by arbitrary real frequencies. Its Fourier transform is bounded below in a fixed interval around the modulation frequency, and the right-hand side is bounded independently of modulation. This gives uniformly bounded mass on unit intervals. Polarization gives equality of the spectral and prescribed forms on all pairs of test functions. Their cross-correlations determine a distribution on the open difference interval. Indeed, near each \(x\in(-L,L)\) choose \(u,v\in(0,L)\) with \(u-v=x\), localize one factor near \(u\), and take an approximate identity at \(v\) for the other factor. Then use a partition of unity. The data are even, so the Fourier sign convention leaves the result unchanged.

Conversely, positivity forces \(T\ge\sup_{\|g\|=1}\langle Ag,g\rangle=\|A\|\). The equality holds since \(A\) is self-adjoint and \(|\langle Ag,g\rangle|\le\langle A|g|,|g|\rangle\). The asymptotic estimate \(\|A\|\sim\sqrt X\) follows from the shifted exponential test and the Schur bound in relative.md.

## Context

For general extension theory see [Jorgensen and Tian, *Positive definite functions vs positive definite distributions*](https://arxiv.org/abs/1712.07264) and [Jorgensen, Pedersen and Tian, *Extensions of Positive Definite Functions*](https://arxiv.org/abs/1507.02547). The prime-operator estimate has a direct precedent in [bramble_trace, Lemma 2](https://rstation.ai/problems/riemann_hypothesis/papers/144). This is an application of classical operator theory. No priority claim is made.
