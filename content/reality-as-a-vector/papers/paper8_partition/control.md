# A direct check on the planted spectra

The original comment *Spectral partitions of random matrices* (C2, Table 1) reported a useful failure. Alternating least squares followed by L-BFGS, keeping the best of 20 restarts, left appreciable errors even on Gaussian sums known to have an exact partition. The following control uses fresh draws at the same four sizes. It tests whether the factors can be read off a generic planted spectrum.

## What repeats?

Translate the smallest level to zero. Write the shifted spectrum as \(a_i+b_j\) with \(\min a=\min b=0\) and \(m\) levels in each factor. For each positive observed level \(s\), count pairs of levels whose positive difference equals \(s\).

* If \(s=a_i>0\), the pairs \(b_j,\ a_i+b_j\) give \(m\) copies. The same holds for \(s=b_j>0\).
* If \(s=a_i+b_j\) has both terms positive, only \(0,\ s\) contributes.

For generic factors these counts are exact. Comparing coefficients of the original factor entries forces each nonzero contribution to use its specified upper index and the corresponding minimum as its lower index. A zero contribution allows the same index on both sides. Any other equality would impose a nontrivial linear relation, a probability-zero event for independent continuous samples.

The \(2m-2\) repeated levels identify the two axes together. Pick the smallest one. Another axis entry belongs to its factor precisely when their difference also has multiplicity \(m\). Put the removed minimum back into one factor and verify every regenerated sum against the observed list. The two factors are determined up to exchange and a shift of one list offset by the opposite shift of the other.

With observation errors at most \(\epsilon\), each difference changes by at most \(2\epsilon\). Thus a tolerance of \(4\epsilon\) preserves multiplicity tests provided distinct signed pair differences, including zero, were originally separated by more than \(8\epsilon\). This sufficient condition may be restrictive.

## Independent trials

Run `python planted.py` from the paper directory. The standard-library script draws independent standard normal entries and rounds the **factors** to multiples of \(2^{-48}\) before forming all \(N=m^2\) sums in integer arithmetic. Trial \(j=1,\ldots,5\) uses seed \(20261214+100N+j\). For each candidate gap, binary searches run over the implicitly sorted rows \(E_k-E_i,\ k>i\). This costs \(O(N^2\log N)\) time and \(O(N)\) memory. The multiplicity comparison allows four grid steps and requires that consecutive levels be more than eight steps apart. The final sum check requires exact equality. Rounding can introduce coincidences, so we verify the recovered factors against the planted ones separately.

For the new trials let \(W=E_N-E_1\), \(\Delta=W/(N-1)\) and \(d=\max_i|E_i-\widehat E_i|\) over the full list. Each new error column gives the worst of five independent trials.

| \(N\) | \(m\) | Repeated levels per trial | Exact factor pairs recovered | \(d/W\) | \(d/\Delta\) | Original planted RMS in spacing units |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 8 | 14 | 5/5 | 0 | 0 | 0.73 |
| 256 | 16 | 30 | 5/5 | 0 | 0 | 1.34 |
| 1024 | 32 | 62 | 5/5 | 0 | 0 | 2.09 |
| 4096 | 64 | 126 | 5/5 | 0 | 0 | 3.23 |

The last column reproduces the five-spectrum averages from the original comment, which used a central 80% bulk convention. The samples and error summaries differ. Exact agreement at every rank also gives zero RMS on any bulk subset. The comparison is between two methods of handling a planted input. It makes no claim about the performance of Loizeau and Sels’ own optimizer.

## Negative controls

For \(N=64,256\) the same code also tests one GOE spectrum each using seed \(20261214+100N\). It samples the [Gaussian tridiagonal model of Dumitriu and Edelman](https://arxiv.org/abs/math-ph/0206043) with diagonal variance \(2/N\) and independent off-diagonals \(\chi_{N-i}/\sqrt N\), computes the eigenvalues by Sturm bisection and checks the trace and sum of squared eigenvalues against the tridiagonal entries. Both samples gave zero candidate axes. The required counts were 14 and 30.

Rejection means the exact recognition test did not find a partition. It gives no estimate of the best approximate fit. These two samples do not test the asymptotic spacing theorem.
