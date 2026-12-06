# Brauer Group

Area `PaperLib.Algebra.BrauerGroup` of DeepMind's PaperLib: 12 modules, 419 public theorems, 122 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Azumaya` | 40 | Azumaya Algebras over Commutative Rings and Auslander-Goldman Ideal Theory |
| `Azumaya/BrauerCriteria` | 25 | Morita Characterization of Azumaya Brauer Equivalence and Field Vanishing |
| `Azumaya/Centralizer` | 41 | Commutant Duality, Double Centralizers, and Self-Centralizing Splitting for Azumaya Algebras |
| `Azumaya/Characterization` | 20 | Auslander–Goldman Characterization and Faithfully Flat Descent for Azumaya Algebras |
| `Azumaya/RosenbergZelinsky` | 43 | The Rosenberg–Zelinsky Exact Sequence and Projective Skolem–Noether Theory |
| `AzumayaBrauer` | 47 | The Azumaya-Auslander-Goldman Brauer Group of a Commutative Ring |
| `Involution` | 45 | Anti-Automorphisms, Involutions of the First Kind, and Brauer Two-Torsion |
| `Morita` | 35 | Morita Characterization of Brauer Equivalence and Division-Algebra Rigidity |
| `PrimaryDecomposition` | 28 | Canonical Primary Projections and Tensor-Product Decomposition of Brauer Groups |
| `PurelyInseparable` | 13 | Hochschild's Surjectivity Theorem for Purely Inseparable Brauer Restriction |
| `Relative` | 57 | Relative Brauer Groups, Cyclic Norm Isomorphism, and Corestriction--Restriction |
| `Torsion` | 25 | Torsion and Primary Brauer Subgroups, Coprime Base Change, and Kummer Comparison |

### Azumaya Algebras over Commutative Rings and Auslander-Goldman Ideal Theory

`PaperLib.Algebra.BrauerGroup.Azumaya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/Azumaya.lean) · 40 public theorems · 5 definitions · 812 lines

This module develops the foundational module-theoretic and ring-theoretic properties of Azumaya algebras over an arbitrary commutative ring `R`, following Auslander and Goldman.

**Main declarations**

- `Module.Projective.traceIdeal_eq_top`: `Module.traceIdeal R P = ⊤` for finitely generated, projective, faithful `P`.
- `Module.Projective.exists_finset_sum_dual_apply_eq_one`: finite dual decomposition `∑ i, φ i (p i) = 1` for finitely generated, projective, faithful `P`.
- `Module.Projective.faithfulSMul_dual`, `Module.Projective.faithfulSMul_baseChange`, `Module.Projective.faithfulSMul_tensorProduct`: permanence of `FaithfulSMul` under dualization, scalar extension, and tensor product.
- `Module.Projective.range_applyₗ_one_eq_top`, `Module.Projective.exists_linearMap_one_eq_one`, `Module.Projective.exists_comp_algebraLinearMap_eq_id`, `Module.Projective.exists_isCompl_range_algebraLinearMap`, `Module.Projective.comap_algebraMap_smul_top`: unit evaluation surjectivity, existence of `φ : A →ₗ[R] R` with `φ 1 = 1`, `R`-linear split injectivity and direct-summand complement for `Algebra.linearMap R A`, and contraction identity `(I • ⊤) ∩ R = I`.
- `IsAzumaya.isCentral`, `IsAzumaya.algebraMap_injective`, `IsAzumaya.range_algebraMap_eq_center`: unconditional centrality `Algebra.IsCentral R A`, injectivity of `algebraMap R A`, and `Set.range (algebraMap R A) = Subalgebra.center R A`.
- `IsAzumaya.idealToTwoSidedIdeal`, `IsAzumaya.twoSidedIdealToIdeal`, `IsAzumaya.idealOrderIso`: the Auslander-Goldman order isomorphism `Ideal R ≃o TwoSidedIdeal A`.
- `IsAzumaya.nontrivial_iff`, `IsAzumaya.isSimpleRing_iff_isField`: `Nontrivial A ↔ Nontrivial R` and unconditional `IsSimpleRing A ↔ IsField R`.
- `isAzumaya_iff_isCentral_and_isSimpleRing_and_finiteDimensional`: over a field `K`, Azumaya algebras coincide with finite-dimensional central simple `K`-algebras.
- `LinearMap.tensorProductEndAlgEquiv`, `LinearMap.endMulOppositeAlgEquivDualEnd`: bundled endomorphism algebra equivalences for finite projective modules (alongside re-exported `LinearMap.baseChangeEndAlgEquiv` from `PaperLib.LinearAlgebra.LinearMap.BaseChange` and `Module.endTensorEndAlgEquiv` from `PaperLib.RingTheory.Azumaya.Progenerator`).
- `IsAzumaya.mulOpposite`, `IsAzumaya.tensorProduct`, `IsAzumaya.baseChange`: closure properties of `IsAzumaya` (alongside re-exported `IsAzumaya.moduleEnd` from `PaperLib.RingTheory.Azumaya.Progenerator`).
- `isAzumaya_matrix_two_int`, `not_isAzumaya_dualNumber_int`: active positive and negative witnesses over `ℤ`.

**Literature-linked results**

- *theorem, close match* — Proves the trace-ideal generator theorem for finitely generated projective faithful modules, injectivity of the structure map, simplicity equivalence over fields, and the 2x2 integer matrix Azumaya witness. (6 declarations; Auslander & Goldman 1960; DeMeyer & Ingraham 1971; Gabber 1981)

**Sources**: [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras over Commutative Rings*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Swan 1968](https://doi.org/10.1007/bfb0080281), *Algebraic K-theory*; [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer group of a commutative ring*; [Artin 1969](https://doi.org/10.1016/0021-8693(69)90091-x), *On Azumaya algebras and finite dimensional representations of rings*; [Gabber 1981](https://doi.org/10.1007/bfb0090480), *Some theorems on Azumaya algebras*


### Morita Characterization of Azumaya Brauer Equivalence and Field Vanishing

`PaperLib.Algebra.BrauerGroup.Azumaya.BrauerCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/Azumaya/BrauerCriteria.lean) · 25 public theorems · 16 definitions · 1,177 lines

