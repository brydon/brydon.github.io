# Recovering an ordinary endomorphism order from point groups and Frobenius tensors

Fix an ordinary elliptic isogeny class over \(k=\mathbb F_q\) of characteristic \(p\). The unknown is the order \(\operatorname{End}_k(E)\) inside its quadratic field. A point observation is the abstract group \(E(\mathbb F_{q^n})\). A reference observation pairs \(E\) with a known ordinary elliptic curve and records local Smith data, or the equivalent real numbers below. Only the data specified in each statement are used.

* At most two extension degrees retain all information in the infinite sequence of point groups. Two are sometimes necessary. The number of orders still consistent with those groups is an explicit product, which can be arbitrarily large.
* A self-pairing or one maximal-order reference from the same class determines the order. If the reference must have different trace and the pairing is taken over \(k\), there is an exact feasibility test. When feasible, at most three references suffice. Three can be necessary.
* A single reference chosen over an extension of degree at most three always suffices in conjunction with the point groups. It can be chosen geometrically nonisogenous to \(E\). The degree bound is sharp.
* A different experiment starts with a fixed reference defined over \(k\) and repeats its pairing over extensions. A single computable degree captures every distinction obtainable this way.

These statements concern orders. Curves with the same order and trace remain indistinguishable by these measurements. The witnesses give existence in the isogeny classes specified by the traces. They do not require finding equations or computing torsion in practice.

## 1. The information contained in all point groups

Write \(t\) for the trace, \(K=\mathbb Q(\pi)\) for the Frobenius field and \(\mathcal O_K=\mathbb Z+\mathbb Z\omega\). Use
\[
 \pi=A+B\omega,\quad B>0,\qquad
 \pi^n=A_n+B_n\omega,\qquad
 t^2-4q=B^2 D_K.
\]
The orders that occur are precisely \(\mathcal O_f=\mathbb Z+f\mathcal O_K\) for \(f\mid B\) by [Waterhouse, Theorems 4.1 and 4.2](https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf). All endomorphisms of an ordinary elliptic curve are defined over the base field. In particular the order stays fixed on passing to an extension. We have \(p\nmid B\), since \(p\nmid t\). For each prime \(\ell\mid B\) put
\[
 b_\ell=v_\ell(B),\qquad d_\ell=v_\ell(B/f),\qquad
 0\le d_\ell\le b_\ell .
\]
The coordinates \(d_\ell\) vary independently, and \(\ell\nmid A\) by the norm of \(\pi\). Use \(v_\ell(0)=+\infty\). Define
\[
 h_\ell=\begin{cases}
 \min(b_\ell,v_\ell(A^{m_\ell}-1)),\quad
       m_\ell=\operatorname{ord}_{\mathbb F_\ell^\times}(A),& \ell\text{ odd},\\[2mm]
 \min(b_2,\max(v_2(A-1),v_2(A+1))),&\ell=2.
 \end{cases}
\]
These truncated quantities are independent of the integral generator because only \(A\bmod\ell^{b_\ell}\) is used.

**Proposition 1.** The entire tower of abstract point groups is equivalent, within the fixed class, to the vector
\[
                    z_\ell=\min(d_\ell,h_\ell).
\]
There are \(\prod_{\ell\mid B}(h_\ell+1)\) possible towers. The orders giving a specified tower form a product of singletons for \(z_\ell<h_\ell\) and intervals \([h_\ell,b_\ell]\cap\mathbb Z\) for \(z_\ell=h_\ell\). In particular the size of this fiber is
\[
                         \prod_{\ell:z_\ell=h_\ell}(b_\ell-h_\ell+1).
\]
Call the coordinates with \(z_\ell=h_\ell<b_\ell\) the hidden set \(S\).

