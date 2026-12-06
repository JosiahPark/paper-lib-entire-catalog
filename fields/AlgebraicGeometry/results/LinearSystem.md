# Linear System

Area `PaperLib.AlgebraicGeometry.LinearSystem` of DeepMind's PaperLib: 7 modules, 183 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 45 | Projective Linear Systems of Hypersurfaces |
| `BertiniTheorem` | 22 | Bertini's Theorem for Reducible Projective Linear Systems |
| `LangerBogomolov` | 22 | Strong Frobenius Semistability, Langer's Bogomolov Inequality, and Boundedness |
| `PencilLuroth` | 4 | Bertini Pencil Lüroth Infrastructure |
| `SegreDimension` | 36 | Krull Dimension of the Segre Subalgebra and Linear-System Dimension Drop |
| `SubfieldLuroth` | 15 | Multivariate Lüroth Theorem in Transcendence Degree One and Noether Specialization for Pencils |
| `TwistingMultigradedInterop/TwistingChartBridge` | 39 | Serre Twisting Sheaves, Homogeneous Chart Cocycles, and `MultigradedProj` Chart Bridges |

### Projective Linear Systems of Hypersurfaces

`PaperLib.AlgebraicGeometry.LinearSystem.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LinearSystem/Basic.lean) · 45 public theorems · 4 definitions · 955 lines

Foundational theory for projective linear systems of degree-`d` hypersurfaces in `ℙⁿ(K)`, represented canonically as vector subspaces `W : Submodule K (MvPolynomial.homogeneousSubmodule (Fin (n + 1)) K d)` and projective subspaces `L : Projectivization.Subspace K (MvPolynomial.homogeneousSubmodule (Fin (n + 1)) K d)`:

1. **Dimension formulas & Grassmann intersection**: exact binomial dimension `MvPolynomial.finrank_homogeneousSubmodule_fin_succ` (`(n + d).choose n`) together with submodule and projective Grassmann intersection principles (`Submodule.exists_mem_inter_ne_zero_of_add_finrank_gt`, `Submodule.exists_mem_inter_ne_zero_of_le_of_add_finrank_gt`, `Projectivization.Subspace.nonempty_inter_of_add_finrank_gt`).
2. **Homogeneity and irreducibility**: characterization of irreducibility of nonzero homogeneous polynomials via positive-degree homogeneous factorizations (`MvPolynomial.IsHomogeneous.irreducible_iff_not_exists_mul`), unconditional irreducibility in degree `1` (`MvPolynomial.irreducible_of_isHomogeneous_one`), and automatic reducibility of binary forms of degree `d ≥ 2` over algebraically closed fields (`MvPolynomial.not_irreducible_of_isAlgClosed_fin_two`).
3. **Fixed-hyperplane reducible linear systems**: the submodule `MvPolynomial.hyperplaneMultipleSubmodule K n d` of multiples `X 0 * g` of degree `d + 1`, with exact dimension `(n + d).choose n` and reducibility of every member when `1 ≤ d`.
4. **Fixed-component bounds & prime-avoidance over infinite fields**: the dimension bound `MvPolynomial.finrank_le_choose_of_common_dvd` for systems sharing a non-unit factor, subspace avoidance over large or infinite fields (`Submodule.exists_mem_notMem_biUnion_of_card_lt`, `Submodule.exists_mem_notMem_biUnion`, `Submodule.exists_mem_notMem_iUnion`), and existence of coprime members when no non-unit common divisor exists (`MvPolynomial.exists_relPrime_mem_of_not_common_dvd`, `MvPolynomial.exists_relPrime_mem_of_forall_dvd_isUnit`).
5. **Vanishing systems at extension points**: the linear system `MvPolynomial.vanishingSubmodule` of degree-`d` forms over `K` vanishing at a point `P ∈ ℙⁿ(E)`, its codimension bound, and irreducibility from avoidance of lower-degree hypersurfaces.
6. **Base cases and sharpness witnesses under standard Lean axioms**: irreducibility of `X 0 * X 2 - X 1 ^ 2` over `ℚ` and `ℂ`, `X 0 ^ 2 + X 1 ^ 2` over `ℚ` vs. `ℂ`, `hyperplaneMultipleSubmodule ℚ 2 1` of dimension `3`, and finite-field failure of subspace avoidance over `ZMod 2`.

**Main declarations**

- `MvPolynomial.finrank_homogeneousSubmodule_fin_succ`
- `Submodule.exists_mem_inter_ne_zero_of_le_of_add_finrank_gt`, `Submodule.exists_mem_inter_ne_zero_of_add_finrank_gt`, `Projectivization.Subspace.nonempty_inter_of_add_finrank_gt`, `Projectivization.Subspace.nonempty_inter_homogeneous_of_add_finrank_gt`
- `Submodule.exists_mem_notMem_biUnion_of_card_lt`, `Submodule.exists_mem_notMem_biUnion`, `Submodule.exists_mem_notMem_iUnion`
- `MvPolynomial.IsHomogeneous.irreducible_iff_not_exists_mul`, `MvPolynomial.irreducible_of_isHomogeneous_one`, `MvPolynomial.not_irreducible_of_isAlgClosed_fin_two`
- `MvPolynomial.hyperplaneMultipleSubmodule`, `MvPolynomial.hyperplaneMultipleSubmodule_def`, `MvPolynomial.mem_hyperplaneMultipleSubmodule_iff`, `MvPolynomial.mem_hyperplaneMultipleSubmodule_iff_X_dvd`, `MvPolynomial.finrank_hyperplaneMultipleSubmodule`, `MvPolynomial.not_irreducible_of_mem_hyperplaneMultipleSubmodule`, `MvPolynomial.hyperplaneMultipleSubspace`, `MvPolynomial.hyperplaneMultipleSubspace_def`, `MvPolynomial.submodule_hyperplaneMultipleSubspace`, `MvPolynomial.mk_mem_hyperplaneMultipleSubspace_iff`, `MvPolynomial.mem_hyperplaneMultipleSubspace_iff_rep`, `MvPolynomial.finrank_submodule_hyperplaneMultipleSubspace`, `MvPolynomial.not_irreducible_rep_of_mem_hyperplaneMultipleSubspace`
- `MvPolynomial.eq_bot_of_common_dvd_zero`, `MvPolynomial.finrank_le_choose_of_common_dvd`, `MvPolynomial.exists_relPrime_mem_of_not_common_dvd`, `MvPolynomial.exists_relPrime_mem_of_forall_dvd_isUnit`
- `MvPolynomial.vanishingSubmodule`, `MvPolynomial.vanishingSubmodule_def`, `MvPolynomial.mem_vanishingSubmodule_iff`, `MvPolynomial.finrank_homogeneousSubmodule_le_add_vanishingSubmodule`, `MvPolynomial.not_mem_projectiveZeroSet_of_le_of_not_mem_projectiveZeroSet`, `MvPolynomial.irreducible_of_mem_vanishingSubmodule_of_not_mem_projectiveZeroSet`, `MvPolynomial.vanishingSubspace`, `MvPolynomial.vanishingSubspace_def`, `MvPolynomial.submodule_vanishingSubspace`, `MvPolynomial.mk_mem_vanishingSubspace_iff`, `MvPolynomial.mem_vanishingSubspace_iff_rep`, `MvPolynomial.finrank_homogeneousSubmodule_le_add_vanishingSubspace`, `MvPolynomial.irreducible_rep_of_mem_vanishingSubspace_of_not_mem_projectiveZeroSet`
- `MvPolynomial.irreducible_conic_fin_three`, `MvPolynomial.irreducible_conic_fin_three_rat`, `MvPolynomial.irreducible_conic_fin_three_complex`, `MvPolynomial.irreducible_sum_sq_fin_two_rat`, `MvPolynomial.not_irreducible_sum_sq_fin_two_complex`, `MvPolynomial.hyperplaneMultipleSubmodule_finrank_and_reducible_rat`, `MvPolynomial.exists_irreducible_mem_hyperplaneMultipleSubmodule_zero_rat`, `Submodule.exists_notMem_biUnion_fails_zmod_two`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Jouanolou 1983](https://openalex.org/W2095337614), *Théorèmes de Bertini et applications*


### Bertini's Theorem for Reducible Projective Linear Systems

`PaperLib.AlgebraicGeometry.LinearSystem.BertiniTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LinearSystem/BertiniTheorem.lean) · 22 public theorems · 4 definitions · 1,236 lines

