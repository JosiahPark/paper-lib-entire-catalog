# Integral Order

Area `PaperLib.RingTheory.IntegralOrder` of DeepMind's PaperLib: 10 modules, 271 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EichlerCancellation` | 38 | Maximal Orders, the Eichler Condition, and Swan–Jacobinski Cancellation |
| `LocalCommutatorApprox` | 1 | Local Nakayama–Matsushima Commutator Approximation |
| `LocalDivisionOrder` | 9 | Unique Maximal Order and DVR Structure of a Local Division Algebra |
| `LocalEichler` | 38 | Local Eichler Orders in `M₂(ℚ_[p])` |
| `LocalMatrixCommutator` | 1 | Dieudonné Gaussian Elimination over a Division Ring |
| `LocalMaximalOrder` | 12 | Local Maximal Orders, Conjugacy, Principality, and Unit Norm Surjectivity |
| `Matrix` | 57 | Functoriality, Direct Products, Matrix Orders, and Eichler Orders |
| `RightOrder` | 65 | Right Orders, Residual Colons, Brandt Invertibility, and Adelic Lattices |
| `SplittingSubfield` | 3 | Hensel Splitting Perturbation, Normal Generation of `SL_n`, and Eichler Splitting Subfields |
| `TraceDual` | 47 | Regular Trace Duality, Codifferents, and Order Discriminants |

### Maximal Orders, the Eichler Condition, and Swan–Jacobinski Cancellation

`PaperLib.RingTheory.IntegralOrder.EichlerCancellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralOrder/EichlerCancellation.lean) · 38 public theorems · 7 definitions · 1,016 lines

Maximal orders over integrally closed Noetherian domains, matrix subalgebras over noncommutative orders, the Eichler condition on central simple algebras over number fields, and Eichler and Swan–Jacobinski principal-lattice, conjugacy, and higher-rank freeness theorems over `ℚ`.

**Main declarations**

- `IntegralOrder.exists_isMaximalOrder`, `IntegralOrder.isIntegral_iff_exists_isMaximalOrder_mem`: existence of maximal orders and characterization of integral elements via maximal orders.
- `IntegralOrder.matrixOrderOver`, `IntegralOrder.isMaximalOrder_matrixOrderOver_iff`: entrywise matrix subalgebras `M_n(Λ)` and Morita preservation of maximality.
- `IntegralOrder.FailsEichlerCondition`, `IntegralOrder.SatisfiesEichlerCondition`, `IntegralOrder.satisfiesEichlerCondition_matrix_of_ge_two`: the Eichler condition and matrix stabilization.
- `IntegralOrder.eichler_leftLattice_principal_rat`, `IntegralOrder.eichler_maximalOrder_conjugacy_rat`, `IntegralOrder.swan_jacobinski_free_of_rank_ge_two_rat`: Eichler's principal left-lattice theorem over `ℚ`, maximal-order conjugacy, and Swan–Jacobinski freeness in rank `n ≥ 2`.

**Sources**: [Eichler 1938](https://doi.org/10.1007/bf01181104), *Über die Idealklassenzahl hyperkomplexer Systeme*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Jacobinski 1968](https://doi.org/10.1007/bf02391907), *Genera and decompositions of lattices over orders*; [Swan 1962](https://doi.org/10.2307/1970264), *Projective Modules Over Group Rings and Maximal Orders*; [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0117252-7), *Maximal Orders*


### Local Nakayama–Matsushima Commutator Approximation

`PaperLib.RingTheory.IntegralOrder.LocalCommutatorApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralOrder/LocalCommutatorApprox.lean) · 1 public theorems · 1 definitions · 1,347 lines

Over a nonarchimedean local field `E` of characteristic zero, this module proves the local Nakayama–Matsushima commutator approximation theorem under standard Lean axioms: for every finite-dimensional central simple `E`-algebra `A`, every `𝒪[E]`-order `Λ ⊆ A`, every norm-one unit `g : Aˣ` (`reducedNorm E A g = 1`), and every `k : ℕ`, there exists a commutator `c ∈ commutator Aˣ` such that `c - g ∈ 𝓂[E] ^ k • Λ`.

**Main results**

- `PaperLib.IntegralOrder.exists_commutator_mul_mem_pow_local`: local Nakayama–Matsushima commutator approximation `SL₁(E, A) ⊆ closure [Aˣ, Aˣ]`.

