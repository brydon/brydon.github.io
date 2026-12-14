# Exact finite windows at total length of order \(\sqrt X\)

Put \(T=\log X\). Write \(D(s)=\operatorname{diag}(e^{-s\ell_b})\) for a finite set of positive directed lengths and \(U\) for energy-independent unitary scattering. Use the formal expansion
\[
-\log\det(I-D(s)U)=\sum_{h\ge1}\operatorname{tr}((D(s)U)^h)/h .
\]
We require coefficient \(-p^{-m/2}/m\) at \(m\log p\le T\) and zero at every other positive delay at most \(T\). The construction below attains total length \(O(\sqrt X)\), even when every length is the logarithm of a rational number greater than one and all large-prime scatterers are real orthogonal. Combined with the separate positivity lower bound this determines the order of growth, leaving the leading constant open.

## One block

Choose \(d\ge2\) levels indexed modulo \(d\), and \(k\ge d\) distinct primes \(p_n\), \(0\le n<k\), with weights \(r_n=p_n^{-1/2}\). Slot \(n\) belongs to level \(j=n\bmod d\). Require
\[
\sum_{n\equiv j\bmod d} r_n<1,\qquad
T/2<\beta_j\le\log p_n-\lambda\quad(n\equiv j),\qquad
\min_j\beta_j+(d+1)\lambda>T
\]
for some \(\lambda>0\). Write \(\delta_n=\log p_n-\beta_{n\bmod d}\), choose \(0<k\epsilon<\min_j\beta_j\) and \(G>T\).

Use \(k+1\) successive vertices \(0,\ldots,k\). Between vertex \(n\) and \(n+1\) place \(2d\) active channels \(A_j,B_j\) of length \(\epsilon\) and one extra channel \(C\) of length \(\epsilon+\delta_n\). Return from vertex \(k\) to vertex \(0\) by the following permutation of channels.

* Output \(B_{j+1}\) returns to input \(A_j\) at cost \(\beta_j-k\epsilon\), for every \(j\).
* Outputs \(A_j\) return to inputs \(B_j\) at cost \(G\), and \(C\) returns to itself at cost \(G\).

