# Algebra Tower

Area `PaperLib.RingTheory.AlgebraTower` of DeepMind's PaperLib: 4 modules, 132 public theorems, 28 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GelfandKirillovBergmanGap/BergmanGap` | 15 | Bergman's Gap Theorem, Polynomial Extensions, and Weyl Algebra GK Dimension |
| `GelfandKirillovBergmanGap/GelfandKirillovDimension` | 29 | Gelfand–Kirillov Dimension of Algebras and Modules |
| `GenerationRank` | 41 | Algebra Generation Rank and Quantitative Homomorphism Bounds |
| `WeilRestriction` | 47 | Rational Points, Isomorphism Transport, Adjunction Diagonal, and Boundary Identifications |

### Bergman's Gap Theorem, Polynomial Extensions, and Weyl Algebra GK Dimension

`PaperLib.RingTheory.AlgebraTower.GelfandKirillovBergmanGap.BergmanGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/AlgebraTower/GelfandKirillovBergmanGap/BergmanGap.lean) · 15 public theorems · 13 definitions · 1,359 lines

Establishes $\mathrm{GKdim}_k(A[X]) = \mathrm{GKdim}_k(A) + 1$ for nontrivial $k$-algebras over canonical `Algebra.gkDim`, Bergman's combinatorial lemma for factor-closed languages, Bergman's gap theorem ruling out $\mathrm{GKdim}_k(A) \in (0, 1) \cup (1, 2)$ for finitely generated algebras over a field, and $\mathrm{GKdim}_k(W_m(k)) = 2m$ in arbitrary characteristic (plus separating witnesses at dimensions $0, 1, 2$), using standard Lean axioms.

**Main declarations**

- **Polynomial extension**: `gkDim_polynomial_le`, `gkDim_polynomial`.
- **Factor-closed languages & Bergman's combinatorial lemma**: `IsFactorClosed`, `isFactorClosed_def`, `isFactorClosed_iff`, `factorLayer`, `factorLayer_def`, `mem_factorLayer_iff`, `factorComplexity`, `factorComplexity_def`, `isFactorClosed_bounded_of_complexity_le`.
- **Bergman's gap theorem**: `gkDim_eq_zero_or_one_le_of_finiteType`, `gkDim_le_one_or_two_le_of_finiteType`, `bergmanGapTheorem_noGKDimStrictlyBetween_1_2`.
- **Weyl algebras & witnesses**: `gkDim_weylAlgebra_fin`, `gkDim_weylAlgebra_unit`, `weylAlgebraA1_gkDimensionTwo_witness`, `bergmanGap_witnesses`.

**Sources**: [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*; [Borho & Kraft 1976](https://doi.org/10.1007/bf01354525), *Über die Gelfand-Kirillov-Dimension*; [Gelfand & Kirillov 1966](https://doi.org/10.1007/bf02684800), *Sur les corps liés aux algèbres enveloppantes des algèbres de Lie*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Gelfand–Kirillov Dimension of Algebras and Modules

`PaperLib.RingTheory.AlgebraTower.GelfandKirillovBergmanGap.GelfandKirillovDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/AlgebraTower/GelfandKirillovBergmanGap/GelfandKirillovDimension.lean) · 29 public theorems · 3 definitions · 921 lines

Extends `Algebra.gkDim` and `Algebra.subspacePowGrowth` from `PaperLib.RingTheory.FilteredAlgebra.GelfandKirillov` with zero/unit/subsingleton guards, opposite-algebra invariance, generating-subspace independence, finite-module algebra extension invariance, and develops `moduleGkDim` for left `A`-modules over a `k`-algebra `A` (including exact-sequence and split-exact theorems and concrete `ℚ`-algebra/`ℚ`-module separation witnesses), using standard Lean axioms.

**Main declarations**

- **Canonical `Algebra.gkDim` extensions**: `subspacePowGrowth_bot`, `subspacePowGrowth_one`, `gkDim_of_subsingleton`, `gkDim_op`.
- **Module GK dimension**: `moduleSubspaceGrowth`, `moduleSubspaceGrowth_def`, `moduleSubspaceGrowth_nonneg`, `moduleSubspaceGrowth_bot_right`, `moduleSubspaceGrowth_bot_left`, `moduleGkDim`, `moduleGkDim_def`, `moduleGkDim_le_iff`, `moduleSubspaceGrowth_le_moduleGkDim`, `moduleGkDim_nonneg`, `moduleGkDim_eq_zero_of_finite`, `moduleGkDim_of_subsingleton`, `moduleGkDim_self_eq_gkDim`.
- **Generating subspaces & finite extensions**: `gkDimension_independentOf_generatingSubspace`, `subspacePowGrowth_eq_of_generatingSubspaces`, `exists_generatingSubspace_gkDim_eq`, `gkDimension_exactSequence_finiteModule_eq`, `gkDimension_exactSequence_finiteRightModule_eq`, `gkDim_eq_of_surjective_finiteKer`.
- **Module exact sequences & witnesses**: `moduleGkDim_le_of_injective`, `moduleGkDim_congr`, `moduleGkDim_le_of_surjective`, `moduleGkDim_max_le_of_exact`, `moduleGkDim_eq_max_of_splitExact`, `moduleGkDim_eq_of_exact_finiteLeft`, `moduleGkDim_eq_of_exact_finiteRight`, `gkDim_separation_witness`.