**Sources**: [Nakayama & Matsushima 1943](https://doi.org/10.3792/pia/1195573245), *Über die multiplikative Gruppe einer p-adischen Divisionsalgebra*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*


### Unique Maximal Order and DVR Structure of a Local Division Algebra

`PaperLib.RingTheory.IntegralOrder.LocalDivisionOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralOrder/LocalDivisionOrder.lean) · 9 public theorems · 3 definitions · 1,252 lines

Over a nonarchimedean local field `E`, every finite-dimensional central division `E`-algebra `D` contains a unique maximal `𝒪[E]`-order `𝒪_D`, characterized both as the integral elements over `𝒪[E]` and as `{x ∈ D | reducedNorm E D x ∈ 𝒪[E]}`. Moreover, `𝒪_D` is a noncommutative discrete valuation ring whose unique maximal two-sided ideal `P_D` is generated on both sides by a uniformizer `π` with `reducedNorm E D π` a uniformizer of `𝒪[E]`, `π ^ (deg E D) ∈ ϖ · 𝒪_Dˣ`, residue field `𝒪_D / P_D ≃ 𝓀[F]` for the unramified extension `F / E` of degree `deg E D`, and conjugation by `π` inducing a generator of `Gal(𝓀[F] / 𝓀[E])`.

**Main definitions**

- `PaperLib.IntegralOrder.localDivisionOrder`: the unique maximal `𝒪[E]`-order `𝒪_D` of a finite-dimensional central division `E`-algebra `D`.
- `PaperLib.IntegralOrder.localDivisionMaximalIdeal`: the unique maximal two-sided ideal `P_D` of `localDivisionOrder E D`.

**Main results**

- `PaperLib.IntegralOrder.mem_localDivisionOrder_iff_isIntegral`: integrality characterization of `localDivisionOrder E D`.
- `PaperLib.IntegralOrder.isMaximalOrder_localDivisionOrder` and `PaperLib.IntegralOrder.eq_localDivisionOrder_of_isMaximalOrder`: existence and uniqueness of the maximal `𝒪[E]`-order in `D`.
- `PaperLib.IntegralOrder.isUnit_localDivisionOrder_iff_notMem_maximalIdeal`: characterization of units of `localDivisionOrder E D`.
- `PaperLib.IntegralOrder.exists_uniformizer_localDivisionOrder`: noncommutative DVR structure of `localDivisionOrder E D` (uniformizer `π`, two-sided principality of `P_D`, ramification index `deg E D`, residue isomorphism `𝒪_D / P_D ≃ 𝓀[F]`, and Frobenius conjugation generator).

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*


### Local Eichler Orders in `M₂(ℚ_[p])`

`PaperLib.RingTheory.IntegralOrder.LocalEichler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralOrder/LocalEichler.lean) · 38 public theorems · 10 definitions · 1,177 lines

Local classification of Eichler `ℤ_[p]`-orders in `M₂(ℚ_[p])` (`[Fact p.Prime]`): `localUpperEichlerOrder p n` (`B_0(p^n ℤ_[p])`), maximal `ℤ_[p]`-orders via stabilized lattices (`isMaximalOrder_iff_exists_eq_conj_matrixOrder`), Theorem Eo (`[Voi21, p.372]`), and witnesses. All results in this module are proved under standard Lean axioms.

**Main declarations**

