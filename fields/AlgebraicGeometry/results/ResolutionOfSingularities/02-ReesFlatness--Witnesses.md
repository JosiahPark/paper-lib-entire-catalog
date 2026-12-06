# Resolution Of Singularities — ReesFlatness – Witnesses

Area `PaperLib.AlgebraicGeometry.ResolutionOfSingularities` of DeepMind's PaperLib: 130 modules, 1,729 public theorems, 414 definitions. This file is part 2 of 2 (30 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ReesFlatness` | 4 | Uniform Generic Flatness via Rees Algebras and Fixed-Support Nakayama Nonvanishing |
| `RegularBlowupDim` | 12 | Regular Subscheme Blowup Dimension Bounds and Closed-Immersion Stalk Quotients |
| `RegularCurveBlowup` | 10 | Strict Transform of Regular Curves on Affine Charts of a Surface Point Blowup |
| `RegularCurveContact` | 30 | Regular Curves and Pairwise Contact Multiplicity on 2-Dimensional Regular Local Rings |
| `RegularCurveSnc` | 13 | Regular Normal Crossings Resolution of Regular Curve Unions on Regular Surfaces |
| `RegularSurfaceLog` | 3 | Log Resolution of Divisors on Regular Noetherian Surfaces |
| `SeparatingCohen` | 1 | Separating Cohen Noether Normalization in Dimension Two |
| `SkodaMultiplier` | 15 | Skoda's Theorem for Test Ideals and Valuative Multiplier Ideals |
| `SpaceCurveBlowup` | 19 | Local Stalk, Specialization, and Closed-Point Dimension for 3D Space-Curve Blowups |
| `SpaceCurveDelta` | 8 | 3D Local Space-Curve `δ`-Drop and Regular Space-Curve Stability |
| `SpaceCurveFiber` | 22 | Commutative-Algebraic Fiber Classification for 3D Space-Curve Blowups |
| `SpaceCurveGlobal` | 2 | Global Phase I: Equimultiple-Curve Desingularization via `δ`-Invariant Induction |
| `SpaceCurveLocal` | 14 | Local 1D `δ`-Drop and 3D Space-Curve Strict-Transform Chart Geometry |
| `SpaceCurveLocus` | 10 | Separating Derivations, Closed Equimultiple Locus, and Chart Bridges for Space Curves |
| `SpaceCurveOrder` | 2 | Zariski–Nagata Height-2 Order Inequality in 3D Regular Local Rings |
| `SpaceCurvePhase` | 2 | Point and Finite-Points Blowup Regularity of Space Curves |
| `SpaceCurveRegular` | 3 | Regular-Curve Blowup Regularity and Uniqueness for 3D Hypersurfaces |
| `StrictTransformStalk` | 5 | Strict-Transform Stalk Computation on Affine Blowup Charts |
| `SurfaceBlowupTower` | 27 | Global Point Blowups and Regular Normal Crossings Stability on Regular Surfaces |
| `SurfaceComponents` | 7 | Blowup Descent, Isolated Singularities, and Reduced-to-Integral Surface Reduction |
| `SurfaceGlue` | 6 | Excellence Permanence, Analytic Normality, Flat Blowup Descent, and Surface Gluing |
| `SurfaceOracle` | 3 | Local Complete Normal Surface Blowup Oracle |
| `SurfacePointBlowup` | 15 | Local Algebra of Point Blowups of 2-Dimensional Regular Local Rings |
| `SurfacePrincipalization` | 16 | Zariski Principalization of Ideal Sheaves on Regular Surfaces |
| `SurfaceResolution` | 4 | Surface Log Resolution Assembly and N-1 Curve Stability |
| `TangentCone/Basic` | 24 | Affine Normal Cones, Zariski Tangent Cones, and Adic Order Multiplicativity |
| `TangentCone/RegularBlowup` | 19 | Regular-Center Blowups and Concrete Tangent-Cone Witnesses |
| `TauMonotonicity` | 5 | Coordinate Invariance and Point-Blowup Monotonicity of Directrix Dimension |
| `WeakTransformColength` | 8 | Weak-Transform Colength Drop on Affine Charts of a Surface Point Blowup |
| `Witnesses` | 15 | Base Cases and Hypothesis-Sharpness Witnesses for Resolution of Singularities |

### Uniform Generic Flatness via Rees Algebras and Fixed-Support Nakayama Nonvanishing

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.ReesFlatness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/ReesFlatness.lean) · 4 public theorems · 1 definitions · 855 lines

This module establishes the commutative-algebraic ingredients used to separate distinct multiplier ideals uniformly on fibers of an integral model:

1. **Uniform Generic Flatness via Rees Algebras** (`exists_basicOpen_flat_quot_pow_mul`): For a finite-type `A`-algebra `R` over a Noetherian domain `A` and ideals `I, L : Ideal R`, the Rees subalgebra `ℛ = ⨁_{n ≥ 0} I^n T^n ⊆ R[T]` is of finite type over `A`. Applying generic freeness (`Module.freeLocus_mem_nhds_of_mem_minimalPrimes`) to the cyclic `ℛ`-modules `ℛ ⧸ (I · ℛ)` and `ℛ ⧸ (L · ℛ)` yields a single nonzero `a : A` on whose basic open every degree-`n` graded retract `I^n ⧸ I^{n+1}` and `I^n ⧸ (I^n * L)` is flat over `A_t`. Induction on `n` via short exact sequences (`Function.Exact.flat_of_injective_of_surjective`) gives uniform flatness of `A_t ⊗[A] (R ⧸ (I^n * L))` for all `n : ℕ`.
2. **Saturation Transfer** (`flat_baseChange_quot_of_le_of_map_eq_fractionRing`): Since `A_t`-flat modules are `A_t`-torsion-free, if `L ≤ K_id` have the same extension to `K ⊗[A] R` (`K = Frac A`), then `A_t ⊗[A] (R ⧸ L)` is isomorphic to `A_t ⊗[A] (R ⧸ K_id)` and hence flat over `A_t`.
3. **Fixed-Support Nakayama Nonvanishing** (`nontrivial_tensor_of_annihilator_le_prime` and `nontrivial_residue_of_free_of_fractionRing`): If a finite `R`-module `N` has an element `n₀` whose annihilator lies in a prime ideal `𝔭` and `κ ⊗[A] (R ⧸ 𝔭)` is nontrivial over a field `κ`, then `κ ⊗[A] N` is nontrivial.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_basicOpen_flat_quot_pow_mul`, `flat_baseChange_quot_of_le_of_map_eq_fractionRing`, `nontrivial_tensor_of_annihilator_le_prime`, `nontrivial_residue_of_free_of_fractionRing`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Regular Subscheme Blowup Dimension Bounds and Closed-Immersion Stalk Quotients

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.RegularBlowupDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/RegularBlowupDim.lean) · 12 public theorems · 1 definitions · 613 lines

This module provides two foundational pieces for embedded hypersurface resolution towers:

1. **Closed-immersion stalk quotients**: for any closed immersion `ι : X ⟶ W`, the stalk `𝒪_{X, x}` is canonically isomorphic to `𝒪_{W, ι x} ⧸ ι.ker.stalkIdeal (ι x)`, and `I.subscheme` is regular iff every stalk quotient `𝒪_{W, w} ⧸ I.stalkIdeal w` (`w ∈ I.support`) is a regular local ring.
2. **Regularity and Krull dimension bounds for blowups along regular subschemes**: blowing up a regular scheme `W` of Krull dimension `≤ d` along an ideal sheaf `I` with `IsRegular I.subscheme` preserves `IsRegular` and `topologicalKrullDim ≤ d`. In particular, blowing up a closed point or a regular curve on a regular 3-fold preserves regularity and `topologicalKrullDim ≤ 3`.

**Public declarations** (extracted from source; the module docstring lists none)

`isLocalization_powers_algebraMap_affineBlowup`, `ringKrullDim_localization_le`, `isClosedImmersion_app_surjective`, `ker_stalkMap_eq_stalkIdeal`, `stalkQuotEquiv`, `isRegular_subscheme_iff_forall_stalk_quotient`, `map_stalkIso_stalkIdeal_ofIdealTop`, `ringKrullDim_affineBlowup_of_regularSystem_le`, `isRegular_and_dim_blowup_of_isRegular_subscheme`, `isRegular_subscheme_pointIdeal`, `isRegular_and_dim_pointBlowup_le_three`, `isRegular_subscheme_regularCurve`, `isRegular_and_dim_regularCurveBlowup_le_three`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*


### Strict Transform of Regular Curves on Affine Charts of a Surface Point Blowup

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.RegularCurveBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/RegularCurveBlowup.lean) · 10 public theorems · 1 definitions · 1,387 lines

For a 2-dimensional regular local ring `(A, 𝔪)` with regular system of parameters `hxy : Ideal.span {x, y} = 𝔪`, this module analyzes the strict transforms of regular curve germs `p = Ideal.span {t}` (`t ∈ 𝔪 \ 𝔪²`) on the affine blowup charts `B_x = A[𝔪/x]` and `B_y = A[𝔪/y]`:

1. `strictParam hxy ht`: the element `t_x ∈ B_x` satisfying `x * t_x = t`.
2. `exists_quotientStrictParamEquiv`, `strictParam_isMaximal_and_unique`, and `strictParam_local_spec`: whenever `t_x` meets the exceptional divisor `V(x)`, it vanishes at a unique maximal ideal `P_t = (x, t_x)` of `B_x`, giving an isomorphism `A ⧸ (t) ≃+* (B_x)_{P_t} ⧸ (t_x)` and transverse intersection `curveContact (x) (t_x) = 1`.
3. `curveContact_strictParam_eq_sub_one`: if two distinct regular curves `t₁, t₂` both vanish at a prime `P` of `B_x` containing `x`, then `2 ≤ curveContact (t₁) (t₂)` and their strict transforms at `P` have exact contact `curveContact (t₁) (t₂) - 1`.
4. `strictParam_chart_trichotomy` & `minimalPrimes_blowup_chart`: complete minimal-prime classification of the reduced total transform on `B_x` (and symmetrically at `infinityIdeal hxy` on `B_y`).

**Public declarations** (extracted from source; the module docstring lists none)

`strictParam`, `mul_strictParam`, `strictParam_eq_of_decomp`, `strictParam_notMem_of_coeff_mem`, `exists_quotientStrictParamEquiv`, `strictParam_isMaximal_and_unique`, `strictParam_local_spec`, `strictParam_quotient_atPrime_equiv`, `curveContact_strictParam_eq_sub_one`, `strictParam_chart_trichotomy`, `minimalPrimes_blowup_chart`

**Sources**: [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Zariski 1938](https://doi.org/10.2307/2371550), *Polynomial Ideals Defined by Infinitely Near Base Points*; [Lipman 1975](https://doi.org/10.1090/pspum/029/0389901), *Introduction to resolution of singularities*


### Regular Curves and Pairwise Contact Multiplicity on 2-Dimensional Regular Local Rings

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.RegularCurveContact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/RegularCurveContact.lean) · 30 public theorems · 4 definitions · 955 lines

Flags: 1 formalization caveat

This module defines regular curve germs (`RegularCurve`) and pairwise intersection multiplicities (`curveContact`) in a 2-dimensional regular local ring `(A, 𝔪)`, and establishes the exact characterization of locally regular normal crossings ideals via their minimal primes:

1. `RegularCurve p`: `p = Ideal.span {t}` for some `t ∈ 𝔪 \ 𝔪²`.
2. `curveContact p q`: `(Module.length A (A ⧸ (p ⊔ q))).toNat`. For distinct regular curves `p ≠ q`, `1 ≤ curveContact p q` and `curveContact p q = 1 ↔ p ⊔ q = 𝔪`.
3. `minimalPrimes_of_localRNC` & `exists_localRNC_of_minimalPrimes`: a radical ideal `I : Ideal A` is locally RNC iff it has at most `2` minimal primes, all regular curves and pairwise transverse (`curveContact p q = 1`).

**Public declarations** (extracted from source; the module docstring lists none)

`RegularCurve`, `regularCurve_iff`, `curveContact`, `curveContact_comm`, `curveContact_top_left`, `curveContact_top_right`, `RegularCurve.map_ringEquiv`, `length_quotient_map_ringEquiv`, `curveContact_map_ringEquiv`, `RegularCurve.isPrime`, `RegularCurve.ne_bot`, `RegularCurve.le_maximalIdeal`, `RegularCurve.ne_maximalIdeal`, `RegularCurve.eq_of_le`, `curveContact_cast_eq`, `one_le_curveContact`, `curveContact_eq_one_iff`, `linearIndependent_toCotangentSpace_pair_iff`, `inf_span_singleton_eq_span_prod`, `radical_eq_span_prod_of_forall_regularCurve`, `minimalPrimes_of_localRNC`, `exists_localRNC_of_minimalPrimes`, `IsLocalRNC`, `idealContactExcess`, `sum_offDiag_eq_sum_erase`, `idealContactExcess_eq_sum_offDiag`, `map_radical_ringEquiv`, `minimalPrimes_map_ringEquiv`, `isLocalRNC_map_ringEquiv`, `idealContactExcess_map_ringEquiv`, `isLocalRNC_and_excess_zero_of_dim_le_one`, `idealContactExcess_eq_zero_iff`, `isLocalRNC_iff_minimalPrimes`, `idealContactExcess_blowup_formula`

**Sources**: [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Zariski 1938](https://doi.org/10.2307/2371550), *Polynomial Ideals Defined by Infinitely Near Base Points*; [Lipman 1975](https://doi.org/10.1090/pspum/029/0389901), *Introduction to resolution of singularities*


### Regular Normal Crossings Resolution of Regular Curve Unions on Regular Surfaces

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.RegularCurveSnc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/RegularCurveSnc.lean) · 13 public theorems · 4 definitions · 1,479 lines

This module resolves pairwise tangencies and higher-multiplicity intersections among regular curve components on any regular Noetherian surface `Y` (`topologicalKrullDim Y ≤ 2`) by a finite sequence of closed-point blowups (`IsPointBlowupTower`).

**Main results**

- `RegularCurveClosed`, `nonRNCLocus`, `stalkExcess`, `globalExcess`: global non-RNC locus and contact excess for a nowhere-dense closed subset `S ⊆ Y` whose coheight-2 minimal primes are all regular curves.
- `finite_nonRNCLocus`: finiteness of `nonRNCLocus S` on any regular Noetherian surface (without assuming `IsJ2Scheme`).
- `pointBlowup_step_props`: under a closed-point blowup at `y ∈ nonRNCLocus S`, `RegularCurveClosed` is preserved, `globalExcess` strictly drops whenever `0 < stalkExcess S y`, and when `stalkExcess S y = 0` both `globalExcess` is preserved and `(nonRNCLocus S).ncard` drops.
- `exists_pointBlowupTower_isRegularNormalCrossings_of_regularCurves`: two-stage point-blowup induction producing a point-blowup tower `f : Z ⟶ Y` making the reduced total transform `f⁻¹'(S) ∪ f.exceptionalLocus` a regular normal crossings divisor, isomorphic over every open where `S` is already RNC.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Lipman 1975](https://doi.org/10.1090/pspum/029/0389901), *Introduction to resolution of singularities*; [Lipman 1978](https://doi.org/10.2307/1971141), *Desingularization of Two-Dimensional Schemes*


