# Torus

Area `PaperLib.Dynamics.Torus` of DeepMind's PaperLib: 25 modules, 1,208 public theorems, 241 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineLineProjection` | 40 | Lattice Translations, Compact Torus Intersections, and Affine Line Projections on Tori |
| `AntiPeriodic` | 77 | Unimodular Lattice Vectors, Anti-Periodic Functions, and Projected Gradients |
| `Automorphism` | 62 | Ergodic Toral Automorphisms, Halmos's Strong Mixing Theorem, and Non-Isomorphism with Rotations |
| `CircleSmoothSpace` | 94 | Smooth Calculus and $C^k$ Normed Spaces on the Unit Circle and Unit Torus |
| `ClosedSubgroup` | 36 | Closed Subgroups and Non-Resonant Ergodicity on Unit Tori |
| `CompactCocycle/Basic` | 79 | Smooth Periodic `SO(3)` Cocycles, Zero Degree, and Loop Homotopy Parity |
| `CompactCocycle/LieExponential` | 75 | The `su(2)` Lie-Algebra Coordinates, Rodrigues Exponential, and `SO(3)` Model Elements |
| `CompactCocycle/Renormalization` | 97 | Continued-Fraction Renormalization of Smooth Quasiperiodic `SO(3)` Cocycles |
| `CompactCocycle/RenormalizationLimit` | 22 | Smooth Local `SO(3) → SU(2)` Lifts and Gluing Normalization |
| `CompactCocycle/SmoothLogTame` | 48 | Smooth `SU(2)` Logarithm and Tame Baker--Campbell--Hausdorff Estimates |
| `ConservativeTransitivity` | 12 | Spectral Transitivity of Conservative Torus Endomorphisms |
| `CoveringLift` | 9 | Covering Maps, Equivariant Lifts, and Degree Bounds on the Two-Torus |
| `CoveringTransfer` | 7 | Local Coordinate Charts, Jacobian Bounds, and Fiber-Sum Transfer on the Two-Torus |
| `ExpansionHyperbolicity` | 3 | Non-Uniform Hyperbolicity from Positive Toral Fiber Expansion |
| `Furstenberg` | 34 | Non-Lacunary Semigroups and Furstenberg's Diophantine Theorem |
| `HausdorffDimension` | 82 | Hausdorff Dimension of Measures and Toral Endomorphisms |
| `KroneckerApprox` | 19 | Simultaneous Kronecker Diophantine Approximation |
| `KroneckerClosure` | 76 | Kronecker Equidistribution and Line Containment in Lifted Orbit Closures |
| `KroneckerContinuous` | 17 | Continuous-Multiplier Simultaneous Kronecker Approximation |
| `Lift` | 113 | Two-Torus Lifts, Periodic Observables, and Invariant Expectations |
| `NonUniformHyperbolicity` | 17 | Covering Endomorphisms and Non-Uniform Hyperbolicity on the Two-Torus |
| `PeriodicFlow` | 53 | Periodic Lattice Flows on the Phase Torus |
| `SelfConsistentTransfer` | 53 | Self-Consistent Transfer Operators, Mean-Field Observables, and Strong-to-Weak Calculus |
| `SkewShift` | 60 | Diophantine Torus Skew-Shifts and Binomial Polynomial Orbits |
| `Superdensity` | 23 | Khinchin's Superdensity Theorem on the Circle and the Unit Torus |

### Lattice Translations, Compact Torus Intersections, and Affine Line Projections on Tori

`PaperLib.Dynamics.Torus.AffineLineProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/AffineLineProjection.lean) · 40 public theorems · 6 definitions · 511 lines

This module develops integer lattice translations and lattice-orbit equivalence on $\mathbb{R}^d$, compactness bounds on integer translation vectors meeting two compact subsets of $\mathbb{R}^d$ (yielding finiteness of projected intersections on `UnitAddTorus d`), $\mathrm{GL}_d(\mathbb{Z})$ equivariance of torus projections and projected intersections, and the complete topological dichotomy for affine lines and half-lines on the two-dimensional torus `UnitAddTorus (Fin 2)` (injectivity and half-line density for irrational slope vs. non-injectivity, compactness, closedness, and non-density for rational or vertical lines).

**Main declarations**

- `UnitAddTorus.intVec`, `UnitAddTorus.latticeTranslateSet`, `UnitAddTorus.SameLatticeOrbit`: integer coordinate cast `(d → ℤ) → (d → ℝ)`, lattice set translation, and lattice-orbit equivalence with quotient-projection invariance `torusMk_image_eq_of_sameLatticeOrbit`.
- `UnitAddTorus.finite_intVec_shifts_of_isCompact`, `UnitAddTorus.finite_inter_torusMk_image_of_isCompact`: finiteness of integer shifts $\{v \in \mathbb{Z}^d \mid (S_1 + v) \cap S_2 \ne \emptyset\}$ and projected torus intersections for compact subsets of $\mathbb{R}^d$.
- `UnitAddTorus.torusMk_mulVec_intCast`, `UnitAddTorus.image_matrixAutomorphism_torusMk_image`, `UnitAddTorus.image_matrixAutomorphism_inter_torusMk_image`: $\mathrm{GL}_d(\mathbb{Z})$ equivariance of `torusMk` and torus intersection sets.
- `UnitAddTorus.graphLine`, `UnitAddTorus.graphHalfLineGe`, `UnitAddTorus.verticalLine`: affine slope-intercept lines, upper half-lines, and vertical lines in $\mathbb{R}^2$.
- `UnitAddTorus.injOn_torusMk_graphLine_iff`, `UnitAddTorus.dense_torusMk_image_graphHalfLineGe`, `UnitAddTorus.dense_torusMk_image_graphLine`, `UnitAddTorus.isCompact_torusMk_image_graphLine_of_rat`, `UnitAddTorus.isClosed_torusMk_image_graphLine_of_rat`, `UnitAddTorus.not_dense_torusMk_image_graphLine_of_rat`, `UnitAddTorus.isCompact_torusMk_image_verticalLine`: Kronecker rational-vs.-irrational slope dichotomy for affine lines on `UnitAddTorus (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Equivariance of affine-line torus projections under GL_d(Z) automorphisms, density of irrational-slope lines and half-lines on T^2, and compactness/non-density of rational-slope and vertical lines. (7 declarations; Katok & Hasselblatt 1995)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*


### Unimodular Lattice Vectors, Anti-Periodic Functions, and Projected Gradients

`PaperLib.Dynamics.Torus.AntiPeriodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/AntiPeriodic.lean) · 77 public theorems · 11 definitions · 880 lines

Flags: 1 formalization caveat

This module develops four reusable components for lattice geometry, periodic/antiperiodic analysis, and differential geometry of level sets:

1. **Unimodular integer vectors, gcd normalization, and orthogonal sublattices**: coordinate characterizations of `Module.IsUnimodular ℤ L` on finite-rank integer lattices `ι → ℤ` via `L ⬝ᵥ z = 1`, `Int.vecGcd L = 1`, and indivisibility; primitive normalization `Int.primVec`; orthogonal sublattices `Int.orthSubgroup L`, `(ι → ℤ) ⧸ Int.orthSubgroup L ≃+ ℤ`, unique factorization of integer functionals vanishing on `Int.orthSubgroup L`, and quotient index.
2. **Divergence of the inverse-cube lattice series**: divergence of `∑ ‖L‖⁻³` over primitive integer vectors `L ∈ ℤ³` with odd coordinate sum, and hence over all primitive `L ∈ ℤ³`.
3. **Antiperiodic level-set translation and derivative equivariance**: extending Mathlib's `Function.Periodic` and `Function.Antiperiodic` with algebraic closure, level/sublevel-set translation identities, orthogonal-sublattice parity dichotomies, and Fréchet derivative and gradient equivariance under periodic and antiperiodic shifts.
4. **Projected plane gradients and intrinsic outward/inward normal vectors**: orthogonal projection `Function.planeGradient H f x` of `gradient f x` onto `Hᗮ`, directional derivatives along `planeGradient`, and intrinsic one-sided normal predicates `Set.IsOutwardNormalAt` and `Set.IsInwardNormalAt` with translation invariance and sublevel/superlevel characterizations.

**Main declarations**

- `Module.isUnimodular_int_pi_iff_exists_dotProduct_eq_one`, `Module.isUnimodular_int_pi_iff_vecGcd_eq_one`, `Module.isUnimodular_int_pi_iff_indivisible`
- `Int.vecGcd`, `Int.primVec`, `Int.vecGcd_smul_primVec`, `Int.isUnimodular_primVec_of_ne_zero`, `Int.eq_smul_primVec_unique`
- `Int.dotProductAddHom`, `Int.orthSubgroup`, `Int.surjective_dotProductAddHom`, `Int.quotOrthSubgroupEquivInt`, `Int.exists_eq_mul_dotProduct_of_orthSubgroup_le_ker`, `Int.range_eq_zmultiples_of_eq_mul_dotProduct`, `Int.quotRangeEquivZMod`, `Int.natCard_quot_range_mul_dotProduct`, `Int.finite_quot_range_mul_dotProduct`
- `Int.not_summable_norm_inv_cube_isUnimodular_odd_sum_fin3`, `Int.not_summable_norm_inv_cube_isUnimodular_fin3`
- `Function.Antiperiodic.neg_fun`, `Function.Antiperiodic.add_fun`, `Function.Antiperiodic.sub_fun`, `Function.Antiperiodic.levelSet_neg_eq_translate`, `Function.Antiperiodic.sublevel_gt_eq_translate_of_level`, `Function.Antiperiodic.sublevel_gt_eq_translate`, `Function.Antiperiodic.not_mem_of_isLatticePeriodic`, `Function.Antiperiodic.periodic_or_antiperiodic_of_orthSubgroup`, `Function.Periodic.fderiv_add`, `Function.Periodic.gradient_add`, `Function.Antiperiodic.fderiv_add`, `Function.Antiperiodic.gradient_add`
- `Function.planeGradient`, `Function.inner_planeGradient_eq_zero`, `Function.planeGradient_inner_eq_zero`, `Function.inner_gradient_planeGradient`, `Function.planeGradient_eq_zero_iff`, `Function.Periodic.planeGradient_add`, `Function.Antiperiodic.planeGradient_add`, `Function.hasDerivAt_comp_add_smul_of_differentiableAt`, `Function.hasDerivAt_comp_add_smul_planeGradient`
- `Set.IsOutwardNormalAt`, `Set.IsInwardNormalAt`, `Set.not_isOutwardNormalAt_and_isInwardNormalAt`, `Set.isOutwardNormalAt_translate_iff`, `Set.isInwardNormalAt_translate_iff`, `Set.isOutwardNormalAt_sublevel_of_hasDerivAt_pos`, `Set.isInwardNormalAt_superlevel_of_hasDerivAt_pos`, `Set.isOutwardNormalAt_sublevel_planeGradient`, `Set.isInwardNormalAt_superlevel_planeGradient`

**Literature-linked results**

- *theorem, close match* — Equivalence of Z-module unimodularity of integer vectors with coordinate coprimality and indivisibility, quotient isomorphism Z^d / v^perp ~= Z, and divergence of inverse-cube sums over primitive vectors in Z^3. (6 declarations; Cassels 1959)
- *theorem, close match* — Antiperiodic symmetry of level/sublevel sets and directional-derivative criteria for outward and inward normals on sublevel and superlevel sets. (6 declarations; Lee 2012)

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Ergodic Toral Automorphisms, Halmos's Strong Mixing Theorem, and Non-Isomorphism with Rotations

`PaperLib.Dynamics.Torus.Automorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/Automorphism.lean) · 62 public theorems · 3 definitions · 1,171 lines

