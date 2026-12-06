# ENN Real

Area `PaperLib.Data.ENNReal` of DeepMind's PaperLib: 3 modules, 210 public theorems, 24 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChoquetLayerCakeRearrange/ChoquetRearrangement` | 56 | Extended Nonnegative Choquet Integral, Schmeidler Equivalence, and Discrete Rearrangement |
| `StieltjesDaniellUpperInterop/StieltjesWeightENNRealDaniellUpperIntegralBridge` | 67 | Interoperability Between `ℝ≥0∞` Stieltjes Weights, Measure Inversion, and Daniell Upper Integrals |
| `SubadditiveDyadic/DyadicFeketeTonelli` | 87 | Dyadic Truncation, Tonelli Rearrangements, Fekete Limits, and Unit Gauges in `ℝ≥0∞` |

### Extended Nonnegative Choquet Integral, Schmeidler Equivalence, and Discrete Rearrangement

`PaperLib.Data.ENNReal.ChoquetLayerCakeRearrange.ChoquetRearrangement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ENNReal/ChoquetLayerCakeRearrange/ChoquetRearrangement.lean) · 56 public theorems · 11 definitions · 1,361 lines

Unconditional theory of the `ℝ≥0∞`-valued Choquet layer-cake integral and discrete decreasing rearrangement under standard Lean axioms, without continuity or finiteness hypotheses on the capacity.

**Main Results**

- `Data.ChordalCountableChoquet.ennrealChoquetIntegral`: layer-cake Choquet integral and capacity API (`IsMonotoneCapacity`, `IsSubmodularCapacity`, homogeneity, constant additivity).
- `Data.ChordalCountableChoquet.ennrealChoquetIntegral_eq_lintegral_upperQuantile` and `Data.ChordalCountableChoquet.ennrealChoquetIntegral_add_of_comonotonic`: upper-quantile representation and comonotonic additivity for arbitrary monotone capacities.
- `Data.ChordalCountableChoquet.choquetIntegral_subadditive_iff_submodular`: Schmeidler's subadditivity–submodularity equivalence via dyadic `ε`-shift approximation.
- `Data.ChordalCountableChoquet.ennreal_decreasingRearrangement_hardyLittlewood`: discrete Hardy–Littlewood rearrangement inequality for arbitrary `ι : Type u`.
- Concrete non-vacuity and sharpness witnesses on `Bool`, `ℕ`, and `Fin 3`.

**Sources**: [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*; [Schmeidler 1986](https://doi.org/10.1090/s0002-9939-1986-0835875-8), *Integral Representation Without Additivity*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; Rudin 1987, *Real and Complex Analysis*


### Interoperability Between `ℝ≥0∞` Stieltjes Weights, Measure Inversion, and Daniell Upper Integrals

`PaperLib.Data.ENNReal.StieltjesDaniellUpperInterop.StieltjesWeightENNRealDaniellUpperIntegralBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ENNReal/StieltjesDaniellUpperInterop/StieltjesWeightENNRealDaniellUpperIntegralBridge.lean) · 67 public theorems · 5 definitions · 933 lines

This module bridges the `ℝ`-valued Stieltjes representation theory of positive measures on `ℝ≥0`, the `ℝ≥0∞`-valued Lebesgue integral `∫⁻`, and the `EReal`-valued Daniell upper-function calculus `(IsUpperFunction, DaniellIntegral.upperElemIntegral)`.

**Main declarations**

