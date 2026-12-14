# An effective threshold over the three-element field

This note supplements *Recovering point counts from high Frobenius traces*. The notation follows the draft. All families give equal weight to monic squarefree polynomial models.

**Claim.** For \(q=3\) and every \(g\ge4\), each point count \(1\le K\le7\) occurs. Take \(d=3\) if \(|Y_{g,3}|>1\), and \(d=2\) otherwise. Then \(d\equiv K\bmod 2\) and
\[
 \left|4-\frac{3Y_{g,d-1}}{2Y_{g,d}}-K\right|<0.459.
\]
Both ordinary rounding and rounding to the nearest integer of the indicated parity recover every label. The original enumeration at genus three gives failures with both rules, so four is the smallest eventual threshold for these rules.

The proof uses an exact finite interval calculation for \(4\le g\le32\) and a coarse explicit bound for \(g\ge33\). The interval calculation below needs no previously measured group averages. It does use the small polynomial arithmetic utilities in the accompanying `verify.py`.

## 1. An exact reduction of the large-prime term

Fix \(m=2g+1,\ n=2g+j,\ j=1,2,3\), and \(\delta=K-4\). Let \(S=\{x,x-1,x-2\}\). Identify a subset of \(S\) with the product of its elements, write \(|W|=\deg W\), and use \(\triangle\) for symmetric difference. For a sign vector \(p\) let \(Z\) be its zero set and \(z=|Z|\). Write \(p_A=\prod_{R\in A}p_R\). For a monic polynomial \(J\) put \(\rho_R(J)=(J/R)\). Over this field a symbol is just the evaluation written as \(0,1,-1\).

For prime \(P\) of degree \(n\), first evaluate the unnormalized sum of \((f/P)\) over a single pattern. Factor \(f=Z f_0\). The polynomial \(f_0\) is squarefree and coprime to all of \(S\). At each nonzero place use the indicator \((1+p_R(f/R))/2\) after imposing coprimality. With \(A\subseteq S\setminus Z,\ a=|A|,\ T\subseteq S\setminus A,\ t=|T|\), the contribution for these subsets is
\[
 2^{z-3}p_A(-1)^t\chi_{PA}(ZT)
 [u^{m-z-t}]\frac{1-3u^2}{(1-u^2)^3}L_{PA}(u).
 \tag{A}
\]
Indeed the local factors omitted at \(R\notin A\) supply \(1-\chi_{PA}(R)u\) in the numerator and every member of \(S\) supplies \(1-u^2\) in the denominator. The remaining factor \((1-u^{2n})^{-1}\) cannot affect the coefficient.

Set \(\nu=\mathbf1_{2\mid n+a}\) and \(2h=n+a-1-\nu\). Write
\[
 G_k=[u^k]\frac{(1-3u^2)(1-u)^\nu}{(1-u^2)^3},
 \qquad r=m-z-t,
\]
with negative subscripts giving zero. Functional symmetry of \(L^*_{PA}(u)=L_{PA}(u)/(1-u)^\nu\) reduces (A) to the first \(h+1\) coefficients. Specifically the multiplier of coefficient \(k\le h\) of \(L^*\) is
\[
 D_k=G_{r-k}+\mathbf1_{k<h}3^{h-k}G_{r-2h+k}.
\]
Converting back to sums of \(\chi_{PA}(b)\) over monic polynomials of degree \(l\) gives \(C_l=D_l\) for \(\nu=0\), and \(C_l=\sum_{k=l}^{h}D_k\) for \(\nu=1\).

Now group each term by the monic squarefree kernel \(J\) of \(ZT b\). If \(e=\deg J\), and \(W\) is the zero set of \(\rho(J)\), the polynomial \(b\) must be
\[
 b=(J\triangle Z\triangle T) w^2,\qquad
 l_0=\deg(J\triangle Z\triangle T)=e-|W|+|W\triangle Z\triangle T|.
\]
Here symmetric difference acts on the full sets of prime factors. Since \(h<n\), \(P\) cannot divide \(w\). The symbol at \(A\) is zero unless \((w,A)=1\), after which the two characters in (A) and the sum combine to \(\rho_A(J)(J/P)\). The number of monic \(w\) of degree \(v\) coprime to \(A\) is
\[
 Q_a(v)=\sum_{i=0}^{\min(a,v)}(-1)^i\binom ai3^{v-i}.
\]
Thus the coefficient \(c_{e,\rho}\) of \((J/P)\), for the **whole group** with label \(K\), is
\[
 \sum_{\substack{p:\ \sum p_R=\delta\\ A\subseteq S\setminus Z,\ T\subseteq S\setminus A}}
 2^{z-3}p_A(-1)^t\rho_A
 \sum_{l_0+2v\le h} C_{l_0+2v} Q_a(v).
 \tag{B}
\]
All \(C_l\) in this expression use the current \(A,Z,T\). Because \(h\le g+2\) and \(z+t\le6\), it suffices to take \(e\le g+8\). The program stores \(8c_{e,\rho}\) as integers.

