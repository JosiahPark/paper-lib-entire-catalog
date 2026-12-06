# Adelic Curve

Area `PaperLib.NumberTheory.AdelicCurve` of DeepMind's PaperLib: 2 modules, 93 public theorems, 19 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 62 | Adelic Curves, Ostrowski Splitting, and the Integral Liouville Inequality |
| `DysonApproximation` | 31 | Adelic Dyson Approximation Theorem (Dolce–Zucconi) |

### Adelic Curves, Ostrowski Splitting, and the Integral Liouville Inequality

`PaperLib.NumberTheory.AdelicCurve.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicCurve/Basic.lean) · 62 public theorems · 13 definitions · 976 lines

This module introduces the Chen–Moriwaki axiomatization of an **adelic curve** `AdelicCurve K Ω` over a field `K` (`def:ac-adelic-curve`), develops the canonical splitting into archimedean and nonarchimedean places together with the Ostrowski exponent and power triangle inequality (`thm:ac-ostrowski-splitting`), defines logarithmic and multiplicative heights, properness, normalization, and Northcott's finiteness property, proves the **integral Liouville inequality** (`thm:ac-integral-liouville`), and constructs the two canonical examples: algebraic number fields `NumberField.adelicCurve` and rational function fields `RatFunc.adelicCurve` (`prop:ac-canonical-examples`).

**Main declarations**

- `AdelicCurve`: measure space `Ω` equipped with a measurable, log-integrable family of real-valued absolute values `Ω → AbsoluteValue K ℝ`.
- `AdelicCurve.archSet`, `AdelicCurve.nonarchSet`, `AdelicCurve.archExponent`: archimedean and nonarchimedean place decomposition and normalized archimedean exponent `ω ↦ Real.posLog (X.absVal ω 2) / Real.log 2`.
- `AbsoluteValue.exists_ringHom_complex_apply_eq_norm_rpow`, `AbsoluteValue.rpow_add_le_of_one_lt_apply_two`, `AdelicCurve.apply_sub_le_two_rpow_mul_max`: Ostrowski embedding into `ℂ`, concave-power triangle inequality, and unified difference bound `X.absVal ω (x - y) ≤ (2 : ℝ) ^ X.archExponent ω * max (X.absVal ω x) (X.absVal ω y)`.
- `AdelicCurve.IsProper`, `AdelicCurve.logHeight`, `AdelicCurve.mulHeight`, `AdelicCurve.IsNormalized`, `AdelicCurve.HasNorthcott`: properness (product formula), logarithmic and multiplicative heights, normalization at `2`, and Northcott property.
- `AdelicCurve.integral_log_sub_ge_of_isProper`, `AdelicCurve.integral_log_sub_ge`, `AdelicCurve.setIntegral_neg_log_sub_le`: integral Liouville inequalities on arbitrary measurable subsets `U : Set Ω`.
- `NumberField.adelicCurve`, `NumberField.isProper_adelicCurve`, `NumberField.logHeight_adelicCurve_eq`, `NumberField.isNormalized_adelicCurve`, `NumberField.hasNorthcott_adelicCurve`, `NumberField.adelicCurve_rat_measure_apply`: canonical normalized adelic curve of a number field `K` (and unit-weight counting measure on `ℚ`).
- `RatFunc.adelicCurve`, `RatFunc.isProper_adelicCurve`, `RatFunc.archSet_adelicCurve_eq_empty`, `RatFunc.logHeight_adelicCurve_eq`, `RatFunc.isNormalized_adelicCurve`, `RatFunc.not_hasNorthcott_adelicCurve_rat`: canonical function-field adelic curve on `RatFunc k`.

**Literature-linked results**

- *theorem, close match* — Proves product-formula identities, scaling invariance and functoriality of adelic heights, the integral Liouville inequality, and properness, normalization, and Northcott properties for number-field and function-field adelic curves. (69 declarations; Artin & Whaples 1945; Ostrowski 1916)

**Sources**: [Chen & Moriwaki 2020](https://doi.org/10.1007/978-981-15-1728-0), *Arakelov Geometry over Adelic Curves*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Artin & Whaples 1945](https://doi.org/10.1090/s0002-9904-1945-08383-9), *Axiomatic characterization of fields by the product formula for valuations*; [Ostrowski 1916](https://doi.org/10.1007/bf02422947), *Über einige Lösungen der Funktionalgleichung ψ(x)·ψ(x)=ψ(xy)*


### Adelic Dyson Approximation Theorem (Dolce–Zucconi)

`PaperLib.NumberTheory.AdelicCurve.DysonApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicCurve/DysonApproximation.lean) · 31 public theorems · 6 definitions · 843 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems · 2 formalization caveats