- `Analysis.StieltjesDaniellInterop.ennrealStieltjesWeight`, `Analysis.StieltjesDaniellInterop.ennrealStieltjesKernel`: the `ℝ≥0∞`-valued Stieltjes weight `(1 + x)⁻¹` and kernel `(t + x)⁻¹`, together with `ENNReal.ofReal` identities, monotonicity, measurability, `Integrable` vs. `∫⁻ < ⊤` characterizations, and `stieltjesInversion` invariance.
- `Analysis.StieltjesDaniellInterop.isUpperFunction_finset_sum`, `Analysis.StieltjesDaniellInterop.isUpperFunction_finset_sup'`, `Analysis.StieltjesDaniellInterop.isUpperFunction_finset_inf'`, `Analysis.StieltjesDaniellInterop.upperElemIntegral_conical_comb`, `Analysis.StieltjesDaniellInterop.isUpperFunction_toENNReal_coe`, `Analysis.StieltjesDaniellInterop.isUpperFunction_positiveCone_lattice_simp`: positive-cone, finite-lattice, `toENNReal`, and modularity calculus for Daniell upper functions.
- `Analysis.StieltjesDaniellInterop.stieltjesRadialCutoff`, `Analysis.StieltjesDaniellInterop.stieltjesWeightApprox`, `Analysis.StieltjesDaniellInterop.stieltjesKernelApprox`, `Analysis.StieltjesDaniellInterop.stieltjesWeight_isUpperFunction_continuous`, `Analysis.StieltjesDaniellInterop.ennrealInv_isUpperFunction_continuous`, `Analysis.StieltjesDaniellInterop.stieltjesWeight_monotoneApprox_isUpperFunction`: compactly supported continuous and shifted-kernel monotone approximations realizing both the Stieltjes weight and the singular kernel `x ↦ x⁻¹` as Daniell upper functions whose `upperElemIntegral` under `bochnerDaniellIntegral μ` equals their `ℝ≥0∞` Lebesgue integral coerced to `EReal`.
- `Analysis.StieltjesDaniellInterop.lintegral_stieltjesInversion_monotone_conv`, `Analysis.StieltjesDaniellInterop.lintegral_stieltjesInversion_radial_ball_truncation`, `Analysis.StieltjesDaniellInterop.lintegral_stieltjesInversion_annular_truncation`, `Analysis.StieltjesDaniellInterop.lintegral_stieltjesInversion_level_truncation`: monotone convergence, radial ball truncation, self-dual annular truncation, and vertical level truncation under `MeasureTheory.Measure.stieltjesInversion`.
- `Analysis.StieltjesDaniellInterop.diracPointMass_stieltjes_witness`, `Analysis.StieltjesDaniellInterop.diracPointMass_concrete_witness`: symbolic and concrete unconditional Dirac point-mass witnesses linking `TauCeti.RepresentsStieltjes`, `stieltjesInversion`, `∫⁻`, and `(bochnerDaniellIntegral μ).upperElemIntegral`.