### Log Resolution of Divisors on Regular Noetherian Surfaces

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.RegularSurfaceLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/RegularSurfaceLog.lean) · 3 public theorems · 0 definitions · 356 lines

This module assembles embedded regular-normal-crossings (RNC) resolution of divisors on regular Noetherian J-2 surfaces with `HasN1Curves` (`exists_pointBlowupTower_isRegularNormalCrossings_of_oracles`) from two modular point-blowup stages:

1. **Curve desingularization** (`hdesing`): eliminates isolated coheight-2 points and desingularizes all 1-dimensional irreducible components of `f₁⁻¹'(D.support) ∪ f₁.exceptionalLocus` via `δ`-invariant drop using `HasN1Curves` and `IsJ2Scheme`.
2. **Curve transversality and triple-point separation** (`htrans`): resolves pairwise tangencies and triple intersections among regular curve components to produce an RNC divisor `E` cutting out `f⁻¹'(D.support) ∪ f.exceptionalLocus`.

**Main declarations**

- `AlgebraicGeometry.exists_pointBlowupTower_isRegularNormalCrossings_of_oracles`: combines `hdesing` and `htrans` into the full regular-surface RNC resolution oracle required by `SurfaceResolution.lipman_surface_logResolution_of_oracles`.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Lipman 1978](https://doi.org/10.2307/1971141), *Desingularization of Two-Dimensional Schemes*


### Separating Cohen Noether Normalization in Dimension Two

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SeparatingCohen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SeparatingCohen.lean) · 1 public theorems · 0 definitions · 717 lines

This module proves that every two-dimensional complete Noetherian normal local domain `A` of equicharacteristic `(0, 0)` or `(p, p)` (with arbitrary, possibly imperfect residue field `k`) admits a finite injective local homomorphism `φ : k⟦X⟧⟦Y⟧ →+* A` surjecting onto `k` such that the induced extension of fraction fields `Frac(k⟦X⟧⟦Y⟧) → Frac(A)` is **separable**.

**Main Result**

- `AlgebraicGeometry.exists_separating_cohen_normalization_dim_two`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Zariski & Samuel 1960](https://doi.org/10.1007/978-3-662-29244-0), *Commutative Algebra*; [Cohen 1946](https://doi.org/10.1090/s0002-9947-1946-0016094-3), *On the Structure and Ideal Theory of Complete Local Rings*


### Skoda's Theorem for Test Ideals and Valuative Multiplier Ideals

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SkodaMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SkodaMultiplier.lean) · 15 public theorems · 1 definitions · 1,129 lines

This module establishes Skoda's theorem for generalized test ideals (`ideal_testIdeal_skoda`, `scheme_testIdeal_skoda`), generic separation of a pair of ideal sheaves on closed fibers over a fraction-field base (`exists_basicOpen_genericReduction_not_le_of_not_le`), Skoda's theorem for valuative multiplier ideals over `FractionRing A` deduced from large-characteristic agreement with test ideals (`multiplierIdeal_skoda_of_isFractionRing`), and the resulting finite-basis factorization of all multiplier ideals `𝒥(X, I^α) = I^n · J` (`exists_finset_multiplierIdeal_eq_pow_mul`).

**Main results**

- `ideal_pow_eq_bracketPow_mul_of_le`
- `ideal_testIdeal_skoda`
- `scheme_testIdeal_skoda`
- `exists_closedPoint_mem_basicOpen_ringChar_gt`
- `exists_basicOpen_genericReduction_not_le_of_not_le`
- `mul_multiplierIdeal_sub_one_le`
- `multiplierIdeal_skoda_of_isFractionRing`
- `exists_finset_multiplierIdeal_eq_pow_mul`

**Sources**: [Hara & Yoshida 2003](https://doi.org/10.1090/s0002-9947-03-03285-9), *A generalization of tight closure and multiplier ideals*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*


### Local Stalk, Specialization, and Closed-Point Dimension for 3D Space-Curve Blowups

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SpaceCurveBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SpaceCurveBlowup.lean) · 19 public theorems · 2 definitions · 1,244 lines

This module provides the scheme-theoretic stalk, specialization, normal-curve stability, and closed-point Krull-dimension foundations for `SpaceCurveGlobal.lean` (building on the pure-algebra fiber results in `SpaceCurveFiber.lean`):

1. **Curve regularity, specialization pullback, and normal-curve stability**:
- `IsRegularCurve`, `isRegularCurve_iff_forall_ne`, `coheight_and_dim_quotient_of_specializes_curve`.
- `exists_prime_le_of_specializes_of_isIso_stalkMap`: lifts specializations `z ⤳ ψ Q` into a chart `ψ : Spec (.of B) ⟶ Z` with isomorphic stalk map at `Q`.
- `isRegularCurve_strictTransform_of_notMem_support`: universal stability of regular 1D curves outside the blowup center under *any* blowup `I`, proved via DVR domination.
2. **Closed-point Krull dimension and 3D regular-curve fiber**:
- `ringKrullDim_localization_pointBlowup_of_isMaximal`, `closedPoint_stalkDim_eq_three_of_closedPointIdeal`.
- `ringKrullDim_localization_curveBlowup_of_isMaximal`, `curveBlowup_dim3_fiber_prime_notMem`, `closedPoint_stalkDim_eq_three_of_regularCurveBlowup`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsRegularCurve`, `isRegularCurve_iff_isRegular`, `stalkIdeal_vanishingIdeal_closure_singleton_of_specializes`, `stalkIdeal_vanishingIdeal_closure_singleton_self`, `stalkIdeal_vanishingIdeal_closure_singleton_of_not_specializes`, `isRegularCurve_iff_forall_ne`, `coheight_lt_of_specializes_ne_dim3`, `coheight_and_dim_quotient_of_specializes_curve`, `exists_prime_le_of_specializes_of_isIso_stalkMap`, `blowupToBase_stalkQuotEquiv_of_notMem_support`, `isRegularLocalRing_affineBlowup_quotient_of_isRegular_quotient`, `isRegularLocalRing_strictTransform_at_point_of_regular`, `isRegularCurve_strictTransform_of_notMem_support`, `ringKrullDim_localization_pointBlowup_of_isMaximal`, `affineBlowup_localization_equiv_of_eq`, `isMaximal_of_isClosed_chart_image`, `closedPoint_stalkDim_eq_three_of_closedPointIdeal`, `ringKrullDim_localization_curveBlowup_of_isMaximal`, `curveBlowup_dim3_fiber_prime_notMem`, `closedPoint_stalkDim_eq_three_of_regularCurveBlowup`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Cossart & Piltant 2008](https://doi.org/10.1016/j.jalgebra.2008.03.032), *Resolution of singularities of threefolds in positive characteristic. I.*


### 3D Local Space-Curve `δ`-Drop and Regular Space-Curve Stability

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SpaceCurveDelta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SpaceCurveDelta.lean) · 8 public theorems · 1 definitions · 1,255 lines

This file builds on `SpaceCurveLocal.lean` to prove the first two local commutative-algebra pillars for 3-dimensional embedded resolution of singularities:

1. **3D local curve `δ`-drop under point blowup** (`sum_delta_affineBlowup_dim3_lt`, `delta_strictTransform_dim3_lt`, `exists_strictTransform_closed_point_dim3`, `isN1_strictTransform_dim3`): Given a 3D regular local ring `S` with regular parameters `(u, v, z)` and a singular height-2 N-1 prime `p`, the sum of `deltaAtQuotient p_j Q` over any disjointly partitioned finite set of closed strict-transform points on the three affine charts `B_u, B_v, B_z` is strictly less than `deltaInvariant (S ⧸ p)`.
2. **3D local regular space-curve stability** (`span_pair_dim3_props`, `exists_regularSystem_of_isRegularLocalRing_quotient_dim3`, `regularSpaceCurve_strictTransform_regular`): If `Ideal.span {u, v, z} = maximalIdeal S` and `p = Ideal.span {u, z}`, charts `B_u` and `B_z` have no strict-transform primes outside the exceptional divisor, and on chart `B_v` the strict transform is `Ideal.span {u/v, z/v}` with unique closed point `(u/v, v, z/v)` over `𝔪_S`, where the localized strict transform remains a regular space curve with `δ = 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`sum_delta_affineBlowup_dim3_lt`, `delta_strictTransform_dim3_lt`, `exists_strictTransform_closed_point_dim3`, `isN1_strictTransform_dim3`, `notMem_maximalIdeal_sq_of_span_three`, `span_pair_dim3_props`, `exists_regularSystem_of_isRegularLocalRing_quotient_dim3`, `regularSpaceCurve_strictTransform_regular`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Cossart & Piltant 2008](https://doi.org/10.1016/j.jalgebra.2008.03.032), *Resolution of singularities of threefolds in positive characteristic. I.*


### Commutative-Algebraic Fiber Classification for 3D Space-Curve Blowups

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SpaceCurveFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SpaceCurveFiber.lean) · 22 public theorems · 4 definitions · 1,402 lines

