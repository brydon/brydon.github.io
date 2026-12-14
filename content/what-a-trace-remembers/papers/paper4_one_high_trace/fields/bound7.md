# One offset over the seven-element field

For every \(g\ge12\), the nearest entry of the limiting dictionary at offset five recovers \(\delta=K-8\) for all fifteen point-count groups of monic squarefree odd-degree models. This is a sufficient threshold. The interval tests at genus eleven remain inconclusive.

## Conductor reduction

Use (A)–(D) from the three-element-field proof, with the compression of the five-element-field note (background/bound5.md), \(q=7,\ m=2g+1,\ n=2g+5\). For an input family of degree \(m\), fix its number \(z\) of zeros and \(p_0\) of positive signs. The integer coefficients \(c_{e,r,p}\) include the factor \(2^7\). The sign weight for a set of size \(a\) is now \(2^z[x^{p_0}](x-1)^a(1+x)^{7-z-a}\). Sum over \(2p_0+z-7=\delta\). A kernel \(J\) has degree \(e\), \(r\) rational zeros and \(p\) positive signs. The bound \(h\le g+5\) and \(z+t\le14\) gives \(e\le g+19\). The count routine uses three choices per nonzero sign and caches the evaluation profiles in degrees zero through six.

Put \(U_n(J)=n\sum_{\deg P=n}(J/P)\) over prime polynomials. For \(|\delta|=6\) at \(g=12\), add \(378\,\operatorname{sgn}(\delta)\) times the following exact zero to the integer-scaled sum. Apply the same conductor calculation at the same \(n=29\) to degree-17 inputs with \(z=1,p_0=6\). Subtract \(2^7\) times their untransformed sum of \(U_n\). Thus the auxiliary coefficient vector is its transformed vector minus \(128\) at \((e,r,p)=(17,1,6)\). The identity is valid since \(17<2n\) and \(h<n\), as required in the coefficient extraction. The multiplier was chosen to reduce the resulting sum of absolute values. Any multiplier preserves equality. The script also tests \(112\,\operatorname{sgn}(\delta)\) at \(g=11\).

## Cancelling before using Weil

For odd \(n\), formula (C) reads \(U_n(J)=-B_n(J)-\mathbf1_{2\mid e}+\epsilon_J\) for \(e>0\), with \(|\epsilon_J|\le E_n\). Keep the constant and error as usual. Combine the \(B_n\) terms before taking absolute values.

For even \(D\ge4\), consider all squarefree homogeneous binary forms of degree \(D\) with \(R\) zero, \(P\) positive and \(M=8-R-P\) negative values on the projective line. Signs are well-defined because \(D\) is even. Let \(\mathcal B\) be the sum of their projective Frobenius power sums. Linear coordinate changes preserve the individual sums, so the portions having zero or positive value at infinity contribute \(R\mathcal B/8\) and \(P\mathcal B/8\), respectively.

* For a zero at infinity, the dehomogenized degree is \(D-1\). Scaling the affine coordinate by a nonsquare swaps the two square classes of leading coefficients because \(D-1\) is odd. Multiplying the form by a nonzero square acts transitively within each class. Both operations preserve the power sums and the sign counts. Thus the sum over monic degree \(D-1\) forms of type \((R-1,P)\) is \(R\mathcal B/48\).
* For positive value at infinity, the three square leading coefficients occur equally by square scaling. The monic degree \(D\) sum of type \((R,P-1)\) is \(2P\mathcal B/48\).

Nonsquare twisting swaps \(P,M\) and negates \(\mathcal B\), since \(n\) is odd. Hence \(P=M\) contributes zero. For each \(P>M\) define
\[
x=R(c_{D-1,R-1,P}-c_{D-1,R-1,M})
 +2P c_{D,R,P-1}-2M c_{D,R,M-1},
\]
omitting terms with zero prefactor. The combined sum equals \(x\mathcal B/48\), whose magnitude is at most
\[
 \frac{|x|}{2P}\,N_{D,R,P-1}(D-2)\bigl(1+\lfloor7^{n/2}\rfloor\bigr)
\]
by the even-degree presentation above and Weil. Here \(N_{D,r,p}\) counts monic squarefree kernels. Degrees one and two have identically zero projective power sums.

## Interval and tail checks

For a certified interval \([x-r,x+r]\) and true-label dictionary entry \(y\), compare against every other entry \(v\) using
\[
 |v-y|/2-\operatorname{sgn}(v-y)(x-y)-r>0.
\]
Run certificate7.py with ordinary Python and assertions enabled. All 195 tests for genera 12 through 24 have minimum signed margin greater than \(0.033\). The tightest comparison occurs at genus 12 for \(\delta=\pm3\) against zero. The largest absolute deviation bound at genus 12 is \(0.839839\) rounded upward, so using one global half-gap would lose this genus.

For \(g\ge25=\lceil7q/2\rceil\) use the general single-offset tail bound. The script includes its specialization from bounds.py. At 25 it bounds the deviation by \(0.344670\) rounded upward, less than half the minimum separation \(27262976/24545423\). The tail argument in the general theorem applies thereafter. All certificate comparisons use exact integers or fractions. Floating-point numbers appear only in printed summaries.
