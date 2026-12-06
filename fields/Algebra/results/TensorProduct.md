# Tensor Product

Area `PaperLib.Algebra.TensorProduct` of DeepMind's PaperLib: 9 modules, 449 public theorems, 90 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange` | 62 | Symmetric Monoidal Coherence, Opposite Algebras, and Common Overfields in Base Change |
| `ComodTwistedTensInterop/ComoduleAlgebraTwistedTensorProductBridge` | 39 | Comodule Algebras and Twisted Tensor Products |
| `DiagGroupPartialActInterop/PartialBialgebraBridge` | 79 | Diagonalizable Group Algebras and Partial Bialgebra Action Bridge |
| `GaloisDescent` | 34 | Galois Descent of Linear Maps, Algebra Equivalences, Subalgebras, and Ideals |
| `Module` | 67 | Modules Over Tensor-Product Algebras, Intertwiner Equivalences, and Pure-Tensor Calculus |
| `QuantumSixJInterop/ClebschGordanBridge` | 64 | Bridge Between $U_q(\mathfrak{sl}_2)$ Clebsch--Gordan Recoupling and $U_q(\mathfrak{gl}_2)$ Tensor |
| `Quotient` | 67 | Noncommutative Two-Sided Tensor Ideals and Quotient Algebras |
| `Subring` | 13 | Factorwise Product Actions, Bigalois Invariants, and Subring Tensor Squares |
| `Twisted` | 24 | Twisted Tensor Products of Associative Algebras |

### Symmetric Monoidal Coherence, Opposite Algebras, and Common Overfields in Base Change