This file establishes the partial-derivative vanishing submodule `MvPolynomial.allPderivZeroSubmodule` (its Frobenius `p`-th power characterization and exact dimension formula over fields of prime characteristic) and combines it with `MvPolynomial.pencil_luroth_factorization` and prime-factor avoidance to prove Bertini's theorem for reducible projective linear systems over algebraically closed fields, together with concrete sharpness witnesses over `AlgebraicClosure ℚ` and `AlgebraicClosure (ZMod 2)`.

**Main declarations**

- `MvPolynomial.allPderivZeroSubmodule`, `MvPolynomial.allPderivZeroSubmodule_def`, `MvPolynomial.mem_allPderivZeroSubmodule_iff`: degree-`d` forms with all partial derivatives zero.
- `MvPolynomial.exists_pderiv_ne_zero_of_not_ringChar_dvd`, `MvPolynomial.allPderivZeroSubmodule_eq_bot_of_not_ringChar_dvd`: nonvanishing of some partial derivative when `¬ ringChar K ∣ d`.
- `MvPolynomial.exists_pow_eq_of_forall_pderiv_eq_zero`, `MvPolynomial.exists_pow_eq_of_mem_allPderivZeroSubmodule`, `MvPolynomial.finrank_allPderivZeroSubmodule_eq`, `MvPolynomial.finrank_allPderivZeroSubmodule_le`, `MvPolynomial.finrank_allPderivZeroSubmodule_le_ite`, `MvPolynomial.not_irreducible_of_mem_allPderivZeroSubmodule`: Frobenius `p`-th power characterization, exact dimension `(n + d / p).choose n`, and reducibility for `d ≥ 2`.
- `MvPolynomial.finrank_le_add_one_of_forall_reducible_of_not_common_dvd`, `MvPolynomial.finrank_le_max_of_forall_reducible_of_not_common_dvd`, `MvPolynomial.finrank_le_ite_of_forall_reducible_of_not_common_dvd`: Bertini's theorem for fixed-component-free reducible linear systems over algebraically closed fields.
- `MvPolynomial.finrank_le_choose_of_forall_reducible`, `MvPolynomial.exists_irreducible_mem_of_choose_lt_finrank`, `MvPolynomial.exists_irreducible_rep_mem_subspace_of_choose_lt_finrank`: unconditional `(n + d - 1).choose n` reducible-system bound and irreducible-member existence for `2 ≤ n` and `2 ≤ d`.
- `MvPolynomial.binaryFormSubmodule`, `MvPolynomial.binaryFormSubmodule_def`, `MvPolynomial.mem_binaryFormSubmodule_iff`, `MvPolynomial.binaryFormSubmodule_witness`, `MvPolynomial.allPderivZeroSubmodule_frob_witness`, `MvPolynomial.allPderivZeroSubmodule_frob_witness_two_four`, `MvPolynomial.allPderivZeroSubmodule_frob_witness_three_two`: tightness witnesses over `AlgebraicClosure ℚ` and `AlgebraicClosure (ZMod 2)`.

