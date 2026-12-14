# One high trace and the finite Weil spectrum

Start with **main.tex** in this folder. Sections 9 to 11 contain the comparison with Haar symplectic matrices. Sections 2 to 8 prove the single-average result. Sections 12 to 18 summarize the spectral, graph, finite-cover and elliptic-curve arguments supplied in full below. The arguments are research drafts. They make no priority claim. None of them settles the Riemann hypothesis.

## What can be checked

Extract the archive and run the following from its main directory with Python 3.10 or newer and assertions enabled.

    python -B verify.py

This uses only the standard library and does not use the network. It checks file hashes, the finite comparisons, the sharp small-field endpoints, the seven-element certificate, the mixed moment table against exact integer sums, the graph example, the two covers, the elliptic examples, and the numerical prediction from the saved high-precision runs. It uses temporary copies for programs that regenerate data. Allow about a minute on a laptop. Large input tables and eigensolves are supplied. The default command does not repeat their expensive generation. It does not machine-verify the analytic arguments.

## Frobenius and random matrices

* **fields/one.py** supplies the exact dictionary, gap and nearest entry. Give decode(q,x) the scaled conditional mean. Its output is the signed excess d, so add q+1 to obtain the label K. At a tie the helper returns the first minimum. The proved recovery regimes have no ties.
* **fields/limits.py** independently expands the conditional generating function. **fields/bounds.py** checks the small fields in the injectivity proof, and evaluates the rational error bounds for odd prime powers below 400. The decimal gap and base-10 exponents in **fields/finite.txt** are for display only. The underlying comparisons are rational. The first genus certified by a particular bound need not be the true threshold.
* **fields/checkone.py** reads the exact means and rational intervals for q=3,5. It checks both endpoints against every competitor, including strict failures one genus earlier. **fields/certificate7.py** and **fields/bound7.md** give the improved argument for q=7. Reported failed labels in this interval calculation indicate an inconclusive certificate. A direct wrong label is stronger evidence and is reported separately in **fields/direct_means.csv**.
* **fields/mixed.csv** records 184 exact averages over the three-element field, including all partitions of k≤j≤6 with k and j of the same parity, at genera 4 to 7. A partition entry of 0 means the empty product. Opposite parity gives exact zero by the nonsquare twist. The numerator is the integer total of the product of unnormalized power sums. Divide by the number of models times q^(g+(j+k)/2). The leading column is an asymptotic prediction and the Haar column is exact. For q=5 the table in the typeset paper follows from the point counts and means in **fields/exact_means.csv** by weighting each row by its count times (q+1−K)^j/q^j, and dividing by the total count.
* To repeat the mixed-moment enumeration, use Python with NumPy in a separate working copy. **fields/poly3.py** contains the same polynomial utilities as the earlier verify.py. The chunk size guarantees that each product sum fits in signed 64-bit arithmetic by the Weil bound. Final totals use Python integers.

      python -B fields/mixed.py

* The new direct prime-field enumerations are in **fields/direct/**. To regenerate them use a fresh 64-bit PowerShell 7.3+ with .NET 7+ in a separate copy. Allow several minutes and several GB of memory. It is best to run on an otherwise idle machine.

      pwsh -NoProfile -File fields/test_fields.ps1 -Workers 4
      python -B fields/run_fields.py

**HighTraces.cs** works only for the seven listed pairs (q,g). In each case the characteristic does not divide 2g+1. Translation therefore gives a unique model with zero penultimate coefficient and a multiplicity q. A unit scaling orbit on the next g coefficients saves further work. For each distinct scaled tuple, all low g coefficients are present, with the odd power signs adjusted by the square character of the unit. The sieve marks all centered multiples of squares of irreducibles. Prime symbols in degrees through g give the first g power sums, then Newton identities and reciprocity give the rest. Only the prime arrays use signed shorts, with absolute sums at most q^g ≤ 28561. The recurrence uses signed 64-bit integers and pooled totals use Int128. The old q=5, g=5 counts provide an independent control. The original and parity columns are the earlier three-mean rules. The headline results use only the one_trace column.

## The other approaches

* **weil/depth.md** gives the fixed-index exponential law, weak escape, and the additional result for an isolated deepest quartet. **weil/rigidity.md** treats possible limits. **weil/measurements.md** documents the numerical experiment and the two tests at held-out harmonic counts. The files under **weil/** contain the scripts and logs. Follow the commands there for full recomputation. The 400-digit rerun checks the two larger windows and the two held-out bands. These floating-point experiments are not certified error intervals.
* **graph/chain.md** and **graph/chain_check.py** give the shorter directed graph and a path-count test. **graph/lanes_refinement.md** contains the earlier blocks for primes left over from the chain. The predecessor construction and lower-bound details are in the Thresholds archive. **graph/unit_spectrum.md** and **graph/quasiperiodic.md** give the simple-spectrum constructions. The existence proofs do not assert finite graph realization.
* **graph/covers.md** and **graph/covers_check.py** give the two explicit number fields, group computations, and the fixed-subset observation motivated by Deninger and Scholze. The labelled group action is part of the question.
* **tensor/inverse.md**, **tensor/allow_all_partners.md**, and **tensor/check_inverse.py** cover ordinary point groups, hidden orders and Frobenius pairings. The exact tests concern orders and traces. They do not construct Weierstrass equations.
* **Paper 1** gives the earlier trace identity. **background/Bound.md** and **background/bound5.md** explain the earlier interval calculations. The folders for papers 2 and 3 retain the original data and scripts, including the direct polynomial averages and the kernel sums used here. Their commands are documented in those directories.

The TeX source for the main draft is **main.tex**. The file was built with Tectonic. Hashes refer to the supplied files before any regeneration.

## Typesetting

Keep main.tex and refs.bib together. Run Tectonic on main.tex, or run XeLaTeX, BibTeX on main and XeLaTeX twice more. The source.zip download also contains the generated bibliography.