`PaperLib.Algebra.TensorProduct.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TensorProduct/BaseChange.lean) · 62 public theorems · 5 definitions · 855 lines

This module extends `TauCeti.Algebra.TensorProduct.BaseChange` and `TauCeti.Algebra.TensorProduct.CommonOverfield` to establish the strong symmetric monoidal coherence of noncommutative scalar extension `A ↦ L ⊗[K] A`, an explicit `L`-linear section and surjectivity (contrasted with non-injectivity over higher-rank bases) for the scalar multiplication homomorphism `TauCeti.Algebra.mulBaseChange`, simultaneous compatibility of scalar extension with opposite algebras across binary tensor products and scalar towers, three-stage scalar-tower associativity, and symmetric embeddings together with descent of nontriviality, reducedness, and absence of zero divisors from a common overfield of two field extensions.

**Main definitions**

- `PaperLib.Algebra.mulBaseChangeSection`: the canonical `L`-linear section `L ⊗[K] (A ⊗[K] B) →ₗ[L] (L ⊗[K] A) ⊗[K] (L ⊗[K] B)` of `TauCeti.Algebra.mulBaseChange`.
- `PaperLib.Algebra.TensorProduct.CommonOverfield.left`: the canonical `k`-algebra embedding of the first field extension `K` into the common overfield `d.Ω`.
- `PaperLib.Algebra.TensorProduct.CommonOverfield.leftMap`, `PaperLib.Algebra.TensorProduct.CommonOverfield.leftScalarMap`, and `PaperLib.Algebra.TensorProduct.CommonOverfield.rightScalarMap`: left- and right-factor scalar extensions along the embeddings of `K` and `L` into `d.Ω`.

**Main results**

- `PaperLib.Algebra.TensorProduct.map_comp_baseChangeTensorAlgEquiv` and `PaperLib.Algebra.TensorProduct.baseChangeTensorAlgEquiv_trans_congr`: naturality of `baseChangeTensorAlgEquiv` along pairs of `K`-algebra homomorphisms and equivalences.
- `PaperLib.Algebra.TensorProduct.comm_comp_baseChangeTensorAlgEquiv` and `PaperLib.Algebra.TensorProduct.baseChangeTensorAlgEquiv_trans_comm`: braiding coherence of `baseChangeTensorAlgEquiv`.
- `PaperLib.Algebra.TensorProduct.lid_comp_map_rid_comp_baseChangeTensorAlgEquiv`, `PaperLib.Algebra.TensorProduct.baseChangeTensorAlgEquiv_trans_congr_rid_trans_lid`, `PaperLib.Algebra.TensorProduct.rid_comp_map_rid_comp_baseChangeTensorAlgEquiv`, and `PaperLib.Algebra.TensorProduct.baseChangeTensorAlgEquiv_trans_congr_refl_rid_trans_rid`: left and right unitor coherences of `baseChangeTensorAlgEquiv`.
- `PaperLib.Algebra.TensorProduct.assoc_comp_baseChangeTensorAlgEquiv` and `PaperLib.Algebra.TensorProduct.baseChangeTensorAlgEquiv_trans_assoc`: monoidal associator coherence of `baseChangeTensorAlgEquiv`.
- `PaperLib.Algebra.baseChangeTensorAlgEquiv_comp_mulBaseChange`, `PaperLib.Algebra.mulBaseChange_mulBaseChangeSection`, `PaperLib.Algebra.mulBaseChange_surjective`, `PaperLib.Algebra.map_comm_comp_mulBaseChange`, `PaperLib.Algebra.mulBaseChange_comm_apply`, `PaperLib.Algebra.mulBaseChange_self_bijective`, `PaperLib.Algebra.mulBaseChange_rat_matrix_bijective`, `PaperLib.Algebra.mulBaseChange_ratProd_matrix_surjective`, and `PaperLib.Algebra.not_injective_mulBaseChange_ratProd_matrix`: section, surjectivity, braiding, self-bijectivity, and `2 × 2` rational matrix non-injectivity results for `mulBaseChange`.
- `PaperLib.Algebra.TensorProduct.op_map_comp_baseChangeOpAlgEquiv`, `PaperLib.Algebra.TensorProduct.baseChangeOpAlgEquiv_trans_op_congr`, `PaperLib.Algebra.TensorProduct.congr_opAlgEquiv_trans_baseChangeOpAlgEquiv`, `PaperLib.Algebra.TensorProduct.baseChangeOpAlgEquiv_tensor`, `PaperLib.Algebra.TensorProduct.baseChangeOpAlgEquiv_tensor_toAlgHom`, `PaperLib.Algebra.TensorProduct.baseChangeTowerAlgEquiv_op`, and `PaperLib.Algebra.TensorProduct.baseChangeTowerAlgEquiv_op_toAlgHom`: opposite-algebra functoriality, tensor-opposite coherence, and tower-opposite coherence.
- `PaperLib.Algebra.TensorProduct.map_comp_baseChangeTowerAlgEquiv`, `PaperLib.Algebra.TensorProduct.baseChangeTowerAlgEquiv_trans_congr`, `PaperLib.Algebra.TensorProduct.map_comp_baseChangeTowerRightAlgEquiv_toRingHom`, `PaperLib.Algebra.TensorProduct.baseChangeTowerAlgEquiv_comp_map_baseChangeTowerAlgEquiv`, and `PaperLib.Algebra.TensorProduct.congr_baseChangeTowerAlgEquiv_trans_baseChangeTowerAlgEquiv`: tower naturality and three-stage scalar-tower associativity.
- `PaperLib.Algebra.TensorProduct.CommonOverfield.leftMap_injective`, `PaperLib.Algebra.TensorProduct.CommonOverfield.leftScalarMap_injective`, `PaperLib.Algebra.TensorProduct.CommonOverfield.rightScalarMap_injective`, `PaperLib.Algebra.TensorProduct.CommonOverfield.nontrivial_left_iff`, `PaperLib.Algebra.TensorProduct.CommonOverfield.nontrivial_right_iff`, `PaperLib.Algebra.TensorProduct.CommonOverfield.nontrivial_left_iff_right`, `PaperLib.Algebra.TensorProduct.nontrivial_iff_nontrivial_of_field`, `PaperLib.Algebra.TensorProduct.CommonOverfield.isReduced_left`, `PaperLib.Algebra.TensorProduct.CommonOverfield.isReduced_right`, `PaperLib.Algebra.TensorProduct.CommonOverfield.noZeroDivisors_left`, and `PaperLib.Algebra.TensorProduct.CommonOverfield.noZeroDivisors_right`: injectivity of scalar extensions and descent of nontriviality, reducedness, and absence of zero divisors.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*


### Comodule Algebras and Twisted Tensor Products

`PaperLib.Algebra.TensorProduct.ComodTwistedTensInterop.ComoduleAlgebraTwistedTensorProductBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TensorProduct/ComodTwistedTensInterop/ComoduleAlgebraTwistedTensorProductBridge.lean) · 39 public theorems · 16 definitions · 1,311 lines

Given a $k$-bialgebra $H$, two right $H$-comodule algebras $A$ and $B$, and a twisting map $R : B \otimes_k A \to A \otimes_k B$, the diagonal tensor coaction $\rho_{A \otimes B} = (\mathrm{id}_{A \otimes B} \otimes \mu_H) \circ (\mathrm{id}_A \otimes \tau_{H, B} \otimes \mathrm{id}_H) \circ (\rho_A \otimes \rho_B)$ conjugates across `Algebra.TwistedTensorProduct.toTensorLinearEquiv` to a right $H$-comodule structure `twistedTensorComodule` on $A \otimes_R B$ for every twisting map $R$.

**Main declarations**

