# Operator Free Probability

Area `PaperLib.Probability.OperatorFreeProbability` of DeepMind's PaperLib: 7 modules, 170 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 74 | Operator-Valued Noncommutative Probability Spaces, Moments, and Cauchy Transforms |
| `FockSemicircular` | 12 | Full Fock Space Realization of Operator-Valued Semicircular Elements |
| `FreeCentralLimit` | 11 | Voiculescu's Operator-Valued Free Central Limit Theorem |
| `FunctionalEquation` | 5 | Helton–Rashidi Far–Speicher Functional Equation Uniqueness and Asymptotics |
| `MixedMoments` | 15 | Operator-Valued Mixed Moments and Uniform Norm Bounds |
| `NoncrossingPairings` | 35 | Noncrossing Perfect Matchings and Flanked Semicircular Moment Sums |
| `Semicircular` | 18 | Operator-Valued Semicircular Elements, Functional Equation, and Scalar Distributions |

### Operator-Valued Noncommutative Probability Spaces, Moments, and Cauchy Transforms

`PaperLib.Probability.OperatorFreeProbability.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OperatorFreeProbability/Basic.lean) · 74 public theorems · 15 definitions · 1,061 lines

Flags: 1 formalization caveat

Foundations of operator-valued free probability over complex algebras and unital C⋆-algebras: bimodule and operator conditional expectations (`IsBimoduleExpectation`, `IsOperatorConditionalExpectation`) with a two-way bridge to `TauCeti.CStarConditionalExpectation`; operator-valued free independence (`IsFreelyIndependentOver`, `IsFreelyIndependentElementsOver`, `IsFreelyIndependentSetsOver`) with mixed-moment factorization; operator-valued moments and moment convergence (`opValMoment`, `opValMomentMultilinear`, `TendstoOpValMoments`); operator half-spaces (`upperHalfSpace`, `lowerHalfSpace`), the half-space inversion theorem `mem_upperHalfSpace_isUnit_and_norm_inv_le`, and the operator-valued Cauchy transform `opValCauchyTransform`; and a matrix witness on `CStarMatrix (Fin 2) (Fin 2) ℂ`.

**Main declarations**

- `ProbabilityTheory.IsBimoduleExpectation`, `ProbabilityTheory.isBimoduleExpectation_iff`, `ProbabilityTheory.IsBimoduleExpectation.map_inclusion`, `ProbabilityTheory.IsBimoduleExpectation.inclusion_injective`, `ProbabilityTheory.IsBimoduleExpectation.map_sub_inclusion`, `ProbabilityTheory.IsOperatorConditionalExpectation`, `ProbabilityTheory.isOperatorConditionalExpectation_iff`, `ProbabilityTheory.instIsOperatorConditionalExpectationOfCStarConditionalExpectation`, `ProbabilityTheory.IsOperatorConditionalExpectation.toCStarConditionalExpectation`.
- `ProbabilityTheory.IsFreelyIndependentOver`, `ProbabilityTheory.isFreelyIndependentOver_def`, `ProbabilityTheory.isFreelyIndependentOver_iff`, `ProbabilityTheory.isFreelyIndependentOver_of_subsingleton`, `ProbabilityTheory.IsFreelyIndependentOver.mono`, `ProbabilityTheory.IsFreelyIndependentOver.comp`, `ProbabilityTheory.IsFreelyIndependentOver.apply_mul_of_ne`, `ProbabilityTheory.IsFreelyIndependentOver.apply_mul_mul_of_ne`, `ProbabilityTheory.IsFreelyIndependentElementsOver`, `ProbabilityTheory.IsFreelyIndependentSetsOver`.
- `ProbabilityTheory.opValMoment`, `ProbabilityTheory.opValMoment_def`, `ProbabilityTheory.opValMoment_zero`, `ProbabilityTheory.opValMoment_one`, `ProbabilityTheory.opValMoment_succ`, `ProbabilityTheory.opValMomentMultilinear`, `ProbabilityTheory.TendstoOpValMoments`, `ProbabilityTheory.tendstoOpValMoments_def`, `ProbabilityTheory.tendstoOpValMoments_iff`.
- `ProbabilityTheory.upperHalfSpace`, `ProbabilityTheory.lowerHalfSpace`, `ProbabilityTheory.mem_upperHalfSpace_iff`, `ProbabilityTheory.mem_lowerHalfSpace_iff`, `ProbabilityTheory.isOpen_upperHalfSpace`, `ProbabilityTheory.isOpen_lowerHalfSpace`, `ProbabilityTheory.convex_upperHalfSpace`, `ProbabilityTheory.convex_lowerHalfSpace`, `ProbabilityTheory.upperHalfSpace_nonempty`, `ProbabilityTheory.lowerHalfSpace_nonempty`, `ProbabilityTheory.smul_add_mem_upperHalfSpace`, `ProbabilityTheory.sub_selfAdjoint_mem_upperHalfSpace`, `ProbabilityTheory.mem_upperHalfSpace_isUnit_and_norm_inv_le`, `ProbabilityTheory.opValCauchyTransform`, `ProbabilityTheory.opValCauchyTransform_def`, `ProbabilityTheory.opValCauchyTransform_mem_lowerHalfSpace`, `ProbabilityTheory.norm_opValCauchyTransform_le`, `ProbabilityTheory.differentiableOn_opValCauchyTransform`, `ProbabilityTheory.hasSum_opValCauchyTransform`, `ProbabilityTheory.matrixDiagIncl`, `ProbabilityTheory.matrixDiagExpectation`, `ProbabilityTheory.instIsOperatorConditionalExpectationMatrixDiag`, `ProbabilityTheory.opValCauchyTransform_matrixDiag_pauliX`.

**Sources**: [Speicher 1998](https://doi.org/10.1090/memo/0627), *Combinatorial theory of the free product with amalgamation and operator-valued free probability theory*; [Voiculescu 2018](https://doi.org/10.24033/ast.322), *Operations on certain non-commutative operator-valued random variables*; [Helton, Rashidi Far & Speicher 2007](https://doi.org/10.1093/imrn/rnm086), *Operator-valued Semicircular Elements: Solving A Quadratic Matrix Equation with Positivity Constraints*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*


### Full Fock Space Realization of Operator-Valued Semicircular Elements

`PaperLib.Probability.OperatorFreeProbability.FockSemicircular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OperatorFreeProbability/FockSemicircular.lean) · 12 public theorems · 11 definitions · 573 lines