This module develops the ergodic and mixing theory of hyperbolic/ergodic integer toral automorphisms and establishes the genuine measure-theoretic (mod-0 / almost-everywhere factor) non-isomorphism between ergodic toral automorphisms and circle rotations (Halmos 1943; Einsiedler–Ward, Ch. 2):

1. **Non-mixing of circle rotations**: combining discrete spectrum (`AddCircle.hasDiscreteSpectrum_add_left`) with the infinite rank of `Lp ℂ 2 haarAddCircle`, no circle rotation `(α + ·)` or `(· + α)` on `AddCircle p` (`p > 0`) is weakly mixing or strongly mixing for either `haarAddCircle` or `volume`.
2. **Integer matrix endomorphisms and automorphisms on `UnitAddTorus d`**: canonical additive group homomorphisms `UnitAddTorus.matrixEndomorphism A` (for `A : Matrix d d ℤ`) and topological group automorphisms `UnitAddTorus.matrixAutomorphism A` (for `A : GL d ℤ`), their Haar-measure preservation (`A.det ≠ 0`), and the dual character action `mFourier k (matrixEndomorphism A x) = mFourier (Aᵀ *ᵥ k) x`.
3. **Halmos's five-way characterization**: for every `A : GL d ℤ`, the following five conditions are equivalent (`UnitAddTorus.ergodic_matrixAutomorphism_tfae`): (i) `matrixAutomorphism A` is ergodic for `volume`, (ii) `matrixAutomorphism A` is weakly mixing for `volume`, (iii) `matrixAutomorphism A` is strongly mixing for `volume`, (iv) no nonzero dual vector `k : d → ℤ` is periodic under `Aᵀ`, (v) `det (1 - A ^ m) ≠ 0` for all `m > 0`. The implication `(iv) → (iii)` uses the dense spanning-set Koopman criterion `MeasurePreserving.isStronglyMixing_prob_iff_span_tendsto_inner` applied to the Fourier modes `mFourier k`.
4. **Arnold's cat map and one-dimensional obstruction**: explicit witness `UnitAddTorus.catMapGL` for `TauCeti.catMap` satisfying strong mixing, weak mixing, and ergodicity, contrasted with the non-ergodicity of every `GL (Fin 1) ℤ` automorphism and the identity map on any nonempty `UnitAddTorus d`.
5. **Genuine measure-theoretic non-factor and non-isomorphism with circle rotations**: no ergodic toral automorphism admits an almost-everywhere measure-preserving factor map onto any circle rotation, nor a mod-0 measurable isomorphism (`MeasureTheory.IsMeasurablyIsomorphic`), nor a full-measure invariant-subset measurable equivalence, nor a global almost-everywhere equivariant measurable equivalence, with both `UnitAddTorus d` and `Dynamics.FlatTorus n` formulations.

**Main declarations**

- `AddCircle.one_lt_rank_Lp_two_haarAddCircle`, `AddCircle.not_isWeaklyMixing_add_left`, `AddCircle.not_isStronglyMixing_add_left`, `AddCircle.not_isWeaklyMixing_add_right`, `AddCircle.not_isStronglyMixing_add_right`, `AddCircle.not_isWeaklyMixing_add_left_volume`, `AddCircle.not_isStronglyMixing_add_left_volume`, `AddCircle.not_isWeaklyMixing_add_right_volume`, `AddCircle.not_isStronglyMixing_add_right_volume`.
- `UnitAddTorus.matrixEndomorphism`, `UnitAddTorus.matrixEndomorphism_def`, `UnitAddTorus.matrixEndomorphism_apply`, `UnitAddTorus.continuous_matrixEndomorphism`, `UnitAddTorus.measurable_matrixEndomorphism`, `UnitAddTorus.matrixEndomorphism_one`, `UnitAddTorus.matrixEndomorphism_mul`, `UnitAddTorus.matrixEndomorphism_iterate`, `UnitAddTorus.matrixEndomorphism_coe`, `UnitAddTorus.matrixEndomorphism_surjective`, `UnitAddTorus.measurePreserving_matrixEndomorphism`.
- `UnitAddTorus.matrixAutomorphism`, `UnitAddTorus.matrixAutomorphism_def`, `UnitAddTorus.matrixAutomorphism_apply`, `UnitAddTorus.matrixAutomorphism_symm_apply`, `UnitAddTorus.matrixAutomorphism_iterate`, `UnitAddTorus.measurePreserving_matrixAutomorphism`, `UnitAddTorus.measurePreserving_matrixAutomorphism_symm`, `UnitAddTorus.mFourier_matrixEndomorphism`, `UnitAddTorus.mFourier_matrixEndomorphism_iterate`, `UnitAddTorus.mFourier_matrixAutomorphism_iterate`.
- `UnitAddTorus.ergodic_matrixAutomorphism_tfae`, `UnitAddTorus.isStronglyMixing_of_ergodic_matrixAutomorphism`, `UnitAddTorus.isWeaklyMixing_of_ergodic_matrixAutomorphism`, `UnitAddTorus.ergodic_matrixAutomorphism_iff_no_periodic_dual`, `UnitAddTorus.ergodic_matrixAutomorphism_iff_det_one_sub_pow_ne_zero`, `UnitAddTorus.isStronglyMixing_matrixAutomorphism_iff_det_one_sub_pow_ne_zero`.
- `UnitAddTorus.catMapGL`, `UnitAddTorus.catMapGL_def`, `UnitAddTorus.catMapGL_val`, `UnitAddTorus.isStronglyMixing_catMap`, `UnitAddTorus.isWeaklyMixing_catMap`, `UnitAddTorus.ergodic_catMap`, `UnitAddTorus.not_ergodic_matrixAutomorphism_fin_one`, `UnitAddTorus.not_ergodic_matrixAutomorphism_one`.
- `UnitAddTorus.not_exists_ae_semiconj_add_left`, `UnitAddTorus.not_exists_ae_semiconj_add_right`, `UnitAddTorus.not_exists_ae_semiconj_add_left_volume`, `UnitAddTorus.not_exists_ae_semiconj_add_right_volume`, `UnitAddTorus.not_isMeasurablyIsomorphic_add_left`, `UnitAddTorus.not_isMeasurablyIsomorphic_add_right`, `UnitAddTorus.not_isMeasurablyIsomorphic_add_left_volume`, `UnitAddTorus.not_isMeasurablyIsomorphic_add_right_volume`, `UnitAddTorus.not_exists_measurableEquiv_fullMeasure_add_left`, `UnitAddTorus.not_exists_measurableEquiv_ae_semiconj_add_left`, `UnitAddTorus.exists_ergodic_automorphism_not_isMeasurablyIsomorphic_rotation`.
- `Dynamics.flatTorusContinuousAddEquivUnitAddTorus_toralEndomorphism`, `Dynamics.measurePreserving_toralEndomorphism`, `Dynamics.isMeasurablyIsomorphic_toralEndomorphism_matrixEndomorphism`, `Dynamics.ergodic_toralEndomorphism_tfae`, `Dynamics.isStronglyMixing_of_ergodic_toralEndomorphism`, `Dynamics.isStronglyMixing_toralEndomorphism_catMap`, `Dynamics.ergodic_toralEndomorphism_catMap`, `Dynamics.not_exists_ae_semiconj_toralEndomorphism_add_left`, `Dynamics.not_isMeasurablyIsomorphic_toralEndomorphism_add_left`, `Dynamics.not_exists_measurableEquiv_fullMeasure_toralEndomorphism_add_left`.

**Literature-linked results**

- *theorem, exact match* — Haar measure preservation and equivalence of ergodicity, weak mixing, strong mixing, and absence of nontrivial finite dual character orbits for toral automorphisms and endomorphisms, separating them measurably from torus translations. (10 declarations; Halmos 1943)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Halmos 1943](https://doi.org/10.1090/s0002-9904-1943-07995-5), *On automorphisms of compact groups*


### Smooth Calculus and $C^k$ Normed Spaces on the Unit Circle and Unit Torus

`PaperLib.Dynamics.Torus.CircleSmoothSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/CircleSmoothSpace.lean) · 94 public theorems · 19 definitions · 1,258 lines

This module develops reusable smooth calculus on the unit circle `UnitAddCircle = ℝ / ℤ` and the `N`-dimensional unit torus `UnitAddTorus (Fin N) = (ℝ / ℤ)^N`, extending the canonical manifold structures in `TauCeti.Geometry.Manifold.Instances.AddCircle` and `TauCeti.Geometry.Manifold.Instances.AddCircle.Torus`.

**Main definitions and results**

- `UnitAddCircle.circleDeriv`, `UnitAddCircle.circleMapDeriv`, `UnitAddCircle.iteratedCircleDeriv`: first and iterated manifold derivatives on `UnitAddCircle`, together with periodic-lift bridge lemmas (`circleDeriv_coe`, `iteratedCircleDeriv_coe`, `circleMapDeriv_of_lift`), regularity preservation (`contMDiff_circleDeriv`, `contMDiff_iteratedCircleDeriv`), linearity, and the measure identification `UnitAddCircle.volume_eq_haarAddCircle`.
- `UnitAddCircle.prodPartial₁`, `UnitAddCircle.prodPartial₂`, `UnitAddCircle.prodMixedPartial`, `UnitAddCircle.prodCkNorm`: partial and mixed derivatives (`prodPartial₁_def`, `prodPartial₁_apply`, `prodPartial₁_coe`, `prodPartial₂_def`, `prodPartial₂_apply`, `prodPartial₂_coe`) and $C^k$ seminorms on the two-torus `UnitAddCircle × UnitAddCircle`.
- `UnitAddCircle.CircleCk`: the real normed space $C^k(\mathbb{T}, \mathbb{R})$ equipped with `UnitAddCircle.ckNorm`, continuous forgetful embeddings `CircleCk.embed`, the convex set of smooth probability densities `CircleCk.probDensities`, the zero-mean submodule `CircleCk.zeroMeanSubmodule`, associated probability measures `CircleCk.toMeasure`, weak convergence under norm convergence (`CircleCk.tendsto_integral_mul_of_tendsto_norm`), and non-degenerate witnesses (`CircleCk.one`, `CircleCk.cosTwoPi`).
- `UnitAddTorus.torusModel`, `UnitAddTorus.torusCoordDeriv`, `UnitAddTorus.jacobianEntry`, `UnitAddTorus.IsDiagonalJacobian`: coordinate partial derivatives and Jacobian entries on `UnitAddTorus (Fin N)`, preservation of diagonal Jacobians under composition and iteration (`IsDiagonalJacobian.iterate`), and lifting to Euclidean Fréchet derivatives (`torusCoordDeriv_comp_coe`, `continuous_torusCoordDeriv`).
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Equivalence of manifold smoothness on T with periodic smoothness on R, continuous embeddings C^{k+1}(T) -> C^k(T), probability-measure integration bounds, and coordinate Jacobian decomposition on T^N. (6 declarations; Lee 2012)

**Sources**: [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Closed Subgroups and Non-Resonant Ergodicity on Unit Tori

`PaperLib.Dynamics.Torus.ClosedSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/ClosedSubgroup.lean) · 36 public theorems · 1 definitions · 729 lines

This module develops four interrelated structural tools for translations and closed subgroups on finite-dimensional real vector spaces and unit additive tori `UnitAddTorus d`:

1. **Ergodicity of non-resonant torus translations**: a translation `x ↦ torusMk α + x` on `UnitAddTorus d` (`[Fintype d]`) is ergodic for `volume` if and only if `IsNonResonantModZ α` (`UnitAddTorus.ergodic_add_left_torusMk_iff`), whence every a.e.-invariant measurable real function is a.e. constant (`UnitAddTorus.ae_eq_const_of_isNonResonantModZ_invariant`).
2. **Bourbaki decomposition of closed additive subgroups**: for any additive subgroup `H` of a real vector space `E`, `AddSubgroup.largestSubspace H` is the largest real subspace contained in `H`; when `E` is finite-dimensional normed and `H` is closed, `H` splits as `H.largestSubspace ⊔ (H ⊓ W)` for any complement `W` of `H.largestSubspace`, with discrete intersection `H ⊓ W` (`AddSubgroup.discreteTopology_inf_of_isCompl_largestSubspace`, `AddSubgroup.exists_pos_forall_mem_inf_eq_zero`).
3. **Closed subgroups of `UnitAddTorus d` and rational-coset linear lines**: lifting a closed subgroup `H ≤ UnitAddTorus d` to `Htilde = H.comap (torusMkAddMonoidHom d)` yields a positive integer `m` such that `m • x ∈ Htilde.largestSubspace + ℤ^d` for all `x ∈ Htilde` (`UnitAddTorus.exists_pos_nsmul_mem_largestSubspace_add_int`). Applied to the topological closure of `ℤ · (q • torusMk f)`, this decomposes `f = f₀ + v` with `f₀ : d → ℚ` and `torusMk (t • v)` inside the orbit closure for all `t : ℝ` (`UnitAddTorus.exists_rat_add_line_subset_closure_zsmul`).
4. **Primitive vectors in `ℤ²` and unimodular change of basis**: characterization of `Module.IsUnimodular ℤ h` by `Int.gcd (h 0) (h 1) = 1` (`Module.isUnimodular_fin_two_iff_gcd_eq_one`) and construction of `A : GL (Fin 2) ℤ` with `det A = 1` sending `h` to `![0, 1]` together with the induced dot-product and Fourier-mode reduction (`Matrix.exists_gl_fin_two_mulVec_eq_e1`, `Matrix.exists_gl_fin_two_transpose_mulVec_eq_e1`, `UnitAddTorus.exists_sl_fin_two_for_primitive`).

**Main declarations**

- `UnitAddTorus.ergodic_add_left_torusMk_of_isNonResonantModZ`, `UnitAddTorus.ergodic_add_left_torusMk_iff`, `UnitAddTorus.ae_eq_const_of_isNonResonantModZ_invariant`, `UnitAddTorus.ergodic_add_left_torusMk_sqrt_two_fin_one`, `UnitAddTorus.not_ergodic_add_left_torusMk_zero`.
- `AddSubgroup.largestSubspace`, `AddSubgroup.mem_largestSubspace`, `AddSubgroup.largestSubspace_le_toAddSubgroup`, `AddSubgroup.le_largestSubspace_iff`, `AddSubgroup.isClosed_largestSubspace`, `AddSubgroup.eq_largestSubspace_sup_inf`, `AddSubgroup.discreteTopology_inf_of_isCompl_largestSubspace`, `AddSubgroup.exists_pos_forall_mem_inf_eq_zero`, `AddSubgroup.exists_isCompl_discreteTopology_and_eq_sup_inf`.
- `UnitAddTorus.isClosed_comap_torusMk`, `UnitAddTorus.intCast_mem_comap_torusMk`, `UnitAddTorus.closure_range_mul_zsmul_eq_topologicalClosure_zmultiples`, `UnitAddTorus.exists_pos_nsmul_mem_largestSubspace_add_int`, `UnitAddTorus.exists_rat_add_line_subset_closure_zsmul`.
- `Module.isUnimodular_fin_two_iff_gcd_eq_one`, `Matrix.dotProduct_map_mulVec_eq_of_transpose_mulVec_eq_e1`, `Matrix.exists_gl_fin_two_transpose_mulVec_eq_e1`, `Matrix.exists_gl_fin_two_mulVec_eq_e1`, `UnitAddTorus.exists_sl_fin_two_for_primitive`.
- Concrete witnesses and sharpness: `AddSubgroup.largestSubspace_zmultiples_one_real`, `AddSubgroup.largestSubspace_top_prod_zmultiples_one`, `AddSubgroup.largestSubspace_comap_proj_one_zmultiples_one`, `AddSubgroup.largestSubspace_ratCast_range`, `AddSubgroup.not_discreteTopology_ratCast_range`, `Matrix.exists_gl_fin_two_mulVec_eq_e1_two_three`, `Matrix.not_exists_gl_fin_two_mulVec_eq_e1_two_four`.

**Literature-linked results**

- *theorem, close match* — Closedness of the largest contained vector subspace, decomposition H = V + (H cap W) of closed additive subgroups of R^d into a linear subspace and a discrete complement, and unimodular primitive-vector basis extension in GL_2(Z). (7 declarations; Rudin 1990)

**Sources**: [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*


### Smooth Periodic `SO(3)` Cocycles, Zero Degree, and Loop Homotopy Parity

`PaperLib.Dynamics.Torus.CompactCocycle.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/CompactCocycle/Basic.lean) · 79 public theorems · 14 definitions · 1,286 lines

Foundational theory for smooth periodic cocycles taking values in `SO(3)` and `SU(2)`:

- `Dynamics.IsSmoothPeriodicSO3` and `Dynamics.IsSmoothPeriodicSU2`: $C^\infty$ $p$-periodic maps into `SO(3)` and `SU(2)` with algebraic closure and `TauCeti.SU2.toSO3` transfer.
- `Dynamics.toAddCircleMap`, `Dynamics.cocycleIterate`, and `Dynamics.conjugateCocycle`: circle quotient lifts, two-sided quasiperiodic cocycle iterates, and cocycle conjugation.
- `Dynamics.IsSmoothAlmostReduciblePer`, `Dynamics.IsSmoothAlmostReducible`, and `Dynamics.HasZeroDegreeSO3`: $C^\infty$ almost reducibility (with sequential equivalence), uniform derivative `BddAbove` regularity for smooth periodic cocycles, conjugation invariance of zero degree, and the implication from almost reducibility to zero degree.
- `Dynamics.simplyConnectedSpace_su2`, `Dynamics.HasTrivialSU2Lift`, `Dynamics.HasAntiperiodicSU2Lift`, `Dynamics.exists_su2_lift_of_periodic`, `Dynamics.su2LoopLiftParity`, and `Dynamics.homotopic_const_iff_su2LoopLiftParity_eq_one`: homotopy classification of loops in `SO(3)` via the `SU(2) → SO(3)` double cover.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSmoothPeriodicSO3`, `isSmoothPeriodicSO3_def`, `isSmoothPeriodicSO3_iff`, `IsSmoothPeriodicSO3.contDiff`, `IsSmoothPeriodicSO3.periodic`, `IsSmoothPeriodicSO3.continuous`, `IsSmoothPeriodicSO3.differentiable`, `isSmoothPeriodicSO3_const`, `isSmoothPeriodicSO3_one`, `IsSmoothPeriodicSO3.mul`, `IsSmoothPeriodicSO3.inv`, `IsSmoothPeriodicSO3.comp_add`, `IsSmoothPeriodicSO3.nsmul_period`, `IsSmoothPeriodicSO3.two_of_one`, `isSmoothPeriodicSO3_so3RotZ`, `IsSmoothPeriodicSU2`, `isSmoothPeriodicSU2_def`, `isSmoothPeriodicSU2_iff`, `IsSmoothPeriodicSU2.contDiff`, `IsSmoothPeriodicSU2.periodic`, `IsSmoothPeriodicSU2.continuous`, `isSmoothPeriodicSU2_const`, `isSmoothPeriodicSU2_one`, `IsSmoothPeriodicSU2.mul`, `IsSmoothPeriodicSU2.inv`, `IsSmoothPeriodicSU2.comp_add`, `IsSmoothPeriodicSU2.nsmul_period`, `IsSmoothPeriodicSU2.two_of_one`, `IsSmoothPeriodicSU2.toSO3`, `toAddCircleMap`, `toAddCircleMap_def`, `toAddCircleMap_coe`, `toAddCircleMap_const`, `cocycleIterate`, `cocycleIterate_def`, `cocycleIterate_zero`, `cocycleIterate_one`, `cocycleIterate_succ_natCast`, `cocycleIterate_neg_natCast`, `cocycleIterate_add_one` …

**Literature-linked results**

- *theorem, close match* — Cocycle conjugacy equivariance, preservation of topological degree zero under smooth almost reducibility, and dichotomy of smooth periodic SO(3) loops into periodic (degree-zero) and antiperiodic (nontrivial homotopy) SU(2) lifts. (7 declarations; Eliasson 2001)

**Sources**: [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Eliasson 2001](https://doi.org/10.1090/pspum/069/1858550), *Almost reducibility of linear quasi-periodic systems*


### The `su(2)` Lie-Algebra Coordinates, Rodrigues Exponential, and `SO(3)` Model Elements

`PaperLib.Dynamics.Torus.CompactCocycle.LieExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/CompactCocycle/LieExponential.lean) · 75 public theorems · 8 definitions · 639 lines

Explicit `(t, z) : ℝ × ℂ` coordinates on $\mathfrak{su}(2)$, the Rodrigues exponential formula and `C^∞` smoothness of `su2Exp`, and canonical geodesic/anti-commuting model elements in `TauCeti.SU2` and `Matrix.specialOrthogonalGroup (Fin 3) ℝ` with their double-cover images and conjugation laws.

**Public declarations** (extracted from source; the module docstring lists none)

`su2Bracket`, `su2Bracket_def`, `su2Bracket_apply_zero_zero`, `su2Bracket_apply_zero_one`, `su2Bracket_apply_one_zero`, `su2Bracket_apply_one_one`, `su2Bracket_zero`, `su2Bracket_add`, `su2Bracket_smul`, `su2Bracket_neg`, `su2Bracket_injective`, `su2Bracket_inj`, `su2Bracket_eq_zero_iff`, `su2Bracket_conjTranspose`, `su2Bracket_trace`, `su2Bracket_sq`, `su2Bracket_det`, `su2Bracket_eq_I_smul_pauli`, `su2Bracket_mem_skewAdjoint`, `su2BracketRadius`, `su2BracketRadius_def`, `su2BracketRadius_nonneg`, `su2BracketRadius_sq`, `su2BracketRadius_zero`, `su2BracketRadius_neg_left`, `su2BracketRadius_neg_right`, `su2BracketRadius_neg`, `su2BracketRadius_conj`, `su2BracketRadius_eq_zero_iff`, `su2Bracket_sq_eq_neg_radius_sq`, `norm_su2Bracket`, `contDiff_su2Bracket`, `exp_su2Bracket_rodrigues`, `exp_su2Bracket_mem_su2`, `su2Exp`, `su2Exp_def`, `coe_su2Exp`, `su2Exp_zero`, `su2Exp_neg`, `su2Exp_rodrigues` …

**Literature-linked results**

- *theorem, close match* — Pauli decomposition and Cayley–Hamilton identity X^2 = -r^2 I on su(2), closed-form Rodrigues matrix exponential formula, double-cover projection onto SO(3) z-axis rotations, and conjugation identities. (7 declarations; Hall 2015)

**Sources**: [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


### Continued-Fraction Renormalization of Smooth Quasiperiodic `SO(3)` Cocycles

`PaperLib.Dynamics.Torus.CompactCocycle.Renormalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/CompactCocycle/Renormalization.lean) · 97 public theorems · 13 definitions · 1,346 lines

Develops `SL(2, ℤ)` continued-fraction renormalization for commuting pairs `(step₀, map₀, step₁, map₁)` in `SO(3)` and `SU(2)`, projective `SU(2)` anti-commutation invariants, the `2 × 2` normal form for almost anti-commuting pairs in `SU(2)`, polynomial $C^r$ growth of `cocycleIterate`, and $C^r$ convergence of the continued-fraction renormalization sequence for zero-degree `SO(3)` cocycles, under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`CocycleAction`, `Commutes`, `commutes_def`, `commutes_iff`, `ofPeriodic`, `ofPeriodic_def`, `ofPeriodic_step₀`, `ofPeriodic_map₀`, `ofPeriodic_map₀_apply`, `ofPeriodic_step₁`, `ofPeriodic_map₁`, `ofPeriodic_map₁_apply`, `ofPeriodic_commutes_iff`, `swap`, `swap_def`, `swap_step₀`, `swap_map₀`, `swap_map₀_apply`, `swap_step₁`, `swap_map₁`, `swap_map₁_apply`, `swap_swap`, `swap_commutes_iff`, `cfStep`, `cfStep_def`, `cfStep_step₀`, `cfStep_map₀`, `cfStep_map₀_apply`, `cfStep_step₁`, `cfStep_map₁`, `cfStep_map₁_apply`, `cfStep_commutes`, `cfStep_inv`, `rescale`, `rescale_def`, `rescale_step₀`, `rescale_map₀`, `rescale_map₀_apply`, `rescale_step₁`, `rescale_map₁` …

**Literature-linked results**

- *theorem, close match* — Preservation of commutativity and antiperiodic SU(2) commutator sign (-I) under Gauss continued-fraction renormalization steps, SU(2) almost-anticommuting normal form, and C^r derivative decay of renormalized cocycle actions. (7 declarations; Eliasson 2001)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Eliasson 2001](https://doi.org/10.1090/pspum/069/1858550), *Almost reducibility of linear quasi-periodic systems*


### Smooth Local `SO(3) → SU(2)` Lifts and Gluing Normalization

`PaperLib.Dynamics.Torus.CompactCocycle.RenormalizationLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/CompactCocycle/RenormalizationLimit.lean) · 22 public theorems · 16 definitions · 1,403 lines

Develops two analytical components for smooth quasiperiodic `SO(3)` and `SU(2)` cocycles:

1. Smooth local inversion `Dynamics.so3ToSU2NearOne` of the Pauli double cover `TauCeti.SU2.toSO3`, yielding `C^∞` regularity, an explicit Lie-algebra derivative formula, and uniform higher-derivative bounds and convergence for continuous `SU(2)` lifts of smooth `SO(3)` cocycles (`Dynamics.contDiff_of_toSO3_eq`, `Dynamics.deriv_su2Lift_eq`, `Dynamics.bddAbove_su2Lift_iteratedDeriv`, `Dynamics.tendsto_su2Lift_iteratedDeriv_of_so3`, `Dynamics.tendsto_su2Lift_iteratedDeriv_bound`, `Dynamics.contDiff_toSO3_of_su2`).
2. Plateau-localized matrix logarithm estimates (`Dynamics.su2PlateauLog`, `Dynamics.cNorm_plateauLog_le`) and the smooth gluing normalizer `Dynamics.su2GlueNormalizer` conjugating `(1, Ft)` to `(1, 1)` on `ℝ` with linear `C^r` control on `[0, 2]` (`Dynamics.su2GlueNormalizer_cocycle`, `Dynamics.contDiff_su2GlueNormalizer`, `Dynamics.su2GlueNormalizer_eq_on_Icc`).

**Public declarations** (extracted from source; the module docstring lists none)

`so3ToSU2NearOne`, `so3ToSU2NearOne_def`, `so3ToSU2NearOne_one`, `so3ToSU2NearOne_toSO3`, `contDiffOn_so3ToSU2NearOne`, `su2LiftDerivMap`, `su2LiftDerivMap_apply`, `contDiff_of_toSO3_eq`, `deriv_su2Lift_eq`, `bddAbove_su2Lift_iteratedDeriv`, `tendsto_su2Lift_iteratedDeriv_of_so3`, `tendsto_su2Lift_iteratedDeriv_bound`, `su2DistOneSq_lt_one_of_norm_lt`, `norm_su2Exp_mul₃_sub_one_le`, `contDiffOn_su2LogSeries`, `su2PlateauLog`, `su2PlateauLog_def`, `su2PlateauLog_eq_su2LogCoord`, `cNorm_plateauLog_le`, `su2GlueNormalizer`, `su2GlueNormalizer_def`, `su2GlueNormalizer_cocycle`, `contDiff_su2GlueNormalizer`, `isSmoothBounded_comp_sub_const`, `su2GlueNormalizer_eq_on_Icc`, `contDiff_toSO3_of_su2`

**Literature-linked results**

- *theorem, close match* — Transfer of C^r convergence near the identity from SO(3) cocycles to SU(2) lifts and construction of smooth periodic gauge normalizers via plateau logarithm interpolation. (6 declarations; Eliasson 2001)

**Sources**: [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Eliasson 2001](https://doi.org/10.1090/pspum/069/1858550), *Almost reducibility of linear quasi-periodic systems*


### Smooth `SU(2)` Logarithm and Tame Baker--Campbell--Hausdorff Estimates

`PaperLib.Dynamics.Torus.CompactCocycle.SmoothLogTame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/CompactCocycle/SmoothLogTame.lean) · 48 public theorems · 17 definitions · 1,440 lines