**Sources**: [Daniell 1918](https://doi.org/10.2307/1967495), *A General Form of Integral*; Rudin 1987, *Real and Complex Analysis*; [Folland 1984](https://openalex.org/W1582706191), *Real Analysis: Modern Techniques and Their Applications*


### Dyadic Truncation, Tonelli Rearrangements, Fekete Limits, and Unit Gauges in `ℝ≥0∞`

`PaperLib.Data.ENNReal.SubadditiveDyadic.DyadicFeketeTonelli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ENNReal/SubadditiveDyadic/DyadicFeketeTonelli.lean) · 87 public theorems · 8 definitions · 1,316 lines

This module develops four core tools for extended nonnegative real analysis (`ℝ≥0∞`) under standard Lean axioms:

1. **Sombrero / dyadic finite-range step truncation** (`ennrealDyadicTrunc` and `ennrealDyadicSimpleFunc`): finite-range monotone dyadic approximations `x ↦ min (2 ^ n) (⌊2 ^ n * x⌋ / 2 ^ n)` (sending `⊤ ↦ 2 ^ n`), explicit error bounds, the supremum identity `⨆ n, ennrealDyadicTrunc n x = x`, convergence to `𝓝 x`, and agreement in supremum and Lebesgue integral with `MeasureTheory.SimpleFunc.eapprox`.
2. **Unconditional Tonelli and Cauchy-diagonal `tsum` rearrangements** (`ennrealDoubleTsum_diagonal_tonelli`, `ennrealDoubleTsum_comm`, `ennrealDoubleTsum_prod`, `ennrealTsum_sigma`, `ennrealTsum_fiberwise`, `ennrealTsum_mul_tsum_cauchy`): order-free rearrangement identities for `ℝ≥0∞`-valued series and Cauchy products.
3. **Extended Fekete and de Bruijn–Erdős subadditive limits, discrete Fatou, monotone `tsum`, and reverse Fatou** (`ennrealSubadditive_feketeLimit`, `isENNRealDeBruijnErdosSubadditive_feketeLimit`, `ennrealQuasiSubadditive_feketeLimit`, `ennrealTsum_iSup_of_monotone`, `ennrealTsum_liminf_le_liminf_tsum`, `ennrealLimsup_tsum_le_tsum_limsup`, `ennrealTsum_tendsto_of_dominated`): bridging `PaperLib.Analysis.Subadditive.DeBruijnErdos`, `PaperLib.Analysis.Subadditive.PositiveFekete`, and `PaperLib.Data.EReal.ENNReal` to handle both eventually finite and identically infinite subadditive sequences in `ℝ≥0∞`.
4. **Unit gauge transformation** (`ennrealUnitGauge`, `ennrealUnitGaugeOrderIso`, `ennrealUnitGaugeHomeomorph`): the bounded subadditive order-isomorphism and homeomorphism `x ↦ x / (1 + x)` (with `⊤ ↦ 1`) from `ℝ≥0∞` onto `Set.Icc (0 : ℝ≥0∞) 1`, preserving quasimetric and pseudometric triangle inequalities.

**Public declarations** (extracted from source; the module docstring lists none)

`ennrealDyadicTrunc`, `ennrealDyadicTrunc_def`, `ennrealDyadicTrunc_top`, `ennrealDyadicTrunc_coe`, `ennrealDyadicTrunc_zero`, `ennrealDyadicTrunc_le_two_pow`, `ennrealDyadicTrunc_lt_top`, `ennrealDyadicTrunc_ne_top`, `ennrealDyadicTrunc_le_self`, `ennrealDyadicTrunc_le_min`, `ennrealDyadicTrunc_eq_of_le_two_pow`, `ennrealDyadicTrunc_eq_two_pow_of_le`, `ennrealDyadicTrunc_mono_left`, `ennrealDyadicTrunc_mono_right`, `ennrealDyadicTrunc_error_le`, `ennrealDyadicTrunc_sub_le`, `ennrealDyadicTrunc_finite_range`, `ennrealDyadicTrunc_measurable`, `ennrealDyadicTrunc_monotone_iSup`, `ennrealDyadicTrunc_tendsto`, `ennrealDyadicSimpleFunc`, `ennrealDyadicSimpleFunc_apply`, `ennrealDyadicSimpleFunc_mono`, `ennrealDyadicSimpleFunc_le`, `ennrealDyadicSimpleFunc_iSup_eq`, `ennrealDyadicSimpleFunc_iSup_eq_eapprox`, `ennrealDyadicSimpleFunc_lintegral_iSup`, `ennrealDoubleTsum_comm`, `ennrealDoubleTsum_prod`, `ennrealTsum_sigma`, `ennrealTsum_fiberwise`, `ennrealDoubleTsum_diagonal_tonelli`, `ennrealDoubleTsum_antidiagonal_tonelli`, `ennrealTsum_mul_tsum`, `ennrealTsum_mul_tsum_cauchy`, `IsENNRealDeBruijnErdosSubadditive`, `isENNRealDeBruijnErdosSubadditive_def`, `isENNRealDeBruijnErdosSubadditive_iff`, `isENNRealDeBruijnErdosSubadditive_of_posSubadditive`, `isENNRealDeBruijnErdosSubadditive_of_subadditive` …

**Sources**: [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*; [de Bruijn & Erdős 1952](https://doi.org/10.1016/s1385-7258(52)50021-0), *Some linear and some quadratic recursion formulas. II*; Rudin 1987, *Real and Complex Analysis*; [Folland 1984](https://openalex.org/W1582706191), *Real Analysis: Modern Techniques and Their Applications*