## 2. Certifying real intervals by integer arithmetic

Let \(N_{e,\rho}\) be the number of monic squarefree \(J\) of degree \(e\) with pattern \(\rho\). The code computes these by squarefree inclusion-exclusion. For \(J=bw^2,\ \deg w=i\), the aggregate Möbius weight for precisely a given set of \(z\) rational roots of \(w\) is
\[
 [u^i](-u)^z(1-3u)/(1-u)^3.
\]
The evaluations of a monic \(b\) of degree at least three are uniform on all 27 triples by interpolation. Smaller degrees can simply be enumerated. In particular \(N=\sum_{\sum\rho_R=\delta}N_{m,\rho}\) is exact.

For \(J=1\), set \(U_n(1)=n\pi_3(n)\) using the prime polynomial identity. For \(e>0\), put \(\alpha=\mathbf1_{2\mid e},\ \eta=\mathbf1_{2\mid n}\), and let \(B_n(J)\) be the unnormalized projective Frobenius power sum of \(y^2=J(x)\). Write \(E_n=\sum_{k\mid n,\ k\ge3\ \mathrm{odd}}3^{n/k}\). The explicit formula gives
\[
 U_n(J)=n\sum_{\deg P=n}(J/P)
       =-B_n(J)-\alpha-\eta 3^{n/2}+\epsilon_J,
 \qquad |\epsilon_J|\le \eta e+E_n .\tag{C}
\]
The term \(\alpha\) comes from the extra point at infinity for monic even degree. The omitted even powers at primes dividing \(J\) cost at most \(e\), and the sum of all proper odd powers costs at most \(E_n\).

