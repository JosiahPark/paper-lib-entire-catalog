# Algebra

Area `PaperLib.RepresentationTheory.Algebra` of DeepMind's PaperLib: 12 modules, 383 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AzumayaEnvelopingMorita/AzumayaBrauerMorita` | 21 | Azumaya Algebras, Ideal Correspondence, Enveloping Morita Triviality, and Brauer Group |
| `AzumayaEnvelopingMorita/SeparableDoubleCentralizer` | 9 | Double Centralizers and Commutant Splitting for Separable Subalgebras of Azumaya Algebras |
| `Burnside` | 33 | Burnside's Theorem on Endomorphism Algebras and Squared-Dimension Bounds |
| `CentralFinite` | 21 | Central Finiteness, Zariski's Lemma, and Kaplansky's Theorem for Simple Modules |
| `FiniteExtension` | 24 | Finite-Dimensionality of Simple Modules over Left-Finite Extensions and Virtually Abelian Groups |
| `FrobeniusNakayamaSeparable/FrobeniusSeparableAlgebra` | 62 | Frobenius, Symmetric, Nakayama, and Separable Algebras |
| `GardenAlgebra/Adinkra` | 59 | Signed Permutation Matrices and Adinkra Graphs |
| `GardenAlgebra/Basic` | 54 | Garden Algebras, Clifford Block Realizations, and Optimization Varieties |
| `GardenAlgebra/Quartet` | 36 | Klein Four-Subgroup Coset Quartets and Hodge Duality |
| `JacobsonPrimitiveBurnside/SchurBurnsideDensity` | 26 | Jacobson Density for Subspaces, Left Primitive Bridges, and Maschke–Frobenius Decomposition |
| `ModularTraceRigidity` | 4 | Two-Dimensional Trace Recovery and Modular Brauer–Nesbitt Rigidity |
| `SchurSuperalgebra/TensorFiltration` | 34 | Tensor Product Filtrations and Subquotient Factor Isomorphisms |

### Azumaya Algebras, Ideal Correspondence, Enveloping Morita Triviality, and Brauer Group

`PaperLib.RepresentationTheory.Algebra.AzumayaEnvelopingMorita.AzumayaBrauerMorita` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/AzumayaEnvelopingMorita/AzumayaBrauerMorita.lean) · 21 public theorems · 4 definitions · 969 lines

Structural theory of Azumaya and associative separable algebras over a commutative ring `R`, proved under standard Lean axioms:

1. **Enveloping isomorphism, separability, and Auslander–Goldman ideal correspondence**: `envelopingAlgEquivEnd`, separability elements for Azumaya and commutative separable algebras, `Ideal R ≃o TwoSidedIdeal A`, and `IsSimpleRing A ↔ IsField R`.
2. **Morita triviality of `A ⊗[R] Aᵐᵒᵖ`**: `envelopingMoritaEquivalence`, `envelopingMoritaEquivalenceUniv`, and `azumayaAlgebra_oppositeTensor_moritaTrivial`.
3. **Auslander–Goldman Theorem 2.1**: any associative separable `R`-algebra `E` is Azumaya over `Subalgebra.center R E` and has a commutative separable center.
4. **Abelian Brauer group and concrete witnesses**: `CommGroup (AzumayaBrauerGroup R)`, `AzumayaBrauerGroup K ≃* BrauerGroup K`, `M₂(ℤ)`, `DualNumber ℤ`, `ℍ[ℝ]`, and `M₂(ℚ) × M₂(ℚ)`.

**Public declarations** (extracted from source; the module docstring lists none)

`envelopingAlgEquivEnd`, `envelopingAlgEquivEnd_def`, `envelopingAlgEquivEnd_apply`, `envelopingAlgEquivEnd_symm_apply`, `envelopingAlgEquivEnd_tmul_apply`, `envelopingAlgEquivEnd_symm_comp_comm`, `separabilityElement_symm_comp`, `isAssociativeSeparable_of_isAzumaya`, `exists_separabilityElement_of_isSeparableAlgebra`, `isAzumayaAlgebra_envelopingEquivEnd_idealBij`, `envelopingMoritaEquivalence`, `envelopingMoritaEquivalence_def`, `envelopingMoritaEquivalenceUniv`, `envelopingMoritaEquivalenceUniv_def`, `isMoritaEquivalent_enveloping_base`, `isAzumayaBrauerEquivalent_tensorProduct_op`, `azumayaAlgebra_oppositeTensor_moritaTrivial`, `envelopingScalarBaseChange`, `envelopingScalarBaseChange_tmul`, `envelopingScalarBaseChange_surjective`, `separabilityElement_envelopingScalarBaseChange`, `separabilityElement_center`, `isAzumaya_center_of_separable`, `isSeparableAlgebra_center_of_separable`, `commutativeBrauerGroup_azumayaEquiv_abGroup`

**Literature-linked results**

- *theorem, exact match* — Auslander–Goldman Theorem 2.1: every associative separable R-algebra is Azumaya over its center, and its center is a commutative separable R-algebra. (2 declarations; Auslander & Goldman 1960)
- *theorem, exact match* — Two-sided ideal correspondence for Azumaya algebras, Morita triviality of A ⊗_R Aᵐᵒᵖ, and identification of the Azumaya Brauer group over a field with the classical Brauer group. (3 declarations; Auslander & Goldman 1960)

