# Grothendieck Group

Area `PaperLib.RepresentationTheory.GrothendieckGroup` of DeepMind's PaperLib: 16 modules, 303 public theorems, 131 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostSplit` | 17 | Split-Grothendieck Defects and Auslander–Reiten Kernel Sequences |
| `BlockDecomposition/Basic` | 9 | Split Scalar Extension and Finite-Product Grothendieck Group Decompositions |
| `BlockDecomposition/Cartan` | 17 | Binary Product Decompositions and Cartan Map Intertwining |
| `BlockEquivalence` | 29 | Categorical Product Equivalences of Module, Finitely Generated, and Projective Categories |
| `BlockMatrix/Basic` | 15 | Block Diagonalization of Cartan Matrices over Product Rings |
| `BlockMatrix/DualNumbers` | 14 | Explicit Mixed Semisimple–Local Two-Block Witness (`k × DualNumber k`) |
| `BlockOrthogonality` | 17 | Central-Idempotent Corners and Block Hom-Euler Orthogonality |
| `BrauerTriangle` | 13 | Projective Lifting, Brauer's $cde$ Triangle, and Hom-Rank Reciprocity |
| `CartanFactorization` | 26 | Cartan--Brauer Factorizations, Positive Definiteness, and the Dyadic $C_2$ Triangle |
| `Coxeter` | 56 | Projective Hom Forms and Homological Coxeter Transformations |
| `FrobeniusReciprocity` | 24 | Projective Projection Formulas, Contragredient Duality, and Frobenius Reciprocity |
| `ModularDecomposition/Lattice` | 2 | DVR Lattice Existence and Brauer–Nesbitt Lattice Invariance |
| `ModularDecomposition/Map` | 9 | Brauer's Decomposition Homomorphism and Decomposition Matrix |
| `ProjectiveIdeal/Artin` | 17 | Modular Artin Annihilation, Cartan Injectivity, and Sharp `p`-Group Non-Surjectivity |
| `ProjectiveIdeal/Basic` | 27 | Diagonal Tensor `G₀(k[G])`-Module on `K₀(proj k[G])` and the Cartan Ideal |
| `ProjectiveIdeal/Induction` | 11 | Subgroup Restriction and Induction on `K₀(proj k[G])` |

### Split-Grothendieck Defects and Auslander–Reiten Kernel Sequences

`PaperLib.RepresentationTheory.GrothendieckGroup.AlmostSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/AlmostSplit.lean) · 17 public theorems · 4 definitions · 697 lines

For an essentially small abelian category $\mathcal{C}$, the canonical comparison homomorphism `TauCeti.AbelianK0.fromSplit C : SplitK0 C →+ AbelianK0 C` quotients the split Grothendieck group by the alternating classes $\delta(S) = [X_1]_\oplus - [X_2]_\oplus + [X_3]_\oplus$ of all short exact sequences $S : 0 \to X_1 \to X_2 \to X_3 \to 0$ in $\mathcal{C}$.

**Main definitions**

- Inside `PaperLib.RepresentationTheory.GrothendieckGroup`:
- `splitK0Defect`: alternating split-Grothendieck defect `[X₁]_⊕ - [X₂]_⊕ + [X₃]_⊕` of a short complex in `TauCeti.SplitK0 C`.
- `homLengthSplitK0Invariant`: Hom-length additive invariant `X ↦ ℓ_R(Hom_C(Z, X))` in `TauCeti.SplitK0.AdditiveInvariant C ℤ`.
- `kerFromSplitDualNumberEquivInt`: canonical additive isomorphism `ker(AbelianK0.fromSplit (FGModuleCat (DualNumber k))) ≃+ ℤ`.

**Main results**

- Inside `PaperLib.RepresentationTheory.GrothendieckGroup`:
- `splitK0Defect_def`, `splitK0Defect_congr`, `splitK0Defect_eq_zero_of_splitting`, `fromSplit_splitK0Defect_of_shortExact`, `fromSplit_splitK0Defect_of_isAlmostSplit`, `ker_fromSplit_eq_closure_splitK0Defect`: invariance, split vanishing, exact-group annihilation, and kernel generation for `splitK0Defect`.
- `homLengthSplitK0Invariant_obj`, `splitK0Defect_eq_zero_iff_nonempty_splitting`, `splitK0Defect_ne_zero_of_shortExact_of_not_isSplitEpi`, `splitK0Defect_ne_zero_of_isAlmostSplit`: sharp splitness characterization and Auslander–Reiten non-vanishing over commutative Artinian rings.
- `splitK0Defect_zmod_four_residueSequence_ne_zero`, `splitK0Defect_dualNumber_residueSequence_eq`, `splitK0Defect_dualNumber_residueSequence_ne_zero`, `fromSplit_splitK0Defect_dualNumber_residueSequence`, `ker_fromSplit_dualNumber_eq_zmultiples`, `kerFromSplitDualNumberEquivInt_symm_apply`, `kerFromSplitDualNumberEquivInt_defect`: explicit non-vanishing witnesses over `ℤ/4ℤ` and `DualNumber k`, cyclic kernel generation, and canonical `ℤ`-equivalence evaluation formulas.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Split Scalar Extension and Finite-Product Grothendieck Group Decompositions

`PaperLib.RepresentationTheory.GrothendieckGroup.BlockDecomposition.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/BlockDecomposition/Basic.lean) · 9 public theorems · 16 definitions · 785 lines