Following Auslander--Goldman (1960), Bass (1968), and Grothendieck (1968), this module establishes over any commutative ring `R` the sharp endomorphism triviality criterion, Morita stabilization `C ~_M C ⊗[R] Module.End R P`, the three-way Morita/endomorphism characterization of Azumaya Brauer equivalence, and field Brauer group vanishing contrasted with `AzumayaBrauerGroup ℝ`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.MoritaEquivalence.tensorProductModuleEnd`: explicit `R`-linear Morita equivalence between an `R`-algebra `C` and `C ⊗[R] Module.End R P` for a finitely generated, projective, faithful `R`-module `P`.
- `PaperLib.MoritaEquivalence.tensorProductModuleEndFunctorObjEquiv`: canonical `R`-linear identification of the forward functor on objects with `P ⊗[R] N`.
- `PaperLib.MoritaEquivalence.tensorProductModuleEndInverseEval`: canonical `R`-linear evaluation embedding of the inverse functor on objects into `P →ₗ[R] W`.

**Main results**

- `PaperLib.AzumayaBrauerGroup.mk_eq_one_iff_exists_algEquiv_moduleEnd`, `PaperLib.isAzumayaBrauerEquivalent_base_iff_exists_algEquiv_moduleEnd`: `[A]_Az = 1` iff `A ≃ₐ[R] Module.End R M` for a finitely generated, projective, faithful `R`-module `M`.
- `PaperLib.IsMoritaEquivalent.tensorProductModuleEnd`, `PaperLib.MoritaEquivalence.tensorProductModuleEndFunctorObjEquiv_map_apply`, `PaperLib.MoritaEquivalence.tensorProductModuleEndFunctorObjEquiv_tmul_smul`, `PaperLib.MoritaEquivalence.tensorProductModuleEndInverseEval_injective`, `PaperLib.MoritaEquivalence.mem_range_tensorProductModuleEndInverseEval_iff`, `PaperLib.MoritaEquivalence.tensorProductModuleEndInverseEval_end_apply`, `PaperLib.MoritaEquivalence.tensorProductModuleEndInverseEval_smul_apply`, `PaperLib.MoritaEquivalence.tensorProductModuleEndInverseEval_map_apply`, `PaperLib.MoritaEquivalence.tensorProductModuleEndInverseEval_unitIso_hom_app`, `PaperLib.MoritaEquivalence.tensorProductModuleEnd_counitIso_hom_app_symm_tmul`: Morita stabilization and evaluation API.
- `PaperLib.isAzumayaBrauerEquivalent_iff_exists_algEquiv_moduleEnd`, `PaperLib.isAzumayaBrauerEquivalent_iff_isMoritaEquivalent`, `PaperLib.IsAzumayaBrauerEquivalent.tfae`, `PaperLib.AzumayaBrauerGroup.mk_eq_mk_iff_isMoritaEquivalent`, `PaperLib.AzumayaBrauerGroup.mk_eq_one_iff_isMoritaEquivalent`, `PaperLib.AzumayaBrauerGroup.mk_eq_mk_tfae`: three-way equivalence of `IsAzumayaBrauerEquivalent A B`, `A ⊗[R] B.op ≃ₐ[R] Module.End R M`, and `IsMoritaEquivalent R A B`.
- `PaperLib.AzumayaBrauerGroup.subsingleton_of_isSepClosed`, `PaperLib.AzumayaBrauerGroup.subsingleton_of_isAlgClosed`, `PaperLib.AzumayaBrauerGroup.subsingleton_of_finite`, `PaperLib.AzumayaAlg.exists_algEquiv_moduleEnd_of_isSepClosed`, `PaperLib.AzumayaAlg.exists_algEquiv_moduleEnd_of_finite`: field Brauer group vanishing and endomorphism splitting over separably closed and finite fields.
- `PaperLib.AzumayaBrauerGroup.subsingleton_zmod_two`, `PaperLib.AzumayaBrauerGroup.nontrivial_real`: triviality over `ZMod 2` versus nontriviality over `ℝ`.

**Sources**: [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer group of a commutative ring*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras over Commutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Farb & Dennis 1993](https://doi.org/10.1007/978-1-4612-0889-1), *Noncommutative Algebra*


### Commutant Duality, Double Centralizers, and Self-Centralizing Splitting for Azumaya Algebras

`PaperLib.Algebra.BrauerGroup.Azumaya.Centralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/Azumaya/Centralizer.lean) · 41 public theorems · 14 definitions · 999 lines

Over an arbitrary commutative ring `R`, following Auslander--Goldman (1960), Rosenberg--Zelinsky (1961), Bass, and Grothendieck, this module establishes:

1. **Injectivity and commutant tensor duality**: every `f : B →ₐ[R] A` from an Azumaya `R`-algebra `B` into a faithful `R`-algebra `A` is injective; multiplication `b ⊗ₜ c ↦ f b * c` is an `R`-algebra isomorphism `B ⊗[R] C_A(f(B)) ≃ₐ[R] A`; when `A` is also Azumaya over `R`, `C_A(f(B))` is Azumaya over `R` and `C_A(C_A(f(B))) = f(B)` (and `C_A(C_A(B)) = B` for Azumaya subalgebras `B ≤ A`).
2. **Commutative subalgebra centralizers and splitting**: for a commutative subalgebra `S ≤ A` over which `A` is left projective (automatic when `S` is associative separable over `R`), `C_A(S)` is Azumaya over `S` with `(S ⊗[R] Aᵐᵒᵖ) ⊗[S] C_A(S) ≃ₐ[S] Module.End S A` and `C_A(C_A(S)) = S`, and `C_A(S) = S` iff `S ⊗[R] Aᵐᵒᵖ ≃ₐ[S] Module.End S A`, splitting `A` in `AzumayaBrauerGroup S`.
3. **Diagonal subalgebra witnesses**: `Matrix.diagonalSubalgebra R n` is commutative, associative separable over `R`, makes `Matrix (Fin n) (Fin n) R` projective, and equals its own centralizer, whereas for `2 ≤ n` and `[Nontrivial R]` the scalar subalgebra `⊥` has centralizer `⊤ ≠ ⊥`.

**Main declarations**

- `IsAzumaya.algHom_injective`, `IsAzumaya.mulCentralizerAlgHom`, `IsAzumaya.mulCentralizerAlgHom_bijective`, `IsAzumaya.tensorCentralizerAlgEquiv`, `IsAzumaya.centralizer_range`, `IsAzumaya.centralizer_range_includeRight`, `IsAzumaya.centralizer_centralizer_range`, `IsAzumaya.centralizer_range_includeLeft`, `IsAzumaya.subalgebra_centralizer`, `IsAzumaya.subalgebraTensorCentralizerAlgEquiv`, `IsAzumaya.centralizer_centralizer`
- `IsAzumaya.subalgebra_projective_of_isAssociativeSeparable`, `IsAzumaya.subalgebra_moduleFinite`, `IsAzumaya.subalgebra_faithfulSMul`, `IsAzumaya.subalgebra_isAzumaya_moduleEnd`, `IsAzumaya.subalgebraLeftEndAlgHom`, `IsAzumaya.subalgebraLeftEndAlgHom_injective`, `IsAzumaya.centralizerAlgEquivSubalgebraLeftEndCommutant`, `IsAzumaya.subalgebra_isAzumaya_centralizer`, `IsAzumaya.subalgebraLeftEndTensorCentralizerAlgEquiv`, `IsAzumaya.subalgebra_centralizer_centralizer`, `IsAzumaya.subalgebra_selfCentralizing_tfae`, `IsAzumaya.subalgebra_nonempty_algEquiv_end_op_iff`, `IsAzumaya.mk_baseChange_eq_one_of_centralizer_eq_self`
- `Matrix.diagonalSubalgebra`, `Matrix.diagonalSubalgebraAlgEquivPi`, `Matrix.instIsMulCommutativeDiagonalSubalgebra`, `Matrix.instIsAssociativeSeparableDiagonalSubalgebra`, `Matrix.instProjectiveDiagonalSubalgebraMatrix`, `Matrix.centralizer_diagonalSubalgebra_eq_self`, `Matrix.centralizer_bot_matrix_eq_top`, `Matrix.centralizer_bot_matrix_ne_bot`, `Matrix.centralizer_bot_matrix_fin_two_eq_top`, `Matrix.centralizer_bot_matrix_fin_two_ne_bot`

