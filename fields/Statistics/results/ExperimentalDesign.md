# Experimental Design

Area `PaperLib.Statistics.ExperimentalDesign` of DeepMind's PaperLib: 4 modules, 207 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `OptimalInformation/KieferWolfowitzOptimality` | 63 | Kiefer–Wolfowitz $D$-Optimality, Atwood Efficiency Bounds, and Fedorov–Wynn Ascent |
| `OrthogonalArrayPlackettBurman/PlackettBurmanOptimality` | 31 | Cheng–Kiefer Universal Optimality of Plackett–Burman Designs |
| `OrthogonalArrayPlackettBurman/RaoOrthogonalArray` | 62 | Orthogonal Array Strength, Rao's General Polynomial Bounds, and Bose-Bush Linear Designs |
| `PukelsheimElfvingADEOpt/PukelsheimElfvingDesign` | 51 | Pukelsheim Matrix Means, Elfving's `c`-Optimality Theorem, and Whittle's Equivalence Theorem |

### Kiefer–Wolfowitz $D$-Optimality, Atwood Efficiency Bounds, and Fedorov–Wynn Ascent

`PaperLib.Statistics.ExperimentalDesign.OptimalInformation.KieferWolfowitzOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExperimentalDesign/OptimalInformation/KieferWolfowitzOptimality.lean) · 63 public theorems · 13 definitions · 1,314 lines

This module develops a unified probability-measure interface for $D$- and $G$-optimal experimental designs under `PaperLib.Statistics.ExperimentalDesign`, built directly on the canonical Fisher information matrix `ProbabilityTheory.designInfoMatrix`, optimality predicates `ProbabilityTheory.IsDOptimalMeasure` and `ProbabilityTheory.IsGOptimalMeasure`, convex combinations `MeasureTheory.ProbabilityMeasure.convexComb`, and matrix log-determinant calculus from `PaperLib.Analysis.Matrix.LogDet`, all verified under standard Lean axioms.

**Main definitions**

- `fisherDesignMatrix`: Bochner-integral Fisher information matrix of a probability measure.
- `predictionVariance`, `maxPredictionVariance`: standardized and worst-case prediction variance.
- `IsDOptimalDesign`, `IsGOptimalDesign`: $D$- and $G$-optimal approximate design predicates, bridged 1:1 to `ProbabilityTheory.IsDOptimalMeasure` and `ProbabilityTheory.IsGOptimalMeasure`.

**Main results**

- `strictConcaveOn_logDet_posDef`, `logDet_fisherDesignMatrix_mix_gt`, `IsDOptimalDesign.fisherDesignMatrix_eq`: strict concavity of `log det` and uniqueness of the optimal Fisher information matrix.
- `hasDerivAt_logDet_fisherDesignMatrix_mix`, `hasDerivAt_logDet_fisherDesignMatrix_dirac`, `fderiv_logDet_fisherDesignMatrix_sub`: directional and Fréchet derivatives of `log det`.
- `kieferWolfowitz_dOptimal_iff_gOptimal`, `kieferWolfowitz_tfae`, `isDOptimalDesign_support_predictionVariance_eq_card`, `exists_isDOptimalDesign_of_compact`: four-way Kiefer–Wolfowitz equivalence, support saturation, and compact existence.
- `logDet_le_card_mul_log_trace_div_card`, `logDet_sub_le_maxPredictionVariance_sub_card`, `logDet_sub_le_card_mul_log_maxPredictionVariance_div_card`, `card_div_maxPredictionVariance_le_dEfficiency`: Atwood and Kiefer–Wolfowitz $D$-efficiency bounds.
- `det_one_sub_smul_add_smul_elemInfoMatrix`, `fedorovWynn_step_det_gt`, `fedorovWynn_step_mix_det_gt`: Fedorov–Wynn rank-one ascent formula and strict improvement.
- `predictionVariance_mulVec`, `maxPredictionVariance_mulVec`, `isDOptimalDesign_mulVec_iff`, `isGOptimalDesign_mulVec_iff`: $\mathrm{GL}(p, \mathbb{R})$-equivariance under invertible linear reparameterizations.

**Literature-linked results**

- *theorem, exact match* — Strict concavity of log-det, uniqueness of the D-optimal information matrix, Kiefer-Wolfowitz equivalence between D-optimality and G-optimality, support variance equality, and finite-support existence on compact design spaces. (7 declarations; Kiefer & Wolfowitz 1960)
- *theorem, exact match* — Atwood log-det suboptimality and D-efficiency lower bounds in terms of maximum prediction variance. (3 declarations; Atwood 1973)
- *theorem, exact match* — Strict determinant increase of the Fedorov-Wynn single-point ascent step. (2 declarations; Wynn 1970)

**Sources**: [Kiefer & Wolfowitz 1960](https://doi.org/10.4153/cjm-1960-030-4), *The Equivalence of Two Extremum Problems*; [Atwood 1973](https://doi.org/10.1214/aos/1176342371), *Sequences Converging to $D$-Optimal Designs of Experiments*; [Wynn 1970](https://doi.org/10.1214/aoms/1177696809), *The Sequential Generation of $D$-Optimum Experimental Designs*; [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*


### Cheng–Kiefer Universal Optimality of Plackett–Burman Designs

`PaperLib.Statistics.ExperimentalDesign.OrthogonalArrayPlackettBurman.PlackettBurmanOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExperimentalDesign/OrthogonalArrayPlackettBurman/PlackettBurmanOptimality.lean) · 31 public theorems · 5 definitions · 661 lines

