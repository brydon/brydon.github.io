# Three explicit elliptic curves over the prime field of size 1237

Use \(E(a,b): y^2=x^3+ax+b\) and write \(F\) for the 1237-power Frobenius. The last two columns say whether \(F=[-2]\) on all geometric points of \(E[n]\).

| Curve | \(a\) | \(b\) | \(j\)-invariant | Points | Trace | \(n=3\) | \(n=9\) |
|---|---:|---:|---:|---:|---:|:---:|:---:|
| \(E_1\) | 2 | 0 | 491 | 1170 | 68 | Yes | Yes |
| \(E_3\) | 908 | 193 | 302 | 1170 | 68 | Yes | No |
| \(E_*\) | 314 | 1034 | 1099 | 1251 | −13 | Yes | Yes |

Run **python curves.py** with Python 3.8 or later, using only the standard library. The optional **--search** flag repeats the search before checking the table. Keep assertions enabled. The computation uses no curve database or approximation.

## Certificates from the addition law

Write \(p=1237,\ f=x^3+ax+b,\ h=3x^2+a\). Direct summation of the Legendre symbol gives the trace \(-\sum_{x\in\mathbb F_p}(f(x)/p)\). Each \(4a^3+27b^2\) is nonzero modulo \(p\).

The nontrivial 3-torsion has \(x\)-coordinates cut out by
\[
 d_3=12xf-h^2=3x^4+6ax^2+12bx-a^2 .
\]
Indeed \(x(2P)=x(P)\) means \(2P=-P\) for \(P\ne O\). For \(P\) outside the 2- and 3-torsion, the chord and tangent formulas give
\[
 x(3P)=v/w,\qquad w=d_3^2,\qquad v=xw-8fh d_3+64f^3 .
\]
For instance \(x(2P)-x=-d_3/(4f)\), and the slope through \(P,2P\) is \(-h/(2y)+8yf/d_3\). Therefore the nontrivial 9-torsion has \(x\)-coordinates cut out by
\[
 d_9=d_3(3v^4+6av^2w^2+12bvw^3-a^2w^4).
\]
The first factor accounts for \(3P=O\). The second accounts for \(3P\) of exact order 3. The polynomial has degree 40, matching the 40 distinct \(x\)-coordinates of the 80 nonidentity 9-torsion points in characteristic coprime to 9. The script checks this construction against the division-polynomial recursion.

For \(n=3,9\) test both identities modulo \(d_n\),
\[
 4f(x^p+2x)=h^2,\qquad
 2f(f^{(p-1)/2}-1)+h(x-x^p)=0 .
\]
These are \(x^p=x(-2P)\) and \(y^p/y=y(-2P)/y\), respectively. Division by \(y\) is legitimate on these torsion points. Checking the second identity rules out the opposite sign. The script uses modular exponentiation to verify the table exactly.

## From the certificates to the orders

Any scalar modulo \(3^a\) must be \(t/2\) modulo \(3^a\) by the trace \(t\). For both traces this is \(-2\) modulo 9. Moreover, if \(F=cI+3^aM\), then \(3^{2a}\) divides \(t^2-4p\) by expansion. The discriminants here are \(-324=-4\cdot9^2\) and \(-4779=-59\cdot9^2\). Thus the maximal scalar depths at 3 are exactly \(2,1,2\), in table order.

All three curves are ordinary. The two Frobenius orders have index 9 in their respective maximal orders, since \(-4\) and \(-59\) are fundamental discriminants. If \(\mathcal O=\operatorname{End}_{\mathbb F_p}(E)\), the largest scalar depth equals \(v_3([\mathcal O:\mathbb Z[F]])\). Indeed, \(F-[c]\) vanishes on \(E[3^a]\) exactly when it factors through multiplication by \(3^a\), which is equivalent to \(F-c\in3^a\mathcal O\). Expand \(F\) in an integral basis \(1,\theta\) of the quadratic order to see the index. Consequently the endomorphism orders have conductors \(1,3,1\), respectively. The first two orders lie in \(\mathbb Q(i)\) and the third in \(\mathbb Q(\sqrt{-59})\).