This module provides the local commutative-algebraic fiber theorems used by `SpaceCurveBlowup.lean` and `SpaceCurveGlobal.lean`:

1. **Localization quotients and polynomial helpers**:
- `localization_quotient_equiv_of_surjective`: `B_Q ⧸ ker φ · B_Q ≃+* R_{Q.map φ}`.
- `mvPolyFinTwoNeZeroEquivPolynomial`: `MvPolynomial {j : Fin 2 // j ≠ 0} D ≃+* Polynomial D`.
2. **3D point-blowup fiber classification (`k[X₀, X₁]`)**:
- `exists_irreducible_span_of_height_one_mvPoly2`, `totalDegree_eq_one_and_eq_C_mul_pow_of_pow_dvd`, `ringEquiv_quotient_linear_mvPoly2`, `exists_linForm_of_dehomogChart_eq_C_mul_pow`, `exists_smul_eq_of_linForm_pow_eq`.
3. **3D regular-curve section and 2D point-blowup fiber classification**:
- `curveBlowup_dim3_equimultiple_section_regular`.
- `pointBlowupDim2FiberHom`, `pointBlowup_dim2_chart_classification`, `pointBlowup_dim2_cross_chart_ne_zero`.

**Public declarations** (extracted from source; the module docstring lists none)

`localization_quotient_equiv_of_surjective`, `mvPolyFinTwoNeZeroEquivPolynomial`, `mvPolyFinTwoNeZeroEquivPolynomial_C`, `mvPolyFinTwoNeZeroEquivPolynomial_X`, `strictTransform_eq_sum_divBy_pow`, `homog_poly_ne_zero_of_notMem_pow`, `exists_irreducible_span_of_height_one_mvPoly2`, `totalDegree_eq_one_and_eq_C_mul_pow_of_pow_dvd`, `eq_linear_of_totalDegree_eq_one`, `ringEquiv_quotient_linear_mvPoly2`, `exists_linForm_of_dehomogChart_eq_C_mul_pow`, `exists_smul_eq_of_linForm_pow_eq`, `curveBlowup_dim3_equimultiple_section_regular`, `pairTuple`, `span_range_pairTuple`, `span_image_lt_two_pairTuple`, `spanFinrank_maximalIdeal_eq_two`, `isLocalHom_algebraMap_localization_of_comap`, `pointBlowupDim2QuotEquiv`, `pointBlowupDim2FiberHom`, `pointBlowupDim2FiberHom_surjective`, `pointBlowupDim2FiberHom_ker`, `pointBlowupDim2FiberHom_algebraMap`, `pointBlowupDim2FiberHom_divBy`, `pointBlowup_dim2_chart_classification`, `pointBlowup_dim2_cross_chart_ne_zero`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Cossart & Piltant 2008](https://doi.org/10.1016/j.jalgebra.2008.03.032), *Resolution of singularities of threefolds in positive characteristic. I.*


### Global Phase I: Equimultiple-Curve Desingularization via `δ`-Invariant Induction

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SpaceCurveGlobal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SpaceCurveGlobal.lean) · 2 public theorems · 3 definitions · 953 lines

This module proves the global Phase I curve-regularization theorem for 3-dimensional embedded hypersurfaces `H : EmbeddedHypersurface W X ι` proper over a complete Noetherian local base (re-exporting `SpaceCurveRegular`, `SpaceCurvePhase`, and `SpaceCurveLocus`):

1. `singularPointsOnCurve`, `curveDelta`, `totalCurveDelta`: finite singular locus and total `δ`-invariant of equimultiple curves of maximum multiplicity `m ≥ 2`.
2. `exists_embeddedBlowupTower_allEquimultipleCurvesRegular`: a finite sequence of permissible closed-point blowups inside `equimultipleLocus _ m` produces a model with `AllEquimultipleCurvesRegular H' m`, preserving `multAt ≤ m`, `EquidimThree`, `HasNonemptyOpenRegular`, and properness over `Spec (.of R)`.

**Public declarations** (extracted from source; the module docstring lists none)

`singularPointsOnCurve`, `mem_singularPointsOnCurve_iff`, `curveDelta`, `totalCurveDelta`, `exists_embeddedBlowupTower_allEquimultipleCurvesRegular`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Cossart & Piltant 2009](https://doi.org/10.1016/j.jalgebra.2008.11.030), *Resolution of singularities of threefolds in positive characteristic II*


### Local 1D `δ`-Drop and 3D Space-Curve Strict-Transform Chart Geometry

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SpaceCurveLocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SpaceCurveLocal.lean) · 14 public theorems · 4 definitions · 1,336 lines

This file proves the dimension-free 1-dimensional local domain `δ`-drop theorem and the 3D strict-transform chart geometry, closed-point existence, and N-1 preservation theorems needed by `SpaceCurveOrder.lean` and `SpaceCurveDelta.lean`:

1. **Dimension-free 1D local domain blowup `δ`-drop** (`isN1_of_ringEquiv`, `sum_delta_over_localizations_lt`): For a 1-dimensional N-1 local domain `(A, 𝔪)` that is not regular, the canonical endomorphism overring `E = End_A(𝔪)` satisfies `A < E ≤ Ã = integralClosure A K` and `E ≤ B` for every local overring `B` containing `End_A(𝔪)`. Using the conductor of `Ã` over `A` and the Chinese Remainder Theorem on the semilocal Dedekind domain `Ã`, the intersection `R = Ã ∩ ⋂_{B ∈ ℬ} B` satisfies `E ≤ R ≤ Ã` and localizes to every `B ∈ ℬ` at pairwise distinct maximal ideals, yielding `∑_{B ∈ ℬ} deltaInvariant B < deltaInvariant A` via `CurveDeltaAlgebra.sum_deltaInvariant_atPrime_lt`.
2. **3D strict-transform chart geometry and N-1 preservation** (`affineBlowup_dim3_strictTransform_props`, `strictTransformSubalgebra_props`, `exists_strictTransform_closed_point_dim3`, `isN1_strictTransform_dim3`): Specializes to a 3D regular local ring `S` with height-2 N-1 prime `p`.

**Public declarations** (extracted from source; the module docstring lists none)

