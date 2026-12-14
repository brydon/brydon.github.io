# Five sites from two determinants

The perturbation argument of the four-site note also adds a fifth site. Replace the old dimension eight by sixteen and the old site count three by four. The key cost would appear to be a separate calculation for every subset of eigenvectors. A single integer Hamiltonian with the right Galois group does them all.

## The witness

Take four qubits, numbering the low bit first. In the order
\[
 X_1,X_2,X_3,X_4,X_1X_2,X_2X_3,X_3X_4,
\]
use coefficients \(10,64,35,98,34,47,63\). On the same supports with \(Z\) in place of \(X\) use \(80,78,91,37,35,93,52\). This gives a real symmetric integer matrix \(H\). Write \(f(t)=\det(tI-H)\). Use \(s=2\) and the new coupling through \(X_4\).

The script check_five.py verifies the following degrees of the irreducible factors of \(f\), with no repeated factors.

| Prime | Degrees |
|---|---|
| 29 | 1, 15 |
| 31 | 16 |
| 37 | 1, 2, 13 |
| 101 | 1, 1, 1, 1, 1, 1, 10 |

Newton's recursion here uses division only by integers through 16. For each prime \(p\) the degree of \(\gcd(t^{p^r}-t,f)\) counts the roots in the degree-\(r\) extension. Subtracting contributions from proper divisors recovers the number of factors of degree \(r\). After degree eight at most one factor can remain.

By [Dedekind's cycle theorem](https://kconrad.math.uconn.edu/blurbs/gradnumthy/galois-Q-factor-mod-p.pdf), the Galois group contains a 16-cycle and a 15-cycle. The former gives transitivity. The latter gives a transitive point stabilizer and hence double transitivity. Raising the element of type \(1,2,13\) to the thirteenth power gives a transposition. Its conjugates include every transposition, so the group is \(S_{16}\).

## The two determinants

Modulo 101 the six linear roots, in order, are \(4,21,22,52,80,98\), and \(f(t)\) is coprime to \(f(t-2)\). Choose corresponding eigenvectors \(v_i\) and compute
\[
 u_i=((\lambda_i+2)I-H)^{-1} X_4 v_i.
\]
The script checks the following full ranks by elimination modulo 101, using the multidegrees specified in the four-site proof.

* Order 120 for the first five forms \(yv_i\) on four projective lines.
* Order 720 for the six forms \(y(\alpha v_i+\beta u_i)\) on five projective lines.

The separate three-column test for \(A,C,D\) has rank three on these same six rows. The old ket sites are \((1,j)\) and bra sites \((1,4+j)\) for \(j=1,2,3,4\). Their pairing is nonzero. Symmetry permits the transpose tests as in the four-site proof.

The simple roots and eigenvectors lift at 101. The nonzero determinants lift with them, since the needed inverses have unit determinants there. For this rational matrix the Sylvester solution \(M\) is rational, and \(u_i=Mv_i\). The lifted data therefore live in a splitting field after choosing eigenvector representatives by minors. Changing representatives scales the forms by nonzero constants. The full Galois group carries the nonvanishing result for one five-set to every five-set and the result for one six-set to every six-set. No condition on the ordering of real eigenvalues is needed. Nonvanishing of the three-column test at one mark is already sufficient.

Each old product vector now has at most four zero coordinates in the energy basis. Its support has size at least twelve, which both forces any two such supports to overlap and leaves at least six indices available for the augmented exclusion. This is precisely what is required for the two nonproportionality tests. These open conditions can be intersected with the generic four-site conclusion in each chain class separately. The real symmetric witness tests the open conditions in both classes. The complex-class old mark need not belong to the symmetric subspace.

## Conclusion

Repeat the first-order expansion and boundary argument in four.md. The augmented fibre has eleven coordinates, eight old, two new and the divided coordinate. The first-band equation kills the old variations after the added constraint kills one new variation. Independence of the old three columns kills the last two variations. Thus the same compactness and implicit-function argument gives the generic reduced fibre at five sites. Together with the block lemma this removes the last missing size.

The finite part uses Python with NumPy and assertions enabled. Matrix residues are reduced after every elimination step. At these moduli the products, dot products and elimination updates fit in signed 64-bit integers. This calculation certifies polynomial nonvanishing. It does not involve floating-point eigenvectors.
