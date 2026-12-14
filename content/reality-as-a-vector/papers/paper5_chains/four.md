# Adding a fourth qubit by separating the two energy bands

## Result and the three-qubit input

In the notation of *Recovering three-qubit product states from energy probabilities*, the complex chain and the real chain are globally unique at **four qubits** as well. More precisely, on a nonempty Zariski-open subset of the complexified parameters, the full projective fibre is a single reduced point in the complex class and consists of the two reduced points related by exchanging the ket and bra sites in the real class. This includes exclusion of every zero-overlap solution. The real-slice conclusions follow as in the paper. The result concerns the stated symmetry orbit and does not classify other local presentations.

The independent certificate in three.md supplies the three-qubit input, including simplicity. Simplicity holds generically by openness of a nonzero Jacobian minor along each known section. The additional exact certificate in check_four.py concerns only eight-dimensional matrices and multilinear forms on at most four copies of the projective line. Both certificates concern algebraic witnesses in the complexified parameter spaces. In the physical conclusion the original ket is paired with its conjugate transpose and the Hamiltonian is Hermitian.

## Notation and three open conditions

Write \(H\) for the old three-qubit Hamiltonian, with distinct eigenvalues \(\lambda_i\), \(1\le i\le8\), right eigenvectors \(v_i\), and dual left rows \(l_i\) with \(l_i v_j=\delta_{ij}\). Write \(X\) for Pauli \(X\) on the last old site. Fix \(s=2\) and require that \(H\) and \(H+sI\) have disjoint spectra. Put
\[
 M(H+sI)-HM=X,\qquad NH-(H+sI)N=X.
\]
These Sylvester equations have unique solutions. In particular
\[
 Mv_i=((\lambda_i+s)I-H)^{-1}Xv_i .
\]
For old projective product kets \(x\) and bras \(y\) define three vectors of length eight by
\[
 A_i=(l_i x)(y v_i),\qquad
 C_i=(l_i x)(y Mv_i),\qquad
 D_i=-(l_i Nx)(y v_i).
\]
Use representatives in local projective charts whenever limits or derivatives are taken.

We require the following.

1. For any four indices, the four linear forms \(l_i x\) have no common zero on product kets. Likewise the four \(y v_i\) have no common zero on product bras.
2. For any five indices, the five forms \(y(\alpha I+\beta M)v_i\) have no common zero on product bras times \((\alpha:\beta)\in\mathbb P^1\). Likewise the five forms \(l_i(\alpha I+\beta N)x\) have no common zero on product kets times that projective line.
3. At the marked old pair \((x_*,y_*)\) with \(y_*x_*\ne0\), the vectors \(A_*,C_*,D_*\) are linearly independent.

In particular \(A(x,y)\ne0\) for every product pair, as each of its two factors is nonzero at five or more indices. The same support argument gives
\[
 C(x,y)\notin \mathbb C A(x,y),\qquad
 D(x,y)\notin \mathbb C A(x,y)
 \tag{1}
\]
for **every** pair, including pairs with \(yx=0\). For example \(C=\mu A\) would force \(y(M-\mu I)v_i=0\) at the five or more indices with \(l_i x\ne0\).

These are Zariski-open conditions. One can work over the finite cover ordering the distinct eigenvalues, take local eigenvector frames, and use properness of the product of projective lines to exclude common zeros. The bad sets do not depend on scaling eigenvectors and their finite union over index sets descends under the finite map. For condition 3 the columns are independent of choices of frames up to permutation. The certificate below proves nonemptiness already on the real-chain linear space with complexified parameters. The complex-chain linear space contains this space. Thus the three conditions hold generically in each class. Intersect their open set with the generic open set of the three-qubit theorem **separately for each class**. The symmetric certificate is not being used as a unique complex-chain seed. The parameter spaces are irreducible, so both intersections are nonempty.

## Perturbation and the projective boundary

Take any old parameter in the intersection. Order the new qubit first in the block notation and use
\[
 H_\epsilon=\begin{pmatrix}H&\epsilon X\\ \epsilon X&H+sI\end{pmatrix}.
\]
Subtracting \(sI/2\) from the full matrix places it in the specified four-qubit chain class. This scalar shift does not change any fibre by binomial expansion. Only a new on-site \(Z\) field and the final \(XX\) bond have been used. Choose the marked ket and bra
\[
 (1,0)^{\mathsf T}\otimes x_*,\qquad (1,1)\otimes y_* .
\]
They belong to the complexified parameter space. Real-slice genericity will follow by spreading.

For small complex \(\epsilon\) the spectrum stays simple. The change of eigenbasis from the block-diagonal problem is
\[
 I+\epsilon\begin{pmatrix}0&M\\N&0\end{pmatrix}+O(\epsilon^2).
\]
Indeed conjugating the unperturbed matrix by this expression gives precisely the indicated first derivative by the Sylvester equations. Analytic eigenvectors exist near a simple spectrum. Their individual scalings cancel from the spectral projectors.

