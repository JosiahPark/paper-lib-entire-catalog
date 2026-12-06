# Class Field Hecke — StarkLagarias – WeakJacobiTheta

Area `PaperLib.NumberTheory.ClassFieldHecke` of DeepMind's PaperLib: 229 modules, 4,162 public theorems, 1,214 definitions. This file is part 3 of 3 (23 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `StarkLagarias/AbelianCharacterAverage` | 37 | Character-Averaged Explicit Formula and Quadratic Zero Identification on Abelian Extensions |
| `StarkLagarias/ArchimedeanDigammaPositivity` | 55 | Archimedean Digamma Negativity and Stark's Hadamard Positivity Inequality |
| `StarkLagarias/DeuringClassReduction` | 62 | Deuring's Cyclic Fixed-Field Reduction and Frobenius Fiber Multiplicity |
| `StarkLagarias/EffectiveBrauerLower` | 29 | Effective Stark Residue Lower Bounds, Galois Towers, and Unramified Sharpness |
| `StarkLagarias/EffectiveChebotarevBounds` | 19 | Signed Smoothed Chebotarev Bounds, Quantitative Prime Counts, and Quadratic Bias |
| `StarkLagarias/LogIntegralAbel` | 52 | Offset Logarithmic Integrals and Abel Summation by Parts for Prime Counting |
| `StarkLagarias/MellinWindowBracketing` | 52 | Lagarias–Odlyzko Mellin Window Bracketing, Pair-Weight Shells, and Parameter Balancing |
| `StarkLagarias/QuadraticSubfieldDescent` | 37 | Quadratic Subfield Descent, Discriminant Towers, and Aramata–Brauer Monotonicity |
| `StarkLagarias/StarkResidueTower` | 35 | Hecke–Dedekind Analytic Envelopes and Quadratic Subfield Zero-Gap Tower Scaling |
| `StarkLagarias/ZeroFreeWidth` | 48 | Stark Single-Point Hadamard Zero-Free Width, Minkowski Bounds, and Zero Repulsion |
| `StarkLagarias/ZetaExplicitFormula` | 34 | Smoothed Explicit Formula and Exceptional-Zero Isolation for Dedekind Zeta Functions |
| `StarkZeroBound` | 5 | Uniqueness and Simplicity of Real Zeros of Dedekind Zeta Functions Near `s = 1` |
| `SupersingularMass` | 7 | Supersingular Mass Formulas, Odd-Degree Trace-Zero Structure, and Small-Prime Counts |
| `TatuzawaBound` | 8 | Explicit Effective Tatuzawa One-Exception Lower Bound for Quadratic $L(1, \chi_D)$ |
| `VariableShortEuler` | 5 | Short Euler Products and Upper Bounds Near `s = 1` Under Variable Zero-Free Boxes |
| `VariableZeroDensity` | 20 | Variable-Width Zero-Density Bounds and Euler-Product Bridges Near `s = 1` |
| `VeluPointMap` | 24 | Pointwise Vélu Formulas, 5×5 Curve Lifting, and Reduction Helpers |
| `VeluReduction` | 2 | Good Reduction of Prime-to-`p` CM Endomorphisms via Vélu Quotients |
| `WeakJacobiEquiv` | 10 | Eichler–Zagier Isomorphism and Dimension Formula for Weak Jacobi Forms |
| `WeakJacobiForm` | 29 | Weak Jacobi Forms and the Eichler–Zagier Generators |
| `WeakJacobiGenerators` | 6 | Explicit Coefficients and Eichler–Zagier Monomial Map for Weak Jacobi Generators |
| `WeakJacobiStructure` | 5 | Fourier Symmetries, Polar Injectivity, and Dimension Formula for Weak Jacobi Forms |
| `WeakJacobiTheta` | 30 | Eichler–Zagier Weak Jacobi Theta Generators $\varphi_{-2, 1}$ and $\varphi_{0, 1}$ |

### Character-Averaged Explicit Formula and Quadratic Zero Identification on Abelian Extensions

`PaperLib.NumberTheory.ClassFieldHecke.StarkLagarias.AbelianCharacterAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkLagarias/AbelianCharacterAverage.lean) · 37 public theorems · 7 definitions · 1,210 lines

For a finite abelian Galois extension `L / E` of number fields, following J. C. Lagarias and A. M. Odlyzko (1977), *Effective versions of the Chebotarev density theorem*, in *Algebraic Number Fields* (Durham Symposium), Academic Press, pp. 409–464, §§6–7, and H. M. Stark (1974), *Some effective cases of the Brauer–Siegel theorem*, Invent. Math. 23, pp. 135–152, this module constructs:

1. **Smoothed and Chebyshev Frobenius prime sums** (`\label{def:cfh-lo-abelian-prime-sums}`, `\label{lem:cfh-lo-abelian-smoothed-bridge}`): `loAbelian_conjClasses_mk_eq_iff`, `loAbelian_norm_monoidHom_eq_one`, `loAbelian_norm_inv_monoidHom_eq_one`, `loAbelianDegOnePrimeFinset`, `loAbelianFrobeniusPrimeFinset`, `loAbelianFrobeniusSmoothedSum`, `loAbelianFrobeniusChebyshevSum`, the bridges `loAbelian_frobeniusSmoothedSum_le_chebyshevSum` and `loAbelian_chebyshevSum_le_card_mul_log`, and the concrete rational prime `(2)` witness `loAbelian_frobeniusChebyshevSum_rat_two_pos`.
2. **Character-averaged explicit formula and Dedekind zeta zero-sum dominance** (`\label{def:cfh-lo-abelian-remainder}`, `\label{prop:cfh-lo-abelian-char-avg}`): `loAbelianConductorBound`, `loAbelianCharAvgZeroSum`, `loAbelianExplicitRemainder`, `loAbelian_charAvg_pole_eq` (exact main term `1 / [L : E]`), `loAbelian_norm_charAvgZeroSum_le`, and `loAbelian_smoothedSum_sub_charAvg_le`.
3. **Unique quadratic character identification of a simple real zero** (`\label{thm:cfh-lo-abelian-quadratic-char}`): `loAbelian_existsUnique_artinChar_of_simple_real_zero`, `loAbelian_quadratic_of_unique_artinChar_real_zero` (`χ₀² = 1` and `χ₀(σ) ∈ {1, -1}`), `loAbelian_heckeZeroMult_rat_ofReal_eq_zero`, and `loAbelian_nontrivial_quadratic_over_rat_of_simple_real_zero`.

**Public declarations** (extracted from source; the module docstring lists none)

`loAbelian_conjClasses_mk_eq_iff`, `loAbelian_norm_monoidHom_eq_one`, `loAbelian_norm_inv_monoidHom_eq_one`, `loAbelianDegOnePrimeFinset`, `loAbelian_mem_degOnePrimeFinset`, `loAbelian_degOnePrimeFinset_zero`, `loAbelian_degOnePrimeFinset_one`, `loAbelian_degOnePrimeFinset_mono`, `loAbelianFrobeniusPrimeFinset`, `loAbelian_mem_frobeniusPrimeFinset`, `loAbelian_frobeniusPrimeFinset_zero`, `loAbelian_frobeniusPrimeFinset_one`, `loAbelian_frobeniusPrimeFinset_mono`, `loAbelianFrobeniusSmoothedSum`, `loAbelian_frobeniusSmoothedSum_def`, `loAbelianFrobeniusChebyshevSum`, `loAbelian_frobeniusChebyshevSum_def`, `loAbelian_frobeniusChebyshevSum_zero`, `loAbelian_frobeniusChebyshevSum_one`, `loAbelian_frobeniusChebyshevSum_nonneg`, `loAbelian_frobeniusChebyshevSum_mono`, `loAbelian_frobeniusSmoothedSum_nonneg`, `loAbelian_frobeniusSmoothedSum_le_chebyshevSum`, `loAbelian_chebyshevSum_le_card_mul_log`, `loAbelian_frobeniusChebyshevSum_rat_two_pos`, `loAbelianConductorBound`, `loAbelian_conductorBound_def`, `loAbelian_conductorBound_rat`, `loAbelian_two_le_conductorBound`, `loAbelian_logConductorHeight_le_conductorBound`, `loAbelianCharAvgZeroSum`, `loAbelian_charAvgZeroSum_def`, `loAbelianExplicitRemainder`, `loAbelian_explicitRemainder_def`, `loAbelian_explicitRemainder_pos`, `loAbelian_charAvg_pole_eq`, `loAbelian_charAvgZeroSum_eq_tsum`, `loAbelian_summable_and_norm_charZeroTerm`, `loAbelian_norm_charAvgZeroSum_le`, `loAbelian_smoothedSum_sub_charAvg_le` …

**Sources**: [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*; [Balog & Ono 2001](https://doi.org/10.1006/jnth.2001.2694), *The Chebotarev Density Theorem in Short Intervals and Some Questions of Serre*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Janusz 1995](https://doi.org/10.1090/gsm/007), *Algebraic Number Fields*


### Archimedean Digamma Negativity and Stark's Hadamard Positivity Inequality

`PaperLib.NumberTheory.ClassFieldHecke.StarkLagarias.ArchimedeanDigammaPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkLagarias/ArchimedeanDigammaPositivity.lean) · 55 public theorems · 2 definitions · 1,191 lines

For an algebraic number field `L` of degree `[L : ℚ] = r₁ + 2 * r₂` and absolute discriminant `|d_L|`, this module establishes the analytic continuation bridge between `dedekindZetaCont L`, `dedekindZetaMulSubOne L`, and the principal primitive Hecke `L`-function `heckeL (1 : PrimitiveRayClassCharacter L)`, proves strict negativity of the archimedean Gamma-plus-pole logarithmic derivative `1 / σ + Re(γ_1'/γ_1(σ)) < 0` for `σ ∈ (1, 2]` when `1 < [L : ℚ]`, and deduces Stark's exact Hadamard positivity inequality (H. M. Stark, *Invent. Math.* 23 (1974), Lemma 3, pp. 139–140) unconditionally under standard Lean axioms.

**Main definitions**

- `NumberField.StarkLagarias.starkDigammaArchimedeanSum`: the signature-weighted archimedean logarithmic derivative `r₁ * Re(Γ_ℝ'/Γ_ℝ(σ)) + r₂ * Re(Γ_ℂ'/Γ_ℂ(σ))`.
- `NumberField.StarkLagarias.starkDigammaTestPoint`: Stark's discriminant-scaled real-axis test point `1 + c / log |d_L|`.

**Main results**