**Sources**: [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer Group of a Commutative Ring*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*


### Double Centralizers and Commutant Splitting for Separable Subalgebras of Azumaya Algebras

`PaperLib.RepresentationTheory.Algebra.AzumayaEnvelopingMorita.SeparableDoubleCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/AzumayaEnvelopingMorita/SeparableDoubleCentralizer.lean) · 9 public theorems · 6 definitions · 911 lines

Double-centralizer theory and commutant splitting inside an Azumaya `R`-algebra `A`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **General associative separable subalgebras**: for any subalgebra `B : Subalgebra R A` admitting an enveloping separability element over `R`, `A` is a progenerator over `B ⊗[R] Aᵐᵒᵖ`, yielding double centralizer duality `C_A(C_A(B)) = B` and separability of the centralizer `C_A(B)`.
2. **Azumaya subalgebras**: canonical commutant splitting `B ⊗[R] C_A(B) ≃ₐ[R] A`, Azumaya property of the centralizer `C_A(B)` over `R`, and double centralizer duality `C_A(C_A(B)) = B`.
3. **Commutative separable subalgebras**: projectivity of `A` as a left `S`-module, double centralizer duality `C_A(C_A(S)) = S`, and Azumaya structure `IsAzumaya S C_A(S)`.

**Main definitions**

- `PaperLib.RepresentationTheory.Algebra.azumayaSubalgebraTensorCentralizerAlgEquiv`: canonical `R`-algebra isomorphism `B ⊗[R] Subalgebra.centralizer R (B : Set A) ≃ₐ[R] A` for an Azumaya subalgebra `B : Subalgebra R A`.

**Main results**

- `PaperLib.RepresentationTheory.Algebra.centralizer_centralizer_of_separable`: double centralizer identity `C_A(C_A(B)) = B` for any associative separable subalgebra `B ≤ A`.
- `PaperLib.RepresentationTheory.Algebra.exists_separabilityElement_centralizer`: existence of an enveloping separability element for `C_A(B)` over `R`.
- `PaperLib.RepresentationTheory.Algebra.azumayaSubalgebraTensorCentralizerAlgEquiv_def`, `PaperLib.RepresentationTheory.Algebra.azumayaSubalgebraTensorCentralizerAlgEquiv_tmul_apply`: characterizations of the commutant splitting isomorphism.
- `PaperLib.RepresentationTheory.Algebra.isAzumaya_centralizer_of_isAzumaya`, `PaperLib.RepresentationTheory.Algebra.centralizer_centralizer_of_isAzumaya`: Azumaya property of `C_A(B)` and double centralizer duality for Azumaya subalgebras `B ≤ A`.
- `PaperLib.RepresentationTheory.Algebra.projective_of_isSeparableAlgebra_subalgebra`, `PaperLib.RepresentationTheory.Algebra.centralizer_centralizer_of_isSeparableAlgebra`, `PaperLib.RepresentationTheory.Algebra.isAzumaya_centralizer_of_isSeparableAlgebra`: left `S`-projectivity of `A`, double centralizer duality `C_A(C_A(S)) = S`, and `IsAzumaya S C_A(S)` for commutative separable subalgebras `S ≤ A`.

**Sources**: [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer Group of a Commutative Ring*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*


### Burnside's Theorem on Endomorphism Algebras and Squared-Dimension Bounds

`PaperLib.RepresentationTheory.Algebra.Burnside` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/Burnside.lean) · 33 public theorems · 2 definitions · 569 lines

This module formalizes Burnside's density theorem for finite-dimensional simple modules over associative algebras over an algebraically closed field $k$, its split Wedderburn consequences and sharp squared-dimension inequality $(\mathrm{dim}_k V)^2 \le \mathrm{dim}_k A$, invariant-subspace criteria for full subalgebras of $\mathrm{End}_k(V)$ and $\mathrm{Mat}_{n \times n}(k)$, and concrete nontrivial separation witnesses.

**Main definitions**

- `PaperLib.IsSimpleModule.lsmulAlgEquivEnd`: canonical $k$-algebra isomorphism $A \simeq_k \mathrm{End}_k(V)$ for a faithful finite-dimensional simple $A$-module $V$ over an algebraically closed field $k$.
- `PaperLib.Submodule.compatibleEndSubalgebra`: unital $R$-subalgebra of $\mathrm{End}_R(V)$ consisting of all endomorphisms stabilizing a submodule $W \le V$.

**Main results**

- `PaperLib.isSimpleModule_of_toModuleEnd_surjective`, `PaperLib.isSimpleModule_of_lsmul_surjective`: sufficiency of surjective endomorphism action for module simplicity over a division ring or field.
- `PaperLib.IsSimpleModule.lsmul_surjective_of_isAlgClosed`, `PaperLib.IsSimpleModule.lsmul_range_eq_top_of_isAlgClosed`, `PaperLib.isSimpleModule_iff_lsmul_surjective_of_isAlgClosed`: Burnside's theorem for finite-dimensional simple algebra modules over an algebraically closed field.
- `PaperLib.IsSimpleModule.lsmul_bijective_of_faithful_of_isAlgClosed`, `PaperLib.IsSimpleModule.isSimpleRing_of_faithful_of_isAlgClosed`, `PaperLib.IsSimpleModule.finiteDimensional_left_of_faithful_of_isAlgClosed`, `PaperLib.IsSimpleModule.finrank_eq_sq_of_faithful_of_isAlgClosed`, `PaperLib.IsSimpleModule.finrank_sq_le_finrank_of_isAlgClosed`, `PaperLib.IsSimpleModule.finrank_sq_eq_finrank_iff_faithfulSMul_of_isAlgClosed`: split Wedderburn consequences and the squared-dimension bound $(\mathrm{dim}_k V)^2 \le \mathrm{dim}_k A$.
- `PaperLib.Subalgebra.isSimpleModule_iff_forall_invariant_eq_bot_or_top`, `PaperLib.Subalgebra.eq_top_iff_isSimpleModule`, `PaperLib.Subalgebra.eq_top_iff_forall_invariant_eq_bot_or_top`, `PaperLib.Matrix.subalgebra_eq_top_iff_isSimpleModule`, `PaperLib.Matrix.subalgebra_eq_top_iff_forall_mulVec_mem_eq_bot_or_top`: fullness criteria for subalgebras of $\mathrm{End}_k(V)$ and $\mathrm{Mat}_{n \times n}(k)$.
- `PaperLib.Matrix.faithfulSMul_fin_two`, `PaperLib.Matrix.isSimpleModule_fin_two`, `PaperLib.Submodule.compatibleEndSubalgebra_span_fin_two_ne_top`, `PaperLib.Subalgebra.exists_ne_top_and_not_isSimpleModule_fin_two`, `PaperLib.Complex.not_lsmul_real_surjective`, `PaperLib.Complex.burnside_counterexample_over_real`: concrete separation witnesses for irreducibility, proper stabilizer subalgebras, and failure over $\mathbb{R}$.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Farb & Dennis 1993](https://doi.org/10.1007/978-1-4612-0889-1), *Noncommutative Algebra*; [Lomonosov & Rosenthal 2004](https://doi.org/10.1016/j.laa.2003.08.012), *The simplest proof of Burnside's theorem on matrix algebras*


### Central Finiteness, Zariski's Lemma, and Kaplansky's Theorem for Simple Modules

`PaperLib.RepresentationTheory.Algebra.CentralFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/CentralFinite.lean) · 21 public theorems · 1 definitions · 589 lines

This module establishes automatic finite-dimensionality and dimension bounds for simple modules over algebras that are module-finite over a finitely generated commutative base or central subalgebra, without any a priori finite-dimensionality hypothesis on the module.

**Main definitions**

- `PaperLib.Matrix.polyEvalZeroToEnd`: the surjective `k`-algebra homomorphism `Matrix (Fin 2) (Fin 2) (Polynomial k) →ₐ[k] Module.End k (Fin 2 → k)` evaluating matrix entries at `0 : k`.

**Main results**

- `PaperLib.IsSimpleModule.moduleFinite_of_moduleFinite`, `PaperLib.IsSimpleModule.finiteDimensional_of_finiteDimensional`, `PaperLib.IsSimpleModule.finrank_pos_of_finiteDimensional`, `PaperLib.IsSimpleModule.finrank_le_finrank_of_finiteDimensional`: module-finiteness and `finrank` bounds for simple modules over module-finite algebras.
- `PaperLib.IsSimpleModule.moduleFinite_of_finiteType_of_isJacobsonRing`, `PaperLib.IsSimpleModule.finiteDimensional_of_finiteType`, `PaperLib.IsSimpleModule.finrank_eq_one_of_finiteType_of_isAlgClosed`: Zariski finiteness and one-dimensionality of simple modules over finite-type commutative algebras.
- `PaperLib.IsSimpleModule.finiteDimensional_of_central_finiteType`, `PaperLib.IsSimpleModule.finiteDimensional_end_of_central_finiteType`, `PaperLib.IsSimpleModule.finiteDimensional_of_subalgebra_center_finiteType`: Kaplansky's central finiteness theorem for simple modules and their endomorphism division algebras.
- `PaperLib.IsSimpleModule.finrank_sq_le_card_of_span_central_of_isAlgClosed`, `PaperLib.IsSimpleModule.finrank_sq_le_finrank_central_of_isAlgClosed`: Kaplansky squared-dimension bounds over algebraically closed fields.
- `PaperLib.not_finiteDimensional_ratFunc_self`, `PaperLib.IsSimpleModule.exists_not_finiteDimensional_of_not_finiteType`, `PaperLib.Matrix.polyEvalZeroToEnd_surjective`, `PaperLib.not_finiteDimensional_matrix_fin_two_polynomial`, `PaperLib.finrank_matrix_fin_two_polynomial`, `PaperLib.IsSimpleModule.exists_finrank_sq_eq_finrank_central_matrix_polynomial`, `PaperLib.IsSimpleModule.exists_isAlgClosed_finrank_sq_eq_finrank_central`: infinite-dimensional counterexample without `Algebra.FiniteType` and sharpness witness for Kaplansky's bound.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra with a View Toward Algebraic Geometry*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; Atiyah & Macdonald 1969, *Introduction to Commutative Algebra*; [Kaplansky 1949](https://doi.org/10.4153/cjm-1949-011-9), *Groups with Representations of Bounded Degree*


