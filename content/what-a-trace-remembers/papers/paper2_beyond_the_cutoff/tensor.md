# What a tensor of two Frobenius maps detects

Two ordinary elliptic curves over \(\mathbb F_{1237}\) can have isomorphic groups of points over **every** finite extension, yet pairing each with the same third curve gives different local tensor measurements. The distinction persists even though the two product surfaces have identical zeta functions and Brauer groups of the same order. The groups themselves have different exponents, 9 and 27.

This is a finite-field result. It uses the two-leg matrix case of arithmetic tensor geometry and the integral structure of Frobenius. It gives no spectral interpretation of the classical Riemann zeros. The argument below is a derivation, with no claim of priority.

## The measurement

Let \(E_1,E_2\) be ordinary elliptic curves over \(k=\mathbb F_q\) of characteristic \(p\). Fix \(\ell\ne p\). Write \(F_i\) for the \(q\)-power Frobenius on the free rank-two Tate module \(T_\ell E_i\), with trace \(t_i\) and determinant \(q\). Consider the map on the rank-four module of integral linear maps from \(T_\ell E_2\) to \(T_\ell E_1\),
\[
 D(X)=F_1X-XF_2.
\]
It has the same elementary divisors as \(F_1\otimes F_2-qI\). Indeed, multiply the output on the right by \(F_2^{-1}\), then identify \(F_2^{-T}\) with \(F_2/q\) by the standard alternating form in dimension two. Multiplication by \(q\) is a unit locally.