- `NumberField.StarkLagarias.starkDigamma_dedekindZetaCont_eq_heckeL_one`, `NumberField.StarkLagarias.starkDigamma_dedekindZetaMulSubOne_eq_sub_one_mul_heckeL`, `NumberField.StarkLagarias.starkDigamma_meromorphicOrderAt_dedekindZetaMulSubOne`: exact analytic continuation and critical-strip vanishing-order bridge.
- `NumberField.StarkLagarias.starkDigamma_infinitePart_conductor_one`, `NumberField.StarkLagarias.starkDigamma_re_logDeriv_GammaR_lt_neg_three_quarters`, `NumberField.StarkLagarias.starkDigamma_re_logDeriv_GammaC_lt_neg_one`, `NumberField.StarkLagarias.starkDigamma_inv_add_re_logDeriv_heckeGammaFactor_neg`: sharp digamma upper bounds on `(0, 2]` and strict archimedean-pole negativity on `(1, 2]`.
- `NumberField.StarkLagarias.starkDigamma_re_inv_ofReal_sub`, `NumberField.StarkLagarias.starkDigamma_tsum_heckeZeroMult_lt`, `NumberField.StarkLagarias.starkDigamma_sum_finset_heckeZeroMult_lt`, `NumberField.StarkLagarias.starkDigamma_tsum_at_testPoint_lt`: Hadamard kernel identity, Stark's Hadamard positivity inequality, and evaluation at `σ_L(c) = 1 + c / log |d_L|`.
- `NumberField.StarkLagarias.starkDigamma_gaussianRat_hadamard_lt`, `NumberField.StarkLagarias.starkDigamma_sqrtTwoRat_hadamard_lt`, `NumberField.StarkLagarias.starkDigamma_archimedean_pos_at_eight`, `NumberField.StarkLagarias.starkDigamma_rat_degree_one_obstruction`: concrete imaginary and real quadratic witnesses and boundary sharpness counterexamples.