- `Algebra.HopfIdealComodTwistInterop.IsEquivariantTwistingMap`: predicate asserting that a twisting map $R : B \otimes_k A \to A \otimes_k B$ commutes with the diagonal $H$-coactions.
- `Algebra.HopfIdealComodTwistInterop.twistedTensorCoact`, `Algebra.HopfIdealComodTwistInterop.twistedTensorComodule`: the right $H$-comodule structure on $A \otimes_R B$ for an arbitrary twisting map $R$.
- `Algebra.HopfIdealComodTwistInterop.comoduleAlgebra_twistedTensor_coactCompat`: exact equivalence between multiplicativity of `twistedTensorComodule` and equivariance of $R$.
- `Algebra.HopfIdealComodTwistInterop.twistedTensorComoduleAlgebra`: the right $H$-comodule algebra structure on $A \otimes_R B$ for an equivariant twisting map $R$, together with equivariant factor inclusions, universal lift, flip isomorphism, and coinvariant compatibility.
- `Algebra.HopfIdealComodTwistInterop.exists_noncomm_equivariantTwistedTensor_coinvariant`, `Algebra.HopfIdealComodTwistInterop.exists_not_equivariant_flip_twistedTensor`: concrete positive and negative sharpness witnesses.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Čap, Schichl & Vanžura 1995](https://doi.org/10.1080/00927879508825496), *On twisted tensor products of algebras*


### Diagonalizable Group Algebras and Partial Bialgebra Action Bridge

`PaperLib.Algebra.TensorProduct.DiagGroupPartialActInterop.PartialBialgebraBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TensorProduct/DiagGroupPartialActInterop/PartialBialgebraBridge.lean) · 79 public theorems · 18 definitions · 1,346 lines

This module bridges partial bialgebra actions (`Bialgebra.IsPartialAction`, `Bialgebra.IsSymmetricPartialAction`, `Bialgebra.IsGlobalAction`) with diagonalizable group algebras `MonoidAlgebra R G`, the character functor of points `TauCeti.DiagonalizableGroup`, and central idempotent corners `IsIdempotentElem.Corner`. All definitions and proofs use only standard Lean axioms.

**Main declarations**

- `partialActComp_diagGroupAlgebra_simp`, `isPartialAction_diagGroupAlgebra_iff`, `isSymmetricPartialAction_diagGroupAlgebra_iff`, `isGlobalAction_diagGroupAlgebra_iff`: contraction formulas and basis characterizations on `MonoidAlgebra R G`.
- `diagGroupPartialActionOfFamily`, `diagGroupGlobalActionOfMulSemiringAction`, `baseChangePartialAction`: canonical action constructors and tensor base change `B ⊗[R] A`.
- `restrictToCentralIdempotentCorner`, `isSymmetricPartialAction_restrictToCentralIdempotentCorner`, `isGlobalAction_restrictToCentralIdempotentCorner_iff`: global-to-partial restriction along central idempotents `he : IsIdempotentElem e` (`IsMulCentral e`).
- `point_one_eq_counit`, `trivialAction_diagGroup_eq_point_one`, `charPointBaseChangeAlgEquiv`, `charPointAlgEquiv`, `charPointGlobalAction`, `charPointPartialAction`, `charPoint_partialAction_idempotent`: character-point winding automorphisms and partial actions on central idempotent corners.
- `finiteCyclicDiagGroup_partialAct_witness`: nontrivial rational witness over `Multiplicative (ZMod 2)` separating symmetric partial actions on corners from global actions.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups: The Theory of Group Schemes of Finite Type over a Field*; [Caenepeel & Janssen 2008](https://doi.org/10.1080/00927870802110334), *Partial (Co)Actions of Hopf Algebras and Partial Hopf-Galois Theory*


### Galois Descent of Linear Maps, Algebra Equivalences, Subalgebras, and Ideals

`PaperLib.Algebra.TensorProduct.GaloisDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TensorProduct/GaloisDescent.lean) · 34 public theorems · 4 definitions · 868 lines

This module extends `TauCeti.Algebra.TensorProduct.Galois` and `TauCeti.Algebra.TensorProduct.Ideal` unconditionally under standard Lean axioms to develop Galois descent for linear maps, algebra morphisms, algebra equivalences, subalgebras, and left as well as two-sided ideals over arbitrary (not necessarily finite) Galois extensions `L / k`:

1. **Galois descent of linear maps, algebra morphisms, and algebra equivalences**: over a Galois extension `L / k`, equivariant `L`-linear maps `T : L ⊗[k] V →ₗ[L] L ⊗[k] W` descend uniquely to `k`-linear maps `PaperLib.LinearMap.galoisDescend T hT : V →ₗ[k] W`, functorially in identities and composition, and faithfully reflecting injectivity, surjectivity, and bijectivity via faithful flatness of `L / k`. Equivariant `L`-algebra morphisms `F : L ⊗[k] A →ₐ[L] L ⊗[k] B` likewise respect identities, composition, and base change over semiring algebras and reflect injectivity, surjectivity, and bijectivity over ring algebras. Equivariant `L`-algebra equivalences `E : L ⊗[k] A ≃ₐ[L] L ⊗[k] B` have automatically equivariant inverses and descend uniquely to `PaperLib.AlgEquiv.galoisDescend E hE : A ≃ₐ[k] B` without commutativity assumptions on `A` or `B`.
2. **Galois descent of subalgebras, left ideals, and two-sided ideals**: for any associative unital `k`-algebra `A` whose underlying additive monoid is a ring (not necessarily commutative), an `L`-subalgebra `S ≤ L ⊗[k] A` is of the form `C.baseChange L` for a unique `k`-subalgebra `C ≤ A` if and only if `S` is Galois-stable. Similarly, `Ideal.rightTensorIdeal k L` is split-injective via preimage along `includeRight`, a left ideal `J : Ideal (L ⊗[k] A)` arises as `I.rightTensorIdeal k L` for a unique left ideal `I : Ideal A` if and only if `J` is Galois-stable, and two-sidedness is both preserved and reflected under Galois descent.
3. **Sharpness over quadratic finite fields**: over `GaloisField 2 2 / ZMod 2`, there exists an explicit proper nontrivial `1`-dimensional subspace that is not Galois-stable and therefore fails to descend.

**Main definitions**

- `PaperLib.LinearMap.galoisDescend`: Galois descent of a Galois-equivariant `L`-linear map `L ⊗[k] V →ₗ[L] L ⊗[k] W` to a `k`-linear map `V →ₗ[k] W`.
- `PaperLib.AlgEquiv.galoisDescend`: Galois descent of a Galois-equivariant `L`-algebra equivalence `L ⊗[k] A ≃ₐ[L] L ⊗[k] B` to a `k`-algebra equivalence `A ≃ₐ[k] B`.

**Main results**

- `PaperLib.LinearMap.galoisDescend_def`, `PaperLib.LinearMap.one_tmul_galoisDescend`, `PaperLib.LinearMap.baseChange_galoisDescend`, `PaperLib.LinearMap.existsUnique_baseChange_eq_iff`, `PaperLib.LinearMap.galoisDescend_id`, `PaperLib.LinearMap.galoisDescend_comp`, `PaperLib.LinearMap.galoisDescend_baseChange`, `PaperLib.LinearMap.galoisDescend_injective_iff`, `PaperLib.LinearMap.galoisDescend_surjective_iff`, `PaperLib.LinearMap.galoisDescend_bijective_iff`: Galois descent, functoriality, and faithfulness for `L`-linear maps.
- `PaperLib.AlgHom.galoisDescend_id`, `PaperLib.AlgHom.galoisDescend_comp`, `PaperLib.AlgHom.galoisDescend_map`, `PaperLib.AlgHom.galoisDescend_injective_iff`, `PaperLib.AlgHom.galoisDescend_surjective_iff`, `PaperLib.AlgHom.galoisDescend_bijective_iff`: functoriality and exactness reflection for `AlgHom.galoisDescend`.
- `PaperLib.AlgEquiv.symm_map_eq`, `PaperLib.AlgEquiv.galoisDescend_def`, `PaperLib.AlgEquiv.toAlgHom_galoisDescend`, `PaperLib.AlgEquiv.one_tmul_galoisDescend`, `PaperLib.AlgEquiv.congr_galoisDescend`, `PaperLib.AlgEquiv.symm_galoisDescend`, `PaperLib.AlgEquiv.galoisDescend_refl`, `PaperLib.AlgEquiv.galoisDescend_trans`, `PaperLib.AlgEquiv.galoisDescend_congr`, `PaperLib.AlgEquiv.existsUnique_congr_eq_iff`: Galois descent for `L`-algebra equivalences.
- `PaperLib.Subalgebra.baseChange_comap_eq_of_forall_map_mem`, `PaperLib.Subalgebra.existsUnique_baseChange_eq_iff_forall_map_mem`: Galois descent of subalgebras.
- `PaperLib.Ideal.comap_includeRight_rightTensorIdeal`, `PaperLib.Ideal.rightTensorIdeal_injective`, `PaperLib.Ideal.rightTensorIdeal_comap_eq_of_forall_map_mem`, `PaperLib.Ideal.existsUnique_rightTensorIdeal_eq_iff`, `PaperLib.Ideal.isTwoSided_comap_includeRight_iff`: Galois descent of left and two-sided ideals.
- `PaperLib.GaloisDescent.exists_galoisField_not_exists_baseChange_eq`: explicit non-Galois-stable `1`-dimensional subspace over `GaloisField 2 2 / ZMod 2` failing to descend.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups: The Theory of Group Schemes of Finite Type over a Field*