At vertex \(n\), let \(j=n\bmod d\). Apply a rotation in \((B_j,C)\) by \(\gamma_n\), then a rotation in \((A_j,C)\) by \(\alpha_n\). Use row-vector convention
\[
R(\theta)=\begin{pmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{pmatrix}
\]
with \(\gamma_0=\alpha_k=0\). Both rotations and the wiring preserve unitarity. The order matters, since it makes a transfer \(A_j\to B_j\) within one vertex impossible.

Every closed path goes through an integer number of returns. A long return is excluded. Two short returns, including the two traversals of at least \(k\epsilon\) each, cost at least \(2\min_j\beta_j>T\). Thus one traversal is all that counts. For such walks the \(k+1\) possible choices of starting vertex cancel the factor \(1/(k+1)\) in the trace expansion. Cut the walk at the short return to count each once.

Suppose the path starts at \(A_j\). At vertex \(n\) assign \(C\) level \(n\bmod d\). Rotations preserve level at each vertex. Traveling on \(C\) increases the level by one, and traveling on an active channel leaves it unchanged. To reach the required output \(B_{j+1}\), the number \(m\) of slots paid on \(C\) must satisfy \(m\equiv1\pmod d\). Such a path has length \(\beta_j+\sum_{n\text{ paid}}\delta_n\), so \(m\ge d+1\) is beyond the cutoff. Exactly one paid slot is necessary.

For a singleton at \(n\equiv j\) there is just one path. It stays on \(A_j\) until \(n\), launches to \(C\), exits at \(n+1\) to \(B_{j+1}\), and stays there until the return. Indeed, the only possible switch between active channels without paying a slot is \(B_i\to A_i\), from which reaching any \(B\) would require another payment. Its delay is \(\log p_n\). Its amplitude is
\[
-\left(\sin\alpha_n\prod_{\substack{h<n\\h\equiv n\bmod d}}\cos\alpha_h\right)
 \left(\sin\gamma_{n+1}\prod_{\substack{h>n\\h\equiv n\bmod d}}\cos\gamma_{h+1}\right).
\]
With the indices \(h\) in \(0,\ldots,k-1\), choose angles in \((0,\pi/2)\) using
\[
\sin^2\alpha_n=\frac{r_n}{1-\sum_{h<n,\ h\equiv n\bmod d}r_h},\qquad
\sin^2\gamma_{n+1}=\frac{r_n}{1-\sum_{h>n,\ h\equiv n\bmod d}r_h}.
\]
The capacity bound makes both choices possible. The cosine products telescope in opposite orders. Each bracket is exactly \(\sqrt{r_n}\), giving the desired coefficient \(-r_n\). No cancellation of undesired delays is needed.

The total length including unused channels is
\[
L_{\mathrm{block}}=\sum_j\beta_j+(d+1)G+(d+1)k\epsilon+\sum_n\delta_n .
\]

## Assembly over dyadic shells

For \(Y=X/2^{h+1}\ge2\sqrt X\), \(h=0,1,\ldots\), use one block for the primes \(Y<p\le2Y\). Let \(k\) be their number, \(M=\lfloor\sqrt Y\rfloor\), \(d=\lceil k/M\rceil\). By the prime number theorem \(k\asymp Y/\log Y\), \(d\asymp\sqrt Y/\log Y\), uniformly over these shells for sufficiently large \(X\). In particular \(d\ge2\). Each level gets \(\lfloor k/d\rfloor\) or \(\lceil k/d\rceil\) slots, at most \(M\), so the capacity bound holds. Give each level a consecutive group in the sorted list of primes of precisely its assigned size, then distribute those primes among its slots.

Choose \(\lambda\) strictly between \((T-\log Y+1)/d\) and \((T-\log Y+2)/d\) with \(e^\lambda\) rational. Set \(\beta_j=\min_{n\equiv j}\log p_n-\lambda\). Uniformly \(\lambda=o(1)\) and \(\log Y\ge T/2+\log2\), giving \(\beta_j>T/2\). Also
\[
\min_j\beta_j+(d+1)\lambda\ge\log Y+d\lambda>T .
\]
Choose \(G\in(T,T+1)\) and \(\epsilon\in(0,1/k)\) with \(e^G,e^\epsilon\) rational. Then all actual lengths have rational exponentials. Grouping consecutive primes gives disjoint log intervals of total width at most \(\log2\), hence
\[
\sum_n\delta_n\le k\lambda+M\log2\le M(T-\log Y+2+\log2).
\]
The rest of the length is \(O(dT)=O(\sqrt Y)\) since \(\log Y>T/2\). Thus shell \(h\) costs \(O((1+h)\sqrt X\,2^{-h/2})\), summable to \(O(\sqrt X)\).

The remaining primes are at most \(Z<4\sqrt X\), the last lower endpoint. For each \(p\le Z\) let \(R=\lfloor T/\log p\rfloor\). For \(a=1,\ldots,R\) use a unitary two-channel block with lengths \(\log p,G\) and first diagonal entry \(p^{-1/2}\exp(2\pi i a/(R+1))\). Any complex number of modulus at most one has such a unitary completion. Through the cutoff only repetitions on the first channel occur. The sum of the \(m\)-th powers of these entries is \(-p^{-m/2}\) for \(1\le m\le R\), as required. For \(p>X^{1/4}\) we have \(R\le3\), giving \(O(T\pi(Z))=O(\sqrt X)\) length there. Smaller primes cost at most \(O(X^{1/4}T^2)=o(\sqrt X)\). Taking direct sums completes the construction.

## Small full check

The companion script lanes_check.py enumerates every one-round path starting on a short return with exact rational exponentials of lengths, with double precision only for amplitudes. For \(X=100,\ Y=50,\ d=2,\ k=10\), use the primes in slot order
\[
53,73,59,79,61,83,67,89,71,97
\]
and \(e^\lambda=3/2,\ e^\epsilon=10001/10000,\ e^G=101\). These parameters satisfy the block hypotheses directly. The level masses are approximately \(0.636434,0.546849\). There were 45 paths with two paid slots short enough before enforcing the final channel, none of which closed. There were 112 closed paths with three paid slots and more with five, seven and nine, all too long. Precisely the ten singleton paths survive. The largest local orthogonality defect was \(2.23\cdot10^{-16}\) or less and the largest coefficient error below \(2.78\cdot10^{-17}\). The shell block uses total length \(26.817248\) against \(\sum_{50<p\le100}\log p=42.768171\).
