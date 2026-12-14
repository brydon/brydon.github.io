# Two certificates for Pauli sector lengths

For an $n$-qubit density matrix, let $A_w$ be the sum of squared expectations of all weight-$w$ strings in $\{I,X,Y,Z\}^{\otimes n}$. Write $t=\binom nw$. We prove

* $A_4\le\binom n4$ for every $n\ge8$, with the threshold sharp.
* $A_w\le t$ for every $w\ge2$ and $n\ge 3w^2-2w$. For $w=1$ the bound holds for all $n$.

In either range the corresponding Lovász theta number equals $t$. The consequences for pure states are the tail inequality at **$k=4$ for all $n>4$**, and at arbitrary $k\ge2$ for all $n\ge3k^2-2k$. For $n\ge8$ in the first case, sum the single-sector inequalities using the known bounds for $w=1,2,3$, then use $\sum_{w=0}^n A_w=2^n$. For $n=7$, tensor with a single pure qubit. The resulting eight-qubit fourth sector is $A_4+A_3\le70$. Add $A_1\le7$ and $A_2\le21$ to get the required $98$. In the general range again sum the sector bounds. Equality in these sums forces $A_1=n$, so every one-qubit marginal is pure and the state is a product. The claim about equality concerns the sum. Even-sector bounds can be saturated by entangled states. The two remaining sizes at $k=4$ admit a separate proof below.