**Sources**: [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*; [Borho & Kraft 1976](https://doi.org/10.1007/bf01354525), *Über die Gelfand-Kirillov-Dimension*; [Vogan 1978](https://doi.org/10.1007/bf01390063), *Gelfand-Kirillov dimension for Harish-Chandra modules*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Algebra Generation Rank and Quantitative Homomorphism Bounds

`PaperLib.RingTheory.AlgebraTower.GenerationRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/AlgebraTower/GenerationRank.lean) · 41 public theorems · 2 definitions · 754 lines

This module defines the `ℕ∞`-valued generation rank `PaperLib.Algebra.genRank R A` of an `R`-algebra `A` together with its guarded `ℕ`-valued specialization `PaperLib.Algebra.finGenRank R A` for finite-type algebras, establishes functorial permanence and exact polynomial-ring computations, and proves quantitative cardinality bounds and domain-valued finiteness theorems for `R`-algebra homomorphisms extending `TauCeti.RingTheory.FiniteType.AlgHom`.

**Main definitions**

- `PaperLib.Algebra.genRank`: minimal extended cardinality in `ℕ∞` of a subset `s : Set A` satisfying `Algebra.adjoin R s = ⊤`, taking value `⊤` if and only if `¬ Algebra.FiniteType R A`.
- `PaperLib.Algebra.finGenRank`: `ℕ`-valued generation rank under `[Algebra.FiniteType R A]`, bridged by `PaperLib.Algebra.coe_finGenRank` and `PaperLib.Algebra.exists_finset_card_eq_finGenRank`.

**Main results**

- `PaperLib.Algebra.genRank_eq_zero_iff`, `PaperLib.Algebra.genRank_le_one_iff`, `PaperLib.Algebra.genRank_polynomial`: low-rank characterizations for quotient-of-base and monogenic algebras.
- `PaperLib.Algebra.genRank_le_of_surjective`, `PaperLib.Algebra.genRank_congr`, `PaperLib.Algebra.genRank_quotient_le`, `PaperLib.Algebra.genRank_trans_le`, `PaperLib.Algebra.genRank_baseChange_le`, `PaperLib.Algebra.genRank_tensorProduct_le`, `PaperLib.Algebra.genRank_prod_le`, `PaperLib.Algebra.genRank_prod_self`, `PaperLib.Algebra.genRank_int_prod_self`: surjective monotonicity, tower subadditivity, base change, tensor subadditivity, and sharp binary product bounds.
- `PaperLib.Algebra.ringKrullDim_le_genRank`, `PaperLib.Algebra.ringKrullDim_le_finGenRank`, `PaperLib.MvPolynomial.not_finiteType_of_infinite`, `PaperLib.MvPolynomial.finiteType_iff_finite`, `PaperLib.MvPolynomial.genRank_eq_enatCard`, `PaperLib.MvPolynomial.finGenRank_eq_natCard`: Krull dimension lower bound over a field and exact generation rank of `MvPolynomial ι R` for arbitrary index types `ι`.
- `PaperLib.AlgHom.evalSet_injective`, `PaperLib.AlgHom.natCard_le_pow_of_adjoin_eq_top`, `PaperLib.AlgHom.natCard_le_pow_of_genRank_le`, `PaperLib.AlgHom.natCard_le_pow_finGenRank`: quantitative bounds on `Nat.card (A →ₐ[R] B)` for finite target algebras `B`.
- `PaperLib.AlgHom.finite_of_adjoin_eq_top_of_aeval_eq_zero`, `PaperLib.AlgHom.natCard_le_prod_natDegree_of_aeval_eq_zero`, `PaperLib.AlgHom.finite_of_finiteType_of_isIntegral`, `PaperLib.Module.Finite.finite_algHom`: finiteness and degree-product bounds for homomorphisms into integral domains and zero-divisor-free commutative rings, complemented by sharpness and exact-count witnesses `PaperLib.AdjoinRoot.natCard_algHom_X_sq_add_one_int` and `PaperLib.AdjoinRoot.infinite_algHom_X_sq_rat`.

**Literature-linked results**

- *theorem, close match* — Proves functorial permanence of generation rank, Krull-dimension bounds, exact evaluation on polynomial rings, and quantitative cardinality bounds on algebra homomorphisms into domains. (10 declarations; Matsumura 1987)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Rational Points, Isomorphism Transport, Adjunction Diagonal, and Boundary Identifications

`PaperLib.RingTheory.AlgebraTower.WeilRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/AlgebraTower/WeilRestriction.lean) · 47 public theorems · 10 definitions · 871 lines

Let `A` be a commutative ring, `B` a finite projective `A`-algebra, and `C` a `B`-algebra. Building on `TauCeti.RingTheory.WeilRestriction.Basic` and `TauCeti.RingTheory.WeilRestriction.Semilinear`, this module develops the adjunction calculus of `TauCeti.Algebra.WeilRestriction`:

1. **Algebraic rational points**: `pointsEquiv` identifies `A`-points `WeilRestriction A B C →ₐ[A] A` with `B`-points `C →ₐ[B] B`, evaluates inverse rational points on universal coefficients, and descends fixed rational points under compatible monoid actions.
2. **Source isomorphism transport and two-sided congruence**: `mapAlgEquiv` upgrades covariant functoriality to `B`-algebra isomorphisms `C ≃ₐ[B] D`, while `congrAlgEquiv` transports Weil restrictions across pairs `(eB : B₁ ≃ₐ[A] B₂, eC : C₁ ≃+* C₂)` between distinct base and source types (generalizing `TauCeti.Algebra.WeilRestriction.semilinearEquiv` and specializing to `baseCongrAlgEquiv`).
3. **Adjunction diagonal homomorphism**: for an `A`-algebra `D`, `diagonalAlgHom` classifies `AlgHom.id B (B ⊗[A] D)`, evaluates universal coefficients via `diagonalAlgHom A B D (universalCoefficient φ (b ⊗ₜ d)) = φ b • d`, and is surjective whenever `A → B` admits an `A`-linear retraction `φ 1 = 1` (geometrically a closed immersion `Spec D ↪ Res_{B/A}(Spec (B ⊗[A] D))`, contrasted with non-injectivity over `ℤ`, `ℤ × ℤ`, and `Polynomial ℤ`).
4. **Boundary identifications**: trivial-base isomorphism `selfAlgEquiv` (`Res_{A/A}(C) ≃ₐ[A] C`), terminal-source isomorphism `terminalAlgEquiv` (`Res_{B/A}(B) ≃ₐ[A] A`), subsingleton-base isomorphism `subsingletonBaseAlgEquiv` (`Res_{0/A}(C) ≃ₐ[A] A`, hence nontrivial whenever `A` is nontrivial even if `C` is subsingleton), and subsingleton collapse `subsingleton_of_subsingleton_of_retraction` when `C` is subsingleton and `A → B` admits an `A`-linear retraction.

**Main definitions**

- `PaperLib.RingTheory.AlgebraTower.WeilRestriction.pointsEquiv`: bijection between `A`-points `WeilRestriction A B C →ₐ[A] A` and `B`-points `C →ₐ[B] B`.
- `PaperLib.RingTheory.AlgebraTower.WeilRestriction.mapAlgEquiv`: `A`-algebra isomorphism induced by a `B`-algebra isomorphism `C ≃ₐ[B] D`.
- `PaperLib.RingTheory.AlgebraTower.WeilRestriction.congrAlgEquiv`, `PaperLib.RingTheory.AlgebraTower.WeilRestriction.baseCongrAlgEquiv`: two-sided semilinear congruence across distinct base algebras `B₁ ≃ₐ[A] B₂`.
- `PaperLib.RingTheory.AlgebraTower.WeilRestriction.diagonalAlgHom`: adjunction diagonal homomorphism `WeilRestriction A B (B ⊗[A] D) →ₐ[A] D`.
- `PaperLib.RingTheory.AlgebraTower.WeilRestriction.selfAlgEquiv`, `PaperLib.RingTheory.AlgebraTower.WeilRestriction.terminalAlgEquiv`, `PaperLib.RingTheory.AlgebraTower.WeilRestriction.subsingletonBaseAlgEquiv`: canonical boundary isomorphisms when `B = A`, `C = B`, or `Subsingleton B`.

**Main results**

- `PaperLib.RingTheory.AlgebraTower.WeilRestriction.pointsEquiv_symm_universalCoefficient`, `PaperLib.RingTheory.AlgebraTower.WeilRestriction.pointsEquiv_comp_map`, `PaperLib.RingTheory.AlgebraTower.WeilRestriction.pointsEquiv_comp_inducedAction_eq_iff`: universal-coefficient evaluation, functoriality, and equivariant fixed-point descent for rational points.
- `PaperLib.RingTheory.AlgebraTower.WeilRestriction.diagonalAlgHom_universalCoefficient`, `PaperLib.RingTheory.AlgebraTower.WeilRestriction.diagonalAlgHom_comp_map_lTensor`, `PaperLib.RingTheory.AlgebraTower.WeilRestriction.diagonalAlgHom_surjective_of_retraction`: evaluation, naturality, and closed-immersion surjectivity of the adjunction diagonal under a retraction.
- Explicit separation over `ℤ`, `ℤ × ℤ`, and `Polynomial ℤ` showing surjectivity without injectivity (`surjective_diagonalAlgHom_int_prod_polynomial`, `not_injective_diagonalAlgHom_int_prod_polynomial`).
- `PaperLib.RingTheory.AlgebraTower.WeilRestriction.nontrivial_of_subsingleton_base`, `PaperLib.RingTheory.AlgebraTower.WeilRestriction.subsingleton_of_subsingleton_of_retraction`: nontriviality under a subsingleton base and collapse under a subsingleton source with retraction.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Conrad, Gabber & Prasad 2015, *Pseudo-reductive Groups*


