# An effective bound over the five-element field

This supplements the interval proof in the three-element-field note. For every \(g\ge13\), each group with \(1\le K\le11\) occurs, the threshold \(324/311\) on \(|Y_{g,5}|\) chooses the correct parity, and
\[
 \left|6-\frac54\frac{Y_{g,d-1}}{Y_{g,d}}-K\right|<0.366,
 \quad d=\begin{cases}5&|Y_{g,5}|>324/311,\\4&\text{otherwise}.\end{cases}
\]
Thus both ordinary rounding and rounding by parity work from genus 13 onward. The bound is sufficient, with no claim that 13 is the earliest possible threshold.

## Finite certificate for genera 13 through 34

Use formulas (A)–(D) from the three-element-field proof with \(q=5,\ j\in\{3,4,5\},\ \delta=K-6\). The set \(S\) now comprises all five linear primes. In the kernel polynomial and in the group-size formula replace powers of three by powers of five. In particular (A) has the prefactor \(2^{z-5}\) and series factor \((1-5u^2)/(1-u^2)^5\). The code stores \(2^5 c\) as an integer. The bound \(h\le g+4\) gives \(e\le h+z+t\le g+14\). Every \(B_n(J)\) in (C) is bounded by Weil, and no enumeration of the individual kernels is needed.

The coefficient in (B) is unchanged under simultaneous permutation of the five rational inputs. Consequently it depends on \(e\), the number \(r\) of rational zeros of \(J\), and its number \(p\) of positive signs. This follows from (B) itself and does not require arbitrary permutations to act geometrically on the curves. The code evaluates the compressed sum as follows.

* For each \(a\) the weight of all choices of \(A\) is \([x^a](1-x)^{5-r-p}(1+x)^p\). The set \(A\) avoids the zero set \(W\) of \(J\).
* For a zero set \(Z\) of size \(z\) disjoint from \(A\), the signed weight of all original sign choices is \([x^{(5-z+\delta)/2}](x-1)^a(1+x)^{5-z-a}\), taken as zero at invalid powers. Multiply this by \(2^z\) in the integer-scaled sum.
* For \(k=|Z\cap W|\), the number of choices of \(Z\) is \(\binom r k\binom{5-r-a}{z-k}\). Set \(u=r+z-2k\). For \(\ell=|T\cap(W\triangle Z)|\), the number of \(T\)'s is \(\binom u\ell\binom{5-a-u}{t-\ell}\). Include the sign \((-1)^t\), and use \(l_0=e+u+t-2\ell-r\) as the input to the same sum over \(w^2\) as in (B).

For squarefree inclusion-exclusion, the weight of degree-\(i\) square factors with precisely a specified set of \(z\) distinct rational roots is
\([u^{i-z}](-1)^z(1-5u)/(1-u)^5\).
When \(d=e-2i\ge5-z\), any prescribed values at the remaining \(5-z\) points occur \(5^{d-5+z}\) times for a monic polynomial of degree \(d\). Each prescribed nonzero sign allows two values. The resulting number of choices, including the location of the \(z\) roots, is
\[
 \binom5z\binom{5-z}{r-z}\binom{5-r}p
 2^{5-r}5^{d-5+z}.
\]
For lower \(d\), simply enumerate the \(5^d\) possible polynomials and distribute the \(z\) rational roots over their zero, positive and negative sign classes. A multiplicity check at every degree gives the usual total number of squarefree monic polynomials.

Run `certificate5.py` with ordinary Python 3.10 or later, assertions enabled. All comparison tests use integers and rational fractions. The interval at offset five lies wholly on the correct side of the threshold, and the selected denominator omits zero. The program checks the four endpoint ratios for each group. The largest upper bounds for the reconstruction error, rounded up, are as follows.

| Genus | Error bound |
|---|---:|
| 13 | 0.365351 |
| 14 | 0.149404 |
| 15 | 0.033915 |
| 16 | 0.012684 |
| 17 | 0.005594 |
| 18 through 34 | 0.000988 |

## Analytic tail for all genera at least 35

Write \(m=2g+1,\ n=2g+j\). Define
\[
 C=5\cdot 6^5\cdot 4^4,\quad
 b_g=C\cdot781\cdot192\binom{m+4}{4}5^{-m},\qquad
 D_g=384\binom{g+4}{4}\big((2g+9)32(4g+21)+100\big).
\]
Then, uniformly over the three offsets and all eleven groups,
\[
 |Y_{g,j}(K)-M_j(K)|\le
 625 C D_g 5^{-g}
 +120g(3\cdot5^{-g}+2b_g)
 +m5^{-g}+\tfrac54 5^{-(g-5)/3}.
 \tag{E5}
\]
The right side is less than \(0.028\) at \(g=35\) and decreases thereafter by direct comparison of adjacent terms. The smallest absolute leading value is \(648/311\) among odd groups and \(9720/3461\) among even groups. This proves the threshold test and bounds the ratio error by
\((5+5/4)0.028/(648/311-0.028)<0.086\).

For the constants, follow the analytic tail proof for the three-element field. The basis weights over all patterns sum in absolute value to at most \(4^5\), and the limiting probability of any group is at least \(6^{-5}\). Thus the counting normalization for a group costs at most \((5/4)6^5 5^{-m}\), yielding \(C\) after summing basis weights. For a nontrivial character the numerator has coefficient sum in absolute value at most \((1+5+25+125+625)\cdot 6\cdot2^5=781\cdot192\). For a trivial character the discarded pole tail instead costs at most
\(6\binom{m+4}{4}\sum_{l\ge1}5^{-l}\binom{l+4}{4}\).
These give the relative counting error \(b_g\).

For each basis term in the proof of the limiting trace formula, after reversing the completed polynomial one has at most \(2g+9\) coefficients. The nonsquare input to the prime sum has degree at most \(n+a-1+t\le 2g+9\), because \(a+t\le 5\). The explicit formula and \(n\pi_5(n)\ge 5^n/2\) give cost \((4g+21)5^{-n/2}\) per nonsquare after averaging. There are at most \((5/4)5^k\) inputs at index \(k\), and the reversal costs \(5^{h-k}\) with \(h-n/2\le2\). This yields at most \(32(4g+21)\) per coefficient. The denominator costs at most \(\binom{g+4}4\). The model for \(k>2h\) costs a further multiplier bounded by \(\tfrac54\sum_{l\ge1}5^{-l/2}\binom{l+4}4<100\). The remaining numerator factors cost \(6\cdot2\cdot2^5=384\). This proves the bound \(D_g\) per basis term.

After scaling by the trace normalization the total replacement error is at most \(5^{j-1}C D_g 5^{-g}\). The actual scaled prime contribution has magnitude at most \(120g\) by Weil and the proper-power bounds. Replacing the normalizers costs this bound times \(3\cdot5^{-g}+2b_g\). The final two terms of (E5) account for proper powers as in (D).