**Literature-linked results**

- *theorem, close match* — Proves Azumaya commutant tensor duality, the double centralizer theorem, Azumaya closure of centralizers of separable subalgebras, and self-centralizing splitting equivalence. (8 declarations; Auslander & Goldman 1960; Rosenberg & Zelinsky 1961; DeMeyer & Ingraham 1971)

**Sources**: [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras over Commutative Rings*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer group of a commutative ring*; [Rosenberg & Zelinsky 1961](https://doi.org/10.2140/pjm.1961.11.1109), *Automorphisms of separable algebras*


### Auslander–Goldman Characterization and Faithfully Flat Descent for Azumaya Algebras

`PaperLib.Algebra.BrauerGroup.Azumaya.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/Azumaya/Characterization.lean) · 20 public theorems · 6 definitions · 948 lines

This module proves the Auslander–Goldman characterization theorem and faithfully flat descent for Azumaya algebras (`IsAzumaya`) over an arbitrary commutative ring `R`, together with arithmetic localization witnesses over `ℤ` and `Localization.Away (2 : ℤ)` showing sharpness of faithfulness.

**Main results**

- `PaperLib.IsAzumaya.exists_isEnvelopingSeparabilityIdempotent`, `PaperLib.IsAzumaya.instIsAssociativeSeparable`: every Azumaya `R`-algebra is associative separable over `R`.
- `PaperLib.IsAzumaya.of_isCentral_of_isAssociativeSeparable`, `PaperLib.IsAzumaya.of_bijective_ofId_center_of_isAssociativeSeparable`, `PaperLib.isAzumaya_iff_isCentral_and_isAssociativeSeparable`, `PaperLib.isAzumaya_iff_bijective_ofId_center_and_isAssociativeSeparable`: separability and center characterizations of Azumaya `R`-algebras.
- `PaperLib.IsAzumaya.isCentral_and_isSimpleRing_baseChange_of_field`, `PaperLib.IsAzumaya.isCentral_and_isSimpleRing_baseChange_of_isMaximal`, `PaperLib.IsAzumaya.isCentral_and_isSimpleRing_residueField_of_primeSpectrum`, `PaperLib.IsAzumaya.of_forall_isMaximal_baseChange`, `PaperLib.isAzumaya_iff_forall_isMaximal_baseChange`, `PaperLib.IsAzumaya.of_forall_primeSpectrum_residueField`, `PaperLib.isAzumaya_iff_forall_primeSpectrum_residueField`, `PaperLib.IsAzumaya.auslanderGoldman_tfae`: maximal/prime residue-fiber characterizations and the four-way Auslander–Goldman `List.TFAE`.
- `PaperLib.IsAzumaya.of_faithfullyFlat_baseChange`, `PaperLib.isAzumaya_baseChange_iff_of_faithfullyFlat`: faithfully flat descent and base-change equivalence for Azumaya algebras.
- `PaperLib.QuaternionAlgebra.isAzumaya_localizationAway_two`, `PaperLib.Module.not_faithfullyFlat_int_localizationAway_two`, `PaperLib.QuaternionAlgebra.isAzumaya_baseChange_localizationAway_two`, `PaperLib.QuaternionAlgebra.localizationAway_two_descent_sharpness`: arithmetic witnesses over `ℤ[1/2]`.

**Sources**: [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras over Commutative Rings*; [Knus & Ojanguren 1974](https://doi.org/10.1007/bfb0057799), *Théorie de la Descente et Algèbres d'Azumaya*; [Ford 2017](https://doi.org/10.1090/gsm/183), *Separable Algebras*; [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer group of a commutative ring*; [Artin 1969](https://doi.org/10.1016/0021-8693(69)90091-x), *On Azumaya algebras and finite dimensional representations of rings*; [Janusz 1966](https://doi.org/10.1090/s0002-9947-1966-0210699-5), *Separable algebras over commutative rings*


### The Rosenberg–Zelinsky Exact Sequence and Projective Skolem–Noether Theory

`PaperLib.Algebra.BrauerGroup.Azumaya.RosenbergZelinsky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/Azumaya/RosenbergZelinsky.lean) · 43 public theorems · 19 definitions · 1,010 lines

For an `R`-algebra `A` over a commutative semiring `R`, each `σ : A ≃ₐ[R] A` determines its intertwining `R`-submodule `PaperLib.AlgEquiv.intertwiningSubmodule σ = {x : A | ∀ a : A, x * a = σ a * x}`. Over a commutative ring `R`, when `A` is Azumaya (`IsAzumaya R A`), Morita evaluation on the `σ`-twisted `A ⊗[R] Aᵐᵒᵖ`-module structure on `A` gives `A ⊗[R] PaperLib.AlgEquiv.intertwiningSubmodule σ ≃ₗ[R] A` (`a ⊗ₜ x ↦ a * x`), unconditional centrality gives `R ≃ₗ[R] PaperLib.AlgEquiv.intertwiningSubmodule (1 : A ≃ₐ[R] A)`, and faithful flatness of `A` makes multiplication an isomorphism `PaperLib.AlgEquiv.intertwiningSubmodule σ ⊗[R] PaperLib.AlgEquiv.intertwiningSubmodule τ ≃ₗ[R]` `PaperLib.AlgEquiv.intertwiningSubmodule (σ * τ)`, so each intertwining submodule is `Module.Invertible`. Hence `σ ∈ TauCeti.innerAlgAut R A` iff `PaperLib.AlgEquiv.intertwiningSubmodule σ ≃ₗ[R] R` (iff `Module.Free R _`), and `σ ↦ CommRing.Pic.mk R (PaperLib.AlgEquiv.intertwiningSubmodule σ)` defines `PaperLib.IsAzumaya.rosenbergZelinskyHom R A : (A ≃ₐ[R] A) →* CommRing.Pic R` with kernel `TauCeti.innerAlgAut R A`, inducing an embedding `PaperLib.IsAzumaya.outerRosenbergZelinskyHom R A : TauCeti.OuterAlgAut R A →* CommRing.Pic R`. When `CommRing.Pic R` vanishes, every `R`-algebra automorphism of `A` is inner; for `A = Module.End R P` (`P` finitely generated, projective, faithful), the image consists of `[L]` with `L ⊗[R] P ≃ₗ[R] P`; and over `ℤ[√-5]` with `I = Ideal.span {2, 1 + √-5}`, `Module.End (ℤ[√-5]) (ℤ[√-5] × I)` admits an outer automorphism of Rosenberg–Zelinsky class `[I] ≠ 1`.

**Main definitions**

- `PaperLib.AlgEquiv.intertwiningSubmodule`, `PaperLib.AlgEquiv.intertwiningMulLinearMap`
- `PaperLib.IsAzumaya.tensorIntertwiningEquiv`, `PaperLib.IsAzumaya.baseLinearEquivIntertwiningOne`, `PaperLib.IsAzumaya.intertwiningMulEquiv`, `PaperLib.IsAzumaya.rosenbergZelinskyHom`, `PaperLib.IsAzumaya.outerRosenbergZelinskyHom`
- `PaperLib.Zsqrtd.nonPrincipalIdealNegFive`

**Main results**

- `PaperLib.IsAzumaya.invertible_intertwiningSubmodule`, `PaperLib.IsAzumaya.mem_innerAlgAut_iff_nonempty_linearEquiv`, `PaperLib.IsAzumaya.mem_innerAlgAut_iff_free`, `PaperLib.IsAzumaya.ker_rosenbergZelinskyHom`, `PaperLib.IsAzumaya.mulExact_subtype_rosenbergZelinskyHom`, `PaperLib.IsAzumaya.outerRosenbergZelinskyHom_injective`
- `PaperLib.IsAzumaya.innerAlgAut_eq_top_of_subsingleton_pic`, `PaperLib.IsAzumaya.exists_unit_conj_of_subsingleton_pic`, `PaperLib.IsAzumaya.subsingleton_outerAlgAut_of_subsingleton_pic`, `PaperLib.IsAzumaya.innerAlgAut_eq_top_of_isLocalRing`, `PaperLib.IsAzumaya.exists_unit_conj_of_isLocalRing`, `PaperLib.IsAzumaya.innerAlgAut_eq_top_of_isGCDMonoid`, `PaperLib.IsAzumaya.exists_unit_conj_of_isGCDMonoid`
- `PaperLib.IsAzumaya.mem_range_rosenbergZelinskyHom_moduleEnd_iff_of_invertible`, `PaperLib.IsAzumaya.mem_range_rosenbergZelinskyHom_moduleEnd_iff`
- `PaperLib.Zsqrtd.pic_mk_nonPrincipalIdealNegFive_ne_one`, `PaperLib.Zsqrtd.not_free_nonPrincipalIdealNegFive`, `PaperLib.Zsqrtd.nonempty_tensor_self_nonPrincipalIdealNegFive`, `PaperLib.Zsqrtd.pic_mk_nonPrincipalIdealNegFive_sq`, `PaperLib.Zsqrtd.nonempty_tensor_prod_nonPrincipalIdealNegFive`, `PaperLib.Zsqrtd.isAzumaya_end_prod_nonPrincipalIdealNegFive`, `PaperLib.Zsqrtd.exists_outer_algAut_end_prod_nonPrincipalIdealNegFive`, `PaperLib.Zsqrtd.nontrivial_outerAlgAut_end_prod_nonPrincipalIdealNegFive`

**Sources**: [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras over Commutative Rings*; [Knus & Ojanguren 1974](https://doi.org/10.1007/bfb0057799), *Théorie de la Descente et Algèbres d'Azumaya*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Rosenberg & Zelinsky 1961](https://doi.org/10.2140/pjm.1961.11.1109), *Automorphisms of separable algebras*; [Ford 2017](https://doi.org/10.1090/gsm/183), *Separable Algebras*; [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer group of a commutative ring*


### The Azumaya-Auslander-Goldman Brauer Group of a Commutative Ring

`PaperLib.Algebra.BrauerGroup.AzumayaBrauer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/AzumayaBrauer.lean) · 47 public theorems · 21 definitions · 831 lines

Following Auslander and Goldman, this module constructs the Brauer group of an arbitrary commutative ring `R` from bundled Azumaya `R`-algebras modulo Morita-type endomorphism stabilization, proves its abelian group laws and scalar-extension functoriality, establishes the canonical group isomorphism with the classical Brauer group `BrauerGroup K` over any field `K`, and exhibits Hamilton's real quaternions `ℍ[ℝ]` as a nontrivial order-`2` generator over `ℝ`.

**Main declarations**

- `AzumayaAlg`: bundled Azumaya `R`-algebras (`AzumayaAlg.{u, v} R`), with constructors `AzumayaAlg.of`, `AzumayaAlg.base`, `AzumayaAlg.op`, `AzumayaAlg.tensorProduct`, `AzumayaAlg.baseChange`, `AzumayaAlg.moduleEnd`, and `AzumayaAlg.matrix`.
- `IsAzumayaBrauerEquivalent`: Azumaya Brauer equivalence `A ~_Az B` witnessed by finitely generated, projective, faithful `R`-modules `P, Q` and an `R`-algebra isomorphism `A ⊗[R] Module.End R P ≃ₐ[R] B ⊗[R] Module.End R Q`, together with `AzumayaAlg.brauerSetoid`.
- `AzumayaBrauerGroup`: the quotient of `AzumayaAlg.{u, u} R` by `IsAzumayaBrauerEquivalent`, equipped with `AzumayaBrauerGroup.mk`, `AzumayaBrauerGroup.inductionOn`, `AzumayaBrauerGroup.mk_eq_mk_iff`, and `CommGroup (AzumayaBrauerGroup R)`.
- `AzumayaBrauerGroup.mk_tensorProduct`, `AzumayaBrauerGroup.mk_base`, `AzumayaBrauerGroup.mk_op`, `AzumayaBrauerGroup.mk_tensorProduct_moduleEnd`, `AzumayaBrauerGroup.mk_moduleEnd`, `AzumayaBrauerGroup.mk_matrix`, `AzumayaBrauerGroup.mk_eq_one_iff`: group-law evaluations and triviality of projective endomorphism and matrix algebras.
- `AzumayaBrauerGroup.baseChange`, `AzumayaBrauerGroup.baseChange_mk`, `AzumayaBrauerGroup.baseChange_self`, `AzumayaBrauerGroup.baseChange_comp`: scalar-extension group homomorphism `AzumayaBrauerGroup R →* AzumayaBrauerGroup S` and functoriality laws.
- `AzumayaAlg.toCSA`, `AzumayaAlg.ofCSA`, `AzumayaAlg.equivCSA`, `isAzumayaBrauerEquivalent_iff_isBrauerEquivalent`, `AzumayaBrauerGroup.equivBrauerGroup`, `AzumayaBrauerGroup.baseChange_equivBrauerGroup`: canonical equivalence `AzumayaAlg K ≃ CSA K`, equivalence of Brauer relations, group isomorphism `AzumayaBrauerGroup K ≃* BrauerGroup K`, and naturality under field extensions.
- `isAzumaya_quaternion_real`, `AzumayaAlg.realQuaternion`, `AzumayaBrauerGroup.mk_realQuaternion_ne_one`, `AzumayaBrauerGroup.orderOf_mk_realQuaternion`, `AzumayaBrauerGroup.zpowers_mk_realQuaternion_eq_top`, `AzumayaBrauerGroup.realMulEquivZModTwo`: active nontrivial order-`2` generator witness over `ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves congruence and inverse laws in the Azumaya Brauer group, triviality of projective endomorphism algebras, agreement with classical Brauer equivalence over fields, and generation of Br(R) by Hamilton's quaternions. (8 declarations; Auslander & Goldman 1960; DeMeyer & Ingraham 1971; Gille & Szamuely 2006)

**Sources**: [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras over Commutative Rings*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer group of a commutative ring*; [Gabber 1981](https://doi.org/10.1007/bfb0090480), *Some theorems on Azumaya algebras*


### Anti-Automorphisms, Involutions of the First Kind, and Brauer Two-Torsion

`PaperLib.Algebra.BrauerGroup.Involution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/Involution.lean) · 45 public theorems · 9 definitions · 882 lines

This module develops the theory of algebra anti-automorphisms (`A ≃ₐ[R] Aᵐᵒᵖ`), involutions of the first kind (`[StarRing A] [StarModule R A]` with trivial base star), their Skolem--Noether classification modulo inner automorphisms over finite-dimensional central simple algebras, and the Albert--Riehm--Scharlau characterization of the `2`-torsion subgroup `Br(K)[2]` of the Brauer group:

1. **Anti-automorphisms and involutions of the first kind** (`AlgEquiv`):
- Over any commutative semiring `R` and associative `R`-algebra `A`, every involution of the first kind (`[StarRing A] [StarModule R A]` with `R` carrying the trivial star) induces a canonical `R`-algebra anti-automorphism `AlgEquiv.ofStarAlg R A : A ≃ₐ[R] Aᵐᵒᵖ` sending `x ↦ MulOpposite.op (star x)` of order dividing `2` (`AlgEquiv.unop_ofStarAlg_unop_ofStarAlg`). Conversely, any involutive anti-automorphism `e : A ≃ₐ[R] Aᵐᵒᵖ` equips `A` with an `R`-linear star-ring structure (`AlgEquiv.starRingOfAntiAut`, `AlgEquiv.starModule_of_antiAut`, `AlgEquiv.exists_starRing_starModule_iff`).
- Squaring an anti-automorphism yields an `R`-algebra automorphism `AlgEquiv.antiAutSq : A ≃ₐ[R] A` sending `x ↦ (e (e x).unop).unop`.
- Canonical transport of anti-automorphisms to opposite algebras (`AlgEquiv.antiAutMulOpposite`), matrix algebras via conjugate transposition (`AlgEquiv.antiAutMatrix`), tensor products (`AlgEquiv.antiAutTensorProduct`), and scalar extensions (`AlgEquiv.antiAutBaseChange`).
2. **Skolem--Noether classification of anti-automorphisms** (`AlgEquiv`):
- Twisting a reference anti-automorphism `e₀ : A ≃ₐ[R] Aᵐᵒᵖ` by conjugation with `u : Aˣ` defines `AlgEquiv.conjAntiAut e₀ u : A ≃ₐ[R] Aᵐᵒᵖ`. Over a field `K` and a finite-dimensional central simple `K`-algebra `A`, every `e : A ≃ₐ[K] Aᵐᵒᵖ` has the form `AlgEquiv.conjAntiAut e₀ u` (`AlgEquiv.exists_conjAntiAut_eq`), unique up to central scalars `Kˣ` (`AlgEquiv.conjAntiAut_eq_conjAntiAut_iff`, `AlgEquiv.conjAntiAut_eq_conjAntiAut_iff_exists_unit`).
- For every `e : A ≃ₐ[K] Aᵐᵒᵖ`, `e.antiAutSq` is inner (`AlgEquiv.exists_unit_antiAutSq_eq`), and every unit `b : Aˣ` implementing `e.antiAutSq` satisfies `(e (e b).unop).unop = b` (`AlgEquiv.antiAutSq_unit_eq_self`) and `(e b).unop * b ∈ Kˣ · 1` (`AlgEquiv.exists_unit_mul_self_of_antiAutSq_eq`).
3. **Brauer two-torsion characterization and active witnesses** (`TauCeti.BrauerGroup`):
- Equivalent characterizations of `[A] ∈ Br(K)[2]` via `A ≃ₐ[K] Aᵐᵒᵖ` and via anti-automorphisms of the unique central division `K`-algebra representative `D` (`mem_twoTorsion_mk_iff_nonempty_algEquiv_mulOpposite`, `mk_sq_eq_one_iff_nonempty_algEquiv_mulOpposite`, `mem_twoTorsion_mk_iff_forall_centralDivisionRing`, `mem_twoTorsion_mk_iff_exists_centralDivisionRing`, `tfae_mem_twoTorsion_mk`), together with `mem_twoTorsion_mk_of_starModule`.
- Active positive witness on Hamilton's real quaternions `ℍ[ℝ]` (`realQuaternionAntiAut`, `mem_twoTorsion_mk_real_quaternion`, `mk_real_quaternion_ne_one`) and active negative witness over `ℚ` producing a finite-dimensional central division `ℚ`-algebra `D` of period, Schur index, and degree `3` admitting neither a `ℚ`-algebra anti-automorphism nor an involution of the first kind (`exists_rat_centralDivisionRing_orderOf_eq_three`).

**Main declarations**

- `AlgEquiv.ofStarAlg`, `AlgEquiv.starRingOfAntiAut`, `AlgEquiv.starModule_of_antiAut`, `AlgEquiv.exists_starRing_starModule_iff`: canonical correspondence between involutions of the first kind and involutive anti-automorphisms.
- `AlgEquiv.antiAutSq`, `AlgEquiv.antiAutMulOpposite`, `AlgEquiv.antiAutMatrix`, `AlgEquiv.antiAutTensorProduct`, `AlgEquiv.antiAutBaseChange`: square of an anti-automorphism and functoriality under opposite, matrix, tensor-product, and base-change constructions.
- `AlgEquiv.conjAntiAut`, `AlgEquiv.exists_conjAntiAut_eq`, `AlgEquiv.conjAntiAut_eq_conjAntiAut_iff`, `AlgEquiv.conjAntiAut_eq_conjAntiAut_iff_exists_unit`, `AlgEquiv.conjAntiAut_eq_conjAntiAut_iff_exists_mul_unit`, `AlgEquiv.exists_unit_antiAutSq_eq`, `AlgEquiv.antiAutSq_unit_eq_self`, `AlgEquiv.exists_unit_mul_self_of_antiAutSq_eq`: Skolem--Noether classification of anti-automorphisms and inner square structure.
- `TauCeti.BrauerGroup.mem_twoTorsion_mk_iff_nonempty_algEquiv_mulOpposite`, `TauCeti.BrauerGroup.mk_sq_eq_one_iff_nonempty_algEquiv_mulOpposite`, `TauCeti.BrauerGroup.tfae_mem_twoTorsion_mk`, `TauCeti.BrauerGroup.mem_twoTorsion_mk_of_starModule`: characterization of `Br(K)[2]` by anti-automorphisms and involutions of the first kind.
- `TauCeti.BrauerGroup.realQuaternionAntiAut`, `TauCeti.BrauerGroup.mem_twoTorsion_mk_real_quaternion`, `TauCeti.BrauerGroup.mk_real_quaternion_ne_one`, `TauCeti.BrauerGroup.exists_rat_centralDivisionRing_orderOf_eq_three`: positive real quaternion and negative rational division-algebra witnesses.

**Literature-linked results**

- *theorem, close match* — Proves inner-square unit classification of anti-automorphisms and the Albert equivalence characterizing 2-torsion Brauer classes via anti-automorphisms and involutions of the first kind. (8 declarations; Knus, Merkurjev, Rost & Tignol 1998; Albert 1939; Scharlau 1985)

**Sources**: [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Albert 1939](https://doi.org/10.1090/coll/024), *Structure of Algebras*


### Morita Characterization of Brauer Equivalence and Division-Algebra Rigidity

`PaperLib.Algebra.BrauerGroup.Morita` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/Morita.lean) · 35 public theorems · 8 definitions · 575 lines

This module establishes the Morita endomorphism transport API over commutative semirings, proves unconditional division-algebra Morita rigidity `IsMoritaEquivalent R D E ↔ Nonempty (D ≃ₐ[R] E)` over arbitrary commutative semirings without finite-dimensionality or centrality assumptions, and deduces the categorical characterization of Brauer equivalence of finite-dimensional central simple algebras over a field `K` as `K`-linear Morita equivalence.

**Main declarations**

- `ModuleCat.endModuleEndAlgEquiv`: canonical `R`-algebra isomorphism `CategoryTheory.End X ≃ₐ[R] Module.End A X` for `X : ModuleCat A`.
- `ModuleCat.regularEndAlgEquiv` / `ModuleCat.regularEndOpAlgEquiv` / `ModuleCat.uliftRegularEndAlgEquiv`: canonical `R`-algebra isomorphisms identifying the regular endomorphism algebra of `A` (and `ULift.{w} A`) in `ModuleCat A` with `Aᵐᵒᵖ` (and its opposite with `A`).
- `ModuleCat.endCongrAlgEquiv`: conjugation `R`-algebra isomorphism `CategoryTheory.End X ≃ₐ[R] CategoryTheory.End Y` induced by `X ≅ Y` in `ModuleCat A`.
- `MoritaEquivalence.endAlgEquiv`: `R`-algebra isomorphism `CategoryTheory.End X ≃ₐ[R] CategoryTheory.End (e.eqv.functor.obj X)` induced by an `R`-Morita equivalence.
- `MoritaEquivalence.ofAlgEquivMatrix` / `IsMoritaEquivalent.of_algEquiv_matrix`: matrix algebra isomorphisms `Mₘ(A) ≃ₐ[R] Mₙ(B)` (`m, n ≠ 0`) induce `R`-Morita equivalence.
- `MoritaEquivalence.nonempty_algEquiv_of_divisionRing` / `MoritaEquivalence.toAlgEquivOfDivisionRing` / `isMoritaEquivalent_iff_nonempty_algEquiv_of_divisionRing`: division-algebra Morita rigidity over arbitrary commutative semirings across arbitrary universes.
- `TauCeti.isBrauerEquivalent_iff_isMoritaEquivalent` / `TauCeti.BrauerGroup.mk_eq_mk_iff_isMoritaEquivalent` / `TauCeti.isBrauerTrivial_iff_isMoritaEquivalent` / `TauCeti.BrauerGroup.mk_eq_one_iff_isMoritaEquivalent`: Brauer equivalence and Brauer triviality of central simple `K`-algebras coincide with `K`-Morita equivalence.
- `TauCeti.isMoritaEquivalent_matrix_two_real`, `TauCeti.not_nonempty_algEquiv_matrix_two_real`, `TauCeti.Quaternion.not_isMoritaEquivalent_real`: active positive and negative witnesses over `ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves division-algebra Morita rigidity, characterizes Brauer equivalence and Brauer triviality of central simple algebras via K-linear Morita equivalence, and separates M_2(R) from R up to isomorphism. (7 declarations; Lam 1999; Pierce 1982; Farb & Dennis 1993)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Farb & Dennis 1993](https://doi.org/10.1007/978-1-4612-0889-1), *Noncommutative Algebra*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*


### Canonical Primary Projections and Tensor-Product Decomposition of Brauer Groups

`PaperLib.Algebra.BrauerGroup.PrimaryDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/PrimaryDecomposition.lean) · 28 public theorems · 7 definitions · 967 lines

This module constructs canonical `p`-primary Bézout projections on `BrauerGroup K`, proves the direct-sum decomposition `BrauerGroup K ≃+ ⨁ p : Nat.Primes, Br(K){p}` over all primes, and establishes the primary tensor-product factorization and factorwise uniqueness of finite-dimensional central division `K`-algebras, following:

1. **Canonical `p`-primary Bézout projections and direct-sum decomposition** (`TauCeti.BrauerGroup.primaryProj`, `TauCeti.BrauerGroup.brauerGroupEquivDirectSumPrimary`): Bézout formula independence, idempotence and orthogonality, prime-factor support and canonical factorization `x = ∏ p ∈ (orderOf x).primeFactors, primaryProj K p hp x`, exact local period and Schur-index formulas `orderOf (primaryProj K p hp x) = p ^ (orderOf x).factorization p` and `index (primaryProj K p hp x) = p ^ (index x).factorization p`, and the direct-sum isomorphism `Additive (BrauerGroup K) ≃+ ⨁ p : Nat.Primes, Additive (primaryComponent K p.1)`.
2. **Primary tensor-product decomposition of central division algebras**: existence and `K`-algebra uniqueness of `p`-primary central division components `D_p` of degree `p ^ d.factorization p`, central-division structure on finite indexed tensor products `⨂[K] i, E i` of pairwise coprime degrees, canonical isomorphism `D ≃ₐ[K] ⨂[K] p : d.primeFactors, D_p`, factorwise uniqueness, and active witnesses on Hamilton's real quaternions `ℍ[ℝ]`.

**Main declarations**

- `TauCeti.BrauerGroup.primaryProj`, `TauCeti.BrauerGroup.primaryProj_eq_zpow`, `TauCeti.BrauerGroup.prod_primaryProj_primeFactors_orderOf`, `TauCeti.BrauerGroup.orderOf_primaryProj`, `TauCeti.BrauerGroup.index_primaryProj`, `TauCeti.BrauerGroup.brauerGroupEquivDirectSumPrimary`: canonical `p`-primary projections, local period/index formulas, and direct-sum decomposition over `Nat.Primes`.
- `TauCeti.BrauerGroup.exists_centralDivisionRing_primaryProj`, `TauCeti.Algebra.isCentral_piTensorProduct`, `TauCeti.Algebra.isSimpleRing_piTensorProduct`, `TauCeti.Algebra.forall_isUnit_piTensorProduct_of_pairwise_coprime_deg`, `TauCeti.BrauerGroup.exists_piTensorProduct_primary_centralDivisionRing`, `TauCeti.BrauerGroup.nonempty_algEquiv_of_piTensorProduct_primary_centralDivisionRing`: primary tensor-product decomposition and uniqueness for central division algebras.
- `TauCeti.BrauerGroup.primaryProj_two_mk_real_quaternion`, `TauCeti.BrauerGroup.primaryProj_two_mk_real_quaternion_ne_one`, `TauCeti.BrauerGroup.primaryProj_three_mk_real_quaternion`: active witnesses on `ℍ[ℝ]`.

**Literature-linked results**

- *theorem, close match* — Proves idempotence and order formulas for primary projections, division-ring closure of tensor products of pairwise coprime-degree central division algebras, and existence and factorwise uniqueness of the primary tensor decomposition. (7 declarations; Pierce 1982; Draxl 1983; Albert 1939)

**Sources**: [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Draxl 1983](https://doi.org/10.1017/cbo9780511661907), *Skew Fields*; [Albert 1939](https://doi.org/10.1090/coll/024), *Structure of Algebras*


### Hochschild's Surjectivity Theorem for Purely Inseparable Brauer Restriction

`PaperLib.Algebra.BrauerGroup.PurelyInseparable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/PurelyInseparable.lean) · 13 public theorems · 1 definitions · 1,135 lines

This module proves Hochschild's theorem that for every (possibly infinite) purely inseparable field extension `K / k`, the canonical Brauer-group scalar-extension homomorphism `TauCeti.BrauerGroup.baseChange k K : BrauerGroup k →* BrauerGroup K` is surjective. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Descent of CSAs along field extensions**: every `B₀ : CSA K` descends to `k(S)` for a finite `S : Finset K` (`PaperLib.BrauerGroup.exists_adjoin_finset_csa`), hence to a finite-dimensional intermediate field when `K / k` is algebraic.
2. **Hochschild's derivation extension theorem**: every `d : Derivation k K K` extends to a `k`-derivation `D ∈ TauCeti.derivationLieAlgebra k B` on any finite-dimensional central simple `K`-algebra `B` (`PaperLib.BrauerGroup.exists_extending_of_isSimpleRing`), proved by averaging a basiswise semilinear lift against an Azumaya separability element from `PaperLib.Algebra.Algebra.Central.Derivation` (`PaperLib.IsAzumaya.exists_separabilityElem`). Innerness of `K`-derivations on `B` is reused directly from `PaperLib.Algebra.Algebra.Central.Derivation` (`PaperLib.Algebra.innerDerivation_surjective_of_isSimpleRing`).
3. **Simple degree-`p` purely inseparable descent**: for `K = k(α)` of prime degree `p = char(k)` with `α ^ p ∈ k` and `B₀ : CSA K`, extending `∂/∂α` to `B₀`, adjusting the inner generator of `D₀ ^ p` into `ker D₀`, shifting entrywise differentiation on `M_p(B₀)` by a companion matrix, and applying Jacobson--Cartier Taylor descent yields `A : CSA k` with `K ⊗[k] A ≃ₐ[K] Matrix (Fin p) (Fin p) B₀`.
4. **Hochschild's surjectivity theorem**: strong induction on `Module.finrank k K` plus finite-dimensional descent proves surjectivity of `baseChange k K` for arbitrary purely inseparable extensions (`PaperLib.BrauerGroup.baseChange_surjective_of_isPurelyInseparable`).
5. **Concrete witnesses**: proper purely inseparable surjectivity on `RatFunc (ZMod p)` and its relative perfect closure, and failure of surjectivity for `ℚ(√2) / ℚ` via `[(-1, √2)]`.

**Main results**

- `PaperLib.BrauerGroup.exists_adjoin_finset_csa`, `PaperLib.BrauerGroup.exists_finiteDimensional_intermediateField_csa`, `PaperLib.BrauerGroup.exists_finiteDimensional_intermediateField_baseChange_eq`, `PaperLib.BrauerGroup.baseChange_surjective_of_bijective`: finitely generated and finite-dimensional descent of central simple algebras and bijective base change.
- `PaperLib.BrauerGroup.exists_extending_of_isSimpleRing`: Hochschild's derivation extension theorem for finite-dimensional central simple algebras.
- `PaperLib.BrauerGroup.exists_baseChange_matrix_of_powerBasis_dim_prime`, `PaperLib.BrauerGroup.baseChange_surjective_of_powerBasis_dim_prime`: simple degree-`p` purely inseparable matrix descent and Brauer surjectivity.
- `PaperLib.BrauerGroup.baseChange_surjective_of_isPurelyInseparable_finite`, `PaperLib.BrauerGroup.baseChange_surjective_of_isPurelyInseparable`, `PaperLib.BrauerGroup.range_baseChange_eq_top_of_isPurelyInseparable`: Hochschild's surjectivity theorem for finite and arbitrary purely inseparable field extensions.
- `PaperLib.BrauerGroup.not_surjective_algebraMap_ratFunc_zmod_perfectClosure`, `PaperLib.BrauerGroup.baseChange_ratFunc_zmod_perfectClosure_surjective`, `PaperLib.BrauerGroup.not_surjective_baseChange_rat_adjoin_sqrt_two`: proper purely inseparable witness and separable quadratic sharpness counterexample.

**Sources**: [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*; [Farb & Dennis 1993](https://doi.org/10.1007/978-1-4612-0889-1), *Noncommutative Algebra*


### Relative Brauer Groups, Cyclic Norm Isomorphism, and Corestriction--Restriction

`PaperLib.Algebra.BrauerGroup.Relative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/Relative.lean) · 57 public theorems · 10 definitions · 786 lines

This module develops the relative Brauer subgroup `Br(L/K) = ker(Br(K) → Br(L))`, unconditional coprime scalar-extension invariance of the Schur index without separability hypotheses, the crossed-product cohomology isomorphism `H²(Gal(L/K), Lˣ) ≃+ Additive Br(L/K)` for finite Galois extensions, Albert's norm criterion and the cyclic norm quotient isomorphism `Kˣ / N_{L/K}(Lˣ) ≃* Br(L/K)`, the concrete real-complex witness recovering `[ℍ[ℝ]]`, and algebraic Brauer corestriction `Br(L) →* Br(K)` satisfying `cores(baseChange x) = x ^ [L : K]`.

**Main declarations**

- `TauCeti.subsingleton_brauerGroup_of_isSepClosed` / `TauCeti.BrauerGroup.baseChange_eq_one_of_isSepClosed`: triviality of the Brauer group and of base change into any separably closed field.
- `TauCeti.BrauerGroup.relativeSubgroup`: the relative Brauer subgroup `Br(L/K) = (BrauerGroup.baseChange K L).ker`, with splitting-field characterization, tower monotonicity, triviality on `K/K`, fullness over separably and algebraically closed extensions, and directed exhaustion across finite Galois subextensions of `SeparableClosure K`.
- `TauCeti.BrauerGroup.coprime_orderOf_iff_coprime_index`, `TauCeti.BrauerGroup.index_baseChange_eq_of_coprime`, `TauCeti.BrauerGroup.baseChange_eq_one_iff_of_coprime`, `TauCeti.Algebra.forall_isUnit_baseChange_of_coprime_deg`: unconditional coprime scalar-extension invariance of the Schur index and division-algebra persistence along arbitrary finite extensions.
- `TauCeti.BrauerGroup.crossedProductClass_mem_relativeSubgroup`, `TauCeti.BrauerGroup.h2EquivRelativeSubgroup`, `TauCeti.BrauerGroup.multiplicativeH2EquivRelativeSubgroup`: canonical group isomorphisms between `H²(Gal(L/K), Lˣ)` and `Br(L/K)` for finite Galois extensions `L/K`.
- `TauCeti.BrauerGroup.cyclicBrauerRelHom`, `TauCeti.BrauerGroup.cyclicBrauerHom`, `TauCeti.BrauerGroup.cyclicBrauerHom_eq_one_iff`, `TauCeti.BrauerGroup.cyclicNormQuotientEquivRelativeSubgroup`: cyclic Brauer homomorphism, carry-cocycle characterization, Albert's norm criterion, and norm-quotient isomorphism `(Kˣ ⧸ normGroup K L) ≃* relativeSubgroup K L` with element-order preservation.
- `TauCeti.BrauerGroup.cyclicBrauerHom_complex_one`, `TauCeti.BrauerGroup.neg_one_notMem_normGroup_real_complex`, `TauCeti.BrauerGroup.cyclicBrauerHom_complex_neg_one_eq_quaternion`: active positive and negative norm-criterion witnesses for `ℂ/ℝ` at complex conjugation.
- `TauCeti.BrauerGroup.cores`, `TauCeti.BrauerGroup.cores_baseChange`, `TauCeti.BrauerGroup.coresOfIsSeparable`, `TauCeti.BrauerGroup.coresOfIsSeparable_baseChange`: algebraic Brauer corestriction and restriction--corestriction degree formula.

**Literature-linked results**

- *theorem, close match* — Proves triviality of the Brauer group of separably closed fields, exhaustion by finite Galois relative subgroups, coprime scalar-extension invariance of Schur index, Albert's cyclic norm kernel criterion, and degree divisibility of period. (8 declarations; Gille & Szamuely 2006; Serre 1979; Farb & Dennis 1993)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Farb & Dennis 1993](https://doi.org/10.1007/978-1-4612-0889-1), *Noncommutative Algebra*


### Torsion and Primary Brauer Subgroups, Coprime Base Change, and Kummer Comparison

`PaperLib.Algebra.BrauerGroup.Torsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BrauerGroup/Torsion.lean) · 25 public theorems · 6 definitions · 448 lines

This module develops the torsion and `p`-primary subgroup lattice of the Brauer group `BrauerGroup K` of an arbitrary field `K`, coprime and odd-degree torsion base-change injectivity, and the general Kummer `n`-torsion cohomology comparison, following:

1. **Torsion and `p`-primary Brauer subgroups** (`TauCeti.BrauerGroup.torsion`, `TauCeti.BrauerGroup.primaryComponent`): divisibility monotonicity, agreement with `TauCeti.BrauerGroup.twoTorsion`, restricted base change (`torsionBaseChange`) and its functoriality, exhaustion `⨆ n > 0, torsion K n = ⊤`, prime-power period and Schur-index characterizations of `primaryComponent K p`, and disjointness for distinct primes.
2. **Coprime and odd-degree torsion base-change injectivity** (`TauCeti.BrauerGroup.torsionBaseChange_injective_of_coprime`, `TauCeti.BrauerGroup.twoTorsionBaseChange_injective_of_odd`): injectivity of scalar extension on `m`-torsion across any finite (not necessarily separable) extension `L/K` with `Nat.Coprime m [L : K]`, and on `2`-torsion across odd-degree extensions.
3. **General Kummer `n`-torsion cohomology comparison** (`TauCeti.ClassFieldTheory.torsionEquivH2MuN`): for `IsUnit (n : K)`, the canonical additive isomorphism `Additive (BrauerGroup.torsion K n) ≃+ continuousCohomology 2 (muNRep n K)` (and its multiplicative counterpart `torsionMulEquivH2MuN`), uniquely determined by compatibility with `h2MuToBr` and `brauerGroupEquivBr`.

**Main declarations**

- `TauCeti.BrauerGroup.torsion`, `TauCeti.BrauerGroup.torsionBaseChange`, `TauCeti.BrauerGroup.iSup_torsion_pos_eq_top`: `n`-torsion Brauer subgroups, scalar-extension functoriality, and torsion exhaustion.
- `TauCeti.BrauerGroup.primaryComponent`, `TauCeti.BrauerGroup.mem_primaryComponent_iff_exists_orderOf_eq_pow`, `TauCeti.BrauerGroup.mem_primaryComponent_iff_exists_index_eq_pow`, `TauCeti.BrauerGroup.primaryComponent_inf_eq_bot`: `p`-primary Brauer subgroups, period/index prime-power criteria, and disjointness.
- `TauCeti.BrauerGroup.torsionBaseChange_injective_of_coprime`, `TauCeti.BrauerGroup.twoTorsionBaseChange_injective_of_odd`, `TauCeti.BrauerGroup.torsionBaseChange_two_injective_of_odd`: coprime and odd-degree torsion base-change injectivity.
- `TauCeti.ClassFieldTheory.torsionEquivH2MuN`, `TauCeti.ClassFieldTheory.torsionMulEquivH2MuN`, `TauCeti.ClassFieldTheory.h2MuToBr_torsionEquivH2MuN`, `TauCeti.ClassFieldTheory.torsionEquivH2MuN_unique`: general Kummer `n`-torsion comparison.

**Literature-linked results**

- *theorem, close match* — Proves torsion exhaustion of the Brauer group, period/index prime-power characterizations of p-primary components, injectivity of coprime and odd-degree torsion base change, and compatibility of the Kummer comparison. (7 declarations; Gille & Szamuely 2006; Serre 1997; Pierce 1982)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


