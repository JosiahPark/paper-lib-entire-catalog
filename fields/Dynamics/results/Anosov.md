# Anosov

Area `PaperLib.Dynamics.Anosov` of DeepMind's PaperLib: 5 modules, 241 public theorems, 53 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BowenShadowingExpansive/LinearShadowingExpansive` | 92 | Hyperbolic Linear Splitting Operators, Bowen Shadowing, Expansiveness, and Toral Automorphisms |
| `BowenSpecificationPeriodic/HyperbolicToralEntropy` | 14 | Hyperbolic Toral Automorphisms, Periodic Counts, and Pesin's Entropy Formula |
| `BowenSpecificationPeriodic/PeriodicSpecification` | 18 | Bowen Closing, Periodic Specification, and Periodic-Orbit Entropy Growth |
| `Core/HyperbolicSplittingShadowing` | 74 | Hyperbolic Linear Automorphisms, Mather Norms, Conjugacy, and Shadowing |
| `LivsicCohomologySpecif/LivsicBowenSpecif` | 43 | Livšic Hölder Coboundary Cohomology, Abelian Matrix Rigidity, and Bowen Specification |

### Hyperbolic Linear Splitting Operators, Bowen Shadowing, Expansiveness, and Toral Automorphisms

`PaperLib.Dynamics.Anosov.BowenShadowingExpansive.LinearShadowingExpansive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Anosov/BowenShadowingExpansive/LinearShadowingExpansive.lean) · 92 public theorems · 23 definitions · 1,406 lines

This module develops a self-contained Banach-space theory of hyperbolic linear splitting operators (`PaperLib.Dynamics.Anosov.LinearShadowingExpansive.HyperbolicSplittingOp`), bi-infinite pseudo-orbit shadowing and periodic closing, uniform two-sided expansiveness with finite-window separation bounds, global Hartman-Grobman linearization and Moser structural stability, and explicit hyperbolic toral automorphisms in $\mathrm{SL}(2, \mathbb{Z})$ including Arnold's cat map.

**Main declarations**

- `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.HyperbolicSplittingOp`: hyperbolic continuous linear automorphism with invariant complementary stable/unstable splitting and strict one-step contraction/expansion rate `rate ∈ (0, 1)`, together with `stableSubspace`, `unstableSubspace`, `projBound`, `shadowingConst`, time-reversal `symm`, direct product `prod`, and linear-isometry conjugation `conj`.
- `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.IsDeltaPseudoOrbit`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.IsTrueOrbit`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.bowenShadowing_uniqueOrbit_of_pseudoOrbit`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.bowenShadowing_linear_uniqueOrbit`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.bowenShadowing_eps_delta`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.bowenShadowing_periodic_of_periodic`: Bowen's bi-infinite shadowing theorem for Lipschitz perturbations and linear automorphisms, epsilon-delta formulation, and periodic closing.
- Uniform two-sided expansiveness: `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.IsTwoSidedExpansiveConst`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.hyperbolicOp_expansive_constant`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.hyperbolicOp_finiteWindow_norm_sub_le`, and `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.perturbedHyperbolicOp_isTwoSidedExpansiveConst` establish uniform two-sided expansiveness with arbitrary positive constant, finite-window exponential separation, and expansiveness under small Lipschitz perturbations.
- Global Hartman-Grobman linearization and Moser structural stability: `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.hartmanGrobman_lipschitzPerturbation_conj` and `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.moser_structuralStability_lipschitzPerturbations` establish topological conjugacy with sharp bounded displacement `A.shadowingConst * ‖g‖`, uniqueness, and structural stability between two Lipschitz perturbations.
- `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.hyperbolicToralMatrix`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.hyperbolicToralSplittingOp`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.hyperbolicToralHomeomorph`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.arnoldCatSplittingOp`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.hyperbolicDiagOp`, `PaperLib.Dynamics.Anosov.LinearShadowingExpansive.not_exists_hyperbolicSplittingOp_refl`: explicit $\mathrm{SL}(2, \mathbb{Z})$ hyperbolic toral automorphisms, descent to `Fin 2 → AddCircle 1`, Arnold's cat map, diagonal hyperbolic operators, and sharpness obstructions.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*