Coordinate extraction on `su(2)`, the principal-branch power-series logarithm `su2Log` inverting `su2Exp` on the neighborhood `su2BracketRadius t z < π / 3` (equivalently `su2DistOneSq g < 1`), analyticity and quadratic vanishing of the three-factor BCH remainder `bchRemainderCoord`, and tame `C^k` estimates for `bchRemainderCoord (X t) (Y t) (Z t)` via Landau--Kolmogorov interpolation.

**Public declarations** (extracted from source; the module docstring lists none)

`su2Coord`, `su2Coord_def`, `su2Coord_fst`, `su2Coord_snd`, `su2Coord_zero`, `su2Coord_add`, `su2Coord_neg`, `su2Coord_sub`, `su2Coord_smul`, `su2Coord_su2Bracket`, `su2Bracket_su2Coord`, `norm_su2Coord_le_su2BracketRadius`, `su2BracketRadius_le_two_mul_norm`, `su2DistOneSq`, `su2DistOneSq_def`, `su2DistOneSq_one`, `su2DistOneSq_eq_chordSq`, `su2DistOneSq_nonneg`, `su2DistOneSq_su2Exp`, `su2DistOneSq_su2Exp_le`, `exists_su2Exp_eq_of_trace_gt`, `exists_su2Exp_eq_of_su2DistOneSq_lt_one`, `su2LogSeries`, `su2LogSeries_def`, `su2LogSeries_zero`, `su2Log`, `su2Log_def`, `su2Log_one`, `su2LogCoord`, `su2LogCoord_def`, `su2LogCoord_one`, `su2Log_su2Exp`, `su2LogCoord_su2Exp`, `su2Exp_su2LogCoord`, `su2ExpMat`, `su2ExpMat_def`, `su2ExpMat_zero`, `bchCoord`, `bchCoord_def`, `bchCoord_zero_zero_zero` …

**Literature-linked results**

- *theorem, close match* — Exact local inversion between su2Exp and su2LogCoord on the open ball near I in SU(2), smoothness of the three-factor Baker–Campbell–Hausdorff map, and tame quadratic C^r remainder bounds. (6 declarations; Eliasson 2001)

**Sources**: [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Eliasson 2001](https://doi.org/10.1090/pspum/069/1858550), *Almost reducibility of linear quasi-periodic systems*


### Spectral Transitivity of Conservative Torus Endomorphisms

`PaperLib.Dynamics.Torus.ConservativeTransitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/ConservativeTransitivity.lean) · 12 public theorems · 12 definitions · 1,439 lines

This module formalizes Andersson's spectral criterion for topological transitivity of conservative covering endomorphisms of the two-dimensional torus $\mathbb{T}^2 = (\mathbb{R}/\mathbb{Z})^2$ (Andersson 2016, *Nonlinearity* 29, 1047–1055) under standard Lean axioms:

1. **Unit-circle eigenvalue avoidance (`Matrix.HasNoUnitCircleEigenvalues`)**: a $2 \times 2$ integer matrix $E$ has no complex characteristic roots of modulus $1$. When $|\det E| \ge 2$, non-real conjugate roots automatically have modulus $\sqrt{|\det E|} > 1$, so `Matrix.HasNoUnitCircleEigenvalues` is equivalent to neither $1$ nor $-1$ being a real characteristic root (`Matrix.hasNoUnitCircleEigenvalues_iff_not_isRoot_one_neg_one`), and for all $n \ge 1$ it is invariant under replacing $E$ by $E^n$ (`Matrix.hasNoUnitCircleEigenvalues_pow_iff`).
2. **Planar rectangle path-crossing (`Dynamics.exists_eq_of_planar_rect_crossing`)**: an elementary proof (under standard Lean axioms) via a discrete four-half-plane $\arctan$ cocycle on $[0, 1]^2$ that any continuous horizontal path crossing $[-X, X] \times [-Y, Y]$ from left to right intersects any continuous vertical path crossing $[-X, X] \times [-Y, Y]$ from bottom to top.
3. **Andersson's conservative endomorphism transitivity theorem (`UnitAddTorus.isTopologicallyTransitive_of_hasNoUnitCircleEigenvalues`, `UnitAddTorus.isTopologicallyTransitive_iterate_of_hasNoUnitCircleEigenvalues`)**: if $g : \mathbb{T}^2 \to \mathbb{T}^2$ preserves Haar `volume` and admits a planar homeomorphism lift $F : \mathbb{R}^2 \simeq_{\mathrm{top}} \mathbb{R}^2$ with integer linear part $E$ satisfying $|\det E| \ge 2$ and `E.HasNoUnitCircleEigenvalues`, then $g$ and all of its positive iterates $g^{[n]}$ ($n \ge 1$) are topologically transitive.
4. **Sharpness and non-vacuity witnesses**:
- `Matrix.witness_catMapMat_hasNoUnitCircleEigenvalues`: Arnold's cat matrix satisfies `HasNoUnitCircleEigenvalues`.
- `Matrix.witness_diagOneTwo_not_hasNoUnitCircleEigenvalues` and `UnitAddTorus.witness_diagOneTwo_conservative_not_isTopologicallyTransitive`: $E = \mathrm{diag}(1, 2)$ has $|\det E| = 2 \ge 2$, preserves Haar `volume`, and admits a homeomorphism lift, yet fails `HasNoUnitCircleEigenvalues` and fails `Dynamics.IsTopologicallyTransitive`.
- `UnitAddTorus.witness_not_measurePreserving_not_isTopologicallyTransitive`: $E = \mathrm{diag}(2, 2)$ satisfies $|\det E| = 4 \ge 2$ and `HasNoUnitCircleEigenvalues`, yet the dissipative perturbation $F(x_0, x_1) = (2 x_0,\, 2 x_1 - \frac{1}{4}\sin(2\pi x_1))$ descends to a torus map with a proper closed forward-invariant strip, refuting topological transitivity without Haar preservation.
- `UnitAddTorus.witness_twoId_conservative_isTopologicallyTransitive`: $E = \mathrm{diag}(2, 2)$ induces a conservative degree-$4$ torus endomorphism satisfying all hypotheses and total topological transitivity.

**Main declarations**

- `Matrix.HasNoUnitCircleEigenvalues`, `Matrix.hasNoUnitCircleEigenvalues_def`, `Matrix.hasNoUnitCircleEigenvalues_iff`, `Matrix.hasNoUnitCircleEigenvalues_iff_not_isRoot_one_neg_one`, `Matrix.hasNoUnitCircleEigenvalues_pow_iff`.
- `Dynamics.exists_eq_of_planar_rect_crossing`.
- `UnitAddTorus.isTopologicallyTransitive_of_hasNoUnitCircleEigenvalues`, `UnitAddTorus.isTopologicallyTransitive_iterate_of_hasNoUnitCircleEigenvalues`.
- `Matrix.witness_catMapMat_hasNoUnitCircleEigenvalues`, `Matrix.witness_diagOneTwo_not_hasNoUnitCircleEigenvalues`, `UnitAddTorus.witness_diagOneTwo_conservative_not_isTopologicallyTransitive`, `UnitAddTorus.witness_not_measurePreserving_not_isTopologicallyTransitive`, `UnitAddTorus.witness_twoId_conservative_isTopologicallyTransitive`.

**Literature-linked results**

- *theorem, exact match* — Andersson theorem that every conservative (Haar-preserving) continuous map of T^2 homotopic to an integer matrix without unit-circle eigenvalues is topologically transitive (together with all positive iterates), plus sharpness counterexamples. (6 declarations; Andersson 2016)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Andersson 2016](https://doi.org/10.1088/0951-7715/29/3/1047), *Transitivity of conservative toral endomorphisms*


### Covering Maps, Equivariant Lifts, and Degree Bounds on the Two-Torus

`PaperLib.Dynamics.Torus.CoveringLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/CoveringLift.lean) · 9 public theorems · 6 definitions · 628 lines