### Modules Over Tensor-Product Algebras, Intertwiner Equivalences, and Pure-Tensor Calculus

`PaperLib.Algebra.TensorProduct.Module` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TensorProduct/Module.lean) · 67 public theorems · 10 definitions · 972 lines

This module extends `TauCeti.Algebra.TensorProduct.Module`, `TauCeti.Algebra.TensorProduct.Mul`, and `TauCeti.Algebra.TensorProduct.MapLinear`, and bridges them with Mathlib's `TensorProduct.Algebra.module`:

1. **Round-trip bijection between `Module (A ⊗[k] B) M` and commuting factor actions**: compatibility of `TensorProduct.Algebra.module` with the ground scalar action (`TensorProduct.Algebra.isScalarTower`), exact recovery of both factor actions under `TauCeti.Algebra.TensorProduct.moduleLeft` and `TauCeti.Algebra.TensorProduct.moduleRight`, exact reassembly of any `k`-compatible `(A ⊗[k] B)`-module from its factor restrictions, and the bundled equivalence `TauCeti.Algebra.TensorProduct.moduleFactorsEquiv`.
2. **Intertwiner equivalences, factor-invariant submodule lattice, and external tensor pairs**: functoriality and additive structure of `TauCeti.Algebra.TensorProduct.linearMapOfFactors`, automatic factor-equivariance of inverse linear equivalences and upgrade to `TauCeti.Algebra.TensorProduct.linearEquivOfFactors`, the submodule lattice order isomorphism `TauCeti.Algebra.TensorProduct.submoduleOrderIsoFactors`, and `(A ⊗[R] B)`-module and intertwiner functoriality on `M ⊗[R] N` (`TauCeti.BialgebraModule.tensorPairModule`, `TauCeti.BialgebraModule.tensorPairMap`, `TauCeti.BialgebraModule.tensorPairCongr`).
3. **Pure-tensor commutators, Koszul double-anticommutation, basis coordinates, and slicing**: characteristic-free commutator and anticommutator identities for pure tensors in `A ⊗[K] B`, Koszul double-anticommutation (`Algebra.TensorProduct.commute_tmul_of_anticommute`), left basis coordinate multiplication and coordinatewise commutation criteria for `a ⊗ₜ 1`, linear functional slicing after `Algebra.TensorProduct.map`, and concrete `2 × 2` integer matrix witnesses demonstrating genuine noncommutative Koszul sign cancellation.

**Main declarations**

- `TensorProduct.Algebra.isScalarTower`: scalar-tower compatibility `IsScalarTower k (A ⊗[k] B) M` for `TensorProduct.Algebra.module`.
- `TauCeti.Algebra.TensorProduct.moduleLeft_tensorProductAlgebraModule`, `TauCeti.Algebra.TensorProduct.moduleRight_tensorProductAlgebraModule`, `TauCeti.Algebra.TensorProduct.tensorProductAlgebraModule_moduleLeft_moduleRight`, `TauCeti.Algebra.TensorProduct.moduleFactorsEquiv`: mutually inverse bijection between `k`-compatible `Module (A ⊗[k] B) M` structures and commuting `A`- and `B`-module structures.
- `TauCeti.Algebra.TensorProduct.linearEquivOfFactors`: upgrades a `k`-linear equivalence equivariant for both factor inclusions to an `(A ⊗[k] B)`-linear equivalence.
- `TauCeti.Algebra.TensorProduct.submoduleOfFactors`, `TauCeti.Algebra.TensorProduct.submoduleOrderIsoFactors`: order isomorphism between `(A ⊗[k] B)`-submodules and factor-invariant `k`-submodules.
- `TauCeti.BialgebraModule.tensorPairModule`, `TauCeti.BialgebraModule.tensorPairIsScalarTower`, `TauCeti.BialgebraModule.tensorPairMap`, `TauCeti.BialgebraModule.tensorPairCongr`: external tensor-pair `(A ⊗[R] B)`-module structure and functorial intertwiners on `M ⊗[R] N`.
- `Algebra.TensorProduct.tmul_mul_sub_mul_tmul`, `Algebra.TensorProduct.tmul_mul_add_mul_tmul`, `Algebra.TensorProduct.commute_tmul_of_anticommute`: pure-tensor commutator, anticommutator, and Koszul double-anticommutation law.
- `Algebra.TensorProduct.basis_repr_tmul_one_mul`, `Algebra.TensorProduct.commute_tmul_one_iff_basis_repr`: left basis coordinate formula and coordinatewise commutation criterion for `a ⊗ₜ 1`.
- `Algebra.TensorProduct.lid_rTensor_map`, `Algebra.TensorProduct.rid_lTensor_map`: linear functional slicing identities after `Algebra.TensorProduct.map`.
- `Algebra.TensorProduct.koszulMatrixLeft`, `Algebra.TensorProduct.koszulMatrixRight`, `Algebra.TensorProduct.exists_anticommute_not_commute_tmul_commute_matrix_int`: noncommutative `2 × 2` integer matrix witnesses for Koszul double-anticommutation.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Bridge Between $U_q(\mathfrak{sl}_2)$ Clebsch--Gordan Recoupling and $U_q(\mathfrak{gl}_2)$ Tensor