**Sources**: [Jouanolou 1983](https://openalex.org/W2095337614), *Théorèmes de Bertini et applications*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*


### Strong Frobenius Semistability, Langer's Bogomolov Inequality, and Boundedness

`PaperLib.AlgebraicGeometry.LinearSystem.LangerBogomolov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LinearSystem/LangerBogomolov.lean) · 22 public theorems · 6 definitions · 977 lines

This module develops strong Frobenius semistability for slope-lattice towers in positive characteristic, closure under duals, twists, equal-slope extensions, and Langer's asymptotic tensor-product stability, Langer's pigeonhole Harder–Narasimhan separation theorem, Langer's characteristic-`p` Bogomolov discriminant inequality, and hyperplane-restriction `h⁰` bounds and numerical finiteness of Chern-class pairs. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.LangerFrobeniusStability.IsStronglyFrobeniusSemistable`: strong Frobenius semistability (`∀ k, Order.IsLatticeSemistable (rk k) (deg k)`).
- `PaperLib.AlgebraicGeometry.LangerFrobeniusStability.dualLatticeRank` and `PaperLib.AlgebraicGeometry.LangerFrobeniusStability.dualLatticeDegree`: dual rank and dual degree on the order-dual lattice `Lᵒᵈ`.

**Main results**

- `PaperLib.AlgebraicGeometry.LangerFrobeniusStability.isStronglyFrobeniusSemistable_shift`, `isStronglyFrobeniusSemistable_of_rk_eq_one`, and `isStronglyFrobeniusSemistable_iff_asymptoticSlopes_eq`: shift-invariance, rank-1, and asymptotic-slope characterizations of strong Frobenius semistability.
- `PaperLib.AlgebraicGeometry.LangerFrobeniusStability.stronglyFrobSemistable_dualExtLowTensor`: closure under duals (order-dual lattice), line-bundle twists, equal-slope extensions, and Langer's asymptotic tensor-product stability.
- `PaperLib.AlgebraicGeometry.LangerFrobeniusStability.langer_hn_stabilization_cut`: Langer's pigeonhole Harder–Narasimhan separation step yielding permanently separated sub/quotient towers.
- `PaperLib.AlgebraicGeometry.LangerFrobeniusStability.langerBogomolov_charPDiscriminant_nonneg`: strongly `F`-semistable Bogomolov inequality `Δ ≥ 0` and general characteristic-`p` Langer– Bogomolov inequality `H² · Δ + r² (L_max - μ)(μ - L_min) ≥ 0`.
- `PaperLib.AlgebraicGeometry.LangerFrobeniusStability.linearSystem_h0_le_of_restriction_bound` and `PaperLib.AlgebraicGeometry.LangerFrobeniusStability.bogomolov_numerical_pairs_finite`: hyperplane-restriction `h⁰` upper bound and finiteness of admissible numerical pairs `(c₁ · H, c₂)`.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Raynaud 1978](https://openalex.org/W3202375342), *Contre-exemple au vanishing theorem en caractéristique p > 0*; [Langer 2004](https://doi.org/10.4007/annals.2004.159.251), *Semistable sheaves in positive characteristic*


### Bertini Pencil Lüroth Infrastructure

`PaperLib.AlgebraicGeometry.LinearSystem.PencilLuroth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LinearSystem/PencilLuroth.lean) · 4 public theorems · 2 definitions · 1,481 lines

Support module for `PaperLib.AlgebraicGeometry.LinearSystem.BertiniTheorem`, housing the binary homogeneous substitution `MvPolynomial.evalBinHomog` and the composite-pencil Lüroth factorization `MvPolynomial.pencil_luroth_factorization`.

**Main declarations**

- `MvPolynomial.evalBinHomog`, `MvPolynomial.evalBinHomog_def`, `MvPolynomial.evalBinHomog_apply`, `MvPolynomial.isHomogeneous_evalBinHomog`: binary homogeneous substitution `P(u, v)`.
- `MvPolynomial.pencil_luroth_factorization`: over an algebraically closed field, a coprime degree-`d ≥ 2` pencil whose members are all reducible factors as a binary pencil over a smaller-degree pencil `u, v` with only finitely many reducible members.

**Sources**: [Jouanolou 1983](https://openalex.org/W2095337614), *Théorèmes de Bertini et applications*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*


### Krull Dimension of the Segre Subalgebra and Linear-System Dimension Drop

`PaperLib.AlgebraicGeometry.LinearSystem.SegreDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LinearSystem/SegreDimension.lean) · 36 public theorems · 5 definitions · 976 lines

