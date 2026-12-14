# A self-contained three-site seed certificate

This proof supplies both three-qubit seeds used in four.md, five.md and blocks.md, independently of the earlier solution counts. It needs no polynomial solver. The calculations use exact arithmetic in the prime field of order 101. The determinant construction is a multihomogeneous Dixon–Bézout elimination. We give the argument for these equations directly, without invoking a general resultant theorem.

## Model and genericity argument for all sizes

On an open chain allow independent real coefficients of \(X,Y,Z\) at each site and \(XX,YY,ZZ,XY-YX\) on each adjacent pair for the complex class. The real class has \(X,Z\) and \(XX,ZZ\) instead. In the algebraic parameter spaces allow complex coefficients of the same strings, and take independent product ket and bra marks with sites \((1,c_i)^{\mathsf T}\) and \((1,d_i)\). A physical parameter has real Hamiltonian coefficients and \(d_i=\bar c_i\).

For \(n\) sites use the moment equations below with \(1\le k<2^n\). The trial sites range over \((\mathbb P^1)^{2n}\), including the points at infinity. For simple spectrum and a physical trial pair, equality of normalized moments is equivalent to equality of all energy probabilities, by the invertible Vandermonde transform with the zeroth moment included. Simple spectrum is an open condition attained by independent \(Z\) fields with strengths successive powers of two. Each mark solves the equations, and exchanging its ket and bra also solves them in the symmetric class.

Here is the spreading argument used throughout. The equations define a closed incidence set over the affine parameter space. The union of the indicated sections is closed. Remove it, take the Zariski closure of what remains, and project to the parameters. The image is closed by projectivity of the trial space. Suppose a witness has just the indicated solutions, each with full fibre Jacobian rank \(2n\), with the two sections distinct in the symmetric case. Near each such solution the holomorphic implicit function theorem applied to \(2n\) independent equations gives just one solution branch, already occupied by its known section. Thus no additional solutions approach any point of this fibre. The Euclidean and Zariski closures of a constructible set over \(\mathbb C\) agree, since a Zariski-open dense subset of an irreducible variety is Euclidean dense. Hence the projected closed set excludes the witness. On a nonempty Zariski-open set the fibre has exactly the indicated points, still reduced by the same nonvanishing minors.

The physical slice is Zariski dense by writing \(c_i=u_i+iv_i,\ d_i=u_i-iv_i\), a complex-linear change of variables whose real slice gives conjugate marks. A nonzero polynomial cannot vanish on a positive-measure subset of this real parameter space. Removing the affine boundaries of the physical marks also costs measure zero. Thus the algebraic conclusions apply to almost every physical Hamiltonian and product ray, even when the examples establishing nonvanishing use independent marks or non-Hermitian matrices.

## The two witnesses

Use the coefficient order
\[
 X_1,X_2,X_3,X_1X_2,X_2X_3,Z_1,Z_2,Z_3,Z_1Z_2,Z_2Z_3 .
\]
Site one is the low bit. The real witness \(H_r\) has coefficients
\[
 (113,73,32,33,176,147,211,64,46,149).
\]
For the complex chain take \(H_c=H_r+13iY_1\). This is an integer matrix in the complexification of the complex chain class, since \(iY=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\). The seed need not be Hermitian. In both cases the marked ket and bra have sites \((1,c_i)^{\mathsf T}\) and \((1,d_i)\), with \(c=(1,2,3)\), \(d=(4,5,6)\). Their overlap is \(5\cdot11\cdot19\), nonzero also modulo 101.

Write \(u=(z_1,z_2,z_3,w_1,w_2,w_3)\in(\mathbb P^1)^6\). For \(1\le k\le7\), let
\[
 E_k(u)=\langle d|c\rangle\,\langle w|H^k|z\rangle
       -\langle d|H^k|c\rangle\,\langle w|z\rangle.
\]
These are multilinear in the six homogeneous site pairs. The whole projective fibre is their common zero set. No division by \(\langle w|z\rangle\) is used.

## A matrix of size 720