`PaperLib.Algebra.TensorProduct.QuantumSixJInterop.ClebschGordanBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TensorProduct/QuantumSixJInterop/ClebschGordanBridge.lean) · 64 public theorems · 8 definitions · 1,331 lines

Calculus

**Main declarations**

- `Algebra.QuantumSixJInterop.clebschGordanInclusion_weight_simp`, `Algebra.QuantumSixJInterop.clebschGordanLeftRight_recouplingEquiv`: weight-space action and triple-tensor recoupling coherence for `TauCeti.UqSl2`.
- `Algebra.QuantumSixJInterop.uqGl2_pMinus_idempotent_rankOne`, `Algebra.QuantumSixJInterop.uqGl2_leg1_leg2_tr12_compat`: rank-one projector structure of `pMinus` and two-leg / three-leg trace and embedding identities.
- `Algebra.QuantumSixJInterop.kroneckerAlgHom`, `Algebra.QuantumSixJInterop.koszulMatrixLeftRight_tensor_comm`, `Algebra.QuantumSixJInterop.koszulMatrixLeftRight_tensor_assoc`, `Algebra.QuantumSixJInterop.koszulMatrixLeftRight_threeLeg_comm`: Kronecker product algebra homomorphism and two-leg / three-leg Koszul commutation laws.
- `Algebra.QuantumSixJInterop.qAntisymmetrizer`, `Algebra.QuantumSixJInterop.spinHalfTensorEndEquiv`, `Algebra.QuantumSixJInterop.spinHalfTensorEndEquiv_singletProjector`, `Algebra.QuantumSixJInterop.spinHalfTensorEndEquiv_tripletProjector`, `Algebra.QuantumSixJInterop.spinHalfTensor_pMinus_singlet_bridge`, `Algebra.QuantumSixJInterop.spinHalfTensor_singlet_nondegenerate_witness`: exact identification of the spin-$1/2$ Clebsch--Gordan singlet and triplet projectors with `qAntisymmetrizer` and a concrete non-degenerate witness at $q = 2$.

**Sources**: [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Jantzen 1995](https://doi.org/10.1090/gsm/006), *Lectures on Quantum Groups*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*


### Noncommutative Two-Sided Tensor Ideals and Quotient Algebras

`PaperLib.Algebra.TensorProduct.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TensorProduct/Quotient.lean) · 67 public theorems · 12 definitions · 1,087 lines

This module extends `TauCeti.Algebra.TensorProduct.Ideal` (`Ideal.leftTensorIdeal` and `Ideal.rightTensorIdeal`) to noncommutative associative unital algebras over a commutative base:

1. **Boundary, span, flip, and two-sidedness laws**: preservation of `⊥`, `⊤`, `Ideal.span`, flip symmetry under `Algebra.TensorProduct.comm`, and preservation of `Ideal.IsTwoSided` without surjectivity over semiring algebras.
2. **Multiplicativity and retraction faithfulness**: ideal products, commutativity of extended two-sided ideals from disjoint factors, and `Ideal.comap` recovery and injectivity under unital `R`-linear retractions.
3. **Choice-free noncommutative quotient equivalences**: explicit `AlgEquiv`s for `(A ⧸ I) ⊗[R] B`, `A ⊗[R] (B ⧸ J)` (over `R` and compatible `S`), and `(A ⧸ I) ⊗[R] (B ⧸ J)` with flip symmetry.
4. **Matrix examples**: nontriviality of `(2)` and failure of two-sidedness for `PaperLib.Ideal.matrixColOneZeroIdeal` on `Matrix (Fin 2) (Fin 2) ℤ`.

**Main definitions**