For a surjective ring homomorphism `π : S →+* R` admitting a nonunital multiplicative section `ι` with central idempotent `ι 1`, scalar extension `R ⊗_S -` restricts to an exact additive functor `TauCeti.splitExtendFG π : FGModuleCat S ⥤ FGModuleCat R`. Applying this along the coordinate projections of a finite product ring `∀ b, R b` decomposes both the exact Grothendieck group `G₀(mod (∀ b, R b))` and the projective Grothendieck group `K₀(proj (∀ b, R b))` into finite products of the block Grothendieck groups.

**Main declarations**

- `TauCeti.instEssentiallySmallFiniteProjectiveModulesFullSubcategory`: direct `EssentiallySmall` instance on `(finiteProjectiveModules R).FullSubcategory`.
- `TauCeti.splitExtendFG`, `TauCeti.isConflationExact_splitExtendFG`: scalar extension on finitely generated modules and its conflation-exactness for split projections.
- `TauCeti.fgModuleCatPiObj`, `TauCeti.finiteProjectiveModulesPiObj`, `TauCeti.finiteModulesK0PiEquiv`, `TauCeti.finiteProjectiveModulesK0PiEquiv`: finite-product objects and canonical equivalences `G₀(mod (∀ b, R b)) ≃+ ∀ b, G₀(mod (R b))` and `K₀(proj (∀ b, R b)) ≃+ ∀ b, K₀(proj (R b))`.

**Sources**: Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Binary Product Decompositions and Cartan Map Intertwining

`PaperLib.RepresentationTheory.GrothendieckGroup.BlockDecomposition.Cartan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/BlockDecomposition/Cartan.lean) · 17 public theorems · 10 definitions · 552 lines

Building on the finite-product decompositions in `PaperLib.RepresentationTheory.GrothendieckGroup.BlockDecomposition.Basic`, this module establishes the binary Cartesian product decomposition `G₀(mod (R₁ × R₂)) ≃+ G₀(mod R₁) × G₀(mod R₂)`, proves that both finite- and binary-product decompositions intertwine `TauCeti.cartanMap`, transfers injectivity, surjectivity, and bijectivity blockwise, and splits the kernel and cokernel of `TauCeti.cartanMap (R₁ × R₂)` into products of the block kernels and cokernels.

**Main declarations**

- `TauCeti.fgModuleCatProdObj`, `TauCeti.finiteModulesK0ProdEquiv`: binary Cartesian product object and canonical equivalence `G₀(mod (R₁ × R₂)) ≃+ G₀(mod R₁) × G₀(mod R₂)`.
- `TauCeti.finiteModulesK0PiEquiv_cartanMap`, `TauCeti.finiteModulesK0ProdEquiv_cartanMap`, `TauCeti.cartanMap_pi_injective_iff`, `TauCeti.cartanMap_pi_surjective_iff`, `TauCeti.cartanMap_pi_bijective_iff`, `TauCeti.cartanMap_prod_injective_iff`, `TauCeti.cartanMap_prod_surjective_iff`, `TauCeti.cartanMap_prod_bijective_iff`, `TauCeti.cartanMapProdKerEquiv`, `TauCeti.cartanMapProdCokerEquiv`: block intertwining of `TauCeti.cartanMap`, transfer of injectivity/surjectivity/bijectivity, and product splittings of kernels and cokernels.

**Sources**: Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Categorical Product Equivalences of Module, Finitely Generated, and Projective Categories

`PaperLib.RepresentationTheory.GrothendieckGroup.BlockEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/BlockEquivalence.lean) · 29 public theorems · 21 definitions · 721 lines

For associative unital rings `R₁` and `R₂`, coordinate extension of scalars along `RingHom.fst` and `RingHom.snd` and external Cartesian product form a canonical equivalence of categories `ModuleCat (R₁ × R₂) ≌ ModuleCat R₁ × ModuleCat R₂`, restricting to mutually quasi-inverse conflation-exact equivalences on finitely generated modules `FGModuleCat (R₁ × R₂) ≌ FGModuleCat R₁ × FGModuleCat R₂` and on finitely generated projective modules `(finiteProjectiveModules (R₁ × R₂)).FullSubcategory ≌ (finiteProjectiveModules R₁).FullSubcategory × (finiteProjectiveModules R₂).FullSubcategory`.

**Main declarations**

