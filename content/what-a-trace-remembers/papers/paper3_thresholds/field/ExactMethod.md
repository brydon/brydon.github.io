# Exact averages from smaller curves

## Result and scope

Fix an odd prime power \(q\) and a fixed integer \(C\). Among monic squarefree \(f\) of degree \(m=2g+1\) over \(\mathbb F_q\), group the models by their point count \(K\) over the base field. All sums of the integer power traces \(B_n(f)=q^n+1-\#C_f(\mathbb F_{q^n})\) in the groups, for \(1\le n\le 2g+C\), can be computed in \(q^g\,g^{O(1)}\) bit operations for fixed \(q,C\). The traces needed as input come from curves of genus at most \(g/2+O_{q,C}(1)\). Using just finite-field enumeration of the small traces in place of a polynomial-time point counter gives \(q^{3g/2}g^{O(1)}\) bit operations. The constants depend on the fixed field and offset bound. This is an algorithm for exact totals, including prime powers, and requires no equidistribution hypothesis.

The proof combines standard quadratic character methods (compare [Rudnick on high traces](https://arxiv.org/abs/0811.3649)) with the reduction in [the earlier note](../background/Bound.md). That note uses the functional equation and a bound on uncomputed terms. Here all terms can be recovered exactly if one enumerates enough small kernels. See [Kedlaya](https://arxiv.org/abs/math/0105031) and [Harrison's extension for even degrees](https://arxiv.org/abs/1006.4206) for the polynomial-time input. The included implementation uses elementary enumeration and Newton identities. A search of related work did not settle priority.

## 1. Reduction at a prime of degree d

For \(d\ge1\) write
\[
 U_d(J)=d\sum_{\deg P=d}(J/P),\qquad
 D_t(J)=\sum_{\substack{P\mid J\\ \deg P\mid t}}\deg P
\]
with \(P\) monic irreducible. For any nonconstant monic squarefree \(J\), put \(\alpha_J=1\) if the degree is even and 0 otherwise. For the constant kernel \(J=1\) use \(U_d(1)=d\pi_q(d)\) separately. For the others the exact explicit formula is
\[
 B_n(J)=-\alpha_J-\sum_{\substack{k\mid n\\k\ {\rm odd}}}U_{n/k}(J)
 -{\bf1}_{2\mid n}(q^{n/2}-D_{n/2}(J)). \tag{1}
\]
The extra point at infinity for even monic degree accounts for \(\alpha_J\). For even powers the residue contribution is 1 except at primes dividing the model, giving the last term. Invert the odd-divisor sum by ordinary Möbius inversion to recover \(U_d(J)\) from the \(B\)'s and \(D\)'s with indices at most \(d\).

For \(P\) of degree \(d>1\) and a prescribed vector of rational signs, the group sum of \((f/P)\) is obtained by exactly the steps (A)–(B) of Bound.md, replacing 3 by \(q\), taking \(S\) to be all \(q\) rational places, and replacing \(n\) by \(d\). **Keep the denominator \(1-u^{2d}\)** under the series in (A) when \(d\) is small. In particular, \(G_i\) must be replaced by \(\sum_{w\ge0}G_{i-2dw}\), with negative indices zero. This comes from the omitted local Euler factor at \(P\). The functional equation acts on the completed polynomial of degree \(2h=d+a-1-\nu\) with \(a=|A|\) and \(\nu=1\) for even \(d+a\), zero otherwise. It suffices to use characters of monics \(b\) of degree at most \(h\).

For \(d>q\), \(h<d\). After writing \(ZT b=J\) times a square with squarefree kernel \(J\), the square part contributes no extra zero at \(P\) since \(P\) divides neither \(ZT\) nor \(b\). Thus the sum over \(P\) depends only on \(U_d(J)\) as in (B). In the five-element calculation the same formula holds for every \(d\ge2\). Indeed \(h\le\lfloor(d+4)/2\rfloor<2d\). Therefore \(P\) cannot divide the square factor \(w\) of \(b\). If \(P\mid J\), its zero contribution is already included in \(U_d(J)\). For general fixed \(q\) one may simply enumerate all \(P\) with \(2\le d\le q\) and apply (A) one at a time. These have bounded degree. The linear term \(\sum_f U_1(f)=(K-q-1)N_K\) is already known.

For the large-prime calculation,
\[
 e=\deg J\le h+|Z\triangle T|\le\lfloor(d+a-1)/2\rfloor+q-a
 \le \lfloor(d-1)/2\rfloor+q.
\]
The second inequality holds because \(Z,T\) both avoid \(A\). Thus \(e\le g+O_{q,C}(1)\). One may enumerate each possible kernel once and obtain its trace polynomial, hence all \(B_t\) required by (1). The \(D_t\) can be found using gcd with \(x^{q^t}-x\) calculated modulo \(J\), without factoring. The coefficients (B) are determined by \(e\) and the \(q\) rational signs, so only polynomially many totals for fixed \(q\) need be stored. The exact sign distribution for the original family and the aggregate \(D_t(f)\) are described below. There are \(O_{q,C}(q^g)\) kernels. Their characteristic polynomials take polynomial time per kernel by the cited point-counting algorithms for fixed odd characteristic. The remaining operations, including powering and summation, have bit lengths polynomial in \(g\). Alternatively the first \(\lfloor(e-1)/2\rfloor\) powers suffice by functional symmetry, and enumerating the corresponding finite fields costs \(q^{g/2+O(1)}g^{O(1)}\) per kernel. This proves the stated bounds.

## 2. Exact multiplicity corrections

In exact.py each degree has a distribution on the finite monoid \(\{-1,0,1\}^q\) with coordinatewise multiplication. Give a polynomial the vector \(((f/(x-a)))_{a\in\mathbb F_q}\). Products of polynomials multiply vectors. Distributions multiply by convolution. Write \([k]A\) for the distribution obtained by raising each vector in \(A\) to the \(k\)th power, retaining multiplicities.

Write \(M_e,S_e,I_e\) for distributions of all monics, squarefree monics and monic irreducibles of degree \(e\), respectively. For \(e\ge q\), interpolation gives \(q^{e-q}((q-1)/2)^b\) models for each vector with \(b\) nonzero entries. Enumerate lower degrees directly. The following recurrences are triangular,
\[
 M_e=\sum_{2i\le e} S_{e-2i}*[2]M_i,\qquad
 eM_e=\sum_{i=1}^e W_i*M_{e-i},\qquad
 W_i=\sum_{d\mid i}d[i/d]I_d.
\]
The first follows from the unique squarefree decomposition, the others from the logarithmic derivative of the Euler product of monics. To count the \(D_t\)'s in each signature use
\[
 \sum_{d\mid t}d\sum_{1\le k\le e/d}
       (-1)^{k-1}([k]I_d)*S_{e-kd}.
\]
Indeed inserting a fixed prime \(P\) into the squarefree product means multiplying by \(P u^d/(1+P u^d)\) in the monoid notation. Expand and sum over \(P\). All three calculations need polynomial time in the degree for fixed field size.

The superscript brackets above denote an operation on the distribution to their right. No powers of the group size are being taken. The code checks each collapsed squarefree distribution independently against the inclusion-exclusion counts.


## 3. Why fewer kernels suffice over the field of size five

For \(e=2h+1,2h+2\), consider a binary form of degree \(2h+2\), including infinity among the six rational points. Given \(r\) finite zeros and \(p\) positive finite signs, the number of projective zeros and the signed excess of split over inert points are
\[
 R=r+(e\bmod2),\qquad \beta=2p+r-5+\mathbf1_{2\mid e}.
\]
The oriented average of \(B_t\) depends just on \(h,R,|\beta|\), with an extra minus sign if \(\beta<0\) and \(t\) odd. For \(\beta=0\) odd averages vanish. The proof of projective pooling in proper.md explains why odd and even monic degrees give compatible averages. In particular the statement is about projective traces. Keep the infinity and divisor terms from (1) separate for each original signature.

Set \(f_0=2h+2-R=e-r\), the degree left after removing all rational branch factors. The projective group over the field of five elements acts transitively on each size of subset of the six points, by sharp triple transitivity and passage to complements. Fix the branch set to be infinity and \(0,\ldots,R-2\) when \(R>0\), or the empty set when \(R=0\). Normalize the remaining homogeneous factor \(H\) of degree \(f_0\), nonvanishing at all six rational points, to be monic. A change of overall scalar either preserves the oriented trace or twists the whole model, which changes both the sign of the excess and the trace at odd powers. Thus we can average over these monic representatives when computing oriented traces, even for \(R=0\). For zero excess the odd total is set to zero after averaging over the two twists.

The values of \(H\) at the five finite points determine a remainder \(r_0\) of degree below five. Each of the \(4^5\) possible nonzero evaluation vectors is permuted by the stabilizer of the chosen branch set, with the homogeneous change of coordinates and renormalization included. The action takes a whole fiber of the evaluation map bijectively to another fiber. Hence residues.py retains one representative with its orbit size, even when there are nontrivial stabilizers. Each fiber consists of
\[
 H=r_0+(x^5-x)B
\]
with \(B\) monic of degree \(f_0-5\). For \(f_0<5\) the only possibility is \(H=r_0\) of the right degree and leading coefficient. There is no such factor of degree one. The coefficient \(r\) for the finite root count in exact.py is unrelated to the remainder \(r_0\).

Kernels.cs sieves multiples of \(P^2\) and computes the symbol of the product of \(H\) and the fixed rational factors at all primes of degrees 2 through \(h\). For each such modulus \(P\) or \(P^2\), call it \(V\), interpolate \(I=r_0/V\) at the five rational points. Then \(S=(r_0-VI)/(x^5-x)\) is polynomial, and \(H\equiv(x^5-x)(B+S)\bmod V\). This is the shift used by the code. The first-power sum is \(-\beta\). At even powers all unramified rational points contribute one each. Newton identities and the functional equation recover the higher integer sums up to 29. No limiting formula enters these computations.

For degree seven, the order of the quotient of the multiplicative group by base-field scalars is 19,531, a prime (trial division to 139 suffices). The residue of \(x\) generates this quotient, so its successive powers and their four scalar multiples fill the character table. The script checks coverage. The character of \(x\) is determined by its norm, with \(-1\) square in the field. All other character tables are obtained by squaring directly. Signed bytes aggregate at most 120 symbols per batch. The largest number of primes in a stored degree is 11,160, so signed 16-bit totals suffice. For \(h\le7,t\le29\) the Weil and coefficient bounds keep the sum of absolute terms in a Newton step below \(14\cdot2^{14}5^{29/2}<3.14\cdot10^{15}\). The signed 128-bit group sums are bounded by \(14\cdot5^{14+29/2}<1.18\cdot10^{21}\). Newton arithmetic and aggregate additions run in checked mode.

## 4. Checks and the remaining intervals

The generated tables cover \(0\le f_0\le14\) with \(4\le f_0+R\le16\) even. Genus zero has identically zero power sums. When the pooled coefficient is nonzero, exact.py requires an actual table entry. In genera one through ten every required kernel for offsets three through five is available. The check reproduces all 192 integer totals from direct polynomial enumeration through genus six. The exact integer and rational results for all ten genera are in exact_means.csv. The supplied field/bridge.py uses the same kernel data but retains rigorous error intervals for the corrections from proper powers. Its calculation is not a second independent enumeration of the kernels.

For genera eleven and twelve, use (C) and (D) of Bound.md over the field of size five. The code uses the exact projective averages when available, and applies the Weil bound only after summing the signed coefficients at each common signature. All divisor and infinity corrections are made before pooling. For \(n=27\), use \(U_{27}=-B_{27}+B_9\) and \(|B_9|\le2h5^{9/2}\), as proved in proper.md. The original group uses genus \(g\) in that inequality. Square roots in all the error bounds are rounded up by integer square root. For each rectangle verify both the absolute threshold and nonvanishing denominator, then check both sides of the strict rounding inequality at the four corners. The bound for genera thirteen onward is independent of the tables and is proved in bound5.md.

The orbit counts are checked against the independent formula for each signature. With \(R>0\), the count of monic degree \(f_0+R-1\) models of the corresponding absolute excess and with \(R-1\) rational roots is \(\binom5{R-1}\) times the stored count. For \(R=0\) use the monic degree \(f_0\) count with no finite roots. This check does not presume uniform distribution of the five signs in small degrees.
