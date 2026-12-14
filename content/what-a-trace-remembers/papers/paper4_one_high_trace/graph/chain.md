# A single chain with fewer active channels

For the same formal trace problem as in the cyclic construction, let \(T=\log X\) and let \(L\) be the sum of the directed lengths. One obtains
\[
  \limsup_{X\to\infty}\frac{\inf L}{\sqrt X}\le e+\frac4e=4.18979959\ldots .
\]
This bound holds for lengths that are logarithms of rationals greater than one. The infimum refers to graph choices separately for each cutoff. The unrestricted lower bound does not establish optimality of this constant.

The two changes are to share the launch and exit channels at interior levels of short runs, and to let the number of visits to a level decrease along a single chain. The latter requires paying an incremental delay when moving to the next shell, rather than paying the whole delay from the cutoff in every shell.

## The rotation calculation

Consider an active line visited \(R\) times, in order \(t=1,\ldots,R\). At each visit rotate the active line and an auxiliary line \(C\), using row vectors and the matrix
\[
\begin{pmatrix}\cos\theta_t&\sin\theta_t\\-\sin\theta_t&\cos\theta_t\end{pmatrix}.
\]
Its launch and exit magnitudes, including the straight portions of the active line, are
\[
a_t=\sin\theta_t\prod_{u<t}\cos\theta_u,\qquad
b_t=\sin\theta_t\prod_{u>t}\cos\theta_u.
\]
With \(z=2/(R+1)\), take the reference angles \(\sin^2\theta_t=z\). Then \(a_t^0 b_t^0=q_R=z(1-z)^{(R-1)/2}\) independently of \(t\), and \(Rq_R\to c=2/e\).

**Local interpolation.** Fix an integer \(B\ge1\). For all \(R\ge3\), there is a tolerance \(\eta_B>0\), independent of \(R\), such that any positive \(q_{ti}\), \(0\le i<B\), with \(|\log(q_{ti}/q_R)|<\eta_B\) can be realized by \(B+1\) active lines satisfying
\[
a_{ti} b_{t,i+1}=q_{ti}\quad(0\le i<B,\ 1\le t\le R).
\]
Start with the reference angles on line 0. At each step put \(b_{t,i+1}=q_{ti}/a_{ti}\) and solve the angles of the new line in reverse order. In detail, with \(D_t=1-\sum_{u\ge t}b_u^2\), take \(\sin^2\theta_t=b_t^2/D_{t+1}\). This yields \(a_t=b_t\sqrt{D_1/(D_t D_{t+1})}\) as long as \(D_1>0\). At the reference point \(D_1^0=(1-z)^R\ge e^{-3}\) for \(R\ge3\), by \(\log(1-z)\ge-z/(1-z)\). If \(\max_t|\log(b_t/b_t^0)|\le\delta\), then \(|D_t-D_t^0|\le e^{2\delta}-1\) for every \(t\). For sufficiently small absolute \(\delta\), all \(D_t\ge e^{-3}/2\) and the formula for \(a_t\) gives \(\max_t|\log(a_t/a_t^0)|\le C\delta\) for an absolute \(C\). Iterating this estimate only \(B\) times gives the claimed tolerance. No regularity of the prescribed weights in \(t\) is required.

The reference constant has a sharp interpretation for this mechanism. For arbitrary angles,
\[
\prod_{t=1}^R|a_t b_t|=\prod_{t=1}^R z_t(1-z_t)^{(R-1)/2}\le q_R^R,\qquad z_t=\sin^2\theta_t .
\]
For a run with \(B\) edges and \(B+1\) active lines, each endpoint contributes at most \(R^{-R/2}\) to the product of all singleton magnitudes by the arithmetic-geometric mean inequality and \(\sum a_t^2,\sum b_t^2\le1\). Hence their geometric mean is at most \(q_R^{1-1/B} R^{-1/B}\). As \(B\to\infty\), this tends to \(q_R\), achieved at every position by the reference angles. This is a restriction on the single-rotation mechanism, not a universal bound on quantum graphs.

## Chain of shells

Fix \(B\) and let \(w>0\) be sufficiently small for the preceding interpolation, with \(w<\log2\). Use shells \(Y_h<p\le e^wY_h\), \(Y_h=Xe^{-hw}\), \(1\le h\le H\), ending at the last \(Y_H\ge2\sqrt X\). Set
\[
R_h=\lfloor c\sqrt{Y_h}\rfloor,\qquad c=2/e.
\]
In each shell sort the primes and form as many full runs of \(B R_h\) primes as possible, setting the remaining primes aside. For a run put \(R=R_h\), and split its primes into \(B\) consecutive groups of size \(R\). In group \(i\) denote the \(t\)-th prime by \(p_{ti}\). The target weights \(p_{ti}^{-1/2}\) have log ratio to \(q_R\) of absolute value at most \(w/2+o(1)\), uniformly in all shells. Thus every run admits the interpolation above for \(w<\eta_B\) and sufficiently large \(X\). By the prime number theorem every shell has a full run for large \(X\).

The following auxiliary directed walk specifies an ordered list of interactions, not the final scattering graph. Put the runs in each shell consecutively on an oriented line, with their endpoints abutting. A run consists of \(B\) target edges, numbered \(0,\ldots,B-1\), visiting local levels \(0,\ldots,B\). Adjacent runs use separate active lines even at a common level. Before shell 1 put a guard edge from a root to its first level. Before every later shell put a guard edge from the preceding shell's last level to the new shell's first. From the last level of each shell allow an edge back to the root.

