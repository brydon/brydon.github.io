# Recovering the signs using quadratic twists

The two assignments in the trace-recovery draft have the same limiting trace means at every fixed offset. Adding any fixed collection of low traces to a single high trace cannot separate them, as proved below. One quadratic twist does separate them. Every original polynomial is retained, including those sharing a factor with the twist.

## A separating example

Over \(\mathbb F_3\) use the ordered places \(x,x-1,x^2+1\) and let
\[
 A=(+1,-1,0),\qquad B=(0,0,+1),\qquad Q=x^2+x+2.
\]
The polynomial \(Q\) is irreducible. Its signs are \((-1,+1,-1)\). In the quadratic residue field its value is \(1+x\), of norm \(2\). For each monic squarefree \(f\) of degree \(2g+1\) form the smooth curve
\[
 C_f^Q:\quad y^2=Qf/\gcd(Q,f)^2.
\]
The genus is \(g+1\) when \(Q\nmid f\) and \(g-1\) when \(Q\mid f\). Let \(T_n(C)=(3^n+1-\#C(\mathbb F_{3^n}))/3^{n/2}\). Then
\[
 \lim_{g\to\infty}\sqrt3\,\mathbb E[T_{2g+3}(C_f^Q)\mid A]=-\frac{320}{81},
 \qquad
 \lim_{g\to\infty}\sqrt3\,\mathbb E[T_{2g+3}(C_f^Q)\mid B]=0.
\]
Both original assignments give the polynomial \(1-z^2\). The twist changes these to \((1+z)^2\) and \(1+z^2\), respectively. Their leading coefficients equal 1, and the coefficients of \(z\) are 2 and 0. The common kernel below is even and has value \(80/27\) at zero. This gives the displayed limits by the twist theorem. A threshold at \(-160/81\) therefore identifies the assignment for all sufficiently large genera.

## Theorem and conventions

Fix an odd prime power \(q\), a finite set \(S\) of distinct monic irreducibles, and signs \(\sigma_R=(f/R)\in\{0,1,-1\}\). The average is uniform on the monic squarefree polynomials of degree \(2g+1\) satisfying these signs. For general \(q\), replace 3 by \(q\) in the trace normalization. Let \(Q\) be any fixed monic squarefree polynomial of even degree \(e\) coprime to every member of \(S\). Set \(\tau_R=(Q/R)\) and \(d_R=\deg R\). Write
\[
 H_\rho(z)=\prod_{R\in S}(1-\rho_R z^{d_R}),\qquad
 K_S(z)=\frac{1-z^2/q^2}{(1-q^{-1})(1-z^2/q)}
 \prod_{R\in S}\frac{(1+q^{-d_R})(1-z^{2d_R}/q^{2d_R})}{1-z^{2d_R}/q^{3d_R}}.
\]
For any signs \(\rho\) and any fixed integer \(j\), put
\[
 M_j(\rho)=[z^{-j}]\left(-K_S(z)\frac{H_\rho(1/z)}{H_\rho(z/q)}\right)
\]
using the Laurent expansion at zero. For \(Q=1\) this is the formula of Theorem 3.1 in the draft. The extension is
\[
 \boxed{\lim_{g\to\infty}q^{j/2}\mathbb E[T_{2g+e+j}(C_f^Q)\mid\sigma]= M_j(\tau\sigma).}
\]
The indexing uses the maximal possible genus \(g+e/2\). If \(L=\gcd(Q,f)\), the actual genus is \(g+e/2-\deg L\). Thus the offset relative to the smooth model is \(j+2\deg L\). The formula includes all these offsets with their correct weights.

## First proof by changing the genus

This proof requires only Theorem 3.1 and the local probabilities (3) from the draft. First let \(Q\) be irreducible of even degree \(e\). Put \(r=q^{-e}\) and \(\rho=\tau\sigma\). On the set of curves with signs \(\rho\) at \(S\), write \(F(z)=-K_S(z)H_\rho(1/z)/H_\rho(z/q)\). Use \(F_0\) for the same generating function with the additional condition of ramification at \(Q\), and \(F_*\) for the limiting generating function with \(Q\) unramified, allowing either sign. Theorem 3.1 and (3) give
\[
 F_0=(1+r)\frac{1-r^2 z^{2e}}{1-r^3 z^{2e}}F,\qquad
 F_*=(1+r)F-rF_0 .
\]
Indeed, \(F\) is the mixture of \(F_0,F_*\) with respective weights \(r/(1+r),1/(1+r)\), since \(Q\) lies outside \(S\).

For \(Q\nmid f\), the map \(f\mapsto Qf\) is a bijection onto all models of genus \(g+e/2\) with signs \(\rho\) and ramification at \(Q\). For \(Q\mid f\), the map \(f\mapsto f/Q\) is a bijection onto all models of genus \(g-e/2\) with signs \(\rho\) and \(Q\) unramified. The original two strata have limiting probabilities \(1/(1+r)\) and \(r/(1+r)\). The second uses offset \(j+2e\), so its scaled mean has an additional factor \(q^{-e}=r\). Hence the desired generating function is
\[
 \frac{F_0+r^2 z^{2e}F_*}{1+r}
 =\frac{1-r^3z^{2e}}{1+r}F_0+r^2 z^{2e}F=F.
\]
This proves the example and the prime case, including the contribution from the lower genus.

## Second proof for all even-degree squarefree twists

Here are the changes to the proof of Theorem 3.1. Write \(m=2g+1\), \(n=2g+e+j\), and \(\chi_C(b)=(b/C)\). By the explicit trace formula, replacing the smoothed equation by the unreduced character sum
\[
 -q^{-n/2}\sum_{k\deg P=n}\deg P\, (f/P)^k (Q/P)^k
\]
costs at most \(e q^{-n/2}\) pointwise. Only primes dividing \(\gcd(Q,f)\) can be missing. The even powers still give \(-\mathbf1_{2\mid n}+O_q((m+e)q^{-n/2})\), and odd powers at least three give \(O_q(q^{-n/6})\).

As in the draft expand the indicator into terms \(W(f)=\chi_C(f)\mathbf1_{(f,B)=1}\), with \(B,C\) disjoint squarefree products from \(S\). Write \(a=\deg C\), \(\nu=\mathbf1_{2\mid n+a}\), \(2h=n+a-1-\nu\), and \(v=1/(qu)\). In the calculation for degree-\(n\) primes there is just one new multiplier, \((Q/P)\). For \(T\mid B\) the old dual coefficient average in (5) becomes
\[
 \operatorname{Avg}_{\deg P=n}(Q/P)\chi_{PC}(T)L^*_{PC}(v)
 \quad\leadsto\quad
 \chi_C(Q)v^e\,
 \frac{v^{\deg T}\prod_{R\mid C}(1-v^{2d_R})}{(1-v)^\nu(1-qv^2)} .
\]
Here \(L^*_{PC}(v)=(1-v)^{-\nu}\sum_b\chi_{PC}(b)v^{\deg b}\) with \(b\) monic. The surviving terms have \(QTb\) square, exactly \(b=QT w^2\). For these terms \(\chi_C(Tb)=\chi_C(Q)\mathbf1_{(w,C)=1}\). In degrees at most \(2h\) we have \(\deg w<n\), so \(P\nmid w\). For nonsquares the prime average is \(O_q((1+\deg(QTb))q^{-n/2})\) by the same Weil bound as in the draft. Thus before reversal the degree-\(k\) error is \(O_{q,Q,S,j}(gq^{k-n/2})\) for \(k\le 2h\). Reversal multiplies it by \(q^{h-k}\), giving \(O_{q,Q,S,j}(g)\). The square tail \(k>2h\) is bounded after reversal by \(O_q(q^{h-k/2})\). For fixed \(S\) the denominator coefficients grow at most polynomially, so after the trace normalization the combined error is \(O_{q,Q,S,j}(g^{O_S(1)}q^{-g})\). All other error bounds are unchanged up to constants for fixed parameters.

In (6) the change to the rational integrand is precisely \(\chi_C(Q)t^{-e}\), with \(t=qu\). Its even shift preserves the parity extraction. The old coefficient was taken at \(t^{-(j+e)}\), so the new coefficient equals the old one at \(t^{-j}\) multiplied by \(\chi_C(Q)\). The even-power term is unchanged because its main term is supported on \(C=1\) and \(e\) is even. Finally \(\chi_C(Q)=\prod_{R\mid C}\tau_R\) multiplies precisely the terms that were linear in the signed symbols. It replaces \(\sigma\) by \(\tau\sigma\), preserving the limiting conditioning mass. This proves the formula.

## Recovering every labeled sign

Let \(s=\sum_{R\in S}d_R\). The positive offsets through \(s\) in the untwisted profile recover \(H_\sigma\) by the triangular reconstruction in the draft. For a chosen \(R\), prescribe a twist with \(\tau_R=-1\) and all other \(\tau_P=1\). The positive offsets for this twist recover \(H_{\tau\sigma}\). Then
\[
 \frac{H_{\tau\sigma}(z)}{H_\sigma(z)}=
 \frac{1+\sigma_R z^{d_R}}{1-\sigma_R z^{d_R}},\qquad
 \sigma_R=\tfrac12[z^{d_R}]\, H_{\tau\sigma}(z)/H_\sigma(z).
\]
Thus at most \(|S|\) extra twists separate all labeled assignments, including permutations of equal-degree places. For fixed \(S\), the finite number of coefficient limits and discrete signs gives eventual recovery by rounding.

Such twists exist with common degree \(e=2s+4\). Use the Chinese remainder theorem to prescribe a nonzero residue of the desired sign at every \(R\). There are \(q^{e-s}\) monic polynomials of degree \(e\) in this class. For an outside prime of degree \(d\) with \(2d+s\le e\), the fraction divisible by its square equals \(q^{-2d}\). Summing these fractions gives at most \(1/(q-1)\). A larger square with \(2d\le e\) excludes at most one polynomial per prime, hence at most \(\sum_{d\le e/2}q^d\) in total. The fraction from this second class is at most \(q^{1+s-e/2}/(q-1)=1/(q(q-1))\). Their sum is less than 1 for every odd \(q\).

## A limit on what untwisted moments can reveal

For the same \(S\), suppose \(H_\sigma=H_{\sigma'}\). Fix \(k\) and any function \(\Phi\) of \(T_1,\ldots,T_k\). At fixed \(q,k\) its attainable arguments form a finite set. Then the limiting conditional expectations of \(\Phi\), and of
\[
 \Phi(T_1,\ldots,T_k)\,q^{j/2}T_{2g+j},
\]
agree for the two patterns. Indeed, additionally condition on every place through degree \(k\) outside \(S\). Each such completion has the same limiting relative probability under both original patterns by (3). Its polynomial is the original \(H\) times the same new factors. The completed polynomial determines every low trace by the explicit formula, and it determines the limiting high mean by Theorem 3.1. Sum over the finitely many completions.

This includes every fixed low-trace moment and every mixed moment with one high trace. It leaves open whether the variance of an untwisted high trace or a secondary term of its mean distinguishes these patterns. The twist uses a different observable on the same original models. No conclusion about an individual curve follows.