This module formalizes the approximation-matrix height scales, the `h`-gap property, and the partitioned column-bounding condition on an `AdelicCurve K Ω` (`def:ac-hgap-bounding`), declares the Dolce–Zucconi adelic Dyson approximation theorem as a canonical `PaperLib` `megatheorem` (`thm:ac-dyson-approximation`), derives its uniform single-set specialization as a `@[megatheorem_corollary]` (`cor:ac-dyson-uniform`), and establishes three unmarked results under standard Lean axioms (`prop:ac-dyson-base-sharpness`): the empty-partition base case, an explicit `2`-adic rational power-tower witness at the minimal integer dimension `N = 306` (`n = 1`), and an explicit normalized Northcott non-proper adelic curve on `ℚ` demonstrating that properness is indispensable.

**Megatheorems (literature results taken as axioms)**

- `integral_le_of_hasHGap_of_isColumnBounding` — Adelic Dyson approximation theorem [Dolce 2025; Dyson 1947; Bombieri 1982; Roth 1955]

**Main declarations**

- `AdelicCurve.HasComponentwiseDistinctRows`, `AdelicCurve.hasComponentwiseDistinctRows_def`, `AdelicCurve.hasComponentwiseDistinctRows_iff`: within each column `j : Fin N`, the entries `α 0 j, …, α (n - 1) j` are pairwise distinct and distinct from `β j`.
- `AdelicCurve.boxRho`, `AdelicCurve.boxRho_def`, `AdelicCurve.sixteen_le_boxRho`, `AdelicCurve.one_lt_boxRho`, `AdelicCurve.boxRho_pos`, `AdelicCurve.log_boxRho_pos`, `AdelicCurve.log_boxRho_eq`, `AdelicCurve.boxRho_zero_left`, `AdelicCurve.boxRho_zero_right`, `AdelicCurve.boxRho_neg_left`, `AdelicCurve.boxRho_neg_right`: primary height scale `ρ_j` and its positivity, logarithmic, and algebraic API.
- `AdelicCurve.boxRho'`, `AdelicCurve.boxRho'_def`, `AdelicCurve.four_le_boxRho'`, `AdelicCurve.one_lt_boxRho'`, `AdelicCurve.boxRho'_pos`, `AdelicCurve.log_boxRho'_pos`, `AdelicCurve.log_boxRho'_eq`, `AdelicCurve.boxRho'_zero_left`, `AdelicCurve.boxRho'_zero_right`, `AdelicCurve.boxRho'_neg_left`, `AdelicCurve.boxRho'_neg_right`: secondary height scale `ρ'_j` and its positivity, logarithmic, and algebraic API.
- `AdelicCurve.HasHGap`, `AdelicCurve.hasHGap_def`, `AdelicCurve.hasHGap_iff`: rapid height-growth condition `log ρ_j / log ρ'_{j+1} < 1 / (4 n N^2 N!)` across consecutive columns.
- `AdelicCurve.IsColumnBounding`, `AdelicCurve.isColumnBounding_def`, `AdelicCurve.isColumnBounding_iff`, `AdelicCurve.IsColumnBounding.absVal_sub_le_one`: measurable pairwise-disjoint partition `S : Fin n → Set Ω` and integrable nonnegative exponent `θ : Ω → ℝ` bounded columnwise by `-log |α_{h,j} - β_j|_ω / log ρ_j`.
- `AdelicCurve.integral_le_of_hasHGap_of_isColumnBounding`: canonical `megatheorem` for the Dolce–Zucconi (2023) adelic Dyson approximation inequality `∫ ω in ⋃ h, S h, θ ω ∂X.measure < 2 + 7 * √(log (2 n)) / √N`.
- `AdelicCurve.integral_le_of_uniform_columnBounding`: `@[megatheorem_corollary]` specialization when the column-bounding estimate holds uniformly across all `h : Fin n` on a measurable `U`.
- `AdelicCurve.integral_eq_zero_of_isColumnBounding_empty`, `AdelicCurve.integral_le_of_hasHGap_of_isColumnBounding_rat_two_adic`, `AdelicCurve.not_integral_le_of_not_isProper`: unmarked base-case verifications and properness sharpness counterexample proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — States the axiomatized adelic Dyson-type Diophantine approximation inequality (`AdelicCurve.integral_le_of_hasHGap_of_isColumnBounding`) bounding the weighted integral over places of truncated logarithmic proximity to algebraic targets under an h-gap and column-bounding height growth hypothesis. (1 declaration; Dolce 2025; Dyson 1947; Bombieri 1982; Roth 1955)
- *theorem, close match* — Establishes monotonicity, measurability, integrability, and height comparison bounds for Dyson-type Diophantine approximation configurations over proper adelic curves. (31 declarations; Dolce 2025; Dyson 1947; Bombieri 1982)

**Sources**: [Chen & Moriwaki 2020](https://doi.org/10.1007/978-981-15-1728-0), *Arakelov Geometry over Adelic Curves*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Dolce 2025](https://doi.org/10.5802/jtnb.1316), *A note on some Diophantine inequalities over adelic curves*; [Dyson 1947](https://doi.org/10.1007/bf02404697), *The approximation to algebraic numbers by rationals*; [Bombieri 1982](https://doi.org/10.1007/bf02392731), *On the Thue-Siegel-Dyson theorem*; [Roth 1955](https://doi.org/10.1112/s0025579300000644), *Rational approximations to algebraic numbers*