- `TauCeti.moduleCatProdEquivalence`: categorical equivalence `ModuleCat (R₁ × R₂) ≌ ModuleCat R₁ × ModuleCat R₂`.
- `TauCeti.fgModuleCatProdEquivalence`, `TauCeti.isConflationExact_fgModuleCatProdEquivalence_functor`, `TauCeti.isConflationExact_fgModuleCatProdEquivalence_inverse`: exact equivalence `FGModuleCat (R₁ × R₂) ≌ FGModuleCat R₁ × FGModuleCat R₂`.
- `TauCeti.finiteProjectiveModulesProdEquivalence`, `TauCeti.isConflationExact_finiteProjectiveModulesProdEquivalence_functor`, `TauCeti.isConflationExact_finiteProjectiveModulesProdEquivalence_inverse`: exact equivalence `(finiteProjectiveModules (R₁ × R₂)).FullSubcategory ≌ (finiteProjectiveModules R₁).FullSubcategory × (finiteProjectiveModules R₂).FullSubcategory`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Block Diagonalization of Cartan Matrices over Product Rings

`PaperLib.RepresentationTheory.GrothendieckGroup.BlockMatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/BlockMatrix/Basic.lean) · 15 public theorems · 9 definitions · 722 lines

Building on `PaperLib.RepresentationTheory.GrothendieckGroup.BlockDecomposition.Cartan`, this module establishes block diagonalization of Cartan matrices over left Artinian product rings: for left Artinian rings `R₁` and `R₂` equipped with finite exhaustive pairwise nonisomorphic indecomposable projective and simple families indexed by `I₁` and `I₂`, lifting by zero along `I₁ ⊕ I₂` yields exhaustive pairwise nonisomorphic families over `R₁ × R₂` whose Cartan matrix is `Matrix.fromBlocks C₁ 0 0 C₂` with determinant `det C₁ * det C₂`.

**Main declarations**

- `TauCeti.zeroProjObj`, `TauCeti.zeroFGObj`, `TauCeti.sumProjectiveFamily`, `TauCeti.sumSimpleFamily`: zero projective and finitely generated objects and their disjoint-union lifts across `R₁ × R₂`.
- `TauCeti.instIsSimpleModuleSumSimpleFamily`, `TauCeti.isIndecomposableModule_sumProjectiveFamily`, `TauCeti.pairwise_noniso_sumProjectiveFamily`, `TauCeti.pairwise_noniso_sumSimpleFamily`, `TauCeti.isExhaustiveIndecomposableProjectiveFamily_sumProjectiveFamily`, `TauCeti.isExhaustiveSimpleFamily_sumSimpleFamily`: transfer of simplicity, indecomposability, pairwise nonisomorphism, and exhaustiveness along `I₁ ⊕ I₂`.
- `TauCeti.cartanMatrix_sum_eq_fromBlocks`, `TauCeti.det_cartanMatrix_sum`: block diagonalization `C_{R₁ × R₂} = Matrix.fromBlocks C₁ 0 0 C₂` and determinant multiplicativity `det C_{R₁ × R₂} = det C₁ * det C₂`.

**Sources**: [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Explicit Mixed Semisimple–Local Two-Block Witness (`k × DualNumber k`)

`PaperLib.RepresentationTheory.GrothendieckGroup.BlockMatrix.DualNumbers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/BlockMatrix/DualNumbers.lean) · 14 public theorems · 4 definitions · 331 lines

Building on `PaperLib.RepresentationTheory.GrothendieckGroup.BlockMatrix.Basic`, this module establishes the concrete mixed semisimple–local two-block Cartan witness over `k × DualNumber k` for any field `k`:

- The `1 × 1` Cartan matrix of a field `k` is `1` with determinant `1`, and `cartanMap k` is bijective.
- The Cartan map `cartanMap (DualNumber k)` is injective with cokernel canonically isomorphic to `ZMod 2`.
- Over `k × DualNumber k`, the block Cartan matrix is `Matrix.fromBlocks 1 0 0 2` of determinant `2`, `cartanMap (k × DualNumber k)` is injective but not surjective, and its cokernel is canonically isomorphic to `ZMod 2`.

**Main declarations**

- `TauCeti.fieldFreeProj`, `TauCeti.fieldSimpleFG`, `TauCeti.isExhaustiveIndecomposableProjectiveFamily_fieldFreeProj`, `TauCeti.isExhaustiveSimpleFamily_fieldSimpleFG`, `TauCeti.cartanMatrix_field`, `TauCeti.det_cartanMatrix_field`, `TauCeti.bijective_cartanMap_field`: Cartan matrix and bijectivity of the Cartan map over a field `k`.
- `TauCeti.injective_cartanMap_dualNumber`, `TauCeti.dualNumberCokerEquiv`, `TauCeti.dualNumberCokerEquiv_mk`, `TauCeti.dualNumberCokerEquiv_symm_apply`: injectivity and `ZMod 2` cokernel equivalence for `DualNumber k`.
- `TauCeti.cartanMatrix_fieldProdDualNumber`, `TauCeti.det_cartanMatrix_fieldProdDualNumber`, `TauCeti.injective_cartanMap_fieldProdDualNumber`, `TauCeti.not_surjective_cartanMap_fieldProdDualNumber`, `TauCeti.fieldProdDualNumberCokerEquiv`, `TauCeti.fieldProdDualNumberCokerEquiv_mk`, `TauCeti.fieldProdDualNumberCokerEquiv_symm_apply`: mixed semisimple–local two-block Cartan witness over `k × DualNumber k`.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Central-Idempotent Corners and Block Hom-Euler Orthogonality