Exact Cheng–Kiefer universal optimality for two-level orthogonal main-effects and saturated Plackett–Burman designs under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), bridged to strength-`2` orthogonal arrays (`OrthogonalArray.IsStrengthOA`), approximate discrete designs (`ProbabilityTheory.DiscreteDesign`), and Paley / small-order Hadamard constructions.

**Main definitions**

- `twoLevelCodedMatrix`: real `{-1, +1}` coding of a binary array `A : R → C → Fin 2`.
- `twoLevelInterceptDesignMatrix`: intercept-augmented main-effects design matrix with leading all-ones column `none`.
- `IsOrthogonalMainEffectsDesign`: predicate that a `{-1, +1}` matrix satisfies `Xᵀ * X = |R| • 1`.
- `HypercubeDesignSpace`, `empiricalHypercubeDesign`: continuous hypercube design region `[-1, 1]^C` and empirical approximate design induced by matrix rows.

**Main results**

- `isOrthogonalMainEffectsDesign_twoLevelInterceptDesignMatrix`: strength-`2` binary orthogonal arrays yield orthogonal main-effects designs.
- `orthogonalMainEffects_universalPhiOpt`, `orthogonalMainEffects_det_ge`, `orthogonalMainEffects_trace_inv_le`, `orthogonalMainEffects_minEigenvalue_ge`, `orthogonalMainEffects_spectralCond_le`: Cheng–Kiefer universal `Φ`-optimality and Kiefer `D`-, `A`-, `E`-, and `K`-optimality over all `[-1, 1]`-bounded competing designs.
- `orthogonalMainEffects_discreteDesign_opt`: approximate-design `D`- and `A`-optimality on `HypercubeDesignSpace C`.
- `exists_plackettBurman_paley_saturated`, `exists_plackettBurman_saturated_of_le_five`, `plackettBurman_saturatedDesign_universalDOpt`: Paley and small-order `4m` constructions and saturated universal optimality.

**Literature-linked results**

- *theorem, exact match* — Universal Phi_p, D-, A-, E-, and spectral-condition optimality of two-level orthogonal main-effects designs. (5 declarations; Cheng 1980)
- *theorem, exact match* — Existence of saturated Plackett-Burman designs via Paley construction and their universal D-optimality. (2 declarations; Plackett & Burman 1946)

