# What a trace remembers

The four papers are research drafts by Brydon Eastman, dated 14 December 2026. The six essays can be read in any order. For the random-matrix question, start with Sections 08–10 of [Paper 4](paper4_one_high_trace/main.tex). The diagram on each essay is one row of the [mixed-moment table](paper4_one_high_trace/fields/mixed.csv) at genus seven and offset six.

| Essay | Main argument | Supporting material |
| --- | --- | --- |
| The birthday problem | IV, §§08–10 | [Exact moments](paper4_one_high_trace/fields/mixed.csv) and [enumeration](paper4_one_high_trace/fields/mixed.py) |
| The lost labels | IV, §§01–07 | [Pile means](paper4_one_high_trace/fields/point_counts.csv) and [one-mean check](paper4_one_high_trace/fields/checkone.py) |
| Prime lengths | IV, §§14–15 | [Construction](paper4_one_high_trace/graph/chain.md) and [simple spectra](paper4_one_high_trace/graph/unit_spectrum.md) |
| Off-line zeros | IV, §§11–13 | [Conditional law](paper4_one_high_trace/weil/depth.md), [possible limits](paper4_one_high_trace/weil/rigidity.md) and [measurements](paper4_one_high_trace/weil/measurements.md) |
| Twisted returns | IV, §16 | [Splitting fields](paper4_one_high_trace/graph/covers.md) |
| Point groups | IV, §17 | [Conductors](paper4_one_high_trace/tensor/inverse.md) and [reference curves](paper4_one_high_trace/tensor/allow_all_partners.md) |

## Reading the sequence

1. [Recovering point counts from high Frobenius traces](paper1_trace_recovery/README.md) gives the conditional trace formula and the original three-average rule.
2. [Beyond the random-matrix cutoff](paper2_beyond_the_cutoff/README.md) tests that rule, separates two local patterns by twisting and develops the spectral examples.
3. [Two sharp bounds for trace models](paper3_thresholds/README.md) establishes proposed thresholds for the three-average rules over the field with five elements and develops the first shared-path graphs.
4. [One high trace and the finite Weil spectrum](paper4_one_high_trace/README.md) changes the decoder to a single average and improves the graph construction. The earlier papers record the questions as they stood at the time.

The different genus thresholds concern different rules. In the five-element field the one-average rule starts at genus four, parity rounding at five and ordinary rounding at six. All three use averages over entire groups of polynomial models.

## Reproduction

Open the main.tex in any paper’s folder and compile with Tectonic from that folder. The first paper uses the included means.pdf figure. Each folder contains the scripts and tables discussed in its paper. The README files describe any dependencies and distinguish fast checks from full enumeration. Some scripts regenerate tables in place. Use a working copy to keep the supplied checksums intact.

The numerical experiments with zeta zeros are floating-point evidence. The notes give proposed mathematical arguments and do not claim a proof of the Riemann hypothesis or a determination of priority.