`PaperLib.RepresentationTheory.GrothendieckGroup.BlockOrthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/BlockOrthogonality.lean) · 17 public theorems · 4 definitions · 552 lines

Building on `PaperLib.RepresentationTheory.GrothendieckGroup.BlockDecomposition.Cartan`, this module establishes two block-decomposition results under standard Lean axioms:

1. **Central-idempotent Peirce corner decompositions**: for any central idempotent `e ∈ centralIdempotents R` with complementary central idempotent `1 - e`, the canonical ring isomorphism `R ≃+* eR × (1 - e)R` induces product decompositions of `K₀(proj R)` and `G₀(mod R)` intertwining `TauCeti.cartanMap` and transferring injectivity, surjectivity, and bijectivity.
2. **Block orthogonality of the projective Hom-Euler pairing**: over a product `k`-algebra `A₁ × A₂` of finite-dimensional algebras over a field `k`, `TauCeti.projectiveExtEuler` splits additively across the two blocks and vanishes identically on cross-block pairs.

**Main definitions**

- `PaperLib.BlockOrthogonality.centralIdempotentCornerRingEquiv`: canonical Peirce corner ring isomorphism `R ≃+* eR × (1 - e)R` attached to a central idempotent `e ∈ centralIdempotents R`.
- `PaperLib.BlockOrthogonality.centralIdempotentProjectiveK0Equiv`: central-idempotent block decomposition `K₀(proj R) ≃+ K₀(proj eR) × K₀(proj (1 - e)R)`.
- `PaperLib.BlockOrthogonality.centralIdempotentModulesK0Equiv`: central-idempotent block decomposition `G₀(mod R) ≃+ G₀(mod eR) × G₀(mod (1 - e)R)`.

**Main results**

- `PaperLib.BlockOrthogonality.centralIdempotentCornerRingEquiv_apply`, `PaperLib.BlockOrthogonality.val_fst_centralIdempotentCornerRingEquiv`, `PaperLib.BlockOrthogonality.val_snd_centralIdempotentCornerRingEquiv`, `PaperLib.BlockOrthogonality.centralIdempotentCornerRingEquiv_symm_apply`: evaluation and inverse formulas for the Peirce corner ring isomorphism.
- `PaperLib.BlockOrthogonality.centralIdempotentProjectiveK0Equiv_def`, `PaperLib.BlockOrthogonality.centralIdempotentProjectiveK0Equiv_of`, `PaperLib.BlockOrthogonality.centralIdempotentProjectiveK0Equiv_symm_of_of`, `PaperLib.BlockOrthogonality.centralIdempotentModulesK0Equiv_def`, `PaperLib.BlockOrthogonality.centralIdempotentModulesK0Equiv_of`, `PaperLib.BlockOrthogonality.centralIdempotentModulesK0Equiv_symm_of_of`: generator evaluation and inverse formulas for the central-idempotent `K₀` and `G₀` decompositions.
- `PaperLib.BlockOrthogonality.centralIdempotentModulesK0Equiv_cartanMap`, `PaperLib.BlockOrthogonality.cartanMap_injective_iff_centralIdempotent`, `PaperLib.BlockOrthogonality.cartanMap_surjective_iff_centralIdempotent`, `PaperLib.BlockOrthogonality.cartanMap_bijective_iff_centralIdempotent`: central-idempotent intertwining of `TauCeti.cartanMap` and blockwise transfer of injectivity, surjectivity, and bijectivity.
- `PaperLib.BlockOrthogonality.projectiveExtEuler_prod_eq_add`, `PaperLib.BlockOrthogonality.projectiveExtEuler_inl_inr_eq_zero`, `PaperLib.BlockOrthogonality.projectiveExtEuler_inr_inl_eq_zero`: block additivity and cross-block vanishing of `TauCeti.projectiveExtEuler`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Projective Lifting, Brauer's $cde$ Triangle, and Hom-Rank Reciprocity

`PaperLib.RepresentationTheory.GrothendieckGroup.BrauerTriangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/BrauerTriangle.lean) · 13 public theorems · 6 definitions · 915 lines

Over an $\mathfrak{m}_R$-adically complete discrete valuation ring $R$ with fraction field $K$ and residue field $k$ ($R \twoheadrightarrow k$ with kernel $\mathfrak{m}_R$), this module builds on `PaperLib.RepresentationTheory.GrothendieckGroup.ModularDecomposition` to establish:

1. **Projective lifting on $K_0$**: $\mathfrak{m}_R R[G]$ lies inside the Jacobson radical $J(R[G])$, and modular reduction induces a canonical additive equivalence $\rho_{R, k} : K_0(\mathrm{proj}\,R[G]) \simeq_+ K_0(\mathrm{proj}\,k[G])$.
2. **The Brauer lift and $cde$ triangle**: composing $\rho_{R, k}^{-1}$ with generic-fiber scalar extension defines $e : K_0(\mathrm{proj}\,k[G]) \to_+ G_0(K[G])$ satisfying $d \circ e = c_{k[G]}$.
3. **Hom-rank invariance and Brauer reciprocity**: for $P \in \mathrm{proj}\,R[G]$ and any $G$-stable full $R$-lattice $L$, $\mathrm{Hom}_{R[G]}(P, L)$ is finitely generated free over $R$ with generic-fiber and special-fiber Hom dimensions equal to $\mathrm{rank}_R$, yielding categorical Brauer reciprocity $\langle e(u), y \rangle_K = \chi_{k[G]}(u, d(y))$ when $\mathrm{char}(K) = 0$.

