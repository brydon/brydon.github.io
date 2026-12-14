# The untwisted base-field count separates the two families

For the two assignments \(A=(+1,-1,0)\), \(B=(0,0,+1)\) at \(x,x-1,x^2+1\) over \(\mathbb F_3\), the limiting mean profile is identical. At finite genus **even the distribution of the base-field point count differs for every \(g\ge2\)**. This discrepancy decays exponentially. The twist in the companion note has a nonzero limiting separation.

Write \(T_1=(4-\#C(\mathbb F_3))/\sqrt3\), \(X=\sqrt3\,T_1\) and \(n=g-1\). The only variable local sign in \(T_1\) is the one at \(x-2\), so \(X=-(f/(x-2))\) belongs to \(\{-1,0,1\}\). The exact counts of polynomial models are
\[
 B_n=\frac{81\cdot9^n-40n+15+64(-1)^n}{160},\qquad
 A_n=\frac{B_n+n^2-1}{2}.
\]
The mean under \(A\) is identically zero, whereas
\[
 \boxed{\quad \mathbb E_B T_1-\mathbb E_A T_1
 =\frac{n(n^2-4)/3-\mathbf1_{n\ {\rm odd}}}{\sqrt3\,B_n}
 \sim\frac{160\,n^3}{243\sqrt3\,9^n} .\quad}
\]
This is negative at genus two, zero at genus three, and strictly positive for all genera at least four. The second moments give
\[
 \boxed{\quad \mathbb E_B T_1^2-\mathbb E_A T_1^2
  =\frac{n^2-1}{B_n}\mathbb E_A T_1^2
  \sim\frac{40\,n^2}{81\,9^n} .\quad}
\]
The second difference is positive from genus three onward. Family \(A\) is empty at genus one.

## Proof by generating functions

Denote \(x,x-1,x-2,x^2+1\) by \(R_0,R_1,R_2,C\), respectively. In \(A\) factor \(f=C b\). In \(B\) factor \(f=R_0R_1 b\). In both cases \(b\) is monic squarefree of degree \(2n+1\), coprime to \(S=\{R_0,R_1,C\}\). We have \(X=(b/R_2)\), since both removed factors evaluate to \(-1\) at \(x=2\). The remaining restrictions are
\[
 A:\ (b/R_0)=(b/R_1)=1,\qquad B:\ (b/C)=-1 .
\]
Indeed \(C(0)=1,\ C(1)=-1\), and \(R_0R_1\) has norm \(-1\) in the quadratic residue field at \(C\).

For \(E\subseteq S'\) write \(\chi_E(b)=\prod_{R\in E}(b/R)\), and let \(L_E(u)=\sum_{b\ {\rm monic}}\chi_E(b)u^{\deg b}\). The empty character gives \(1/(1-3u)\); nonempty \(E\) requires only degrees less than \(\sum_{R\in E}\deg R\), by residue-class orthogonality. Euler products give
\[
 F(E,S';u)=
 \sum_{\substack{b\ {\rm monic\ squarefree}\\(b,\prod S')=1}}
 \chi_E(b)u^{\deg b}
 =\frac{(1-3u^2)L_E(u)
 \prod_{R\in S'\setminus E}(1-\chi_E(R)u^{\deg R})}
 {\prod_{R\in S'}(1-u^{2\deg R})}.
\]
For the count, first moment sum and second moment sum of \(X\), respectively, use the three columns
\[
 F(E,S;u),\quad F(E\cup\{R_2\},S\cup\{R_2\};u),\quad F(E,S\cup\{R_2\};u).
\]
For \(A\), average the four rows \(E=\varnothing,\{R_0\},\{R_1\},\{R_0,R_1\}\) with equal weights. For \(B\), take half the empty row minus half the \(E=\{C\}\) row. The small \(L\)-polynomials for these five rows are

| \(E\) | \(L_E\) | \(L_{E\cup\{R_2\}}\) |
|---|---|---|
| \(\varnothing\) | \(1/(1-3u)\) | \(1\) |
| \(R_0\) | \(1\) | \(1-u\) |
| \(R_1\) | \(1\) | \(1-u\) |
| \(R_0,R_1\) | \(1-u\) | \(1+3u^2\) |
| \(C\) | \(1-u\) | \(1-2u+3u^2\) |

Keep odd powers of \(u\), divide by \(u\), and put \(z=u^2\). With \(D=(1-9z)(1-z)^2(1-z^2)\), the resulting ordinary generating functions in \(n\) are

| Family | Count | Sum of \(X\) | Sum of \(X^2\) |
|---|---|---|---|
| \(A\) | \(2z(1-9z^2)/D\) | \(0\) | \(2z(1-3z)/D\) |
| \(B\) | \((1-z)(1-3z)^2/D\) | \(-2z(1-3z)/((1-z)^4(1+z))\) | \(4z(1-3z)/D\) |

Subtracting twice the \(A\)-count series from the \(B\)-count series gives \((1-3z)/(1-z)^3\), with coefficient \(1-n^2\). Partial fractions give \(B_n\) and the displayed first moment. The second moment sum in \(B\) is exactly double that in \(A\). Its \(A\)-series has positive coefficients for \(n\ge1\), since \((1-3z)/(1-9z)\) has positive coefficients. The leading pole at \(1/9\) gives \(\mathbb E_A X^2\to3/4\), proving the claimed asymptotics.

## How close are the two laws?

Write \(d_i=\mathbb E_B X^i-\mathbb E_A X^i\). On a three-point support the probability differences at \(-1,0,1\) are \((d_2-d_1)/2,-d_2,(d_2+d_1)/2\). Thus the total variation distance of the two base-field point-count distributions is
\[
 \frac{|d_2|+\max(|d_1|,|d_2|)}2
 \sim\frac{80\,n^3}{243\,9^n}.
\]
This explains why a genuine finite-genus distinction is difficult to detect by sampling at higher genus.

## Direct checks

The existing enumeration in `trace_data.csv` independently reproduces every entry of this table. The four-place pattern order there is \(R_0,R_1,R_2,C\).

| \(g\) | \(A_n\) | \(B_n\) | \(\sum_B X\) | \(\sum_A X^2\) |
|---:|---:|---:|---:|---:|
| 2 | 2 | 4 | −2 | 2 |
| 3 | 22 | 41 | 0 | 16 |
| 4 | 188 | 368 | 4 | 140 |
| 5 | 1,668 | 3,321 | 16 | 1,248 |
| 6 | 14,958 | 29,892 | 34 | 11,214 |
| 7 | 134,538 | 269,041 | 64 | 100,896 |