`isN1_of_ringEquiv`, `maximal_ne_bot_of_dim_one`, `dvr_dvd_total`, `integralClosure_dedekind_and_finite_max`, `prodSubalgebra`, `mem_prodSubalgebra_iff`, `prodSubalgebra_props`, `sum_delta_over_localizations_lt`, `mem_maximalIdeal_of_mk_mem`, `restrictScalars_mem_maximalIdeal_iff`, `isFractionRing_affineBlowupRange`, `affineBlowup_dim3_strictTransform_props`, `strictTransformSubalgebra`, `strictTransformSubalgebraEquivLoc`, `strictTransformSubalgebraEquivLoc_val`, `strictTransformSubalgebraEquivLoc_symm_val`, `strictTransformSubalgebra_props`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Serre 1988](https://doi.org/10.1007/978-1-4612-1035-1), *Algebraic Groups and Class Fields*; [Lipman 1978](https://doi.org/10.2307/1971141), *Desingularization of Two-Dimensional Schemes*; [Cossart & Piltant 2008](https://doi.org/10.1016/j.jalgebra.2008.03.032), *Resolution of singularities of threefolds in positive characteristic. I.*; [Lipman 1975](https://doi.org/10.1090/pspum/029/0389901), *Introduction to resolution of singularities*


### Separating Derivations, Closed Equimultiple Locus, and Chart Bridges for Space Curves

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SpaceCurveLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SpaceCurveLocus.lean) · 10 public theorems · 3 definitions · 808 lines

This module establishes the foundational global invariants and blowup chart bridges for a 3-dimensional embedded hypersurface `H : EmbeddedHypersurface W X ι`:

1. **Separating-derivation invariance (`HasNonvanishingDerivation`)**:
- `HasNonvanishingDerivation.ofPrime`: holds on `Spec (S ⧸ (f)) ⟶ Spec S` whenever `E f ∉ Ideal.span {f}` for a `ℤ`-derivation `E : Derivation ℤ S S`.
- `HasNonvanishingDerivation.strictTransform` and `.of_embeddedBlowupTower`: preserved under every blowup along a regular center not containing `X`, and hence along every embedded blowup tower.
2. **Closedness and finiteness of equimultiple curves**:
- `isClosed_equimultipleLocus_complete`: Zariski-closedness of `equimultipleLocus H m` on any proper regular model over a complete Noetherian local base.
- `equimultipleCurves`, `finite_equimultipleCurves`, `AllEquimultipleCurvesRegular`.
3. **Blowup chart helpers**:
- `saturated_localization_eq_span_strictTransform`, `mem_range_affineBlowupι_iff`, and `blowupStalkChartAffineEquiv_comp_stalkMap_eq`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasNonvanishingDerivation`, `derivation_notMem_of_span_eq`, `HasNonvanishingDerivation.ofPrime`, `saturated_localization_eq_span_strictTransform`, `HasNonvanishingDerivation.strictTransform`, `HasNonvanishingDerivation.of_embeddedBlowupTower`, `isClosed_equimultipleLocus_complete`, `equimultipleCurves`, `mem_equimultipleCurves_iff`, `AllEquimultipleCurvesRegular`, `finite_equimultipleCurves`, `mem_range_affineBlowupι_iff`, `blowupStalkChartAffineEquiv_comp_stalkMap_eq`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Cossart & Piltant 2009](https://doi.org/10.1016/j.jalgebra.2008.11.030), *Resolution of singularities of threefolds in positive characteristic II*


### Zariski–Nagata Height-2 Order Inequality in 3D Regular Local Rings

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SpaceCurveOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SpaceCurveOrder.lean) · 2 public theorems · 0 definitions · 418 lines

Building on `SpaceCurveDelta.lean` (which establishes 3D local curve `δ`-drop, N-1 preservation, closed strict-transform point existence, and regular space-curve stability), this file proves the Zariski–Nagata height-2 order inequality for 3-dimensional regular local rings:

- `mem_maximalIdeal_pow_of_mem_heightTwo_pow`: If `S` is a 3D regular local ring (`ringKrullDim S = 3`), `p : Ideal S` is a height-2 N-1 prime (`ringKrullDim (S ⧸ p) = 1`, `TauCeti.Ring.IsN1 (S ⧸ p)`), and `f ∈ p^m · S_p`, then `f ∈ maximalIdeal S ^ m`.
- `le_ordMax_of_mem_heightTwo_pow`: Equivalent `ordMax` formulation (`m ≤ ordMax f` for `f ≠ 0`).

**Public declarations** (extracted from source; the module docstring lists none)

`mem_maximalIdeal_pow_of_mem_heightTwo_pow`, `le_ordMax_of_mem_heightTwo_pow`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Zariski 1949](https://doi.org/10.1007/bf02413926), *A fundamental lemma from the theory of holomorphic functions on an algebraic variety*


### Point and Finite-Points Blowup Regularity of Space Curves

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SpaceCurvePhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SpaceCurvePhase.lean) · 2 public theorems · 2 definitions · 1,328 lines

This module proves that blowing up a closed point or any finite closed set `Z ⊆ equimultipleLocus H m` of closed points on a 3-dimensional embedded hypersurface creates at most one equimultiple curve of multiplicity `m` in each fiber `π⁻¹(y)` (`y ∈ Z`), and every such exceptional curve is regular (`IsRegularCurve I.blowup η'`).

**Public declarations** (extracted from source; the module docstring lists none)

`finitePointsBlowup_exceptional_curves_regular`, `pointBlowup_exceptional_curves_regular`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Cossart & Piltant 2009](https://doi.org/10.1016/j.jalgebra.2008.11.030), *Resolution of singularities of threefolds in positive characteristic II*


### Regular-Curve Blowup Regularity and Uniqueness for 3D Hypersurfaces

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SpaceCurveRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SpaceCurveRegular.lean) · 3 public theorems · 2 definitions · 1,229 lines

This module proves the global scheme-theoretic regularity and uniqueness theorems for blowing up a regular equimultiple curve `η` of maximum multiplicity `m ≥ 2` on a 3-dimensional embedded hypersurface `H : EmbeddedHypersurface W X ι`:

1. `curveBlowup_exceptional_curves_regular`: blowing up `I = vanishingIdeal (closure {η})` creates no vertical equimultiple curve over closed points of `closure {η}`, at most one exceptional equimultiple curve `η'` over `η`, and every such `η'` is regular (`IsRegularCurve I.blowup η'`).
2. `regularCurveBlowup_preserves_allEquimultipleCurvesRegular`: blowing up any regular equimultiple curve preserves `multAt ≤ m`, `EquidimThree`, and `AllEquimultipleCurvesRegular _ m`.

**Public declarations** (extracted from source; the module docstring lists none)

`vanishingIdeal_curve_comap_ne_bot`, `curveBlowup_exceptional_curves_regular`, `regularCurveBlowup_preserves_allEquimultipleCurvesRegular`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Cossart & Piltant 2009](https://doi.org/10.1016/j.jalgebra.2008.11.030), *Resolution of singularities of threefolds in positive characteristic II*


### Strict-Transform Stalk Computation on Affine Blowup Charts

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.StrictTransformStalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/StrictTransformStalk.lean) · 5 public theorems · 1 definitions · 927 lines

This module computes the stalk ideal of the strict transform `I.blowupMap ι` of a closed immersion `ι : X ⟶ W` along an ambient blowup `I.blowupToBase : I.blowup ⟶ W`, identifying it on every affine blowup chart `B = (I.stalkIdeal w).affineBlowup a (Localization.Away a)` with the localization of the saturated ideal `((ι.ker.stalkIdeal w) · A_a) ∩ B`, and proves the elementary prime-exceptional divisor criterion showing that the strict transform of a locally principal hypersurface along a regular center remains locally principal.

**Main results**

