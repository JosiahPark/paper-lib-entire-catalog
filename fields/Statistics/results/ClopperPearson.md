# Clopper Pearson

Area `PaperLib.Statistics.ClopperPearson` of DeepMind's PaperLib: 1 modules, 47 public theorems, 2 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 47 | Clopper–Pearson Exact Binomial Confidence Bounds |

### Clopper–Pearson Exact Binomial Confidence Bounds

`PaperLib.Statistics.ClopperPearson.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ClopperPearson/Basic.lean) · 47 public theorems · 2 definitions · 705 lines

Flags: 1 formalization caveat

Exact one-sided and two-sided Clopper–Pearson confidence bounds for the success probability `p ∈ [0, 1]` of a binomial law `Bin(n, p)`, built directly on `TauCeti.inverseRegularizedIncompleteBeta` and the exact binomial tail identities in `TauCeti.Probability.Distributions.Binomial`.

**Main declarations**

- `Statistics.clopperPearsonUpper`, `Statistics.clopperPearsonLower`, `Statistics.clopperPearsonUpper_def`, `Statistics.clopperPearsonLower_def`, `Statistics.clopperPearsonUpper_of_ge`, `Statistics.clopperPearsonUpper_self`, `Statistics.clopperPearsonLower_zero`, `Statistics.clopperPearsonLower_of_gt`.
- `Statistics.clopperPearsonUpper_mem_Ioo`, `Statistics.clopperPearsonUpper_mem_Icc`, `Statistics.clopperPearsonLower_mem_Ioo`, `Statistics.clopperPearsonLower_mem_Icc`, `Statistics.clopperPearsonLower_eq_one_sub_upper`, `Statistics.clopperPearsonUpper_eq_one_sub_lower`.
- `Statistics.binomial_real_Iic_clopperPearsonUpper`, `Statistics.binomial_real_Ici_clopperPearsonLower`, `Statistics.clopperPearsonUpper_le_iff`, `Statistics.clopperPearsonUpper_lt_iff`, `Statistics.clopperPearsonLower_le_iff`, `Statistics.lt_clopperPearsonLower_iff`.
- `Statistics.clopperPearsonUpper_zero`, `Statistics.clopperPearsonLower_self`, `Statistics.clopperPearsonUpper_sub_one`, `Statistics.clopperPearsonLower_one`.
- `Statistics.clopperPearsonUpper_antitone_alpha`, `Statistics.clopperPearsonLower_monotone_alpha`, `Statistics.clopperPearsonUpper_monotone_k`, `Statistics.clopperPearsonLower_monotone_k`, `Statistics.clopperPearsonUpper_antitone_n`, `Statistics.clopperPearsonLower_antitone_n`, `Statistics.clopperPearsonLower_le_upper`.
- `Statistics.continuousOn_clopperPearsonUpper`, `Statistics.continuousOn_clopperPearsonLower`, `Statistics.tendsto_clopperPearsonUpper_zero`, `Statistics.tendsto_clopperPearsonUpper_one`, `Statistics.tendsto_clopperPearsonLower_zero`, `Statistics.tendsto_clopperPearsonLower_one`.
- `Statistics.clopperPearsonUpper_noncoverage_lt`, `Statistics.clopperPearsonUpper_coverage`, `Statistics.clopperPearsonLower_noncoverage_lt`, `Statistics.clopperPearsonLower_coverage`, `Statistics.clopperPearsonInterval_coverage_of_add`, `Statistics.clopperPearsonInterval_coverage`.
- `Statistics.clopperPearsonUpper_zero_two_quarter`, `Statistics.clopperPearsonLower_two_two_quarter`, `Statistics.clopperPearsonUpper_coverage_two_half_quarter`, `Statistics.clopperPearsonUpper_noncoverage_two_three_quarters_quarter`.

**Sources**: [Clopper & Pearson 1934](https://doi.org/10.1093/biomet/26.4.404), *The Use of Confidence or Fiducial Limits Illustrated in the Case of the Binomial*; [Casella & Berger 1993](https://doi.org/10.1201/9781003456285), *Statistical Inference*; [Puza & O’Neill 2006](https://doi.org/10.1080/10629360500107527), *Generalised Clopper–Pearson confidence intervals for the binomial proportion*


