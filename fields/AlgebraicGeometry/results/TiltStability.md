# Tilt Stability

Area `PaperLib.AlgebraicGeometry.TiltStability` of DeepMind's PaperLib: 5 modules, 295 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChernShift` | 75 | Exponential Chern-Character Shifts, Tilt Discriminants, and BMT Quadratic Forms |
| `DoubleTilt` | 27 | BMT Double-Tilted Hearts, Rotated Central Charges, and Zero-Slope Equivalence |
| `ParabolicPlane` | 79 | Parabolic Upper Half-Plane, Linearized BMT Forms, Safe Areas, and Parabolic Reduction |
| `SlicingOrder` | 47 | Strict Upper-Bounded Slices and Chunyi Li's Partial Orders on Slicings |
| `WeakStability` | 67 | Weak Bridgeland Stability Functions and the Weak Heart–Slicing Correspondence |

### Exponential Chern-Character Shifts, Tilt Discriminants, and BMT Quadratic Forms

`PaperLib.AlgebraicGeometry.TiltStability.ChernShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TiltStability/ChernShift.lean) · 75 public theorems · 12 definitions · 1,000 lines

Flags: 1 formalization caveat

This module develops the domain-agnostic real-vector and calculus core of tilt-stability for degree-truncated Chern character vectors `v : Fin 4 → ℝ` (`v 0, v 1, v 2, v 3` modeling `H^n · ch_0, H^{n-1} · ch_1, H^{n-2} · ch_2, H^{n-3} · ch_3`):

1. **Exponential Chern character twist (`tiltShift`)**: the unipotent linear equivalence `tiltShift b : (Fin 4 → ℝ) ≃ₗ[ℝ] (Fin 4 → ℝ)` sending `v` to `e^{-b} · v`, with its one-parameter group law `tiltShift_tiltShift`, inverse `(tiltShift b).symm = tiltShift (-b)`, and complete componentwise `@[simp]` API.
2. **Bogomolov and ε-discriminants, central charge, and tilt slope**: `bogomolovDisc`, `epsDisc`, their shift-invariance under `tiltShift`, `tiltCentralCharge`, `tiltSlope`, cross-product slope comparison lemmas, and the Lorentzian subadditivity inequality `√Δ̄_ε(u) + √Δ̄_ε(w) ≤ √Δ̄_ε(u + w)` for equal-slope positive-imaginary vectors when `ε ≤ α²`.
3. **BMT quadratic forms and Γ-BMT surplus identity**: `bmtQuadraticForm`, `epsBMTQuadraticForm`, and `gammaBMTForm`, the exact nonnegative algebraic surplus identity relating `gammaBMTForm` to `bmtQuadraticForm`, and the zero-slope quadratic-form reduction along the Bertram semicircle.
4. **Zero-slope hyperbola calculus and propagation**: explicit parameterization `zeroSlopeShift` of the zero-slope curve `ν_{√t, b(t)}(v) = 0`, its exact `HasDerivAt` laws for the shifted Chern coordinates and BMT defect functionals, and Mean-Value-Theorem monotonicity/propagation bounds.
5. **Slope-gap quadratic bounds and Bertram semicircle intersections**: sharp quadratic inequalities for the `(α, ε)` slope gap and exact intersection/separation criteria for Bertram semicircles and vertical walls in the `(β, α)` upper half-plane.
6. **Authentic nontrivial witnesses**: concrete numeric witnesses in `Fin 4 → ℝ` verifying shift invariance, strict `√Δ̄_ε` subadditivity, positive and negative sign separation for `bmtQuadraticForm`, and non-vacuity of the zero-slope hyperbola.

**Main declarations**

- `AlgebraicGeometry.TiltStability.tiltShift`, `tiltShift_apply_zero`, `tiltShift_apply_one`, `tiltShift_apply_two`, `tiltShift_apply_three`, `tiltShift_zero`, `tiltShift_tiltShift`, `tiltShift_symm`, `tiltShift_add`, `tiltShift_smul`.
- `AlgebraicGeometry.TiltStability.bogomolovDisc`, `epsDisc`, `bogomolovDisc_tiltShift`, `epsDisc_tiltShift`, `tiltCentralCharge`, `tiltSlope`, `sqrt_epsDisc_add_le`, `epsDisc_le_epsDisc_add_left`, `epsDisc_le_epsDisc_add_right`, `epsDisc_add_nonneg`.
- `AlgebraicGeometry.TiltStability.bmtQuadraticForm`, `epsBMTQuadraticForm`, `gammaBMTForm`, `gammaBMTForm_sub_bmtQuadraticForm`, `bmtQuadraticForm_nonneg_imp_gammaBMTForm_nonneg`, `epsBMTQuadraticForm_of_zero_slope_bound`, `bmtQuadraticForm_of_zero_slope_bound`.
- `AlgebraicGeometry.TiltStability.zeroSlopeShift`, `zeroSlopeV1`, `hasDerivAt_zeroSlopeV1`, `hasDerivAt_zeroSlopeShift`, `hasDerivAt_zeroSlopeDefect`, `hasDerivAt_zeroSlopeGammaDefect`, `zeroSlopeDefect_propagate_le`, `zeroSlopeDefect_propagate_ge`, `zeroSlopeGammaDefect_antitoneOn`.
- `AlgebraicGeometry.TiltStability.slopeGap_upper_of_quadratic`, `slopeGap_lower_of_quadratic`, `bertramSemicircleSq`, `bertramSemicircle_tiltShift_eq_zero`, `exists_bertramSemicircle_intersection`, `exists_bertramSemicircle_vertical_intersection`.
- `AlgebraicGeometry.TiltStability.tiltShift_nontrivial_witness`, `sqrt_epsDisc_strict_subadd_witness`, `bmtQuadraticForm_sign_separation_witness`, `zeroSlopeShift_nontrivial_witness`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Bayer, Macrì & Toda 2013](https://doi.org/10.1090/s1056-3911-2013-00617-7), *Bridgeland stability conditions on threefolds I: Bogomolov-Gieseker type inequalities*; [Macrì 2014](https://doi.org/10.2140/ant.2014.8.173), *A generalized Bogomolov–Gieseker inequality for the three-dimensional projective space*; [Bayer, Bertram, Macrì & Toda 2014](https://doi.org/10.1090/s1056-3911-2014-00637-8), *Bridgeland stability conditions on threefolds II: An application to Fujita's conjecture*; [Maciocia 2014](https://doi.org/10.4310/ajm.2014.v18.n2.a5), *Computing the walls associated to Bridgeland stability conditions on projective surfaces*


### BMT Double-Tilted Hearts, Rotated Central Charges, and Zero-Slope Equivalence

`PaperLib.AlgebraicGeometry.TiltStability.DoubleTilt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TiltStability/DoubleTilt.lean) · 27 public theorems · 5 definitions · 739 lines