For a matrix \(M\) with nonzero Smith factors \(\ell^{a_1},\ldots,\ell^{a_m}\) up to units, use
\[
 P_\ell(M)=\log\left(\sum_{i=1}^m\ell^{-a_i}\right),\qquad H(M)=\log m.
\]
This is the unit-distance, unit-scale local matrix formula in [Eto, §5.1, Theorem 5.2](https://hexagonmath.org/pdf/2612.01637v1#page=11). Integral invertible row and column changes preserve it. The tensor product producing the matrix and its subsequent evaluation as a two-leg matrix are separate operations. The full theory of higher tensors is unnecessary here.

## A local formula

Define the integer
\[
 s=\max\{a\ge0:\ F_1\equiv cI,\ F_2\equiv cI\pmod{\ell^a}
                      \text{ for some }c\in\mathbb Z_\ell\}.
\]
The same scalar must work on both modules. The integer is finite because ordinary Frobenius has distinct eigenvalues over the algebraic closure of \(\mathbb Q_\ell\).

* For \(t_1\ne t_2\), let \(r=v_\ell(t_1-t_2)\). The four exponents are
\[
 \boxed{(s,s,r-s,r-s)},\qquad 0\le2s\le r.
\]
* For \(t_1=t_2\), the map has rank two. Its two nonzero Smith factors have exponents \(s,s\).

Thus in the first case
\[
 P_\ell(D)=\log\!\left(2\ell^{-s}+2\ell^{-(r-s)}\right).
\]
At known \(r\) this strictly decreases on the integers \(0\le s\le r/2\). The single real value therefore determines every Smith exponent. For equal traces it is \(\log 2-s\log\ell\).

**Proof.** Over any commutative ring, the identity \(AX=XB\) for every two-by-two \(X\) implies that \(A,B\) are the same scalar. Use the identity matrix and then the matrix units. Consequently \(s\) is the minimum entry valuation of \(D\). Subtract a common scalar modulo \(\ell^s\), divide both Frobenius matrices by \(\ell^s\) after subtraction, and reduce modulo \(\ell\). The resulting operator \(X\mapsto AX-XB\) is nonzero and has rank at least two. If \(B\) is nonscalar, it has a cyclic vector \(v\), and an intertwiner is determined by \(Xv\) because \(X(Bv)=A(Xv)\). If \(B\) is scalar and \(A\) nonscalar, each column lies in an eigenspace of dimension at most one. Distinct scalars give rank four. Hence the first two exponents equal \(s\). With equal traces, the characteristic polynomials coincide and are separable, so the intertwiner space over \(\mathbb Q_\ell\) has dimension two. This proves that case.

For unequal traces put \(C(X)=X-q F_1^{-1}X F_2^{-1}\). Cayley–Hamilton gives
\[
 D C=C D=(t_1-t_2)I.
\]
In fact, on expanding the left side the two scalar terms are \(F_i+qF_i^{-1}=t_iI\). Left multiplication of the output of \(C\) by \(F_1\) gives the operator \(F_1X-X\operatorname{adj}(F_2)\). Replacing \(F_2\) by its adjugate preserves the simultaneous scalar condition at every modulus, since adjugation is an involution in dimension two that fixes scalar matrices. The first two exponents of \(C\) are therefore \(s,s\). Since \(C=(t_1-t_2)D^{-1}\), its ordered exponents are \(r\) minus those of \(D\) in reverse order. This proves the formula, including at \(\ell=2\).

## Arithmetic meaning

Let \(X=E_1\times E_2\). For \(\ell\ne p\), the elementary divisors above give precisely the cyclic factors of \(\operatorname{Br}(X)[\ell^\infty]\) as an abstract abelian group. Omit zero exponents. In particular for unequal traces the order of this primary group is always \(\ell^{2r}\), but its exponent is \(\ell^{r-s}\).

Here is a counting proof. For \(m=\ell^a\) the Kummer exact sequence gives the order of \(\operatorname{Br}(X)[m]\) as \(|H^2(X,\mu_m)|/|\operatorname{Pic}(X)/m|\). Let \(G\) be the Galois group of the finite field, and let \(h\) be the rank of \(\operatorname{Hom}_k(E_2,E_1)\), equal to the nullity of \(D\) by Tate's theorem. The following standard facts explain the cancellation.

1. Because \(G\) has \(\ell\)-cohomological dimension one, Hochschild–Serre gives the order of \(H^2(X,\mu_m)\) as the product of \(|H^1(k,H^1(\bar X,\mu_m))|\) and \(|H^2(\bar X,\mu_m)^G|\). The first is \(|\operatorname{Pic}^0(X)(k)/m|\) by Kummer and Lang's theorem.
2. Künneth and the Weil pairing identify the second group with two copies of \(\mathbb Z/m\) and the equivariant maps \(E_2[m]\to E_1[m]\). The last summand is the kernel of \(D\bmod m\).
3. The Picard group modulo its degree-zero part is free of rank \(2+h\), from the two factors and the correspondence group \(\operatorname{Hom}_k(E_2,E_1)\). See [Katayama, §5.1, equation (5.2)](https://rikkyo.repo.nii.ac.jp/record/2001708/files/A633_Dissertation.pdf#page=46).

Consequently
\[
 \#\operatorname{Br}(X)[\ell^a]=\frac{|\ker(D\bmod \ell^a)|}{\ell^{ah}}
 =\ell^{\sum_i\min(a,a_i)} .
\]
These orders for all \(a\) determine the asserted group. The total-order formulas for nonisogenous factors and self-products are classical, as in [Milne, 1968](https://jmilne.org/math/articles/1968b.pdf#page=12). The calculation here keeps the local elementary divisors.

For a self-product there is a particularly short inverse. Put \(\mathcal O=\operatorname{End}_k(E)\), and \(b=[\mathcal O:\mathbb Z[\pi]]\) for the Frobenius \(\pi\). Then
\[
 \boxed{\sum_{\ell\ne p}\big(\log 2-P_\ell(D)\big)=\log b
            =\tfrac12\log\#\operatorname{Br}(E\times E).}
\]
Indeed, write \(\mathcal O=\mathbb Z+\mathbb Z\theta\) and \(\pi=A+b\theta\) after choosing the sign of \(\theta\). A congruence \(F\equiv cI\bmod\ell^a\) holds exactly when \(\pi-c\) lies in \(\ell^a\mathcal O\), taking an integer representative for \(c\). This follows by factoring the endomorphism through multiplication by \(\ell^a\) when it kills \(E[\ell^a]\). Thus the largest \(a\) is \(v_\ell(b)\). Ordinarity gives \(p\nmid(t^2-4q)\), so \(p\nmid b\). This determines the endomorphism order inside a fixed ordinary isogeny class. Distinct curves with the same order and trace give the same self-product measurements.

## Two curves indistinguishable over every extension

Take the prime \(q=1237\) and \(\pi=34+9i\), of norm \(1237\) and trace \(68\). Let \(E_c\), \(c=1,3\), have that Frobenius and endomorphism order \(\mathbb Z+c\mathbb Z i\). For a third curve \(E_*\), take
\[
 \omega=(1+\sqrt{-59})/2,\qquad \pi_*=-11+9\omega,\qquad
 \operatorname{End}(E_*)=\mathbb Z[\omega].
\]
Since \(\omega^2-\omega+15=0\), this also has norm \(1237\), with trace \(-13\). Both traces have absolute value below \(2\sqrt{1237}\) and are coprime to \(1237\). The orders contain the corresponding Frobenius. These data give actual ordinary curves by [Waterhouse, Theorems 4.1 and 4.2](https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf).

**Point groups.** For all \(n\ge1\), write \((34+9i)^n=A_n+B_n i\). The two groups \(E_c(\mathbb F_{q^n})\) have the same order by their common trace. Their smaller invariant factors are
\[
 \gcd(A_n-1,B_n/c).
\]
This is the ordinary elliptic curve group criterion of [Heuberger and Mazzoli, Corollary 2.2](https://arxiv.org/pdf/1605.03474#page=2), also immediate from [Lenstra's module description](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1996c/art.pdf). Only the prime 3 can distinguish the two gcds. In the binomial expansion, for \(k\ge2\),
\[
 v_3\!\left(\binom nk 9^k\right)\ \ge\ v_3(n)+2k-v_3(k)
 \ \ge\ v_3(n)+3 .
\]
The \(k=1\) contribution is purely imaginary. The lifting-the-exponent formula gives \(v_3(34^n-1)=1+v_3(n)\). Hence
\[
 v_3(A_n-1)=1+v_3(n),\qquad v_3(B_n)=2+v_3(n).
\]
Both gcds have valuation \(1+v_3(n)\). Thus the point groups are isomorphic at every extension degree. In particular the two-leg values on \(1-F^n\) alone cannot distinguish the two curves.

**Tensor with the reference curve.** For \((E_c,E_*)\), take \(\ell=3\). The trace difference is 81, so \(r=4\). The respective maximal scalar depths are \(v_3(9/c)\) and 2 by the factorization argument above. The scalar representatives \(34\) and \(-11\) agree modulo 9. Thus \(s=2\) for \(c=1\) and \(s=1\) for \(c=3\).

| Pair | Smith exponents at 3 | \(\exp P_3(D)\) | Brauer group |
|---|---|---|---|
| \(E_1,E_*\) | \(2,2,2,2\) | \(4/9\) | \((\mathbb Z/9)^4\) |
| \(E_3,E_*\) | \(1,1,3,3\) | \(20/27\) | \((\mathbb Z/3)^2\oplus(\mathbb Z/27)^2\) |

Both total orders are \(81^2\) by the nonisogenous case of Milne's formula. In particular there are no other primary factors. The same determinant valuation contributes in both rows, but the matrix measurement detects its distribution across the elementary divisors.

**Numerical verification.** The multiplication matrices in the order bases are
\[
 F_c=\begin{pmatrix}34&-9c\\9/c&34\end{pmatrix},
 \quad G=\begin{pmatrix}-11&-135\\9&-2\end{pmatrix}.
\]
They have the same local scalar conditions as the Tate modules. For a direct check, flatten \(X\) row by row, form \(F_c\otimes I-I\otimes G^T\), and take the gcd of all minors of each positive order. For \(c=1\) the four gcds are \(9,81,729,8115957\), and for \(c=3\) they are \(3,9,243,8115957\). Successive quotients starting from 1 reproduce the exponents in the table. Exact integer iteration through \(n=1000\) also confirmed the two point-group gcds agree. The binomial argument proves the equality for all \(n\).

The matrix measurement in this example is a compact encoding of two classical invariants, the common scalar congruence and the trace difference. It does not require a higher-order tensor product formula or establish a new theorem about the Riemann hypothesis.