Let the unknown ket and bra be \(z\otimes x,w\otimes y\), with \(z=(z_0,z_1)^{\mathsf T}\), \(w=(w_0,w_1)\). Denote their raw spectral coefficients in the first and second bands by \(a,b\). The upper-energy-labelled second block has
\[
 b=z_1w_1 A+\epsilon(z_1w_0 C+z_0w_1D)+O(\epsilon^2),
 \qquad a=z_0w_0 A+O(\epsilon).
 \tag{2}
\]
The word “band” distinguishes the two copies, without requiring their real energy ranges to be ordered. The marked coefficients are \(a_*=A_*+O(\epsilon)\) and \(b_*=\epsilon D_*+O(\epsilon^2)\). Put
\[
 \tau=(z_0w_0+z_1w_1)\frac{yx}{y_*x_*}.
\]
The moment equations are exactly \(a=\tau a_*, b=\tau b_*\) by the Vandermonde transform, even when \(\tau=0\). The zeroth-moment equation holds identically.

Take any sequence of solutions with \(\epsilon\ne0\) tending to zero. By projective compactness pass to a convergent subsequence and use local charts at its limit. Since \(A\ne0\) there, the second-band equation gives \(z_1w_1=O(|\epsilon|)\). Pass further so \(z_1w_1/\epsilon\to\lambda\). In the following displays all site variables are limiting values. The first-band equation and the divided second-band equation give
\[
 z_0w_0 A=\tau A_*,\qquad
 \lambda A+z_1w_0 C+z_0w_1 D=\tau D_*.
 \tag{3}
\]
If \(z_0w_0=0\), then \(\tau=0\) and exactly one of \(z_1w_0,z_0w_1\) is nonzero. The second equation contradicts (1). This is the step that excludes solutions escaping into the base locus of the decoupled problem.

Otherwise work with \(z_0=w_0=1\). The first equation is exactly the old projective fibre problem. Its only choices are the marked pair and, in the real class, its exchange. Choose representatives agreeing with those fixed vectors so \(\tau=1\) at the limit. At the marked pair independence in condition 3 forces \(\lambda=0,z_1=0,w_1=1\). In the real class the matrices are symmetric before and after perturbation, \(N=-M^{\mathsf T}\), and \(C,D\) interchange under exchange of the old ket and bra. Hence the sole other limit is the exchanged full marked point.

## Excluding nearby secondary branches

In the charts \(z_0=w_0=1\) introduce an extra affine coordinate \(\lambda\). Keep the first-band equations, adjoin \(z_1w_1=\epsilon\lambda\), and use the holomorphic second-band equations
\[
 \lambda A+\frac{b-z_1w_1 A}{\epsilon}=\tau\,\frac{b_*}{\epsilon}.
\]
Both quotients extend analytically across zero by (2). At the limiting marked solution the differential of the added constraint imposes \(dz_1=0\) in the fibre. The first-band equations then impose zero variation in all six old coordinates by simplicity of the old point. The new second-band equations impose \(A_*\,d\lambda+D_*\,dw_1=0\), so the two remaining variations vanish. The exchanged case follows by symmetry. The fibre Jacobian has full rank nine.

The implicit function theorem applied to nine independent equations now leaves only the known section through each limit, with \(\lambda=0\). For \(\epsilon\ne0\) the augmented system is equivalent even infinitesimally to the original one by eliminating \(\lambda\). The compactness argument excludes any other solutions for all sufficiently small nonzero \(\epsilon\), as any contrary sequence would have one of these limits. Thus we have a finite reduced witness in the full projective space. The spreading lemma in the original paper proves the result.

## Exact certificate

The coefficient order for the old matrix is \(X_1,X_2,X_3,X_1X_2,X_2X_3,Z_1,Z_2,Z_3,Z_1Z_2,Z_2Z_3\), with site 1 the low bit. Take
\[
 (113,73,32,33,176,147,211,64,46,149).
\]
Modulo 257 the distinct eigenvalues are \(30,51,61,65,120,223,224,254\). Translation by 2 gives a disjoint set. Since the matrix is symmetric, the dual rows are proportional to the transposes of the eigenvectors, and \(N=-M^{\mathsf T}\). It thus suffices to check the forms from the right eigenvectors for conditions 1 and 2. For condition 3 take old sites \((1,u_i)\) with \(u=(1,2,3)\) on the ket and \((4,5,6)\) on the bra. Their overlap is \(5\cdot11\cdot19\ne0\bmod257\).

For \(d+1\) multilinear forms on \((\mathbb P^1)^d\), multiply each by all monomials of multidegree \((0,1,\ldots,d-1)\). Express the results in multidegree \((1,2,\ldots,d)\). Both counts are \((d+1)!\). Full rank precludes a common zero over the algebraic closure, since not all monomials of this multidegree vanish anywhere. The script checks every one of the \(\binom84=70\) matrices of size 24 and \(\binom85=56\) matrices of size 120 by modular Gaussian elimination.

All the nonvanishing tests lift to characteristic zero. The eight simple roots lift by Hensel's lemma, the corresponding eigenvectors lift using a unit minor, and the inverses defining \(Mv_i\) exist integrally at 257. The tested nonzero minors remain nonzero on the lifts. These lifted data lie in a number field generated by the eigenvalues and admit a complex embedding. This is an argument by explicit nonvanishing, not an inference from point counts modulo a single prime.

Run the standard-library script with Python 3.8 or newer, assertions enabled. No eigensolver or Gröbner software is needed for this extra step.