### Hyperbolic Toral Automorphisms, Periodic Counts, and Pesin's Entropy Formula

`PaperLib.Dynamics.Anosov.BowenSpecificationPeriodic.HyperbolicToralEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Anosov/BowenSpecificationPeriodic/HyperbolicToralEntropy.lean) · 14 public theorems · 1 definitions · 1,405 lines

This module develops continuous toral automorphisms `toralAut` on the unit torus `Fin d → AddCircle (1 : ℝ)`, proves the exact periodic-point count `|Fix(f_A^n)| = |det(A^n - I)|`, establishes two-sided expansivity, two-sided shadowing, topological mixing, and periodic specification whenever `A` admits a hyperbolic linear splitting, and deduces the arbitrary-dimensional Pesin–Bowen entropy formula `h_top(f_A) = ∑_{|μ| > 1} log |μ|`, all proved under standard Lean axioms inside `PaperLib.Dynamics.Anosov.HyperbolicToralEntropy`.

**Main definitions**

- `toralAut`: continuous toral automorphism on `Fin d → AddCircle (1 : ℝ)` induced by an integer matrix `A` with `|A.det| = 1`.

**Main results**

- `toralAut_apply`, `toralAut_add`, `toralAut_zero`, `toralAut_sub`, `toralAut_semiconj`, `toralAut_iterate_apply`, and `toralAut_eq_hyperbolicToralHomeomorph`: algebraic properties, linear semiconjugacy, iterates, and identification in dimension two.
- `hyperbolicToralAut_periodicCard_absDetMinusI` and `hyperbolicToralAut_det_one_sub_pow_ne_zero`: exact periodic fixed-point count `(A ^ n - 1).det.natAbs` and nonvanishing of `det (A ^ n - 1)`.
- `hyperbolicToralAut_isTwoSidedExpansive`, `hyperbolicToralAut_hasTwoSidedShadowing`, `hyperbolicToralAut_isTopologicallyMixing`, and `hyperbolicToralAut_hasPeriodicSpecification`: dynamical properties of hyperbolic toral automorphisms.
- `hyperbolicToralAut_coverEntropy_eq_sum_log_unstableEigenvalues`: arbitrary-dimensional Pesin–Bowen entropy formula for hyperbolic toral automorphisms.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0282372-0), *Periodic points and measures for Axiom A diffeomorphisms*; [Pesin 1977](https://doi.org/10.1070/rm1977v032n04abeh001639), *Characteristic Lyapunov exponents and smooth ergodic theory*


### Bowen Closing, Periodic Specification, and Periodic-Orbit Entropy Growth

`PaperLib.Dynamics.Anosov.BowenSpecificationPeriodic.PeriodicSpecification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Anosov/BowenSpecificationPeriodic/PeriodicSpecification.lean) · 18 public theorems · 2 definitions · 1,172 lines

This module develops Bowen's periodic closing lemma, the specification and periodic specification properties from topological mixing and two-sided shadowing, and equality of topological entropy with lower and upper exponential periodic-orbit growth rates for expansive homeomorphisms with periodic specification, all proved under standard Lean axioms inside `PaperLib.Dynamics.Anosov.PeriodicSpecification`.

**Main definitions**

- `HasPeriodicSpecification`: Bowen's periodic specification property on pseudometric spaces.

**Main results**