**Main declarations**

- `TauCeti.span_irreducible_le_jacobson_monoidAlgebra`
- `TauCeti.bijective_finiteProjectiveModulesK0Extend`, `TauCeti.projReductionK0Equiv`
- `TauCeti.brauerLiftK0`, `TauCeti.brauerLiftK0_projReductionK0Equiv_of`
- `TauCeti.decompositionMapK0_brauerLiftK0`, `TauCeti.decompositionMapK0_comp_brauerLiftK0`
- `TauCeti.finite_free_linearMap_of_projective_lattice`, `TauCeti.finrank_linearMap_generic_eq`, `TauCeti.finrank_linearMap_reduction_eq`
- `TauCeti.homPairingK`, `TauCeti.homPairingK_cartanMap`, `TauCeti.homPairingK_of_of`, `TauCeti.homPairingK_comm`, `TauCeti.homPairingK_brauerLiftK0`

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*


### Cartan--Brauer Factorizations, Positive Definiteness, and the Dyadic $C_2$ Triangle

`PaperLib.RepresentationTheory.GrothendieckGroup.CartanFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/CartanFactorization.lean) · 26 public theorems · 5 definitions · 859 lines

Over an $\mathfrak{m}_R$-adically complete characteristic-zero modular system $(K, R, k)$ for a finite group $G$, this module builds on `PaperLib.RepresentationTheory.GrothendieckGroup.BrauerTriangle` and `PaperLib.RepresentationTheory.GrothendieckGroup.ProjectiveIdeal` to establish:

1. **Multiplicity reciprocity and Cartan factorizations**: the Brauer lift matrix $E$, multiplicity reciprocity $E_{r, i} \delta_r = D_{r, i} d_i$, the general-field symmetrized Gram identity $\Delta_k C = E^{\mathsf{T}} \Delta_K E$, symmetry of $\Delta_k C$, and Brauer's symmetric split-system factorization $C = D^{\mathsf{T}} D$.
2. **Injectivity and positive definiteness**: injectivity of $e : K_0(\mathrm{proj}\,k[G]) \to G_0(K[G])$, strict positive definiteness of $\Delta_k C$ (and of $C$ in a splitting modular system), and strict positivity $\det C > 0$.
3. **Explicit dyadic $C_2$ modular system**: concrete verification on $(\mathbb{Q}_2, \mathbb{Z}_2, \mathbb{F}_2)[C_2]$ yielding $D = \binom{1}{1}$, $C = D^{\mathsf{T}} D = (2)$, and $\det C = 2 > 0$.

**Main declarations**

- `TauCeti.brauerLiftMatrix`, `TauCeti.brauerLiftMatrix_apply`, `TauCeti.brauerLiftMatrix_mul_finrank_end_eq`, `TauCeti.diagonal_mul_brauerLiftMatrix_eq_decompositionMatrix_mul_diagonal`, `TauCeti.cartanMatrix_eq_decompositionMatrix_transpose_mul_brauerLiftMatrix`
- `TauCeti.diagonal_mul_cartanMatrix_eq_brauerLiftMatrix_transpose_mul`, `TauCeti.isSymm_diagonal_mul_cartanMatrix`, `TauCeti.cartanMatrix_eq_decompositionMatrix_transpose_mul`, `TauCeti.isSymm_cartanMatrix_of_split`
- `TauCeti.brauerLiftK0_injective`, `TauCeti.dotProduct_mulVec_diagonal_cartanMatrix_pos`, `TauCeti.posDef_diagonal_mul_cartanMatrix`, `TauCeti.posDef_cartanMatrix`, `TauCeti.dotProduct_mulVec_cartanMatrix_pos`, `TauCeti.det_cartanMatrix_pos`
- `TauCeti.cyclicTwoRatPadicSimple`, `TauCeti.cyclicTwoZModTwoSimple`, `TauCeti.cyclicTwoZModTwoProj`, `TauCeti.decompositionMatrix_cyclicTwo_padic`, `TauCeti.cartanMatrix_cyclicTwo_zmodTwo`, `TauCeti.det_cartanMatrix_cyclicTwo_zmodTwo`, `TauCeti.brauerLiftK0_cyclicTwoZModTwoProj`, `TauCeti.decompositionMapK0_cyclicTwoRatPadicSimple`

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Brauer & Nesbitt 1941](https://doi.org/10.2307/1968918), *On the Modular Characters of Groups*


### Projective Hom Forms and Homological Coxeter Transformations

`PaperLib.RepresentationTheory.GrothendieckGroup.Coxeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/Coxeter.lean) · 56 public theorems · 10 definitions · 943 lines

