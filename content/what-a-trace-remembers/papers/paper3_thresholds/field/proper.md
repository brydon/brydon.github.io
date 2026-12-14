# Proper powers and projective pooling at genus 11 over the five-element field

## One-line estimate

For a squarefree monic \(J\) of degree \(e>0\), let \(B_t(J)=5^t+1-\#C_J(\mathbb F_{5^t})\) and \(U_t(J)=t\sum_{\deg P=t}(J/P)\). Since the proper divisors of 27 are exactly the divisors of 9, all with odd quotients,
\[
 U_{27}(J)=-B_{27}(J)+B_9(J).
\]
The two infinity corrections cancel. Thus for original genus-eleven models the entire error when replacing \(5^{-11}B_{27}(f)\) by \(-5^{-11}U_{27}(f)\) is bounded by \(22\cdot5^{-13/2}<0.000630\). For the auxiliary kernels of genus \(h\) the right bound on \(|U_{27}(J)|\) is \(2h\,5^{27/2}(1+5^{-9})\).

## Sharper bound by a short character sum

If a tighter bound is needed, fix a sign pattern with \(z\) zeros. For a degree-nine prime \(P\) use the factored squarefree series in (A) from the three-element certificate over the new field, keeping the previously omitted factor \((1-u^{18})^{-1}\). The absolute coefficients of
\[
 (1-5u^2)/((1-u^2)^5(1-u^{18}))
\]
through degree 23 are at most 3650. This follows directly by the binomial theorem. For \(a=|A|\), \(h=4+\lfloor a/2\rfloor\) and \(\nu=a\bmod2\), bound the low coefficients of the completed polynomial by \((5/4)^\nu 5^k\) for \(k\le h\). The higher ones are at most \((5/4)^\nu5^h\) by functional symmetry. Restoring \((1-u)^\nu\) thus gives
\[
 \|L_{PA}\|_1\le L_a=(5/2)^\nu(h+5/4)5^h.
\]
Summing the coefficient bound over \(T\) and \(A\), the absolute group sum of \((f/P)\) for this single pattern is at most \(3650 D_z\), where
\[
 D_z=2^{z-5}\sum_{a=0}^{5-z}\binom{5-z}a2^{5-a}L_a.
\]
For \(\delta=K-6\), there are \(\binom5z\binom{5-z}{(5-z+\delta)/2}\) such patterns, taking invalid binomials as zero. Multiply by this count, sum over \(z\) and divide by \(25N_\delta\), where the group sizes for \(|\delta|=0,\ldots,5\) are
\[
 (1591756755848110,1787909387113160,1034802860683365,
 790474407466260,239537699224730,119768849619680).
\]
The factor 25 follows from \(9\pi_5(9)/5^{11}\le1/25\). The resulting bounds, in units of \(10^{-7}\), are below \(6.93,5.50,6.39,4.33,4.91,2.17\), respectively. Adding the proper degree-three and degree-one contributions by their trivial bound \(5^3/5^{11}\) gives a uniform total strictly below \(3.3\cdot10^{-6}\).

## Pooling under projective changes of variable

A monic squarefree \(J\) of degree \(e=2h+1\) or \(2h+2\), with \(r\) rational roots and \(p\) positive signs at finite rational places, has projective signature \((R,P,M)=(r+1,p,5-r-p)\) or \((r,p+1,5-r-p)\), respectively. Its average trace at fixed \(h,R,P,M\) is independent of the choice of odd or even degree whenever the corresponding families occur.

To see this, use uniform squarefree binary forms of degree \(2h+2\) with that projective signature. Invertible changes of variables preserve the projective sign counts and curve point counts. The group is transitive on rational points. Conditioning infinity to be ramified or split therefore preserves the average of any isomorphism invariant, since every model contributes exactly \(R\) or \(P\) choices. When infinity is split, the leading coefficient is a nonzero square and scaling the form by its inverse preserves the curve. When infinity is ramified, the leading affine coefficient at degree \(2h+1\) is nonzero by squarefreeness. The affine substitution \(x\mapsto ax\) multiplies that coefficient by \(a^{2h+1}\). Since \(2h+1\) is odd, it is coprime to 4, so this acts transitively on all four nonzero coefficients over \(\mathbb F_5\). Each normalization gives the uniform monic model. A nonsquare constant twist interchanges \(P,M\) and multiplies the power sum by \((-1)^n\). The same facts hold directly for \(U_n\) when \(n>1\), since projective transformations permute the finite degree-\(n\) places and the coordinate change contributes only an even power.