- `PaperLib.Ideal.instIsTwoSidedLeftTensorIdeal`, `PaperLib.Ideal.instIsTwoSidedRightTensorIdeal`: scoped `IsTwoSided` instances for extended tensor ideals over noncommutative semiring algebras (activated by `open PaperLib`).
- `PaperLib.Algebra.TensorProduct.leftQuotientToAlgHom`, `PaperLib.Algebra.TensorProduct.leftQuotientInvAlgHom`, `PaperLib.Algebra.TensorProduct.leftQuotientAlgEquiv`, `PaperLib.Algebra.TensorProduct.rightQuotientScalarToAlgHom`, `PaperLib.Algebra.TensorProduct.rightQuotientScalarInvAlgHom`, `PaperLib.Algebra.TensorProduct.rightQuotientScalarAlgEquiv`, `PaperLib.Algebra.TensorProduct.rightQuotientAlgEquiv`, `PaperLib.Algebra.TensorProduct.twoSidedQuotientToAlgHom`, `PaperLib.Algebra.TensorProduct.twoSidedQuotientInvAlgHom`, `PaperLib.Algebra.TensorProduct.twoSidedQuotientAlgEquiv`: choice-free noncommutative quotient-tensor `AlgHom`s and `AlgEquiv`s.
- `PaperLib.Ideal.instIsTwoSidedSpanTwoMatrixInt`, `PaperLib.Ideal.matrixColOneZeroIdeal`: scoped `IsTwoSided` instance for `(2)` and left ideal of vanishing second column on `Matrix (Fin 2) (Fin 2) ℤ`.

**Main results**

- `PaperLib.Ideal.leftTensorIdeal_bot`, `PaperLib.Ideal.leftTensorIdeal_top`, `PaperLib.Ideal.rightTensorIdeal_bot`, `PaperLib.Ideal.rightTensorIdeal_top`, `PaperLib.Ideal.leftTensorIdeal_span`, `PaperLib.Ideal.rightTensorIdeal_span`: boundary and generator-span laws for extended tensor ideals.
- `PaperLib.Ideal.map_comm_leftTensorIdeal`, `PaperLib.Ideal.map_comm_rightTensorIdeal`, `PaperLib.Ideal.map_comm_leftTensorIdeal_sup_rightTensorIdeal`: flip symmetry along `Algebra.TensorProduct.comm`.
- `PaperLib.Ideal.leftTensorIdeal_mul`, `PaperLib.Ideal.rightTensorIdeal_mul`, `PaperLib.Ideal.leftTensorIdeal_mul_rightTensorIdeal_eq_span`, `PaperLib.Ideal.rightTensorIdeal_mul_leftTensorIdeal_eq_span`, `PaperLib.Ideal.leftTensorIdeal_mul_rightTensorIdeal_comm`, `PaperLib.Ideal.leftTensorIdeal_mul_rightTensorIdeal_le_inf`, `PaperLib.Ideal.rightTensorIdeal_mul_leftTensorIdeal_le_inf`: multiplicative homomorphicity and disjoint-factor commutativity.
- `PaperLib.Ideal.comap_includeLeft_leftTensorIdeal_of_apply_one_eq_one`, `PaperLib.Ideal.leftTensorIdeal_le_leftTensorIdeal_iff_of_apply_one_eq_one`, `PaperLib.Ideal.leftTensorIdeal_injective_of_apply_one_eq_one`, `PaperLib.Ideal.comap_includeRight_rightTensorIdeal_of_apply_one_eq_one`, `PaperLib.Ideal.rightTensorIdeal_le_rightTensorIdeal_iff_of_apply_one_eq_one`, `PaperLib.Ideal.rightTensorIdeal_injective_of_apply_one_eq_one`: faithfulness under unital `R`-linear retractions.
- `PaperLib.Algebra.TensorProduct.leftQuotientAlgEquiv_comm`, `PaperLib.Algebra.TensorProduct.twoSidedQuotientAlgEquiv_comm`: tensor-flip compatibility of quotient-tensor equivalences.
- `PaperLib.Ideal.bot_lt_leftTensorIdeal_span_two_matrix_int`, `PaperLib.Ideal.leftTensorIdeal_span_two_matrix_int_lt_top`, `PaperLib.Ideal.not_isTwoSided_matrixColOneZeroIdeal`, `PaperLib.Ideal.not_isTwoSided_leftTensorIdeal_matrixColOneZeroIdeal`: nontriviality and non-two-sidedness examples on `Matrix (Fin 2) (Fin 2) ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Factorwise Product Actions, Bigalois Invariants, and Subring Tensor Squares

`PaperLib.Algebra.TensorProduct.Subring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TensorProduct/Subring.lean) · 13 public theorems · 2 definitions · 344 lines