Write \(E=(E_1,\ldots,E_7)\). Introduce a second tuple \(v\in(\mathbb P^1)^6\). Form the determinant whose seven rows, in order \(r=0,\ldots,6\), are
\[
 E(v_1,\ldots,v_r,u_{r+1},\ldots,u_6).
\]
For each \(i\), rows \(i-1\) and \(i\) become proportional when the homogeneous pairs \(u_i,v_i\) are proportional. In fact both rows are obtained from the same two row vectors by taking the two combinations specified by \(u_i,v_i\). Multilinearity of the determinant therefore gives the factor
\[
 [u_i,v_i]=u_{i0}v_{i1}-u_{i1}v_{i0}.
\]
The six factors are relatively prime. Divide by their product to obtain a polynomial \(\Delta(u,v)\), of multidegrees
\[
 (0,1,2,3,4,5)\quad\text{in }u,\qquad
 (5,4,3,2,1,0)\quad\text{in }v .
\]
Indeed \(u_i\) appears in \(i\) rows and \(v_i\) in \(7-i\) rows before division. Each monomial basis thus has \(6!=720\) elements. Write \(\Delta(u,v)=m(u)^\mathsf T B n(v)\) in these bases.

For **every** projective solution \(u\), the first row of the undivided determinant vanishes. Since \(\prod_i[u_i,v_i]\) is a nonzero polynomial in \(v\) at any fixed projective \(u\), it follows that \(\Delta(u,\cdot)=0\) identically. Thus \(m(u)\) is a nonzero vector in the left nullspace of \(B\). This also works at infinity and when the ket and bra are orthogonal.

Evaluate \(\Delta\) on two Cartesian grids of affine sites \((1,t)\). At index \(i=1,\ldots,6\), use \(t=0,\ldots,i-1\) in the first grid and \(t=8,\ldots,14-i\) in the second. The two grids each have 720 points. Every bracket is nonzero modulo 101. Evaluation in either monomial basis is an invertible tensor product of univariate Vandermonde matrices over this field, and also over \(\mathbb Q\). Thus the rank of the grid matrix equals the rank of \(B\). A nonzero minor modulo 101 lifts to a nonzero minor in characteristic zero.

The script Three.cs checks the following ranks modulo 101.

| Class | Grid matrix | Fibre Jacobian at mark | At exchange | Trace Gram matrix |
|---|---:|---:|---:|---:|
| Complex | 719 | 6 | n/a | 8 |
| Real | 718 | 6 | 6 | 8 |

The trace Gram matrix is \((\operatorname{Tr} H^{i+j})_{0\le i,j\le7}\), with determinant the squared Vandermonde of the eigenvalues. In particular both Hamiltonians have simple spectrum. The script evaluates the Jacobian by increasing one affine coordinate by one. This gives the exact derivative because each equation is affine linear separately in each coordinate and vanishes at the section.

## Why these ranks suffice

The map \(u\mapsto [m(u)]\) forgets the first site coordinate \(u_1\) and embeds the other five projective lines by taking products of all their monomials of degrees \(1,2,3,4,5\), respectively. Equivalently its value is a pure tensor of five monomial vectors. Every positive-degree monomial map on a projective line is injective, including the point at infinity.

In the complex case the left nullspace has dimension at most one. The marked point already gives a nonzero vector in it, so the last five coordinates of every solution agree with those of the mark.

In the real case the two known solutions are the mark and its exchange. They give independent null vectors because they differ in each of the last five coordinates. The nullspace thus has dimension exactly two. Their projective line contains no further image points. To see this, flatten the five factors into the first factor and the remaining four together. Both pairs of corresponding vectors are independent. A linear combination using both coefficients nonzero consequently has matrix rank two, whereas every image point has matrix rank one. Hence the last five coordinates of any solution agree with those of one of the two sections.

Fix those five coordinates. The equations are homogeneous linear in the omitted \(u_1\). They cannot all vanish identically because the Jacobian at the corresponding known solution has rank six, in particular its first column is nonzero. A nonzero homogeneous linear equation on \(\mathbb P^1\) has just one root. This proves that no other solutions exist. The same Jacobian ranks prove reducedness at all the known solutions. No assumption on the behaviour of solution counts under reduction modulo a prime is needed.

Applying the spreading lemma to these witnesses gives both generic three-qubit assertions. The nonphysical parameters of a witness are harmless because the Hermitian slice with conjugate marks is Zariski dense.

## Reproduction

In PowerShell from the directory containing Three.cs run

~~~powershell
Add-Type -Path ./Three.cs
[ThreeDixon]::Test($true)
[ThreeDixon]::Test($false)
~~~

The expected output is

~~~
complex Jacobian 6 Dixon rank 719
real Jacobian 6 swap 6 Dixon rank 718
~~~

The script throws on a degenerate trace Gram matrix or a vanishing marked overlap. All calculations are integer operations modulo 101, with the largest unreduced dot products bounded by \(64\cdot100^2\). No machine-precision approximation or external eigensolver is used.