Domain-agnostic Bayer–Macrì–Toda (BMT) double-tilt construction on degree-truncated Chern vectors `Fin 4 → ℝ` and on triangulated categories, establishing the Happel–Reiten–Smalø tilted heart at phase `1 / 2` (slope `0`), the rotated central charge `bmtCentralCharge`, and the exact categorical equivalence between zero-slope weak semistability and double-tilted Bridgeland semistability.

**Main declarations**

- `AlgebraicGeometry.TiltStability.bmtCentralCharge`, `AlgebraicGeometry.TiltStability.im_bmtCentralCharge_eq_neg_re_tiltCentralCharge`, `AlgebraicGeometry.TiltStability.im_bmtCentralCharge_eq_zero_iff_tiltSlope_eq_zero`, `AlgebraicGeometry.TiltStability.re_bmtCentralCharge_pos_of_bmtQuadraticForm_nonneg`, `AlgebraicGeometry.TiltStability.bmtCentralCharge_sign_witness`.
- `WeakBridgelandPreStability.doubleTiltTStructure`, `WeakBridgelandPreStability.doubleTiltTStructure_eq_hrsTilt`, `WeakBridgelandPreStability.mem_heart_inter_doubleTiltHeart_iff`, `WeakBridgelandPreStability.mem_doubleTiltHeart_iff_heartTorsion`, `WeakBridgelandPreStability.mem_heart_inter_doubleTiltHeart_shift_one_iff`, `WeakBridgelandPreStability.mem_doubleTiltHeart_shift_one_iff_heartTorsionFree`, `WeakBridgelandPreStability.isZero_of_mem_heart_of_shift_mem_doubleTiltHeart`.
- `WeakBridgelandPreStability.isWeakSemistable_half_iff_isDoubleTiltSemistable_shift`, `WeakBridgelandPreStability.isWeakSemistable_half_iff_exists_doubleTiltSlice`.
- `CategoryTheory.Triangulated.boundedDerivedRatQuarterTurnWeakPreStability`, `CategoryTheory.Triangulated.boundedDerivedRatDoubleTiltPreStability`, `CategoryTheory.Triangulated.boundedDerivedRatDoubleTilt_witnesses`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bayer, Macrì & Toda 2013](https://doi.org/10.1090/s1056-3911-2013-00617-7), *Bridgeland stability conditions on threefolds I: Bogomolov-Gieseker type inequalities*; [Happel, Reiten & Smalø 1996](https://doi.org/10.1090/memo/0575), *Tilting in abelian categories and quasitilted algebras*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Bayer, Bertram, Macrì & Toda 2014](https://doi.org/10.1090/s1056-3911-2014-00637-8), *Bridgeland stability conditions on threefolds II: An application to Fujita's conjecture*; [Macrì 2014](https://doi.org/10.2140/ant.2014.8.173), *A generalized Bogomolov–Gieseker inequality for the three-dimensional projective space*


### Parabolic Upper Half-Plane, Linearized BMT Forms, Safe Areas, and Parabolic Reduction

`PaperLib.AlgebraicGeometry.TiltStability.ParabolicPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TiltStability/ParabolicPlane.lean) · 79 public theorems · 12 definitions · 954 lines

Flags: 4 formalization caveats

This module develops the `(b, w)`-parabolic stability plane geometry for degree-truncated real Chern character vectors `v : Fin 4 → ℝ` (`v 0, v 1, v 2, v 3` modeling `H^n · ch_0, H^{n-1} · ch_1, H^{n-2} · ch_2, H^{n-3} · ch_3`):

1. **Parabolic upper half-plane & projections**: `parabolicRegion`, `parabolicProj`, `parabolicSecondaryProj`, and `parabolicProj v ∉ parabolicRegion ↔ 0 ≤ bogomolovDisc v`.
2. **Weak stability slope in `WithTop ℝ`**: `parabolicSlope`, bridge to `tiltSlope`, cross-product comparisons, seesaw laws, `w`-monotonicity, and wall collinearity.
3. **Linearized BMT form**: `parabolicBMTForm`, bridge to `bmtQuadraticForm`, affine-linearity in `(b, w)`, vanishing at `Π(v)` and `Π'(v)`, and `w`-monotonicity.
4. **Twist equivariance**: `parabolicTwist` and `(parabolicTwist, tiltShift)` equivariance.
5. **Strict Lorentzian discriminant contraction**: summand monotonicity and wall equality dichotomy.
6. **Safe line & safe area**: `safeLineRoots`, `safeLineVal`, `safeArea`, `parabolicWallRoots`, root specification/uniqueness, rank-zero formula, and chord characterizations.
7. **Unified parabolic reduction**: `parabolicReductionPoint` and wall comparison preservation.
8. **Authentic nontrivial witnesses**: concrete vectors in `Fin 4 → ℝ` witnessing all results.

**Main declarations**

- `AlgebraicGeometry.TiltStability.parabolicRegion`, `parabolicProj`, `parabolicSecondaryProj`, `parabolicProj_notMem_parabolicRegion_iff`, `parabolicSlope`, `parabolicSlope_eq_tiltSlope_add`, `parabolicSlope_add_le_iff`, `parabolicSlope_add_eq_iff`, `parabolicSlope_eq_iff_collinear`.
- `AlgebraicGeometry.TiltStability.parabolicBMTForm`, `parabolicBMTForm_eq_bmtQuadraticForm`, `parabolicBMTForm_eq_linear`, `parabolicTwist`, `parabolicSlope_tiltShift`, `parabolicBMTForm_tiltShift`, `bogomolovDisc_le_add_left`, `bogomolovDisc_le_add_right`, `bogomolovDisc_lt_add_iff`, `bogomolovDisc_strict_lt_of_add_equal_slope`.
- `AlgebraicGeometry.TiltStability.safeLineRoots`, `safeLineVal`, `safeArea`, `parabolicWallRoots`, `safeLineRoots_spec`, `safeArea_iff_chord_gt`, `safeArea_iff_wallRoots_ineq`, `parabolicReductionPoint`, `parabolicReductionPoint_same_wall`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Li 2019](https://doi.org/10.1007/s00222-019-00888-z), *On stability conditions for the quintic threefold*; [Macrì 2014](https://doi.org/10.2140/ant.2014.8.173), *A generalized Bogomolov–Gieseker inequality for the three-dimensional projective space*; [Maciocia 2014](https://doi.org/10.4310/ajm.2014.v18.n2.a5), *Computing the walls associated to Bridgeland stability conditions on projective surfaces*; [Bayer, Macrì & Toda 2013](https://doi.org/10.1090/s1056-3911-2013-00617-7), *Bridgeland stability conditions on threefolds I: Bogomolov-Gieseker type inequalities*


### Strict Upper-Bounded Slices and Chunyi Li's Partial Orders on Slicings

`PaperLib.AlgebraicGeometry.TiltStability.SlicingOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TiltStability/SlicingOrder.lean) · 47 public theorems · 13 definitions · 694 lines

Develops strict upper-bounded slice subcategories `Slicing.sliceIio` (`P(< c)`) and Chunyi Li's weak and strict partial orders `Slicing.PhaseLE` (`⪯`) and `Slicing.PhaseLT` (`≺`) on slicings of triangulated categories, together with their extremal Harder–Narasimhan phase characterizations, order and translation equivariance properties, and unit-ball displacement implications from Bridgeland's extended slicing metric `Slicing.edist`.

**Main declarations**

- `CategoryTheory.Triangulated.Slicing.sliceIio`: strict upper-bounded slice `P(< c)`.
- `CategoryTheory.Triangulated.Slicing.PhaseLE`, `CategoryTheory.Triangulated.Slicing.PhaseLT`: Chunyi Li's weak and strict partial orders on slicings.
- `Slicing.phaseLE_iff_sliceIic_le`, `Slicing.phaseLE_iff_topPhase_le`, `Slicing.phaseLE_iff_botPhase_le`, `Slicing.phaseLE_iff_topPhase_and_botPhase_le`.
- `Slicing.phaseLT_iff_sliceIic_le_sliceIio`, `Slicing.phaseLT_iff_topPhase_lt`, `Slicing.phaseLT_iff_botPhase_lt`, `Slicing.phaseLT_iff_topPhase_and_botPhase_lt`.
- `Slicing.PhaseLE.refl`, `Slicing.PhaseLE.trans`, `Slicing.PhaseLE.antisymm`, `Slicing.PhaseLT.irrefl`, `Slicing.PhaseLT.phaseLE`, `Slicing.PhaseLT.trans`, `Slicing.PhaseLE.trans_lt`, `Slicing.PhaseLT.trans_le`.
- `Slicing.phaseLE_translate_iff`, `Slicing.phaseLT_translate_iff`, `Slicing.phaseLE_translate_neg_of_edist_le`, `Slicing.translate_phaseLE_of_edist_le`, `Slicing.phaseLT_translate_neg_of_edist_lt`, `Slicing.translate_phaseLT_of_edist_lt`, `Slicing.phaseLT_translate_neg_one_of_edist_lt_one`, `Slicing.translate_one_phaseLT_of_edist_lt_one`.
- `CategoryTheory.boolGradedRatWeakStabilityFunction`, `CategoryTheory.boolGradedRatWeakStability_witnesses`, `CategoryTheory.Triangulated.boolGradedRatWeakPreStability`, `CategoryTheory.Triangulated.boolGradedRatWeakPreStability_witnesses`: authentic strictly weak stability and slicing-order witnesses.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Li 2019](https://doi.org/10.1007/s00222-019-00888-z), *On stability conditions for the quintic threefold*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*


### Weak Bridgeland Stability Functions and the Weak Heart–Slicing Correspondence

`PaperLib.AlgebraicGeometry.TiltStability.WeakStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TiltStability/WeakStability.lean) · 67 public theorems · 20 definitions · 1,011 lines