### Finite-Dimensionality of Simple Modules over Left-Finite Extensions and Virtually Abelian Groups

`PaperLib.RepresentationTheory.Algebra.FiniteExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/FiniteExtension.lean) · 24 public theorems · 3 definitions · 730 lines

This module establishes finite-dimensionality and explicit dimension bounds for simple modules and irreducible representations along noncentral algebra extensions `f : B →ₐ[k] A` that are finitely generated as left `B`-modules, culminating in the Hall–Moore theorem for virtually abelian groups and its sharpness witness on `Equiv.Perm (Fin 3)`:

- **Frobenius coinduction embedding**: when `s : Finset A` spans `A` as a left `B`-module along `f : B →ₐ[k] A`, every simple left `A`-module `V` admits a maximal proper `B`-submodule `M₀` with simple quotient `V ⧸ M₀` and an injective `k`-linear map `V →ₗ[k] (s → V ⧸ M₀)` (`PaperLib.IsSimpleModule.exists_simple_quotient_and_injective_pi_of_left_span`), yielding finite-dimensionality (`PaperLib.IsSimpleModule.finiteDimensional_of_algHom_left_finite`) and the multiplicative dimension bound `Module.finrank k V ≤ s.card * m` (`PaperLib.IsSimpleModule.finrank_le_card_mul_of_algHom_left_span`).
- **Extensions over commutative finite-type algebras**: combining Zariski's lemma with the coinduction embedding proves that if `B` is a commutative finite-type `k`-algebra and `A` is a finitely generated left `B`-module via `f : B →ₐ[k] A`, then every simple left `A`-module is finite-dimensional over `k` (`PaperLib.IsSimpleModule.finiteDimensional_of_algHom_comm_finiteType`), with sharp upper bounds `s.card` and `Module.finrank B A` when `k` is algebraically closed (`PaperLib.IsSimpleModule.finrank_le_card_of_algHom_comm_finiteType_of_isAlgClosed`, `PaperLib.IsSimpleModule.finrank_le_finrank_of_algHom_comm_finiteType_of_isAlgClosed`).
- **Finite-index subgroups and Hall–Moore theorem**: using the right-coset basis of `k[G]` over `k[H]` (`TauCeti.MonoidAlgebra.basisCosets`), irreducibility bounds descend along finite-index subgroups (`PaperLib.IsSimpleModule.finiteDimensional_of_subgroup_finiteIndex`, `PaperLib.Representation.IsIrreducible.finiteDimensional_of_finiteIndex`, `PaperLib.Representation.IsIrreducible.finrank_le_index_mul_of_finiteIndex`). When `H` is finitely generated, commutative, and of finite index in `G`, every irreducible representation of `G` over any field `k` is finite-dimensional (`PaperLib.IsSimpleModule.finiteDimensional_of_virtuallyAbelian`, `PaperLib.Representation.IsIrreducible.finiteDimensional_of_virtuallyAbelian`), and has dimension at most `H.index` when `k` is algebraically closed (`PaperLib.IsSimpleModule.finrank_le_index_of_virtuallyAbelian_of_isAlgClosed`, `PaperLib.Representation.IsIrreducible.finrank_le_index_of_virtuallyAbelian_of_isAlgClosed`).
- **Sharpness and separation on `S₃`**: for `G = Equiv.Perm (Fin 3)` and `H = alternatingGroup (Fin 3)` of index `2`, the `2`-dimensional standard reflection representation `PaperLib.Representation.stdReflection k 3` on `PaperLib.Representation.zeroSumSubmodule k 3` attains `Module.finrank k V = 2 = H.index` while `H.index < Module.finrank k V ^ 2`, whereas the `3`-dimensional permutation representation on `Fin 3 → k` is reducible (`PaperLib.Representation.not_isIrreducible_funLeft_trivial`, `PaperLib.Representation.virtuallyAbelian_sharpness_perm_fin_three`).

**Main definitions**

- `PaperLib.Representation.zeroSumSubmodule`: the trace-zero hyperplane `{v : Fin n → k | ∑ i, v i = 0}` inside `Fin n → k`.
- `PaperLib.Representation.stdReflection`: the standard reflection representation of `Equiv.Perm (Fin n)` on `PaperLib.Representation.zeroSumSubmodule k n`.

**Main results**

- `PaperLib.RingHom.span_finset_toModule_eq_top_iff`, `PaperLib.IsScalarTower.of_algHom_compHom`: left-spanning characterization and scalar-tower compatibility for restricted `B`-module structures.
- `PaperLib.IsSimpleModule.exists_simple_quotient_and_injective_pi_of_left_span`: Frobenius coinduction embedding of a simple `A`-module into a finite product of copies of a simple `B`-quotient.
- `PaperLib.IsSimpleModule.finiteDimensional_of_algHom_left_finite`, `PaperLib.IsSimpleModule.finrank_le_card_mul_of_algHom_left_span`: finite-dimensionality and rank bounds along left-finite algebra homomorphisms.
- `PaperLib.IsSimpleModule.finiteDimensional_of_algHom_comm_finiteType`, `PaperLib.IsSimpleModule.finrank_le_card_of_algHom_comm_finiteType_of_isAlgClosed`, `PaperLib.IsSimpleModule.finrank_le_finrank_of_algHom_comm_finiteType_of_isAlgClosed`: simple modules over algebras left-finite over a commutative finite-type `k`-algebra.
- `PaperLib.IsSimpleModule.finiteDimensional_of_subgroup_finiteIndex`, `PaperLib.IsSimpleModule.finrank_le_index_mul_of_subgroup_finiteIndex`, `PaperLib.Representation.IsIrreducible.finiteDimensional_of_finiteIndex`, `PaperLib.Representation.IsIrreducible.finrank_le_index_mul_of_finiteIndex`: descent of finite-dimensional irreducibility bounds to finite-index subgroups.
- `PaperLib.IsSimpleModule.finiteDimensional_of_virtuallyAbelian`, `PaperLib.Representation.IsIrreducible.finiteDimensional_of_virtuallyAbelian`, `PaperLib.IsSimpleModule.finrank_le_index_of_virtuallyAbelian_of_isAlgClosed`, `PaperLib.Representation.IsIrreducible.finrank_le_index_of_virtuallyAbelian_of_isAlgClosed`: the Hall–Moore theorem for virtually abelian groups.
- `PaperLib.Representation.isIrreducible_stdReflection_three`, `PaperLib.Representation.not_isIrreducible_funLeft_trivial`, `PaperLib.Representation.virtuallyAbelian_sharpness_perm_fin_three`: sharpness and non-irreducibility witnesses on `Equiv.Perm (Fin 3)` and `alternatingGroup (Fin 3)`.

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Hall 1959](https://doi.org/10.1112/plms/s3-9.4.595), *On the Finiteness of Certain Soluble Groups*; [Moore 1972](https://doi.org/10.1090/s0002-9947-1972-0302817-8), *Groups with Finite Dimensional Irreducible Representations*; [Kaplansky 1949](https://doi.org/10.4153/cjm-1949-011-9), *Groups with Representations of Bounded Degree*


### Frobenius, Symmetric, Nakayama, and Separable Algebras

`PaperLib.RepresentationTheory.Algebra.FrobeniusNakayamaSeparable.FrobeniusSeparableAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/FrobeniusNakayamaSeparable/FrobeniusSeparableAlgebra.lean) · 62 public theorems · 21 definitions · 1,376 lines