For \(t=1,\ldots,R_1\), start at the root, follow the chain through all shells \(h\) with \(R_h\ge t\), and return to the root by the edge from the deepest one reached. Concatenate these trips to get a list of \(k\) steps with \(k+1\) vertices, numbered in time order. Thus every target edge and every guard in shell \(h\) occurs \(R_h\) times. The return-to-root edges here are ordinary steps of the auxiliary walk.

## Physical channels

Place one active line per local level of each run and one auxiliary line \(C\) through the \(k+1\) successive vertices. Give every intervertex channel a baseline length \(\epsilon>0\) with \(k\epsilon<1\). At a visit to local level \(i\) in trip \(t\) rotate that active line with \(C\) by its angle \(\theta_{ti}\). At a common endpoint of successive runs rotate the ending line first, then the starting line. All other lines pass straight through. At the root there is no rotation. The channels on \(C\) associated to the first guard get an additional length \(g_1\in(2w,2w+1/T)\), and those for later guards an additional length \(g_h\in(w,w+1/T)\). The other \(C\) channels cost just \(\epsilon\).

For each run write \(\ell_{ti}=\log p_{ti}\) and put
\[
x_{ti}=\sum_{a=i}^{B-1}(\ell_{ta}-\ell_{1a}),\quad 0\le i\le B.
\]
Each \(x_{ti}\) is nondecreasing in \(t\), starts at zero, and is at most \(w\) since the log intervals of the groups are disjoint. On active line \(i\), place the extra length \(x_{t+1,i}-x_{ti}\) just after visit \(t<R\). This makes the extra prefix length at visit \(t\) equal \(x_{ti}\). The final line has zero extra length.

For each target edge \(i\) let \(\beta_i=\ell_{1i}-x_{R,i+1}\). Wire the terminal output of line \(i+1\) back to the initial input of line \(i\) with length \(\beta_i-k\epsilon>0\). In each run this leaves just the terminal output of line 0, wired to the initial input of line \(B\) at length \(G\in(T,T+1)\). The auxiliary line returns to itself at length \(G\). Every vertex scattering is orthogonal and the returns are a permutation. Choose \(\epsilon,G,g_h\) with rational exponentials. The log gaps and the return lengths then also have rational exponentials.

## Verification

Each physical traversal uses a return and at least \(k\epsilon\) baseline length. Since \(\beta_i\ge\log Y_h-w>T/2\), only one traversal using a short return can contribute. In \(-\log\det(I-D(s)U)\), the \(k+1\) choices of initial vertex cancel the factor \(1/(k+1)\). Fix a short return from line \(i+1\) to line \(i\) in shell \(h\).

Assign each active line its fixed level in the chain and \(C\) the level of the current auxiliary vertex. All rotations preserve level. The \(C\)-steps of a path therefore form a directed walk in the chain from level \(i\) to level \(i+1\) of the specified run. Without any reset it must take exactly the specified target edge. With a reset it must traverse all guards \(1,\ldots,h\) after its last reset. This costs more than \((h+1)w\) beyond the baseline, while \(T-\beta_i\le(h+1)w\). No reset can contribute.

With one target step at trip \(t\), the path must stay on line \(i\), launch to \(C\), exit at once onto line \(i+1\), and stay on it. The sole possible change between active lines without taking a \(C\)-step is from an ending line to a starting line of the next run, which cannot help either before this launch or after this exit. Thus the coefficient is \(-a_{ti} b_{t,i+1}=-p_{ti}^{-1/2}\). Its total delay is
\[
\beta_i+x_{ti}+x_{R,i+1}-x_{t,i+1}=\ell_{ti}.
\]
All other positive delays at most \(T\) have zero coefficient in this block.

## Cost

Write \(N_h\) for the number of target edges in shell \(h\), without counting repeated visits, and \(N=\sum_h N_h\). The shell count divided by \(R_h\) differs from \(N_h\) by less than \(B\). The bound \(N_h=O_w(\sqrt{Y_h}/\log Y_h)\) and the prime number theorem give, with \(z=e^{-w/2}\),
\[
\frac{NT}{\sqrt X}\longrightarrow\frac{e^w-1}{c}\sum_{h\ge1}z^h=\frac{1+z^{-1}}c .
\]
The bound is summable after normalization since \(T/\log Y_h\le2\). The \(N\) short returns cost at most \(NT\) and the \(N/B+1\) long returns cost at most \((N/B+1)(T+1)\). Baselines cost \(O_B(N+1)\) as \(k\epsilon<1\). Extra active lengths are bounded by \(w(N+N/B)\). The guard cost, divided by \(\sqrt X\), has upper limit
\[
c w\left(z+\frac{z}{1-z}\right)
\]
since \(R_h/\sqrt X\le c z^h\). Consequently, taking \(w\downarrow0\) at fixed \(B\), and then \(B\to\infty\), gives the claimed \(2/c+2c=e+4/e\). These are iterated bounds on a limsup over cutoffs, without an assumed effective rate for interpolation.

The primes set aside across the shells number \(O_{w,B}(\sqrt X)\). They cost \(o(\sqrt X)\) using the separate balanced block with \(\lceil X^{1/3}\rceil\) levels in the earlier refinement. The middle-prime block, pair corrections and small-prime dilations there apply verbatim with \(Z=Y_H<2e^w\sqrt X\), also at cost \(o(\sqrt X)\). These independent graph components add their formal logarithms. Deterministic straight intervals may be contracted between interactions to keep the channel count linear in the number of prime labels, since the extra guard and reset steps number \(O_w(\sqrt X)\).
