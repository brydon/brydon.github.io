# What prime-fibre trace data can recover

The period \(\log p\) and the return on a finite set of sheets are common ingredients of the local suspension picture. A natural question is how much of the finite fibre can be recovered from its traces, even if every deck transformation is available. Ramification gives an explicit separation between knowing a complex representation and knowing the points with their stabilizers.

**Result.** Two explicit \(S_6\) splitting fields at \(p=5\) have isomorphic complex permutation representations of the deck group together with the return map on the geometric fibre. Their deck-labelled geometric fibres with return are nonisomorphic. All powers, all deck twists and all intermediate quotient traces coincide. If one may instead restrict to the points fixed by a subgroup before twisting, a single return time recovers the full finite transitive fibre with return, for every finite group. For tame inertia, cyclic subgroups suffice.

## Finite model and reconstruction

Fix a finite group \(G\) with its elements labelled. A transitive finite \(G\)-set with a commuting bijection \(R\) has the form
\[
S=G/I,\qquad R(xI)=xFI,\qquad F\in N_G(I).
\]
Indeed, take \(I\) to be the stabilizer of a chosen point and write its image under \(R\) as \(FI\). Equivariance implies that the image has the same stabilizer. Changing the base point conjugates the pair \((I,FI)\) simultaneously. Conversely such conjugacy is precisely equivariant isomorphism respecting \(R\).

For a Galois number field, take the geometric points of the fibre of its ring of integers over \(p\). A point is a residue map to \(\overline{\mathbf F}_p\). The group acts transitively because it permutes the primes transitively and the decomposition group surjects onto the residue Galois group. The stabilizer of a residue map is inertia. Postcomposition with arithmetic Frobenius on the residue field commutes with deck transformations. With the left deck action by precomposition with the inverse, \(F\) in the displayed right-action convention is the inverse of a usual arithmetic Frobenius lift. In the example all these cosets have order two. Only the geometric points are used, without scheme-theoretic thickness.