Over a finite-dimensional algebra $A$ over a field $k$, this module develops the projective $\mathrm{Hom}$-bilinear form on $K_0(\mathrm{proj}\text{-}A)$, the homological Coxeter matrix and Coxeter automorphism on $G_0(\mathrm{mod}\text{-}A)$, Serre--Nakayama asymmetry and auto-isometry of the homological Euler form, and the Bernstein--Gelfand--Ponomarev agreement theorem with quiver reflection Coxeter transformations along sink-admissible vertex enumerations.

**Main declarations**

- `TauCeti.projectiveHomPairing`, `TauCeti.projectiveHomMatrix`, `TauCeti.projectiveHomMatrix_eq_diagonal_mul_cartanMatrix`, `TauCeti.projectiveHomMatrix_eq_cartanMatrix`: the $\mathbb{Z}$-bilinear projective $\mathrm{Hom}$-form on $K_0(\mathrm{proj}\text{-}A)$, its matrix, and $H = \mathrm{diag}(d_i)\, C$.
- `TauCeti.glCoxeter`, `TauCeti.det_glCoxeter_int`, `TauCeti.cartanMatrixGL`, `TauCeti.cartanCoxeterMatrix`, `TauCeti.inverseCartanCoxeterMatrix`, `TauCeti.cartanCoxeterMatrix_mul_cartanMatrix`, `TauCeti.det_cartanCoxeterMatrix`, `TauCeti.cartanCoxeterEquiv`, `TauCeti.cartanCoxeterEquiv_cartanMap_of`: the homological Coxeter matrix $\Phi = -C^{\mathsf{T}} C^{-1}$, its integral inverse $-C (C^{-1})^{\mathsf{T}}$, its determinant $(-1)^{|I|}$, and the induced Coxeter automorphism of $G_0(\mathrm{mod}\text{-}R)$.
- `TauCeti.extEulerPairing_eq_neg_flip_cartanCoxeterEquiv`, `TauCeti.extEulerPairing_cartanCoxeterEquiv`, `TauCeti.extEulerPairing_add_flip_cartanCoxeterEquiv`, `TauCeti.extEulerPairing_self_cartanCoxeterEquiv`: Serre--Euler asymmetry $\chi(x, y) = -\chi(y, \Phi x)$, Euler auto-isometry $\chi(\Phi x, \Phi y) = \chi(x, y)$, and invariance of the symmetrized and quadratic Euler forms for split simple modules.
- `TauCeti.IsSinkAdmissibleEnumeration`, `TauCeti.one_sub_arrowMatrix_mulVec_vertexPreReflectionList`, `TauCeti.toMatrix_vertexPreReflectionList_eq_cartanCoxeterMatrix`, `TauCeti.pathAlgebraDimensionVectorK0Equiv_cartanCoxeterEquiv`, `TauCeti.cartanCoxeterMatrix_kronecker_A2_order_three`: sink-admissible vertex enumerations, the Bernstein--Gelfand--Ponomarev identity $(1 - A) c(d) = -(1 - A^{\mathsf{T}}) d$, agreement with `cartanCoxeterMatrix` on finite-dimensional path algebras, dimension-vector equivariance, and exact order $3$ on $A_2$.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Bernstein, Gelfand & Ponomarev 1973](https://doi.org/10.1070/rm1973v028n02abeh001526), *Coxeter functors and Gabriel's theorem*


### Projective Projection Formulas, Contragredient Duality, and Frobenius Reciprocity

`PaperLib.RepresentationTheory.GrothendieckGroup.FrobeniusReciprocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/FrobeniusReciprocity.lean) · 24 public theorems · 13 definitions · 724 lines

For a field `k`, finite group `G`, and subgroup `H ≤ G`, this module builds on `PaperLib.RepresentationTheory.GrothendieckGroup.ProjectiveIdeal` to establish:

1. **Projective projection formulas**: semilinearity of `projResK0` and both Frobenius projection formulas `projIndK0 k H (resK0 k H.subtype x • w) = x • projIndK0 k H w` and `projIndK0 k H (y • projResK0 k H u) = indK0 k H y • u` on `K₀(proj k[G])`.
2. **Contragredient duality involutions**: the involutive ring automorphism `groupAlgebraDualK0` on `G₀(k[G])` and involutive additive equivalence `projDualK0` on `K₀(proj k[G])`, commuting with virtual dimension `finrankK0`, `cartanMap`, diagonal tensor action, restriction, and subgroup induction.
3. **Hom-Euler adjunctions and Frobenius reciprocity**: contragredient invariance `χ_G(u^*, x^*) = χ_G(u, x)`, tensor-dual adjunction `χ_G(y • u, x) = χ_G(u, y^* * x)`, and both left and right Frobenius reciprocity identities for `TauCeti.projectiveExtEuler`.

**Main declarations**

- `TauCeti.projResK0_smul`, `TauCeti.projIndK0_resK0_smul`, `TauCeti.projIndK0_smul_resK0`
- `TauCeti.groupAlgebraDualK0`, `TauCeti.projDualObj`, `TauCeti.projDualK0`, `TauCeti.finrankK0_groupAlgebraDualK0`, `TauCeti.cartanMap_projDualK0`, `TauCeti.projDualK0_smul`, `TauCeti.resK0_groupAlgebraDualK0`, `TauCeti.projResK0_projDualK0`, `TauCeti.indK0_groupAlgebraDualK0`, `TauCeti.projIndK0_projDualK0`
- `TauCeti.projectiveExtEuler_projIndK0_left`, `TauCeti.projectiveExtEuler_indK0_right`, `TauCeti.projectiveExtEuler_smul_left`, `TauCeti.projectiveExtEuler_projDualK0_groupAlgebraDualK0`

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*


### DVR Lattice Existence and Brauer–Nesbitt Lattice Invariance

`PaperLib.RepresentationTheory.GrothendieckGroup.ModularDecomposition.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/ModularDecomposition/Lattice.lean) · 2 public theorems · 3 definitions · 445 lines