**Sources**: [Plackett & Burman 1946](https://doi.org/10.1093/biomet/33.4.305), *The Design of Optimum Multifactorial Experiments*; [Cheng 1980](https://doi.org/10.1214/aos/1176344963), *Optimality of Some Weighing and $2^n$ Fractional Factorial Designs*; [Kiefer 1985](https://doi.org/10.1007/978-1-4615-6660-1_20), *Construction and Optimality of Generalized Youden Designs*; [de Launey & Flannery 2011](https://doi.org/10.1090/surv/175), *Algebraic Design Theory*


### Orthogonal Array Strength, Rao's General Polynomial Bounds, and Bose-Bush Linear Designs

`PaperLib.Statistics.ExperimentalDesign.OrthogonalArrayPlackettBurman.RaoOrthogonalArray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExperimentalDesign/OrthogonalArrayPlackettBurman/RaoOrthogonalArray.lean) · 62 public theorems · 10 definitions · 1,157 lines

Combinatorial orthogonal array theory and linear fractional factorial designs over finite fields:

1. **Parameterized orthogonal arrays**: `PaperLib.Statistics.ExperimentalDesign.HasOrthogonalArrayParams` packages `OA(N, k, s, t)` on arbitrary finite run, factor, and alphabet types on top of `OrthogonalArray.IsStrengthOA` and `OrthogonalArray.ExistsOA`.
2. **Rao's general polynomial run-size lower bounds**: `raoPolynomialBound k s t`, integer-valued Helmert contrasts `helmertContrast`, product contrast vectors `productContrastVec`, linear independence at even strength `2 * u`, and Rao's general lower bound `rao_orthogonalArray_runSize_lowerBound` for all strengths `t : ℕ`.
3. **Bose-Bush linear designs, resolution, and alias subgroups**: linear designs `linearDesignEval`, confounding alias subgroups `aliasSubgroup`, aliasing equivalence `AreAliased`, resolution via `Mathlib`'s `hammingNorm` (`HasResolutionAtLeast`), Resolution-Strength Duality `isStrengthOA_linearDesignEval_iff_resolution`, systematic generator/check duality, and Rao-saturated projective-ray resolution-III and binary-parity resolution-IV constructions.

**Main definitions**

- `PaperLib.Statistics.ExperimentalDesign.HasOrthogonalArrayParams`: parameterized orthogonal array predicate `OA(N, k, s, t)` on finite carriers `R`, `C`, `α`.
- `PaperLib.Statistics.ExperimentalDesign.raoPolynomialBound`: Rao's general polynomial run-size lower bound $R(k, s, t)$ for even and odd strengths.
- `PaperLib.Statistics.ExperimentalDesign.helmertContrast`, `PaperLib.Statistics.ExperimentalDesign.productContrastVec`: integer-valued Helmert contrast basis on `Fin s` and product contrast vectors on `R`.
- `PaperLib.Statistics.ExperimentalDesign.linearDesignEval`, `PaperLib.Statistics.ExperimentalDesign.aliasSubgroup`, `PaperLib.Statistics.ExperimentalDesign.AreAliased`, `PaperLib.Statistics.ExperimentalDesign.HasResolutionAtLeast`: linear design array, confounding alias subgroup `ker G.mulVecLin`, aliasing relation, and Hamming-weight resolution threshold.
- `PaperLib.Statistics.ExperimentalDesign.systematicGenerator`, `PaperLib.Statistics.ExperimentalDesign.systematicCheckMatrix`: systematic generator `[I_m | K]` and dual parity-check matrix `[-Kᵀ | I_r]`.

**Main results**

- `PaperLib.Statistics.ExperimentalDesign.HasOrthogonalArrayParams.existsOA`: extraction of canonical `OrthogonalArray.ExistsOA N k s t` from `HasOrthogonalArrayParams`.
- `PaperLib.Statistics.ExperimentalDesign.mul_raoPolynomialBound_even_eq_odd`: Pascal identity `s * raoPolynomialBound (k - 1) s (2 * u) = raoPolynomialBound k s (2 * u + 1)`.
- `PaperLib.Statistics.ExperimentalDesign.linearIndependent_productContrastVec`: linear independence of product Helmert contrast vectors of support size at most `u` at strength `2 * u`.
- `PaperLib.Statistics.ExperimentalDesign.rao_orthogonalArray_runSize_lowerBound`: Rao's polynomial run-size lower bound `raoPolynomialBound |C| |α| t ≤ |R|` for every strength `t : ℕ`, with saturated realizations `exists_rao_even_saturated` and `exists_rao_odd_saturated`.
- `PaperLib.Statistics.ExperimentalDesign.areAliased_iff_forall_eval_eq`: equivalence between aliasing and identical linear evaluations across all runs.
- `PaperLib.Statistics.ExperimentalDesign.isStrengthOA_linearDesignEval_iff_resolution`: Resolution-Strength Duality over finite fields (`IsStrengthOA t (linearDesignEval G)` iff `t ≤ |C|` and `HasResolutionAtLeast (t + 1) G`).
- `PaperLib.Statistics.ExperimentalDesign.aliasSubgroup_systematicGenerator_eq_range`: coincidence of `aliasSubgroup (systematicGenerator K)` with the row space of `systematicCheckMatrix K`.
- `PaperLib.Statistics.ExperimentalDesign.exists_boseBush_resolutionThree_saturated`, `PaperLib.Statistics.ExperimentalDesign.exists_binaryParity_resolutionFour_saturated`: Rao-saturated Bose-Bush projective-ray and binary odd-weight parity designs.

**Sources**: MacWilliams & Sloane 1977, *The Theory of Error-Correcting Codes*; Huffman & Pless 2003, *Fundamentals of Error-Correcting Codes*; [de Launey & Flannery 2011](https://doi.org/10.1090/surv/175), *Algebraic Design Theory*


### Pukelsheim Matrix Means, Elfving's `c`-Optimality Theorem, and Whittle's Equivalence Theorem

`PaperLib.Statistics.ExperimentalDesign.PukelsheimElfvingADEOpt.PukelsheimElfvingDesign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExperimentalDesign/PukelsheimElfvingADEOpt/PukelsheimElfvingDesign.lean) · 51 public theorems · 6 definitions · 1,493 lines

