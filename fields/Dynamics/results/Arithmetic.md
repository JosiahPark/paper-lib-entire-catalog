# Arithmetic

Area `PaperLib.Dynamics.Arithmetic` of DeepMind's PaperLib: 3 modules, 114 public theorems, 7 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CanonicalHeight/CallSilvermanTate` | 43 | Call--Silverman Canonical Dynamical Heights: Cauchy Tails, Linearity, and Unicritical Maps |
| `MontgomeryLadderHeightInterop/MontgomeryProjectivePairHeightScalingBridge` | 30 | Projective `x`-line pairs, Montgomery ladder heights, and Mordell–Weil scaling |
| `SilvermanTate/SilvermanTateHeight` | 41 | Silverman–Tate Canonical Heights, Algebraic Preperiodicity, Involution Pairs, and Family Variation |

### Call--Silverman Canonical Dynamical Heights: Cauchy Tails, Linearity, and Unicritical Maps

`PaperLib.Dynamics.Arithmetic.CanonicalHeight.CallSilvermanTate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Arithmetic/CanonicalHeight/CallSilvermanTate.lean) · 43 public theorems · 0 definitions · 721 lines

This module complements `PaperLib.NumberTheory.FaltingsMordell.CallSilverman` and `PaperLib.Dynamics.PeriodicPts.PreperiodicSet` by developing finite-horizon Cauchy tail estimates for Tate's normalized sequence `n ↦ h (φ^[n] x) / d ^ n`, algebraic and functorial properties of `Height.dynamicalHeight`, Northcott/Morton--Silverman finiteness and cardinality bounds on `Dynamics.singlePreperiodicSet`, specialization to unicritical polynomials `z ↦ z ^ d + c` over number fields and `ℚ`, and non-vacuity, sharpness, and `d = 1` counterexample results under standard Lean axioms.

**Main results**

- `PaperLib.Height.abs_div_pow_succ_sub_div_pow_le`, `PaperLib.Height.abs_div_pow_sub_div_pow_le`, and `PaperLib.Height.cauchySeq_div_pow`: Explicit finite-horizon Cauchy tail estimate and Cauchy convergence of Tate's normalized sequence.
- `PaperLib.Height.dynamicalHeight_zero`, `PaperLib.Height.dynamicalHeight_const`, `PaperLib.Height.dynamicalHeight_id`, `PaperLib.Height.dynamicalHeight_semiconj`, `PaperLib.Height.dynamicalHeight_mono`, `PaperLib.Height.dynamicalHeight_eq_of_abs_sub_le`, `PaperLib.Height.dynamicalHeight_const_mul`, `PaperLib.Height.dynamicalHeight_neg`, `PaperLib.Height.dynamicalHeight_add`, and `PaperLib.Height.dynamicalHeight_sub`: Vanishing, functoriality, monotonicity, `O(1)`-invariance, and linearity of `Height.dynamicalHeight`.
- `PaperLib.Height.finite_dynamicalHeight_le`, `PaperLib.Height.singlePreperiodicSet_eq_zeroLocus_dynamicalHeight`, `PaperLib.Height.singlePreperiodicSet_subset_sublevel_dynamicalHeight`, `PaperLib.Height.mortonSilverman_preperiodicFinite`, and `PaperLib.Height.mortonSilverman_preperiodic_ncard_le`: Sublevel finiteness, preperiodic zero-locus characterization, and effective Morton--Silverman cardinality bound.
- `PaperLib.Height.abs_logHeight₁_pow_add_sub_le`, `PaperLib.Height.unicritical_dynamicalHeight_apply_map`, `PaperLib.Height.unicritical_dynamicalHeight_sub_le`, `PaperLib.Height.unicritical_mem_singlePreperiodicSet_iff`, `PaperLib.Height.unicritical_preperiodicFinite`, `PaperLib.Height.unicritical_preperiodic_ncard_le`, and `rat_*` specializations: Quasi-scaling bounds and Morton--Silverman consequences for unicritical polynomials `z ↦ z ^ d + c` over number fields and `ℚ`.
- `PaperLib.Height.quadNegOne_*`, `PaperLib.Height.dynamicalHeight_sharpness_family`, and `PaperLib.Height.degOne_*`: Arithmetic dynamics benchmarks for `z ↦ z ^ 2 - 1` over `ℚ`, parametric sharpness of the proximity bound, and `d = 1` counterexamples.

**Sources**: [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*


### Projective `x`-line pairs, Montgomery ladder heights, and Mordell–Weil scaling

`PaperLib.Dynamics.Arithmetic.MontgomeryLadderHeightInterop.MontgomeryProjectivePairHeightScalingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Arithmetic/MontgomeryLadderHeightInterop/MontgomeryProjectivePairHeightScalingBridge.lean) · 30 public theorems · 1 definitions · 703 lines