Full Fock space construction of operator-valued semicircular elements over the algebra `H →L[ℂ] H` of bounded operators on a complex Hilbert space `H` for any generalized Kraus covariance `η(b) = V^* b V` and self-adjoint mean `D : H →L[ℂ] H`.

**Main declarations**

- `ProbabilityTheory.FockSpace`, `ProbabilityTheory.fockVacuumEmbed`, `ProbabilityTheory.fockVacuumEmbed_apply`, `ProbabilityTheory.fockIncl`, `ProbabilityTheory.fockIncl_apply`, `ProbabilityTheory.fockCondExp`, `ProbabilityTheory.fockCondExp_apply`, `ProbabilityTheory.instIsOperatorConditionalExpectationFock`.
- `ProbabilityTheory.fockShift`, `ProbabilityTheory.fockShift_apply_zero`, `ProbabilityTheory.fockShift_apply_succ`, `ProbabilityTheory.fockShift_single`.
- `ProbabilityTheory.fockSemicircular`, `ProbabilityTheory.fockSemicircular_def`, `ProbabilityTheory.isSelfAdjoint_fockSemicircular`, `ProbabilityTheory.fockCovariance`, `ProbabilityTheory.fockCovariance_apply`, `ProbabilityTheory.isOpValSemicircular_fockSemicircular`, `ProbabilityTheory.mul_opValCauchyTransform_fockSemicircular`, `ProbabilityTheory.opValMoment_fockSemicircular_fin_two_three`.

**Sources**: [Speicher 1998](https://doi.org/10.1090/memo/0627), *Combinatorial theory of the free product with amalgamation and operator-valued free probability theory*; [Helton, Rashidi Far & Speicher 2007](https://doi.org/10.1093/imrn/rnm086), *Operator-valued Semicircular Elements: Solving A Quadratic Matrix Equation with Positivity Constraints*; [Voiculescu 2018](https://doi.org/10.24033/ast.322), *Operations on certain non-commutative operator-valued random variables*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*


### Voiculescu's Operator-Valued Free Central Limit Theorem

`PaperLib.Probability.OperatorFreeProbability.FreeCentralLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OperatorFreeProbability/FreeCentralLimit.lean) · 11 public theorems · 6 definitions · 1,079 lines

Normalized partial sums `freeCLTNormalizedSum` and Voiculescu's operator-valued free central limit theorem (`tendsto_opValMoment_freeCLT`, `tendsto_opValMoment_freeCLT_of_isOpValSemicircular`, `tendstoOpValMoments_freeCLT_of_isOpValSemicircular`, `tendsto_opValMoment_freeCLT_of_norm_bdd`) under standard Lean axioms, together with the scalar free-independence bridge `isFreelyIndependentElementsOver_ofId_iff` and a concrete free Rademacher witness (`freeBernoulliExpectation`, `freeBernoulliSeq`, `tendsto_opValMoment_freeCLT_freeBernoulliSeq`).

**Main declarations**

- `ProbabilityTheory.freeCLTNormalizedSum`, `ProbabilityTheory.freeCLTNormalizedSum_def`, `ProbabilityTheory.freeCLTNormalizedSum_apply`, `ProbabilityTheory.freeCLTNormalizedSum_zero`, `ProbabilityTheory.tendsto_opValMoment_freeCLT_zero`, `ProbabilityTheory.tendsto_opValMoment_freeCLT_of_even`.
- `ProbabilityTheory.tendsto_opValMoment_freeCLT`, `ProbabilityTheory.tendsto_opValMoment_freeCLT_of_isOpValSemicircular`, `ProbabilityTheory.tendstoOpValMoments_freeCLT_of_isOpValSemicircular`, `ProbabilityTheory.tendsto_opValMoment_freeCLT_of_norm_bdd`.
- `ProbabilityTheory.isFreelyIndependentElementsOver_ofId_iff`, `ProbabilityTheory.freeBernoulliExpectation`, `ProbabilityTheory.freeBernoulliSeq`, `ProbabilityTheory.tendsto_opValMoment_freeCLT_freeBernoulliSeq`.

**Sources**: [Voiculescu 2018](https://doi.org/10.24033/ast.322), *Operations on certain non-commutative operator-valued random variables*; [Speicher 1998](https://doi.org/10.1090/memo/0627), *Combinatorial theory of the free product with amalgamation and operator-valued free probability theory*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*


### Helton–Rashidi Far–Speicher Functional Equation Uniqueness and Asymptotics

`PaperLib.Probability.OperatorFreeProbability.FunctionalEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OperatorFreeProbability/FunctionalEquation.lean) · 5 public theorems · 0 definitions · 688 lines

