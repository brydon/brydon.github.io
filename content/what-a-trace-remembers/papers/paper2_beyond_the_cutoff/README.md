# Beyond the random-matrix cutoff

Start with **main.tex** in this folder. **Paper 1** is the first note and supplies the theorem numbering used by Bound.md and Twists.md. This is a research draft. The proposed results have not been peer reviewed, machine-formalized or checked exhaustively for priority. The finite-field calculations concern averages over polynomial models. They do not prove anything about the location of the classical zeta zeros.

## What was investigated

| Perspective | Where to look | What the calculation addresses |
|---|---|---|
| Weil and Grothendieck | Sections 2–5 and 9 | Point counts, Frobenius and the integral structure of two elliptic curves |
| Montgomery and Dyson | Sections 2–5 | A finite-field symplectic analogue of spectral statistics, beyond the Haar mean cutoff |
| Berry and Keating | Sections 6–7, berry.md | Two sharp finite bounds for a directed unitary graph and the excess of its mean density |
| Deninger | Section 8, dynamics.md | Prime return times, multiplicities and trace normalization |
| Connes and collaborators | Sections 8 and 10, semilocal.md | Monodromy and a conditional displacement prediction that assumes RH and strong convergence |
| Scholze | Section 8, dynamics.md | What the local Frobenius suspension captures and why it needs a lattice of frequencies |
| Arithmetic tensor geometry | Section 9, tensor.md, examples.md | A two-leg measurement, explicit equations and Smith factors |

The geometric and spectral proposals suggested these narrower questions. No identification of the full global theories is asserted. The source papers and precise references are linked inside the notes.

## Replay the checks

Use 64-bit Python with NumPy. The test environment used Python 3.12 and NumPy 2.3.5. Keep assertions on. Run one command at a time from the extracted directory. Some scripts regenerate the derived tables with the same names. Use a working copy to preserve the supplied tables.

    python audit.py
    python evaluate.py
    python check_bounds.py
    python extras.py
    python curves.py --search
    python berry_test.py
    python ratios.py

- **audit.py** checks the original point counts by squarefree inclusion-exclusion, reconstruction arithmetic and the consistency of 15,956 original trace rows.
- **evaluate.py** compares two controls with the first study, validates the group sizes and checks a prime-index congruence for the new powers. It writes out_of_sample.csv. Rows with control equal to 0 correspond to the two new tests. They give 7/7 and 11/11 with both rules. For each input file qQgG.csv the first columns are the point label and orbit-weighted number of models. The remaining three columns are integer power sums totaled over the group. Divide by the group size times Q^G to obtain the three scaled means.
- **check_bounds.py** imports certify.py, rebuilds intervals.csv by rational arithmetic and compares 105 means with direct data. The 609 rows give three intervals per group. The last column is a bound on the error in the reconstructed group label, repeated for each input. The largest bound is below 0.459. The script also checks the endpoint in the analytic tail. The proof of the bound itself is in Bound.md. Running certify.py separately prints the maximum for each genus.
- **extras.py** checks six pairs of low moments from low.md, the 30 finite high variance differences and all 12 twisted means. It computes the gcds of minors for the tensor example and checks its point-group formulas at extension degrees 1–1,000. The proof for every degree is in tensor.md.
- **curves.py** verifies three Weierstrass equations over the field of size 1237, including the action of Frobenius on 3- and 9-torsion. With --search it also repeats the search that found the curves.
- **berry_test.py** checks unitarity, all diagonal power sums and the mixed-product condition at cutoffs 1,024 and 10,000. It also computes the equal-length phase solutions at p=2 for R=2 and 30.
- **ratios.py** computes predicted constants from the theta kernel at two grid sizes. It does not solve the finite Weil eigenproblem or verify the convergence assumption.

## Regenerate the additional data

    python variance.py
    python twist.py
    python collision_check.py
    python extras.py

The first script regenerates variance.csv. The variance is the population variance of the normalized trace. For each group the sum and squares columns use the unnormalized integer power sums. The diff column is A minus B as an exact rational number. For n=1 the offset column is 1 minus twice the genus. The next script writes twisted.csv by enumerating the original models and explicitly removing shared factors. A and B are defined on p. 4. The up and down columns record the two possible genera after twisting. The third script verifies the integer sums by independently grouping smooth twisted curves by genus through original genus 6. These implementations share finite-field utilities. Allow several GB of available memory for the large arrays.

For the four direct high-power enumerations, run the following in a fresh 64-bit PowerShell 7 session with a modern .NET runtime. This run uses Add-Type to compile the supplied C# code locally. It writes into the rerun directory and checks each result against the supplied table. Lower Workers to reduce peak memory. No network connection or external data is needed.

    pwsh -NoProfile -File ./run_enumeration.ps1 -Workers 5

The two new tests represent 1,062,655,942 models in total. Centering and scaling reduce the number explicitly processed. The code covers only the four stated cases. Its use of signed 16-bit accumulators is confined to degree-specific prime sums, bounded by q^d, which is at most 15,625 here. Newton identities and aggregates use signed 64-bit integers.

To regenerate the original inputs as well, run the following in a working copy before replaying the checks.

    python verify.py --genus 7 --out trace_data.csv
    python five.py
    python audit.py

The original trace_data.csv records x, x−1, x−2 and x²+1 in that order. An asterisk leaves a place free. The original groups A and B correspond to +−*0 and 00*+ respectively, with ASCII minus in the CSV. The label K includes the point at infinity. See the first note for the normalization.

## Rebuild the supplement

    tectonic main.tex

The supplement has no external figures. The technical Markdown notes use LaTeX mathematics. A Markdown viewer with math support is useful.

## Questions at the time of Paper 2

Paper 3 settles the first item. Paper 4 develops the spectral tests further.

1. Adapt the effective interval argument to the five-element field. First check whether the ordinary rule is correct for every genus starting at six. The fresh result at six alone cannot establish this.
2. Analyze the difference of the untwisted high-power variances. The exact low-moment calculation and the nonvanishing twisted limit give reference cases. The 30 high-power measurements do not establish a limiting separation.
3. For the graph model, examine how the minimum changes with restrictions on the scattering matrix or the allowed lengths. For the Weil transform, test the third displacement ratio while tracking eigenvector residuals. The conditional proof specifies the precision issue.

## Typesetting

Keep main.tex and refs.bib together. Run Tectonic on main.tex, or run XeLaTeX, BibTeX on main and XeLaTeX twice more. The source.zip download also contains the generated bibliography.
