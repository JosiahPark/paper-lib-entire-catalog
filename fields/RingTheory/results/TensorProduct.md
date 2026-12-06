# Tensor Product

Area `PaperLib.RingTheory.TensorProduct` of DeepMind's PaperLib: 8 modules, 475 public theorems, 81 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ContinuousCyclicInterop/CocyclicComplexBridge` | 40 | Continuous Cyclic Cohomology and Abstract Cocyclic Cochain Complexes |
| `DiagonalExtension` | 94 | Diagonal Tensor-Power Extensions of Algebra Morphisms |
| `FiniteType` | 17 | Finiteness Stability, Geometric Reducedness, and Bivariate Point Separation on Tensor Products |
| `InfiniteTensorAlgebra` | 27 | Infinite Tensor Products of Algebras and Local Matrix Algebras |
| `LegEmbedding` | 102 | Sweedler Leg Embeddings and Partial Tensor Extensions |
| `PiTensorProduct` | 77 | Factorwise Morphisms, Equivariance, and Low-Arity Bridges for Indexed Algebra Tensor Products |
| `WeilRestriction/Product` | 43 | Product and Split-Base Tensor Decompositions of Weil Restrictions |
| `YangBaxter` | 75 | Linear and Algebraic Braid and Yang–Baxter Operators on Tensor Products |

### Continuous Cyclic Cohomology and Abstract Cocyclic Cochain Complexes

`PaperLib.RingTheory.TensorProduct.ContinuousCyclicInterop.CocyclicComplexBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TensorProduct/ContinuousCyclicInterop/CocyclicComplexBridge.lean) · 40 public theorems · 20 definitions · 1,301 lines

This module bridges the concrete continuous cyclic cochain operators on topological algebras in `TauCeti.RingTheory.CyclicCohomology.Continuous.*` with the abstract cocyclic cochain complex framework `Homology.CocyclicCochainComplex` in `PaperLib.Algebra.Homology.CocyclicComplex`. All constructions and theorems are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.RingTheory.ContinuousCyclicInterop.continuousHochschildCoface`, `PaperLib.RingTheory.ContinuousCyclicInterop.continuousCyclicToCocyclicComplex`, `PaperLib.RingTheory.ContinuousCyclicInterop.continuousCyclicCochainsBridgeEquiv`, `PaperLib.RingTheory.ContinuousCyclicInterop.continuousCyclicComplexIso`, `PaperLib.RingTheory.ContinuousCyclicInterop.continuousCyclicCohomologyEquiv`: continuous Hochschild coface operators, the cocyclic cochain complex of jointly continuous multilinear cochains, and the categorical and cohomological identifications with `TauCeti.continuousCyclicCochainComplex` and `TauCeti.continuousCyclicCohomology`.
- `PaperLib.RingTheory.ContinuousCyclicInterop.continuousCyclicExtraDegeneracy`, `PaperLib.RingTheory.ContinuousCyclicInterop.continuousBarCochainComplex`, `PaperLib.RingTheory.ContinuousCyclicInterop.continuousBarCochainComplexContraction`: unital extra degeneracy via unit insertion, the continuous bar cochain complex, and its contracting homotopy.
- `PaperLib.RingTheory.ContinuousCyclicInterop.unitizationCyclicReducedSplitEquiv`, `PaperLib.RingTheory.ContinuousCyclicInterop.continuousUnitizationCyclicCohomologySplitEquiv`: algebraic and topological direct-sum splittings for the continuous cyclic cochains and cohomology of a forced unitization.

**Main results**

- Connes cyclic bicomplex laws and row exactness in `PaperLib.RingTheory.ContinuousCyclicInterop`: `one_sub_continuousCyclicOperator_comp_hochschildCoboundary`, `PaperLib.RingTheory.ContinuousCyclicInterop.hochschildCoboundary_comp_continuousCyclicNorm`, `PaperLib.RingTheory.ContinuousCyclicInterop.cyclicNorm_hochschildBar_intertwine`, `PaperLib.RingTheory.ContinuousCyclicInterop.range_continuousCyclicNorm`, `range_continuousCyclicNorm_eq_ker_one_sub_cyclicOperator`, and `range_one_sub_continuousCyclicOperator_eq_ker_cyclicNorm`.
- `PaperLib.RingTheory.ContinuousCyclicInterop.isZero_homology_continuousBarCochainComplex`, `PaperLib.RingTheory.ContinuousCyclicInterop.exactAt_continuousBarCochainComplex`, `PaperLib.RingTheory.ContinuousCyclicInterop.extraDegeneracy_acyclic_barContraction`: mixed-complex identities for `TauCeti.continuousConnesB` and acyclicity of the continuous bar complex.
- `unitizationCyclicReducedSplitEquiv_cyclicCoboundary`: compatibility of the forced-unitization cochain splitting with the cyclic coboundary.