Uniqueness and large-argument asymptotic boundary behavior for operator-valued maps solving the Helton–Rashidi Far–Speicher quadratic Cauchy functional equation `b * G b = 1 + (D + η (G b)) * G b` on the operator upper half-space `upperHalfSpace B` of a unital C⋆-algebra `B`, where `D : B` is self-adjoint and `η : B →CP B` is completely positive. All declarations are proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.eq_of_opValCauchy_eq_at`, `ProbabilityTheory.eq_of_opValCauchy_eq`, `ProbabilityTheory.eq_of_opValCauchy_eq_smul_one`.
- `ProbabilityTheory.tendsto_mul_opValCauchy_eq_one_of_norm_inv_tendsto_zero`, `ProbabilityTheory.tendsto_smul_one_mul_opValCauchy_eq_one`.

**Sources**: [Helton, Rashidi Far & Speicher 2007](https://doi.org/10.1093/imrn/rnm086), *Operator-valued Semicircular Elements: Solving A Quadratic Matrix Equation with Positivity Constraints*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*


### Operator-Valued Mixed Moments and Uniform Norm Bounds

`PaperLib.Probability.OperatorFreeProbability.MixedMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OperatorFreeProbability/MixedMoments.lean) · 15 public theorems · 9 definitions · 721 lines

Operator-valued mixed moments `opValMixedMoment`, multilinear expansion of moments of partial sums (`opValMoment_sum_range`), singleton-key vanishing for freely independent subalgebras and elements (`IsFreelyIndependentOver.apply_append_cons_eq_zero`, `IsFreelyIndependentElementsOver.opValMixedMoment_eq_zero_of_unique`), flanked operator-valued products (`opValFlankedProd`), and Voiculescu's inductive uniform norm bound (`IsFreelyIndependentElementsOver.exists_norm_opValMixedMoment_le`) under standard Lean axioms.

**Main declarations**

- `opValMixedMoment`, `opValMixedMoment_def`, `opValMixedMoment_const`, `opValMixedMoment_zero`, `opValMixedMoment_one`.
- `opValMoment_smul`, `opValMoment_sum_range`.
- `IsFreelyIndependentOver.apply_append_cons_eq_zero`, `IsFreelyIndependentElementsOver.opValMixedMoment_eq_zero_of_unique`.
- `opValFlankedProd`, `opValFlankedProd_def`, `opValFlankedProd_nil`, `opValFlankedProd_cons`, `flankedListNormProd`, `flankedListNormProd_def`, `flankedListNormProd_nonneg`.
- `exists_norm_opValFlankedProd_le`, `IsFreelyIndependentElementsOver.exists_norm_opValMixedMoment_le`.