This module extends `TauCeti.Algebra.TensorProduct.MulSemiringAction`, `TauCeti.Algebra.TensorProduct.Galois`, and `TauCeti.Algebra.TensorProduct.Subring` to establish, unconditionally under standard Lean axioms:

1. **Factorwise product monoid actions**: compatibility of `Algebra.TensorProduct.prodMulSemiringAction` with the canonical factor inclusions `includeLeft` and `includeRight`, and equivariance under the tensor-product flip `Algebra.TensorProduct.comm`.
2. **Bigalois fixed subalgebra**: for arbitrary (possibly infinite) Galois extensions `L₁ / k` and `L₂ / k`, the tensors in `L₁ ⊗[k] L₂` fixed by every `Algebra.TensorProduct.congr σ τ` (`σ ∈ Gal(L₁/k)`, `τ ∈ Gal(L₂/k)`) are precisely the scalars from `k`.
3. **Integral tensor squares of subrings**: monotonicity of `Subring.tensorSquareRange R S` in `S`, surjectivity at `S = ⊤` over `R = ℤ`, flip invariance along `Algebra.TensorProduct.comm`, functorial pushforward under `Algebra.TensorProduct.map f f`, and strict properness witnesses for `ℤ[X] ≤ ℚ[X]` inside `ℚ[X] ⊗[ℚ] ℚ[X]`.

**Main definitions**

- `PaperLib.Subring.intPolySubring`: the subring `ℤ[X]` of integer-coefficient polynomials inside `ℚ[X]`.

**Main results**

- `PaperLib.Algebra.TensorProduct.prodMulSemiringAction_smul_includeLeft`, `PaperLib.Algebra.TensorProduct.prodMulSemiringAction_smul_includeRight`, `PaperLib.Algebra.TensorProduct.comm_prodMulSemiringAction_smul`: factorwise product monoid action laws on inclusions and under the tensor flip.
- `PaperLib.GaloisDescent.tensorProduct_forall_congr_eq_self_iff`: Bigalois fixed subalgebra characterization in `L₁ ⊗[k] L₂`.
- `PaperLib.Subring.tensorSquareRange_mono`, `PaperLib.Subring.tensorSquareRange_top_int`, `PaperLib.Subring.comm_comp_tensorSquareMap`, `PaperLib.Subring.comm_mem_tensorSquareRange_iff`, `PaperLib.Subring.map_tensorSquareRange`: structural laws for integral tensor squares of subrings.
- `PaperLib.Subring.intPolySubring_def`, `PaperLib.Subring.mem_intPolySubring_iff`, `PaperLib.Subring.bot_lt_tensorSquareRange_intPolySubring`, `PaperLib.Subring.tensorSquareRange_intPolySubring_lt_top`: membership characterization and strict intermediate tensor-square properness on `ℚ[X]`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Twisted Tensor Products of Associative Algebras

`PaperLib.Algebra.TensorProduct.Twisted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TensorProduct/Twisted.lean) · 24 public theorems · 15 definitions · 713 lines

Given associative unital $k$-algebras $A$ and $B$ over a commutative semiring $k$, a $k$-linear map $R : B \otimes_k A \to A \otimes_k B$ is a **twisting map** (`Algebra.IsTwistingMap`) if it fixes both units and respects multiplication in both factors. Every twisting map equips $A \otimes_k B$ with an associative unital $k$-algebra structure (`Algebra.TwistedTensorProduct`), denoted $A \otimes_R B$, with multiplication $(a \otimes b)(a' \otimes b') = a a'_R \otimes b_R b'$.

**Main declarations**

- `Algebra.IsTwistingMap`: predicate characterizing twisting maps $R : B \otimes_k A \to A \otimes_k B$.
- `Algebra.TwistedTensorProduct.mulMap`: explicit $k$-linear multiplication map on $A \otimes_k B$.
- `Algebra.TwistedTensorProduct`: carrier structure of $A \otimes_R B$ with `Semiring`, `Ring`, and `Algebra k` instances.
- `Algebra.TwistedTensorProduct.includeLeft`, `Algebra.TwistedTensorProduct.includeRight`: canonical factor algebra homomorphisms into $A \otimes_R B$.
- `Algebra.TwistedTensorProduct.lift`, `Algebra.TwistedTensorProduct.liftEquiv`: universal property of $A \otimes_R B$.
- `Algebra.flip_isTwistingMap`, `Algebra.TwistedTensorProduct.flipAlgEquiv`: the tensor flip is a twisting map recovering the ordinary tensor product algebra $A \otimes_k B$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Čap, Schichl & Vanžura 1995](https://doi.org/10.1080/00927879508825496), *On twisted tensor products of algebras*