This module develops the structural equivalences, Nakayama automorphism theory, self-injectivity, homological separability, and concrete examples illustrating strict inclusions for finite-dimensional Frobenius, symmetric, and separable associative algebras over fields.

**Main declarations**

- All declarations below are in the namespace `PaperLib.RepresentationTheory.FrobeniusAlmostSplit`.
- `IsFrobeniusBilinForm`, `IsSymmetricFrobeniusBilinForm`, `IsFrobeniusBilinForm.nakayamaAut`: nondegenerate associative bilinear forms, their symmetric specialization, and the Nakayama automorphism `B a b = B b (hB.nakayamaAut a)`.
- `IsFrobeniusAlgebra`, `IsSymmetricAlgebra`, `isFrobeniusAlgebra_tfae`, `isSymmetricAlgebra_tfae`: equivalences linking Frobenius bilinear forms, Frobenius functionals, left and right `A`-module dual isomorphisms, and noncommutative 2D-TQFT `Coalgebra.IsFrobenius` structures, and their symmetric counterparts.
- `frobenius_nakayamaAutomorphism_unique`: uniqueness of the Nakayama automorphism up to inner automorphism across any two Frobenius forms, pointwise uniqueness, center invariance, symmetry criterion, and verification on group algebras `MonoidAlgebra k G`.
- `frobeniusAlgebra_isSelfInjective`, `frobeniusAlgebra_moduleProjective_iff_moduleInjective`, `isFrobeniusAlgebra_of_isSemisimpleRing`: two-sided self-injectivity and quasi-Frobenius property of Frobenius algebras, coincidence of arbitrary projective and injective modules, and the Wedderburn--Artin Frobenius theorem for finite-dimensional semisimple algebras.
- `separableAlgebra_casimirElement_iff`, `separableAlgebra_tfae`: equivalence of associative separability (`IsSeparableAlgebra`), enveloping separability idempotents (`IsSeparabilityIdempotent`), finite Casimir separability families (`HasFiniteSeparabilityCasimir`), positive-degree Hochschild cohomology vanishing `HHⁿ(A, M) = 0` (`n ≥ 1`) via explicit contracting homotopy `separableHomotopy`, and geometric semisimplicity `IsSemisimpleRing (L ⊗[k] A)` across all field extensions `L / k`.
- Concrete rational examples illustrating strict inclusions among these classes: `Matrix (Fin 2) (Fin 2) ℚ` and `MonoidAlgebra ℚ (Multiplicative (ZMod 2))` (symmetric Frobenius and separable), Sweedler's four-dimensional algebra over `ℚ` (Frobenius, not symmetric), the `2 × 2` upper triangular rational matrix subalgebra (finite-dimensional, not Frobenius), and `DualNumber ℚ` (symmetric Frobenius, not separable).

**Literature-linked results**

- *theorem, exact match* — Equivalent characterizations of Frobenius and symmetric algebras, uniqueness of the Nakayama automorphism up to inner automorphisms, innerness iff symmetric, and self-injectivity. (5 declarations; Nakayama 1941)
- *theorem, exact match* — Equivalence between Frobenius algebras and Frobenius coalgebra structures underlying 2D topological quantum field theories. (1 declaration; Abrams 1996)

