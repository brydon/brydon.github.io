# A leading constant for the cyclic construction

In the notation of lanes.md, the construction can be arranged so that
\[
L\le \bigl(6+\tfrac52\log4+o(1)\bigr)\sqrt X.
\]
This is an upper bound for finite windows. The constant is about \(9.46574\) and no optimality of that constant is asserted. All actual channel lengths may be logarithms of rationals greater than one. Throughout, take \(G\in(T,T+1)\) and \(0<k\epsilon<1\) for each block. Whenever a positive parameter is restricted to an open interval we may choose it with rational exponential.

## Three useful facts about a block

1. Any distinct positive integer labels \(n_i\le X\), with desired amplitudes \(-n_i^{-1/2}\), can replace the primes in the block lemma whenever the delay and capacity hypotheses hold. This follows from the one-path computation alone.
2. If the labels are grouped consecutively in log order over an interval of width \(W\), with at most \(M\) labels per group, take \(\beta_j=\min_{i\equiv j}\log n_i-\lambda\). Then \(\sum_i\delta_i\le k\lambda+MW\). The return and baseline lengths cost \(O(dT)\).
3. For any fixed number \(b\) of short returns, every closed walk using those returns pays \(m\equiv b\pmod d\) slots because each short return decreases the level by one. Each traversal starts in an \(A\) channel and ends in a \(B\) channel, so it needs at least one paid slot. Thus \(m\ge b\). In particular, if \(d\lambda>T\), then \(m=b\) through the cutoff. Each traversal is a singleton, and starting in \(A_j\) forces the return from \(B_{j+1}\) back to the same \(A_j\). The \(b\)-return contribution to the formal trace expansion through \(T\) is therefore
\[
\frac1b\sum_j\left(-\sum_{i\equiv j} n_i^{-1/2} e^{-s\log n_i}\right)^b
\]
truncated to the window. Indeed, for \(h=b(k+1)\), summing the diagonal trace over the \(k+1\) possible starting vertices gives the same rooted sum at each vertex by cyclic invariance. Division by \(h\) leaves \(1/b\), including for repeated paths.

## Large primes

Fix \(w>0\) and use shells \(Y<p\le e^wY\), \(Y=Xe^{-(h+1)w}\), \(h=0,1,\ldots\), as long as \(Y\ge2\sqrt X\). Let \(Z\) be the last lower endpoint, so \(2\sqrt X\le Z<2e^w\sqrt X\).

For a shell of \(K\) primes, put \(M=\lfloor\sqrt Y\rfloor\). Set aside the first \(q\) sorted primes for some \(0\le q<M\). Use successive complete groups of size \(M\) and set aside the final incomplete group. Put \(d=\lfloor(K-q)/M\rfloor,\ k=dM\). Uniformly for large \(X\), the prime number theorem gives \(d\sim(e^w-1)\sqrt Y/\log Y\), so \(d\ge2\). Assign each complete group to one level, with \(M\) slots per level. Each level mass is strictly less than one.

There is a cut \(q\) for which the sum of log distances of retained primes above their respective group minima is at most \(w(M-1)/2\). To see this, average over the \(M\) possible cuts. Each gap between successive sorted logarithms contributes its size times the number of later members of its group if the gap is internal to a retained group. Over the \(M\) cuts those multiplicities are bounded, up to permutation, by \(0,1,\ldots,M-1\). The sum of all gaps is at most \(w\).

Set \(\beta_j=\min_{i\equiv j}\log p_i-\lambda\), with
\[
\frac{T-\log Y}{d}<\lambda<\frac{T-\log Y+1/T}{d}.
\]
Then \(\lambda=o(1)\) uniformly, \(\min\beta_j>T/2\), and \(\min\beta_j+(d+1)\lambda>T\). The original one-return block lemma applies. The length for that shell is bounded by
\[
2dT+O(d+T)+M\left((h+1)w+\tfrac1T+\tfrac w2\right).
\]
For each fixed \(h\), after dividing by \(\sqrt X\) this has limiting upper bound
\[
z^{h+1}\left(2(e^w-1)+(h+1)w+\tfrac w2\right),\qquad z=e^{-w/2}.
\]
Since \(T/\log Y\le2\) and \(\sqrt Y\ge\sqrt2X^{1/4}\), the normalized bounds are dominated by a constant times \((h+1)z^{h+1}\). Summing the series gives
\[
2(1+z^{-1})+w\left(\frac{z}{(1-z)^2}+\frac{z}{2(1-z)}\right).
\]
For \(w=\log4\), this is \(6+\frac52\log4\).

Across all shells only \(O(\sum_h M)=O(\sqrt X)\) primes were set aside. Use one additional block for them with \(d=\lceil X^{1/3}\rceil\), consecutive groups of balanced size \(O(X^{1/6})\) and \(\lambda\in(2T/d,3T/d)\). If fewer than \(d\) primes remain, use a separate two-channel unitary dilation per label instead. In the block case the largest weight is at most \(X^{-1/4}\), so capacity holds. Also \(\min\beta_j>T/2\) because all labels exceed \(2\sqrt X\). Fact 2 gives length \(O(X^{1/3}T)=o(\sqrt X)\) in either case.

## Middle primes and their second powers

For \(X^{2/5}<p\le Z\) take a single block with \(d=\lceil X^{2/5}\rceil\). Use consecutive groups of balanced size \(O(X^{1/10})\), \(\lambda\in(2T/d,3T/d)\), and the same rule for \(\beta_j\). The number of primes exceeds \(d\) for large \(X\) by the prime number theorem. Capacity holds because the weight is at most \(X^{-1/5}\). Fact 2 bounds total length by \(O(X^{2/5}T)=o(\sqrt X)\).

Here \(\min\beta_j>T/3\), so only one and two returns are possible. Fact 3 gives the desired singleton terms plus the truncation through \(T\) of
\[
\tfrac12\sum_j\left(\sum_{p\text{ in group }j} p^{-1/2} e^{-s\log p}\right)^2 .
\]
For each unordered pair \(p\le q\) in the same group with \(pq\le X\), insert the correction \(-(pq)^{-1/2}\) at \(\log(pq)\). For unequal primes it cancels the mixed term. For \(p=q\) it changes \(+1/(2p)\) to \(-1/(2p)\), exactly the required second power. No third powers occur in this range.

These correction labels are all distinct by unique factorization, all greater than \(X^{4/5}\), and at most \(O(X^{3/5})\) in number. There are at least order \(\sqrt X/T\) of them from the squares alone. Use a one-return block with \(d'=\lceil X^{7/20}\rceil\) levels, consecutive groups of balanced size \(O(X^{1/4})\), \(\lambda'\in(2T/d',3T/d')\), and \(\beta'_j\) just as before. The maximum weight is \(X^{-2/5}\) or less, capacity holds, and \(\min\beta'_j>T/2\). Facts 1 and 2 implement all corrections at cost \(O(X^{7/20}T)=o(\sqrt X)\).

Finally, use the elementary two-channel prime-power dilations of lanes.md for \(p\le X^{2/5}\), at crude cost \(O(X^{2/5}T^2)=o(\sqrt X)\). Direct sums add the formal logarithms. All secondary blocks therefore preserve the stated leading bound.