- `AlgebraicGeometry.blowupStalkChartAffineEquiv`: stalk ring equivalence identifying `I.blowup.presheaf.stalk w'` with `Localization.AtPrime q.asIdeal` on an affine blowup chart.
- `AlgebraicGeometry.stalkIdeal_strictTransform_affineBlowup_eq`: under `blowupStalkChartAffineEquiv`, `(I.blowupMap ι).ker.stalkIdeal w'` equals the localization at `q` of `((ι.ker.stalkIdeal w) · A_a) ∩ B`.
- `AlgebraicGeometry.isPrincipal_and_ne_bot_saturated_affineBlowup`: pure commutative-algebra criterion showing that when the exceptional chart generator `a` is a unit or prime in `B`, any prime localization of `((f) · A_a) ∩ B` is principal and nonzero.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*


### Global Point Blowups and Regular Normal Crossings Stability on Regular Surfaces

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SurfaceBlowupTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SurfaceBlowupTower.lean) · 27 public theorems · 3 definitions · 1,407 lines

This module builds the global point-blowup API on arbitrary Noetherian regular schemes of Krull dimension at most `2` (characteristic-free, mixed-characteristic allowed) and proves:

1. **Global point blowups**: blowing up a closed point `y` of coheight `2` on a regular surface `Y` yields a regular surface `Bl_y(Y)` (`isRegular_and_dim_pointBlowup`), is a proper birational modification (`isModification_pointBlowupToBase`), and has exceptional locus equal to the support of the exceptional divisor (`exceptionalLocus_pointBlowupToBase`).
2. **RNC stability under point blowups** (`isRegularNormalCrossings_pointBlowup_mul_radical` and `isRegularNormalCrossings_pointBlowup_exceptional`): for any regular normal crossings divisor `D` on `Y`, the reduced total transform `((D.comap π) * (I_y.comap π)).radical` is a regular normal crossings divisor on `Bl_y(Y)`, and the exceptional divisor `I_y.comap π` is already reduced and regular normal crossings.
3. **Iterated point-blowup towers on regular surfaces** (`SurfacePointBlowupTower`): a sequence of point blowups at closed points of coheight `2`, carrying its underlying `IsBlowupTower`, regularity, dimension bound `≤ 2`, projectivity, modification property, and regular normal crossings total-exceptional divisor.

**Public declarations** (extracted from source; the module docstring lists none)

`isClosed_singleton_of_coheight_eq_two`, `pointIdeal`, `support_pointIdeal`, `stalkIdeal_pointIdeal_self`, `stalkIdeal_pointIdeal_ne`, `isRegular_and_dim_pointBlowup`, `isModification_pointBlowupToBase`, `exists_ne_pointBlowupToBase_eq`, `surjective_pointBlowupToBase`, `exceptionalLocus_pointBlowupToBase`, `stalkIdeal_radical`, `isEffectiveCartier_of_forall_localRNC`, `isRegularNormalCrossings_pointBlowup_mul_radical`, `isRegularNormalCrossings_pointBlowup_exceptional`, `IsPointBlowupTower`, `IsPointBlowupTower.id`, `IsPointBlowupTower.single`, `IsPointBlowupTower.comp_iso_left`, `IsPointBlowupTower.comp_iso_right`, `IsPointBlowupTower.comp`, `IsPointBlowupTower.isRegular_and_dim`, `IsPointBlowupTower.step`, `IsPointBlowupTower.isBlowupTower`, `IsPointBlowupTower.isModification`, `IsPointBlowupTower.isProjective_of_isNoetherian`, `IsPointBlowupTower.exists_single_blowup_iso`, `IsPointBlowupTower.surjective`, `IsPointBlowupTower.exists_isRegularNormalCrossings_preimage_union_exceptional`, `IsPointBlowupTower.exists_isRegularNormalCrossings_exceptional`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Lipman 1978](https://doi.org/10.2307/1971141), *Desingularization of Two-Dimensional Schemes*


### Blowup Descent, Isolated Singularities, and Reduced-to-Integral Surface Reduction

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SurfaceComponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SurfaceComponents.lean) · 7 public theorems · 1 definitions · 1,262 lines

This module builds the global-to-local reduction pipeline for Lipman's strong resolution of excellent surfaces:

1. **Faithfully flat blowup descent from completion** (`exists_primary_ideal_blowup_regular_of_completion`): if `(A, 𝔪)` is a Noetherian local ring and `Khat ⊆ Â` is an `𝔪̂`-primary ideal whose blowup `Bl_{Khat}(Spec Â)` is regular of Krull dimension `≤ 2`, then `K = Khat ∩ A` is `𝔪`-primary with `K Â = Khat` and `Bl_K(Spec A)` regular of Krull dimension `≤ 2`.
2. **Global single-blowup resolution of integral normal excellent surfaces** (`exists_blowup_strongResolution_of_local_completion`): on a normal Noetherian excellent surface `X` (`topologicalKrullDim X ≤ 2`), the singular locus `X.regularLocusᶜ` is finite and consists of closed points; descending a regularizing primary blowup at each completed local ring, extending across an isolating affine open via `I.map U.ι`, and taking the product ideal sheaf `K = ∏ x ∈ Sing(X), J_x` yields a single-blowup strong resolution `K.blowupToBase` of Krull dimension `≤ 2`.
3. **Reduced-to-integral disjoint-union normalization** (`exists_finite_modification_blowup_strongResolution`): for any reduced separated Noetherian excellent Nagata surface `X` (`topologicalKrullDim X ≤ 2`), the disjoint union `ν : X̃ ⟶ X` of normalizations of the irreducible components is a finite modification restricting to an isomorphism over `X.regularLocus`; combining the component blowups yields a single blowup `K.blowupToBase : Y₀ ⟶ X̃` supported at finitely many closed points such that `K.blowupToBase ≫ ν` is a projective strong resolution of `X` with `topologicalKrullDim ≤ 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`LocalCompleteNormalSurfaceBlowupOracle`, `exists_primary_ideal_blowup_regular_of_completion`, `isClosed_singleton_of_notMem_regularLocus_of_isNormal_dim_le_two`, `finite_compl_regularLocus_of_isNormal_dim_le_two`, `exists_blowup_strongResolution_of_local_completion`, `isFinite_sigmaDesc_uliftFin`, `regularLocus_subset_disjointComponentsOpen`, `exists_finite_modification_blowup_strongResolution`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Lipman 1978](https://doi.org/10.2307/1971141), *Desingularization of Two-Dimensional Schemes*


### Excellence Permanence, Analytic Normality, Flat Blowup Descent, and Surface Gluing

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SurfaceGlue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SurfaceGlue.lean) · 6 public theorems · 0 definitions · 1,266 lines

This module supplies the commutative-algebraic and scheme-theoretic gluing layer for Lipman's resolution of excellent surfaces:

1. Permanence of `TauCeti.Excellence.GeometricallyRegular` under localization and arbitrary finite base-field extensions, and permanence of `IsGRing`, `IsExcellentRing`, and `IsExcellentScheme` under finite algebras and finite morphisms.
2. Analytic normality of two-dimensional normal local G-rings.
3. Flat descent of blowup regularity from the maximal-ideal completion of a Noetherian local ring.
4. Global blowup strong resolution of integral normal excellent surfaces from local completion resolutions.
5. Disjoint-union normalization reduction from general reduced excellent surfaces to integral normal components.

**Public declarations** (extracted from source; the module docstring lists none)

`geometricallyRegular_of_isLocalization`, `geometricallyRegular_baseChange_finite`, `_root_.TauCeti.Excellence.IsGRing.of_finite`, `_root_.TauCeti.Excellence.IsExcellentRing.of_finite`, `IsExcellentScheme.of_isFinite`, `isDomain_and_isIntegrallyClosed_adicCompletion_of_regularAlgebraMap`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*; [Lipman 1978](https://doi.org/10.2307/1971141), *Desingularization of Two-Dimensional Schemes*


### Local Complete Normal Surface Blowup Oracle

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SurfaceOracle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SurfaceOracle.lean) · 3 public theorems · 0 definitions · 229 lines

This module assembles the local complete-normal-surface blowup oracle `AlgebraicGeometry.LocalCompleteNormalSurfaceBlowupOracle` from three modular ingredients:

1. **Equicharacteristic separating Cohen normalization** (`hsep`), combined with the mixed-characteristic counterpart `exists_separating_cohen_normalization_mixed_char_dim_two` and the finite birational hypersurface embedding `exists_finite_birational_hypersurface_of_separating_cohen` in `HypersurfaceEmbed`.
2. **Embedded hypersurface blowup resolution in a 3-dimensional complete regular local ring** (`hhyp`), transferred to `Spec A` via `isRegular_and_dim_blowup_of_integral_birational_regular` in `LocalSurfaceBlowup`.
3. **Regular-surface ideal principalization** (`hprinc`), which upgrades an arbitrary nonzero resolving blowup center on `Spec A` to an `𝔪_A`-primary center via the algebraic colon trick `exists_primary_ideal_blowup_regular_of_any_blowup_and_principalization`.

**Main declarations**

- `AlgebraicGeometry.localCompleteNormalSurfaceBlowupOracle_of_oracles`: reduces `LocalCompleteNormalSurfaceBlowupOracle` to the three modular oracles `hsep`, `hhyp`, `hprinc`.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Lipman 1978](https://doi.org/10.2307/1971141), *Desingularization of Two-Dimensional Schemes*


### Local Algebra of Point Blowups of 2-Dimensional Regular Local Rings

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SurfacePointBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SurfacePointBlowup.lean) · 15 public theorems · 2 definitions · 1,344 lines

This module develops the local algebra of the blowup of a 2-dimensional regular local ring `A` at its maximal ideal `𝔪 = maximalIdeal A`.

**Main Results**

- `affineBlowupQuotSpanEquivPolynomial`: the quotient of the affine blowup chart `B = A[𝔪/x]` by `(x)` is isomorphic to `κ(A)[T]`, sending `y/x` to `T`.
- `isRegularRing_affineBlowup_maximalIdeal` and `ringKrullDim_affineBlowup_maximalIdeal_le_two`: each affine blowup chart `A[𝔪/x]` is a regular ring of Krull dimension at most `2`.
- `localRNC_span_x_atPrime` and `localRNC_span_x_mul_t_atPrime`: local regular-normal-crossings criteria on `A[𝔪/x]` for the exceptional divisor `(x)` and the crossing divisor `(x * (y/x))`.
- `isRegularLocalRing_and_dim_stalk_proj_maximalIdeal`: every stalk of `Proj (grade (maximalIdeal A))` is a regular local ring of Krull dimension at most `2`.
- `exists_ne_proj_maximalIdeal_over_maximalIdeal`: the local blowup `Proj (grade (maximalIdeal A)) ⟶ Spec A` has at least two distinct points over `maximalIdeal A`.

**Sources**: [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Zariski 1938](https://doi.org/10.2307/2371550), *Polynomial Ideals Defined by Infinitely Near Base Points*


### Zariski Principalization of Ideal Sheaves on Regular Surfaces

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SurfacePrincipalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SurfacePrincipalization.lean) · 16 public theorems · 3 definitions · 984 lines

This module proves Zariski's 1938 principalization theorem for ideal sheaves on regular Noetherian surfaces: for any regular Noetherian scheme `Y` of Krull dimension at most `2` and any ideal sheaf `I` with dense support complement, there exists a finite sequence of closed-point blowups `h : Z ⟶ Y` (`IsPointBlowupTower n h`) such that `I.comap h` is an effective Cartier divisor, and `h` is an isomorphism over every open `U ⊆ Y` on which `I|_U` is already effective Cartier.

**Main declarations**

- `AlgebraicGeometry.nonCartierLocus`: the locus of points where `I.stalkIdeal y` is not principal.
- `AlgebraicGeometry.totalColength`: the global colength invariant `∑ᶠ y : Y, idealColength (hdim_y y) (I.stalkIdeal y) : ℕ`.
- `AlgebraicGeometry.totalColength_pointBlowup_lt`: blowing up any point `y ∈ nonCartierLocus I` strictly decreases `totalColength`.
- `AlgebraicGeometry.exists_pointBlowupTower_principalization`: Zariski's principalization theorem on regular Noetherian surfaces by closed-point blowups.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Zariski 1938](https://doi.org/10.2307/2371550), *Polynomial Ideals Defined by Infinitely Near Base Points*


### Surface Log Resolution Assembly and N-1 Curve Stability

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.SurfaceResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/SurfaceResolution.lean) · 4 public theorems · 1 definitions · 1,380 lines

This module defines the `HasN1Curves` predicate on schemes, proves its stability under Nagata schemes, blowups of closed-point centers with regular total space, and arbitrary point-blowup towers on regular surfaces, and assembles Lipman's 15-conjunct projective log resolution theorem for reduced separated Noetherian excellent schemes of dimension at most `2` from the three modular surface oracles (local complete-normal-surface desingularization, regular-surface principalization, and regular-surface RNC resolution).

**Main definitions and results**

- `AlgebraicGeometry.HasN1Curves`: every 1-dimensional prime quotient of every stalk of `Y` is N-1.
- `AlgebraicGeometry.HasN1Curves.of_isNagataScheme`: every Nagata scheme satisfies `HasN1Curves`.
- `AlgebraicGeometry.HasN1Curves.of_blowup_finite_closed`: blowing up a center supported on closed points of a Noetherian scheme of dimension at most `2` with regular blowup preserves `HasN1Curves`.
- `AlgebraicGeometry.HasN1Curves.of_isPointBlowupTower`: every point-blowup tower over a regular Noetherian surface preserves `HasN1Curves`.
- `AlgebraicGeometry.lipman_surface_logResolution_of_oracles`: assembly of the 15-conjunct projective strong resolution and simultaneous log resolution for reduced separated Noetherian excellent schemes of Krull dimension at most `2`.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Lipman 1978](https://doi.org/10.2307/1971141), *Desingularization of Two-Dimensional Schemes*


### Affine Normal Cones, Zariski Tangent Cones, and Adic Order Multiplicativity

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.TangentCone.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/TangentCone/Basic.lean) · 24 public theorems · 9 definitions · 562 lines

Affine normal cones (`Ideal.affineNormalCone`), Zariski tangent cones (`IsLocalRing.tangentCone`), Rees and extended-Rees special-fiber scheme isomorphisms, polynomial normal and tangent cones over regular local rings, and multiplicativity of adic orders (`IsRegularLocalRing.localOrder_mul`).

**Main declarations**

- `Ideal.affineNormalCone`, `IsLocalRing.tangentCone`, `Ideal.reesQuotientIsoAffineNormalCone`, `Ideal.extendedReesQuotientIsoAffineNormalCone`, `IsRegularLocalRing.tangentConeIsoAffineSpace`.
- `IsRegularLocalRing.isRegularLocalRing_quotient_of_regularSystem`, `IsRegularLocalRing.isRegularLocalRing_quotient_iff_exists_regularSystem`, `IsRegularLocalRing.ringKrullDim_quotient_of_regularSystem`.
- `IsRegularLocalRing.mvPolynomialAlgEquivAssociatedGraded`, `IsRegularLocalRing.tangentConeAlgEquivMvPolynomial`, `IsRegularLocalRing.isDomain_associatedGraded_maximalIdeal`.
- `IsRegularLocalRing.localOrder_span_singleton_mul`, `IsRegularLocalRing.localOrder_mul`, `IsRegularLocalRing.localOrder_pow_zero`, `IsRegularLocalRing.localOrder_pow`, `IsRegularLocalRing.localOrder_pow_all`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Regular-Center Blowups and Concrete Tangent-Cone Witnesses

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.TangentCone.RegularBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/TangentCone/RegularBlowup.lean) · 19 public theorems · 6 definitions · 760 lines

Polynomial exceptional-divisor quotients and regularity of affine blowup charts of regular parameter ideals (`IsRegularLocalRing.mvPolynomialAlgEquivAffineBlowupQuotient`, `IsRegularLocalRing.isRegularRing_affineBlowup_of_regularSystem`), global regularity and principalization for blowups of regular schemes along regular closed subschemes (`AlgebraicGeometry.Scheme.IdealSheafData.isRegular_blowup_of_isRegular_subscheme`, `isPrincipalization_blowupToBase_of_isRegular_subscheme`), and concrete `ℚ` witnesses.

**Main declarations**

- `IsRegularLocalRing.affineBlowup_eq_adjoin_ne`, `IsRegularLocalRing.affineBlowupQuotientAlgebra`, `IsRegularLocalRing.mvPolynomialAlgEquivAffineBlowupQuotient`, `IsRegularLocalRing.isRegularRing_affineBlowup_of_regularSystem`.
- `AlgebraicGeometry.Scheme.IdealSheafData.isRegular_blowup_of_isRegular_subscheme`, `AlgebraicGeometry.Scheme.IdealSheafData.isModification_blowupToBase_of_isRegular_subscheme`, `AlgebraicGeometry.Scheme.IdealSheafData.isPrincipalization_blowupToBase_of_isRegular_subscheme`.
- Concrete witnesses over `ℚ`: `AlgebraicGeometry.ratPolyOriginPrime`, `AlgebraicGeometry.ratPolyLocX`, `AlgebraicGeometry.dualNumberEpsRat`, `AlgebraicGeometry.dualNumberLocalOrder_not_mul`, `AlgebraicGeometry.affinePlaneOriginIdealSheaf`, `AlgebraicGeometry.not_isIso_blowupToBase_affinePlaneOriginIdealSheaf`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### Coordinate Invariance and Point-Blowup Monotonicity of Directrix Dimension

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.TauMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/TauMonotonicity.lean) · 5 public theorems · 0 definitions · 836 lines

This module proves:

1. `finrank_directrix_aeval_linear_le`: any linear change of variables `X i ↦ ∑ j, C (A i j) * X j` on `MvPolynomial (Fin 3) k` does not increase `Module.finrank k (directrix F)`.
2. `finrank_directrix_C_mul` and `finrank_directrix_map_ringEquiv`: invariance under nonzero scalars and field isomorphisms `k ≃+* k'`.
3. `finrank_directrix_initialForm_eq_of_span_eq`: `Module.finrank (ResidueField S) (directrix (initialForm hdim hspan m hf))` is independent of the choice of regular system of parameters `(u, v, z)`.
4. `finrank_directrix_pointBlowup_ge_two_of_eq_two`: at a `dim Dir = 2` point blowup `φ u = z' * (u' + φ c₁)`, `φ v = z' * (v' + φ c₂)`, `φ z = z'` with surjective residue-field map and `φ f = u_f * z'^m * f'`, we have `2 ≤ Module.finrank (ResidueField S') (directrix (initialForm hdim' hspan' m hf'))`, AND no equimultiple curve containing the exceptional divisor `z'` can exist (`f' ∉ Ideal.span {z', g}^m` for every `g ∈ maximalIdeal S'`).