**Sources**: [Voiculescu 2018](https://doi.org/10.24033/ast.322), *Operations on certain non-commutative operator-valued random variables*; [Speicher 1998](https://doi.org/10.1090/memo/0627), *Combinatorial theory of the free product with amalgamation and operator-valued free probability theory*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*


### Noncrossing Perfect Matchings and Flanked Semicircular Moment Sums

`PaperLib.Probability.OperatorFreeProbability.NoncrossingPairings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OperatorFreeProbability/NoncrossingPairings.lean) · 35 public theorems · 11 definitions · 1,401 lines

Flags: 1 formalization caveat

Combinatorial bijection from exact-image non-singleton maps `Fin (2 * r) → Fin m` to `TauCeti.PerfectMatching (Fin (2 * r))` (`sum_exact_support_eq_sum_perfectMatching`), gap-insertion and adjacent-pair collapse preserving `Equiv.Perm.IsNoncrossingMatching`, recursive flanked evaluation `evalFlankedPair`, and the noncrossing pair-partition identity `sum_evalFlankedPair_eq_flankedSemicircular` equating `∑ σ, evalFlankedPair η r σ d` to `opValSemicircularMoment` under standard Lean axioms.

**Main declarations**

- `perfectMatchingLeftPts`, `card_perfectMatchingLeftPts`, `perfectMatchingPairProj`, `perfectMatchingPairProj_eq_iff`, `perfectMatchingPairProj_surjective`, `equivFinOfCardEq_symm_perfectMatchingPairProj`, `sum_exact_support_eq_sum_perfectMatching`.
- `insertPairGap`, `insertPairGap_def`, `insertPairGap_val`, `insertPairGap_ne`, `insertPairGap_strictMono`, `removePairGap`, `removePairGap_def`, `insertPairGap_removePairGap`.
- `adjacentPairs`, `mem_adjacentPairs_iff`, `adjacentPairs_nonempty_of_isNoncrossingMatching`, `collapsePair`, `collapsePair_apply`, `insertPairGap_collapsePair`, `collapsePair_val`, `isNoncrossingMatching_collapsePair_iff`.
- `collapseFlankAt`, `collapseFlankAt_def`, `collapseFlankAt_apply`, `collapseFlankAt_apply_lt`, `collapseFlankAt_apply_eq`, `collapseFlankAt_apply_gt`, `evalFlankedPair`, `evalFlankedPair_zero`, `evalFlankedPair_succ`, `evalFlankedPair_of_not_isNoncrossingMatching`, `evalFlankedPair_collapse_any`.
- `flankedSemicircular`, `flankedSemicircular_zero`, `flankedSemicircular_succ`, `flankedSemicircular_eq_opValSemicircularMoment`, `sum_evalFlankedPair_eq_flankedSemicircular`.

**Sources**: [Speicher 1998](https://doi.org/10.1090/memo/0627), *Combinatorial theory of the free product with amalgamation and operator-valued free probability theory*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*


### Operator-Valued Semicircular Elements, Functional Equation, and Scalar Distributions

`PaperLib.Probability.OperatorFreeProbability.Semicircular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OperatorFreeProbability/Semicircular.lean) · 18 public theorems · 4 definitions · 687 lines

Operator-valued semicircular elements over a unital C⋆-algebra `B`, the noncrossing pair-partition recursion `opValSemicircularMoment`, the Helton–Rashidi Far–Speicher Cauchy functional equation `b * G b = 1 + (D + η (G b)) * G b`, scalar pushforward probability distributions, and centered imaginary-axis positivity.

**Main declarations**

- `ProbabilityTheory.opValSemicircularMoment`, `ProbabilityTheory.opValSemicircularMoment_zero`, `ProbabilityTheory.opValSemicircularMoment_one`, `ProbabilityTheory.opValSemicircularMoment_succ`, `ProbabilityTheory.opValSemicircularMoment_of_even`, `ProbabilityTheory.opValSemicircularMoment_two_mul`, `ProbabilityTheory.opValSemicircularMoment_three`.
- `ProbabilityTheory.IsOpValSemicircular`, `ProbabilityTheory.isOpValSemicircular_iff`, `ProbabilityTheory.IsOpValSemicircular.apply_self`, `ProbabilityTheory.IsOpValSemicircular.apply_mul_self`, `ProbabilityTheory.IsOpValSemicircular.centered_moment_two_mul`, `ProbabilityTheory.IsOpValSemicircular.centered_pow_two_mul_add_one`, `ProbabilityTheory.IsOpValSemicircular.mul_opValCauchyTransform_eq`.
- `ProbabilityTheory.existsUnique_scalarDistribution`, `ProbabilityTheory.scalarDistribution`, `ProbabilityTheory.scalarDistribution_def`, `ProbabilityTheory.isProbabilityMeasure_scalarDistribution`, `ProbabilityTheory.cauchyTransform_scalarDistribution`, `ProbabilityTheory.eq_scalarDistribution_of_cauchyTransform`, `ProbabilityTheory.nonneg_im_inv_opValCauchyTransform_sub_of_centered`.

**Sources**: [Speicher 1998](https://doi.org/10.1090/memo/0627), *Combinatorial theory of the free product with amalgamation and operator-valued free probability theory*; [Helton, Rashidi Far & Speicher 2007](https://doi.org/10.1093/imrn/rnm086), *Operator-valued Semicircular Elements: Solving A Quadratic Matrix Equation with Positivity Constraints*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*