- `twoSidedShadows_unique_of_isTwoSidedExpansiveWith`: uniqueness of two-sided `ε`-shadowing under two-sided expansivity with constant `c ≥ 2 * ε`.
- `expansiveShadowing_implies_periodicClosing` and `periodicClosing_finiteReturn_of_expansiveShadowing`: Bowen's bi-infinite periodic closing lemma and the Katok–Hasselblatt finite-return closing lemma.
- `HasPeriodicSpecification.hasSpecification`, `HasPeriodicSpecification.isTopologicallyMixing`, and `dense_periodicPts_of_hasPeriodicSpecification`: consequences of periodic specification (specification, topological mixing, and dense periodic points).
- `isTopologicallyMixing_and_shadowing_implies_hasSpecification` and `hasPeriodicSpecification_of_isTopologicalAnosov_isTopologicallyMixing`: Bowen's specification and periodic specification theorems from topological mixing and shadowing.
- `coverEntropy_lt_top_of_isTwoSidedExpansive`, `expGrowthSup_encard_fixedPoints_le_coverEntropy_of_isTwoSidedExpansive`, `coverEntropy_le_expGrowthInf_encard_fixedPoints_of_hasPeriodicSpecification`, `bowenSpecification_periodicGrowth_eq_topEnt`, and `bowenPeriodicGrowth_eq_topEnt_of_isTopologicalAnosov_isTopologicallyMixing`: entropy finiteness and coincidence of lower and upper exponential periodic-point growth rates with topological entropy.
- `not_hasPeriodicSpecification_id`: negative sharpness showing the identity map on a nontrivial metric space fails periodic specification.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0282372-0), *Periodic points and measures for Axiom A diffeomorphisms*


### Hyperbolic Linear Automorphisms, Mather Norms, Conjugacy, and Shadowing