For a field `K` and finite nonempty index types `σ` and `τ`, this module determines the exact transcendence degree, Krull dimension, and augmentation-ideal height of `MvPolynomial.segreSubalgebra K σ τ`, establishes the linear-intersection theorem on the Segre cone and the Krull-dimension upper bound for quotients mapping into `segreSubalgebra K σ τ`, and proves a simultaneous hyperplane-avoidance dimension-drop lemma for finite families of proper homogeneous ideals. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `MvPolynomial.segreRatioExp`: exponent homomorphism mapping balanced multi-indices `degLeft d = degRight d` onto coordinates indexed by `Option ({i : σ // i ≠ i₀} ⊕ {j : τ // j ≠ j₀})`.
- `MvPolynomial.segreRatioMap`: `R`-algebra ratio homomorphism from `MvPolynomial (σ ⊕ τ) R` to `MvPolynomial (Option ({i : σ // i ≠ i₀} ⊕ {j : τ // j ≠ j₀})) R`.
- `MvPolynomial.segreRatioAlgHom`: restriction of `MvPolynomial.segreRatioMap` to `MvPolynomial.segreSubalgebra R σ τ`.
- `MvPolynomial.segreFractionRingEquiv`: canonical `K`-algebra isomorphism between `FractionRing (segreSubalgebra K σ τ)` and the rational function field in `Option ({i : σ // i ≠ i₀} ⊕ {j : τ // j ≠ j₀})`.