- `IntegralOrder.localUpperEichlerOrder`, `IntegralOrder.localUpperEichlerOrder_def`, `IntegralOrder.mem_localUpperEichlerOrder_iff`, `IntegralOrder.mem_localUpperEichlerOrder_iff_norm`, `IntegralOrder.localUpperEichlerOrder_zero`, `IntegralOrder.localUpperEichlerOrder_eq_inf`, `IntegralOrder.isEichlerOrder_localUpperEichlerOrder`, `IntegralOrder.localUpperEichlerOrder_isOrder`, `IntegralOrder.localUpperEichlerOrder_zero_isMaximalOrder`, `IntegralOrder.not_isMaximalOrder_localUpperEichlerOrder_of_pos`: local upper congruence Eichler orders `B_0(p^n ℤ_[p])`, norm characterization, and maximality at level `n = 0`.
- `IntegralOrder.traceZeroSubmodule`, `IntegralOrder.mem_traceZeroSubmodule_iff`, `IntegralOrder.localUpperEichlerOrderTraceZero`, `IntegralOrder.mem_localUpperEichlerOrderTraceZero_iff`, `IntegralOrder.localUpperEichlerOrderTraceZeroBasis`, `IntegralOrder.coe_localUpperEichlerOrderTraceZeroBasis_zero`, `IntegralOrder.coe_localUpperEichlerOrderTraceZeroBasis_one`, `IntegralOrder.coe_localUpperEichlerOrderTraceZeroBasis_two`, `IntegralOrder.det_localUpperEichlerOrderTraceZero_eq`: trace-zero quadratic lattice of `B_0(p^n ℤ_[p])` and its ternary determinant form.
- `IntegralOrder.standardPadicLattice`, `IntegralOrder.mem_standardPadicLattice_iff`, `IntegralOrder.isLattice_standardPadicLattice`, `IntegralOrder.standardPadicLatticeEquiv`, `IntegralOrder.standardPadicLatticeEquiv_apply`, `IntegralOrder.standardPadicLatticeEquiv_symm_apply`, `IntegralOrder.exists_isLattice_stabilized_of_isOrder`, `IntegralOrder.isLattice_eq_map_standardPadicLattice`, `IntegralOrder.exists_le_conj_matrixOrder_of_isOrder`, `IntegralOrder.isMaximalOrder_iff_exists_eq_conj_matrixOrder`: standard lattice `ℤ_[p]^2`, canonical `ℤ_[p]`-linear equivalence to `Fin 2 → ℤ_[p]`, and classification of maximal orders.
- `IntegralOrder.stepMaximalOrder`, `IntegralOrder.stepMaximalOrder_def`, `IntegralOrder.stepMaximalOrder_isMaximalOrder`, `IntegralOrder.stepMaximalOrder_zero`, `IntegralOrder.localUpperEichlerOrder_eq_inf_stepMaximalOrder`, `IntegralOrder.stepMaximalOrder_injective`, `IntegralOrder.localUpperEichlerOrder_le_stepMaximalOrder_iff`, `IntegralOrder.isMaximalOrder_and_localUpperEichlerOrder_le_iff`, `IntegralOrder.localUpperEichlerOrder_eq_inf_maximal_iff`, `IntegralOrder.eq_of_map_conjAlgEquiv_localUpperEichlerOrder_eq`, `IntegralOrder.tfae_isEichlerOrder_matrix_two_padicInt`: maximal overorders of `localUpperEichlerOrder p n`, endpoint rigidity, and Theorem Eo.
- `IntegralOrder.scalarPlusPrimeMatrixOrder`, `IntegralOrder.mem_scalarPlusPrimeMatrixOrder_iff`, `IntegralOrder.scalarPlusPrimeMatrixOrder_isOrder`, `IntegralOrder.not_isEichlerOrder_scalarPlusPrimeMatrixOrder`, `IntegralOrder.localUpperEichlerOrder_two_zero_isMaximalOrder`, `IntegralOrder.localUpperEichlerOrder_two_one_isEichlerOrder_and_not_isMaximalOrder`, `IntegralOrder.scalarPlusPrimeMatrixOrder_two_isOrder_and_not_isEichlerOrder`: concrete `2`-adic separation witnesses.

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Pizer 1973](https://doi.org/10.1515/crll.1973.264.76), *Type numbers of Eichler orders*


### Dieudonné Gaussian Elimination over a Division Ring

`PaperLib.RingTheory.IntegralOrder.LocalMatrixCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralOrder/LocalMatrixCommutator.lean) · 1 public theorems · 2 definitions · 398 lines

Factors every invertible `(n + 1) × (n + 1)` matrix over a characteristic-zero division ring `D` as a product of an element of the commutator subgroup `[GL_{n+1}(D), GL_{n+1}(D)]` and a single diagonal matrix `diag(d, 1, ..., 1)` (`d ∈ Dˣ`). Proved under standard Lean axioms.

**Main results**

- `PaperLib.IntegralOrder.diag0UnitHom`
- `PaperLib.IntegralOrder.exists_commutator_mul_diag0_matrix_divisionRing`

**Sources**: [Dieudonné 1943](https://doi.org/10.24033/bsmf.1348), *Les déterminants sur un corps non commutatif*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*


### Local Maximal Orders, Conjugacy, Principality, and Unit Norm Surjectivity

`PaperLib.RingTheory.IntegralOrder.LocalMaximalOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralOrder/LocalMaximalOrder.lean) · 12 public theorems · 1 definitions · 1,008 lines