**Literature-linked results**

- *theorem, close match* — Establishes theorems, characterizations, and instances for continuous Hochschild and cyclic cochain complexes on topological algebras, abstract cocyclic complex bridges, and reduced unitization splittings. (40 declarations; Connes 1985; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Connes 1985](https://doi.org/10.1007/bf02698807), *Non-commutative differential geometry*


### Diagonal Tensor-Power Extensions of Algebra Morphisms

`PaperLib.RingTheory.TensorProduct.DiagonalExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TensorProduct/DiagonalExtension.lean) · 94 public theorems · 6 definitions · 853 lines

This module constructs the diagonal $2$-fold and $3$-fold tensor-power extensions of $\Bbbk$-algebra homomorphisms and $\Bbbk$-algebra equivalences over a commutative semiring $\Bbbk$, together with their evaluation rules, linear-map and algebra-homomorphism bridges, functoriality, inverse cancellation, $\mathbb{N}$- and $\mathbb{Z}$-power laws in the automorphism group, and structural compatibilities with canonical tensor-product morphisms. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgHom.tensorTwo`, `PaperLib.AlgHom.tensorThree`: diagonal $2$-fold and $3$-fold tensor-power extensions of $\Bbbk$-algebra homomorphisms.
- `PaperLib.AlgEquiv.tensorTwo`, `PaperLib.AlgEquiv.tensorTwoHom`, `PaperLib.AlgEquiv.tensorThree`, `PaperLib.AlgEquiv.tensorThreeHom`: diagonal $2$-fold and $3$-fold tensor-power extensions of $\Bbbk$-algebra equivalences and bundled automorphism group homomorphisms.

**Main results**

- `PaperLib.AlgHom.tensorTwo_comp`, `PaperLib.AlgHom.tensorThree_comp`, `PaperLib.AlgEquiv.tensorTwo_trans`, `PaperLib.AlgEquiv.tensorThree_trans`, `PaperLib.AlgEquiv.tensorTwo_pow`, `PaperLib.AlgEquiv.tensorTwo_zpow`, `PaperLib.AlgEquiv.tensorThree_pow`, `PaperLib.AlgEquiv.tensorThree_zpow`: functoriality and $\mathbb{N}$- and $\mathbb{Z}$-power laws for diagonal tensor extensions.
- `PaperLib.AlgHom.comm_comp_tensorTwo`, `PaperLib.AlgHom.leftComm_comp_tensorThree`, `PaperLib.AlgEquiv.tensorTwo_trans_comm`, `PaperLib.AlgEquiv.commute_comm_tensorTwo`, `PaperLib.AlgEquiv.tensorThree_trans_leftComm`: symmetry and left-commutativity intertwiners.
- `PaperLib.AlgHom.tensorTwo_surjective`, `PaperLib.AlgHom.tensorThree_surjective`: preservation of surjectivity.
- `PaperLib.AlgHom.lmul'_comp_tensorTwo`, `PaperLib.AlgHom.lmul'_tensorTwo_apply`, `PaperLib.AlgEquiv.lmul'_tensorTwo_apply`, `PaperLib.AlgEquiv.lmul'_tensorTwo_pow_apply`, `PaperLib.AlgEquiv.lmul'_tensorTwo_zpow_apply`: compatibility with commutative multiplication `lmul'`.
- `PaperLib.AlgHom.tensorTwo_comp_includeLeftSubRight`, `PaperLib.AlgHom.tensorTwo_includeLeftSubRight_apply`: compatibility with `Algebra.TensorProduct.includeLeftSubRight`.
- `PaperLib.AlgEquiv.tensorTwo_and_tensorThree_algEquivAevalXAddC_one_ne_one`, `PaperLib.AlgEquiv.exists_nontrivial_tensorTwo_and_tensorThree_ne_one`: nontriviality witnesses for the shift automorphism on `Polynomial ℤ`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Finiteness Stability, Geometric Reducedness, and Bivariate Point Separation on Tensor Products

`PaperLib.RingTheory.TensorProduct.FiniteType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TensorProduct/FiniteType.lean) · 17 public theorems · 1 definitions · 620 lines

This module establishes the stability of algebra finiteness conditions under binary and finite indexed tensor products, the persistence of reducedness and geometric reducedness under arbitrary field extensions and reduced base change, schematic versus set-theoretic bivariate point separation for tensor products of finite-type `k`-algebras, and a concrete purely inseparable counterexample over the imperfect field `RatFunc (ZMod 2)` witnessing the failure of reducedness and set-theoretic point separation on `A ⊗[k] A` without geometric reducedness.

**Main definitions**

- `PaperLib.Algebra.TensorProduct.algHomEquivProd`: canonical equivalence `(A ⊗[R] B →ₐ[R] C) ≃ (A →ₐ[R] C) × (B →ₐ[R] C)` for commutative `C`.

**Main results**

- `PaperLib.Algebra.FiniteType.tensorProduct`: `Algebra.FiniteType R (A ⊗[R] B)` for finite-type `R`-algebras.
- `PaperLib.Algebra.FiniteType.piTensorProduct`: `Algebra.FiniteType R (⨂[R] i, A i)` over a finite index type.
- `PaperLib.Algebra.FinitePresentation.tensorProduct`: `Algebra.FinitePresentation R (A ⊗[R] B)` for finitely presented commutative `R`-algebras.
- `PaperLib.Algebra.EssFiniteType.tensorProduct`: `Algebra.EssFiniteType R (A ⊗[R] B)` for essentially finite-type commutative `R`-algebras.
- `PaperLib.Algebra.TensorProduct.algHomEquivProd_def`, `PaperLib.Algebra.TensorProduct.algHomEquivProd_apply_fst`, `PaperLib.Algebra.TensorProduct.algHomEquivProd_apply_snd`, `PaperLib.Algebra.TensorProduct.algHomEquivProd_symm_apply`, `PaperLib.Algebra.TensorProduct.algHomEquivProd_symm_apply_tmul`: evaluation lemmas for `PaperLib.Algebra.TensorProduct.algHomEquivProd`.
- `PaperLib.Algebra.IsGeometricallyReduced.isReduced_field_tensorProduct`, `PaperLib.Algebra.IsGeometricallyReduced.isReduced_tensorProduct_field`: `F ⊗[k] A` and `A ⊗[k] F` are reduced for any field extension `F / k`.
- `PaperLib.Algebra.IsGeometricallyReduced.isReduced_tensorProduct_of_field`: `K ⊗[R] A` is reduced for any commutative ring `R`, geometrically reduced commutative `R`-algebra `A`, and field `K` over `R`.
- `PaperLib.Algebra.IsGeometricallyReduced.baseChange_field`: `K ⊗[R] A` is geometrically reduced over `K`.
- `PaperLib.Algebra.IsGeometricallyReduced.isReduced_tensorProduct`: `A ⊗[k] B` is reduced when `A` is geometrically reduced and `B` is reduced over a field `k`.
- `PaperLib.Algebra.IsGeometricallyReduced.tensorProduct`: `Algebra.IsGeometricallyReduced k (A ⊗[k] B)`.
- `PaperLib.Algebra.TensorProduct.eq_of_forall_map_algHom_eq`, `PaperLib.Algebra.TensorProduct.forall_map_algHom_eq_iff`: schematic bivariate point separation on `A ⊗[k] B` over an arbitrary field `k`.
- `PaperLib.Algebra.TensorProduct.forall_productMap_eq_zero_iff_isNilpotent`: the common kernel of all `K`-valued product points on `A ⊗[k] B` is the nilradical.
- `PaperLib.Algebra.TensorProduct.eq_of_forall_productMap_eq`, `PaperLib.Algebra.TensorProduct.forall_productMap_eq_iff`, `PaperLib.Algebra.TensorProduct.eq_of_forall_productMap_eq_of_isGeometricallyReduced`: set-theoretic bivariate point separation on reduced tensor products.
- `PaperLib.RatFunc.not_isSquare_X_zmod_two`: `RatFunc.X` is not a square in `RatFunc (ZMod 2)`.
- `PaperLib.Algebra.TensorProduct.imperfect_inseparable_tensorSquare_counterexample`: purely inseparable witness over `RatFunc (ZMod 2)` separating schematic from set-theoretic bivariate point determination.

**Literature-linked results**

- *theorem, exact match* — Proves persistence of reducedness for tensor products with geometrically reduced algebras, point-separation characterizations via nilpotents, and the inseparable imperfect-field counterexample. (5 declarations; Bourbaki 1989)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Infinite Tensor Products of Algebras and Local Matrix Algebras

`PaperLib.RingTheory.TensorProduct.InfiniteTensorAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TensorProduct/InfiniteTensorAlgebra.lean) · 27 public theorems · 10 definitions · 740 lines

