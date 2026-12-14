# Recovering point counts from high Frobenius traces

Research draft, 14 December 2026. The paper contains a proposed proof, exact finite computations, limitations and links to prior work. Novelty and correctness have not been independently established by peer review.

## Run the checks

Use a 64-bit Python environment with NumPy. The supplied data used Python 3.12 and NumPy 2.3.5. Run each command from this directory. The two enumerations replace the three supplied CSV files. To keep an untouched reference copy, run them in a separate copy of the directory.

    python audit.py

This fast check uses only the standard library. It verifies base-field group sizes independently by squarefree inclusion-exclusion, checks quadratic twist symmetries and reconstruction arithmetic, and tests consistency of the observed and predicted local averages across 15,956 trace rows. It also recomputes four mixed moments.

    python verify.py --genus 7 --out trace_data.csv
    python five.py
    python audit.py

These commands reproduce both full enumerations and repeat the checks. Allow roughly 2 GB of free memory. For a quick partial run, use a separate directory and set --genus 4. Keep five.py with verify.py, which provides the polynomial utilities. Run the files as separate processes.

## Read the tables

* point_counts.csv gives the three scaled means Y1, Y2, Y3 in the three-element field for genera 1 through 7. The limiting values are computed by summing over all local patterns of the prescribed count. The threshold for the top mean is 1.
* five_counts.csv gives Y3, Y4, Y5 in the five-element field for genera 1 through 5. The threshold is 324/311, half the smallest nonzero magnitude of the limiting last mean. The column limiting_lead is the limit at the largest nonzero offset. When the characteristic does not divide the polynomial degree, models are grouped into translation orbits with their exact multiplicities.
* In both files, a scaled mean at offset j equals the average of the integer Frobenius power sum at 2g+j divided by q^g. The unscaled normalized trace average equals the scaled mean times q^(-j/2). The raw fractions preserve exact values. The rounded and parity_rounded columns compare two reconstruction rules. The second was introduced after examining the two extreme q=5, g=5 errors. The two correct columns are indicators.
* trace_data.csv gives the local tests over the three-element field. Each four-character pattern specifies, in order, x, x-1, x-2 and x^2+1. A star leaves that place free. A zero imposes ramification. A plus imposes splitting and a minus imposes inertia. These groups overlap. For each offset from -4 to 5 with positive power, the table gives the group size, raw integer sum, exact scaled mean and limit, and decimal normalized results. Empty groups are omitted.

## Rebuild the note

main.tex includes the supplied vector figure means.pdf. Use Tectonic, or run XeLaTeX, BibTeX on main and XeLaTeX twice more. The bibliography is refs.bib. To recreate the figure from point_counts.csv, install Tectonic and run the following before compiling.

    python figure.py
    tectonic main.tex

The Python enumeration uses residue symbols at primes of degrees at most g followed by Newton identities and the functional equation. It never evaluates the high powers using the proposed conditional formula. The standard-library audit checks the group sizes and internal consistency, but it is not a second implementation of every high trace.

## Questions at the time of Paper 1

Papers 2 to 4 address several of the questions below.

The immediate question was whether a departure from the symplectic mean above power 2g can disclose the arithmetic used to select the family. The draft derives the conditional mean, identifies precisely the local polynomial it determines, and uses that result to recover a point count from three high means.

Three specific follow-ups remain open in this draft.

1. Find an effective genus bound for recovery. For fixed q define the separation threshold from Theorem 2.1 and estimate how far the top three means can be from their limits relative to that threshold. A first target is to settle whether the q=3 success at g=4 continues for every g above 7.
2. Test the parity rule on fresh data. Fix the thresholds and tie rule before computing new groups. Genus 6 over the five-element field is the most direct test. For computational economy, count translation orbits and compare quadratic twists.
3. Distinguish identical limits. Compare the two assignments on page 4 using the next term of the mean or the conditional variance. The rational formula predicts equal leading means, while finite averages can distinguish them. A natural question is whether a higher statistic detects the split and inert pair separately.

The calculations concern polynomial-weighted families of hyperelliptic curves over finite fields. No conclusion about classical Riemann zeta zeros is asserted.
