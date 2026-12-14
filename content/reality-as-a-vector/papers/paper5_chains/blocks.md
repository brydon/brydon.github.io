# Joining chains and removing the independent transposes

## Consequence

For both classes in *Recovering three-qubit product states from energy probabilities*, the entire complexified projective fibre is generically reduced and contains exactly the trivial sections for every
\[
 n\ge3.
\]
The starting cases are the independent certificate in three.md, the one-site extension in four.md and the five-site certificate in five.md. No earlier three-site counts or solver logs are needed. The conclusion holds for almost every physical pair by Zariski density of the Hermitian slice with the marked bra equal to the conjugate transpose of the ket. In the real class the two sections are simultaneous exchange of all ket and bra sites and the original point. This concerns the symmetry orbit of a given decomposition, with a marked product state and a common time origin.

## Block lemma

For the same class, suppose this reduced-fibre result holds at sizes \(m\) and \(n\). It then holds at \(m+n\).

Choose old Hamiltonians \(A,B\), states \((x,y),(z,w)\) with projective product kets \(x,z\) and independent product bras \(y,w\), and simple spectra \(\alpha_i,\beta_j\). Require that all sums \(\alpha_i+\beta_j\) are distinct. This is an open condition attainable by generic relative scaling. Assume \(yx,wz\ne0\). Write \(P_i,Q_j\) for the respective projectors. The old spectral coordinate vectors are \((yP_i x)_i\) and \((wQ_j z)_j\), with sums \(yx,wz\).

At each generic seed there is no product pair whose whole vector of raw spectral coordinates vanishes. Such a pair would be a zero-overlap solution of every old fibre at that Hamiltonian. The known sections have nonzero overlap and are the full old fibre at the chosen mark.

Start at \(H_0=A\otimes I+I\otimes B\). Each raw spectral vector for a product pair is an outer product of the two old vectors, so it never vanishes. A zero-overlap solution is impossible. After normalizing the vectors to have coordinate sum one, agreement of outer products is equivalent to agreement in each block separately, by taking the two marginals. This also proves simplicity of every resulting point. Indeed a tangent vector killing the new probabilities kills both marginals, so vanishes by old simplicity. Equivalence with the original moment equations, including their tangent spaces at these points, follows by the invertible Vandermonde transform and nonvanishing overlap.

For complex chains this proves the lemma immediately by the spreading argument. In the real class there are generically four points, corresponding to independent transposes in the two blocks. It remains to exclude the two partial transposes.

## A first-order witness transverse to every product variation

Assume now the two old matrices are symmetric. Let
\[
 a=\frac{yAx}{yx},\quad b=\frac{wBz}{wz},\quad
 W=(A-aI)\otimes(B-bI).
\]
There is a unique polynomial \(f\) of degree less than \(2^{m+n}\) with \(f(H_0)=W\). Indeed the required values at the distinct sums of eigenvalues are \((\alpha_i-a)(\beta_j-b)\). Its coefficients are rational functions of the matrix entries and marks on the open set in question. For example solve the trace Gram system of the powers of \(H_0\), whose determinant is the nonzero squared Vandermonde. Freeze this polynomial throughout the following perturbation.

For any product ket and bra, normalize the expectation by the overlap. At \(H_0\) the expectation of \(f(H_0)\) is a product of two centred expectations. At all four marked or transposed points both factors vanish, by symmetry of \(A,B\). Thus its differential in the state coordinates vanishes at each point.

Perturb to \(H_\epsilon=H_0+\epsilon V\), where \(V=X_m\otimes X_{m+1}\) denotes the allowed \(XX\) bond across the cut, with identities elsewhere. The derivative at zero of the normalized expectation of \(f(H_\epsilon)\) at each **fixed** point is rational in the old data, simply by differentiating the matrix polynomial. The marked derivative and the partially transposed derivative are generically unequal, as the following witness shows.

Take both old Hamiltonians diagonal sums of site \(Z\) fields with all combined energies distinct, for example using successive powers of two as field strengths. Put ket and bra at every spectator site equal to \((1,0)\), up to transpose. At both boundary sites put the ket \((1,1)^{\mathsf T}\) and bra \((1,0)\). On the four basis vectors indexed by the boundary bits, denote the two single-bit energy changes from 0 to 1 by \(\Delta_A,\Delta_B\). Then \(f\) takes the value zero at \(00,01,10\) and the value \(\Delta_A\Delta_B\) at \(11\). For a diagonal matrix with distinct entries \(\lambda_j\), the derivative of a polynomial in a direction \(V\) has off-diagonal entries
\[
 V_{ij}\frac{f(\lambda_i)-f(\lambda_j)}{\lambda_i-\lambda_j}.
\]
This follows by summing the geometric progression for each monomial. The bond connects \(00\) with \(11\) and \(10\) with \(01\). The marked derivative therefore equals \(\Delta_A\Delta_B/(\Delta_A+\Delta_B)\ne0\), whereas transposing one block leaves only the \(10,01\) entry in the expectation, giving zero. Both partial transposes have the same derivative by simultaneous transposition. This diagonal example tests only a nonzero rational function. It need not itself have simple product fibres. Irreducibility lets us impose this nonvanishing together with all the previous generic conditions.

At either partial transpose, simplicity gives a square subsystem of the original moment equations with invertible state Jacobian. By the holomorphic implicit function theorem every nearby solution must lie on its one analytic branch over \(\epsilon\). Along that branch, the difference between its normalized \(f(H_\epsilon)\) expectation and the marked one has nonzero derivative at zero. Indeed the state variation contributes zero and the two fixed-state derivatives differ. But this difference must vanish at any solution, since the degree of \(f\) lies within the measured moments. Hence no nearby solution remains for sufficiently small nonzero \(\epsilon\). The two other simple sections persist and are locally unique. Projective compactness excludes all other limits. The spreading lemma proves the real case.

Finally every integer at least six is a nonnegative sum of threes and fours, starting with \(6=3+3,\ 7=3+4,\ 8=4+4\) and adding three repeatedly. This explains why five sites alone require the separate argument in five.md.

## What the certificates establish

The resulting statement concerns **every size at least three** and almost every pair of Hamiltonian and marked product ray in each of the two specified open-chain models. At a physical point the independent bra is the adjoint of its ket. In the complex model the product ray is unique. In the real model the second solution is its entrywise complex conjugate in the given product basis. The ambiguity is simultaneous across the entire chain.

The argument fixes the Hamiltonian and asks about a product state. It neither recovers an arbitrary entangled state nor classifies all factorizations that could make an unknown Hamiltonian local. Exceptional parameters are unavoidable. For example a diagonal Hamiltonian with simple spectrum loses all relative phases of a product state.

The checks can be read in three stages.

| Sites | Check | Role |
|---|---|---|
| 3 | Three.cs | Bounds the entire projective fibre |
| 4 | check_four.py | Excludes limiting pairs in three old sites |
| 5 | check_five.py | Uses one five-set and one six-set |

Run the two Python checks with assertions enabled. The last requires NumPy. The three-site test uses the PowerShell commands in the first part. The modular arithmetic certifies ranks and nonvanishing. The analytic continuation, genericity and assembly arguments are ordinary proofs, outside the scope of these computations.