This proposition reorganizes the criteria of [Heuberger and Mazzoli, Corollary 2.2, Theorems 2.4 and 2.7 and Remark 3](https://arxiv.org/pdf/1605.03474#page=2). See also Cullinan on [odd-degree](https://nyjm.albany.edu/j/2018/24-39v.pdf) and [degree-two](https://nyjm.albany.edu/j/2020/26-10v.pdf) isogenies. The following proof records the exceptional prime 2 explicitly.

**Proof.** The order of each finite group is fixed by the trace. Its smaller invariant factor is
\[
                g_n(f)=\gcd(A_n-1,B_n/f)
\]
by the ordinary point-group description cited above. For \(\ell\nmid B\) this gcd has valuation independent of \(f\), so consider \(\ell\mid B\). Temporarily omit the subscript \(\ell\) and put \(e=v_\ell(n)\). If \(\ell\) is odd or \(b\ge2\), expansion of the power gives
\[
 v_\ell(B_n)=b+e,\qquad
 A_n\equiv A^n\pmod{\ell^{b+e+1}}.
\]
Indeed for \(j\ge2\) the valuation of \(\binom nj B^j\) is at least \(e+jb-v_\ell(j)\ge e+b+1\). The linear correction has only an \(\omega\) component. Hence for odd \(\ell\), by lifting the exponent,
\[
 v_\ell(g_n)=\begin{cases}
 0,&m_\ell\nmid n,\\
 e+\min(d,h),&m_\ell\mid n.
 \end{cases}
\]
For \(2\mid B,\ b_2\ge2\), the corresponding formula is
\[
 v_2(g_n)=\begin{cases}
 \min(d_2,v_2(A-1)),&n\text{ odd},\\
 v_2(n)+\min(d_2,h_2),&n\text{ even}.
 \end{cases}
\]
This uses \(v_2(A^n-1)=v_2(n)+v_2(A-1)+v_2(A+1)-1\) for even \(n\). One of the two consecutive even numbers \(A\pm1\) has valuation one. The odd row is determined by the even row. If \(b_2=1\), the base group distinguishes \(d_2=0,1\), so \(h_2=1\) suffices regardless of behavior in even extensions. This proves the equivalence and the counts.

**How many degrees?** Take \(N\) to be the least common multiple of the odd-prime \(m_\ell\), with the empty lcm equal to 1. Include 2 in the lcm if \(b_2\ge2\). Degree \(N\) suffices except possibly when \(b_2=1\) and \(N\) is even. In that case degree 1 in addition always works. The exact exception requiring both degrees is
\[
              b_2=1,\quad 2\mid N,\quad
              v_2(A_2-1)<v_2(B_2).
\]
To prove this, for \(b_2=1\) every odd degree distinguishes both depths by reduction modulo 2 of the binomial expansion after division of \(B_n\) by 2. For even degrees start with \(\pi^2=A_2+B_2\omega\). Here \(4\mid B_2\) and \(A_2\equiv1\bmod4\). The preceding formulas applied to \(\pi^2\) distinguish the two possibilities precisely when \(v_2(A_2-1)\ge v_2(B_2)\). Every single degree retaining all odd-prime information must be a multiple of each \(m_\ell\), since coordinates vary independently. This proves necessity.

For example let \(q=31,\ \omega^2-\omega+1=0,\ \pi=-1+6\omega\). Then \(t=4,\ B=6,\ m_3=2,\ \pi^2=-35+24\omega\). Odd degrees miss 3 and even degrees miss 2. Degrees 1 and 2 together distinguish all four orders.

**Arbitrarily large fibers.** Prescribe any finite nonempty collection of primes and integers \(b_\ell>h_\ell\ge1\), requiring \(h_2\ge2\) if 2 occurs. Put \(N_0=\prod\ell^{b_\ell}\). Choose positive \(A\equiv1+\ell^{h_\ell}\bmod\ell^{h_\ell+1}\) simultaneously, taking \(A\) even if \(N_0\) is odd. Dirichlet's theorem supplies infinitely many primes
\[
 q=A^2+N_0^2 m,\qquad m\equiv1\pmod{4\operatorname{rad}(N_0)} ,
\]
since the specified residue class is coprime to its modulus \(4N_0^2\operatorname{rad}(N_0)\). Write \(m=w^2 m_0\) with \(m_0\) squarefree. Then \(m_0\equiv1\bmod4\), \((w,N_0)=1\), and \(\omega=\sqrt{-m_0}\) generates the maximal order. The Frobenius \(\pi=A+N_0w\omega\) is ordinary for all sufficiently large such primes and has the prescribed coordinates. Fixing the depths at all extra primes of \(w\) to zero gives a point-group fiber of exactly the prescribed size.

## 2. Information from a reference curve

Let \(F,G\) denote Frobenius on the two integral \(\ell\)-adic Tate modules for \(\ell\ne p\), with common determinant \(q\), traces \(t,u\), and respective scalar depths \(d,d'\). A scalar depth is the largest \(a\) such that the matrix reduces to a scalar modulo \(\ell^a\). Indeed \(F\equiv cI\bmod\ell^a\) exactly when \(\pi-c\in\ell^a\mathcal O_f\). The endomorphism \(\pi-c\) kills the geometric \(\ell^a\)-torsion precisely when it factors through multiplication by \(\ell^a\). The order basis \(1,f\omega\) now gives \(d=v_\ell(B/f)\) and scalar \(A\bmod\ell^d\).

Consider the integral linear map on two-by-two matrices
\[
 \mathcal D(X)=FX-XG.
\]
Its Smith data agree with those of \(F\otimes G-qI\) by right multiplication by \(G^{-1}\) and the two-dimensional alternating form. Write \(r=v_\ell(t-u)\), allowing infinity. The following convenient version removes any scalar choice, including at 2.

**Lemma 2.** The common scalar depth and the nonzero Smith exponents of \(\mathcal D\) are
\[
 s=\min\{d,d',\lfloor r/2\rfloor\},\qquad
 \begin{cases}
 (s,s,r-s,r-s),& t\ne u,\\
 (s,s),&t=u .
 \end{cases}
\]

**Proof.** A common scalar \(c\) modulo \(\ell^a\) implies that \(q-ct+c^2\) and \(q-cu+c^2\) are both divisible by \(\ell^{2a}\). Since \(c\) is a unit for \(a>0\), we have \(2a\le r\). Conversely suppose \(a\le d,d'\) and \(2a\le r\). Take \(c=A\) from the first curve. If \(\pi'\) denotes Frobenius for the second, the element
\[
          (\pi'-A)/\ell^a
\]
has integral trace \((u-2A)/\ell^a\) and integral norm \((q-Au+A^2)/\ell^{2a}\). It therefore belongs to the maximal order of the second field. Writing \(\pi'=A'+B'\omega'\) gives \(A'\equiv A\bmod\ell^a\). The assumed \(d'\ge a\) makes this the scalar on the actual second module. This argument avoids division by 2.

For completeness \(\mathcal D\) vanishes modulo \(\ell^a\) exactly when the two matrices are the same scalar, by applying it to the identity and the matrix units. After subtracting that common scalar at level \(s\), dividing the two matrices by \(\ell^s\) and reducing modulo \(\ell\), the resulting map has rank at least two. If the second matrix is nonscalar, an intertwiner is determined by its value on a cyclic vector. If the second is scalar and the first nonscalar each column lies in an eigenspace of dimension at most one. Two distinct scalars give rank four. Hence the first two exponents are \(s,s\). Equal traces give rank two over \(\mathbb Q_\ell\) by separability. For unequal traces the inverse multiplied by \(t-u\) is
\[
                  X\longmapsto X-qF^{-1}XG^{-1}
\]
by Cayley–Hamilton. Multiplication on the left by \(F\) turns this into the same type of map with \(G\) replaced by \(\operatorname{adj}G\). Adjugation is an involution fixing scalars in dimension two, so its first two exponents are again \(s,s\). Reading the inverse exponents backwards proves the lemma.

The local real number \(P_\ell=\log\sum_j\ell^{-a_j}\), summed over the exponents of nonzero Smith factors, is the unit-scale matrix evaluation in [Eto, Theorem 5.2](https://hexagonmath.org/pdf/2612.01637v1#page=11). For fixed traces it is equivalent to \(s\), since \(2(\ell^{-s}+\ell^{-(r-s)})\) strictly decreases on \(0\le s\le r/2\) for finite \(r\), and the equal-trace sum is \(2\ell^{-s}\). The classical [Milne formula](https://jmilne.org/math/articles/1968b.pdf#page=12) for the order of the Brauer group of a nonisogenous product gives \((t-u)^2\), independent of \(s\). The information used here requires the individual invariant factors or their equivalent real measurement.

**Inverse rule for a list of references.** Put
\[
 c_{\ell j}=\min\{b_\ell,d'_{\ell j},\lfloor v_\ell(t-u_j)/2\rfloor\},
 \qquad
 H_\ell=\max(h_\ell,\max_j c_{\ell j}).
\]
The joint information of all point groups and all these reference observations is exactly \(\min(d_\ell,H_\ell)\) at each coordinate. Replace \(h_\ell\) by \(H_\ell\) in Proposition 1 for the remaining fiber. In particular the whole original fiber is distinguished if and only if each \(\ell\in S\) has some \(c_{\ell j}=b_\ell\). Necessity follows by considering two orders differing only between \(b_\ell-1\) and \(b_\ell\). Even adaptive selection must cover every such coordinate on the branch corresponding to the maximal hidden depths. These criteria count one reference with all its local readings as one observation. If each local reading is counted separately, the minimum is \(|S|\) whenever feasible.

A self-pairing gives \(s=d\) at every prime. A fixed maximal-order partner with trace \(t\) does the same. Either resolves the order without point groups. A maximal-order partner need not represent a different isomorphism class from the unknown.

## 3. References of different trace over the base field

For each ordinary trace \(u\ne t\), a maximal-order partner attains the full possible bound
\[
                   c_\ell=\min(b_\ell,\lfloor v_\ell(t-u)/2\rfloor).
\]
Indeed the integral trace and norm argument in Lemma 2 forces \(d'_\ell\ge c_\ell\) for this partner. Thus the unknown coordinates indexed by a nonempty subset \(J\subseteq S\) can be recovered simultaneously by one partner if and only if
\[
 M_J=\prod_{\ell\in J}\ell^{2b_\ell}\quad\text{satisfies}\quad
 u=t+jM_J,\qquad j\ne0,\quad |u|<2\sqrt q,\quad p\nmid u
 \tag{1}
\]
for some integer \(j\). It suffices to check \(j=\pm1,\pm2\). On each side, if the first multiple is excluded by divisibility by \(p\), the next is not, because \(p\nmid M_J\). The order and trace existence statements follow from Waterhouse.

In fact such a reference is geometrically nonisogenous to \(E\). Otherwise for some \(n\) the eigenvalues over the degree-\(n\) extension agree up to conjugation. Since ordinary Frobenius powers stay nonreal, the quadratic fields coincide. After conjugation the two Frobenius elements differ by a root of unity \(\zeta\) in that field. For any covered prime they are both \(A\) modulo \(\ell^{b_\ell}\) in the maximal order, and \(A\) is a unit there locally. Thus \(\zeta-1\) is divisible by \(\ell^{b_\ell}\) in the maximal order. Its absolute norm is at most 4, whereas \(\ell^{2b_\ell}>4\) because the coordinate is hidden. Thus \(\zeta=1\), contradicting the distinct traces.

**Theorem 3.** If \(S\ne\varnothing\), the minimum number of references of different trace required to distinguish the whole fiber over \(k\) equals the minimum number of blocks in a partition of \(S\) satisfying (1) on every block. If any singleton fails, no number suffices. Otherwise the minimum is at most three, and three can occur.

**Proof.** The inverse rule proves the partition characterization by assigning each covered prime to one successful partner. Define
\[
 D_-=2\sqrt q-|t|,\qquad D_+=2\sqrt q+|t|.
\]
For odd \(p\) put \(C=\max(D_-,D_+/2)\). Every \(M_J<C\) qualifies. If \(M_J<D_-\) both first multiples lie inside the interval and at least one is prime to \(p\). If \(2M_J<D_+\) the first two multiples on the longer side work by the same reasoning. Moreover
\[
 M_S\le B^2=\frac{D_-D_+}{|D_K|}\le\frac{2C^2}{3}.
\]
For \(p=2\), use \(C=D_+/2\). The second multiple on the longer side preserves the odd trace. If \(q\ge4\) the odd fundamental discriminant \(D_K\equiv1\bmod8\) has absolute value at least 7. This gives \(M_S\le4C^2/7\). For \(q=2\) there are no hidden primes. Thus in either case \(M_S<C^2\).

In a partition with the fewest blocks, the product of the moduli of any two blocks is at least \(C\), since otherwise the two could merge. Four blocks would supply two disjoint pairs and force \(M_S\ge C^2\), a contradiction. This also proves the same upper bound for the worst case of adaptive choices.

**Sharp example.** Take
\[
 q=3\,240\,169,\qquad \pi=13+1800i,\qquad t=26.
\]
This \(q\) is prime. The hidden coordinates for a maximal-order curve are \(2,3,5\), with \(b=(3,2,2)\), \(h=(2,1,1)\). The eight conductors \(f\mid30\) give the same point groups over every extension. The individual moduli are \(64,81,625\), and traces \(-38,-55,-599\) work. The smallest pair product is 5184, exceeding \(2\sqrt q+26\). Three partners are necessary.

For an example where recovery is impossible over the base field take \(q=73\) and \(\pi=3+8i\). The hidden coordinate 2 has \(b_2=3,h_2=2\), and \(64>2\sqrt{73}+6\). No partner of a different ordinary trace can distinguish the two remaining orders by a base-field test.

## 4. Choosing one new partner over an extension

Use \(t_n=\pi^n+\bar\pi^n,\ q_n=q^n\). For each hidden coordinate \(b_\ell\ge2\), and \(b_2\ge3\) if 2 is hidden. Thus \(v_\ell(B_n)=b_\ell+v_\ell(n)\), and over \(\mathbb F_{q_n}\) the unknown depth becomes \(d_\ell+v_\ell(n)\). It follows from the same reasoning that one new partner of different trace over this extension distinguishes the fiber exactly when (1) holds with \(t_n,q_n\) and
\[
                 M(n)=M_S\prod_{\ell\in S}\ell^{2v_\ell(n)}.
\]

**Theorem 4.** One can always take \(n\le3\) for a nonempty hidden set. This bound is best possible.

**Proof.** For odd \(p\) the preceding sufficient threshold at degree \(n\) satisfies \(C_n\ge(4/3)q^{n/2}\) by minimizing \(\max(2q^{n/2}-|t_n|,q^{n/2}+|t_n|/2)\). For \(p=2\) it satisfies \(C_n\ge q^{n/2}\).

* If \(2\notin S\), take \(n=2\). Then \(M(2)=M_S\le B^2<4q/3\), since \(t\ne0\). For \(p=2\) use instead \(B^2\le4q/7\).
* If \(2\in S\) and \(3\notin S\), take \(n=3\). Then \(M(3)=M_S<4q/3<C_3\).
* If both 2 and 3 are hidden, \(72\mid B\), so \(q\ge3\cdot72^2/4=3888\). Take \(n=3\) again. Then \(M(3)=9M_S<12q<C_3\).

The reference can be taken geometrically nonisogenous by the previous argument applied over the extension. In the sharp example of Theorem 3, \(M(2)=4\cdot1800^2\) equals \(2q+|t_2|\) since \(t_2=2(13^2-1800^2)\). The only endpoint reached in the Hasse interval is \(2q\), excluded by ordinarity. Even without that exclusion a scalar Frobenius \([q]\) would have to match \(\pi^2\) modulo the required powers, and requires separate treatment as a supersingular partner. The theorem concerns ordinary references throughout. Degree one fails by Theorem 3, so degree three is necessary in this model.

## 5. A fixed base-field reference tested over extensions

Here the same reference descends to the base field. We now measure its pairing after extending both curves. The following statement applies to the hidden coordinates after point observations.

**Theorem 5.** There is a single degree \(N\), depending only on \(S\), such that observing the pair over \(\mathbb F_{q^N}\) retains all distinctions available from that pair over every extension. The same \(N\) works for every base-field reference at once. One may take
\[
 N=\operatorname{lcm}_{\ell\in S}
       |\mathrm{GL}_2(\mathbb Z/\ell^{a_\ell}\mathbb Z)|,\qquad
 a_\ell=\begin{cases}1,&\ell\text{ odd},\\2,&\ell=2.\end{cases}
\]
At a hidden prime write \(G\) for the reference Frobenius, \(H=A^{-1}G\) over \(\mathbb Z_\ell\), and \(m\) for the order of \(H\bmod\ell^{a_\ell}\). Let \(v_\ell\) of a matrix denote its minimum entry valuation and set
\[
                 c=v_\ell(H^m-I)-v_\ell(m).
\]
For the unknown depth \(d=d_\ell\), all these extension tests together give the additional observation \(\min(d,c)\). If \(c\le h_\ell\) there is no gain. A single reference recovers the entire fiber if and only if \(c\ge b_\ell\) for every hidden prime.

**Proof.** For any \(n\) put \(e=v_\ell(n)\). The unknown Frobenius power has maximal scalar depth \(d+e\), with scalar \(A^n\) through that depth by the binomial expansion of §1. Hence the common depth with the reference is
\[
                s_n=\min(d+e,v_\ell(H^n-I)).
\]
If \(m\nmid n\) the second entry is less than \(a_\ell\), so the observation is independent of \(d\ge h_\ell\ge a_\ell\). If \(m\mid n\), the binomial expansion of \((I+(H^m-I))^{n/m}\) gives
\[
             v_\ell(H^n-I)=v_\ell(H^m-I)+v_\ell(n/m)
\]
by the same estimate as in §1. The hypothesis modulo 4 at 2 ensures strict dominance of the linear term. Thus \(s_n-e=\min(d,c)\) for every multiple of \(m\), including \(N\). This proves the assertion.

For maximal-order references the best possible capacity at this degree is determined just by traces through
\[
       \min\!\left(b_\ell,\left\lfloor
            v_\ell(t_N-u_N)/2\right\rfloor-v_\ell(N)\right).
\]
Here \(u_N\) is the reference trace after extension. One may therefore enumerate any restricted set of permissible base-field traces and obtain the exact minimum number of references by covering the hidden coordinates using this criterion. If geometric nonisogeny is dropped and the only condition is different trace over the base, a maximal-order partner of trace \(-t\) already gives the full answer after degree two, since its squared Frobenius has the same characteristic polynomial as that of the unknown.

## Scope and prior work

The point-group criterion, ordinary order classification and Brauer-group order formulas are established results. The reductions and reference-count arguments above are elementary deductions from them and the local matrix calculation, without a claim of priority. The sharp degree-three example concerns **ordinary** partners of **different trace over the field of the observation**. It does not impose descent of that partner to the original field. The addendum **allow_all_partners.md** treats the broader set of reference traces, gives a second sharp example and describes the exact checks in **check_inverse.py**. Noisy real measurements and higher-dimensional abelian varieties remain outside these statements.
