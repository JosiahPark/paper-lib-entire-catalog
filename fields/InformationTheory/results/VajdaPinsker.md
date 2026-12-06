# Vajda Pinsker

Area `PaperLib.InformationTheory.VajdaPinsker` of DeepMind's PaperLib: 3 modules, 96 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 15 | Vajda's Lower Bound and Binary Reduction for Relative Entropy |
| `Parametrization` | 54 | Parametrization, Variational Formula, and Polynomial Bounds for Vajda's Function |
| `ReversePinsker` | 27 | Binette's Reverse Pinsker Inequality and Exact Upper Envelope |

### Vajda's Lower Bound and Binary Reduction for Relative Entropy

`PaperLib.InformationTheory.VajdaPinsker.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VajdaPinsker/Basic.lean) · 15 public theorems · 1 definitions · 457 lines

This module defines Vajda's tight lower bound `InformationTheory.vajdaLowerBound` on relative entropy `InformationTheory.klDiv` as a function of normalized total variation distance `ProbabilityTheory.probTvDist`, reduces the universe-polymorphic minimization problem over arbitrary probability spaces to binary Bernoulli pairs on `unitInterval`, and establishes its structural properties (boundary evaluations, finiteness on `[0, 1)`, Pinsker's quadratic lower bound, monotonicity on `[0, 1]`, and convexity of its real value on `[0, 1)`).

**Main declarations**

- `InformationTheory.vajdaLowerBound`, `InformationTheory.vajdaLowerBound_def`: infimum of `klDiv P Q` over all measurable spaces `(Ω : Type)` and probability measures `P, Q : Measure Ω` with `ProbabilityTheory.probTvDist P Q = δ`.
- `InformationTheory.probTvDist_bernoulliMeasure`, `InformationTheory.probTvDist_map_le`, `InformationTheory.exists_measurableSet_measureReal_sub_eq_probTvDist`: normalized total-variation formula for Bernoulli measures, data-processing contraction along measurable maps, and Hahn attainment of normalized total variation.
- `InformationTheory.vajdaLowerBound_le_klDiv`, `InformationTheory.vajdaLowerBound_eq_iInf_binaryKL`, `InformationTheory.vajdaLowerBound_eq_iInf_unitInterval`: universe-polymorphic lower bound and binary reduction to `binaryKL` over `unitInterval`.
- `InformationTheory.vajdaLowerBound_zero`, `InformationTheory.vajdaLowerBound_one`, `InformationTheory.vajdaLowerBound_eq_top_of_notMem_Icc`, `InformationTheory.vajdaLowerBound_lt_top_of_mem_Ico`, `InformationTheory.ofReal_two_mul_sq_le_vajdaLowerBound`, `InformationTheory.monotoneOn_vajdaLowerBound`, `InformationTheory.convexOn_toReal_vajdaLowerBound`, `InformationTheory.exists_vajdaLowerBound_pos_lt_top`: structural, Pinsker, monotonicity, convexity, and non-vacuity theorems.

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Vajda 1989](https://openalex.org/W1552416095), *Theory of Statistical Inference and Information*; [Vajda 1970](https://doi.org/10.1109/tit.1970.1054557), *Note on discrimination information and variation*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*


### Parametrization, Variational Formula, and Polynomial Bounds for Vajda's Function

`PaperLib.InformationTheory.VajdaPinsker.Parametrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VajdaPinsker/Parametrization.lean) · 54 public theorems · 9 definitions · 1,471 lines

Flags: 3 formalization caveats

This module establishes the Fedotov–Harremoës–Topsøe hyperbolic parametrization of Vajda's tight lower bound `InformationTheory.vajdaLowerBound`, deduces the Reid–Williamson explicit variational formula over binary couplings, and proves the sharp Fedotov–Harremoës–Topsøe eighth-degree polynomial lower bound `fedotovPoly (2 * δ) ≤ (vajdaLowerBound δ).toReal`.

**Main declarations**

- `InformationTheory.fhtParamTV`, `InformationTheory.fhtParamTV_def`, `InformationTheory.fhtParamNormTV`, `InformationTheory.fhtParamNormTV_def`, `InformationTheory.fhtParamKL`, `InformationTheory.fhtParamKL_def`: the Fedotov–Harremoës–Topsøe hyperbolic parametrization `V(t)`, normalized total variation `δ(t) = V(t) / 2`, and relative entropy `D(t)`.
- `InformationTheory.fhtParamTV_neg`, `InformationTheory.fhtParamNormTV_neg`, `InformationTheory.fhtParamKL_neg`: parity symmetries.
- `InformationTheory.fhtParamTV_pos`, `InformationTheory.fhtParamTV_lt_two`, `InformationTheory.fhtParamTV_le_two_sub_inv`, `InformationTheory.fhtParamNormTV_pos`, `InformationTheory.fhtParamNormTV_lt_one`, `InformationTheory.fhtParamKL_pos`: range bounds on `(0, ∞)`.
- `InformationTheory.hasDerivAt_fhtParamTV`, `InformationTheory.hasDerivAt_fhtParamNormTV`, `InformationTheory.hasDerivAt_fhtParamKL`, `InformationTheory.strictMonoOn_fhtParamTV_Ioi`, `InformationTheory.strictMonoOn_fhtParamNormTV_Ioi`: derivative identities and monotonicity.
- `InformationTheory.tendsto_fhtParamNormTV_nhdsWithin_zero`, `InformationTheory.tendsto_fhtParamNormTV_atTop`, `InformationTheory.existsUnique_fhtParamNormTV_eq`: limits and bijection `(0, ∞) ↔ (0, 1)`.
- `InformationTheory.fhtOptP`, `InformationTheory.fhtOptQ`, `InformationTheory.vajdaLowerBound_fhtParamNormTV`, `InformationTheory.differentiableOn_toReal_vajdaLowerBound_Ioo`, `InformationTheory.hasDerivAt_toReal_vajdaLowerBound_fhtParamNormTV`: explicit Bernoulli optimizers, exact parametric formula for `vajdaLowerBound`, and differentiability on `(0, 1)`.
- `InformationTheory.reidWilliamsonObj`, `InformationTheory.reidWilliamsonObj_def`, `InformationTheory.reidWilliamsonObj_eq_toReal_binaryKL`, `InformationTheory.vajdaLowerBound_eq_ofReal_sInf_reidWilliamsonObj`, `InformationTheory.exists_mem_Ioo_reidWilliamsonObj_eq_vajdaLowerBound`: Reid–Williamson explicit one-dimensional variational formula and attainment.
- `InformationTheory.fedotovPoly`, `InformationTheory.fedotovPoly_def`, `InformationTheory.ofReal_fedotovPoly_le_vajdaLowerBound`, `InformationTheory.ofReal_fedotovPoly_two_mul_le_vajdaLowerBound`: Fedotov–Harremoës–Topsøe eighth-degree polynomial lower bound on `vajdaLowerBound`.