Given a commutative semiring $F$, an arbitrary index type $I$, and a family of associative unital $F$-algebras $(A_i)_{i \in I}$, this module constructs the infinite tensor product algebra $\bigotimes_{i \in I} A_i$ as the algebraic direct limit of the finite-subset tensor products $\bigotimes_{i \in J} A_i$ ($J \subseteq_{\mathrm{fin}} I$) along the canonical unital transition homomorphisms inserting $1 \in A_j$ on complementary indices $j \in J_2 \setminus J_1$, under standard Lean axioms:

1. **Finite-subset transition maps**: `PaperLib.PiTensorProduct.finsetTransition` for $J_1 \subseteq J_2$, functoriality (`PaperLib.PiTensorProduct.finsetTransition_refl`, `PaperLib.PiTensorProduct.finsetTransition_comp`), the resulting `DirectedSystem` structure over `Finset I`, and injectivity (`PaperLib.PiTensorProduct.finsetTransition_injective`) over a field $F$ whenever every $A_i$ is nontrivial.
2. **Infinite tensor product algebra**: `PaperLib.InfiniteTensorAlgebra F A`, together with its canonical finite-subset embeddings `PaperLib.InfiniteTensorAlgebra.ofFinset`, single-factor embeddings `PaperLib.InfiniteTensorAlgebra.single`, injectivity (`PaperLib.InfiniteTensorAlgebra.ofFinset_injective`, `PaperLib.InfiniteTensorAlgebra.single_injective`), local finiteness (`PaperLib.InfiniteTensorAlgebra.exists_mem_range_ofFinset`), induction principle, and universal lifting property (`PaperLib.InfiniteTensorAlgebra.lift`).
3. **Finite matrix tensor products and local matrix subalgebras**: `PaperLib.Matrix.piTensorAlgEquiv` identifying $\bigotimes_{j \in J} M_{n_j}(F) \simeq_{\mathrm{Alg}} M_{\prod_j n_j}(F)$ via Kronecker products, and `PaperLib.InfiniteTensorAlgebra.exists_matrixSubalgebra_of_finset` showing that every finite subset of $\bigotimes_{i \in I} M_{n_i}(F)$ ($n_i \in \mathbb{N}_+$) lies inside a unital subalgebra isomorphic to $M_{\prod_{i \in J} n_i}(F)$.