Over a nonarchimedean local field `E`, this module establishes the structure theory of maximal `𝒪[E]`-orders in finite-dimensional central simple `E`-algebras, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.IntegralOrder.matrixLocalDivisionOrder`: the standard entrywise maximal `𝒪[E]`-order `M_m(𝒪_D) ⊆ M_m(D)`.

**Main results**

- `PaperLib.IntegralOrder.isPrincipalIdealRing_localDivisionOrder`, `PaperLib.IntegralOrder.isPrincipalIdealRing_matrixLocalDivisionOrder`, and `PaperLib.IntegralOrder.isPrincipalIdealRing_of_isMaximalOrder`: left-principality of ideals in every maximal `𝒪[E]`-order.
- `PaperLib.IntegralOrder.exists_maximalOrder_conj_matrixLocalDivisionOrder`, `PaperLib.IntegralOrder.exists_wedderburn_matrix_localDivisionOrder`, and `PaperLib.IntegralOrder.exists_conj_of_isMaximalOrder`: conjugacy of all maximal `𝒪[E]`-orders in a local central simple algebra.
- `PaperLib.IntegralOrder.exists_leftLattice_principal_local`: every full left lattice over a local maximal order is principal.
- `PaperLib.IntegralOrder.reducedNorm_matrix_diag_zero`: reduced norm of `diag(x, 1, ..., 1)` in `M_m(D)`.
- `PaperLib.IntegralOrder.reducedNorm_units_surjective_localMaximalOrder`: surjectivity of the reduced norm from `Λˣ` onto `𝒪[E]ˣ`.

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*


### Functoriality, Direct Products, Matrix Orders, and Eichler Orders

`PaperLib.RingTheory.IntegralOrder.Matrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralOrder/Matrix.lean) · 57 public theorems · 5 definitions · 956 lines

This module develops functoriality, opposite-algebra duality, direct-product decompositions, and binary intersections for `R`-orders, maximal `R`-orders, and Eichler `R`-orders in `F`-algebras building on `TauCeti.RingTheory.IntegralOrder.Basic` and `TauCeti.RingTheory.IntegralOrder.Maximal`, together with the arithmetic of standard matrix orders and upper congruence Eichler subalgebras (all proved under standard Lean axioms):

1. **Inner algebra automorphisms (`PaperLib.Units.conjAlgEquiv`)**: packages conjugation `x ↦ u * x * u⁻¹` by a unit `u : Aˣ` of an `R`-algebra `A` over a commutative semiring `R` as an `R`-algebra equivalence `A ≃ₐ[R] A`, with inverse `PaperLib.Units.conjAlgEquiv R u⁻¹`, identity law, and composition law.
2. **Eichler orders, isomorphism transport, opposite algebras, and direct products**: defines `PaperLib.IntegralOrder.IsEichlerOrder F Λ` as an intersection `O₁ ⊓ O₂` of two maximal `R`-orders over `F`, proves invariance of `IsOrder`, `IsMaximalOrder`, and `IsEichlerOrder` along `F`-algebra equivalences, inner automorphisms, and opposite algebras, and proves the full splitting of `IsOrder` and `IsMaximalOrder` in binary direct products `E₁ × E₂`.
3. **Intersections of orders and commutative rigidity**: proves that over a Noetherian ring `R` with fraction field `F`, binary intersections of `R`-orders (and hence all Eichler `R`-orders) are `R`-orders, while in commutative algebras whose integral closure is an `R`-order, Eichler orders coincide with maximal orders and with `integralClosure R E`.
4. **Standard matrix orders, upper congruence Eichler orders, and hierarchy witnesses**: defines `PaperLib.IntegralOrder.matrixOrder R F n` (`M_n(R) ⊆ M_n(F)`) and proves its maximality over any integrally closed domain `R` with fraction field `F` without trace or characteristic hypotheses; defines `PaperLib.IntegralOrder.eichlerUpperOrder R F I` (`B_0(I) ⊆ M_2(F)`), realizes principal congruence subalgebras `B_0(π R)` as intersections of `M_2(R)` with its conjugate by `PaperLib.IntegralOrder.diagOneElemUnit`, and exhibits concrete witnesses over `ℤ` and `ℚ` separating arbitrary subalgebras, orders, Eichler orders, and distinct maximal orders.

**Main declarations**