This module bridges Montgomery `x`-only projective coordinates (`TauCeti.Montgomery.Pair`, `TauCeti.Montgomery.double`, `TauCeti.Montgomery.coordinates`, and `TauCeti.Montgomery.LadderRel`) with Mathlib's projective and naïve heights (`Height.logHeight`, `Projectivization.logHeight`, `WeierstrassCurve.Affine.Point.naiveHeight`) and TauCeti's canonical-height and Mordell–Weil pairing theory (`Point.canonicalHeight`, `neronTatePairingModTorsion`, `WeierstrassCurve.Affine.regulator`).

**Main definitions and results**

- In namespace `NumberTheory.MordellWeilMontgomeryInterop`:
- `montgomeryPairVecEquiv`: equivalence between raw Montgomery pairs `TauCeti.Montgomery.Pair R` and coordinate vectors `Fin 2 → R`.
- `montgomeryPair_vec_homogScaling_equiv`: projective equivalence on nonzero pairs via nonzero scalar multipliers and scaling invariance of `toProj`.
- `montgomeryPair_mulHeight_smul`, `montgomeryPair_logHeight_smul`, and `montgomeryPair_logHeight_eq_of_toProj_eq`: invariance of multiplicative and logarithmic heights under nonzero scaling and projective equivalence.
- `montgomeryDouble_vec_smul` and `montgomeryDouble_logHeight_smul`: degree-4 homogeneity of Montgomery doubling on coordinate vectors and logarithmic height invariance under nonzero scaling.
- `montgomeryCoordinates_logHeight_sub_naiveHeight_le` and `montgomeryCoordinates_logHeight_unitB_eq_naiveHeight`: bounded deviation `≤ Height.logHeight₁ B` between Montgomery projective `x`-height and the Weierstrass naïve height, with exact equality when `B = 1`.
- `montgomeryLadder_logHeight_eq_nsmul`: logarithmic height invariance along `TauCeti.Montgomery.LadderRel`.
- `tendsto_montgomeryCoordinates_two_pow_logHeight_div_four_pow`: dynamical limit recovery of the Néron–Tate canonical height from `2^n`-scaled Montgomery pairs.
- `neronTatePairing_quadraticallyDoubles_simp`: quadratic doubling and bilinearity scaling of `neronTatePairingModTorsion`.
- `rankZeroMontgomery_regulatorOne_witness`: unconditional explicit 2-descent verification that the Montgomery curve `y² = x³ + x² + x` over `ℚ` (`TauCeti.Montgomery.model 1 1`) is elliptic, has Mordell–Weil rank `0`, and has regulator `1`.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Montgomery 1987](https://doi.org/10.1090/s0025-5718-1987-0866113-7), *Speeding the Pollard and elliptic curve methods of factorization*; [Call & Silverman 1993](https://openalex.org/W173819425), *Canonical heights on varieties with morphisms*


### Silverman–Tate Canonical Heights, Algebraic Preperiodicity, Involution Pairs, and Family Variation

`PaperLib.Dynamics.Arithmetic.SilvermanTate.SilvermanTateHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Arithmetic/SilvermanTate/SilvermanTateHeight.lean) · 41 public theorems · 6 definitions · 1,373 lines

This module extends `Height.dynamicalHeight` with Cauchy rate bounds, Northcott nonnegativity, and single-map preperiodicity characterizations; constructs the absolute Silverman–Tate canonical height `Projectivization.absCanonicalAlgClosedHomogHeight` over arbitrary characteristic-zero algebraic extensions (including `AlgebraicClosure ℚ`); develops Silverman's (1991) canonical heights `Height.involutionPairPlusHeight` and `Height.involutionPairMinusHeight` for pairs of non-commuting involutions; and establishes uniform family-variation bounds with concrete Markov and quadratic-family witnesses under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Cauchy rate, Northcott nonnegativity, and preperiodicity for `Height.dynamicalHeight`**: `Height.abs_iterate_div_pow_sub_le`, `Height.dynamicalHeight_nonneg_of_northcott`, `Height.dynamicalHeight_eq_zero_iff_mem_singlePreperiodicSet`.
2. **Projective morphisms over algebraic extensions**: `Projectivization.absCanonicalAlgClosedHomogHeight`, `_def`, `Projectivization.isQuasiScalingHeight_absTupleHeight_algClosedHomogEvalMap`, `@[simp] Projectivization.absCanonicalAlgClosedHomogHeight_algClosedHomogEvalMap`, `Projectivization.absCanonicalAlgClosedHomogHeight_iterate`, `Projectivization.exists_abs_absCanonicalAlgClosedHomogHeight_sub_logTupleHeight_le`, `Projectivization.absCanonicalAlgClosedHomogHeight_nonneg`, `Projectivization.absCanonicalAlgClosedHomogHeight_eq_div_finrank`, and `Projectivization.absCanonicalAlgClosedHomogHeight_eq_zero_iff_preperiodic`.
3. **Pairs of non-commuting involutions (Silverman 1991)**: `Height.involutionPairEigenvalue` (with `_def`, `_one_lt`, `_sq_eq`, `_add_inv`), `Height.involutionPairPlusHeight` and `Height.involutionPairMinusHeight` (with `_def`, `_isQuasiScaling`, `_comp`, `_apply_snd`, `_apply_fst`, `_nonneg`), `Height.involutionPairHeight_eq_zero_iff_preperiodic`, and the concrete Markov involution-pair non-vacuity witness `Height.involutionPairHeight_markov_witness`.
4. **Family variation bounds and quadratic family witness**: `Height.canonicalHeightPair_familyVariation_bound`, `Projectivization.projectiveMorphism_familyVariation_bound`, `MvPolynomial.quadFamilyPoly` / `MvPolynomial.quadFamilyCofactor` (with full `_def`/evaluation APIs), and `Projectivization.absCanonicalAlgClosedHomogHeight_quadFamily_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`abs_iterate_div_pow_sub_le`, `dynamicalHeight_nonneg_of_northcott`, `dynamicalHeight_eq_zero_iff_mem_singlePreperiodicSet`, `absCanonicalAlgClosedHomogHeight`, `absCanonicalAlgClosedHomogHeight_def`, `isQuasiScalingHeight_absTupleHeight_algClosedHomogEvalMap`, `absCanonicalAlgClosedHomogHeight_algClosedHomogEvalMap`, `absCanonicalAlgClosedHomogHeight_iterate`, `exists_abs_absCanonicalAlgClosedHomogHeight_sub_logTupleHeight_le`, `absCanonicalAlgClosedHomogHeight_nonneg`, `absCanonicalAlgClosedHomogHeight_eq_div_finrank`, `absCanonicalAlgClosedHomogHeight_eq_zero_iff_preperiodic`, `involutionPairEigenvalue`, `involutionPairEigenvalue_def`, `involutionPairEigenvalue_one_lt`, `involutionPairEigenvalue_sq_eq`, `involutionPairEigenvalue_add_inv`, `involutionPairPlusHeight`, `involutionPairPlusHeight_def`, `involutionPairMinusHeight`, `involutionPairMinusHeight_def`, `involutionPairPlusHeight_isQuasiScaling`, `involutionPairMinusHeight_isQuasiScaling`, `involutionPairPlusHeight_comp`, `involutionPairMinusHeight_comp`, `involutionPairPlusHeight_apply_snd`, `involutionPairPlusHeight_apply_fst`, `involutionPairPlusHeight_nonneg`, `involutionPairMinusHeight_nonneg`, `involutionPairHeight_eq_zero_iff_preperiodic`, `involutionPairHeight_markov_witness`, `canonicalHeightPair_familyVariation_bound`, `projectiveMorphism_familyVariation_bound`, `quadFamilyPoly`, `quadFamilyPoly_def`, `quadFamilyPoly_zero`, `quadFamilyPoly_one`, `quadFamilyCofactor`, `quadFamilyCofactor_def`, `quadFamilyCofactor_zero_zero` …

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Call & Silverman 1993](https://openalex.org/W173819425), *Canonical heights on varieties with morphisms*; [Silverman 1991](https://doi.org/10.1007/bf01232270), *Rational points on K3 surfaces: a new canonical height*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*