Develops the convex-analytic foundations of optimal experimental design in `PaperLib.Statistics.ExperimentalDesign`.

**Main definitions**

- `pukelsheimPhiP`, `minEigenvalue`, `pukelsheimPhiE`, `IsPhiPOptimal`: Pukelsheim matrix means `Φ_p` (`p ∈ ℝ`), `E`-optimality criterion `Φ_{-∞}`, and `Φ_p`-optimal discrete designs.
- `elfvingSet`, `IsCOptimalDesign`: symmetrized convex hull `conv(f(X) ∪ -f(X))` and `c`-optimal discrete designs.

**Main results**

- `pukelsheimPhiP_mono`, `pukelsheimPhiE_mono`, `pukelsheimPhiP_tendsto_zero`, `pukelsheimPhiP_tendsto_atBot`, `pukelsheimPhiP_informationMean_concavity`, `pukelsheimPhiE_concavity`, `exists_isPhiPOptimal_support_card_le`: Loewner monotonicity, limits (`p → 0`, `p → -∞`), concavity for `p ≤ 1`, and Carathéodory support bounds.
- `gauge_elfvingSet_sq_le_inv_quadForm`, `elfvingTheorem_cOptimalDesign_polarNormBoundary`, `exists_isCOptimalDesign_of_compact`, `exists_isCOptimalDesign_support_card_le`: Elfving's geometric characterization of `c`-optimal designs and sharp `≤ |ι|` support reduction.
- `generalEquivalence_frechetDirectional_optimal`, `dOptimality_equivalence_of_generalEquivalence`, `aOptimality_equivalence_of_generalEquivalence`, `tOptimality_equivalence_of_generalEquivalence`: Whittle's directional-derivative general equivalence theorem and `D`-, `A`-, `T`-optimality.

**Literature-linked results**

- *theorem, exact match* — Monotonicity, limit behavior as p -> 0 and p -> -infty, concavity of Phi_p and Phi_E information means, and finite-support Caratheodory bound. (6 declarations; Pukelsheim 2006)
- *theorem, exact match* — Elfving theorem characterizing c-optimal designs via the boundary / gauge of the Elfving set, plus existence and support bound. (4 declarations; Elfving 1952)
- *theorem, exact match* — Whittle general equivalence theorem via Frechet directional derivatives and specializations to D-, A-, and T-optimality. (4 declarations; Whittle 1973)

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Elfving 1952](https://doi.org/10.1214/aoms/1177729442), *Optimum Allocation in Linear Regression Theory*; [Whittle 1973](https://doi.org/10.1111/j.2517-6161.1973.tb00944.x), *Some General Points in the Theory of Optimal Experimental Design*