`PaperLib.Dynamics.Anosov.Core.HyperbolicSplittingShadowing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Anosov/Core/HyperbolicSplittingShadowing.lean) · 74 public theorems · 16 definitions · 1,383 lines

This module develops a unified Banach-space framework for discrete hyperbolic linear automorphisms (`HyperbolicLinearAutomorphism`), combining:

1. Stable/unstable invariant splitting, bounded-orbit characterizations, and uniqueness of the dichotomy projection;
2. Mather's adapted norm and strict one-step contraction along the splitting;
3. Invertibility of the bounded-sequence shift-difference operator `I - 𝒜` on `ℤ →ᵇ E` with the sharp Mather-norm inverse bound `(1 - μ)⁻¹`;
4. Global Hartman-Grobman linearization and Moser's `C^0` structural stability for small Lipschitz bounded perturbations;
5. Bowen-Anosov shadowing for pseudo-orbits and preservation of periodicity;
6. Uniform two-sided expansiveness and Anosov's Periodic Closing Lemma;
7. An explicit golden-ratio eigensplitting for Arnold's cat map and a non-hyperbolic witness for the identity map.

**Public declarations** (extracted from source; the module docstring lists none)

`HyperbolicLinearAutomorphism`, `ofDichotomy`, `stableSubspace`, `unstableSubspace`, `isCompl_stable_unstable`, `mapsTo_stable`, `mapsTo_symm_stable`, `mapsTo_unstable`, `mapsTo_symm_unstable`, `mem_stableSubspace_iff_isBounded_forwardOrbit`, `mem_unstableSubspace_iff_isBounded_backwardOrbit`, `stableProj_unique`, `greenBound`, `symm`, `prod`, `adaptedMatherNorm`, `adaptedMatherNorm_smul`, `adaptedMatherNorm_add_le`, `adaptedMatherNorm_nonneg`, `adaptedMatherNorm_eq_max_proj`, `adaptedMatherNorm_uniformity_eq`, `adaptedMatherNorm_strictContraction`, `shiftDiffCLE`, `norm_shiftDiffCLE_symm_apply_le`, `norm_shiftDiffCLE_symm_le`, `adaptedMatherNorm_greenInv_le`, `globalHartmanGrobman_lipschitzPerturbation`, `structuralStability_moser_conjugacy`, `IsPseudoOrbit`, `IsPeriodicSeq`, `anosovBowen_shadowing_unique`, `anosovBowen_shadowing_eps_delta`, `hyperbolic_expansiveness_periodicClosing`, `arnoldCatMatrix`, `arnoldCatCLE`, `arnoldCatStableProj`, `arnoldCat_hasDiscreteDichotomy`, `arnoldCatHyperbolic`, `arnoldCat_expansive_and_shadowing`, `not_exists_hyperbolicLinearAutomorphism_refl` …

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Mather 1968](https://doi.org/10.1016/s1385-7258(68)50059-3), *Characterization of Anosov diffeomorphisms*


### Livšic Hölder Coboundary Cohomology, Abelian Matrix Rigidity, and Bowen Specification

`PaperLib.Dynamics.Anosov.LivsicCohomologySpecif.LivsicBowenSpecif` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Anosov/LivsicCohomologySpecif/LivsicBowenSpecif.lean) · 43 public theorems · 11 definitions · 1,321 lines

This module develops three interconnected results in hyperbolic and topological dynamics:

1. **Livšic Hölder Coboundary Theorem** (`livsicTheorem_holderCoboundary_iff_periodic`): for an `α`-Hölder observable `φ : X → E` (`0 < α`) into a complete normed additive commutative group (in particular, a Banach space) on a compact metric space with quantitative Anosov closing and a dense forward orbit, `α`-Hölder coboundary solvability is equivalent to vanishing periodic Birkhoff sums, with transfer-function uniqueness up to a constant (`livsic_transfer_unique_up_to_const`) and two-cocycle cohomology.
2. **Abelian / Commuting Matrix Cocycle Rigidity** (`livsic_matrixCocycle_abelianRigidity`): real symmetric matrices satisfy `NormedSpace.exp S = 1 ↔ S = 0`, and an `α`-Hölder cocycle generated by commuting symmetric matrices `B : X → Matrix (Fin d) (Fin d) ℝ` is an `α`-Hölder `GL_d(ℝ)`-coboundary iff its periodic matrix cocycle products equal `1`.
3. **Bowen Periodic Specification and Periodic-Point Growth** (`bowenSpecification_periodicExpGrowth_ent`): `HasPeriodicSpecification` implies `Dynamics.HasSpecification`, bounds topological entropy above by `expGrowthInf` of periodic-point counts, equals the exact limit under two-sided expansivity on compact spaces, and yields a positive-entropy dichotomy (`Nontrivial X ↔ 0 < coverEntropy`).
4. **Examples**: concrete shift and discrete examples on `twoSidedShift Bool` (including an explicit dense forward orbit) and `id : Bool → Bool` illustrating the hypotheses and obstructions.

**Public declarations** (extracted from source; the module docstring lists none)

`IsHolderCoboundary`, `IsHolderCoboundary.isDiscreteCoboundary`, `IsHolderCoboundary.isContCoboundary`, `IsHolderCoboundary.birkhoffSum_eq_zero_of_isPeriodicPt`, `IsHolderCoboundary.zero`, `IsHolderCoboundary.add`, `IsHolderCoboundary.neg`, `IsHolderCohomologous`, `IsHolderCohomologous.refl`, `IsHolderCohomologous.symm`, `IsHolderCohomologous.trans`, `equivalence_isHolderCohomologous`, `holderCohomologousSetoid`, `livsicTheorem_holderCoboundary_iff_periodic`, `livsic_transfer_unique_up_to_const`, `livsicTheorem_holderCohomologous_iff_periodic`, `matrixCocycle_exp_of_commute`, `IsHolderMatrixCoboundary`, `isHolderMatrixCoboundary_iff_inv`, `holderWith_operator_of_elementwise`, `exp_eq_one_iff_eq_zero_of_isHermitian`, `livsic_matrixCocycle_abelianRigidity`, `HasPeriodicSpecification`, `HasPeriodicSpecification.hasSpecification`, `hasPeriodicSpecification_iff_of_uniformEquiv`, `hasPeriodicSpecification_iff_of_homeomorph_compactSpace`, `HasPeriodicSpecification.prod`, `bowenSpecification_periodicExpGrowth_ent`, `bowenSpecification_expansive_periodicExpGrowth_eq`, `bowenSpecification_positiveEntropy_dichotomy`, `hasPeriodicSpecification_twoSidedShift_symm`, `hasPeriodicSpecification_twoSidedShift_weighted`, `exists_nontrivial_hasPeriodicSpecification_hasAnosovClosing_posEntropy`, `not_hasPeriodicSpecification_id_bool`, `not_hasPeriodicSpecification_id`, `dense_orbit_twoSidedShift_bool`, `exists_holderCoboundary_and_not_twoSidedShift_bool`, `exists_holderMatrixCoboundary_and_not_twoSidedShift_bool`

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Livšic 1972](https://doi.org/10.1070/im1972v006n06abeh001919), *Cohomology of dynamical systems*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0282372-0), *Periodic points and measures for Axiom A diffeomorphisms*