**Sources**: [Nakayama 1939](https://doi.org/10.2307/1968946), *On Frobeniusean Algebras. I*; [Abrams 1996](https://doi.org/10.1142/s0218216596000333), *Two-dimensional topological quantum field theories and Frobenius algebras*; [Nakayama 1941](https://doi.org/10.2307/1968984), *On Frobeniusean Algebras. II*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*


### Signed Permutation Matrices and Adinkra Graphs

`PaperLib.RepresentationTheory.Algebra.GardenAlgebra.Adinkra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/GardenAlgebra/Adinkra.lean) · 59 public theorems · 14 definitions · 1,257 lines

Foundations of signed permutation matrices, the hyperoctahedral matrix representation, chromatically $\mathcal{N}$-regular bipartite leveled signed graphs (Adinkras), their equivalence with signed-permutation Garden algebras, and block-diagonal direct sums:

1. **Signed permutation matrices & hyperoctahedral realization**: `PaperLib.GardenAlgebra.signedPermToMatrix` realizes `SignedPerm d` as a group homomorphism into $d \times d$ matrices over any ring `R`, proving orthogonality (`PaperLib.GardenAlgebra.signedPermToMatrix_inv_eq_transpose`, `PaperLib.GardenAlgebra.signedPermToMatrix_mul_transpose`, `PaperLib.GardenAlgebra.signedPermToMatrix_transpose_mul`), faithfulness when `(2 : R) ≠ 0` (`PaperLib.GardenAlgebra.signedPermToMatrix_injective`), and `Fintype.card (Set.range (signedPermToMatrix ℝ (d := 4))) = 384` (`PaperLib.GardenAlgebra.card_range_signedPermToMatrix_four`). `PaperLib.GardenAlgebra.hyperoctahedralToMatrix` composes this embedding with `Hyperoctahedral.equivSignedPerm` and proves injectivity (`PaperLib.GardenAlgebra.hyperoctahedralToMatrix_injective`).
2. **Pre-Adinkra and Adinkra graphs on `SimpleGraph (Fin d ⊕ Fin d)`**: `PaperLib.GardenAlgebra.Adinkra` packages a *pre-Adinkra*: a bipartite simple graph on `Fin d ⊕ Fin d` with a symmetric chromatically `N`-regular edge-coloring, symmetric edge-dash assignment (both represented as total functions whose values on non-edges are unconstrained), and integer height grading differing by `±1` along edges. `PaperLib.GardenAlgebra.Adinkra.IsOddDash` formalizes the odd-dash $4$-cycle rule requiring every alternating $2$-colored $3$-step walk to close into a $4$-cycle with an odd number of dashed edges; a full Adinkra is a pre-Adinkra satisfying `IsOddDash`.
3. **Equivalence between Adinkras and signed-permutation Garden algebras**: `PaperLib.GardenAlgebra.Adinkra.toSignedPerm`, `PaperLib.GardenAlgebra.Adinkra.toLeftMatrix`, and `PaperLib.GardenAlgebra.Adinkra.toRightMatrix` extract the signed permutation matrices of an Adinkra, and `PaperLib.GardenAlgebra.Adinkra.isGardenAlgebra_iff_isOddDash` (with `PaperLib.GardenAlgebra.Adinkra.isGardenAlgebra`) proves `(A.toLeftMatrix, A.toRightMatrix)` is a Garden algebra iff `A.IsOddDash`. Conversely, `PaperLib.GardenAlgebra.Adinkra.ofSignedPerm` builds an Adinkra satisfying `IsOddDash` from any real signed-permutation Garden algebra and compatible height grading, recovering the input matrices (`PaperLib.GardenAlgebra.Adinkra.toLeftMatrix_ofSignedPerm`).
4. **Block-diagonal direct sums, disconnectedness, and $(4, 4)$ witnesses**: `PaperLib.GardenAlgebra.Adinkra.directSum` forms the disjoint union of two Adinkras via `Fin.addCases`, preserving `IsOddDash` (`PaperLib.GardenAlgebra.Adinkra.isOddDash_directSum`), realizing block-diagonal matrices (`PaperLib.GardenAlgebra.Adinkra.toLeftMatrix_directSum`), and yielding disconnected graphs when both summands have positive dimension (`PaperLib.GardenAlgebra.Adinkra.not_connected_directSum`). Connected $(4, 4)$ chiral supermultiplet and disconnected $(4, 8)$ witnesses certify non-vacuity.

**Main declarations**

- `PaperLib.GardenAlgebra.signedPermToMatrix`, `PaperLib.GardenAlgebra.signedPermToMatrix_apply`, `PaperLib.GardenAlgebra.signedPermToMatrix_inv_eq_transpose`, `PaperLib.GardenAlgebra.signedPermToMatrix_mul_transpose`, `PaperLib.GardenAlgebra.signedPermToMatrix_transpose_mul`, `PaperLib.GardenAlgebra.signedPermToMatrix_inv`, `PaperLib.GardenAlgebra.signedPermToMatrix_injective`, `PaperLib.GardenAlgebra.card_range_signedPermToMatrix`, `PaperLib.GardenAlgebra.card_range_signedPermToMatrix_four`.
- `PaperLib.GardenAlgebra.hyperoctahedralToMatrix`, `PaperLib.GardenAlgebra.hyperoctahedralToMatrix_apply`, `PaperLib.GardenAlgebra.hyperoctahedralToMatrix_injective`.
- `PaperLib.GardenAlgebra.Adinkra`, `PaperLib.GardenAlgebra.Adinkra.IsOddDash`, `PaperLib.GardenAlgebra.Adinkra.isOddDash_iff`, `PaperLib.GardenAlgebra.Adinkra.isOddDash_iff_bosonFermion`.
- `PaperLib.GardenAlgebra.Adinkra.toSignedPerm`, `PaperLib.GardenAlgebra.Adinkra.toLeftMatrix`, `PaperLib.GardenAlgebra.Adinkra.toLeftMatrix_apply`, `PaperLib.GardenAlgebra.Adinkra.toRightMatrix`, `PaperLib.GardenAlgebra.Adinkra.toRightMatrix_apply`, `PaperLib.GardenAlgebra.Adinkra.isGardenAlgebra_iff_isOddDash`, `PaperLib.GardenAlgebra.Adinkra.isGardenAlgebra`, `PaperLib.GardenAlgebra.Adinkra.ofSignedPerm`, `PaperLib.GardenAlgebra.Adinkra.toSignedPerm_ofSignedPerm`, `PaperLib.GardenAlgebra.Adinkra.toLeftMatrix_ofSignedPerm`, `PaperLib.GardenAlgebra.Adinkra.isOddDash_ofSignedPerm`.
- `PaperLib.GardenAlgebra.Adinkra.directSum`, `PaperLib.GardenAlgebra.Adinkra.isOddDash_directSum`, `PaperLib.GardenAlgebra.Adinkra.toLeftMatrix_directSum`, `PaperLib.GardenAlgebra.Adinkra.not_connected_directSum`.
- `PaperLib.GardenAlgebra.chiralMultipletSignedPerm`, `PaperLib.GardenAlgebra.chiralMultipletSignedPerm_isGardenAlgebra`, `PaperLib.GardenAlgebra.chiralMultipletAdinkra`, `PaperLib.GardenAlgebra.chiralMultipletAdinkra_isOddDash`, `PaperLib.GardenAlgebra.chiralMultipletAdinkra_connected`, `PaperLib.GardenAlgebra.not_connected_chiralMultipletAdinkra_directSum`.

**Literature-linked results**

- *theorem, exact match* — Orthogonality and faithfulness (`|SignedPerm 4| = 384`), bijective equivalence between odd-dash Adinkras and signed-permutation `GR(d, N)` Garden algebras, Radon–Hurwitz divisibility (`2 ∣ d` for `N ≥ 2`, `4 ∣ d` for `N ≥ 3`), and direct-sum closure. (59 declarations; Faux & Gates 2005; Doran, Faux, Gates et al. 2008)

**Sources**: [Lawson & Michelsohn 1989](https://zbmath.org/?q=an:0688.57001), *Spin geometry*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Faux & Gates 2005](https://doi.org/10.1103/physrevd.71.065002), *Adinkras: A graphical technology for supersymmetric representation theory*; [Doran, Faux, Gates et al. 2008](https://doi.org/10.48550/arxiv.0806.0051), *Relating Doubly-Even Error-Correcting Codes, Graphs, and Irreducible Representations of N-Extended Supersymmetry*


### Garden Algebras, Clifford Block Realizations, and Optimization Varieties

`PaperLib.RepresentationTheory.Algebra.GardenAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/GardenAlgebra/Basic.lean) · 54 public theorems · 18 definitions · 1,098 lines

Foundations of $(N, d)$ Garden algebras (also denoted $\mathrm{GR}(d, N)$ in supersymmetric representation theory), their $2d \times 2d$ Clifford block realizations, negative-definite Clifford reductions and Radon--Hurwitz divisibility over $\mathbb{R}$, continuous symmetries, and the Frobenius-squared optimization variety:

1. **Core Garden algebras & automatic right-equation redundancy**: `PaperLib.GardenAlgebra.IsGardenAlgebra` defines the paired anticommutator relations $L_i R_j + L_j R_i = 2 \delta_{ij} I_d$ and $R_i L_j + R_j L_i = 2 \delta_{ij} I_d$ over a ring $R$. Over a field $R$ with $2 \ne 0$, `PaperLib.GardenAlgebra.IsGardenAlgebra.mul_right_eq_one` and `PaperLib.GardenAlgebra.IsGardenAlgebra.right_eq_inv` establish $L_i R_i = R_i L_i = I_d$ and $R_i = L_i^{-1}$, and `PaperLib.GardenAlgebra.isGardenAlgebra_iff_left_mul_right` shows that the second anticommutator system follows automatically from the first.
2. **Equal bosonic--fermionic dimension theorem**: `PaperLib.GardenAlgebra.eq_dim_of_rectangular_garden` proves $d_B = d_F$ for any rectangular $(N, d_B, d_F)$ Garden algebra with $N > 0$ over a field $R$ with $2 \ne 0$.
3. **$2d \times 2d$ Clifford block realization**: `PaperLib.GardenAlgebra.cliffordBlock` packages $L_i, R_i$ into off-diagonal $2d \times 2d$ block matrices $\Gamma_i$, `PaperLib.GardenAlgebra.isGardenAlgebra_iff_cliffordBlock` equates the Garden algebra relations to Euclidean Clifford anticommutators $\Gamma_i \Gamma_j + \Gamma_j \Gamma_i = 2 \delta_{ij} I_{2d}$, and `PaperLib.GardenAlgebra.cliffordAlgebraHom` constructs the induced algebra homomorphism from `CliffordAlgebra (diagonalQuadraticForm R N)` into $M_{2d}(R)$.
4. **Negative-definite Clifford reduction & Radon--Hurwitz divisibility over $\mathbb{R}$**: `PaperLib.GardenAlgebra.negCliffordGen` defines $E_k = L_{k+1} L_0^{-1}$ ($0 \le k < N - 1$), proving $E_k^2 = -I_d$ (`PaperLib.GardenAlgebra.negCliffordGen_sq`) and pairwise anticommutation (`PaperLib.GardenAlgebra.negCliffordGen_anticomm`). Induced $\mathbb{C}$- and $\mathbb{H}$-module structures yield `PaperLib.GardenAlgebra.even_dim_of_isGardenAlgebra` ($2 \mid d$ for $N \ge 2$) and `PaperLib.GardenAlgebra.four_dvd_dim_of_isGardenAlgebra` ($4 \mid d$ for $N \ge 3$), complemented by explicit realizations in dimensions $(1, 1)$, $(2, 2)$, and $(4, 4)$ (via left multiplication on `Quaternion ℝ`) and non-existence proofs for $(2, 1)$ and $(4, 2)$.
5. **Symmetries & optimization variety over $\mathbb{R}$**: `PaperLib.GardenAlgebra.IsGardenAlgebra.conj` and `PaperLib.GardenAlgebra.IsGardenAlgebra.orthTransform` establish invariance under $\mathrm{GL}_d \times \mathrm{GL}_d$ basis changes and $\mathrm{O}(N)$ supercharge rotations. `PaperLib.GardenAlgebra.gardenCost` defines the Frobenius-squared residual, proving nonnegativity (`PaperLib.GardenAlgebra.gardenCost_nonneg`), zero-locus equivalence (`PaperLib.GardenAlgebra.gardenCost_eq_zero_iff`), and global-minimum equivalence (`PaperLib.GardenAlgebra.isGardenAlgebra_iff_isMinOn_gardenCost`) on `PaperLib.GardenAlgebra.gardenVariety`.

