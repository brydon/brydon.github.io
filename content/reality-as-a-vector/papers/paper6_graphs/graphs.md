# The exact projector wall for every interaction graph

## Statement

Let \(G=(V,E)\) be a simple graph on \(n\ge1\) qubits. Include the identity, every one-site Pauli operator and all nine two-site products on each edge. All coefficients may vary freely and may vanish. For a state \(\rho\) define
\[
 a_i=\sum_{\alpha=X,Y,Z}\langle \sigma_i^\alpha\rangle^2,\qquad
 b_{ij}=\sum_{\alpha,\beta=X,Y,Z}
 \langle \sigma_i^\alpha\sigma_j^\beta\rangle^2,\qquad
 W=\sum_i a_i+\sum_{ij\in E} b_{ij}.
\]
Then
\[
 W\le n+|E|.
\]
Equality holds exactly for products across the following blocks. Each isolated two-vertex component may carry any pure pair. Every other vertex must carry its own pure one-qubit state. This includes mixed inputs in the inequality.

Let \(N=2^n\). For the isolated-level target \((\sqrt{N-1},-1/\sqrt{N-1},\ldots,-1/\sqrt{N-1})\) or its negative, the least RMS eigenvalue error over the graph pattern is
\[
 \delta_G=\sqrt{1-\frac{n+|E|}{N-1}}.
\]
This resolves the chain and ring cases posed at the end of the earlier projector-wall note. For \(n\ge3\), substituting \(n-1\) or \(n\) edges gives the two formulae there. The graph shape is immaterial to this scalar distance. It can still change the family attaining equality.

## One calculation at each vertex

If Hermitian involutions \(P_j\) anticommute in pairs, then \(\sum_j\langle P_j\rangle^2\le1\). Indeed \((\sum_j c_j P_j)^2=\|c\|^2 I\), so taking \(c_j=\langle P_j\rangle\) gives the inequality. In particular \(a_i\le1\). Put \(d_i=1-a_i\) and \(x_{ij}=b_{ij}-1\).

With just one neighbour \(j\), choose three anticommuting families. One is
\[
 X_i X_j,\ X_i Y_j,\ X_i Z_j,\ Y_i,\ Z_i .
\]
Cycle the axis at \(i\) for the other two. This proves \(b_{ij}+2a_i\le3\), or \(x_{ij}\le2d_i\).

With two distinct neighbours \(j,k\), one family is
\[
 X_iX_j,\ X_iY_j,\ X_iZ_j,\
 Y_iX_k,\ Y_iY_k,\ Y_iZ_k,\ Z_i.
\]
Again cycle only the axis at \(i\). Thus \(b_{ij}+b_{ik}+a_i\le3\), giving \(x_{ij}+x_{ik}\le d_i\).

With three distinct neighbours use a different axis at \(i\) for each neighbour and all three axes at the other end. These nine strings anticommute in pairs. Three cyclic assignments of the central axes cover all 27 terms once, so the three excesses sum to at most zero. Averaging over triples gives the same nonpositive bound on the sum for any star with at least three leaves. No condition on the edges between those leaves is needed.

Consequently the local deficit
\[
 D_i=d_i-\tfrac12\sum_{j\sim i}x_{ij}
\]
is nonnegative at every vertex. It is at least \(d_i/2\) when the degree is two and at least \(d_i\) at degree zero or degree at least three. Summing gives \(D=\sum_i D_i=n+|E|-W\ge0\).

## Equality and stability

Equality forces every vertex of degree other than one to have a pure marginal and hence to factor from the rest. A leaf adjacent to such a vertex has \(b_{ij}=a_i a_j\le1\), forcing purity at that leaf too. In a two-vertex component the deficit is exactly \(4(1-\mathrm{tr}\,\rho_{ij}^2)\) by the Pauli expansion. A pure pair factors from the rest. Conversely every stated product has the required sum.

There is a dimension-free stability estimate. Let \(D'\) be the sum of deficits on components other than isolated pairs, and \(S\) the sum of \(d_i\) on their vertices of degree at least two. Then \(S\le2D'\). Every edge of those components touches such a vertex. The positive excesses at any one vertex have sum at most \(2d_i\), by applying the preceding star bounds to the subset of positive neighbours. Therefore
\[
 \sum_{i\text{ outside isolated pairs}}d_i
 \le D'+2S\le5D'.
\]
Choose a principal eigenvector for each single-site marginal outside the pairs and each pair marginal inside them. A single site's error is \((1-\sqrt{a_i})/2\le d_i/2\). For a pair the error is at most \(1-\mathrm{tr}\,\rho_{ij}^2\). The block projectors commute. Their union bound gives an equality state \(\phi\) with
\[
 \langle\phi|\rho|\phi\rangle\ge 1-\tfrac52 D .
\]
Here the deficit is absolute. A small relative deficit on a growing graph need not give a useful global fidelity guarantee.

## From correlations to the spectrum

A matrix with the target spectrum has the form \(Q_\psi=(N|\psi\rangle\langle\psi|-I)/\sqrt{N-1}\). For any Hermitian \(H\), minimising \(\mathrm{tr}(H-Q_\psi)^2\) over \(\psi\) places \(\psi\) in the top eigenspace of \(H\) and gives the sorted squared spectral error. For fixed \(\psi\) project \(Q_\psi\) orthogonally onto the permitted Pauli strings. Each retained nonidentity string contributes its squared expectation divided by \(N-1\) to the retained mean square norm. The target has mean square one. Maximising \(W\) gives the formula, and changing the sign of \(H\) gives the reflected case. This proof uses the full edge pattern. Removing individual axes or fixing nonzero couplings changes the problem.

## Reproduction

Run graph.py with Python 3.10 or later. It constructs the three covers, tests pairwise anticommutation and verifies how often each string occurs. It also enumerates all 33,867 labelled simple graphs with one through six vertices to check the incidence count and isolated-pair bookkeeping. The inequalities and stability estimate above apply without a size restriction.