- `PaperLib.Units.conjAlgEquiv`, `PaperLib.Units.conjAlgEquiv_def`, `PaperLib.Units.conjAlgEquiv_apply`, `PaperLib.Units.conjAlgEquiv_symm_apply`, `PaperLib.Units.conjAlgEquiv_symm`, `PaperLib.Units.conjAlgEquiv_one`, `PaperLib.Units.conjAlgEquiv_mul`: unit conjugation as an `R`-algebra automorphism.
- `PaperLib.IntegralOrder.IsEichlerOrder`, `PaperLib.IntegralOrder.isEichlerOrder_def`, `PaperLib.IntegralOrder.isEichlerOrder_iff`: Eichler `R`-orders over `F`.
- `PaperLib.IntegralOrder.IsOrder.map_algEquiv`, `PaperLib.IntegralOrder.isOrder_map_algEquiv_iff`, `PaperLib.IntegralOrder.IsMaximalOrder.map_algEquiv`, `PaperLib.IntegralOrder.isMaximalOrder_map_algEquiv_iff`, `PaperLib.IntegralOrder.IsEichlerOrder.map_algEquiv`, `PaperLib.IntegralOrder.isEichlerOrder_map_algEquiv_iff`, `PaperLib.IntegralOrder.isOrder_map_conjAlgEquiv_iff`, `PaperLib.IntegralOrder.isMaximalOrder_map_conjAlgEquiv_iff`, `PaperLib.IntegralOrder.isEichlerOrder_map_conjAlgEquiv_iff`: isomorphism and conjugation transport.
- `PaperLib.IntegralOrder.isMaximalOrder_op_iff`, `PaperLib.IntegralOrder.isEichlerOrder_op_iff`: duality in the opposite algebra `Eᵐᵒᵖ`.
- `PaperLib.IntegralOrder.IsOrder.fst`, `PaperLib.IntegralOrder.IsOrder.snd`, `PaperLib.IntegralOrder.le_prod_map_fst_snd`, `PaperLib.IntegralOrder.IsOrder.prod`, `PaperLib.IntegralOrder.isOrder_prod_iff`, `PaperLib.IntegralOrder.IsMaximalOrder.prod`, `PaperLib.IntegralOrder.isMaximalOrder_prod_iff`, `PaperLib.IntegralOrder.eq_prod_map_fst_snd_of_isMaximalOrder`, `PaperLib.IntegralOrder.isMaximalOrder_fst_of_isMaximalOrder`, `PaperLib.IntegralOrder.isMaximalOrder_snd_of_isMaximalOrder`: direct-product splitting.
- `PaperLib.IntegralOrder.IsMaximalOrder.isEichlerOrder`, `PaperLib.IntegralOrder.IsOrder.inf`, `PaperLib.IntegralOrder.IsEichlerOrder.isOrder`, `PaperLib.IntegralOrder.isEichlerOrder_iff_isMaximalOrder_of_isOrder_integralClosure`, `PaperLib.IntegralOrder.isEichlerOrder_iff_eq_integralClosure`: intersections and commutative rigidity.
- `PaperLib.IntegralOrder.matrixOrder`, `PaperLib.IntegralOrder.mem_matrixOrder_iff`, `PaperLib.IntegralOrder.single_one_mem_matrixOrder`, `PaperLib.IntegralOrder.toSubmodule_matrixOrder`, `PaperLib.IntegralOrder.matrixOrder_isOrder`, `PaperLib.IntegralOrder.matrixOrder_isMaximalOrder`: standard matrix orders and maximality.
- `PaperLib.IntegralOrder.eichlerUpperOrder`, `PaperLib.IntegralOrder.mem_eichlerUpperOrder_iff`, `PaperLib.IntegralOrder.eichlerUpperOrder_le_matrixOrder`, `PaperLib.IntegralOrder.eichlerUpperOrder_top`, `PaperLib.IntegralOrder.diagOneElemUnit`, `PaperLib.IntegralOrder.eichlerUpperOrder_span_singleton_eq_inf`, `PaperLib.IntegralOrder.isEichlerOrder_eichlerUpperOrder_span_singleton`, `PaperLib.IntegralOrder.eichlerUpperOrder_span_singleton_lt_matrixOrder`, `PaperLib.IntegralOrder.not_isMaximalOrder_eichlerUpperOrder_span_singleton`: upper congruence Eichler orders in `M_2(F)`.
- `PaperLib.IntegralOrder.not_isOrder_bot_matrix_fin_two`, `PaperLib.IntegralOrder.groupRing_int_zmod_two_isOrder_and_not_isEichlerOrder`, `PaperLib.IntegralOrder.exists_isOrder_and_not_isEichlerOrder`, `PaperLib.IntegralOrder.eichlerUpperOrder_int_two_isEichlerOrder_and_not_isMaximalOrder`, `PaperLib.IntegralOrder.exists_isEichlerOrder_and_not_isMaximalOrder`, `PaperLib.IntegralOrder.matrixOrder_int_fin_two_ne_conj_two`: concrete `[Nontrivial]` witnesses over `ℤ` and `ℚ`.

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Pizer 1973](https://doi.org/10.1515/crll.1973.264.76), *Type numbers of Eichler orders*


### Right Orders, Residual Colons, Brandt Invertibility, and Adelic Lattices

`PaperLib.RingTheory.IntegralOrder.RightOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralOrder/RightOrder.lean) · 65 public theorems · 7 definitions · 948 lines

For a commutative semiring `R` and a (not necessarily commutative) `R`-algebra `E`, an `R`-submodule `M ⊆ E` carries two multiplicative stabilizer orders and three noncommutative residual operations:

- The **right order** `Submodule.rightOrder M` (`\mathcal{O}_r(M) = \{x \in E \mid M x \subseteq M\}`), complementing `Submodule.leftOrder M` from `TauCeti.RingTheory.IntegralOrder.LeftOrder`.
- The **left and right residual colons** `Submodule.leftColon M N` (`(M :_\ell N)`) and `Submodule.rightColon M N` (`(M :_r N)`), satisfying the Galois adjunctions `P ≤ M.leftColon N ↔ P * N ≤ M` and `P ≤ M.rightColon N ↔ N * P ≤ M`, together with the **two-sided quasi-inverse** `Submodule.quasiInverse M` (`M^\vee = \{x \in E \mid M x M \subseteq M\}`), which simultaneously equals `(O_l(M) :_r M)` and `(O_r(M) :_l M)`.
- **Opposite duality, central rescaling, unit translation, and the lattice right-order theorem** (`Submodule.rightOrder_isOrder`), showing that over a Noetherian domain `R` with fraction field `F`, the right order of any full `R`-lattice in an `F`-algebra `E` is an `R`-order in `E`.
- **Brandt sided invertibility** `Submodule.IsSidedInvertible M` (`M * M.quasiInverse = O_l(M) ∧ M.quasiInverse * M = O_r(M)`), compatible-witness uniqueness, involutive duality on `M.quasiInverse`, Brandt's compatible product law when `M.rightOrder = N.leftOrder`, and sided invertibility of unit translates `u • Λ`.
- **Adelic multiplicator orders** (`TauCeti.OrderIdeles.rightOrder_lattice` and `TauCeti.OrderIdeles.leftOrder_leftLattice`), proving that over a Dedekind domain `A` that is not a field, every glued finite-idele lattice `I(α)` of a spanning `A`-subalgebra `Λ ⊆ B` has exact right order `Λ` (and every left lattice `I_l(α)` has exact left order `Λ`).
- **Concrete `[Nontrivial]` lattice separation witnesses** over `ℤ` and `ℚ`: the explicit unit translate `diag(1, 2) • M_2(ℤ)` in `M_2(ℚ)`, which is a sided-invertible `ℤ`-lattice with `leftOrder ≠ rightOrder`, and the index-`2` full `ℤ`-lattice `Submodule.evenSumLattice` in `Fin 3 → ℚ` that fails to be sided-invertible.

**Main declarations**

- `Submodule.rightOrder`, `Submodule.mem_rightOrder_iff`, `Submodule.le_rightOrder_iff`, `Subalgebra.rightOrder_toSubmodule`, `Submodule.rightOrder_isOrder`: right order of an `R`-submodule, universal right-multiplier adjunction, and the lattice right-order theorem.
- `Submodule.leftColon`, `Submodule.rightColon`, `Submodule.quasiInverse`, `Submodule.quasiInverse_eq_rightColon_leftOrder`, `Submodule.quasiInverse_eq_leftColon_rightOrder`: one-sided residual colons and symmetric two-sided quasi-inverse.
- `Submodule.op_rightOrder`, `Submodule.op_leftOrder`, `Submodule.rightOrder_smul`, `Submodule.rightOrder_pointwise_smul_unit`, `Submodule.mem_leftOrder_pointwise_smul_unit_iff`, `Submodule.leftOrder_pointwise_smul_unit`: opposite-algebra duality, central right-regular rescaling, and left unit translation laws.
- `Submodule.IsSidedInvertible`, `Submodule.eq_quasiInverse_of_compatible`, `Submodule.isSidedInvertible_iff_exists`, `Submodule.IsSidedInvertible.quasiInverse`, `Submodule.IsSidedInvertible.mul`, `Submodule.leftOrder_pointwise_smul_unit_toSubmodule`, `Submodule.rightOrder_pointwise_smul_unit_toSubmodule`, `Submodule.isSidedInvertible_pointwise_smul_unit_toSubmodule`: Brandt sided invertibility, involutive duality, compatible multiplication, and unit translates.
- `TauCeti.OrderIdeles.rightOrder_lattice`, `TauCeti.OrderIdeles.leftOrder_leftLattice`: exact right and left multiplicator orders of adelically glued finite-idele lattices.
- `Submodule.isSidedInvertible_and_leftOrder_ne_rightOrder_diagTwo_matrixOrder`, `Submodule.exists_isLattice_isSidedInvertible_leftOrder_ne_rightOrder`, `Submodule.evenSumLattice`, `Submodule.isLattice_evenSumLattice`, `Submodule.not_isSidedInvertible_evenSumLattice`, `Submodule.exists_isLattice_not_isSidedInvertible`: nontrivial positive and negative lattice witnesses separating left/right orders and full lattices from sided-invertible lattices.

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0117252-7), *Maximal Orders*


### Hensel Splitting Perturbation, Normal Generation of `SL_n`, and Eichler Splitting Subfields

`PaperLib.RingTheory.IntegralOrder.SplittingSubfield` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralOrder/SplittingSubfield.lean) · 3 public theorems · 4 definitions · 1,488 lines

Three algebraic and number-theoretic building blocks for Eichler strong approximation over `ℚ` (proved under standard Lean axioms):

- `PaperLib.IntegralOrder.exists_splitting_perturbation_bound`: over any char-0 nonarchimedean local field `E`, monic polynomials `g ∈ 𝒪[E][X]` of degree `n ≥ 1` sufficiently `𝓂[E]`-adically close to `∏_{i < n} (X - i)` have `n` pairwise distinct roots in `𝒪[E]`.
- `PaperLib.IntegralOrder.eq_top_of_mem_transvection_of_conj_gl`: over any field `F` and `n ≥ 2`, any `GL_n(F)`-normal subgroup `H ≤ SL_n(F)` containing a nontrivial transvection equals `SL_n(F)`.
- `PaperLib.IntegralOrder.exists_splitting_subfield_eichler_rat`: for a central simple `ℚ`-algebra `A` of degree `n ≥ 2` satisfying the Eichler condition and splitting at a finite place `v₀`, constructs an infinite-order `ℤ`-integral norm-1 unit `η ∈ Aˣ` and a norm-1 unit `ξ ∈ Aˣ` clearing into a `ℤ`-order by a power of `p₀ ∈ v₀` with hyperbolic diagonalization at `v₀`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_splitting_perturbation_bound`, `eq_top_of_mem_transvection_of_conj_gl`, `exists_splitting_subfield_eichler_rat`

**Sources**: [Eichler 1938](https://doi.org/10.1007/bf01181104), *Über die Idealklassenzahl hyperkomplexer Systeme*; [Kneser 1965](https://doi.org/10.1515/crll.1965.218.190), *Starke Approximation in algebraischen Gruppen. I*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*


### Regular Trace Duality, Codifferents, and Order Discriminants

`PaperLib.RingTheory.IntegralOrder.TraceDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralOrder/TraceDual.lean) · 47 public theorems · 3 definitions · 925 lines

This module develops Frobenius symmetry and matrix evaluation for the regular trace bilinear form `Algebra.regularTraceForm`, the regular trace dual `TauCeti.IntegralOrder.regularTraceDual` and codifferent `TauCeti.IntegralOrder.codifferent`, and the basis-independent order discriminant submodule `TauCeti.IntegralOrder.discrSubmodule`:

- **Frobenius symmetry and matrix trace**: over any commutative ring $R$ and $R$-algebra $S$, the regular trace form $B_{S/R}(x, y) = \mathrm{Tr}_{S/R}(L_{xy})$ is symmetric (`Algebra.regularTraceForm_comm`, `Algebra.isSymm_regularTraceForm`, `Algebra.flip_regularTraceForm`), Frobenius-associative (`Algebra.regularTraceForm_mul_left`, `Algebra.regularTraceForm_mul_right`), invariant under $R$-algebra equivalences (`Algebra.regularTraceForm_algEquiv`), and evaluates on $M_n(R)$ to $|n| \cdot \mathrm{tr}(A C)$ (`Algebra.trace_lmul_matrix`, `Algebra.trace_mul_matrix`, `Algebra.regularTraceForm_matrix_apply`).
- **Regular trace duals and codifferents**: relative to a scalar tower $R \to F \to E$ with $F$ a field, dualizing an $R$-submodule $M \subseteq E$ against `Algebra.regularTraceForm F E` defines `TauCeti.IntegralOrder.regularTraceDual` and, on $R$-subalgebras, `TauCeti.IntegralOrder.codifferent`. We establish antitonicity, left-order and right-multiplier swap laws, two-sided $\Lambda$-bimodule stability, containment $\Lambda \le \Lambda^\sharp$ and the self-duality maximality criterion over integrally closed domains, full-lattice preservation over Noetherian base rings, double duality $(M^\sharp)^\sharp = M$ for free lattices, and the exact left-order identity $\mathcal{O}_\ell(\Lambda^\sharp) = \Lambda$ (`TauCeti.IntegralOrder.leftOrder_codifferent`).
- **Order discriminant submodules, rigidity, and squarefree maximality**: for an $F$-algebra $E$, `TauCeti.IntegralOrder.discrSubmodule` spans all $d \times d$ regular-trace Gram determinants ($d = \mathrm{finrank}_F E$) of tuples in $\Lambda$. We prove monotonicity, $F$-algebra isomorphism invariance, integrality containment in $1 \subseteq F$, single-generator basis and transition-matrix determinant formulas, nondegeneracy and characteristic-zero semisimplicity characterizations over principal ideal domains, discriminant rigidity (`TauCeti.IntegralOrder.eq_of_le_of_discrSubmodule_eq`), squarefree-discriminant maximality (`TauCeti.IntegralOrder.isMaximalOrder_of_squarefree_det`), and concrete $\mathbb{Z}$/$\mathbb{Q}$ and $M_2(\mathbb{Q})$ separation witnesses.

**Main declarations**

- `Algebra.regularTraceForm_comm`, `Algebra.isSymm_regularTraceForm`, `Algebra.flip_regularTraceForm`, `Algebra.regularTraceForm_mul_left`, `Algebra.regularTraceForm_mul_right`, `Algebra.regularTraceForm_algEquiv`, `Algebra.trace_lmul_matrix`, `Algebra.trace_mul_matrix`, `Algebra.regularTraceForm_matrix_apply`: Frobenius symmetry, associativity, isomorphism invariance, and matrix evaluation of `Algebra.regularTraceForm`.
- `TauCeti.IntegralOrder.regularTraceDual`, `TauCeti.IntegralOrder.codifferent`: regular trace dual of an $R$-submodule and codifferent of an $R$-subalgebra.
- `TauCeti.IntegralOrder.isMaximalOrder_of_codifferent_eq`, `TauCeti.IntegralOrder.isLattice_regularTraceDual`, `TauCeti.IntegralOrder.regularTraceDual_regularTraceDual`, `TauCeti.IntegralOrder.leftOrder_codifferent`: self-dual maximality, Noetherian lattice preservation, double duality, and exact left order of the codifferent.
- `TauCeti.IntegralOrder.discrSubmodule`, `TauCeti.IntegralOrder.discrSubmodule_eq_span_singleton_of_basis`, `TauCeti.IntegralOrder.det_toMatrix_regularTraceForm_eq_mul_sq_of_le`, `TauCeti.IntegralOrder.discrSubmodule_ne_bot_iff_nondegenerate`, `TauCeti.IntegralOrder.discrSubmodule_ne_bot_iff_isSemisimpleRing`: order discriminant submodule, basis and transition formulas, and nondegeneracy/semisimplicity criteria.
- `TauCeti.IntegralOrder.eq_of_le_of_discrSubmodule_eq`, `TauCeti.IntegralOrder.isMaximalOrder_of_squarefree_det`: discriminant rigidity and squarefree maximality over principal ideal domains.
- `TauCeti.IntegralOrder.codifferent_bot_int_rat`, `TauCeti.IntegralOrder.discrSubmodule_bot_int_rat`, `TauCeti.IntegralOrder.exists_isOrder_selfDual_codifferent`, `TauCeti.IntegralOrder.half_one_mem_codifferent_matrixOrder_fin_two`, `TauCeti.IntegralOrder.half_one_notMem_matrixOrder_fin_two`, `TauCeti.IntegralOrder.lt_codifferent_matrixOrder_fin_two`, `TauCeti.IntegralOrder.exists_isMaximalOrder_lt_codifferent`, `TauCeti.IntegralOrder.discrSubmodule_eichlerUpperOrder_int_two_lt_matrixOrder`: concrete `[Nontrivial]` self-dual, strict-codifferent, and discriminant-separation witnesses over $\mathbb{Z}$ and $\mathbb{Q}$.

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