**Main declarations**

- `PaperLib.GardenAlgebra.IsGardenAlgebra`, `PaperLib.GardenAlgebra.isGardenAlgebra_iff`, `PaperLib.GardenAlgebra.IsGardenAlgebra.left_mul_right`, `PaperLib.GardenAlgebra.IsGardenAlgebra.right_mul_left`, `PaperLib.GardenAlgebra.IsGardenAlgebra.left_mul_right_self`, `PaperLib.GardenAlgebra.IsGardenAlgebra.right_mul_left_self`, `PaperLib.GardenAlgebra.IsGardenAlgebra.mul_right_eq_one`, `PaperLib.GardenAlgebra.IsGardenAlgebra.right_eq_inv`, `PaperLib.GardenAlgebra.isGardenAlgebra_iff_left_mul_right`.
- `PaperLib.GardenAlgebra.eq_dim_of_rectangular_garden`.
- `PaperLib.GardenAlgebra.cliffordBlock`, `PaperLib.GardenAlgebra.cliffordBlock_inl_inl`, `PaperLib.GardenAlgebra.cliffordBlock_inl_inr`, `PaperLib.GardenAlgebra.cliffordBlock_inr_inl`, `PaperLib.GardenAlgebra.cliffordBlock_inr_inr`, `PaperLib.GardenAlgebra.isGardenAlgebra_iff_cliffordBlock`, `PaperLib.GardenAlgebra.diagonalQuadraticForm`, `PaperLib.GardenAlgebra.cliffordAlgebraHomOfTwoCancel`, `PaperLib.GardenAlgebra.cliffordAlgebraHom`, `PaperLib.GardenAlgebra.cliffordAlgebraHom_ι`, `PaperLib.GardenAlgebra.cliffordAlgebraHom_ι_single`.
- `PaperLib.GardenAlgebra.negCliffordGen`, `PaperLib.GardenAlgebra.negCliffordGen_sq`, `PaperLib.GardenAlgebra.negCliffordGen_anticomm`, `PaperLib.GardenAlgebra.even_dim_of_isGardenAlgebra`, `PaperLib.GardenAlgebra.four_dvd_dim_of_isGardenAlgebra`, `PaperLib.GardenAlgebra.exists_isGardenAlgebra_one_one`, `PaperLib.GardenAlgebra.exists_isGardenAlgebra_two_two`, `PaperLib.GardenAlgebra.exists_isGardenAlgebra_four_four`, `PaperLib.GardenAlgebra.not_exists_isGardenAlgebra_two_one`, `PaperLib.GardenAlgebra.not_exists_isGardenAlgebra_four_two`.
- `PaperLib.GardenAlgebra.IsGardenAlgebra.conj`, `PaperLib.GardenAlgebra.IsGardenAlgebra.orthTransform`, `PaperLib.GardenAlgebra.frobeniusSq`, `PaperLib.GardenAlgebra.gardenCost`, `PaperLib.GardenAlgebra.gardenCost_nonneg`, `PaperLib.GardenAlgebra.gardenCost_eq_zero_iff`, `PaperLib.GardenAlgebra.isGardenAlgebra_iff_isMinOn_gardenCost`, `PaperLib.GardenAlgebra.isGardenAlgebra_four_four_iff_isMinOn_gardenCost`, `PaperLib.GardenAlgebra.gardenVariety`, `PaperLib.GardenAlgebra.mem_gardenVariety_iff`.

**Literature-linked results**

- *theorem, close match* — Automatic redundancy of right Garden equations (`R_i = L_i⁻¹`), equal bosonic–fermionic dimension `d_B = d_F` for `N > 0`, equivalence with `2d × 2d` Clifford representations, `4 ∣ d` for `N ≥ 3`, and global-minimum characterization of `gardenVariety`. (54 declarations; Faux & Gates 2005; Doran, Faux, Gates et al. 2008; Lawson & Michelsohn 1989)