**Main results**

- `MvPolynomial.segreRatioExp_injOn`, `MvPolynomial.segreRatioExp_bijOn`, `MvPolynomial.coeff_segreRatioMap_of_mem`, `MvPolynomial.injOn_segreRatioMap_segreSubalgebra`, `MvPolynomial.segreRatioAlgHom_injective`: balanced-exponent monomial bijection and injectivity of `segreRatioAlgHom` on `segreSubalgebra R σ τ`.
- `MvPolynomial.trdeg_fractionRing_segreSubalgebra`, `MvPolynomial.ringKrullDim_segreSubalgebra`, `MvPolynomial.height_maxIdeal_segreSubalgebra`: transcendence degree, Krull dimension, and `maxIdeal` height equal to `Nat.card σ + Nat.card τ - 1`.
- `MvPolynomial.exists_segre_eval_eq_zero_of_isHomogeneous_of_lt`, `MvPolynomial.exists_segre_eval_eq_zero_of_lt`: fewer than `Nat.card σ + Nat.card τ - 1` positive-degree (in particular linear) forms vanish at a nonzero rank-one matrix.
- `MvPolynomial.ringKrullDim_le_of_injective_of_finiteType`, `MvPolynomial.ringKrullDim_quotient_ker_le_of_segreSubalgebra`: Krull-dimension upper bound `Nat.card σ + Nat.card τ - 1` for quotients mapping into `segreSubalgebra K σ τ`.
- `MvPolynomial.exists_linearForm_ringKrullDim_quotient_sup_le`, `MvPolynomial.exists_linearForms_zeroLocus_subset_zero`, `MvPolynomial.exists_submodule_disjoint_zeroLocus_natCard`, `MvPolynomial.exists_submodule_disjoint_zeroLocus`: simultaneous hyperplane-avoidance dimension drop and complementary subspace avoidance for finite families of proper homogeneous ideals.
- `MvPolynomial.ringKrullDim_segreSubalgebra_rat_fin_two`, `MvPolynomial.height_maxIdeal_segreSubalgebra_rat_fin_two`, `MvPolynomial.exists_three_linearForms_segre_only_trivial_algClosure_rat`: base cases over `ℚ` and sharpness witness over `AlgebraicClosure ℚ`.

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Multivariate Lüroth Theorem in Transcendence Degree One and Noether Specialization for Pencils