Flags: 2 formalization caveats

Weak abelian stability functions, weak Bridgeland pre-stability conditions, the round-trip weak heart–slicing correspondence on essentially small triangulated categories.

**Main declarations**

- `Complex.MemWeakUpperHalfPlane`, `Complex.weakPhase`: weak upper half-plane and see-saw laws.
- `CategoryTheory.WeakAbelianStabilityFunction`, `CategoryTheory.IsWeakZSemistable`, `CategoryTheory.WeakAbelianHarderNarasimhanChain`, `HasHarderNarasimhan`: weak abelian stability.
- `CategoryTheory.Triangulated.WeakBridgelandPreStability`, `heartWeakStabilityFunction`, `TStructure.slicingOfHeartWeakStability`, `ofHeartWeakStability`: weak heart correspondence.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Toda 2010](https://doi.org/10.1090/s0894-0347-10-00670-3), *Curve counting theories via stable objects I. DT/PT correspondence*; [Bayer, Macrì & Toda 2013](https://doi.org/10.1090/s1056-3911-2013-00617-7), *Bridgeland stability conditions on threefolds I: Bogomolov-Gieseker type inequalities*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Bridgeland 2008](https://doi.org/10.1215/s0012-7094-08-14122-5), *Stability conditions on K3 surfaces*