For \(e\le11,\ n\le23\), compute \(\sum_J B_n(J)\) at each fixed \(e,\rho\) exactly, by enumerating these small squarefree kernels. For degrees one and two it vanishes identically. In genus \(h'=(e-1-\alpha)/2\le5\) the first \(h'\) power sums follow from primes of degrees at most \(h'\) with the extra infinity term subtracted. Newton identities, symmetry and the power-sum recurrence give all higher sums. In the remaining cases center the unknown contribution of \(B_n(J)\) at zero with radius \((e-1-\alpha)\lceil 3^{n/2}\rceil\) per kernel by Weil's bound. The code uses the slightly larger integer \(1+\lfloor 3^{n/2}\rfloor\).

The center and radius for \(Y_{g,j}(K)\) now come from
\[
  -\frac{\sum_{e,\rho} c_{e,\rho}\sum_{J\ {\rm of\ type}\ (e,\rho)} U_n(J)}
              {3^g N}
  -\eta\,3^{j/2}
  +[-1,1]\frac{E_n+\eta m}{3^g} .
 \tag{D}
\]
The last interval accounts for the original proper powers for \(f\). This is why the same proper-power bound appears twice. The correction in (C) is taken once per kernel and the correction in (D) once per original polynomial.

At every \((g,K)\) the entire last interval for \(j=3\) lies on the correct side of the absolute threshold. The selected denominator interval omits zero. The extrema of the ratio on the rectangle of its two input intervals occur at corners. Exact rational checks at these corners give the following rounded-up upper bounds.

| Genus | Largest certified error in the unrounded estimate |
|---|---:|
| 4 | 0.353 |
| 5 | 0.346 |
| 6 | 0.459 |
| 7 | 0.065 |
| 8 | 0.073 |
| 9 | 0.188 |
| 10 | 0.282 |
| 11 | 0.217 |
| 12 | 0.141 |
| 13 to 32 | 0.043 |

The small-kernel enumeration uses signed 64-bit NumPy arrays. The bound \(|B_t|\le10\cdot3^{t/2}\) and the coefficient bounds \(|c_i|\le\binom{10}i3^{i/2}\) keep the sum of absolute products in each Newton step below \(10\cdot 2^{10}3^{23/2}\). A group contains at most \(3^{11}\) kernels, so all group sums fit as well. The remaining computations use arbitrary-precision Python integers and fractions. As an independent comparison, all 84 means from the existing direct polynomial enumeration for genera four to seven fall in the corresponding intervals.

## 3. Explicit analytic tail for every genus at least 33

The following loose constants suffice. Let \(P_g=\binom{g+2}2\),
\[
 D_g=64P_g\left((2g+5)(18g+77)+100\right),\qquad
 b_g=\frac{96\cdot64\cdot416\binom{m+2}2}{3^m}.
\]
I obtain the bound
\[
 |Y_{g,j}(K)-M_j(K)|\le
 55296 D_g\,3^{-g}
 +13g(3\cdot3^{-g}+2b_g)
 +m3^{-g}+\tfrac32\,3^{-(g-3)/3}. \tag{E}
\]
At genus 33 the right side is less than \(0.01811\). Each term decreases thereafter, as seen by comparing adjacent terms or by expanding the polynomials into positive powers of \(g\) of degrees at most four. Thus \(0.02\) is a convenient upper bound.

Here are the details establishing (E). Use the basis \(W=\chi_A\,\mathbf1_{(\cdot,B)=1}\) from Steps 1–6 of the draft. Across all sign patterns the total absolute weight of the expansions is at most \((2+1+1)^3=64\), since a zero uses \(1-X^2\) and the two signs each use \((X^2\pm X)/2\). One nonempty pattern has limiting probability at least \(1/64\), so every group has limiting probability \(p\ge1/64\). Write \(N_0=(2/3)3^m p\). In the counting series for \(A\ne1\), the coefficient sum in absolute value of \(L_A\) is at most \(1+3+9=13\). The numerator factors cost at most \(4\cdot8\), and the denominator coefficient at degree at most \(m\) costs at most \(\binom{m+2}2\). For \(A=1\), factor out \((1-3u)^{-1}\). The remaining series is \((1-3u^2)(1+u)^{-|B|}\). Its discarded pole tail costs at most
\[
 4\binom{m+2}2\sum_{l\ge1}\binom{l+2}2 3^{-l}
 <10\binom{m+2}2.
\]
These bounds give the relative counting error \(|N/N_0-1|\le b_g\).

Next let \(A_n\) be the degree-\(n\) prime average of the sum of symbols on the group, and \(A_n^*\) its replacement from (5) of the draft, before prime-count and group-size normalization. For each basis term the error \(|A_n-A_n^*|\) before combining basis weights is at most \(D_g\). Indeed the degree of \(Tb\) in that proof is at most \(2g+7\). For a nonsquare \(Tb\), remove its square part, which has degree too small to meet any degree-\(n\) prime. Apply the explicit formula to the nonconstant squarefree kernel. The prime-power sum including infinity correction costs at most \((2g+7)3^{n/2}\) and removing the proper powers costs at most \((3/2)3^{n/2}\). Since \(n\pi_3(n)\ge3^n-(3/2)3^{n/2}\ge3^n/2\), the average costs at most \((4g+17)3^{-n/2}\). There are at most \((3/2)3^k\) monic inputs for coefficient \(k\), counting even the cumulative case. After reversal, \(3^{h-k}\) leaves an error at most \(18g+77\) because \(h-n/2\le1\).

There are at most \(2g+5\) reversed coefficients, each using a denominator coefficient at most \(P_g\). The model beyond \(k=2h\), at \(k=2h+l\), costs at most \((3/2)3^{-l/2}\) after reversal by square counting. Its convolution costs at most
\[
 \tfrac32 P_g\sum_{l\ge1}3^{-l/2}\binom{l+2}2<100P_g .
\]
The remaining numerator factors \((1-3u^2)(1-u)^\nu\) and the subsets of \(B\) together cost at most \(8\cdot8=64\). This proves the asserted per-basis \(D_g\), so the group error before normalization is at most \(64D_g\).

Finally the actual scaled prime contribution is
\(V=-3^{-g}n\pi_3(n)A_n/N\). The corresponding main term is
\(V^*=-3^{-g}3^n A_n^*/N_0=M_j+\eta3^{j/2}\) by the draft's algebra. Replacing \(A_n^*\) by \(A_n\) costs at most \(3^{n-g}64D_g/N_0\le55296 D_g 3^{-g}\). Replacing the normalizers then costs at most
\[
 |V|\,\left|1-\frac{3^n N}{n\pi_3(n)N_0}\right|
 \le13g(3\cdot3^{-g}+2b_g).
\]
Here \(|V|\le13g\) follows from \(|T_n|\le2g\) and the elementary proper-power bounds. The last two terms in (E) account for the proper powers using \(E_n\le (3/2)3^{n/3}\).

For odd \(K\) the smallest nonzero \(|M_3|\) is \(32/13\). For even \(K\) the smallest \(|M_2|\) is \(96/29\), and \(M_3=0\). Thus the threshold decisions are correct. The identity in the draft and the bound on the scaled means give an unrounded error at most
\[
 \frac{(3/2+|\delta|)\,0.02}{32/13-0.02}<0.037 .
\]
Together with the rational intervals above this proves the claim.

## 4. Reproducible finite certificate

Run `certify.py` beside `verify.py` with NumPy and assertions enabled. The independent interval and tail checks are in `check_bounds.py`.