Let $(K, R, k)$ be a modular system consisting of a discrete valuation ring $R$, its fraction field $K$, and a residue field $k$ equipped with a surjective ring homomorphism $R \to k$ whose kernel is the maximal ideal $\mathfrak{m}_R$ of $R$. For any finite group $G$, this module establishes:

1. **Existence of $G$-stable full $R$-lattices**: every finite-dimensional $K$-representation of $G$ contains a $G$-stable full $R$-lattice that is finitely generated and free over $R$ and rationalizes equivariantly to the ambient representation.
2. **Brauer–Nesbitt lattice invariance**: any two finitely generated torsion-free $R[G]$-representations whose $K$-scalar extensions are equivalent have identical modular reduction classes in $G_0(k[G])$.

**Main declarations**

- `TauCeti.exists_stableLattice_of_finiteDimensional`
- `TauCeti.asModuleFG`
- `TauCeti.dvr_baseChange_exactK0_eq_of_equiv_baseChange`

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Brauer & Nesbitt 1941](https://doi.org/10.2307/1968918), *On the Modular Characters of Groups*


### Brauer's Decomposition Homomorphism and Decomposition Matrix

`PaperLib.RepresentationTheory.GrothendieckGroup.ModularDecomposition.Map` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/ModularDecomposition/Map.lean) · 9 public theorems · 9 definitions · 688 lines

Let $(K, R, k)$ be a modular system consisting of a discrete valuation ring $R$, its fraction field $K$, and a residue field $k$ equipped with a surjective ring homomorphism $R \to k$ whose kernel is the maximal ideal $\mathfrak{m}_R$ of $R$. Building on `PaperLib.RepresentationTheory.GrothendieckGroup.ModularDecomposition.Lattice`, this module constructs:

1. **Brauer's decomposition ring homomorphism**: the unital ring homomorphism $d : G_0(K[G]) \to+* G_0(k[G])$ characterized on lattices by $d([V]) = [k \otimes_R L]$, commuting with virtual dimension (`finrankK0`), subgroup restriction (`resK0`), subgroup induction (`indK0`), and permutation classes (`permK0`).
2. **Brauer's decomposition matrix**: the nonnegative Jordan–Hölder decomposition matrix $D \in \mathrm{Mat}_{J \times I}(\mathbb{Z})$ expressing $d([V_r])$ in any exhaustive basis of modular simple classes.

**Main declarations**