This module develops covering-space lifting and degree infrastructure for continuous and `C^1` self-maps of the two-dimensional unit additive torus `UnitAddTorus (Fin 2) = (ℝ / ℤ)²`:

1. **Covering maps (`UnitAddTorus`)**:
- `UnitAddTorus.isCoveringMap_torusMk`: the canonical quotient projection `torusMk : (Fin 2 → ℝ) → UnitAddTorus (Fin 2)` is a covering map.
- `UnitAddTorus.isCoveringMap_of_contMDiff_bijective`: every `C^1` everywhere-immersive self-map of `UnitAddTorus (Fin 2)` is a covering map.
- `UnitAddTorus.finite_fiber_of_isCoveringMap`, `UnitAddTorus.surjective_of_isCoveringMap`: every covering self-map of `UnitAddTorus (Fin 2)` is surjective with finite fibers.
2. **Integer-matrix lifts and degree lower bounds (`UnitAddTorus`)**:
- `UnitAddTorus.exists_lift_intMatrix_of_continuous`: every continuous self-map lifts continuously to `Fin 2 → ℝ` equivariantly under an integer matrix `E : Matrix (Fin 2) (Fin 2) ℤ`.
- `UnitAddTorus.not_bijective_of_lift_det_gt_one`, `UnitAddTorus.two_le_natAbs_det_of_isCoveringMap_not_bijective`, `UnitAddTorus.two_le_ncard_fiber_of_isCoveringMap_not_bijective`, `UnitAddTorus.two_le_ncard_fiber_of_lift_det_gt_one`: non-invertible covering maps correspond to `|det E| ≥ 2` and have at least `2` preimages in every fiber.

**Main declarations**

- `UnitAddTorus.isCoveringMap_torusMk`, `UnitAddTorus.isCoveringMap_of_contMDiff_bijective`, `UnitAddTorus.finite_fiber_of_isCoveringMap`, `UnitAddTorus.surjective_of_isCoveringMap`.
- `UnitAddTorus.exists_lift_intMatrix_of_continuous`, `UnitAddTorus.not_bijective_of_lift_det_gt_one`, `UnitAddTorus.two_le_natAbs_det_of_isCoveringMap_not_bijective`, `UnitAddTorus.two_le_ncard_fiber_of_isCoveringMap_not_bijective`, `UnitAddTorus.two_le_ncard_fiber_of_lift_det_gt_one`.

**Literature-linked results**

- *theorem, close match* — Covering-map property of the universal projection R^d -> T^d, affine lifting F(x) = A x + c of continuous torus maps, and degree/fiber-cardinality lower bound >= 2 for non-invertible smooth torus coverings. (6 declarations; Katok & Hasselblatt 1995)

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### Local Coordinate Charts, Jacobian Bounds, and Fiber-Sum Transfer on the Two-Torus

`PaperLib.Dynamics.Torus.CoveringTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/CoveringTransfer.lean) · 7 public theorems · 11 definitions · 1,127 lines

This module establishes local `C^1` coordinate charts, Haar volume preservation on small balls, uniform Jacobian bounds, fiberwise reciprocal-Jacobian summation, and the global fiber-sum change-of-variables integral identity for `C^1` local diffeomorphisms of `UnitAddTorus (Fin 2)`:

1. **Local coordinate charts, Haar volumes, and Jacobian bounds (`UnitAddTorus`)**:
- `UnitAddTorus.torusMk_volume_image_ball`: `torusMk` preserves Haar measure and Borel measurability on subsets of open balls of radius `1 / 4`.
- `UnitAddTorus.exists_local_chart_diffeo_fin_two`: local `C^1` coordinate lift representation around any point for a `C^1` local diffeomorphism of `UnitAddTorus (Fin 2)`.
- `UnitAddTorus.exists_mfderiv_norm_bound_fin_two`, `UnitAddTorus.exists_absDet_bounds_fin_two`: uniform positive bounds on `‖mfderiv‖` and `|det mfderiv|`.
- `UnitAddTorus.sum_inv_abs_det_mfderiv_fiber`: for conservative `C^1` local diffeomorphisms, `∑ᶠ z ∈ f ⁻¹' {y}, |det D_z f|⁻¹ = 1` at every `y`.
- `UnitAddTorus.exists_absDet_gt_one_of_isCoveringMap_not_bijective`: for non-bijective conservative `C^1` covering endomorphisms, `∃ d₀ > 1, ∀ y, d₀ ≤ |det D_y f|`.
2. **Change-of-variables fiber-sum integral transfer (`UnitAddTorus`)**:
- `UnitAddTorus.integral_eq_integral_finsum_fiber_div_absDet`: for any bounded measurable observable `φ` and `C^1` local diffeomorphism `g : UnitAddTorus (Fin 2) → UnitAddTorus (Fin 2)`, `∫ y, φ y ∂volume = ∫ x, (∑ᶠ y ∈ g ⁻¹' {x}, φ y / |det D_y g|) ∂volume`.

**Main declarations**

- `UnitAddTorus.torusMk_volume_image_ball`, `UnitAddTorus.exists_local_chart_diffeo_fin_two`, `UnitAddTorus.exists_mfderiv_norm_bound_fin_two`, `UnitAddTorus.exists_absDet_bounds_fin_two`, `UnitAddTorus.sum_inv_abs_det_mfderiv_fiber`, `UnitAddTorus.exists_absDet_gt_one_of_isCoveringMap_not_bijective`.
- `UnitAddTorus.integral_eq_integral_finsum_fiber_div_absDet`.

**Literature-linked results**

- *theorem, close match* — Change-of-variables transfer identity int g dVol = int (sum_{x in f^{-1}(y)} g(x)/|det Df(x)|) dVol and fiberwise inverse-Jacobian sum identity sum 1/|det Df(x)| = 1 a.e. for Haar-preserving C^1 covering endomorphisms of T^2. (3 declarations; Viana 2014)

**Sources**: [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*


### Non-Uniform Hyperbolicity from Positive Toral Fiber Expansion

`PaperLib.Dynamics.Torus.ExpansionHyperbolicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/ExpansionHyperbolicity.lean) · 3 public theorems · 11 definitions · 1,468 lines

This module proves unconditionally under standard Lean axioms that every conservative `C^1` covering endomorphism `f` of `UnitAddTorus (Fin 2)` satisfying `PaperLib.Dynamics.HasPositiveToralExpansion` is non-bijective, has homotopy degree `2 ≤ Int.natAbs E.det`, and is non-uniformly hyperbolic with respect to normalized Haar `volume` (`PaperLib.Dynamics.IsManifoldNonUniformlyHyperbolic`).

**Main declarations**

- `Dynamics.not_bijective_of_hasPositiveToralExpansion`: `C_X(f) > 0` rules out bijectivity.
- `Dynamics.two_le_natAbs_det_of_hasPositiveToralExpansion`: `C_X(f) > 0` implies `2 ≤ |det E|`.
- `Dynamics.isManifoldNonUniformlyHyperbolic_of_hasPositiveToralExpansion`: unconditional proof that `HasPositiveToralExpansion f` implies `IsManifoldNonUniformlyHyperbolic` with respect to normalized Haar `volume`.

**Literature-linked results**

- *theorem, close match* — Non-uniform hyperbolicity (all Oseledets Lyapunov exponents nonzero and strictly positive) and topological degree >= 2 for conservative C^1 covering endomorphisms of T^2 with positive fiber expansion rate. (3 declarations; Barreira & Pesin 2007)

**Sources**: [Barreira & Pesin 2007](https://doi.org/10.1017/cbo9781107326026), *Nonuniform Hyperbolicity*; [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*


### Non-Lacunary Semigroups and Furstenberg's Diophantine Theorem

`PaperLib.Dynamics.Torus.Furstenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/Furstenberg.lean) · 34 public theorems · 6 definitions · 1,382 lines

This module develops multiplicative independence of positive integers, non-lacunary subsemigroups of `ℕ+`, Furstenberg's multiplicative gap and consecutive-ratio theorem, and Furstenberg's Diophantine theorem on closed multiplicatively invariant subsets of the unit additive circle `UnitAddCircle = ℝ ⧸ ℤ`, proved elementarily via Boshernitzan's (1994) argument under standard Lean axioms.

**Main declarations**

- `Nat.IsMultiplicativelyIndependent`: multiplicative independence $p^m = q^n \Rightarrow m = n = 0$ on `ℕ`, with `Nat.isMultiplicativelyIndependent_iff_irrational_log_div_log`, `Nat.IsMultiplicativelyIndependent.pow_left_right`, and concrete witnesses (`Nat.isMultiplicativelyIndependent_two_three`, `Nat.not_isMultiplicativelyIndependent_one_left`, `Nat.not_isMultiplicativelyIndependent_pow_self`).
- `Subsemigroup.IsNonLacunary`: non-lacunary subsemigroups $\Sigma \le \mathbb{N}_+$ containing a multiplicatively independent pair, characterized via `Subsemigroup.isNonLacunary_iff_not_subset_powers`, together with the constructors `Subsemigroup.mulGenPNat`, `Subsemigroup.powSemigroup`, `Subsemigroup.congrOneSemigroup`, and `Subsemigroup.gtSemigroup`.
- `Subsemigroup.IsNonLacunary.exists_mem_Ioo_mul` and `Subsemigroup.isNonLacunary_iff_tendsto_nth_ratio`: Furstenberg's multiplicative gap lemma and consecutive-ratio limit characterization.
- `UnitAddCircle.eq_univ_of_isClosed_mul_invariant_of_zero_mem_closure`, `UnitAddCircle.sub_eq_univ_of_isClosed_infinite_mul_invariant`, `UnitAddCircle.eq_univ_or_finite_of_isClosed_mul_invariant`, `UnitAddCircle.dense_mul_of_isNonLacunary_of_irrational`, and `UnitAddCircle.exists_rat_coprime_mem_of_isClosed_mul_invariant`: Furstenberg's Diophantine theorem (closed $\Sigma$-invariant subsets of `UnitAddCircle` are either `Set.univ` or finite subsets of rational points, irrational orbits are dense, and every nonempty closed $\Sigma$-invariant subset contains a rational point whose denominator is coprime to all of $\Sigma$).

**Literature-linked results**