**Sources**: [Lawson & Michelsohn 1989](https://zbmath.org/?q=an:0688.57001), *Spin geometry*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Faux & Gates 2005](https://doi.org/10.1103/physrevd.71.065002), *Adinkras: A graphical technology for supersymmetric representation theory*; [Doran, Faux, Gates et al. 2008](https://doi.org/10.48550/arxiv.0806.0051), *Relating Doubly-Even Error-Correcting Codes, Graphs, and Irreducible Representations of N-Extended Supersymmetry*


### Klein Four-Subgroup Coset Quartets and Hodge Duality

`PaperLib.RepresentationTheory.Algebra.GardenAlgebra.Quartet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/GardenAlgebra/Quartet.lean) · 36 public theorems · 6 definitions · 728 lines

Disaggregation of four-color, four-dimensional signed-permutation Garden algebras into the six cosets of the normal Klein four-subgroup $V_4 \trianglelefteq \mathfrak{S}_4$, together with cycle-reversal (Hodge star) duality:

1. **Klein four-subgroup $V_4 \trianglelefteq \mathfrak{S}_4$ and the six permutation quartets**: `PaperLib.GardenAlgebra.kleinFourSubgroup` defines the normal Klein four-subgroup $V_4 = \{1, (0\,1)(2\,3), (0\,2)(1\,3), (0\,3)(1\,2)\} \trianglelefteq \mathfrak{S}_4$ (`PaperLib.GardenAlgebra.kleinFourSubgroup_normal`, `PaperLib.GardenAlgebra.card_kleinFourSubgroup`), and `PaperLib.GardenAlgebra.permQuartet` defines the six $4$-element coset quartets `permQuartet 0` through `permQuartet 5`, proving pairwise disjointness (`PaperLib.GardenAlgebra.pairwise_disjoint_permQuartet`), full partition of $\mathfrak{S}_4$ (`PaperLib.GardenAlgebra.biUnion_permQuartet_eq_univ`), and the right-coset equivalence `PaperLib.GardenAlgebra.same_permQuartet_iff_mul_inv_mem_kleinFour`.
2. **Skew-symmetric signed-permutation matrices**: Reusing `PaperLib.GardenAlgebra.signedPermToMatrix ℝ` from `Adinkra`, `PaperLib.GardenAlgebra.skew_signedPermToMatrix_iff` characterizes skew-symmetry $M^{\mathsf{T}} = -M$ (equivalently $M^2 = -I_4$) by $w.\mathrm{perm} \in V_4 \setminus \{1\}$ and opposite signs on each transposition pair.
3. **Quartet disaggregation and converse realizability**: `PaperLib.GardenAlgebra.gardenAlgebra_signedPerm_quartet` proves that any $(4, 4)$ signed-permutation Garden algebra `(L, Rsp)` satisfies $R_i = L_i^{-1}$, has pairwise distinct underlying permutations, and spans a unique quartet `permQuartet k`. Conversely, `PaperLib.GardenAlgebra.exists_gardenAlgebra_in_permQuartet` constructs a signed-permutation Garden algebra realizing every quartet `permQuartet k`, illustrated by the four-dimensional chiral supermultiplet witness `PaperLib.GardenAlgebra.chiralMultipletSignedPerm` in `permQuartet 0`.
4. **Hodge star / cycle-reversal duality**: `PaperLib.GardenAlgebra.hodgeStarPerm` ($\sigma \mapsto \sigma^{-1}$) and `PaperLib.GardenAlgebra.hodgeStarQuartet` exchange `permQuartet 0` and `permQuartet 1` while fixing `permQuartet 2` through `permQuartet 5`, and `PaperLib.GardenAlgebra.hodgeStarQuartet_realized_by_inv` shows that inverting (transposing) a Garden algebra realization maps a realization of `permQuartet k` to a realization of `hodgeStarQuartet (permQuartet k)`.

**Main declarations**

- `PaperLib.GardenAlgebra.kleinFourSubgroup`, `PaperLib.GardenAlgebra.mem_kleinFourSubgroup_iff`, `PaperLib.GardenAlgebra.kleinFourSubgroup_normal`, `PaperLib.GardenAlgebra.card_kleinFourSubgroup`.
- `PaperLib.GardenAlgebra.permQuartet`, `PaperLib.GardenAlgebra.permQuartet_zero`, `PaperLib.GardenAlgebra.permQuartet_one`, `PaperLib.GardenAlgebra.permQuartet_two`, `PaperLib.GardenAlgebra.permQuartet_three`, `PaperLib.GardenAlgebra.permQuartet_four`, `PaperLib.GardenAlgebra.permQuartet_five`, `PaperLib.GardenAlgebra.card_permQuartet`, `PaperLib.GardenAlgebra.pairwise_disjoint_permQuartet`, `PaperLib.GardenAlgebra.biUnion_permQuartet_eq_univ`, `PaperLib.GardenAlgebra.same_permQuartet_iff_mul_inv_mem_kleinFour`.
- `PaperLib.GardenAlgebra.skew_signedPermToMatrix_iff`, `PaperLib.GardenAlgebra.signedPermToMatrix_sq_eq_neg_one_iff`, `PaperLib.GardenAlgebra.exists_skew_signedPermToMatrix`, `PaperLib.GardenAlgebra.not_skew_signedPermToMatrix_one`, `PaperLib.GardenAlgebra.gardenAlgebra_signedPerm_quartet`, `PaperLib.GardenAlgebra.exists_gardenAlgebra_in_permQuartet`, `PaperLib.GardenAlgebra.chiralMultiplet_quartet`, `PaperLib.GardenAlgebra.chiralMultiplet_dual_quartet`.
- `PaperLib.GardenAlgebra.hodgeStarPerm`, `PaperLib.GardenAlgebra.hodgeStarPerm_apply`, `PaperLib.GardenAlgebra.hodgeStarQuartet`, `PaperLib.GardenAlgebra.mem_hodgeStarQuartet_iff`, `PaperLib.GardenAlgebra.hodgeStarQuartet_permQuartet_zero`, `PaperLib.GardenAlgebra.hodgeStarQuartet_permQuartet_one`, `PaperLib.GardenAlgebra.hodgeStarQuartet_permQuartet_two`, `PaperLib.GardenAlgebra.hodgeStarQuartet_permQuartet_three`, `PaperLib.GardenAlgebra.hodgeStarQuartet_permQuartet_four`, `PaperLib.GardenAlgebra.hodgeStarQuartet_permQuartet_five`, `PaperLib.GardenAlgebra.hodgeStarQuartet_realized_by_inv`.

**Literature-linked results**

- *theorem, close match* — Partition of `S₄` into the six `V₄`-coset quartets, characterization of skew-symmetric `4 × 4` signed permutation matrices (`M² = -I₄`), theorem that every `(4, 4)` signed-permutation Garden algebra lies in a single quartet, and Hodge-star involutivity. (37 declarations; Faux & Gates 2005; Doran, Faux, Gates et al. 2008)

**Sources**: [Lawson & Michelsohn 1989](https://zbmath.org/?q=an:0688.57001), *Spin geometry*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Faux & Gates 2005](https://doi.org/10.1103/physrevd.71.065002), *Adinkras: A graphical technology for supersymmetric representation theory*; [Doran, Faux, Gates et al. 2008](https://doi.org/10.48550/arxiv.0806.0051), *Relating Doubly-Even Error-Correcting Codes, Graphs, and Irreducible Representations of N-Extended Supersymmetry*


### Jacobson Density for Subspaces, Left Primitive Bridges, and Maschke–Frobenius Decomposition

`PaperLib.RepresentationTheory.Algebra.JacobsonPrimitiveBurnside.SchurBurnsideDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/JacobsonPrimitiveBurnside/SchurBurnsideDensity.lean) · 26 public theorems · 10 definitions · 743 lines

This module develops structural results in noncommutative representation theory and semisimple rings on canonical Mathlib, TauCeti, and PaperLib carriers, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), directly reusing Mathlib's `jacobson_density` and `Module.Finite.toModuleEnd_moduleEnd_surjective` as well as TauCeti's `LinearIndependent.exists_smul_eq`, `TauCeti.toModuleEnd_moduleEnd_bijective`, and `IsSemisimpleRing.wedderburnPresentation`:

1. **Jacobson Density for Finitely Generated Subspaces**: extending `Module.End A V`-linear maps on finitely generated `Module.End A V`-submodules to scalar multiplication by an element of `A` (`PaperLib.RepresentationTheory.Algebra.jacobsonDensity_submodule_linearMap_interpolation`).
2. **Left Primitive Rings and the Wedderburn–Artin Bridge**: faithful primitive finite-tuple density interpolation, injectivity of the double centralizer map, elementwise two-sided ideal primeness, and the left Artinian primitive matrix characterization $A \simeq M_n(D)$.
3. **Maschke–Frobenius Central-Idempotent Decomposition**: central component $A$-submodules `z • M`, internal direct-sum decomposition of arbitrary left $A$-modules, canonical Wedderburn block idempotents, simple corner product decomposition $A \simeq \prod_i e_i A e_i$, and minimal two-sided block ideals.

**Main definitions**

- Inside `PaperLib.RepresentationTheory.Algebra`:
- `centralMulLinearMap`: left multiplication by a central element as an `A`-linear endomorphism of a left `A`-module `M`.
- `centralIdempotentComponent`: the central component `A`-submodule `z • M` determined by `z : Subring.center A`.
- `semisimpleBlockCount`, `semisimpleCentralIdempotent`, `semisimpleRingEquivPiCorner`, `semisimpleBlockIdeal`: canonical Wedderburn–Artin block count, primitive central idempotents, corner product isomorphism, and minimal block ideals of a semisimple ring `A`.