**Main definitions**

- `PaperLib.PiTensorProduct.finsetTransition`: unital $F$-algebra homomorphism `(⨂[F] i : J₁, A i) →ₐ[F] (⨂[F] i : J₂, A i)` for `h : J₁ ⊆ J₂`.
- `PaperLib.PiTensorProduct.instDirectedSystemFinsetTransition`: directed system structure on finite-subset tensor products along `PaperLib.PiTensorProduct.finsetTransition`.
- `PaperLib.InfiniteTensorAlgebra`, `PaperLib.InfiniteTensorAlgebra.ofFinset`, `PaperLib.InfiniteTensorAlgebra.single`, `PaperLib.InfiniteTensorAlgebra.lift`: the infinite tensor product $F$-algebra, finite-subset and single-factor embeddings, and universal property.
- `PaperLib.Matrix.piTensorAlgEquiv`: $F$-algebra equivalence `(⨂[F] j : J, Matrix (Fin (n j)) (Fin (n j)) F) ≃ₐ[F] Matrix (Fin (∏ j : J, n j)) (Fin (∏ j : J, n j)) F`.

**Main results**

- `PaperLib.PiTensorProduct.finsetTransition_refl`, `PaperLib.PiTensorProduct.finsetTransition_comp`, `PaperLib.PiTensorProduct.finsetTransition_injective`: functoriality and injectivity of finite-subset tensor transitions.
- `PaperLib.InfiniteTensorAlgebra.ofFinset_injective`, `PaperLib.InfiniteTensorAlgebra.single_injective`, `PaperLib.InfiniteTensorAlgebra.exists_mem_range_ofFinset`, `PaperLib.InfiniteTensorAlgebra.commute_single`: injectivity, local finiteness, and disjoint-factor commutativity.
- `PaperLib.InfiniteTensorAlgebra.exists_matrixSubalgebra_prod_finset`, `PaperLib.InfiniteTensorAlgebra.exists_matrixSubalgebra_of_finset`, `PaperLib.InfiniteTensorAlgebra.exists_noncommutative_subalgebra_of_two_by_two`: local matrix-algebra structure of infinite tensor products of matrix algebras and noncommutativity witness.

**Literature-linked results**