[Wyderka and Gühne, Conjecture 6](https://arxiv.org/pdf/1905.06928) ask for eventual validity for each weight and report evidence for the eight-qubit threshold. The eventual claim already follows from [Anschuetz, Chen, Kiani and King, Appendix B, Proposition B.1](https://arxiv.org/pdf/2408.15699#page=9). Their commutation index is $\max A_w/(3^w\binom nw)$ and their stated sufficient condition is $2n+1\ge3^w$. Our general bound replaces that exponential sufficient size with a quadratic one. Their Lemma B.1 reviews the theta argument we use. We make no priority claim.

## Five and six qubits

For two copies of a pure state let $p_m$ be the probability that exactly $m$ local pairs are singlets when measured against their complementary triplet spaces. Global swap symmetry permits only even $m$. Since $X\otimes X+Y\otimes Y+Z\otimes Z=2\,\mathrm{SWAP}-I$ has eigenvalues $1,-3$, the sector polynomial satisfies

$$
\sum_j A_j z^j=\sum_{m\ \mathrm{even}} p_m (1+z)^{n-m}(1-3z)^m.
$$

For $n=5$ this immediately gives $A_5=\sum_m3^mp_m\ge1$. For $n=6$ the sum of the last two coefficients on the right is $3^m(7-4m/3)$ in each summand, equal to $7,39,135,-729$ for $m=0,2,4,6$ respectively. Thus

$$
A_5+A_6-7=32(p_2+4p_4-23p_6).
$$

The missing constraint comes from the fact that the two copies are identical. Write $J=iY$, and $c=|\psi^{\mathsf T}J^{\otimes6}\psi|$. Contracting against six normalized singlets gives $p_6=c^2/64$. For any site $i$, take a Schmidt decomposition

$$
\psi=\sqrt{\lambda}\,u\otimes a+\sqrt{1-\lambda}\,v\otimes b
$$

across that site and its complement. In the bilinear form defining $c$, both diagonal terms vanish since $J$ is skew-symmetric. Each cross term has modulus at most $\sqrt{\lambda(1-\lambda)}$ by unitarity of both $J$ and $J^{\otimes5}$. Hence $c^2\le4\det\rho_i$. The probability of a singlet at that site is $(1-\operatorname{tr}\rho_i^2)/2=\det\rho_i\ge16p_6$. Summing gives

$$
2p_2+4p_4+6p_6\ge96p_6,\qquad p_2+2p_4\ge45p_6.
$$

The tail defect is therefore at least $32(2p_4+22p_6)\ge0$. If the defect vanishes, first $p_4=p_6=0$ and then $p_2=0$. At either size equality requires $p_0=1$, so all one-qubit marginals have zero determinant and the state is a product. Conversely every pure product state gives equality.

## The matrix to certify

Two strings $P,Q$ of weight $w$ share $r$ active sites and disagree on $b$ of those sites. They anticommute exactly when $b$ is odd. Use a real symmetric matrix $M_{P,Q}=m_{r,b}$ with $m_{r,b}=1$ for even $b$. Its largest eigenvalue bounds $A_w$. To see this for pure $\psi$, take $v_P=P\psi$ in the underlying real Hilbert space with inner product $\operatorname{Re}\langle\cdot,\cdot\rangle$. These are unit vectors orthogonal on anticommuting pairs. For real coefficients $a_P$,

$$
\Big\|\sum_P a_Pv_P\Big\|^2
=\sum_{P,Q} M_{P,Q}a_P a_Q(v_P,v_Q)
\le \lambda_{\max}(M)\sum_P a_P^2,
$$

by applying the matrix bound in every real coordinate. Apply the transpose map to $\psi$ and use convexity for mixed states. This is a dual theta certificate for the anticommutation graph. The all-$Z$ family of $t$ strings attains the independent-set lower bound.

## Elementary diagonalization

Assume $n\ge2w$. At each active site decompose the three label coordinates as the unit constant vector and its two-dimensional orthogonal complement. Fix a set $D$ of $d$ sites carrying contrasts, and fix one vector in an orthonormal contrast basis at each such site. The resulting invariant block is indexed by $k=w-d$ subsets of $N=n-d$ remaining sites. If two of those subsets have intersection $s=r-d$, their entry is

$$
a_d(s)=3^{w-r}\sum_{b=0}^r m_{r,b}[z^b](1-z)^d(1+2z)^{r-d}. \tag{1}
$$

Indeed at common sites the mismatch-counting kernel is $I+z(J-I)$, with eigenvalues $1-z$ and $1+2z$. At each of the $2(w-r)$ unpaired sites a contrast is killed and the constant vector contributes $\sqrt3$. These blocks exhaust the label decomposition.

Put $h=N-k=n-w$ and use downward factorials $(a)_j=a(a-1)\cdots(a-j+1)$. For $0\le j\le k$ put

$$
p_j^{N,k}(s)=\sum_{i=0}^j(-1)^i\binom ji
\frac{(s)_{j-i}}{(k)_{j-i}}\frac{(k-s)_i}{(h)_i}.
$$

The block eigenvalues are

$$
\lambda_{d,j}=\sum_{s=0}^k\binom ks\binom h{k-s}a_d(s)p_j^{N,k}(s). \tag{2}
$$

Here is one verification independent of association-scheme conventions. Average over $k$-sets $Y$ meeting a fixed $k$-set $X$ in $s$ points. For any fixed $j$-set $U$, the conditional expectation of $1_{U\subseteq Y}$ equals $(s)_a(k-s)_{j-a}/((k)_a(h)_{j-a})$, with $a=|U\cap X|$. Expand this function of $a$ in $\binom a\ell=\sum_{V\subseteq U,|V|=\ell}1_{V\subseteq X}$. The coefficient at $\ell=j$ is the $j$th forward difference at zero, precisely $p_j^{N,k}(s)$. Thus this averaging operator acts by that scalar modulo the span of lower-degree indicators. These indicator spaces are nested by summing over one-point extensions, and at degree $k$ span all functions. This proves (2) and shows the all-ones matrix contributes zero for $j>0$.

## Eight qubits

For $(n,w)=(8,4)$ take $m_{r,b}=1-u_{r,b}$, with all entries of $u$ zero except

$$
(u_{1,1},u_{2,1},u_{3,1},u_{4,1},u_{3,3},u_{4,3})
=(11/8,9/4,5/8,33/2,3,1).
$$

Equations (1) and (2) give, row by row in $d$ and left to right in $j$,

$$
\begin{array}{c|rrrrr}
0&70&-236&7&-146&-20\\
1&70&91/4&113/2&-535/2\\
2&70&-373/2&95/2\\
3&70&-25/8\\
4&70
\end{array}
$$

so the largest is $70$. For larger $n$, average the bound over eight-qubit marginals. Each weight-four string is counted $\binom{n-4}{4}$ times, giving the desired bound.

For sharpness take the graph state of the six-vertex wheel (a pentagon with a universal hub), tensor a pure qubit. For a vertex subset $U$ the product of the corresponding graph stabilizers $X_v\prod_{u\sim v} Z_u$ has support $U\cup\operatorname{Odd}(U)$, where the latter set consists of vertices with an odd number of neighbors in $U$. These 64 products are the entire stabilizer, so counting by support gives $1+45z^4+18z^6$ for the graph state. The check below enumerates all 64 subsets. The product with the extra qubit multiplies the enumerator by $1+z$, leaving $A_4=45>35$.

## A quadratic sufficient size

Set
$$
m_{r,b}=1-\frac{t}{r\binom wr\binom h{w-r}}\quad(b=1),\qquad m_{r,b}=1\quad(b\ne1).
$$
Only the $b=1$ formula requires $r\ge1$. For $d>0$, plugging this into (1) and (2) gives

$$
\frac{\lambda_{d,j}}{t}
=\sum_{r=d}^w (B_r-B_{r-1})p_j^{N,k}(r-d),
\qquad
B_r=3^{w-r}\frac{\binom rd}{\binom wd},\quad B_{d-1}=0.
$$

Indeed the $b=1$ coefficient is $2r-3d$, and $B_r-B_{r-1}=B_r(3d/r-2)$. Thus $\lambda_{d,0}=t$. For $j>0$, $p_j^{N,k}(k)=1$, so summation by parts gives

$$
1-\frac{\lambda_{d,j}}{t}=\frac{j(N-j+1)}{kh}
\sum_{s=0}^{k-1} B_{d+s}\,p_{j-1}^{N-2,k-1}(s).
$$

This uses $p_j^{N,k}(s+1)-p_j^{N,k}(s)=j(N-j+1)p_{j-1}^{N-2,k-1}(s)/(kh)$, obtained by differencing the two falling factorials and collecting terms. For $d=0$, the all-ones contribution is $3^wt$ for $j=0$ and zero for $j>0$. The correction divided by $t$ is $-2\sum_{s=1}^w 3^{w-s}p_j^{n,w}(s)$. This again gives $\lambda_{0,0}=t$.

The only remaining sign check in both cases is

$$
\sum_{s=L}^{K}3^{K-s}c_s p_J^{K+H,K}(s)\ge0
$$

for nonnegative nondecreasing $c_s$, whenever $H\ge3K(K-L)$ and $H\ge K$. Here $L=0$ or $1$, $0\le J\le K$. Ignore the trivial $J=0$ case. In the defining double sum pair each nonzero negative term $(s,i)$, $i$ odd, with $(s+1,i-1)$. This is injective and the latter term is positive since $s\ge J-i$ and $K-s\ge i$. The absolute ratio is

$$
3\frac{c_s}{c_{s+1}}\frac{J-i+1}{s+1}
\frac{(K-J+i)(K-s)}{i(H-i+1)}
\le\frac{3K(K-L)}{H}\le1
$$

because $i(H-i+1)\ge H$. This proves the sign check.

For $d=0$ take $(K,H,L)=(w,n-w,1)$ and $c_s=1$. For $d>0$ take $(K,H,L)=(w-d-1,n-w-1,0)$ and $c_s=\binom{d+s}d$ up to a positive constant. Both hypotheses follow from $n\ge3w^2-2w$ and $w\ge2$. This proves the second certificate.

## Consequence for the spectral wall

For the pattern allowing all Pauli strings through weight four on \(n>4\) qubits, let \(N=2^n\). The isolated-level spectrum of mean zero and variance one has least RMS error
\[
 \delta_4(n)=\sqrt{1-\frac{\sum_{j=1}^4\binom nj}{2^n-1}}.
\]
Indeed, the target matrices are \((N|\psi\rangle\langle\psi|-I)/\sqrt{N-1}\). Orthogonal projection onto the allowed strings retains a fraction \(\sum_{j=1}^4 A_j/(N-1)\) of their squared norm, and optimising over the eigenvector gives the sorted spectral error by the projector argument. At eight qubits the distance is \(\sqrt{93/255}\).

The table gives exact values for the cases where the earlier note compared bounds. The score omits the identity. The tail is the minimum squared correlation weight outside the allowed pattern. The distance column is rounded.

| Qubits | Best score | Tail | Squared distance | Distance |
|---:|---:|---:|---:|---:|
| 5 | 30 | 1 | 1/31 | 0.179605 |
| 6 | 56 | 7 | 7/63 | 0.333333 |
| 7 | 98 | 29 | 29/127 | 0.477856 |
| 8 | 162 | 93 | 93/255 | 0.603909 |
| 9 | 255 | 256 | 256/511 | 0.707798 |
| 10 | 385 | 638 | 638/1023 | 0.789719 |
| 11 | 561 | 1486 | 1486/2047 | 0.852021 |
| 12 | 793 | 3302 | 3302/4095 | 0.897969 |

The distinction between a single sector and the whole sum matters here. At seven sites the wheel example has 45 fourth-sector points, ten above the product value, and just one point across the first three sectors. It misses the optimal total by 52. The one-qubit extension argument rules out every attempt to make up that shortfall while keeping a score above 35 in the fourth sector and attaining equality in the total.

## Reproduction

Run **python verify.py** with Python 3.10 or newer, with assertions enabled. It enumerates the six-qubit two-copy coefficients, checks the eight-qubit spectrum by two exact methods, enumerates the six-qubit graph stabilizers and tests the general certificate at its stated threshold for every $2\le w\le12$, including the forward-difference formula and summation-by-parts identity. These finite checks supplement the general proof above.