`PaperLib.AlgebraicGeometry.LinearSystem.SubfieldLuroth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LinearSystem/SubfieldLuroth.lean) · 15 public theorems · 5 definitions · 1,359 lines

This module establishes two general theorems under standard Lean axioms:

1. **Multivariate Lüroth Theorem in Transcendence Degree 1**: Given an infinite field `F`, an index type `σ`, and an intermediate field `E` of `L = FractionRing (MvPolynomial σ F)` of transcendence degree `1` over `F` (equivalently, algebraic over `F⟮z⟯` for some transcendental `z : L`), `E` is simple (`∃ w : L, E = F⟮w⟯`, `IntermediateField.exists_adjoin_eq_of_trdeg_one`) and purely transcendental over `F` (`IntermediateField.isPurelyTranscendental_of_algebraic_over_adjoin_transcendental`, `IntermediateField.isPurelyTranscendental_of_trdeg_one`).
2. **Noether's Specialization Irreducibility Theorem for Pencils**: Over any field `F` and degree `d ≥ 2`, if homogeneous degree-`d` forms `f, g : MvPolynomial (Fin (n + 1)) F` have infinitely many fibers `f + C c * g` reducible (in particular if `F` is infinite and `∀ c : F, ¬ Irreducible (f + C c * g)`), then the generic member `f.map (algebraMap F (RatFunc F)) + C RatFunc.X * g.map (algebraMap F (RatFunc F))` is not absolutely irreducible (`MvPolynomial.not_isAbsolutelyIrreducible_pencil_of_forall_reducible`, `MvPolynomial.not_isAbsolutelyIrreducible_pencil_of_infinite`), and factors into homogeneous forms of degrees `i` and `d - i` (`1 ≤ i < d`) over `AlgebraicClosure (RatFunc F)` (`MvPolynomial.exists_isHomogeneous_mul_eq_pencil`).
3. **Concrete positive and negative witnesses under standard Lean axioms**: Bivariate transcendence-degree-`1` simple generation over `AlgebraicClosure ℚ`, failure of simple generation in transcendence degree `2`, finite-field point-vanishing obstruction over `ZMod 2`, reducible quadratic pencils over `AlgebraicClosure ℚ`, and sharpness witnesses for infinitude of the reducible fiber and `2 ≤ d`.

**Main declarations**

- `IntermediateField.exists_adjoin_eq_of_forall_isAlgebraic`, `IntermediateField.isPurelyTranscendental_of_forall_isAlgebraic`, `IntermediateField.isPurelyTranscendental_of_algebraic_over_adjoin_transcendental`, `IntermediateField.exists_adjoin_eq_of_trdeg_one`, `IntermediateField.isPurelyTranscendental_of_trdeg_one`: multivariate Lüroth theorems for transcendence-degree-`1` intermediate fields of `FractionRing (MvPolynomial σ F)`.
- `MvPolynomial.exists_isHomogeneous_mul_eq_pencil`, `MvPolynomial.not_isAbsolutelyIrreducible_pencil_of_infinite`, `MvPolynomial.not_isAbsolutelyIrreducible_pencil_of_forall_reducible`, `MvPolynomial.exists_isHomogeneous_mul_eq_pencil_of_forall`: Noether's specialization irreducibility and factorization theorems for pencils.
- `IntermediateField.exists_bivariate_trdeg_one_purelyTranscendental_witness`, `IntermediateField.not_exists_adjoin_eq_fractionRing_fin_two`, `MvPolynomial.exists_ne_zero_eval_eq_zero_zmod_two`, `MvPolynomial.not_isAbsolutelyIrreducible_pencil_sq_witness`, `MvPolynomial.isAbsolutelyIrreducible_pencil_finite_reducible_witness`, `MvPolynomial.isAbsolutelyIrreducible_pencil_deg_one_witness`: positive and negative witnesses.

**Sources**: [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Jouanolou 1983](https://openalex.org/W2095337614), *Théorèmes de Bertini et applications*


### Serre Twisting Sheaves, Homogeneous Chart Cocycles, and `MultigradedProj` Chart Bridges

`PaperLib.AlgebraicGeometry.LinearSystem.TwistingMultigradedInterop.TwistingChartBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LinearSystem/TwistingMultigradedInterop/TwistingChartBridge.lean) · 39 public theorems · 16 definitions · 1,386 lines