- *theorem, close match* — Establishes theorems, characterizations, and instances for algebraic direct-limit infinite tensor products of associative unital algebras over finite subsets and universal single-factor lifts. (28 declarations; Bourbaki 1998; Blackadar 1977)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Blackadar 1977](https://doi.org/10.2140/pjm.1977.72.313), *Infinite tensor products of C*-algebras*


### Sweedler Leg Embeddings and Partial Tensor Extensions

`PaperLib.RingTheory.TensorProduct.LegEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TensorProduct/LegEmbedding.lean) · 102 public theorems · 16 definitions · 890 lines

Over a commutative semiring $R$ and associative unital (not necessarily commutative) $R$-algebras $A, B, C$, this module develops Sweedler's leg formalism on right-associated triple tensor products $A \otimes_R (B \otimes_R C)$ under standard Lean axioms:

1. Single-leg $R$-algebra inclusions (`PaperLib.Algebra.TensorProduct.includeFirst`, `PaperLib.Algebra.TensorProduct.includeSecond`, `PaperLib.Algebra.TensorProduct.includeThird`) and Sweedler two-leg $R$-algebra inclusions (`PaperLib.Algebra.TensorProduct.include12`, `PaperLib.Algebra.TensorProduct.include23`, `PaperLib.Algebra.TensorProduct.include13`) into $A \otimes_R (B \otimes_R C)$, without commutativity hypotheses on $A$, $B$, or $C$.
2. Leg factorizations, pure-tensor product decompositions, multiplicative commutativity of all six disjoint leg pairs, the universal triple lift `PaperLib.Algebra.TensorProduct.liftThree`, and three-leg extensionality (`PaperLib.Algebra.TensorProduct.ext_three`, `PaperLib.Algebra.TensorProduct.ext_three_iff`).
3. Partial Sweedler leg extensions of binary $R$-algebra homomorphisms (`PaperLib.AlgHom.leg12`, `PaperLib.AlgHom.leg23`, `PaperLib.AlgHom.leg13`), equivalences (`PaperLib.AlgEquiv.leg12`, `PaperLib.AlgEquiv.leg23`, `PaperLib.AlgEquiv.leg13`), and bundled automorphism group homomorphisms (`PaperLib.AlgEquiv.leg12Hom`, `PaperLib.AlgEquiv.leg23Hom`, `PaperLib.AlgEquiv.leg13Hom`), together with functoriality, active-leg intertwining, complementary-leg fixing, and group-power laws.

**Main definitions**

- `PaperLib.Algebra.TensorProduct.includeFirst`, `PaperLib.Algebra.TensorProduct.includeSecond`, `PaperLib.Algebra.TensorProduct.includeThird`: single-leg $R$-algebra inclusions into `A ⊗[R] (B ⊗[R] C)`.
- `PaperLib.Algebra.TensorProduct.include12`, `PaperLib.Algebra.TensorProduct.include23`, `PaperLib.Algebra.TensorProduct.include13`: Sweedler two-leg $R$-algebra inclusions into `A ⊗[R] (B ⊗[R] C)`.
- `PaperLib.Algebra.TensorProduct.liftThree`: universal triple $R$-algebra lift out of `A ⊗[R] (B ⊗[R] C)`.
- `PaperLib.AlgHom.leg12`, `PaperLib.AlgHom.leg23`, `PaperLib.AlgHom.leg13`, `PaperLib.AlgEquiv.leg12`, `PaperLib.AlgEquiv.leg23`, `PaperLib.AlgEquiv.leg13`, `PaperLib.AlgEquiv.leg12Hom`, `PaperLib.AlgEquiv.leg23Hom`, `PaperLib.AlgEquiv.leg13Hom`: partial Sweedler leg extensions on homomorphisms, equivalences, and automorphism groups.

**Main results**

- `PaperLib.Algebra.TensorProduct.commute_includeFirst_include23`, `PaperLib.Algebra.TensorProduct.commute_include12_includeThird`, `PaperLib.Algebra.TensorProduct.commute_include13_includeSecond`: disjoint-leg commutativity in `A ⊗[R] (B ⊗[R] C)`.
- `PaperLib.Algebra.TensorProduct.ext_three`, `PaperLib.Algebra.TensorProduct.ext_three_iff`, `PaperLib.Algebra.TensorProduct.liftThree_unique`: three-leg extensionality and uniqueness of the universal triple lift.
- `PaperLib.AlgHom.leg12_comp_include12`, `PaperLib.AlgHom.leg12_comp_includeThird`, `PaperLib.AlgHom.leg23_comp_include23`, `PaperLib.AlgHom.leg23_comp_includeFirst`, `PaperLib.AlgHom.leg13_comp_include13`, `PaperLib.AlgHom.leg13_comp_includeSecond`: active-leg intertwining and complementary-leg fixing for partial leg extensions.
- `PaperLib.AlgHom.leg12_comp`, `PaperLib.AlgHom.leg23_comp`, `PaperLib.AlgHom.leg13_comp`, `PaperLib.AlgEquiv.leg12_trans`, `PaperLib.AlgEquiv.leg23_trans`, `PaperLib.AlgEquiv.leg13_trans`: functoriality and automorphism-group laws.

**Literature-linked results**

- *theorem, close match* — Establishes theorems, characterizations, and instances for Sweedler single-leg and two-leg algebra embeddings and partial tensor extensions on right-associated triple tensor products. (102 declarations; Kassel 1995; Montgomery 1993)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Factorwise Morphisms, Equivariance, and Low-Arity Bridges for Indexed Algebra Tensor Products

`PaperLib.RingTheory.TensorProduct.PiTensorProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TensorProduct/PiTensorProduct.lean) · 77 public theorems · 8 definitions · 1,006 lines

