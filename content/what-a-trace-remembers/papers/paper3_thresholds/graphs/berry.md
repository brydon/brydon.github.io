# Matching the prime repetitions in a finite directed quantum graph

## Which coefficients are being matched?

[Berry and Keating, *The Riemann Zeros and Eigenvalue Asymptotics*, equations (2.6), (2.9), (2.13) and (2.18)](https://empslocal.ex.ac.uk/people/staff/mrwatkin/zeta/berry-keating1.pdf#page=6) write the formal oscillatory counting term as
\[
-\frac1\pi \sum_{p,m\ge1}\frac{p^{-m/2}}{m}\sin(E m\log p).
\]
After differentiating, the corresponding cosine coefficient in the oscillatory density is \(-(\log p)p^{-m/2}/\pi\). The authors explicitly describe the divergent Euler expansion and the discrepancy between the exact exponential factor and an approximate orbit stability term. The results here concern **finite Fourier coefficients**, with no assumption about convergence on the critical line.

[Kuipers, Hummel and Richter, *Quantum graphs whose spectra mimic the zeros of the Riemann zeta function*, Appendix C, equations (23)–(24)](https://arxiv.org/pdf/1307.6055#page=7) formulate the fixed-prime, equal-length moment problem. Their [published supplement, Appendix C](https://epub.uni-regensburg.de/29572/7/2014-PRL-Kuipers-et-al-supplemental.pdf#page=2) gives numerical and approximate phase solutions. The following elementary arguments provide finite exact solutions and dimension bounds. Priority has not been checked exhaustively.

## The directed model

Use directed channels \(b\) of lengths \(\ell_b=\log n_b\) for integers \(n_b\ge2\), and a single energy-independent unitary \(U\). This is the first-order momentum operator \(-i\,d/dx\) on the intervals with outgoing amplitudes given by \(U\) applied to incoming endpoint amplitudes. The boundary condition is self-adjoint by unitarity and the secular equation is
\[
\det(I-\operatorname{diag}(e^{iE\ell_b}) U)=0.
\]
The mean density is \(\sum_b\ell_b/(2\pi)\). One way to see the normalization is to follow the eigenphases of the unitary in this determinant. Each phase increases at a rate given by the expectation of the positive diagonal length operator. At a crossing, count each branch with multiplicity. The sum of rates is the trace of the length operator. Use the Fourier series of the periodic delta at eigenphase zero to obtain the higher harmonics. Equivalently, for \(\Re s>0\), put
\[
-\log\det(I-\operatorname{diag}(n_b^{-s})U)
=\sum_{h\ge1}\frac{\operatorname{tr}((\operatorname{diag}(n_b^{-s})U)^h)}{h}
=\sum_{n\ge2} c_n n^{-s}.
\]
The matrix-log series converges for positive real part. As a series grouped by integers one may first take \(\Re s\) sufficiently large, or work formally since every finite cutoff has only finitely many walks. The positive-length density terms in the real-part convention are \(\pi^{-1}\Re\sum_n(\log n)c_n e^{i E\log n}\). Thus we require the following **complex** coefficient equalities through \(X\).
\[
c_{p^m}=-p^{-m/2}/m\quad(p^m\le X),\qquad c_n=0\quad (2\le n\le X\text{ otherwise}).
\]
This convention matches both the cosine coefficient and the absence of any sine coefficient. Constraints only on real parts would be weaker. We impose no time-reversal symmetry, positivity of phases, connectedness, or realization by a scalar second-order graph Laplacian. A channel is directed, so one butterfly in the example below uses two channels.

## Theorem A. Exact solution and minimum for equal lengths

For a single prime write \(r=p^{-1/2}\in(0,1)\). With one channel length \(\log p\) and multiplicity \(d\), the first \(R\ge1\) equations are
\[
\operatorname{tr}U^m=-r^m,\quad 1\le m\le R.
\]
The smallest dimension is \(2R\). At that dimension the multiset of eigenvalues is unique. The reciprocal characteristic polynomial is
\[
D(z)=\det(I-zU)=\sum_{k=0}^{2R} r^{\min(k,\,2R-k)}z^k.
\]

**Lower bound.** Taking the logarithm at zero shows \(D(z)\equiv(1-rz)^{-1}\pmod{z^{R+1}}\), so the first \(R+1\) coefficients are \(1,r,\ldots,r^R\). For a unitary matrix of size \(d\) the coefficients \(D_j\) satisfy \(D_{d-j}=D_d\overline{D_j}\) and \(|D_d|=1\). The size cannot be smaller than \(R\). If \(R\le d<2R\), symmetry forces \(r^R=r^{d-R}\), which fails. At \(d=2R\), the middle coefficient is positive real, forcing \(D_{2R}=1\) and all the remaining coefficients.

**Attainment.** With \(z=e^{i\theta}\) one has
\[
(1-2r\cos\theta+r^2)e^{-iR\theta}D(e^{i\theta})
=2\cos(R\theta)-2r\cos((R+1)\theta)-(1-r^2)r^R .
\]
At \(\theta=j\pi/R\) the expression has sign \((-1)^j\) because \(2(1-r)>(1-r^2)r^R\). Hence each of the \(R\) open subintervals of \((0,\pi)\) contains a zero. Their conjugates give all \(2R\) roots, necessarily simple and on the unit circle. Use the \(R\) two-dimensional rotations with those angles as scattering blocks. The determinant congruence proves all the required equations.

The first missed moment is forced at the minimum dimension,
\[
\operatorname{tr}U^{R+1}+r^{R+1}=-(R+1)r^{R-1}(1-r^2).
\]
This is minus \(R+1\) times the first coefficient where \(D\) differs from \((1-rz)^{-1}\). In particular, at \(p=2,R=2\) the polynomial is \(1+z/\sqrt2+z^2/2+z^3/\sqrt2+z^4\). Its third power-sum residual is \(-3/(2\sqrt2)\). There is no finite unitary matching all repetitions. The construction changes when the cutoff changes.

## Theorem B. The aggregate cost of matching through \(X\)

Write \(R_p=\max\{m:p^m\le X\}\) for \(p\le X\) and \(\psi(X)=\sum_{p\le X}R_p\log p\).

1. For arbitrary unitary mixing of the directed channels above, \(\sum_b\ell_b\ge \psi(X)\). The bound is attained for every sufficiently large \(X\).
2. If, for each prime, its power-labelled channels form a separate invariant block, the sharp bound is \(2\psi(X)\) for every \(X\ge2\). This remains true with several allowed integer multiples of each prime length.

**Lower bounds.** A closed walk with product \(p^m\) visits only channels with labels \(p^k\). Let \(U_p\) be the principal submatrix on these channels, allowing all \(k\). The necessary determinant
\[
D_p(z)=\det(I-\operatorname{diag}(z^{k_b})U_p),\qquad n_b=p^{k_b},
\]
has initial coefficients \(1,r,\ldots,r^{R_p}\) as in Theorem A. Its degree is at most \(d_p=\sum_{b:n_b=p^{k_b}}k_b\), so \(d_p\ge R_p\). Summing after multiplication by \(\log p\) proves the general bound. If the block is invariant, \(U_p\) is unitary. Its determinant polynomial has degree exactly \(d_p\) with leading coefficient of modulus one and the same conjugate symmetry as in Theorem A. This follows by conjugating \(D_p(1/\bar z)\), taking a transpose, and factoring out \(-U_p^*\operatorname{diag}(z^{-k_b})\). Hence \(d_p\ge2R_p\). Theorem A attains the second bound separately for every prime.

**Attainment with mixing.** Use \(R_p\) copies of the channel \(\log p\) and prescribe diagonal entries
\[
p^{-1/2}\exp(2\pi i k/(R_p+1)),\qquad k=1,\ldots,R_p .
\]
For \(1\le m\le R_p\) their \(m\)th powers sum to \(-p^{-m/2}\). The key is to put each copy into a block where *every two distinct labels have product greater than* \(X\). Every walk using two different channels within a block then lies beyond the cutoff. The surviving walks simply repeat one diagonal entry. There are no walks between blocks.

For each channel with \(p\le\sqrt X\) use two distinct unused helper primes above \(X/2\), forming a triple. Such primes have \(R_p=1\). The number of small channels is at most \(\sqrt X\log_2X\), whereas the number of available helpers is asymptotic to \(X/(2\log X)\) by the prime number theorem. All leftovers are primes above \(\sqrt X\). Once at least eight remain, divide them into triples and groups of five. This is possible since \(8,9,10\) are representable and one can add triples. For a specific cutoff it suffices to check the supply, the remainder, and the elementary rotation inequalities below.

**Explicit unitary.** In a block of odd size \(h\in\{3,5\}\) let \(a_i=p_i^{-1/2}\) and prescribe diagonal phases \(\phi_i\). Set
\[
c=-\frac{1+\sum_i a_i}{h-1},\qquad v_i=\sqrt{\frac{-a_i-c}{1-c}}.
\]
If \(-1\le c\le-\max a_i\), this is a real unit vector. Define an orthogonal matrix \(O\) fixing \(v\) and rotating each plane in an orthogonal decomposition of \(v^\perp\) by \(\arccos c\). Its symmetric part is \(cI+(1-c)vv^\top\), so \(O_{ii}=-a_i\). Multiplying row \(i\) by \(-e^{i\phi_i}\) gives the prescribed diagonal while preserving unitarity. For a small prime and two helpers the sum of the three moduli is at most \(1/\sqrt2+2\sqrt{2/X}<1\) for \(X>100\), and \(1+\sum a_i\ge 2\max a_i\). For the remaining blocks all moduli are below \(X^{-1/4}\). In particular, \(X\ge256\) suffices for the rotation inequalities in both sizes.

**Checks.** Run the accompanying standard-library script berry_test.py. It uses Householder bases for the orthogonal planes. It verifies the full block unitarity, diagonal entries, cutoff inequality for every pair in every block, and the resulting power sums. These checks do not require enumeration of all walks.

| \(X\) | Small channels | Available helpers | Leftover primes | Triples | Five-blocks | Channels | Least mixed product | Total length |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1,024|37|75|87|66|0|198|1,517|1,025.066560804|
|10,000|76|560|1,052|425|1|1,280|10,403|10,013.396693263|

On these checks, the maximum entrywise unitarity error was below \(9\times10^{-16}\), and the maximum absolute power-sum error below \(2.5\times10^{-15}\). For \(p=2,R=30\), bisection of the equal-length phase intervals matched all thirty power sums within \(8\times10^{-14}\). These are floating-point checks of an exact argument.

## Two limits of the construction

At \(E=2\pi X\), the Berry–Keating mean density from (2.5) is asymptotic to \(\log X/(2\pi)\). The optimal directed graph matching the oscillations through length \(\log X\) has mean density \(\psi(X)/(2\pi)\sim X/(2\pi)\). Thus matching these coefficients alone in this graph class forces a surplus by a factor asymptotic to \(X/\log X\). Kuipers and colleagues already discuss a divergent mean. The quantitative length bound concerns the stated log-integer directed model. It does not exclude arbitrary channel lengths, energy-dependent scattering, signed or relative traces, or a more general quantum-chaotic Hamiltonian.

The same caution applies to the actual hyperbolic stability determinant in Berry and Keating (2.9). For example, if one assumes just one symplectic transverse pair with multipliers \(p,p^{-1}\), then \(\sqrt{|\det(M^m-I)|}=p^{m/2}(1-p^{-m})\). An extra matrix of phases correcting that denominator would have to have trace powers \(p^{-m}-1\), **different** from the graph's \(-p^{-m/2}\). All repetitions would require \(\det(I-zU)=(1-z/p)/(1-z)\), impossible for a finite ordinary matrix. The sign already cannot come from one Maslov phase since a phase equal to \(-1\) squares to \(+1\). Berry and Keating themselves note these two issues just after (2.18). The finite graph theorem therefore addresses an explicit, distinct mathematical model, with no identification of the underlying classical system.

**Separate finite comparison.** For that hypothetical single transverse pair, the sharp unitary dimension to correct the first \(R\) repetitions is \(R+1\). Indeed, with \(a=1/p\) the required first \(R\) positive determinant coefficients are all \(1-a\), forcing degree at least \(R+1\) since a unitary leading coefficient has modulus one. The polynomial
\[
P(z)=1+(1-a)(z+\cdots+z^R)+z^{R+1}
\]
attains the bound. Multiply by \(1-z\) to obtain \(1-az-z^{R+1}(z-a)\). Its roots obey \(z^{R+1}(z-a)/(1-az)=1\). On the unit circle the left side winds \(R+2\) times with strictly positive phase derivative \(R+1+(1-a^2)/|e^{i\theta}-a|^2\). All roots are simple and lie on that circle. Removing \(z=1\) gives the desired spectral determinant. This auxiliary comparison prescribes an extra unitary correction by hand and supplies no classical monodromy realizing it.
