# Extending the reference criterion to supersingular partners

The target \(E\) is still ordinary. Use the notation of **inverse.md**. For a finite field \(k\), let \(\mathcal T_k\) be its list of elliptic traces, including the supersingular cases of [Waterhouse, Theorem 4.1](https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf). Then a subset \(J\) of the hidden coordinates can be recovered by a single partner of different trace if and only if
\[
           u\in\mathcal T_k,\qquad u\ne t,\qquad M_J\mid(t-u)
\]
for some \(u\). In addition to checking the four ordinary candidates from §3, one checks the finite list of supersingular traces. The same rule works over degree \(n\) with \(q^n,t_n\) and the corresponding modulus at that degree.

**Necessity.** The determinant argument in Lemma 2 uses only the common determinant \(q\). For any partner, recovering both possible adjacent hidden depths \(b_\ell-1,b_\ell\) requires a common scalar at depth \(b_\ell\) when the target is maximal at this prime. Thus \(\ell^{2b_\ell}\mid(t-u)\).

**Sufficiency.** Choose any elliptic curve of trace \(u\). Let \(G\) be its rational \(\ell\)-adic Frobenius and \(a=b_\ell\). As before \(Y=(G-AI)/\ell^a\) has integral trace and determinant. Consequently it preserves a full lattice. For instance, if \(T\) is the initial Tate lattice, \(T'=T+YT\) is stable by Cayley–Hamilton. The map \(G=A I+\ell^aY\) acts as the required scalar modulo \(\ell^a\) on \(T'\) and preserves it bijectively because \(q\) is an \(\ell\)-adic unit. The finite subgroup \(T'/T\) of \(V_\ell/T\), identified with geometric \(\ell\)-primary torsion, is Galois stable. Quotienting the curve by this subgroup gives the desired lattice. Quotient simultaneously by the sum of the chosen subgroups at all primes of \(J\), since an isogeny of prime-to-\(\ell\) degree induces an isomorphism on \(T_\ell\). This is the usual lattice–subgroup correspondence in [Waterhouse, §§2–3](https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf). It includes scalar supersingular Frobenius without any change.

The partition bound of three still holds, because the ordinary sufficient threshold for merging two blocks remains valid. A degree-three extension still suffices by the ordinary construction. Both bounds remain sharp.

## Example ruling out every partner at degree two

Take \(\omega^2-\omega+1=0,\ \pi=-781+1800\omega,\ q=2\,444\,161\), a prime, and \(t=238\). The eight possible conductors \(f\mid30\) form the fiber of the maximal order. Here again \(b=(3,2,2)\) and \(h=(2,1,1)\) at \(2,3,5\). At degree one the moduli are \(64,81,625\). Each is feasible with the ordinary trace \(t-M\), but the smallest pair product \(5184\) exceeds \(2\sqrt q+238\). Three references are necessary.

At degree two, even the endpoints of the Hasse interval are too close. A single different trace must differ by at least
\[
             M(2)=4\cdot1800^2=12\,960\,000 .
\]
The farthest displacement permitted by the Hasse bound is
\[
             2q+|t^2-2q|=9\,720\,000.
\]
At degree three, \(u_3=t^3-3qt+9\cdot1800^2=-1\,702\,489\,682\) is an ordinary trace. One curve of that trace suffices, and its Frobenius tensor with the eight target orders has first Smith factor \(5400/f\) for the explicit order specified below. This example avoids the endpoint issue of the Gaussian-integer example in **inverse.md**.

## Reproduction

Run **python -B check_inverse.py** using Python 3.8 or later with assertions enabled. The script uses exact integer arithmetic. It enumerates all 14,130 ordinary trace classes over prime powers \(q\le1000\), comparing the predicted equivalence classes of conductors against direct gcd calculations through at least degree 48 and at the lcm degree. Among them, 128 classes require two degrees, and 274 have at least one hidden coordinate for the maximal order. It also checks 378 local fixed-reference sequences through degree 480 in the Gaussian example.

For both sharp examples the script checks the Smith factors directly by gcds of all minors in the four-by-four matrix. With \(\pi^n=a+b\omega\), \(\operatorname{Tr}(\omega)=T\), \(\operatorname{Nm}(\omega)=N\), and \(k\) the square root of the required modulus for the selected block of primes, the matrices used are
\[
 F=\begin{pmatrix}a&-bfN\\ b/f&a+bT\end{pmatrix},\qquad
 G=\begin{pmatrix}a&-(q^n-au+ a^2)/k\\ k&u-a\end{pmatrix}.
\]
These are multiplication by Frobenius in the respective bases \(1,f\omega\) and \(1,(\pi'-a)/k\), where \(\pi'\) has trace \(u\) and norm \(q^n\). The second basis is integral by the trace and norm argument. These ordinary orders occur by Waterhouse's theorem, and the common scalar characterization ensures the same local Smith factors on the actual Tate modules. The numerical checks use the orders directly and do not require Weierstrass equations.