For a commutative semiring `R` and an arbitrary index type `ι`, this module upgrades Mathlib's linear factorwise map `PiTensorProduct.map` and congruence `PiTensorProduct.congr` to `R`-algebra homomorphisms (`PaperLib.PiTensorProduct.mapAlgHom`) and complements `PiTensorProduct.congrAlgEquiv` from `TauCeti.RingTheory.PiTensorProduct.Equiv` on indexed algebra tensor products `⨂[R] i, A i`. Specializing to constant families yields the diagonal tensor-power extensions `PaperLib.AlgHom.piTensor`, `PaperLib.AlgEquiv.piTensor`, and the automorphism-group homomorphism `PaperLib.AlgEquiv.piTensorHom`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.PiTensorProduct.mapAlgHom`: factorwise `R`-algebra homomorphism `(⨂[R] i, A i) →ₐ[R] ⨂[R] i, B i` induced by `f : ∀ i, A i →ₐ[R] B i` (with `PiTensorProduct.congrAlgEquiv` imported from `TauCeti.RingTheory.PiTensorProduct.Equiv`).
- `PaperLib.AlgHom.piTensor`, `PaperLib.AlgEquiv.piTensor`, `PaperLib.AlgEquiv.piTensorHom`: diagonal indexed tensor-power extensions of algebra morphisms and equivalences, bundled as an automorphism-group homomorphism.
- `PaperLib.PiTensorProduct.uniqueAlgEquiv`, `PaperLib.PiTensorProduct.uniqueConstAlgEquiv`, `PaperLib.PiTensorProduct.finTwoAlgEquiv`, `PaperLib.PiTensorProduct.finThreeAlgEquiv`: canonical `R`-algebra equivalences for `[Unique ι]`, `Fin 2`, and `Fin 3` index types.

**Main results**

- `PaperLib.PiTensorProduct.mapAlgHom_id`, `PaperLib.PiTensorProduct.mapAlgHom_comp`, `PaperLib.PiTensorProduct.congrAlgEquiv_symm`, `PaperLib.PiTensorProduct.congrAlgEquiv_trans`, `PaperLib.AlgEquiv.piTensor_pow`, `PaperLib.AlgEquiv.piTensor_zpow`: functoriality and automorphism-group power laws.
- `PaperLib.PiTensorProduct.reindexAlgEquiv_comp_mapAlgHom`, `PaperLib.PiTensorProduct.permAlgEquiv_comp_piTensor`, `PaperLib.AlgEquiv.commute_permAlgEquiv_piTensor`, `PaperLib.PiTensorProduct.mulAlgHom_comp_piTensor`: naturality, `Equiv.Perm ι`-equivariance, and commutative multiplication bridges.
- `PaperLib.PiTensorProduct.uniqueAlgEquiv_comp_mapAlgHom`, `PaperLib.PiTensorProduct.finTwoAlgEquiv_comp_mapAlgHom`, `PaperLib.PiTensorProduct.finThreeAlgEquiv_comp_mapAlgHom`: naturality of low-arity bridges.
- `PaperLib.AlgEquiv.exists_nontrivial_piTensor_fin_two_ne_one`: non-vacuity witness exhibiting an automorphism `S : Polynomial ℤ ≃ₐ[ℤ] Polynomial ℤ` with `PaperLib.AlgEquiv.piTensor (Fin 2) S ≠ 1`.

**Literature-linked results**

- *theorem, close match* — Establishes theorems, characterizations, and instances for factorwise algebra homomorphisms, index-permutation equivariance, and low-arity algebra equivalences for indexed tensor products PiTensorProduct. (77 declarations; Bourbaki 1998; Lang 2002)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Product and Split-Base Tensor Decompositions of Weil Restrictions