**Sources**: [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Louboutin 2000](https://doi.org/10.1006/jnth.2000.2545), *Explicit Bounds for Residues of Dedekind Zeta Functions, Values of L-Functions at s=1, and Relative Class Numbers*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*


### Deuring's Cyclic Fixed-Field Reduction and Frobenius Fiber Multiplicity

`PaperLib.NumberTheory.ClassFieldHecke.StarkLagarias.DeuringClassReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkLagarias/DeuringClassReduction.lean) · 62 public theorems · 9 definitions · 1,384 lines

Formalizes Deuring's cyclic reduction (M. Deuring 1935; J. C. Lagarias and A. M. Odlyzko 1977, *Algebraic Number Fields*, Durham Symposium, Academic Press, §3 Lemma 3.1 and §4) from finite Galois extensions `L / K` to cyclic abelian extensions `L / L^⟨g⟩` (`\label{sec:lo-deuring-reduction}`):

- `\label{def:lo-deuring-fiber-mult}`, `\label{lem:lo-deuring-orbit-stabilizer}`, `\label{thm:lo-deuring-coset-fiber}`: `loDeuringFiberMult`, `loDeuringCosetFiber`, `loDeuring_mem_cosetFiber_mk`, `loDeuring_fiberMult_one`, `loDeuring_zpowers_le_centralizer`, `loDeuring_card_zpowers_dvd_centralizer`, `loDeuring_card_centralizer_eq_stabilizer`, `loDeuring_conjClass_ncard_mul_centralizer`, `loDeuring_fiberMult_pos`, `loDeuring_fiberMult_mul_card_zpowers`, `loDeuring_index_zpowers_eq`, `loDeuring_index_div_conjClass_eq_fiberMult`, `loDeuring_conjClass_density_eq`, `loDeuring_conjClass_density_div_fiberMult`, `loDeuring_conjClass_density_ratio_eq`, `loDeuring_cosetFiber_eq_empty_of_notMem`, `loDeuring_cosetFiber_ncard_eq`, `loDeuring_cosetFiber_self_ncard`.
- `\label{def:lo-deuring-subset-char-weight}`, `\label{thm:lo-deuring-abelian-orthogonality}`, `\label{cor:lo-deuring-galois-orthogonality}`: `loDeuringSubsetCharWeight`, `loDeuring_norm_char_apply`, `loDeuring_norm_char_inv_apply`, `loDeuring_subsetCharWeight_one`, `loDeuring_subsetCharWeight_singleton`, `loDeuring_card_dual_eq`, `loDeuring_sum_char_orthogonality`, `loDeuring_char_indicator_eq`, `loDeuring_subsetCharWeight_div_card_one`, `loDeuring_norm_subsetCharWeight_le`, `loDeuring_subset_indicator_eq`, `loDeuring_galois_char_indicator_eq`, `loDeuring_galois_artin_indicator_of_unramified`.
- `\label{prop:lo-deuring-fixed-field-invariants}`, `\label{thm:lo-deuring-frobenius-pushforward}`: `loDeuring_isAbelianGalois_fixedField`, `loDeuring_isCyclic_galois_fixedField`, `loDeuring_finrank_fixedField_eq`, `loDeuring_finrank_fixedField_eq_orderOf`, `loDeuring_finrank_base_fixedField_mul`, `loDeuring_natAbs_discr_tower`, `loDeuring_discr_pow_dvd_discr_tower`, `loDeuring_discr_fixedField_le`, `loDeuring_frobenius_pushforward`, `loDeuring_frobenius_pushforward_of_gt_discr`, `loDeuring_fixedField_prime_fiber_ncard`.
- `\label{def:lo-deuring-prime-finsets}`, `\label{thm:lo-deuring-weighted-transfer}`, `\label{thm:lo-deuring-ramified-higher-deg-bounds}`: `loDeuringPrimesUpTo`, `loDeuring_mem_primesUpTo`, `loDeuringDegOneFrobFinset`, `loDeuring_mem_degOneFrobFinset`, `loDeuringHigherDegFinset`, `loDeuring_mem_higherDegFinset`, `loDeuring_unramified_weighted_transfer_eq`, `loDeuring_weighted_transfer_eq_of_support_gt_discr`, `loDeuring_weighted_transfer_lower_le`, `loDeuring_weighted_transfer_upper_le`, `loDeuring_prod_absNorm_ramifiedPrimes_dvd_discr`, `loDeuring_sum_log_ramifiedPrimes_le`, `loDeuring_sum_log_ramifiedPrimes_le_two_mul`, `loDeuring_card_ramifiedPrimes_le`, `loDeuring_log_transfer_error_le`, `loDeuring_card_higherDegFinset_le`, `loDeuring_sum_log_higherDegFinset_le`.
- `\label{prop:lo-deuring-s3-witness}`, `\label{prop:lo-deuring-sharpness-counterexamples}`, `\label{prop:lo-deuring-number-field-witnesses}`: `loDeuringS3Swap`, `loDeuringS3Cycle`, `loDeuring_s3Swap_invariants`, `loDeuring_s3Cycle_invariants`, `loDeuring_s3One_invariants`, `loDeuring_s3_density_partition`, `loDeuringKleinGen`, `loDeuring_sharpness_s3_one`, `loDeuring_sharpness_klein_nonunit`, `loDeuring_sharpness_s3_char_orthogonality_fails`, `loDeuring_rat_trivial_witness`, `loDeuring_cyclotomic4_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`loDeuringFiberMult`, `loDeuringCosetFiber`, `loDeuring_zpowers_le_centralizer`, `loDeuring_mem_cosetFiber_mk`, `loDeuring_fiberMult_one`, `loDeuring_card_zpowers_dvd_centralizer`, `loDeuring_card_centralizer_eq_stabilizer`, `loDeuring_conjClass_ncard_mul_centralizer`, `loDeuring_fiberMult_mul_card_zpowers`, `loDeuring_fiberMult_pos`, `loDeuring_index_zpowers_eq`, `loDeuring_index_div_conjClass_eq_fiberMult`, `loDeuring_conjClass_density_eq`, `loDeuring_conjClass_density_div_fiberMult`, `loDeuring_conjClass_density_ratio_eq`, `loDeuring_cosetFiber_eq_empty_of_notMem`, `loDeuring_cosetFiber_ncard_eq`, `loDeuring_cosetFiber_self_ncard`, `loDeuring_norm_char_apply`, `loDeuring_norm_char_inv_apply`, `loDeuringSubsetCharWeight`, `loDeuring_subsetCharWeight_one`, `loDeuring_subsetCharWeight_singleton`, `loDeuring_card_dual_eq`, `loDeuring_sum_char_orthogonality`, `loDeuring_char_indicator_eq`, `loDeuring_subsetCharWeight_div_card_one`, `loDeuring_norm_subsetCharWeight_le`, `loDeuring_subset_indicator_eq`, `loDeuring_galois_char_indicator_eq`, `loDeuring_galois_artin_indicator_of_unramified`, `loDeuring_isAbelianGalois_fixedField`, `loDeuring_isCyclic_galois_fixedField`, `loDeuring_finrank_fixedField_eq`, `loDeuring_finrank_fixedField_eq_orderOf`, `loDeuring_finrank_base_fixedField_mul`, `loDeuring_natAbs_discr_tower`, `loDeuring_discr_pow_dvd_discr_tower`, `loDeuring_discr_fixedField_le`, `loDeuring_frobenius_pushforward` …

**Sources**: [Deuring 1935](https://doi.org/10.1007/bf01448036), *Über den Tschebotareffschen Dichtigkeitssatz*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Tschebotareff 1926](https://doi.org/10.1007/bf01206606), *Die Bestimmung der Dichtigkeit einer Menge von Primzahlen, welche zu einer gegebenen Substitutionsklasse gehören*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Janusz 1995](https://doi.org/10.1090/gsm/007), *Algebraic Number Fields*; [Fröhlich & Taylor 1991](https://doi.org/10.1017/cbo9781139172165), *Algebraic Number Theory*


### Effective Stark Residue Lower Bounds, Galois Towers, and Unramified Sharpness

`PaperLib.NumberTheory.ClassFieldHecke.StarkLagarias.EffectiveBrauerLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkLagarias/EffectiveBrauerLower.lean) · 29 public theorems · 2 definitions · 1,356 lines

Flags: 2 formalization caveats

This module establishes Stark's effective lower bounds on the Dedekind zeta residue `dedekindZeta_residue L` (Stark 1974, Lemma 4 and Theorem 2), proves explicit effective Brauer–Siegel theorems for zero-free towers, quadratic-induced towers, odd-degree Galois extensions, and high-degree Galois extensions (`[L : ℚ] ≥ 8 / ε`), and provides concrete base-case witnesses and unramified class-field tower sharpness theorems under standard Lean axioms:

1. **Stark zero-isolation radius and effective zero-free bounds** (`\label{subsec:sbl-zero-free}`): `starkBrauerRadius`, `starkBrauerZeroFreeLower`, explicit residue lower bounds on zero-free intervals, two-sided residue sandwich, and sequence Brauer–Siegel convergence.
2. **Quadratic-induced exceptional zeros and Galois theorems** (`\label{subsec:sbl-galois}`): explicit residue bounds for quadratic-induced and bounded-discriminant towers, unconditional odd-degree and arbitrary Galois residue bounds (`L : Type u`), and explicit effective Brauer–Siegel and `h_L * R_L` power-sandwich bounds for odd-degree and `[L : ℚ] ≥ 8 / ε` fields.
3. **Concrete witnesses and unramified tower sharpness** (`\label{subsec:sbl-witnesses}`): witnesses on `ℚ`, `ℚ(i)`, and `ℚ(√-5)`, and sharpness in unramified class-field towers.

**Public declarations** (extracted from source; the module docstring lists none)

`starkBrauerRadius`, `starkBrauer_radius_def`, `starkBrauer_radius_rat`, `starkBrauer_radius_cyclotomicFour`, `starkBrauer_radius_pos`, `starkBrauer_radius_lt_quarter`, `starkBrauerZeroFreeLower`, `starkBrauer_zeroFreeLower_def`, `starkBrauer_zeroFreeLower_rat`, `starkBrauer_zeroFreeLower_pos`, `starkBrauer_zeroFreeLower_ge_minkowski`, `starkBrauer_residue_lower_of_zeroFree_Ico`, `starkBrauer_residue_lower_stark_interval`, `starkBrauer_zeroFree_residue_sandwich`, `starkBrauer_zeroFree_two_sided_log_residue`, `starkBrauer_zeroFree_brauerSiegel_effective`, `starkBrauer_residue_lower_quad_induced`, `starkBrauer_residue_lower_bounded_quad_discr`, `starkBrauer_bounded_quad_two_sided_log_residue`, `starkBrauer_bounded_quad_brauerSiegel_effective`, `starkBrauer_odd_galois_zeroFree`, `starkBrauer_odd_galois_residue_lower`, `starkBrauer_galois_effective_residue_lower`, `starkBrauer_odd_galois_effective_bound`, `starkBrauer_high_degree_galois_effective_bound`, `starkBrauer_high_degree_galois_rpow_sandwich`, `starkBrauer_witness_rat`, `starkBrauer_witness_cyclotomicFour`, `starkBrauer_witness_sqrt_neg_five`, `starkBrauer_sharpness_unramified_tower_window`, `starkBrauer_sharpness_unramified_numeric_model`

**Sources**: [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; [Brauer 1947](https://doi.org/10.2307/2371849), *On the Zeta-Functions of Algebraic Number Fields*; [Louboutin 2000](https://doi.org/10.1006/jnth.2000.2545), *Explicit Bounds for Residues of Dedekind Zeta Functions, Values of L-Functions at s=1, and Relative Class Numbers*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Signed Smoothed Chebotarev Bounds, Quantitative Prime Counts, and Quadratic Bias

`PaperLib.NumberTheory.ClassFieldHecke.StarkLagarias.EffectiveChebotarevBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkLagarias/EffectiveChebotarevBounds.lean) · 19 public theorems · 3 definitions · 1,367 lines

Flags: 1 formalization caveat

Continuing from `AbelianCharacterAverage` and following J. C. Lagarias and A. M. Odlyzko (1977), *Effective versions of the Chebotarev density theorem*, in *Algebraic Number Fields* (Durham Symposium), Academic Press, pp. 409–464, §§6–7, Theorems 1.1, 1.3, and 7.1, together with H. M. Stark (1974), *Some effective cases of the Brauer–Siegel theorem*, Invent. Math. 23, pp. 135–152, this module establishes:

1. **Signed exceptional-zero correction and smoothed Chebotarev formula** (`\label{def:cfh-lo-abelian-exc-term}`, `\label{thm:cfh-lo-abelian-signed-smoothed}`): `loAbelianExceptionalTerm`, `loAbelian_signed_smoothed_chebotarev`, and `loAbelian_signed_smoothed_chebotarev_dichotomy`.
2. **Unconditional quantitative Chebyshev and prime-counting lower bounds** (`\label{thm:cfh-lo-abelian-effective-lower}`): `loAbelian_chebyshev_lower_bound` and `loAbelian_prime_card_lower_bound`.
3. **Chebyshev–Deuring–Heilbronn quadratic bias, concrete witnesses, and sharpness** (`\label{thm:cfh-lo-abelian-quadratic-bias}`, `\label{prop:cfh-lo-abelian-witnesses-sharpness}`): `loAbelianSignedMainTerm`, `loAbelian_quadratic_bias_lt`, `loAbelian_smoothedSum_strict_bias_of_small_remainder`, `loAbelian_exceptionalTerm_rat`, `loAbelian_rat_smoothed_and_chebyshev_witness`, `loAbelianZmodTwoSignChar`, `loAbelian_zmodTwoSignChar_table`, `loAbelian_signedMainTerm_eq_of_trivial_char`, and `loAbelian_exists_pairKernel_re_gt_three_quarters`.

**Public declarations** (extracted from source; the module docstring lists none)

`loAbelianExceptionalTerm`, `loAbelian_exceptionalTerm_eq_zero_of_no_zero`, `loAbelian_exceptionalTerm_rat`, `loAbelian_exceptionalTerm_eq_of_zero`, `loAbelian_norm_exceptionalTerm_le`, `loAbelian_signed_smoothed_chebotarev`, `loAbelian_signed_smoothed_chebotarev_dichotomy`, `loAbelian_chebyshev_lower_bound`, `loAbelian_prime_card_lower_bound`, `loAbelianSignedMainTerm`, `loAbelian_signedMainTerm_one_char`, `loAbelian_signedMainTerm_of_mem_ker`, `loAbelian_signedMainTerm_of_notMem_ker`, `loAbelian_quadratic_bias_lt`, `loAbelian_smoothedSum_strict_bias_of_small_remainder`, `loAbelian_rat_smoothed_and_chebyshev_witness`, `loAbelianZmodTwoSignChar`, `loAbelian_zmodTwoSignChar_one`, `loAbelian_zmodTwoSignChar_ofAdd_one`, `loAbelian_zmodTwoSignChar_table`, `loAbelian_signedMainTerm_eq_of_trivial_char`, `loAbelian_exists_pairKernel_re_gt_three_quarters`

**Sources**: [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; [Thorner & Zaman 2017](https://doi.org/10.2140/ant.2017.11.1135), *An explicit bound for the least prime ideal in the Chebotarev density theorem*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*; [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*


### Offset Logarithmic Integrals and Abel Summation by Parts for Prime Counting

`PaperLib.NumberTheory.ClassFieldHecke.StarkLagarias.LogIntegralAbel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkLagarias/LogIntegralAbel.lean) · 52 public theorems · 4 definitions · 1,369 lines

Flags: 2 formalization caveats

This module establishes the offset Eulerian logarithmic integral `loMellinLi`, its Stark exceptional-zero power variant `loMellinLiPow`, exact Abel partial summation between weighted Chebyshev sums `loMellinTheta` and prime-counting sums `loMellinPi`, and quantitative error propagation (both uniform $E / \log 2$ and $\sqrt{x}$-split $2 E / \log x + O(B \sqrt{x} / \log x)$ forms, with and without an exceptional real zero $\beta_0 \in (0, 1)$), proved unconditionally under standard Lean axioms:

1. **Offset logarithmic integral `loMellinLi` and power integral `loMellinLiPow`**: interval integrability, monotonicity, strict positivity, fundamental-theorem derivatives on $(2, \infty)$, integration by parts $\mathrm{li}(x) = x / \log x - 2 / \log 2 + \int_2^x dt / (\log t)^2$, and explicit bounds $(x - 2) / \log x \le \mathrm{li}(x) \le x / \log x + 2 x / (\log x)^2$ ($x \ge e^2$).
2. **Weighted counting sums `loMellinPi`, `loMellinTheta`, and exact Abel bridge**: shell decomposition $\theta_c(X_2) - \theta_c(X_1)$, exact partial summation $\pi_c(x) = \theta_c(x) / \log x + \int_2^x \theta_c(t) / (t (\log t)^2)\,dt$, telescoping identity $1 / \log x + \int_2^x dt / (t (\log t)^2) = 1 / \log 2$, and main-term Abel representations for $t - 2$ and $(t^{\beta_0} - 2^{\beta_0}) / \beta_0$.
3. **Quantitative $\theta_c \to \pi_c$ error propagation (without and with Stark zero)**: monotone-error propagation, exact $E / \log 2$ uniform bounds, and $\sqrt{x}$-split $2 E / \log x + B (\sqrt{x} - 2) / (\log 2)^2$ ($x \ge 4$) and $2 E / \log x + 4 B \sqrt{x} / \log x$ ($x \ge e^4$) bounds.
4. **Concrete witnesses and second-order asymptotic sharpness**: explicit evaluations on $\mathrm{li}(e^2)$, $\mathrm{li}_{1/2}(e^2)$, constant weight, and even-parity weight, plus the sharpness bound $\mathrm{li}(x) - x / \log x \ge (x - 2 e^2) / (\log x)^2 > 0$ for all $x \ge e^3$.

**Main declarations**

- `NumberField.StarkLagarias.loMellinLi`, `NumberField.StarkLagarias.loMellinLiPow`: offset logarithmic integral $\int_2^x (\log t)^{-1}\,dt$ and exceptional-power integral $\int_2^x t^{\beta - 1} (\log t)^{-1}\,dt$.
- `NumberField.StarkLagarias.loMellin_li_eq_div_log_sub_add_integral`, `NumberField.StarkLagarias.loMellin_li_ge_sub_div_log`, `NumberField.StarkLagarias.loMellin_li_le_div_log_add_two_div_sq`: integration by parts and explicit elementary bounds on `loMellinLi`.
- `NumberField.StarkLagarias.loMellinPi`, `NumberField.StarkLagarias.loMellinTheta`, `NumberField.StarkLagarias.loMellin_pi_eq_theta_div_log_add_integral`: weighted prime-counting and Chebyshev sums on $[2, \lfloor x \rfloor]$ and exact Abel summation.
- `NumberField.StarkLagarias.loMellin_abs_pi_sub_li_le_div_log_two`, `NumberField.StarkLagarias.loMellin_abs_pi_sub_li_le_sqrt_split`, `NumberField.StarkLagarias.loMellin_abs_pi_sub_li_le_sqrt_div_log`, `NumberField.StarkLagarias.loMellin_abs_pi_sub_li_exc_le_div_log_two`, `NumberField.StarkLagarias.loMellin_abs_pi_sub_li_exc_le_sqrt_split`, `NumberField.StarkLagarias.loMellin_abs_pi_sub_li_exc_le_sqrt_div_log`: quantitative $\theta_c \to \pi_c$ error propagation without and with a Stark exceptional zero.
- `NumberField.StarkLagarias.loMellin_li_sub_div_log_ge`: $\Theta(x / (\log x)^2)$ sharpness obstruction against naive $x / \log x$ main-term replacement.

**Sources**: [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Landau 1903](https://doi.org/10.1007/bf01444310), *Neuer Beweis des Primzahlsatzes und Beweis des Primidealsatzes*; [Thorner & Zaman 2017](https://doi.org/10.2140/ant.2017.11.1135), *An explicit bound for the least prime ideal in the Chebotarev density theorem*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*


### Lagarias–Odlyzko Mellin Window Bracketing, Pair-Weight Shells, and Parameter Balancing

`PaperLib.NumberTheory.ClassFieldHecke.StarkLagarias.MellinWindowBracketing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkLagarias/MellinWindowBracketing.lean) · 52 public theorems · 4 definitions · 1,338 lines

Flags: 3 formalization caveats

This module establishes the Lagarias–Odlyzko unsmoothed-to-smoothed window bracketing, compactly supported `pairWeight` / `pairKernel` Mellin moments and logarithmic shell bounds, and minimax balancing of the smoothing scale $\Delta = \exp(-\frac{1}{2}\sqrt{\log x / n})$, combining with `LogIntegralAbel` to convert smoothed explicit-formula estimates into effective prime-counting bounds for `loMellinPi`, proved unconditionally under standard Lean axioms:

1. **Unsmoothed-to-smoothed trapezoidal window bracketing**: continuous ramps `loMellinLowerWindow` and `loMellinUpperWindow`, two-sided sandwiching of `loMellinTheta`, short-shell bracketing gap bounds, quantitative transfer from smoothed main terms (with and without a Stark exceptional zero $\beta_0 \in (0, 1)$) to unsmoothed `loMellinTheta`, and dyadic logarithmic shell telescoping.
2. **Smoothed `pairWeight` / `pairKernel` moments, plateau existence, and shell bounds**: continuity and endpoint vanishing of `pairWeight ω₁ 4 4 m₂`, exact Mellin/Laplace moment identity $\int_X^{2X} e^{\sigma u} W(u)\,du = \mathrm{Re}\,K(\sigma)$ via Fourier inversion, unit normalization at $\sigma = 1$, central plateau existence $[U_1, U_2] \subseteq [X, 2X]$, finite-shell reduction of `loMellinPairSum`, lower and upper shell bounds for `loMellinTheta`, multi-shell dyadic summation, and the pole-minus-Siegel-zero gap for `pairKernel`.
3. **Lagarias–Odlyzko smoothing parameter balancing and end-to-end $\pi_c(x)$ bridge**: exact balance $\Delta x = x^{1 - 1 / (4 n \log(1 / \Delta))}$ at `loMellinOptDelta`, global minimax optimality over $\delta \in (0, 1)$, monotonicity of $t\,\Delta_{\mathrm{opt}}(n, t)$ for $16 n \log t \ge 1$, and end-to-end conversion from `loMellinOptDelta`-scale Chebyshev bounds to `loMellinPi` bounds (both without and with a Stark exceptional zero).
4. **Concrete witnesses and fixed-width smoothing sharpness**: explicit evaluations of `loMellinOptDelta`, `loMellinLowerWindow`, `loMellinUpperWindow`, and `loMellinPairSum`, plus proof that `loMellinOptDelta n x * x < \delta_0 * x` for every fixed $\delta_0 \in (0, 1)$ once $\log x > 4 n (\log(1 / \delta_0))^2$.

**Main declarations**

- `NumberField.StarkLagarias.loMellinLowerWindow`, `NumberField.StarkLagarias.loMellinUpperWindow`, `NumberField.StarkLagarias.loMellinPairSum`, `NumberField.StarkLagarias.loMellinOptDelta`: trapezoidal bracketing windows, smoothed `pairWeight` prime-norm sum, and optimal smoothing scale $\Delta = \exp(-\frac{1}{2}\sqrt{\log x / n})$.
- `NumberField.StarkLagarias.loMellin_smoothed_theta_sandwich`, `NumberField.StarkLagarias.loMellin_upper_sub_lower_le_theta_shell`, `NumberField.StarkLagarias.loMellin_abs_theta_sub_le_of_smoothed_bounds`, `NumberField.StarkLagarias.loMellin_abs_theta_sub_exc_le_of_smoothed_bounds`: two-sided window sandwiching and quantitative smoothed-to-unsmoothed error transfer.
- `NumberField.StarkLagarias.loMellin_integral_exp_beta_mul_pairWeight`, `NumberField.StarkLagarias.loMellin_exists_pairWeight_plateau`, `NumberField.StarkLagarias.loMellin_theta_shell_ge_pairSum`, `NumberField.StarkLagarias.loMellin_theta_shell_le_pairSum_of_plateau`, `NumberField.StarkLagarias.loMellin_dyadic_theta_ge_sum_pairSum`: exact `pairWeight` Mellin moments, central plateau, and logarithmic/dyadic shell bounds.
- `NumberField.StarkLagarias.loMellin_optDelta_balance_eq`, `NumberField.StarkLagarias.loMellin_optDelta_minimax`, `NumberField.StarkLagarias.loMellin_abs_pi_sub_li_of_optDelta_bound`, `NumberField.StarkLagarias.loMellin_abs_pi_sub_li_exc_of_optDelta_bound`: Lagarias–Odlyzko parameter balancing and end-to-end smoothed-scale prime-counting bounds.

**Sources**: [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Thorner & Zaman 2017](https://doi.org/10.2140/ant.2017.11.1135), *An explicit bound for the least prime ideal in the Chebotarev density theorem*; [Balog & Ono 2001](https://doi.org/10.1006/jnth.2001.2694), *The Chebotarev Density Theorem in Short Intervals and Some Questions of Serre*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*


### Quadratic Subfield Descent, Discriminant Towers, and Aramata–Brauer Monotonicity

`PaperLib.NumberTheory.ClassFieldHecke.StarkLagarias.QuadraticSubfieldDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkLagarias/QuadraticSubfieldDescent.lean) · 37 public theorems · 5 definitions · 1,415 lines

Flags: 1 formalization caveat

This module formalizes H. M. Stark's quadratic subfield induction, relative-degree discriminant-tower exponent sharpening, strict Minkowski threshold comparison, Aramata–Brauer multiplicity monotonicity along subfields, odd-degree Galois non-vanishing, normal-closure descent for arbitrary non-Galois number fields, and biquadratic sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`StarkQuadSubfield`, `starkQuad_subfield_finrank`, `starkQuad_subfield_mk_subfield`, `starkQuadDegreeThreshold`, `starkQuadLogThreshold`, `starkQuad_degreeThreshold_rat`, `starkQuad_logThreshold_rat`, `starkQuad_discr_pow_dvd`, `starkQuad_even_finrank_of_subfield`, `starkQuad_discr_pow_half_dvd`, `starkQuad_discr_rpow_le`, `starkQuad_log_discr_le`, `starkQuad_subfield_discr_bounds`, `starkQuad_degreeThreshold_bounds`, `starkQuad_finrank_lt_four_mul_log_discr`, `starkQuad_degreeThreshold_lt_logThreshold`, `starkQuad_aramataBrauer_order_le`, `starkQuad_aramataBrauer_cont_order_le`, `starkQuad_aramataBrauer_zero_imp`, `starkQuad_aramataBrauer_algebra_zero_imp`, `starkQuad_exists_subfield_of_simple_zero_Ioo`, `starkQuad_exists_subfield_of_simple_zero_degree`, `starkQuad_unique_subfield_of_simple_zero`, `starkQuad_exists_subfield_of_simple_zero_logRegion`, `starkQuad_structured_subfield_of_simple_zero_logRegion`, `starkQuad_no_quadratic_subfield_of_odd_finrank`, `starkQuad_no_simple_zero_of_no_quadratic_subfield`, `starkQuad_no_simple_zero_of_odd_finrank`, `starkQuad_no_simple_zero_logRegion_of_odd_finrank`, `starkQuad_lemma8_intermediateField`, `starkQuad_lemma8_galois_container`, `starkQuad_lemma8_normalClosure`, `starkQuad_rat_witness`, `starkQuadGaussianRatSubfield`, `starkQuad_gaussianRat_unique_subfield`, `starkQuadCyclotomicThreeSubfield`, `starkQuad_cyclotomicThree_unique_subfield`, `starkQuad_no_index_two_subgroup_of_odd_card`, `starkQuad_zmod_four_unique_index_two`, `starkQuad_klein_four_three_index_two` …

**Sources**: [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; [Heilbronn 1973](https://doi.org/10.4153/cjm-1973-090-3), *On Real Zeros of Dedekind ζ-Functions*; [Brauer 1947](https://doi.org/10.2307/2371849), *On the Zeta-Functions of Algebraic Number Fields*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Hecke–Dedekind Analytic Envelopes and Quadratic Subfield Zero-Gap Tower Scaling

`PaperLib.NumberTheory.ClassFieldHecke.StarkLagarias.StarkResidueTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkLagarias/StarkResidueTower.lean) · 35 public theorems · 2 definitions · 1,348 lines

Flags: 2 formalization caveats

This module establishes the analytic bridge between trivial primitive Hecke `L`-functions and continued Dedekind zeta functions on `{s : ℂ | 0 < s.re}`, proves explicit constant-free disk and residue bounds together with the logarithmic class-number–regulator equivalence, and derives Stark's quadratic subfield discriminant root-scaling and effective real-zero gap bounds (Stark 1974, §2–3) under standard Lean axioms:

1. **Analytic Hecke–Dedekind bridge and explicit disk/residue envelopes** (`\label{subsec:srt-bridge}`):
- Identity on `{s : ℂ | 0 < s.re}` between `heckeLReg1 K` and `dedekindZetaMulSubOne K`, hence between `heckeL 1` and `dedekindZetaCont K` away from `s = 1`, and equivalence between `heckeZeroMult (1 : PrimitiveRayClassCharacter K) s ≠ 0` and `dedekindZetaCont K s = 0`.
- Constant-free disk bound `‖dedekindZetaMulSubOne K s‖ ≤ (58 * exp 300)^[K : ℚ] * |d_K|²` on `closedBall (2 : ℂ) (3 / 2)`, explicit Siegel–Lang lower envelopes, and explicit residue upper bound `dedekindZeta_residue L ≤ 2 * |d_L|^(α / 2) * (2 / α)^[L : ℚ]` via Bohr–Mollerup convexity.
2. **Logarithmic class-number–regulator ratio and sharp torsion-unit bounds** (`\label{subsec:srt-class-reg}`):
- Definition of `starkBrauerClassRegRatio K = log(h_K * R_K) / log √|d_K|`, sharp torsion bounds `2 ≤ w_K ≤ 2 * [K : ℚ]²` via prime-power coprime induction, class-number-formula decomposition, sequence equivalence with `log κ_K / log |d_K| → 0`, and evaluations on `ℚ`, `ℚ(i)`, and `ℚ(√-5)`.
3. **Effective quadratic zero-gap bounds and subfield tower scaling** (`\label{subsec:srt-quad-gap}`):
- Effective Dirichlet lower bounds `1 / √|d_F| ≤ κ_F` (imaginary quadratic) and `(1 / 7000) / √|d_F| ≤ κ_F` (arbitrary quadratic, via the bounded-house unit height gap).
- Both Deuring–Heilbronn exponential (`exp(-420000175 * log |d_K|) ≤ 1 - β` for `[K : ℚ] > 1`) and polynomial Hecke–Dirichlet (`1 / (224000 * √|d_F| * (1 + log |d_F|)²) ≤ 1 - β` and `1 / (5600000 * |d_F|) ≤ 1 - β` for `[F : ℚ] = 2`) effective lower bounds on `1 - β`.
- Subfield discriminant root-scaling `|d_E| ≤ |d_L|^([E : ℚ] / [L : ℚ])`, degree-scaled zero-gap bounds `(1 / 5600000) * |d_L|^(-2 / [L : ℚ]) ≤ 1 - β` and `exp(-840000350 * log |d_L| / [L : ℚ]) ≤ 1 - β`, and strict scaling gain witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`starkBrauer_heckeLReg1_eq_dedekindZetaMulSubOne`, `starkBrauer_heckeL_one_eq_dedekindZetaCont`, `starkBrauer_heckeZeroMult_one_ne_zero_iff_dedekindZetaCont`, `starkBrauer_real_zero_iff_heckeZeroMult`, `starkBrauer_norm_dedekindZetaMulSubOne_le_explicit`, `starkBrauer_siegel_lang_rpow_lower`, `starkBrauer_siegel_lang_exp_lower`, `starkBrauer_dedekindZeta_residue_le_explicit`, `starkBrauer_log_residue_div_log_discr_le_explicit`, `starkBrauerClassRegRatio`, `starkBrauer_classRegRatio_def`, `starkBrauer_classRegRatio_rat`, `starkBrauer_classRegRatio_cyclotomicFour`, `starkBrauer_two_le_torsionOrder`, `starkBrauer_torsionOrder_le_two_mul_finrank_sq`, `starkBrauer_abs_torsion_sig_le`, `starkBrauer_classRegRatio_sub_one_eq`, `starkBrauer_tendsto_classRegRatio_one_iff`, `starkBrauer_classRegRatio_sqrt_neg_five_pos`, `starkBrauer_imagQuad_residue_lower`, `starkBrauer_quad_residue_lower`, `starkBrauer_siegelZero_gap_of_finrank_gt_one`, `starkBrauer_quad_zero_gap_hecke_exp`, `starkBrauer_quad_zero_gap_sqrt_log`, `starkBrauer_quad_zero_gap_inv_discr`, `starkBrauerQuadTowerGap`, `starkBrauer_quadTowerGap_def`, `starkBrauer_quadTowerGap_one`, `starkBrauer_quadTowerGap_zero_deg`, `starkBrauer_quadTowerGap_pos`, `starkBrauer_quadTowerGap_mono_deg`, `starkBrauer_subfield_log_discr_le`, `starkBrauer_subfield_discr_le_rpow`, `starkBrauer_tower_zero_gap_rpow`, `starkBrauer_tower_zero_gap_hecke_exp`, `starkBrauer_tower_gain_gt_naive`, `starkBrauer_witness_tower_gain_four_sixteen`

**Sources**: [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; [Brauer 1947](https://doi.org/10.2307/2371849), *On the Zeta-Functions of Algebraic Number Fields*; [Louboutin 2000](https://doi.org/10.1006/jnth.2000.2545), *Explicit Bounds for Residues of Dedekind Zeta Functions, Values of L-Functions at s=1, and Relative Class Numbers*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Stark Single-Point Hadamard Zero-Free Width, Minkowski Bounds, and Zero Repulsion

`PaperLib.NumberTheory.ClassFieldHecke.StarkLagarias.ZeroFreeWidth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkLagarias/ZeroFreeWidth.lean) · 48 public theorems · 4 definitions · 1,250 lines

Flags: 2 formalization caveats

For an algebraic number field `L` with `[L : ℚ] > 1` and discriminant `d_L = NumberField.discr L`, this module establishes the strict Minkowski degree-to-discriminant inequalities, the optimal single-point Hadamard positivity zero-exclusion theory up to the exact algebraic threshold `starkWidthThresh = 6 - 4 * √2`, complex conjugate-pair exclusion near `s = 1`, quantitative real-zero repulsion, and concrete witnesses and sharpness counterexamples (proved unconditionally under standard Lean axioms, following H. M. Stark 1974, Lemma 3 and Theorem 1):

1. **Strict Minkowski degree-to-discriminant bounds**: `[L : ℚ] < 3 * log |d_L| < 4 * log |d_L|` and `(6 - 4 * √2) * [L : ℚ] < log |d_L|`, whence `1 - 1 / [L : ℚ] < 1 - (6 - 4 * √2) / log |d_L| < 1 - 1 / (3 * log |d_L|) < 1 - 1 / (4 * log |d_L|)`.
2. **Optimal single-point Hadamard exclusion (`c ≤ 6 - 4 * √2`)**: defining `StarkWidthHadamardBound m logD`, proving `heckeZeroMult 1` satisfies it via archimedean digamma negativity `1 / σ + Re (γ_L'/γ_L(σ)) < 0` on `(1, 2]`, and deducing that total real zero multiplicity in `[1 - c / logD, 1)` is at most `1` for `0 ≤ c ≤ 6 - 4 * √2` (including `c = 1 / 3` and `c = 1 / 4`), yielding simplicity and uniqueness.
3. **Complex conjugate-pair exclusion and real-zero repulsion**: conjugate symmetry `m_L(conj ρ) = m_L(ρ)`, exclusion of non-real zeros from the Stark box `1 - Re ρ ≤ 1 / (8 * logD) ∧ |Im ρ| ≤ 1 / (4 * logD)`, algebraic repulsion `starkWidthRepulsionWidth δ = (1 - δ) / (1 + 3 * δ)`, and unbounded logarithmic Deuring–Heilbronn real-zero repulsion `starkWidthLogRepulsion δ` as `δ → 0⁺`.
4. **Concrete witnesses and sharpness**: zero and single-pole witnesses on `(1, 2]`, minimal quadratic witnesses `ℚ(√(-3))` and `ℚ(√5)`, Minkowski sharpness at `L = ℚ`, and double-pole sharpness counterexamples for every `c ∈ (6 - 4 * √2, 6 + 4 * √2)` (including `c = 1 / 2` and `c = 1`).

**Public declarations** (extracted from source; the module docstring lists none)

`starkWidthThresh`, `starkWidth_thresh_def`, `starkWidth_thresh_bounds`, `starkWidth_thresh_pos`, `starkWidth_discriminant_factor`, `starkWidth_finrank_lt_three_mul_log_discr`, `starkWidth_finrank_lt_four_mul_log_discr`, `starkWidth_thresh_mul_finrank_lt_log_discr`, `starkWidth_one_sub_inv_finrank_lt_thresh_log_discr`, `starkWidth_one_sub_inv_finrank_lt_three_log_discr`, `starkWidth_one_sub_inv_finrank_lt_four_log_discr`, `starkWidth_mem_brauer_window_of_mem_quarter`, `StarkWidthHadamardBound`, `starkWidth_real_kernel_eq`, `starkWidth_real_kernel_ge`, `starkWidth_quarter_lam_one_gt`, `starkWidth_thresh_opt_eq`, `starkWidth_exists_lam_two_div_ge`, `starkWidth_inv_add_heckeGamma_re_neg`, `starkWidth_hadamardBound_heckeZeroMult_one`, `starkWidth_sum_real_mult_le_one`, `starkWidth_real_zero_simple`, `starkWidth_real_zero_unique`, `starkWidth_heckeZeroMult_simple_quarter`, `starkWidth_heckeZeroMult_unique_quarter`, `starkWidth_heckeZeroMult_unique_third`, `starkWidth_heckeZeroMult_conj_one`, `starkWidth_conj_pair_kernel_eq`, `starkWidth_not_mem_complex_box`, `starkWidth_heckeZeroMult_not_mem_complex_box`, `starkWidthRepulsionWidth`, `starkWidth_repulsionWidth_zero`, `starkWidth_repulsionWidth_one`, `starkWidth_repulsionWidth_gt_three_sevenths`, `starkWidth_repulsionWidth_strictAntiOn`, `starkWidthLogRepulsion`, `starkWidth_logRepulsion_pos_of_lt`, `starkWidth_logRepulsion_tendsto_atTop`, `starkWidth_hadamard_real_repulsion`, `starkWidth_heckeZeroMult_real_repulsion` …

**Sources**: [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Kadiri 2011](https://doi.org/10.1142/s1793042112500078), *Explicit Zero-Free Regions for Dedekind Zeta Functions*; [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Smoothed Explicit Formula and Exceptional-Zero Isolation for Dedekind Zeta Functions

`PaperLib.NumberTheory.ClassFieldHecke.StarkLagarias.ZetaExplicitFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkLagarias/ZetaExplicitFormula.lean) · 34 public theorems · 6 definitions · 1,348 lines

This module establishes the unconditional Lagarias–Odlyzko smoothed explicit formula for the logarithmic derivative `-ζ_L'(s) / ζ_L(s)` of the Dedekind zeta function of an arbitrary algebraic number field `L` under standard Lean axioms, with explicit quantitative dependence on `|d_L|` and `[L : ℚ]` (J. C. Lagarias and A. M. Odlyzko, *Algebraic Number Fields*, Durham Symposium, Academic Press, 1977, §§5–6, Theorem 5.1; H. M. Stark, Invent. Math. 23, 1974, 135–152):

1. **Dedekind zeta von Mangoldt weights and uniform conductor-height pinch**: `log |d_L| + [L : ℚ] ≤ logConductorHeight 1 0 ≤ log |d_L| + 2 * [L : ℚ]` for all number fields.
2. **Contour-shift explicit formula and compact-support prime-power decomposition**: Finite-support reduction to `normBox L ⌊exp(2X)⌋`, non-degree-1 bound `30 [L:ℚ] (X/ω₁) e^{-X/4}`, and explicit contour-shift bound against `pairKernel ω₁ ω₂ m₁ m₂ 1 - ∑' ρ, m_1(ρ) pairKernel ρ`.
3. **Exceptional-zero isolation and unconditional Siegel positivity**: `(loZetaExceptionalZeros L).card ≤ 1`, simplicity, exponential decay in `m₂ / ([L : ℚ] + log |d_L|)`, and `1 / 4 ≤ (loZetaDegOneSmoothedSum L ω₁ m₂).re`.
4. **Concrete witnesses and vertical smoothing-order sharpness**: `loZetaExceptionalZeros ℚ = ∅` via the alternating Dirichlet eta series, explicit `(4, 1)` and `CyclotomicField 4 ℚ` witnesses, and harmonic divergence at smoothing order `m₁ = 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`loZetaVonMangoldt`, `loZetaSmoothedSum`, `loZetaDegOneSmoothedSum`, `loZetaNonDegOneSmoothedSum`, `loZetaExceptionalZeros`, `loZeta_vonMangoldt_one`, `loZeta_vonMangoldt_primePow`, `loZeta_vonMangoldt_im_eq_zero`, `loZeta_vonMangoldt_re_nonneg`, `loZeta_logConductorHeight_zero_ge`, `loZeta_logConductorHeight_zero_le`, `loZeta_logConductorHeight_le`, `loZeta_smoothedSum_eq_sum_normBox`, `loZeta_smoothedSum_eq_degOne_add_nonDegOne`, `loZeta_degOneSmoothedSum_eq_sum_log_absNorm`, `loZeta_norm_nonDegOneSmoothedSum_le`, `loZeta_norm_smoothedSum_sub_degOne_le`, `loZeta_contourExplicitFormula`, `loZeta_contourExplicitFormula_one`, `loZeta_mem_exceptionalZeros_iff`, `loZeta_exceptionalZeros_properties`, `loZeta_exceptionalZeros_card_le_one`, `loZeta_zeroFree_gap_of_notMem_exceptionalZeros`, `loZeta_isolatedExplicitFormula`, `loZeta_isolatedExplicitFormula_expDecay`, `loZeta_one_sub_exceptionalSum_re_ge`, `loZeta_siegelSmoothedPositivity`, `loZeta_exists_degOne_prime_of_re_pos`, `loZeta_exists_degOne_prime_in_window`, `loZeta_heckeZeroMult_rat_ofReal_eq_zero`, `loZeta_exceptionalZeros_rat`, `loZeta_isolatedExplicitFormula_rat`, `loZeta_pairKernel_four_one_pos`, `loZeta_pairWeight_four_one_exists_pos`, `loZeta_cyclotomicFour_conductor_and_positivity`, `loZeta_not_summable_harmonic_shift`, `loZeta_norm_mellinBox_sample`, `loZeta_not_summable_mellinBox_order_one`, `loZeta_summable_vertical_iff_two_le`

**Sources**: [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Thorner & Zaman 2017](https://doi.org/10.2140/ant.2017.11.1135), *An explicit bound for the least prime ideal in the Chebotarev density theorem*; [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Uniqueness and Simplicity of Real Zeros of Dedekind Zeta Functions Near `s = 1`

`PaperLib.NumberTheory.ClassFieldHecke.StarkZeroBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/StarkZeroBound.lean) · 5 public theorems · 1 definitions · 1,025 lines

This module establishes the Stark-type real-zero bound for arbitrary number fields `K`:

1. **Rational zeta nonvanishing on `(0, 1)`** (`dedekindZetaCont_rat_eq_riemannZeta`, `dedekindZetaCont_rat_ne_zero_of_Ioo`): `dedekindZetaCont ℚ` agrees with `riemannZeta` on `{s | 0 < s.re} \ {1}` and does not vanish on the real interval `(0, 1)`.
2. **Sign without real zeros** (`dedekindZetaCont_real_neg_of_no_zero`): if `dedekindZetaCont K` has no real zero in `[1 - α, 1)` (`0 < α < 1`), then `(dedekindZetaCont K (1 - α)).re < 0`.
3. **At most one simple real zero near `1`** (`exists_atMostOne_real_zero_dedekindZeta`): combining Blaschke factorization on a disk centered at `s₀ = 1 + σ`, the maximum modulus principle, Borel–Carathéodory, Cauchy's derivative estimate, and the non-positivity of the Dirichlet series derivative `ζ_K'(1 + σ) / ζ_K(1 + σ) ≤ 0`, there is a universal constant `0 < c₀ ≤ 1 / 4` such that `dedekindZetaCont K` has at most one real zero `β` in `[1 - c₀ / ([K : ℚ] + log |d_K| + 1), 1)`, and any such zero is simple for `dedekindZetaMulSubOne K`.

**Public declarations** (extracted from source; the module docstring lists none)

`dedekindZetaCont_rat_eq_riemannZeta`, `dedekindZetaCont_rat_ne_zero_of_Ioo`, `dedekindZetaCont_real_neg_of_no_zero`, `atMostOne_real_zero_of_disk_bound`, `exists_atMostOne_real_zero_dedekindZeta`

**Literature-linked results**

- *theorem, exact match* — Sign of Dedekind zeta on (0, 1) without real zeros and Stark's bound showing at most one real zero near s = 1. (5 declarations; Stark 1974; Lagarias, Montgomery & Odlyzko 1979; Iwaniec & Kowalski 2004)

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*


### Supersingular Mass Formulas, Odd-Degree Trace-Zero Structure, and Small-Prime Counts

`PaperLib.NumberTheory.ClassFieldHecke.SupersingularMass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/SupersingularMass.lean) · 7 public theorems · 0 definitions · 1,123 lines

This module establishes the supersingular inputs required for Schoof's finite-field counting theorems:

1. `isSupersingular_j_pow_sq`: every supersingular elliptic curve in characteristic `p` satisfies `W.j ^ (p ^ 2) = W.j`.
2. `frobeniusTrace_eq_zero_of_isSupersingular_odd` and `exists_endomorphism_sq_eq_neg_prime_of_isSupersingular_odd`: for prime `p ≥ 5` and odd degree `|F| = p ^ (2k + 1)`, every supersingular curve has Frobenius trace `0` and admits an `F`-endomorphism `γ` with `γ * γ = -p • 1` and `p ^ k • γ = π`.
3. `sum_two_div_autCard_ordinary_eq_of_two_or_three`: for `p ∈ {2, 3}`, the ordinary Burnside mass equals `ordHurwitzSum p r`.
4. Explicit trace-`0` class counts for `p = 2` (`= 1`) and `p = 3` (`= 2`) over odd-degree finite fields.

**Public declarations** (extracted from source; the module docstring lists none)

`isSupersingular_iff_of_j_eq`, `isSupersingular_j_pow_sq`, `frobeniusTrace_eq_zero_of_isSupersingular_odd`, `exists_endomorphism_sq_eq_neg_prime_of_isSupersingular_odd`, `sum_two_div_autCard_ordinary_eq_of_two_or_three`, `card_frobeniusTrace_zero_of_char_two_odd`, `card_frobeniusTrace_zero_of_char_three_odd`

**Literature-linked results**

- *theorem, exact match* — Supersingular j-invariants in F_{p^2}, trace-zero characterization, and characteristic 2 and 3 mass counts. (7 declarations; Deuring 1941; Eichler 1955; Waterhouse 1969; Schoof 1987)

**Sources**: [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Deuring 1941](https://doi.org/10.1007/bf02940746), *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper*; [Eichler 1955](https://doi.org/10.1515/crll.1955.195.127), *Zur Zahlentheorie der Quaternionen-Algebren*; [Waterhouse 1969](https://doi.org/10.24033/asens.1183), *Abelian varieties over finite fields*; [Schoof 1987](https://doi.org/10.1016/0097-3165(87)90003-3), *Nonsingular plane cubic curves over finite fields*


### Explicit Effective Tatuzawa One-Exception Lower Bound for Quadratic $L(1, \chi_D)$

`PaperLib.NumberTheory.ClassFieldHecke.TatuzawaBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/TatuzawaBound.lean) · 8 public theorems · 1 definitions · 909 lines

This module establishes an explicit, effective Tatuzawa-type one-exception lower bound for the residues of Dedekind zeta functions of quadratic number fields and the special values $L(1, \chi_D)$ of primitive quadratic Dirichlet characters, proved unconditionally under standard Lean axioms:

1. **Explicit uniform disk bound on `(s - 1) ζ_K(s)`** (`norm_dedekindZetaMulSubOne_le_explicit`): replacing the compactness constant in `exists_norm_dedekindZetaMulSubOne_le` with the explicit reciprocal gamma-factor bound `Complex.norm_inv_Gammaℝ_le_exp_mul_log`, every number field $K$ and every $s \in \overline{B}(2, 3 / 2)$ satisfy $\|(s - 1)\zeta_K(s)\| \le (58 e^{300})^{[K : \mathbb{Q}]} |d_K|^2$.
2. **Explicit Siegel–Lang residue lower bound** (`siegel_lang_residue_lower_bound_explicit`): feeding the explicit disk bound into `siegel_lang_residue_lower_bound_of_bound` yields an explicit lower bound on $\kappa_K$ whenever $\zeta_K(\beta) \le 0$ for $\beta \in [3 / 4, 1)$.
3. **Explicit pairwise and one-exception Tatuzawa lower bounds**: for every $\delta \in (0, 1 / 2]$, setting `tatuzawaConst δ := δ ^ 3 * Real.exp (-1900)`, at least one of any two quadratic number fields $F_1, F_2$ with distinct discriminants satisfies $\kappa_{F_i} \ge \mathrm{tatuzawaConst}(\delta) \cdot |d_{F_i}|^{-\delta}$ (`tatuzawa_dedekindZeta_residue_pair`). Consequently, for every $\delta \in (0, 1 / 2]$, there exists at most one exceptional fundamental discriminant $D_{\mathrm{exc}}$ (and at most one exceptional odd prime $p_{\mathrm{exc}}$) violating $\mathrm{Re}\,L(1, \chi_D) \ge \mathrm{tatuzawaConst}(\delta) / |D|^\delta$ (`exists_atMostOne_exceptional_fundamentalDiscr_LFunction_one`, `exists_atMostOne_exceptional_oddPrime_LFunction_one`).

**Main declarations**

- `NumberField.BrauerSiegel.norm_dedekindZetaMulSubOne_le_explicit`: explicit disk bound on `dedekindZetaMulSubOne K` over `Metric.closedBall (2 : ℂ) (3 / 2)`.
- `NumberField.BrauerSiegel.siegel_lang_residue_lower_bound_explicit`: explicit Siegel–Lang residue lower bound at a real point $\beta \in [3 / 4, 1)$ with $\zeta_K(\beta) \le 0$.
- `NumberField.BrauerSiegel.tatuzawaConst`, `NumberField.BrauerSiegel.tatuzawaConst_def`, `NumberField.BrauerSiegel.tatuzawaConst_pos`: explicit positive constant $\delta^3 e^{-1900}$.
- `NumberField.BrauerSiegel.tatuzawa_dedekindZeta_residue_pair`, `NumberField.BrauerSiegel.tatuzawa_LFunction_one_pair`: explicit pairwise lower bound for any two distinct quadratic discriminants.
- `NumberField.BrauerSiegel.exists_atMostOne_exceptional_fundamentalDiscr_LFunction_one`, `NumberField.BrauerSiegel.exists_atMostOne_exceptional_oddPrime_LFunction_one`: effective one-exception Tatuzawa lower bounds for fundamental discriminants and odd primes.

**Literature-linked results**

- *theorem, exact match* — Explicit positive constant appearing in Tatuzawa's effective lower bound for L(1, chi). (1 declaration; Tatuzawa 1951; Siegel 1935)
- *theorem, exact match* — Pairwise repulsion and Tatuzawa's theorem asserting at most one exceptional fundamental discriminant. (6 declarations; Tatuzawa 1951; Siegel 1935; Davenport 1980)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Tatuzawa 1951](https://doi.org/10.4099/jjm1924.21.0_163), *On a Theorem of Siegel*; [Siegel 1935](https://doi.org/10.4064/aa-1-1-83-86), *Über die Classenzahl quadratischer Zahlkörper*


### Short Euler Products and Upper Bounds Near `s = 1` Under Variable Zero-Free Boxes

`PaperLib.NumberTheory.ClassFieldHecke.VariableShortEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/VariableShortEuler.lean) · 5 public theorems · 0 definitions · 991 lines

This module establishes (under standard Lean axioms) short Euler product approximations on the interval `(1, 2]` for arbitrary nonprincipal Dirichlet characters modulo `q` satisfying a zero-free rectangle `HasNoZeroInBox χ (1 - η) H`, and derives the variable-width zero-free-box specialization and upper bounds for `L(1 + 1 / log q, χ)` used in large-order character-sum estimates.

**Main declarations**

- `DirichletCharacter.exists_shortEuler_of_hasNoZeroInBox_gt_one`: general complex `Complex.exp` short Euler product approximation on `1 < s₁ ≤ 2` for any nonprincipal character modulo `q ≥ 2` satisfying `HasNoZeroInBox χ (1 - η) H` (`0 < η ≤ 1 / 4`, `8 ≤ H`, `2 ≤ X`).
- `DirichletCharacter.exists_abs_log_norm_LFunction_sub_shortEuler_le_gt_one`: real-part logarithmic-modulus corollary of `exists_shortEuler_of_hasNoZeroInBox_gt_one`.
- `DirichletCharacter.exists_shortEuler_variable_box_one_add_inv_log`: variable zero-free box specialization at `s₁ = 1 + 1 / log q`, `η = (log q)^{-(1 - θ)}`, `H = (log q)^3`, and `X = exp (10 * (log q)^(1 - θ) * log (log q))`, yielding both `O(1)` complex remainder and the explicit upper bound `(1 - θ) * log (log q) + log (log (log q)) + C₁`.
- `DirichletCharacter.exists_log_norm_LFunction_le_of_variable_box`: asymptotic logarithmic upper bound `Real.log ‖χ.LFunction (1 + 1 / log q)‖ ≤ (1 - θ + ε) * Real.log (Real.log q)` for `q ≥ Q₀`.
- `DirichletCharacter.exists_norm_LFunction_le_of_variable_box`: direct modulus upper bound `‖χ.LFunction (1 + 1 / log q)‖ ≤ (Real.log q) ^ (1 - θ + ε)` for `q ≥ Q₀`.

**Literature-linked results**

- *theorem, exact match* — Approximation of log L(s, chi) by truncated prime sums inside variable zero-free boxes near s = 1. (5 declarations; Granville & Soundararajan 2003; Heath-Brown 1992; Iwaniec & Kowalski 2004)

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Granville & Soundararajan 2003](https://doi.org/10.1007/s00039-003-0438-3), *The distribution of values of L(1, χ d)*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*


### Variable-Width Zero-Density Bounds and Euler-Product Bridges Near `s = 1`

`PaperLib.NumberTheory.ClassFieldHecke.VariableZeroDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/VariableZeroDensity.lean) · 20 public theorems · 1 definitions · 1,112 lines

This module establishes (under standard Lean axioms) variable-width zero-density bounds across primitive and fixed-modulus nonprincipal Dirichlet characters, plus unconditional Euler-product prime bridges and uniform bounds at `s = 1 + 1 / log q`.

**Main declarations**

- `DirichletCharacter.exceptionalCharsMod`, `DirichletCharacter.exceptionalCharsMod_def`, `DirichletCharacter.mem_exceptionalCharsMod`, `DirichletCharacter.exceptionalCharsMod_modOne`, `DirichletCharacter.exceptionalCharsMod_re_one`, `DirichletCharacter.exists_mem_and_notMem_exceptionalCharsMod_three`, `DirichletCharacter.exceptionalCharsMod_subset_of_le`, `DirichletCharacter.hasNoZeroInBox_changeLevel_iff`, `DirichletCharacter.hasNoZeroInBox_primitiveCharacter_iff`, `DirichletCharacter.card_exceptionalCharsMod_le_exceptionalPrimChars`.
- `DirichletCharacter.exists_card_exceptionalPrimChars_rpow_le`, `DirichletCharacter.exists_card_exceptionalPrimChars_variable_polylog_le`, `DirichletCharacter.exists_card_exceptionalPrimChars_variable_exp_le`, `DirichletCharacter.exists_card_exceptionalCharsMod_variable_exp_le`.
- `DirichletCharacter.LFunction_ne_zero_of_one_lt_re`, `DirichletCharacter.exists_exp_sum_primesLE_eq_LFunction_one_add_inv_log`, `DirichletCharacter.exists_abs_log_norm_LFunction_one_add_inv_log_sub_le`, `DirichletCharacter.exists_norm_LFunction_one_add_inv_log_le`, `DirichletCharacter.exists_inv_log_le_norm_LFunction_one_add_inv_log`, `DirichletCharacter.exists_le_norm_LFunction_one_add_inv_log_mul_prod`, `DirichletCharacter.exists_div_sqrt_log_le_norm_LFunction_mul_prod`.

**Literature-linked results**

- *theorem, exact match* — Set of Dirichlet characters modulo q admitting a zero inside a prescribed zero-density box. (1 declaration; Granville & Soundararajan 2003; Heath-Brown 1992; Montgomery 1971)
- *theorem, exact match* — Upper and lower bounds on |L(1 + 1/log x, chi)| and truncated Euler product comparisons. (6 declarations; Granville & Soundararajan 2003; Heath-Brown 1992; Iwaniec & Kowalski 2004)

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Granville & Soundararajan 2003](https://doi.org/10.1007/s00039-003-0438-3), *The distribution of values of L(1, χ d)*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*


### Pointwise Vélu Formulas, 5×5 Curve Lifting, and Reduction Helpers

`PaperLib.NumberTheory.ClassFieldHecke.VeluPointMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/VeluPointMap.lean) · 24 public theorems · 2 definitions · 1,297 lines

Supporting lemmas for good reduction of prime-to-`p` quadratic CM endomorphisms:

- `degree_eq_of_quadratic`: an endomorphism `φ` with `φ ^ 2 - b • φ + c • 1 = 0` and `b ^ 2 - 4 * c < 0` is nonzero of degree `c.natAbs`.
- `pointMap_velu_eq_zero_iff` and `pointMap_velu_coords`: pointwise `Hom.pointMap` formulas for any isogeny pulling `(genericX, genericY)` back to `(veluX, veluY)` over any field.
- `functionField_map_veluX_veluY`: base change intertwines `(veluX, veluY)` with the mapped kernel subgroup.
- `pointMap_variableChangeIsogeny_some`: pointwise `Hom.pointMap` formula for `variableChangeIsogeny`.
- `exists_five_points_det_ne_zero` and `exists_integralModel_of_five_points`: 5×5 linear independence of `{1, x, y, x², x y}` on any Weierstrass curve over an algebraically closed field (all characteristics) and Cramer's-rule lifting of an integral model over `𝒪[L']`.
- `reductionHom_coords_of_ne_zero`, `reductionHom_mapAlong_eq`, and `velu_pointMap_reduction`: compatibility of good-reduction point maps with base change and Vélu coordinate sums.

**Public declarations** (extracted from source; the module docstring lists none)

`degree_eq_of_quadratic`, `map_quadratic_relation`, `isSeparable_of_degree_ne_zero`, `mem_ker_map_iff`, `pointMap_velu_eq_zero_iff`, `pointMap_velu_coords`, `mapAlongSelfHom`, `mapAlongSelfHom_apply`, `mapAlongSelfHom_injective`, `yCoord_mapAlong`, `xCoord_equivBaseChangeSelf`, `yCoord_equivBaseChangeSelf`, `functionField_map_veluX_veluY`, `pointMap_variableChangeIsogeny_some`, `curveRow`, `curveRow_zero`, `curveRow_map`, `coeff_eq_zero_of_linear_relation_on_curve`, `exists_five_points_det_ne_zero`, `exists_integralModel_of_five_points`, `isUnramified_divisionField_of_goodReduction`, `reductionHom_coords_of_ne_zero`, `xCoord_cast_eq`, `yCoord_cast_eq`, `reductionHom_mapAlong_eq`, `velu_pointMap_reduction`

**Literature-linked results**

- *theorem, exact match* — Induced point map along an endomorphism and affine coordinate rows on Weierstrass models. (2 declarations; Silverman 2009; Silverman 1994; Serre & Tate 1968)
- *theorem, exact match* — Unramifiedness of prime-to-p division fields under good reduction and compatibility of reduction with endomorphism point maps. (5 declarations; Silverman 2009; Silverman 1994; Serre & Tate 1968)

**Sources**: [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Serre & Tate 1968](https://doi.org/10.2307/1970722), *Good Reduction of Abelian Varieties*


### Good Reduction of Prime-to-`p` CM Endomorphisms via Vélu Quotients

`PaperLib.NumberTheory.ClassFieldHecke.VeluReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/VeluReduction.lean) · 2 public theorems · 0 definitions · 1,328 lines

Let `K` be a nonarchimedean local field with residue field `𝓀[K]`, and let `W` be an elliptic curve over `K` with good reduction over `𝒪[K]`, admitting an endomorphism `φ` satisfying `φ ^ 2 - b • φ + c • 1 = 0` with `b ^ 2 - 4 * c < 0` and `(c.natAbs : 𝓀[K]) ≠ 0`. This file constructs a finite extension `k / 𝓀[K]` and an endomorphism `φ_k` of `(W.reduction 𝒪[K])⁄k` satisfying `φ_k ^ 2 - b • φ_k + c • 1 = 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_reduced_endomorphism_of_goodReduction`, `exists_reduced_cm_curve`

**Literature-linked results**

- *theorem, exact match* — Reduction of endomorphisms under good reduction and existence of reduced CM elliptic curves over finite fields. (2 declarations; Deuring 1941; Serre & Tate 1968; Silverman 1994)

**Sources**: [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Lang 1987](https://doi.org/10.1007/978-1-4612-4752-4), *Elliptic Functions*; [Deuring 1941](https://doi.org/10.1007/bf02940746), *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper*; [Serre & Tate 1968](https://doi.org/10.2307/1970722), *Good Reduction of Abelian Varieties*


### Eichler–Zagier Isomorphism and Dimension Formula for Weak Jacobi Forms

`PaperLib.NumberTheory.ClassFieldHecke.WeakJacobiEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/WeakJacobiEquiv.lean) · 10 public theorems · 3 definitions · 1,492 lines

Proves evenness of weight-`0` weak Jacobi forms (`TauCeti.IsWeakJacobiFormZero.even`), constructs the Eichler–Zagier `ℂ`-linear isomorphism `TauCeti.weakJacobiEquiv` from `weakJacobiSubmodule m` onto `∀ j : Fin (m + 1), ModularForm (CongruenceSubgroup.Gamma 1) (2 * (j : ℕ))`, deduces `TauCeti.exists_hasJacobiSeries_of_mem`, `TauCeti.weakJacobiSubmodule_finiteDimensional`, and the exact dimension formula `TauCeti.finrank_weakJacobiSubmodule`.

**Main declarations**

- `TauCeti.IsWeakJacobiFormZero.even`
- `TauCeti.weakJacobiEquiv`, `TauCeti.weakJacobiEquiv_symm_eq`, `TauCeti.eichlerZagierMap_weakJacobiEquiv`, `TauCeti.weakJacobiEquiv_eichlerZagierMap`
- `TauCeti.exists_hasJacobiSeries_of_mem`
- `TauCeti.weakJacobiSubmodule_finiteDimensional`, `TauCeti.finrank_weakJacobiSubmodule`

**Literature-linked results**

- *theorem, exact match* — Linear equivalence between weak Jacobi forms of weight 0 and index m and modular-form coefficient tuples. (1 declaration; Eichler & Zagier 1985; Skoruppa & Zagier 1988)
- *theorem, exact match* — Two-sided inversion of the Eichler-Zagier map, dimension formula, and Fourier coefficient bounds for weak Jacobi forms. (6 declarations; Eichler & Zagier 1985; Skoruppa & Zagier 1988)

**Sources**: [Eichler & Zagier 1985](https://doi.org/10.1007/978-1-4684-9162-3), *The Theory of Jacobi Forms*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Skoruppa & Zagier 1988](https://doi.org/10.1007/bf01394347), *Jacobi forms and a certain space of modular forms*


### Weak Jacobi Forms and the Eichler–Zagier Generators

`PaperLib.NumberTheory.ClassFieldHecke.WeakJacobiForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/WeakJacobiForm.lean) · 29 public theorems · 6 definitions · 1,299 lines

This module develops holomorphic weak Jacobi forms on $\mathbb{H} \times \mathbb{C}$, establishes uniqueness of Fourier expansions (`weakJacobiCoeffMap`), proves closure properties for finite-support exponentially bounded Jacobi series (`HasJacobiSeries`), and constructs the two Eichler–Zagier ring generators $\varphi_{-2, 1}$ (`jacobiPhiNegTwo`) and $\varphi_{0, 1}$ (`jacobiPhiZero`) together with their modular/elliptic transformation laws, holomorphicity along affine slices, and convergent Fourier expansions.

**Public declarations** (extracted from source; the module docstring lists none)

`IsWeakJacobiExpansion`, `isWeakJacobiExpansion_iff`, `isWeakJacobiExpansion_const`, `IsWeakJacobiFormZero`, `isWeakJacobiFormZero_iff`, `isWeakJacobiFormZero_zero`, `IsWeakJacobiFormZero.add`, `IsWeakJacobiFormZero.smul`, `weakJacobiSubmodule`, `coe_weakJacobiSubmodule`, `mem_weakJacobiSubmodule_iff`, `isWeakJacobiFormZero_const_zero_index`, `exists_nontrivial_isWeakJacobiFormZero`, `exists_not_isWeakJacobiFormZero`, `IsWeakJacobiForm`, `isWeakJacobiForm_zero_iff`, `IsWeakJacobiForm.add`, `IsWeakJacobiForm.smul`, `IsWeakJacobiForm.sub`, `IsWeakJacobiExpansion.unique`, `weakJacobiCoeffMap`, `isWeakJacobiExpansion_weakJacobiCoeffMap`, `weakJacobiCoeffMap_eq`, `HasJacobiSeries`, `HasJacobiSeries.isWeakJacobiExpansion`, `HasJacobiSeries.add`, `HasJacobiSeries.const_mul`, `HasJacobiSeries.mul`, `HasJacobiSeries.const`, `HasJacobiSeries.pow`, `HasJacobiSeries.exp_int`, `hasJacobiSeries_of_differentiableOn_ball`, `hasSum_tprod_one_sub_arith`, `hasJacobiSeries_tprod_one_sub_pow_mul`, `hasJacobiSeries_even_in_half_q`

**Literature-linked results**

- *theorem, exact match* — Weak Jacobi Fourier expansion predicate, weight-0 submodule, general weak Jacobi forms, and coefficient extraction maps. (6 declarations; Eichler & Zagier 1985; Skoruppa & Zagier 1988)
- *theorem, exact match* — Algebraic closure and infinite-product convergence for Fourier-Jacobi expansions. (7 declarations; Eichler & Zagier 1985; Skoruppa & Zagier 1988)

**Sources**: [Eichler & Zagier 1985](https://doi.org/10.1007/978-1-4684-9162-3), *The Theory of Jacobi Forms*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Rankin 1977](https://doi.org/10.1017/cbo9780511566035), *Modular Forms and Functions*; [Skoruppa & Zagier 1988](https://doi.org/10.1007/bf01394347), *Jacobi forms and a certain space of modular forms*


### Explicit Coefficients and Eichler–Zagier Monomial Map for Weak Jacobi Generators

`PaperLib.NumberTheory.ClassFieldHecke.WeakJacobiGenerators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/WeakJacobiGenerators.lean) · 6 public theorems · 5 definitions · 763 lines

Re-exports `WeakJacobiTheta` (`jacobiPhiNegTwo`, `jacobiPhiZero`), computes the exact `q^0, q^1, q^2, q^3` Fourier coefficients of both generators (`jacobiPhiNegTwo_coeffs_le_three`, `jacobiPhiZero_coeffs_le_three`), and constructs the `ℂ`-linear Eichler–Zagier monomial map `TauCeti.eichlerZagierMap` from tuples of level-`1` modular forms into `weakJacobiSubmodule m`.

**Main declarations**

- `TauCeti.jacobiPhiNegTwo_coeffs_le_three`, `TauCeti.jacobiPhiZero_coeffs_le_three`.
- `TauCeti.exists_hasJacobiSeries_modularForm_mul_generators`, `TauCeti.isWeakJacobiFormZero_modularForm_mul_generators`.
- `TauCeti.eichlerZagierMap`, `TauCeti.eichlerZagierMap_apply`, `TauCeti.exists_hasJacobiSeries_eichlerZagierMap`.

**Literature-linked results**

- *theorem, exact match* — Eichler-Zagier polynomial generation map from modular forms in phi_{-2,1} and phi_{0,1} to weak Jacobi forms. (1 declaration; Eichler & Zagier 1985; Skoruppa & Zagier 1988)
- *theorem, exact match* — Low-order Fourier coefficients of phi_{-2,1} and phi_{0,1} and weak Jacobi modularity of Eichler-Zagier combinations. (6 declarations; Eichler & Zagier 1985; Skoruppa & Zagier 1988; Zagier 2008)

**Sources**: [Eichler & Zagier 1985](https://doi.org/10.1007/978-1-4684-9162-3), *The Theory of Jacobi Forms*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Skoruppa & Zagier 1988](https://doi.org/10.1007/bf01394347), *Jacobi forms and a certain space of modular forms*; [Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0_1), *Elliptic Modular Forms and Their Applications*


### Fourier Symmetries, Polar Injectivity, and Dimension Formula for Weak Jacobi Forms

`PaperLib.NumberTheory.ClassFieldHecke.WeakJacobiStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/WeakJacobiStructure.lean) · 5 public theorems · 0 definitions · 1,082 lines

Establishes the Fourier-coefficient symmetries of weight-`0` weak Jacobi forms under sign flip (`TauCeti.weakJacobiCoeffMap_neg`) and elliptic lattice shifts (`TauCeti.weakJacobiCoeffMap_shift`, `TauCeti.weakJacobiCoeffMap_eq_zero_of_shift_neg`), proves polar injectivity (`TauCeti.weakJacobiSubmodule_eq_zero_of_polar_vanish`): for `m ≥ 1`, any weight-`0` index-`m` weak Jacobi form whose polar Fourier coefficients `(n, l) ∈ jacobiPolarIndexSet m` vanish is identically zero, and evaluates the closed-form dimension (`TauCeti.finrank_weakJacobiSubmodule_eq_weakJacobiDimNat`).

**Main declarations**

- `TauCeti.weakJacobiCoeffMap_neg`
- `TauCeti.weakJacobiCoeffMap_shift`, `TauCeti.weakJacobiCoeffMap_eq_zero_of_shift_neg`
- `TauCeti.weakJacobiSubmodule_eq_zero_of_polar_vanish`
- `TauCeti.finrank_weakJacobiSubmodule_eq_weakJacobiDimNat`

**Literature-linked results**

- *theorem, exact match* — Elliptic shift invariance of Fourier-Jacobi coefficients, vanishing from polar coefficients, and dimension formula. (5 declarations; Eichler & Zagier 1985; Skoruppa & Zagier 1988)

**Sources**: [Eichler & Zagier 1985](https://doi.org/10.1007/978-1-4684-9162-3), *The Theory of Jacobi Forms*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Rankin 1977](https://doi.org/10.1017/cbo9780511566035), *Modular Forms and Functions*; [Skoruppa & Zagier 1988](https://doi.org/10.1007/bf01394347), *Jacobi forms and a certain space of modular forms*


### Eichler–Zagier Weak Jacobi Theta Generators $\varphi_{-2, 1}$ and $\varphi_{0, 1}$

`PaperLib.NumberTheory.ClassFieldHecke.WeakJacobiTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/WeakJacobiTheta.lean) · 30 public theorems · 7 definitions · 1,222 lines

Constructs the two fundamental even-weight weak Jacobi generators $\varphi_{-2, 1}$ (`TauCeti.jacobiPhiNegTwo`) and $\varphi_{0, 1}$ (`TauCeti.jacobiPhiZero`), and proves their `SL(2, ℤ)` modular and index-`1` elliptic transformation laws, holomorphicity along arbitrary holomorphic slices `τ ↦ (τ, w τ)`, zero structure, second-derivative normalization at `z = 0`, and finite-support exponentially bounded Jacobi series (`HasJacobiSeries`).

**Main declarations**

- `TauCeti.jacobiPhiNegTwo`: $\varphi_{-2, 1}(\tau, z) = y^{-1} \theta_q(y)^2 / E(q)^4$.
- `TauCeti.jacobiPhiZero`: $\varphi_{0, 1}(\tau, z) = 4 (\psi_2 + \psi_3 + \psi_4)$.
- `TauCeti.jacobiPhiNegTwo_mod`, `TauCeti.jacobiPhiNegTwo_elliptic`, `TauCeti.jacobiPhiNegTwo_eq_zero_iff`, `TauCeti.iteratedDeriv_two_jacobiPhiNegTwo_zero`, `TauCeti.exists_hasJacobiSeries_jacobiPhiNegTwo`.
- `TauCeti.jacobiPhiZero_mod`, `TauCeti.jacobiPhiZero_elliptic`, `TauCeti.exists_hasJacobiSeries_jacobiPhiZero`, `TauCeti.isWeakJacobiFormZero_jacobiPhiZero`.

**Literature-linked results**

- *theorem, exact match* — Jacobi theta-product definitions of the fundamental weak Jacobi forms phi_{-2,1} and phi_{0,1}. (3 declarations; Eichler & Zagier 1985; Zagier 2008)
- *theorem, exact match* — Product-series convergence, Fourier-Jacobi expansion, and weak Jacobi modularity of phi_{0,1}. (6 declarations; Eichler & Zagier 1985; Zagier 2008)

**Sources**: [Eichler & Zagier 1985](https://doi.org/10.1007/978-1-4684-9162-3), *The Theory of Jacobi Forms*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Rankin 1977](https://doi.org/10.1017/cbo9780511566035), *Modular Forms and Functions*; [Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0_1), *Elliptic Modular Forms and Their Applications*