**Public declarations** (extracted from source; the module docstring lists none)

`finrank_directrix_aeval_linear_le`, `finrank_directrix_C_mul`, `finrank_directrix_map_ringEquiv`, `finrank_directrix_initialForm_eq_of_span_eq`, `finrank_directrix_pointBlowup_ge_two_of_eq_two`

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Hironaka 1970](https://doi.org/10.2307/1970839), *Additive Groups Associated with Points of a Projective Space*; [Giraud 1975](https://doi.org/10.24033/asens.1286), *Contact maximal en caractéristique positive*


### Weak-Transform Colength Drop on Affine Charts of a Surface Point Blowup

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.WeakTransformColength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/WeakTransformColength.lean) · 8 public theorems · 3 definitions · 1,246 lines

This module establishes the local blowup colength inequality for Zariski's 1938 surface principalization: for a 2-dimensional regular local ring `(A, 𝔪 = (x, y))` and an `𝔪`-primary ideal `I'` of order `m = ord_𝔪(I')`, the weak transforms `I'_x` on `B_x = A[𝔪/x]` and `I'_y` on `B_y = A[𝔪/y]` satisfy

**Public declarations** (extracted from source; the module docstring lists none)

`length_restrictScalars_le`, `localQuotientLength`, `localQuotientLength_eq`, `localQuotientLength_top`, `weakTransform`, `mem_weakTransform`, `map_eq_span_pow_mul_weakTransform`, `infinityIdeal`, `infinityIdeal_eq_span`, `isMaximal_infinityIdeal`, `blowup_weakTransform_colength_lt`

**Sources**: [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Zariski 1938](https://doi.org/10.2307/2371550), *Polynomial Ideals Defined by Infinitely Near Base Points*


### Base Cases and Hypothesis-Sharpness Witnesses for Resolution of Singularities

`PaperLib.AlgebraicGeometry.ResolutionOfSingularities.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ResolutionOfSingularities/Witnesses.lean) · 15 public theorems · 1 definitions · 963 lines

Unconditional, base cases under standard Lean axioms and hypothesis-sharpness counterexamples for Hironaka-type strong resolution of singularities and embedded log principalization in characteristic zero.

**Main declarations**

- Smooth / regular base cases: `AlgebraicGeometry.exists_strongResolution_snc_of_isRegular`, `AlgebraicGeometry.exists_strongResolution_snc_affinePlaneRat`.
- Nodal-curve base cases: `AlgebraicGeometry.exists_strongResolution_snc_of_atWorstNodal`, `AlgebraicGeometry.exists_nontrivial_strongResolution_snc_splitNodeRat`.
- Embedded log principalization on `𝔸²_ℚ`: `AlgebraicGeometry.exists_embeddedLogPrincipalization_coordCross_affinePlaneRat`, `AlgebraicGeometry.exists_embeddedLogPrincipalization_origin_affinePlaneRat`.
- Sharpness counterexamples: `AlgebraicGeometry.regularLocus_spec_dualNumberRat_eq_empty`, `AlgebraicGeometry.not_admitsDesingularization_spec_dualNumberRat`, `AlgebraicGeometry.not_admitsStrongResolution_spec_dualNumberRat`, `AlgebraicGeometry.not_isReduced_spec_dualNumberRatPoly`, `AlgebraicGeometry.regularLocus_spec_dualNumberRatPoly_eq_empty`, `AlgebraicGeometry.not_admitsDesingularization_spec_dualNumberRatPoly`, `AlgebraicGeometry.exists_nontrivial_nonreduced_separated_finiteType_not_admitsDesingularization`, `AlgebraicGeometry.not_exists_isLogResolution_bot_affineLineRat`, `AlgebraicGeometry.not_exists_embeddedLogPrincipalization_cuspidalBoundary_affinePlaneRat`.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Hauser 2003](https://doi.org/10.1090/s0273-0979-03-00982-0), *The Hironaka theorem on resolution of singularities (Or: A proof we always wanted to understand)*; [Villamayor 1989](https://doi.org/10.24033/asens.1573), *Constructiveness of Hironaka's resolution*