`PaperLib.RingTheory.TensorProduct.WeilRestriction.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TensorProduct/WeilRestriction/Product.lean) · 43 public theorems · 10 definitions · 1,039 lines

This module establishes the finite coproduct universal property of indexed algebra tensor products `⨂[R] i, W i` in commutative `R`-algebras, the coordinate-swap algebra equivalence `PaperLib.Prod.braid`, joint contravariant-covariant functoriality of `WeilRestriction A B (B ⊗[A] D)` in `B` and `D`, the binary product base decomposition `WeilRestriction A (B₁ × B₂) ((B₁ × B₂) ⊗[A] D) ≃ₐ[A] WeilRestriction A B₁ (B₁ ⊗[A] D) ⊗[A] WeilRestriction A B₂ (B₂ ⊗[A] D)`, and the indexed tensor-power decomposition `WeilRestriction A B (B ⊗[A] D) ≃ₐ[A] ⨂[A] _ : ι, D` along a finite splitting `e : B ≃ₐ[A] (ι → A)` together with bijection reindexing and permutation equivariance, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.PiTensorProduct.algHomEquivPi`: finite coproduct universal equivalence `((⨂[R] i, W i) →ₐ[R] T) ≃ (∀ i, W i →ₐ[R] T)` for commutative `R`-algebras.
- `PaperLib.Prod.braid`: coordinate-swap `R`-algebra equivalence `(B₁ × B₂) ≃ₐ[R] B₂ × B₁`.
- `PaperLib.WeilRestriction.mapTensorHom`, `PaperLib.WeilRestriction.congrTensorHom`: contravariant-covariant functoriality of `WeilRestriction A B (B ⊗[A] D)` in `B` and `D`.
- `PaperLib.WeilRestriction.prodBaseTensorAlgEquiv`: binary product base decomposition of `WeilRestriction A (B₁ × B₂) ((B₁ × B₂) ⊗[A] D)`.
- `PaperLib.WeilRestriction.splitEvalAlgHom`, `PaperLib.WeilRestriction.splitBaseTensorAlgEquiv`: coordinate evaluations and scalar-extended split-base Weil restriction isomorphism.

**Main results**

- `PaperLib.PiTensorProduct.algHomEquivPi_apply`, `PaperLib.PiTensorProduct.algHomEquivPi_symm_comp_singleAlgHom`, `PaperLib.PiTensorProduct.algHomEquivPi_symm_singleAlgHom`, `PaperLib.PiTensorProduct.algHomEquivPi_comp`, `PaperLib.PiTensorProduct.algHomEquivPi_symm_def`, `PaperLib.PiTensorProduct.algHomEquivPi_symm_tprod`: evaluation, naturality, and pure-tensor formulas for `PaperLib.PiTensorProduct.algHomEquivPi`.
- `PaperLib.Prod.braid_def`, `PaperLib.Prod.braid_apply`, `PaperLib.Prod.braid_symm`, `PaperLib.Prod.fst_comp_braid`, `PaperLib.Prod.snd_comp_braid`: symmetry and projection laws for `PaperLib.Prod.braid`.
- `PaperLib.WeilRestriction.tensorHomEquiv_comp_mapTensorHom`, `PaperLib.WeilRestriction.mapTensorHom_id`, `PaperLib.WeilRestriction.mapTensorHom_comp`, `PaperLib.WeilRestriction.congrTensorHom_symm`, `PaperLib.WeilRestriction.congrTensorHom_refl`, `PaperLib.WeilRestriction.congrTensorHom_trans`: `T`-point characterization and functoriality for `mapTensorHom` and `congrTensorHom`.
- `PaperLib.WeilRestriction.prodBaseTensorAlgEquiv_def`, `PaperLib.WeilRestriction.tensorHomEquiv_comp_prodBaseTensorAlgEquiv`, `PaperLib.WeilRestriction.prodBaseTensorAlgEquiv_comp_mapTensorHom_fst`, `PaperLib.WeilRestriction.prodBaseTensorAlgEquiv_comp_mapTensorHom_snd`, `PaperLib.WeilRestriction.prodBaseTensorAlgEquiv_symm_comp_includeLeft`, `PaperLib.WeilRestriction.prodBaseTensorAlgEquiv_symm_comp_includeRight`, `PaperLib.WeilRestriction.comm_comp_prodBaseTensorAlgEquiv`, `PaperLib.WeilRestriction.prodBaseTensorAlgEquiv_naturality`: factor projections, braid symmetry, and naturality of `prodBaseTensorAlgEquiv`.
- `PaperLib.WeilRestriction.splitBaseTensorAlgEquiv_symm_def`, `PaperLib.WeilRestriction.tensorHomEquiv_comp_splitBaseTensorAlgEquiv`, `PaperLib.WeilRestriction.splitBaseTensorAlgEquiv_symm_singleAlgHom`, `PaperLib.WeilRestriction.splitBaseTensorAlgEquiv_naturality`, `PaperLib.WeilRestriction.splitBaseTensorAlgEquiv_symm_tprod`, `PaperLib.WeilRestriction.reindexAlgEquiv_comp_splitBaseTensorAlgEquiv`, `PaperLib.WeilRestriction.permAlgEquiv_comp_splitBaseTensorAlgEquiv`: naturality, pure-tensor inverse formula, and reindexing/permutation equivariance for `splitBaseTensorAlgEquiv`.
- `PaperLib.WeilRestriction.nontrivial_weilRestriction_prod_polynomial_int`, `PaperLib.WeilRestriction.nontrivial_tensor_weilRestriction_int_polynomial`, `PaperLib.WeilRestriction.prodBraidAlgEquiv_polynomial_int_ne_one`, `PaperLib.WeilRestriction.nontrivial_weilRestriction_fin_two_polynomial_int`, `PaperLib.WeilRestriction.splitPermAlgEquiv_swap_fin_two_ne_one`: concrete `[Nontrivial]` and non-identity coordinate-swap/permutation witnesses over `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Naturality, braid compatibility, and reindexing/permutation equivariance of binary and finite split-base Weil restriction decompositions. (5 declarations; Bosch, Lütkebohmert & Raynaud 1990; Milne 2017; Nicaise & Sebag 2007)

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Nicaise & Sebag 2007](https://doi.org/10.1016/j.jalgebra.2007.11.006), *Motivic Serre invariants and Weil restriction*


### Linear and Algebraic Braid and Yang–Baxter Operators on Tensor Products

`PaperLib.RingTheory.TensorProduct.YangBaxter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TensorProduct/YangBaxter.lean) · 75 public theorems · 10 definitions · 1,282 lines