For \(g\in G\) and integer \(m\), set \(N_m(g)=\#\operatorname{Fix}(gR^m;S)\). With \(L=\log p\), the suspension identifies \((x,t+L)\) with \((Rx,t)\). Use pullback under forward translation. The integrated translation trace twisted by the pullback under \(g\) is
\[
 L\sum_{m\in\mathbf Z} b(mL)N_m(g)
\]
for smooth compactly supported \(b\). This follows by integrating the diagonal of the translation kernel on one period. The diagonal contribution for \(m\) comes from exactly the sheets with \(gR^m x=x\). In group terms
\[
N_m(g)=\frac1{|I|}\#\{x\in G:x^{-1}gx\in I F^{-m}\}
=\frac{|C_G(g)|}{|I|}\,\big|g^G\cap I F^{-m}\big|.
\]
In the unramified case \(I=1\), \(N_1\) already identifies the conjugacy class of \(F\). For general \(I\), all \(N_m(g)\) determine the complex permutation representation of \(G\times C_n\) where \(n\) is a common multiple of the return orders, by character theory. For an intermediate quotient \(H\backslash S\) and \(g\in N_G(H)\), the twisted return trace is \(|H|^{-1}\sum_{h\in H} N_m(hg)\), by projecting onto \(H\)-invariant functions. Thus these quotient traces add no information.

Now use the fixed subset \(S^H\) instead of the quotient. For \(g\in N_G(H)\) define
\[
M(H,g)=\#\operatorname{Fix}(gR; S^H).
\]
Choose any \(H\) of largest order with \(M(H,g)>0\) for some \(g\). A witness \(xI\) satisfies \(H\le xIx^{-1}\) and \(x^{-1}gxF\in I\). Equality in the order bound \(|H|\le|I|\) is attainable at \((H,g)=(I,F^{-1})\). Thus for a maximal-order witness
\[
(H,g^{-1}H)=(xIx^{-1},xFIx^{-1}).
\]
This recovers the fibre with return up to isomorphism, even using just the zero versus nonzero pattern. If \(I\) is cyclic the same proof works restricting \(H\) to cyclic groups. In particular this applies in the tame case. These joint fixed-point counts involve extra input. Invariant functions on the full fibre are functions on the orbit set, whereas the joint count uses the actual pointwise fixed subset.

## A collision at a tame prime

In \(G=S_6\), let
\[
a=(12)(34),\qquad I=\langle a\rangle,\qquad
F_A=(13)(24),\qquad F_B=(12)(56).
\]
The two elements commute with \(a\). Every nonidentity element of either \(\langle I,F_\nu\rangle\) is a double transposition. For odd \(m\), the coset \(IF_\nu^{-m}\) consists of two such elements. For even \(m\) it equals \(I\). The formula for \(N_m(g)\) gives identical traces for the two fibres. On odd powers they are 16 on each of the 45 double transpositions and zero elsewhere. On even powers they are 360 at the identity, 8 on those 45 elements and zero elsewhere.

The first decomposition subgroup has two common fixed letters in the natural six-letter action. The second has none. They cannot be conjugate. In fact
\[
M_A(I,F_A)=8,\qquad M_B(I,F_A)=0 .
\]
For the first count the 16 elements of \(N_G(I)\) preserve the four-letter support of \(a\) and permute the two other double transpositions on that support. All 16 work and each coset counts twice. The second count would force the forbidden conjugacy. The group-theoretic source of this example is the familiar Klein four Brauer relation, comparing the regular orbit plus two fixed points with the three two-point orbits. See [Bartel and Dokchitser on Brauer relations](https://ems.press/content/serial-article-files/32073?nt=1#page=2) for the general framework. No priority claim is intended.

## Explicit number fields

Take the splitting fields over \(\mathbf Q\) of
\[
\begin{aligned}
P_A(x)&=x^6+37499x^5-61754x^4-34496x^3+56749x^2+26376x+17875,\\
P_B(x)&=x^6+36498x^5+51359x^4-14476x^3+693x^2-14665x-62205.
\end{aligned}
\]
Modulo \(7,11,13\), respectively, both reduce to
\[
x^6-3,\qquad x(x^5-2),\qquad (x^2-2)x(x-1)(x-2)(x-3).
\]
These have squarefree factorization types \(6\), \(1+5\), \(2+1+1+1+1\). For the first two, a root of the indicated binomial has order 36 and 50 respectively, since \(3\bmod7\) has order 6 and \(2\bmod11\) has order 10. The orders of \(7\bmod36\) and \(11\bmod50\) are 6 and 5. Also \(2\) is nonsquare modulo 13. Hence both polynomials are irreducible over \(\mathbf Q\), and [Dedekind's factorization theorem](https://kconrad.math.uconn.edu/blurbs/gradnumthy/galois-Q-factor-mod-p.pdf#page=1) gives a five-cycle and a transposition in each transitive group. A five-cycle makes the stabilizer of its fixed letter transitive on the other five, so the group is doubly transitive. Conjugating the transposition now gives all transpositions and hence \(S_6\).

Modulo \(125\), the two polynomials reduce respectively to
\[
Q_A=((x^2-2)^2-5)x(x-1),\qquad
Q_B=(x^2-10)((x-1)^2-5)(x^2-2).
\]
Work in \(K=\mathbf Q_5(\sqrt2,\sqrt5)\). This is a biquadratic extension, with unramified quadratic part \(\mathbf Q_5(\sqrt2)\) and tame inertia generated by changing the sign of \(\sqrt5\). A Frobenius lift changes the sign of \(\sqrt2\) and fixes \(\sqrt5\).

For \(Q_A\), the four roots besides 0 and 1 lift the two residues \(\pm\sqrt2\) with \(x^2=2\pm\sqrt5\), by simple-root lifting in \(K\). Inertia exchanges the roots within each residue pair, and Frobenius exchanges the pairs preserving the choice of sign of \(\sqrt5\). This is \((a,F_A)\) after labelling. For \(Q_B\), the pairs are \(\pm\sqrt{10},\,1\pm\sqrt5,\,\pm\sqrt2\). Inertia exchanges the first two pairs internally and Frobenius the first and third internally, giving \((a,F_B)\).

Normalize \(v(5)=1\). In either model, two roots in the same ramified residue pair differ by valuation \(1/2\), and distinct residue classes by valuation zero. Hence \(v(Q_\nu'(\alpha))\le1/2\) at every model root \(\alpha\). The congruence modulo 125 gives \(v(P_\nu(\alpha))\ge3\) and the same derivative valuation. [Strong Hensel lifting over a complete discrete valuation ring](https://www.mit.edu/~anser/files/18_785.pdf#page=50) gives a unique nearby root with difference of valuation at least \(5/2\). These disjoint lifts are Galois equivariant by uniqueness. The permutations above act faithfully on the lifts, so the local splitting field is exactly \(K\) in each case. The two global fields therefore realize the claimed local labelled examples. Their completions are isomorphic as unlabelled local fields.

The two global splitting fields are distinct even without labels. Modulo 17 the first polynomial is irreducible, while the second factors as
\[
 (x-11)(x-15)(x^4+8x^3+11x^2+11x+14)
\]
with irreducible quartic. Equivalently, the least positive powers of the 17th-power map acting trivially on the roots are 6 and 4. This is verified by polynomial reduction in the companion script. Both reductions are squarefree, so Frobenius has different orders in the two splitting fields.

The companion script covers_check.py verifies the CRT coefficients and enumerates the twisted and joint fixed-point counts by exact integer arithmetic.

## Relation to the geometries

[Deninger's periodic prime families](https://arxiv.org/pdf/2301.11643#page=11) and [Scholze's discussion of the Frobenius suspension](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf#page=85) motivate the finite return question. The theorem gives a specific extra observable to ask for in comparing finite realizations, namely the trace of a twisted return on pointwise inertia-fixed sheets. Traces on the linearized fibre alone can lose the relative position of inertia and Frobenius, even at a tame prime. The argument concerns finite intrinsic suspensions. It does not assert a global comparison of the geometric objects, an extension of an unramified monodromy theorem to ramified covers, or a construction of absolute shtukas.