- *theorem, exact match* — Furstenberg theorem that every infinite closed subset of R/Z invariant under a non-lacunary semigroup of circle endomorphisms is all of R/Z, implying density of S alpha mod 1 for irrational alpha (such as {2^m 3^n alpha}). (6 declarations; Furstenberg 1967)
- *theorem, close match* — Elementary metric/asymptotic-ratio proof of Furstenberg Diophantine density theorem via consecutive-element ratios s_{k+1}/s_k -> 1 in non-lacunary semigroups. (3 declarations; Boshernitzan 1994)

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Furstenberg 1967](https://doi.org/10.1007/bf01692494), *Disjointness in ergodic theory, minimal sets, and a problem in diophantine approximation*; [Boshernitzan 1994](https://doi.org/10.1090/s0002-9939-1994-1195714-x), *Elementary Proof of Furstenberg's Diophantine Result*


### Hausdorff Dimension of Measures and Toral Endomorphisms

`PaperLib.Dynamics.Torus.HausdorffDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/HausdorffDimension.lean) · 82 public theorems · 16 definitions · 928 lines

This module develops the Hausdorff dimension of measures on extended metric spaces (`MeasureTheory.measureHausdorffDim`), full-dimension probability measures (`MeasureTheory.IsFullDimensionMeasure`, `MeasureTheory.IsFullDimensionSpaceMeasure`), Property (P) constant positive-measure dimension (`MeasureTheory.HasConstantMeasureDim`, `MeasureTheory.HasConstantPositiveMeasureDim`), the $n$-dimensional flat torus $\mathbb{T}^n = \mathbb{R}^n / \mathbb{Z}^n$ (`Dynamics.FlatTorus`) with its quotient Euclidean norm, canonical projection (`Dynamics.flatTorusQuotient`), topological additive group isomorphism with `UnitAddTorus (Fin n)` (`Dynamics.flatTorusContinuousAddEquivUnitAddTorus`), normalized Haar probability measure (`Dynamics.flatTorusHaarMeasure`) of full Hausdorff dimension $n$ and its measure-preserving bridge to `volume : Measure (UnitAddTorus (Fin n))` (`Dynamics.measurePreserving_flatTorusContinuousAddEquivUnitAddTorus`), local isometry and Hausdorff dimension preservation under the quotient projection, and nonsingular integer toral endomorphisms (`Dynamics.toralEndomorphism`), including the specialization to Arnold's cat map (`TauCeti.catMap`).

**Main declarations**

- `MeasureTheory.measureHausdorffDim`, `MeasureTheory.IsFullDimensionMeasure`, `MeasureTheory.IsFullDimensionSpaceMeasure`, `MeasureTheory.HasConstantMeasureDim`, `MeasureTheory.HasConstantPositiveMeasureDim`: Hausdorff dimension of a measure, full-dimension probability measures on subsets and on the ambient space, constant dimension on positive-measure subsets, and Property (P).
- `MeasureTheory.measureHausdorffDim_le_dimH_support`, `MeasureTheory.measureHausdorffDim_eq_dimH_of_hasConstantPositiveMeasureDim`, `MeasureTheory.isFullDimensionMeasure_of_hasConstantPositiveMeasureDim`, `MeasureTheory.isFullDimensionSpaceMeasure_of_hasConstantPositiveMeasureDim`: topological support upper bound and Property (P) characterizations of full-dimension probability measures.
- `Dynamics.intCastVec`, `Dynamics.intLatticeSubgroup`, `Dynamics.FlatTorus`, `Dynamics.flatTorusQuotient`, `Dynamics.flatTorusAddEquivUnitAddTorus`, `Dynamics.flatTorusContinuousAddEquivUnitAddTorus`, `Dynamics.flatTorusHaarMeasure`, `Dynamics.measurePreserving_flatTorusContinuousAddEquivUnitAddTorus`: integer lattice in $\mathbb{R}^n$, flat torus quotient normed additive group, canonical projection, additive and topological group isomorphisms to `UnitAddTorus (Fin n)`, and normalized Haar probability measure bridged to product Haar `volume`.
- `Dynamics.dimH_image_flatTorusQuotient`, `Dynamics.dimH_preimage_flatTorusQuotient`, `Dynamics.dimH_flatTorus`, `Dynamics.isFullDimensionSpaceMeasure_flatTorusHaarMeasure`, `Dynamics.measureHausdorffDim_flatTorusHaarMeasure`: Hausdorff dimension preservation under the flat torus quotient projection and full Hausdorff dimension $n$ of normalized Haar measure.
- `Dynamics.matrixRealLin`, `Dynamics.toralEndomorphism`, `Dynamics.matrixRealEquiv`, `Dynamics.toralEndomorphism_surjective`, `Dynamics.dimH_preimage_toralEndomorphism`, `Dynamics.toralEndomorphism_catMap_surjective`, `Dynamics.dimH_preimage_toralEndomorphism_catMap`: integer matrix toral endomorphisms, surjectivity and preimage Hausdorff dimension preservation for nonsingular integer matrices, and specialization to `TauCeti.catMap`.

**Literature-linked results**

- *theorem, close match* — Identity between measure Hausdorff dimension and ambient Hausdorff dimension d for Haar measure on the flat d-torus, together with preservation of Hausdorff dimension under preimages of nonsingular linear toral endomorphisms. (6 declarations; Young 1982)

**Sources**: [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Young 1982](https://doi.org/10.1017/s0143385700009615), *Dimension, entropy and Lyapunov exponents*


### Simultaneous Kronecker Diophantine Approximation

`PaperLib.Dynamics.Torus.KroneckerApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/KroneckerApprox.lean) · 19 public theorems · 0 definitions · 371 lines

This module develops simultaneous Kronecker Diophantine approximation over an arbitrary finite index type `ι`, bridging modulo-$\mathbb{Z}$ non-resonance (`UnitAddTorus.IsNonResonantModZ`) with $\mathbb{Q}$-linear independence of $\{1\} \cup \{\theta_j \mid j \in \iota\}$ and deriving both $\mathbb{N}$-multiplier and $\mathbb{Z}$-multiplier approximation theorems (including arbitrary base-point shifts and arbitrarily large multipliers) from forward-orbit density on `UnitAddTorus ι`.

**Main declarations**

- `UnitAddTorus.isNonResonantModZ_iff_linearIndependent_option`, `UnitAddTorus.isNonResonantModZ_of_linearIndependent_option`, `UnitAddTorus.isNonResonantModZ_iff_linearIndependent_cons_one`, `UnitAddTorus.isNonResonantModZ_of_linearIndependent_cons_one`
- `UnitAddTorus.exists_nat_abs_add_mul_sub_sub_lt_of_isNonResonantModZ`, `UnitAddTorus.exists_nat_abs_mul_sub_sub_lt_of_isNonResonantModZ`, `UnitAddTorus.exists_nat_ge_abs_mul_sub_sub_lt_of_isNonResonantModZ`, `UnitAddTorus.exists_int_abs_mul_sub_sub_lt_of_isNonResonantModZ`
- `UnitAddTorus.isNonResonantModZ_iff_forall_exists_nat_abs_mul_sub_sub_lt`, `UnitAddTorus.isNonResonantModZ_iff_forall_exists_int_abs_mul_sub_sub_lt`
- `UnitAddTorus.exists_nat_abs_mul_sub_sub_lt`, `UnitAddTorus.exists_int_abs_mul_sub_sub_lt`, `UnitAddTorus.exists_nat_abs_mul_sub_sub_lt_fin`, `UnitAddTorus.exists_int_abs_mul_sub_sub_lt_fin`
- `UnitAddTorus.linearIndependent_cons_one_sqrt_two_fin_one`, `UnitAddTorus.exists_nat_abs_mul_sqrt_two_sub_sub_lt_fin_one`, `UnitAddTorus.not_exists_int_abs_mul_zero_sub_half_lt`, `UnitAddTorus.not_exists_nat_abs_mul_zero_sub_half_lt`, `UnitAddTorus.not_exists_int_abs_mul_diag_sqrt_two_sub_lt`

**Literature-linked results**

- *theorem, exact match* — Discrete Kronecker approximation theorem: {1, alpha_1, ..., alpha_d} is Q-linearly independent (non-resonant mod Z) if and only if for every target beta and epsilon > 0 there exist n in N (or Z) and p in Z^d with |n alpha_i - beta_i - p_i| &lt; epsilon. (7 declarations; Hardy, Wright, Heath-Brown & Silverman 2008)

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*


### Kronecker Equidistribution and Line Containment in Lifted Orbit Closures

`PaperLib.Dynamics.Torus.KroneckerClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/KroneckerClosure.lean) · 76 public theorems · 7 definitions · 1,023 lines

This module develops discrete Kronecker--Weyl equidistribution and forward-orbit density on the unit additive torus `UnitAddTorus d` under non-resonant translations, primitive module elements and basis $\mathbb{Z}$-lattices, Kronecker's line-containment dichotomy for lifted modulo-$\mathbb{Z}$ orbit closures $S(\theta) = \mathbb{Z}\theta + \mathbb{Z}^\iota \subseteq \mathbb{R}^\iota$, and primitive directional constancy of continuous lattice-periodic functions under irrational shifts.

**Main declarations**

- `UnitAddTorus.torusMk`, `UnitAddTorus.torusMkAddMonoidHom`, `UnitAddTorus.IsNonResonantModZ`
- `UnitAddTorus.tendsto_cesaro_add_nsmul_mFourier_of_isNonResonantModZ`, `UnitAddTorus.tendsto_cesaro_mFourier_of_isNonResonantModZ`, `UnitAddTorus.tendsto_cesaro_add_nsmul_continuousMap_complex_of_isNonResonantModZ`, `UnitAddTorus.tendsto_cesaro_continuousMap_complex_of_isNonResonantModZ`, `UnitAddTorus.denseRange_add_nsmul_torusMk_of_isNonResonantModZ`, `UnitAddTorus.denseRange_nsmul_torusMk_of_isNonResonantModZ`
- `Module.isUnimodular_int_iff`, `Module.IsUnimodular.ne_zero`, `Module.IsUnimodular.neg`, `ZLattice.basisLattice`, `ZLattice.IsLatticePeriodic`
- `Dynamics.modZOrbitSet`, `Dynamics.modZRelationSubmodule`
- `Dynamics.isClosed_modZOrbitSet_of_forall_rat`, `Dynamics.closure_modZOrbitSet_eq_self_of_forall_rat`, `Dynamics.not_exists_line_subset_closure_modZOrbitSet_of_forall_rat`, `Dynamics.exists_primitive_line_subset_closure_modZOrbitSet`, `Dynamics.kronecker_line_closure_modZOrbitSet_tfae`
- `Dynamics.exists_primitive_line_const_of_zPeriodic`, `Dynamics.exists_primitive_basisLattice_line_const_of_isLatticePeriodic`

**Literature-linked results**

- *theorem, exact match* — Weyl Cesàro equidistribution of continuous observables and topological density of forward orbits {x_0 + n alpha mod Z^d} on T^d under non-resonance modulo Z. (5 declarations; Weyl 1916)
- *theorem, close match* — Characterization of when the lifted orbit closure cl(N alpha + Z^d) contains a primitive integer direction line (failing iff all coordinates of alpha are rational), implying directional constancy of continuous lattice-periodic functions. (4 declarations; Hardy, Wright, Heath-Brown & Silverman 2008)

**Sources**: [Kuipers & Niederreiter 1974](https://openalex.org/W1607458528), *Uniform Distribution of Sequences*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Continuous-Multiplier Simultaneous Kronecker Approximation

`PaperLib.Dynamics.Torus.KroneckerContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/KroneckerContinuous.lean) · 17 public theorems · 0 definitions · 394 lines

This module develops continuous positive real-multiplier simultaneous Kronecker Diophantine approximation for $\mathbb{Q}$-linearly independent families $s : \iota \to \mathbb{R}$ over a finite index type $\iota$, together with Mondal's open-interval partition lemma into $Q$ equal subintervals of $(0, 1)$ modulo $1$.

**Main declarations**