- `TauCeti.decompositionMapK0`, `TauCeti.decompositionMapK0_of_lattice`, `TauCeti.decompositionMapK0_fdRepK0RingEquiv_of`
- `TauCeti.finrankK0_decompositionMapK0`, `TauCeti.decompositionMapK0_resK0`, `TauCeti.decompositionMapK0_indK0`, `TauCeti.decompositionMapK0_permK0`
- `TauCeti.decompositionMatrix`, `TauCeti.decompositionMatrix_apply`, `TauCeti.decompositionMatrix_nonneg`, `TauCeti.decompositionMapK0_of_eq_sum`

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Brauer & Nesbitt 1941](https://doi.org/10.2307/1968918), *On the Modular Characters of Groups*


### Modular Artin Annihilation, Cartan Injectivity, and Sharp `p`-Group Non-Surjectivity

`PaperLib.RepresentationTheory.GrothendieckGroup.ProjectiveIdeal.Artin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/ProjectiveIdeal/Artin.lean) · 17 public theorems · 1 definitions · 406 lines

For a field `k` of arbitrary characteristic and a finite group `G`, this module builds on `PaperLib.RepresentationTheory.GrothendieckGroup.ProjectiveIdeal.Basic` and `PaperLib.RepresentationTheory.GrothendieckGroup.ProjectiveIdeal.Induction` to establish:

1. **Maschke bijectivity and characteristic-free Artin `|G|`-annihilation**: when `|G|` is invertible in `k`, `cartanMap k[G]` is a `G₀(k[G])`-linear isomorphism (`cartanLinearEquivK0`) and `cartanIdealK0 k G = ⊤`. Over every field `k`, modular Artin induction yields `Nat.card G • 1 ∈ cartanIdealK0 k G` and `Nat.card G • x ∈ (cartanMap k[G]).range`.
2. **Cartan determinant divisibility, unconditional injectivity, and Hom-Euler nondegeneracy**: `det C ∣ |G| ^ |I|`, `det C ≠ 0`, `Function.Injective (cartanMap k[G])`, and nondegeneracy of `projectiveExtEuler k k[G]` over every field `k`.
3. **Sharp modular non-surjectivity**: for a finite commutative `p`-group `Q` in characteristic `p`, `cartanIdealK0 k Q = Ideal.span {Nat.card Q}`; in particular, on `ULift (Multiplicative (ZMod p))`, `1 ∉ cartanIdealK0` and `cartanMap` is not surjective.

**Main declarations**

- `TauCeti.cartanMap_groupAlgebra_bijective_of_neZero_natCard`, `TauCeti.cartanLinearEquivK0`, `TauCeti.cartanIdealK0_eq_top_of_neZero_natCard`, `TauCeti.indK0_mem_cartanIdealK0_of_neZero_natCard`, `TauCeti.natCard_nsmul_one_mem_cartanIdealK0`, `TauCeti.natCard_nsmul_mem_range_cartanMap`
- `TauCeti.det_cartanMatrix_dvd_natCard_pow`, `TauCeti.det_cartanMatrix_ne_zero`, `TauCeti.cartanMap_groupAlgebra_injective`, `TauCeti.projectiveExtEuler_groupAlgebra_nondegenerate`, `TauCeti.projectiveExtEuler_groupAlgebra_flip_injective`
- `TauCeti.cartanIdealK0_eq_span_natCard_of_isPGroup`, `TauCeti.one_notMem_cartanIdealK0_of_isPGroup`, `TauCeti.cartanIdealK0_multiplicative_zmod_eq_span`, `TauCeti.one_notMem_cartanIdealK0_multiplicative_zmod`, `TauCeti.not_surjective_cartanMap_multiplicative_zmod`

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Brauer & Nesbitt 1941](https://doi.org/10.2307/1968918), *On the Modular Characters of Groups*


### Diagonal Tensor `G₀(k[G])`-Module on `K₀(proj k[G])` and the Cartan Ideal

`PaperLib.RepresentationTheory.GrothendieckGroup.ProjectiveIdeal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/ProjectiveIdeal/Basic.lean) · 27 public theorems · 11 definitions · 531 lines

For a field `k` and finite group `G`, let `G₀(k[G]) = ExactK0 (finiteModulesExactStructure k[G])` be the exact Grothendieck ring of finitely generated `k[G]`-modules under the diagonal tensor product, and `K₀(proj k[G]) = ExactK0 (finiteProjectiveModulesExactStructure k[G])` be the Grothendieck group of finitely generated projective `k[G]`-modules, linked by the Cartan homomorphism `TauCeti.cartanMap k[G] : K₀(proj k[G]) →+ G₀(k[G])`.

**Main declarations**

- `TauCeti.projObjToFDRep`, `TauCeti.cartanMap_of_eq_fdRepK0RingEquiv_projObjToFDRep`
- `TauCeti.fdRepTensorProjObj`, `TauCeti.groupAlgebraProjSMulHom`, `TauCeti.instSMulGroupAlgebraK0ProjK0`, `TauCeti.instModuleGroupAlgebraK0ProjK0`, `TauCeti.instModuleRepRingProjK0`
- `TauCeti.cartanMap_smul`, `TauCeti.cartanLinearMapK0`, `TauCeti.cartanIdealK0`, `TauCeti.projMulK0`, `TauCeti.projMulK0_assoc`, `TauCeti.projMulK0_comm`, `TauCeti.groupAlgebraRegularProjObj`, `TauCeti.smul_groupAlgebraRegularProjObj`

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*


### Subgroup Restriction and Induction on `K₀(proj k[G])`

`PaperLib.RepresentationTheory.GrothendieckGroup.ProjectiveIdeal.Induction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GrothendieckGroup/ProjectiveIdeal/Induction.lean) · 11 public theorems · 5 definitions · 327 lines

For a commutative ring `k`, group `G`, and subgroup `H ≤ G`, this module constructs the subgroup restriction functor `projResFunctor` and group homomorphism `projResK0 : K₀(proj k[G]) →+ K₀(proj k[H])` (for finite `G`), the subgroup induction homomorphism `projIndK0 : K₀(proj k[H]) →+ K₀(proj k[G])` via balanced scalar extension `k[G] ⊗_{k[H]} -`, the canonical `k[G]`-linear equivalence `balancedExtensionEquivIndAsModule` identifying balanced extension with representation induction `(Representation.ofModule' M).ind H.subtype`, and the commutativity of both `projResK0` and `projIndK0` with the Cartan homomorphism `TauCeti.cartanMap`.

**Main declarations**

- `TauCeti.projResFunctor`, `TauCeti.instAdditiveProjResFunctor`, `TauCeti.isConflationExact_projResFunctor`, `TauCeti.projResK0`, `TauCeti.projResFunctorObjIso`, `TauCeti.cartanMap_projResK0`
- `TauCeti.projIndK0`, `TauCeti.balancedExtensionEquivIndAsModule`, `TauCeti.cartanMap_projIndK0`

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*