**Main results**

- Inside `PaperLib.RepresentationTheory.Algebra`:
- `jacobsonDensity_submodule_linearMap_interpolation`: realizing `Module.End A V`-linear maps on finitely generated subspaces by elements of `A`.
- `isLeftPrimitiveRing_dense_interpolation`, `jacobsonDensity_faithfulPrimitive_injective`, `isLeftPrimitiveRing_twoSidedIdeal_prime`, `exists_ringEquiv_matrix_of_isArtinianRing_of_isLeftPrimitiveRing`, `isLeftPrimitiveRing_iff_exists_ringEquiv_matrix_of_isArtinianRing`: primitive ring density, two-sided ideal primeness, and Artinian Wedderburn–Artin equivalence.
- `directSum_isInternal_centralIdempotentComponent`, `semisimpleBlockIdeal_isAtom`, `semisimpleModule_directSum_isInternal`, `maschkeFrobenius_centralIdempotent_decomposition`, `maschkeFrobenius_semisimpleAlgebra_decomposition`: Maschke–Frobenius central-idempotent decomposition for semisimple rings and algebras.

**Sources**: [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic Algebra. II*; [Lorenz 2008](https://doi.org/10.1007/978-0-387-72488-1), *Algebra. Volume II: Fields with Structure, Algebras and Advanced Topics*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Two-Dimensional Trace Recovery and Modular Brauer–Nesbitt Rigidity

`PaperLib.RepresentationTheory.Algebra.ModularTraceRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/ModularTraceRigidity.lean) · 4 public theorems · 3 definitions · 1,498 lines

This module establishes characteristic-free two-dimensional trace recovery from quadratic annihilation and nonzero determinant, finite-dimensional base-change descent for module homomorphisms, and complete two-dimensional modular Brauer–Nesbitt rigidity over finite prime fields $\mathbb{F}_p = \mathbb{Z}/p\mathbb{Z}$ (valid for all primes $p$, including $p = 2$).

**Main results**

- `PaperLib.RepresentationTheory.trace_eq_of_sq_sub_smul_add_det`: if $T \in \mathrm{End}_k(V)$ on a $2$-dimensional $k$-vector space satisfies $T^2 - a T + q \cdot \mathrm{id}_V = 0$ and $\det(T) = q \neq 0$, then $\mathrm{tr}(T) = a$.
- `PaperLib.RepresentationTheory.exists_nonzero_linearMap_of_baseChange`: descent of nonzero $(K \otimes_k A)$-linear maps $K \otimes_k M \to K \otimes_k N$ to nonzero $A$-linear maps $M \to_A N$ for finite-dimensional modules over a field $k$.
- `PaperLib.RepresentationTheory.nonempty_linearEquiv_of_repTrace_eq_of_isSimple_finrank_two`: two $2$-dimensional left $A$-modules over $\mathbb{F}_p$ with equal representation traces, one of which is simple, are both simple and $A$-linearly isomorphic.
- `PaperLib.RepresentationTheory.nonempty_linearEquiv_of_trace_eq_of_isSimple_finrank_two`: group/monoid representation corollary over $\mathbb{F}_p$.

**Literature-linked results**

- *theorem, related* — Theorems and structural identities for Two-Dimensional Trace Recovery and Modular Brauer–Nesbitt Rigidity. (4 declarations; Curtis & Reiner 2006)

**Sources**: [Curtis & Reiner 2006](https://doi.org/10.1090/chel/356), *Representation Theory of Finite Groups and Associative Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Tensor Product Filtrations and Subquotient Factor Isomorphisms

`PaperLib.RepresentationTheory.Algebra.SchurSuperalgebra.TensorFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Algebra/SchurSuperalgebra/TensorFiltration.lean) · 34 public theorems · 9 definitions · 723 lines

This module develops product filtration submodules `F_R(N, M) ≤ D ⊗[R] Dᵒ` on tensor products of modules over commutative semirings, canonical factor comparison maps from tensor products of subquotients into filtration quotients over commutative rings, and induced subquotient `R`-linear equivalences for direct-summand submodules admitting `R`-linear left inverses as well as arbitrary nested subspaces over fields. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.SchurSuperalgebra.tensorFiltrationSubmodule`: product filtration submodule `F_R(N, M) = LinearMap.range (TensorProduct.map N.subtype M.subtype)`.
- `PaperLib.SchurSuperalgebra.tensorFiltrationInnerMap`, `PaperLib.SchurSuperalgebra.tensorFiltrationFactorMap`: inner quotient map and canonical `R`-linear factor comparison map from `(N₂ ⧸ N₁.comap N₂.subtype) ⊗[R] (M₂ ⧸ M₁.comap M₂.subtype)` into `(D ⊗[R] Do) ⧸ (F_R(N₁, M₂) ⊔ F_R(N₂, M₁))`.
- `PaperLib.SchurSuperalgebra.tensorFiltrationSubquotientToMapEquiv`: canonical `R`-linear isomorphism identifying the filtration subquotient of `F_R(N₂, M₂)` with its quotient image.
- `PaperLib.SchurSuperalgebra.tensorFiltrationFactorEquivOfLeftInverse`, `PaperLib.SchurSuperalgebra.tensorFiltrationSubquotientEquivOfLeftInverse`: induced subquotient `R`-linear equivalences when `N₂ ↪ D` and `M₂ ↪ Do` admit `R`-linear left inverses.
- `PaperLib.SchurSuperalgebra.tensorFiltrationFactorEquiv`, `PaperLib.SchurSuperalgebra.tensorFiltrationSubquotientEquiv`: unconditional `K`-linear equivalences over any field `K`.

**Main results**

- `PaperLib.SchurSuperalgebra.tensorFiltrationSubmodule_eq_map₂`, `PaperLib.SchurSuperalgebra.tmul_mem_tensorFiltrationSubmodule`, `PaperLib.SchurSuperalgebra.tensorFiltrationSubmodule_bot_left`, `PaperLib.SchurSuperalgebra.tensorFiltrationSubmodule_bot_right`, `PaperLib.SchurSuperalgebra.tensorFiltrationSubmodule_top`, `PaperLib.SchurSuperalgebra.tensorFiltrationSubmodule_mono`, `PaperLib.SchurSuperalgebra.tensorFiltrationSubmodule_sup_le`, `PaperLib.SchurSuperalgebra.tensorFiltrationSubmodule_stable`, `PaperLib.SchurSuperalgebra.tensorFiltrationSubmodule_stable_left`, `PaperLib.SchurSuperalgebra.tensorFiltrationSubmodule_stable_right`: bilinear generation, pure-tensor membership, boundary laws, monotonicity, and endomorphism stability of product filtration submodules.
- `PaperLib.SchurSuperalgebra.eq_tensorFiltrationFactorMap_of_tmul`, `PaperLib.SchurSuperalgebra.tensorFiltrationFactorMap_range`: uniqueness on pure quotient tensors and image characterization of the factor comparison map.
- `PaperLib.SchurSuperalgebra.tensorFiltrationFactorMap_injective_of_leftInverse`, `PaperLib.SchurSuperalgebra.tensorFiltrationFactorMap_injective`: injectivity of the factor comparison map under linear left inverses over a commutative ring and unconditionally over a field.
- A concrete `ℤ × ℤ` example in the module further exhibits proper nested direct-summand submodules with a nontrivial filtration subquotient factor.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