- `UnitAddTorus.exists_pos_linearIndependent_option_smul`, `UnitAddTorus.exists_pos_linearIndependent_cons_smul`
- `UnitAddTorus.exists_pos_abs_mul_sub_sub_lt`, `UnitAddTorus.denseRange_pos_smul_torusMk`, `UnitAddTorus.exists_pos_dist_torusMk_lt`
- `UnitAddTorus.exists_pos_mem_Ioo_div_mod_one`, `UnitAddTorus.exists_pos_mem_Ioo_div_mod_one_finset`, `UnitAddTorus.exists_pos_mem_Ioo_div_mod_one_set`
- `UnitAddTorus.linearIndependent_vecCons_one_sqrt_two`, `UnitAddTorus.exists_pos_abs_mul_vecCons_one_sqrt_two_sub_sub_lt`, `UnitAddTorus.exists_pos_mem_Ioo_div_mod_one_vecCons_one_sqrt_two`
- `UnitAddTorus.not_linearIndependent_vecCons_zero`, `UnitAddTorus.not_exists_pos_abs_mul_vecCons_zero_sub_half_lt`, `UnitAddTorus.not_exists_pos_mem_Ioo_div_mod_one_vecCons_zero`, `UnitAddTorus.not_linearIndependent_vecCons_one_two`, `UnitAddTorus.not_exists_pos_abs_mul_vecCons_one_two_sub_lt`, `UnitAddTorus.not_exists_pos_mem_Ioo_div_mod_one_vecCons_one_two`

**Literature-linked results**

- *theorem, exact match* — Continuous-time Kronecker approximation theorem: Q-linearly independent frequencies omega_i yield dense positive-time linear flow orbits {t omega mod 1 : t > 0} in T^d, whereas Q-dependent frequencies fail approximation. (5 declarations; Hardy, Wright, Heath-Brown & Silverman 2008)

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Kuipers & Niederreiter 1974](https://openalex.org/W1607458528), *Uniform Distribution of Sequences*


### Two-Torus Lifts, Periodic Observables, and Invariant Expectations

`PaperLib.Dynamics.Torus.Lift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/Lift.lean) · 113 public theorems · 14 definitions · 1,120 lines

Flags: 2 formalization caveats

This module develops planar integer lattice shifts, the open quotient projection onto the two-dimensional unit additive torus `UnitAddTorus (Fin 2)`, degree-one lifts of continuous torus self-maps, $\mathbb{Z}^2$-periodic real observables together with their continuous torus descent and lift, displacement and $n$-step average displacement functions (linked to `birkhoffSum` and `birkhoffAverage`), invariant expectation functionals, empirical orbit expectations, empirical Dirac probability measures, and the Riesz–Markov–Kakutani equivalence between $F$-invariant expectations and $\bar{F}$-invariant Borel probability measures on `UnitAddTorus (Fin 2)`.

**Main declarations**

- `Dynamics.intShift2D`, `Dynamics.homeomorphIntShift2D`, `Dynamics.torusProj2D`: planar integer lattice shifts as maps and homeomorphisms of $\mathbb{R} \times \mathbb{R}$, and the open quotient projection onto `UnitAddTorus (Fin 2)`.
- `Dynamics.IsTorusLift2D`, `Dynamics.IsTorusLift2D.descendMap`: continuous $\mathbb{Z}^2$-commuting degree-one two-torus lifts and their unique descended continuous self-maps of `UnitAddTorus (Fin 2)`.
- `Dynamics.IsZ2Periodic`, `Dynamics.descendTorus2D`, `Dynamics.liftTorusObs`: $\mathbb{Z}^2$-periodic planar observables and their continuous torus quotient descent and pullback.
- `Dynamics.torusLiftDisplacement`, `Dynamics.avgDisplacement2D`: the displacement function $\varphi_F(x) = F(x) - x$ and $n$-step average displacement $\Phi_F^{(n)}(x)$, together with their Birkhoff sum and Birkhoff average representations.
- `Dynamics.IsInvariantExpectation2D`, `Dynamics.periodicOrbitExpectation2D`, `Dynamics.torusMeasureExpectation2D`, `Dynamics.empiricalDiracProb`: $F$-invariant expectation functionals, $q$-step empirical orbit expectations, probability-measure expectations, and empirical Dirac probability measures on `UnitAddTorus (Fin 2)`.
- `Dynamics.IsTorusLift2D.isInvariantExpectation2D_torusMeasureExpectation2D_iff`, `Dynamics.exists_probabilityMeasure_of_isInvariantExpectation2D`, `Dynamics.IsTorusLift2D.exists_measurePreserving_of_isInvariantExpectation2D`: Riesz–Markov–Kakutani representation and measure-preservation equivalence on `UnitAddTorus (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Telescoping Birkhoff-sum identity for lifted iterates F^[n](x) - x, invariance of average displacement expectations, Riesz–Markov representation of invariant expectations by f-invariant Borel probability measures on T^2, and Krylov–Bogoliubov limit construction. (5 declarations; Misiurewicz & Ziemian 1989)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Misiurewicz & Ziemian 1989](https://doi.org/10.1112/jlms/s2-40.3.490), *Rotation sets for maps of tori*


### Covering Endomorphisms and Non-Uniform Hyperbolicity on the Two-Torus

`PaperLib.Dynamics.Torus.NonUniformHyperbolicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/NonUniformHyperbolicity.lean) · 17 public theorems · 8 definitions · 752 lines

Flags: 2 formalization caveats

This module develops the fiber-averaged backward logarithmic expansion framework for conservative covering endomorphisms of the two-dimensional unit additive torus $\mathbb{T}^2 = (\mathbb{R}/\mathbb{Z})^2$, establishes conservative covering and non-uniform hyperbolicity criteria for integer matrix endomorphisms under standard Lean axioms, and verifies that the identity diffeomorphism fails both positive toral fiber expansion and non-uniform hyperbolicity.

**Main definitions**

- `PaperLib.UnitAddTorus.IsConservativeCoveringEndo`: `C^r` local diffeomorphisms of `UnitAddTorus (Fin 2)` preserving normalized Haar `volume` and admitting a continuous lift `F : (Fin 2 → ℝ) → (Fin 2 → ℝ)` equivariant under an integer matrix `E : Matrix (Fin 2) (Fin 2) ℤ`.
- `PaperLib.Dynamics.tangentInvMap`: pointwise inverse of `mfderiv I I g y` at regular points.
- `PaperLib.Dynamics.torusDerivLin`: coordinate differential of `g : UnitAddTorus (Fin 2) → UnitAddTorus (Fin 2)` as a continuous linear map `(Fin 2 → ℝ) →L[ℝ] (Fin 2 → ℝ)`.
- `PaperLib.Dynamics.torusFiberExpansionStep`, `PaperLib.Dynamics.torusFiberExpansionRate`, `PaperLib.Dynamics.HasPositiveToralExpansion`, `PaperLib.Dynamics.torusDetExpansionRate`, and `PaperLib.Dynamics.HasWeakPositiveToralExpansion`: the `n`-step fiber-averaged logarithmic backward expansion `∑_{y ∈ f⁻ⁿ(x)} |det D_y fⁿ|⁻¹ log ‖(D_y fⁿ)⁻¹ v‖` and asymptotic rates `C_X(f)` and `C_det(f)` with respect to the Riemannian tangent norm on `UnitAddTorus (Fin 2)`.

**Main results**

- `PaperLib.UnitAddTorus.isConservativeCoveringEndo_matrixEndomorphism`: every integer matrix `A : Matrix (Fin 2) (Fin 2) ℤ` with `A.det ≠ 0` induces a conservative `C^r` covering endomorphism of `UnitAddTorus (Fin 2)` in homotopy class `A`.
- `PaperLib.Dynamics.isManifoldNonUniformlyHyperbolic_matrixEndomorphism`: if `A.det ≠ 0` and `(1 + A.det) ^ 2 < A.trace ^ 2`, then `_root_.UnitAddTorus.matrixEndomorphism A` is non-uniformly hyperbolic with respect to normalized Haar `volume`.
- `PaperLib.Dynamics.not_hasPositiveToralExpansion_id_unitAddTorus` and `PaperLib.Dynamics.not_isManifoldNonUniformlyHyperbolic_id_unitAddTorus`: the identity map `id : UnitAddTorus (Fin 2) → UnitAddTorus (Fin 2)` fails `HasPositiveToralExpansion` and `IsManifoldNonUniformlyHyperbolic`.

**Literature-linked results**

- *theorem, close match* — Conservative covering and non-uniform hyperbolicity criteria for nonsingular integer matrix endomorphisms of T^2, contrasted with the identity map. (4 declarations; Barreira & Pesin 2007)

**Sources**: [Barreira & Pesin 2007](https://doi.org/10.1017/cbo9781107326026), *Nonuniform Hyperbolicity*; [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*


### Periodic Lattice Flows on the Phase Torus

`PaperLib.Dynamics.Torus.PeriodicFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/PeriodicFlow.lean) · 53 public theorems · 12 definitions · 920 lines

This module develops the period-$p$ lattice torus $\mathbb{T}_p^n = \mathbb{R}^n / (p\mathbb{Z})^n$ (`Dynamics.PhaseTorus`), its quotient metric and local isometry theory, its topological additive group equivalences with $( \mathbb{R} / p\mathbb{Z} )^n$ and the flat unit torus `Dynamics.FlatTorus`, and the descent of globally Lipschitz autonomous and nonautonomous $(p\mathbb{Z})^n$-periodic vector fields on $\mathbb{R}^n$ to continuous flows and evolution families on $\mathbb{T}_p^n$.

**Main declarations**

- `Dynamics.periodLatticeVec`, `Dynamics.periodLatticeSubgroup`, `Dynamics.norm_periodLatticeVec_ge_abs_of_ne_zero`, `Dynamics.norm_ge_abs_of_mem_periodLatticeSubgroup`, `Dynamics.instIsClosedPeriodLatticeSubgroup`: the period-$p$ lattice $(p\mathbb{Z})^n \le \mathbb{R}^n$, minimum nonzero Euclidean norm $|p|$, and closedness in $\mathbb{R}^n$.
- `Dynamics.PhaseTorus`, `Dynamics.instNormedAddCommGroupPhaseTorus`, `Dynamics.phaseTorusQuotient`, `Dynamics.toProductAddCircleHom`, `Dynamics.phaseTorusAddEquivProduct`, `Dynamics.phaseTorusContinuousAddEquivProduct`, `Dynamics.instCompactSpacePhaseTorus`, `Dynamics.phaseTorusContinuousAddEquivFlatTorus`, `Dynamics.nontrivial_phaseTorus_of_pos`: the normed additive group quotient $\mathbb{T}_p^n$, canonical open $1$-Lipschitz projection, topological additive group equivalences with $(\mathrm{Fin}\,n \to \mathrm{AddCircle}\,p)$ and `Dynamics.FlatTorus n`, compactness for $p > 0$, and nontriviality for $p \ne 0$ and $n > 0$.
- `Dynamics.dist_phaseTorusQuotient_eq_iInf`, `Dynamics.exists_dist_phaseTorusQuotient_eq`, `Dynamics.dist_phaseTorusQuotient_eq_of_dist_le_half`: exact lattice-minimization distance formula on $\mathbb{T}_p^n$, attainment for $p \ne 0$, and local isometry on balls of diameter at most $|p|/2$.
- `Dynamics.IsLatticePeriodic`, `Dynamics.isLatticePeriodic_iff_add_single`, `Dynamics.flowOfLipschitz_add_periodLatticeVec`, `Dynamics.phaseTorusFlow`, `Dynamics.phaseTorusFlow_congr`, `Dynamics.phaseTorusFlow_isStationaryPt_iff`, `Dynamics.phaseTorusFlow_stationarySet_eq`, `Dynamics.phaseTorusFlow_stationarySet_eq_empty_iff`: lattice-periodic maps, coordinate-generator periodicity criterion, equivariance of autonomous Lipschitz flows, descended continuous `Flow ℝ (PhaseTorus p n)`, and stationary-set characterizations.
- `Dynamics.timeDependentFlow_add_periodLatticeVec`, `Dynamics.phaseTorusTimeDependentFlow`, `Dynamics.phaseTorusTimeDependentFlow_self`, `Dynamics.phaseTorusTimeDependentFlow_trans`, `Dynamics.continuous_phaseTorusTimeDependentFlow`, `Dynamics.phaseTorusTimeDependentFlow_const`: lattice equivariance and quotient descent of globally Lipschitz time-dependent evolution families, joint continuity, and specialization to autonomous fields.
- `Dynamics.constDrift2`, `Dynamics.stationarySet_phaseTorusFlow_constDrift2_eq_empty`, `Dynamics.stationarySet_phaseTorusFlow_zero_eq_univ`: `[Nontrivial]` witnesses on `Dynamics.PhaseTorus (2 * Real.pi) 2`.

**Literature-linked results**

- *theorem, close match* — Topological group isomorphism between the rectangular quotient phase torus and prod_i AddCircle(L_i), local isometric quotient metric, equivariant descent of autonomous and time-dependent Lipschitz ODE flows, and characterization of stationary sets. (7 declarations; Perko 2001)

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*


### Self-Consistent Transfer Operators, Mean-Field Observables, and Strong-to-Weak Calculus

`PaperLib.Dynamics.Torus.SelfConsistentTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/SelfConsistentTransfer.lean) · 53 public theorems · 17 definitions · 1,214 lines

This module develops general dynamical and functional-analytic infrastructure for globally coupled circle maps, their mean-field self-consistent transfer operators on `UnitAddCircle`, strong-to-weak Fréchet and Gâteaux differentiability on nested normed spaces, symmetric mean-field observables on `UnitAddTorus (Fin N)`, and local basins of attraction on `UnitAddCircle.CircleCk 1`.

**Main definitions and results**

- `Dynamics.IsWeaklyBounded`, `Dynamics.HasStrongToWeakFDerivAt`, `Dynamics.HasWeakGateauxDerivAt`, `Dynamics.HasDistributionalGateauxDerivAt`: strong-to-weak Fréchet, weak Gâteaux, and distributional Gâteaux differentiability on nested normed spaces and smooth circle spaces, together with the implications `HasStrongToWeakFDerivAt.hasWeakGateauxDerivAt` and `HasWeakGateauxDerivAt.hasDistributionalGateauxDerivAt`.
- `Dynamics.globallyCoupledMap`, `Dynamics.meanFieldMap`, `Dynamics.meanFieldMapDensity`, `Dynamics.selfConsistentTransferOp`, `Dynamics.meanFieldOrbit`, `Dynamics.meanFieldComp`: globally coupled torus dynamics, mean-field circle maps, self-consistent transfer operators, iterated self-consistent orbits (`meanFieldOrbit_eq_map_meanFieldComp`), and persistence of uniform expansion under small coupling (`circleMapDeriv_meanFieldMap`, `uniformExpansion_meanFieldMap`, `uniformExpansion_meanFieldMap_of_prodCkNorm`).
- `Dynamics.IsMeanFieldObservableSymm`, `Dynamics.HasMeanFieldScaling`, `Dynamics.effectiveOneCoordObservable`, `Dynamics.effectiveOneCoordObservable₀`, `Dynamics.HasLimitingOneCoordFluctuation`, `Dynamics.empiricalObservable`: symmetric mean-field observables on `UnitAddTorus (Fin N)`, coordinate independence under permutation symmetry (`effectiveOneCoordObservable_eq_of_symm`), and full verification for empirical average observables (`isMeanFieldObservableSymm_empiricalObservable`, `hasMeanFieldScaling_empiricalObservable`, `effectiveOneCoordObservable_empiricalObservable_sub_mean`, `hasLimitingOneCoordFluctuation_empiricalObservable`).
- `Dynamics.HasLocalBasinOfAttraction`: exponential local basins of attraction on `UnitAddCircle.CircleCk 1`, convergence of iterates (`HasLocalBasinOfAttraction.tendsto_iterate`), fixed-point characterization (`HasLocalBasinOfAttraction.fixedPoint`), and explicit contracting affine and constant operator witnesses.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Uniform expansion preservation under small C^k mean-field coupling, pushforward representation of nonlinear mean-field orbits, 1/N mean-field Hessian scaling of empirical observables, and local basin contraction. (6 declarations; Sélley & Tanzi 2021)
- *theorem, close match* — Invariant measure stability, convergence to equilibrium in local basins of attraction, and distributional linear-response differentiability for self-consistent transfer operators. (3 declarations; Galatolo 2022)

**Sources**: [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Sélley & Tanzi 2021](https://doi.org/10.1007/s00220-021-03983-6), *Linear Response for a Family of Self-consistent Transfer Operators*; [Galatolo 2022](https://doi.org/10.1007/s00220-022-04444-4), *Self-Consistent Transfer Operators: Invariant Measures, Convergence to Equilibrium, Linear Response and Control of the Statistical Properties*


### Diophantine Torus Skew-Shifts and Binomial Polynomial Orbits

`PaperLib.Dynamics.Torus.SkewShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/SkewShift.lean) · 60 public theorems · 8 definitions · 796 lines