This module bridges the homogeneous chart trivializations and functorial pullback API of `TauCeti.AlgebraicGeometry.ProjectiveSpectrum.TwistingSheaf` with the multigraded projective scheme construction `AlgebraicGeometry.MultigradedProj` via the canonical `ℤ`-graded extension `intGradedPiece`:

1. **Homogeneous chart transition cocycles**: `chartTransitionUnit` packages `g / f ∈ Γ(Proj 𝒜, U)ˣ` for `f, g ∈ 𝒜 1` and `U ≤ D₊(f) ⊓ D₊(g)`, proving `(g / f)^n • chartGenerator n f = chartGenerator n g`, `chartSections_transitionCocycle_eq`, and the overlap transition of `chartIso`.
2. **Functoriality, local fractions, and base-change naturality**: `twistingSheafMap_chartGenerator_simp`, `comap_chartTransitionUnit`, specialization to `Proj.baseChangeProjection`, open-cover characterizations of `TwistingSheaf.isLocallyFraction`, and `isLocallyFraction_pullback_iff`.
3. **`MultigradedProj` triple-overlap cocycle & rank-one `ℤ`-graded gluing compatibility**: `multigradedProj_tripleIso_cocycle`, `multigradedProj_pullbackιIso_glueCompat`, the rank-one (`ι = ℤ`, `intGradedPiece`) chart equivalence `rankOnePotionEquivAway`, gluing compatibility `rankOneMultigradedProj_glueCompat`, and `MultigradedProj ℱ ≅ Proj 𝒜` when degree-one charts cover.

**Main declarations**

- `chartTransitionSection`, `chartTransitionUnit`, `chartSections_transitionCocycle_eq`, `chartIso_overlap_transition`
- `twistingSheafMap_chartGenerator_simp`, `comap_chartTransitionUnit`, `baseChangeMap_chartGenerator`, `pullbackTwistingSheafMap_baseChangeProjection_chartGenerator`, `isFraction_comapFun`, `isLocallyFraction_pullback_iff`
- `multigradedProjTripleTransition`, `multigradedProj_tripleIso_cocycle`, `multigradedProj_pullbackιIso_glueCompat`
- `intGradedPiece`, `intGradedPieceGradedRing`, `rankOneIngredient`, `rankOnePotionEquivAway`, `rankOneChartToProj`, `rankOneMultigradedProj_glueCompat`, `rankOneMultigradedProjToProj`, `isIso_rankOneMultigradedProjToProj_of_iSup_eq_top`
- Concrete non-vacuity and sharpness witnesses over `MvPolynomial (Fin 2) ℚ` and `MvPolynomial (Fin 2) ℤ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Brenner & Schröer 2003](https://doi.org/10.2140/pjm.2003.208.209), *Ample families, multihomogeneous spectra, and algebraization of formal schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