This module develops the unified theory of linear and algebraic braid and Yang–Baxter operators on tensor squares $V \otimes_R V$ over a commutative semiring $R$, together with separation witnesses and right module-coalgebra witnesses. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.LinearMap.ybLeft`, `PaperLib.LinearMap.ybRight`, `PaperLib.LinearMap.yb13`: partial $(1, 2)$-, $(2, 3)$-, and $(1, 3)$-leg extensions of linear endomorphisms of `V ⊗[R] V` to `V ⊗[R] (V ⊗[R] V)`.
- `PaperLib.LinearMap.IsBraidOperator`, `PaperLib.LinearMap.IsYangBaxter`: linear braid and quantum Yang–Baxter predicates on `V ⊗[R] V →ₗ[R] V ⊗[R] V`.
- `PaperLib.AlgHom.IsYangBaxter`, `PaperLib.AlgHom.IsBraided`: algebraic quantum Yang–Baxter and braid predicates on `V ⊗[R] V →ₐ[R] V ⊗[R] V`.

**Main results**

- `PaperLib.LinearMap.isBraidOperator_swap_comp_iff_isYangBaxter`, `PaperLib.LinearMap.isYangBaxter_swap_comp_iff_isBraidOperator`, `PaperLib.LinearEquiv.isBraidOperator_symm_iff`, `PaperLib.LinearEquiv.isYangBaxter_symm_iff`, `PaperLib.LinearMap.isBraidOperator_congr_iff`, `PaperLib.LinearMap.isYangBaxter_congr_iff`, `PaperLib.LinearMap.isYangBaxter_tensorProduct_map_self`.
- `PaperLib.AlgHom.toLinearMap_leg12`, `PaperLib.AlgHom.toLinearMap_leg23`, `PaperLib.AlgHom.toLinearMap_leg13`, `PaperLib.AlgHom.isYangBaxter_iff_toLinearMap`, `PaperLib.AlgHom.isBraided_iff_toLinearMap`.
- `PaperLib.AlgHom.isBraided_comm_comp_iff_isYangBaxter`, `PaperLib.AlgHom.isYangBaxter_comm_comp_iff_isBraided`, `PaperLib.AlgEquiv.isYangBaxter_symm_iff`, `PaperLib.AlgEquiv.isBraided_symm_iff`, `PaperLib.AlgHom.isYangBaxter_congr_iff`, `PaperLib.AlgHom.isBraided_congr_iff`, `PaperLib.AlgHom.isYangBaxter_map_self`, `PaperLib.AlgHom.isBraided_comm_comp_map_self`.
- `PaperLib.LinearMap.exists_isYangBaxter_and_not_isBraidOperator_prod`, `PaperLib.LinearMap.exists_isBraidOperator_and_not_isYangBaxter_prod`, `PaperLib.AlgHom.exists_nontrivial_isYangBaxter_and_not_isBraided`, `PaperLib.AlgHom.exists_nontrivial_isBraided_and_not_isYangBaxter`.
- `PaperLib.Bialgebra.RightReg.isRightModuleCoalgebra_sweedlerFour`, `PaperLib.Bialgebra.TensorRightModule.isRightModuleCoalgebra_permFinThree`, `PaperLib.Bialgebra.TensorRightModule.not_isActionComulCompatible_sweedlerFour`.

**Literature-linked results**

- *theorem, close match* — Establishes linear and algebraic braid and Yang–Baxter characterizations, linear-to-algebraic bridges, flip-composition equivalence, closure properties, separation witnesses, and module-coalgebra witnesses. (75 declarations; Jimbo 1985; Kassel 1995; Kulish, Reshetikhin & Sklyanin 1981; Etingof, Schedler & Soloviev 1999)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Jimbo 1985](https://doi.org/10.1007/bf00704588), *A q-difference analogue of U(g) and the Yang-Baxter equation*; [Kulish, Reshetikhin & Sklyanin 1981](https://doi.org/10.1007/bf02285311), *Yang-Baxter equation and representation theory: I*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*