Quantitative Diophantine conditions $DC(\gamma, \tau)$ (`Real.IsDiophantineWith`), convergent localization, reciprocal fractional-part sums, and the torus skew-shift `UnitAddTorus.skewShift` with its $\mathbb{Z}$-action, Haar invariance, and binomial polynomial orbits.

**Main declarations**

- `Real.IsDiophantineWith`, `Real.IsDiophantineWith.irrational`, `Real.IsDiophantineWith.gamma_le_half`, `Real.IsDiophantineWith.mul_ratCast`, `Real.IsDiophantineWith.div_natCast`, `Real.IsDiophantineWith.div_factorial`, `Real.IsDiophantineWith.exists_convergent_den_mem_Ioc`, `Real.IsDiophantineWith.sum_Icc_min_inv_distInt_le`, `Real.isDiophantineWith_sqrt_two`, `Real.isDiophantineWith_sqrt_two_sub_one`.
- `UnitAddTorus.skewShift`, `UnitAddTorus.skewShiftInv`, `UnitAddTorus.skewShiftHomeomorph`, `UnitAddTorus.skewShiftZPow`, `UnitAddTorus.measurePreserving_skewShift`, `UnitAddTorus.measurePreserving_skewShiftZPow`.
- `UnitAddTorus.binomPoly`, `UnitAddTorus.intBinom`, `UnitAddTorus.skewShiftPolyVec`, `UnitAddTorus.skewShiftZPow_torusMk`, `UnitAddTorus.natDegree_skewShiftPolyVec`, `UnitAddTorus.degree_skewShiftPolyVec`, `UnitAddTorus.leadingCoeff_skewShiftPolyVec`, `UnitAddTorus.eval_skewShiftPolyVec_intCast`, `UnitAddTorus.abs_intBinom_le_add_pow`.

**Literature-linked results**

- *theorem, close match* — Haar measure preservation of the d-dimensional skew shift and its Z-iterates, signed integer binomial Pascal identities, and closed-form polynomial formula for n-th skew-shift iterates. (7 declarations; Furstenberg 1981)

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*


### Khinchin's Superdensity Theorem on the Circle and the Unit Torus

`PaperLib.Dynamics.Torus.Superdensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Torus/Superdensity.lean) · 23 public theorems · 5 definitions · 735 lines

This module develops time-quantitative superdensity for one-dimensional circle rotations and unit-speed linear geodesics on the two-dimensional unit flat torus $[0, 1]^2 / \mathbb{Z}^2$, culminating in Khinchin's superdensity characterization theorem:

- One-dimensional superdense rotations `Dynamics.IsSuperdenseRotation` on $\mathbb{R} / \mathbb{Z}$ measured via `Real.distInt`, asserting a uniform linear time horizon $C_0 n$ for $1 / n$-density of $\{m \alpha \bmod 1 : 1 \le m \le C_0 n\}$ at every scale $n \ge 1$.
- Unit-speed linear geodesics `Dynamics.unitTorusGeodesic` of slope $\alpha \in \mathbb{R}$ from arbitrary base points $p_0 \in \mathbb{R}^2$, Euclidean $L^2$ toroidal distance `Dynamics.unitTorusDist`, superdense curves `Dynamics.IsSuperdenseUnitTorusCurve`, and superdense geodesics `Dynamics.IsSuperdenseUnitTorusGeodesic`.
- **Khinchin's Superdensity Theorem**: for every base point $p_0 \in \mathbb{R}^2$ and every slope $\alpha \in \mathbb{R}$, superdensity of the unit-torus geodesic from $p_0$ of slope $\alpha$, superdensity of the 1D rotation by $\alpha$, and bad approximability (`TauCeti.BadlyApproximable α`) are pairwise equivalent (`Dynamics.khinchin_superdensity_tfae`, `Dynamics.isSuperdenseRotation_iff_badlyApproximable`, `Dynamics.isSuperdenseUnitTorusGeodesic_iff_badlyApproximable`, `Dynamics.isSuperdenseUnitTorusGeodesic_iff_isSuperdenseRotation`).
- Non-vacuity and non-tautology witnesses at $\alpha = \sqrt{2}$, arbitrary rationals $r \in \mathbb{Q}$, and $\alpha = 0$, together with negation and reciprocal symmetries.

**Main declarations**

- `Dynamics.IsSuperdenseRotation`: 1D rotation superdensity predicate on $\mathbb{R}$.
- `Dynamics.unitTorusGeodesic`, `Dynamics.unitTorusDist`, `Dynamics.IsSuperdenseUnitTorusCurve`, `Dynamics.IsSuperdenseUnitTorusGeodesic`: 2D unit-torus geodesics, Euclidean $L^2$ toroidal distance, and geodesic superdensity.
- `Dynamics.isSuperdenseRotation_of_badlyApproximable`, `Dynamics.IsSuperdenseRotation.isSuperdenseUnitTorusGeodesic`, `Dynamics.IsSuperdenseUnitTorusGeodesic.badlyApproximable`, `Dynamics.IsSuperdenseRotation.badlyApproximable`: core implications of Khinchin's theorem.
- `Dynamics.isSuperdenseRotation_iff_badlyApproximable`, `Dynamics.isSuperdenseUnitTorusGeodesic_iff_badlyApproximable`, `Dynamics.isSuperdenseUnitTorusGeodesic_iff_isSuperdenseRotation`, `Dynamics.khinchin_superdensity_tfae`: equivalence and `List.TFAE` formulations.
- `Dynamics.isSuperdenseRotation_sqrt_two`, `Dynamics.not_isSuperdenseRotation_ratCast`, `Dynamics.not_isSuperdenseRotation_zero`, `Dynamics.isSuperdenseUnitTorusGeodesic_sqrt_two`, `Dynamics.not_isSuperdenseUnitTorusGeodesic_ratCast`, `Dynamics.not_isSuperdenseUnitTorusGeodesic_zero`: non-vacuity and negative witnesses.
- `Dynamics.isSuperdenseUnitTorusGeodesic_neg_iff`, `Dynamics.isSuperdenseUnitTorusGeodesic_inv_iff`: reflection and slope-inversion symmetries.

**Literature-linked results**

- *theorem, close match* — Khintchine equivalence between O(1/N) superdensity of the rotation {n alpha mod 1}, O(1/T) superdensity of the slope-alpha geodesic on T^2, and bad approximability of alpha (witnessed by sqrt 2 and refuted for rationals). (6 declarations; Khintchine 1926)

**Sources**: [Kuipers & Niederreiter 1974](https://openalex.org/W1607458528), *Uniform Distribution of Sequences*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Khintchine 1926](https://doi.org/10.1007/bf03014726), *Über eine Klasse linearer diophantischer Approximationen*