**Sources**: [Vajda 1989](https://openalex.org/W1552416095), *Theory of Statistical Inference and Information*; [Pardo 2010](https://doi.org/10.1201/9781420034813), *Statistical Inference Based on Divergence Measures*; [Fedotov, Harremoës & Topsøe 2003](https://doi.org/10.1109/tit.2003.811927), *Refinements of Pinsker's inequality*; [Reid & Williamson 2009](https://doi.org/10.48550/arxiv.0901.0356), *Information, Divergence and Risk for Binary Experiments*; [Gilardoni 2010](https://doi.org/10.1109/tit.2010.2068710), *On Pinsker's and Vajda's Type Inequalities for Csiszár's f-Divergences*


### Binette's Reverse Pinsker Inequality and Exact Upper Envelope

`PaperLib.InformationTheory.VajdaPinsker.ReversePinsker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VajdaPinsker/ReversePinsker.lean) · 27 public theorems · 5 definitions · 977 lines

Flags: 2 formalization caveats

This module defines Binette's reverse Pinsker constant `InformationTheory.binetteConst`, the bounded-density total-variation constraint `InformationTheory.IsReversePinskerPair`, and the universe-polymorphic supremum `InformationTheory.reversePinskerUpper`, proves Binette's sharp reverse Pinsker upper bound on `InformationTheory.klDiv` for arbitrary probability spaces, constructs explicit three-point extremal measures on `Fin 3`, characterizes exact parameter feasibility, and establishes the two-sided Vajda–Binette sandwich.

**Main declarations**

- `InformationTheory.binetteConst`, `InformationTheory.binetteConst_def`, `InformationTheory.binetteConst_eq_inv`, `InformationTheory.binetteConst_one_left`, `InformationTheory.binetteConst_one_right`, `InformationTheory.binetteConst_eq_klFun_div_add`, `InformationTheory.binetteConst_pos`, `InformationTheory.binetteConst_nonneg`: Binette's constant, reciprocal-log identity, boundary evaluations, and sign bounds.
- `InformationTheory.IsReversePinskerPair`, `InformationTheory.isReversePinskerPair_def`, `InformationTheory.isReversePinskerPair_iff`, `InformationTheory.reversePinskerUpper`, `InformationTheory.reversePinskerUpper_def`: constrained probability-pair predicate (using `ℝ≥0∞`-valued `essInf` and `essSup`) and sharp upper envelope.
- `InformationTheory.le_one_of_isReversePinskerPair`, `InformationTheory.one_le_of_isReversePinskerPair`, `InformationTheory.eq_one_and_eq_zero_of_isReversePinskerPair_of_eq_one`, `InformationTheory.probTvDist_le_binette_ratio`: necessary parameter bounds and the sharp total-variation ratio upper bound.
- `InformationTheory.klDiv_le_ofReal_probTvDist_mul_binetteConst`, `InformationTheory.klDiv_le_ofReal_mul_binetteConst_of_isReversePinskerPair`, `InformationTheory.klDiv_le_ofReal_binette_ratio`: Binette's reverse Pinsker inequalities.
- `InformationTheory.binetteThreePointP`, `InformationTheory.binetteThreePointQ`, `InformationTheory.binetteThreePointP_def`, `InformationTheory.binetteThreePointQ_def`, `InformationTheory.binetteThreePoint_isReversePinskerPair`, `InformationTheory.klDiv_binetteThreePoint_eq`, `InformationTheory.isReversePinskerPair_nonempty_iff`, `InformationTheory.reversePinskerUpper_eq_ofReal_mul_binetteConst`, `InformationTheory.vajdaLowerBound_le_klDiv_le_reversePinskerUpper`, `InformationTheory.reversePinskerUpper_lt_top`, `InformationTheory.reversePinskerUpper_eq_zero_of_not_exists`, `InformationTheory.exists_isReversePinskerPair_sharp_witness`: sharp three-point attainment on `Fin 3`, exact feasibility characterization, exact evaluation and finiteness of `reversePinskerUpper`, two-sided Vajda–Binette sandwich, and non-vacuity sharpness witness.

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Vajda 1989](https://openalex.org/W1552416095), *Theory of Statistical Inference and Information*; [Binette 2019](https://doi.org/10.1109/tit.2019.2896192), *A Note on Reverse Pinsker Inequalities*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*


