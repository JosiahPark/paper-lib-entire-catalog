# Differential Operator

Area `PaperLib.RingTheory.DifferentialOperator` of DeepMind's PaperLib: 5 modules, 181 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 40 | Basic Structure of Grothendieck Differential Operators |
| `JetDifferentialOperator` | 34 | Formal Differential and Integro-Differential Operators over Jet Space |
| `Localization` | 50 | Localization of Grothendieck Differential Operators and Localized Module Actions |
| `MvPolynomial` | 18 | Grothendieck Differential Operators on Multivariate Polynomial Rings |
| `TwistedCommutator` | 39 | Twisted Scalar Commutators and Alternating Subset Expansions |

### Basic Structure of Grothendieck Differential Operators

`PaperLib.RingTheory.DifferentialOperator.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferentialOperator/Basic.lean) · 40 public theorems · 3 definitions · 596 lines

Let `A` be a commutative `R`-algebra and let `M`, `N` be `A`-modules with compatible `R`-actions (`N` an additive abelian group). Building on `TauCeti.smulCommutator`, `TauCeti.differentialOperators`, and `TauCeti.commutatorSymbol`, this module develops the basic structural properties of linear differential operators of finite order:

- the `R`-linear equivalence `DifferentialOperator.zeroEquiv` identifying operators of order at most `0` with `A`-linear maps `M →ₗ[A] N`, stability under pre- and post-composition with `A`-linear maps, and transport `LinearEquiv.conjDifferentialOperators` across `A`-linear equivalences;
- the pointwise second-difference criterion `DifferentialOperator.mem_one_iff_second_difference` for first-order operators between arbitrary `A`-modules, together with first-order module and tensor connections (`DifferentialOperator.mem_one_of_connection_leibniz`, `DifferentialOperator.commutatorSymbol_one_of_connection_leibniz`, `DifferentialOperator.mem_one_of_tensor_connection`);
- exactness `DifferentialOperator.exact_inclusion_commutatorSymbol` of the filtration inclusion followed by the commutator symbol;
- the derivation law `DifferentialOperator.smulCommutator_lie` for associative Lie brackets of endomorphisms, order reduction `DifferentialOperator.lie_mem` for differential endomorphisms of `A`, and the first-order Lie subalgebra `DifferentialOperator.lieSubalgebraOne`;
- concrete filtration and Lie bracket witnesses on `ℤ[X]` over `ℤ`.

**Main declarations**

- `DifferentialOperator.zeroEquiv`: canonical `R`-linear equivalence `differentialOperators R A M N 0 ≃ₗ[R] (M →ₗ[A] N)`.
- `DifferentialOperator.apply_eq_smul_one_of_mem_zero`: an order-zero operator `A →ₗ[R] N` acts by `x ↦ x • Q 1`.
- `DifferentialOperator.smulCommutator_comp_lsmul`, `DifferentialOperator.comp_lsmul_mem`, `DifferentialOperator.comp_restrictScalars_mem`, `DifferentialOperator.restrictScalars_comp_mem`: commutation with scalar multiplication and order stability under `A`-linear composition.
- `DifferentialOperator.smulCommutator_conj_linearEquiv`, `DifferentialOperator.conj_linearEquiv_mem_iff`, `LinearEquiv.conjDifferentialOperators`: transport of differential operators across `A`-module linear equivalences.
- `DifferentialOperator.smulCommutator_smulCommutator_apply`, `DifferentialOperator.mem_one_iff`, `DifferentialOperator.mem_one_iff_second_difference`: second-difference expansion and characterization of first-order operators.
- `DifferentialOperator.smulCommutator_eq_of_connection_leibniz`, `DifferentialOperator.mem_one_of_connection_leibniz`, `DifferentialOperator.commutatorSymbol_one_of_connection_leibniz`, `DifferentialOperator.mem_one_of_tensor_connection`: first-order module and tensor connections.
- `DifferentialOperator.exact_inclusion_commutatorSymbol`: exactness of the submodule inclusion into order `m + 1` followed by `commutatorSymbol R A M N (m + 1)`.
- `DifferentialOperator.smulCommutator_lie`, `DifferentialOperator.lie_eq_smulCommutator_of_mem_zero_right`, `DifferentialOperator.lie_eq_neg_smulCommutator_of_mem_zero_left`, `DifferentialOperator.lie_eq_zero_of_mem_zero`, `DifferentialOperator.lie_mem_succ_left`, `DifferentialOperator.lie_mem_succ_right`, `DifferentialOperator.lie_mem`, `DifferentialOperator.lieSubalgebraOne`: associative Lie brackets and first-order Lie subalgebra.
- `DifferentialOperator.id_mem_zero_intPolynomial`, `DifferentialOperator.derivative_mem_one_intPolynomial`, `DifferentialOperator.smulCommutator_derivative_X_one_intPolynomial`, `DifferentialOperator.derivative_notMem_zero_intPolynomial`, `DifferentialOperator.lie_derivative_sq_lsmul_X_eq_two_derivative_intPolynomial`, `DifferentialOperator.lie_derivative_sq_lsmul_X_mem_one_intPolynomial`, `DifferentialOperator.lie_derivative_sq_lsmul_X_notMem_zero_intPolynomial`: strict filtration and Lie commutator witnesses on `ℤ[X]`.

**Literature-linked results**

- *theorem, close match* — Establishes scalar-commutator identities, conjugation invariance, the second-difference criterion for order-one differential operators, and connection-Leibniz symbol formulas. (6 declarations; Grothendieck & Dieudonné 1967; Coutinho 1995)

**Sources**: [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Formal Differential and Integro-Differential Operators over Jet Space

`PaperLib.RingTheory.DifferentialOperator.JetDifferentialOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferentialOperator/JetDifferentialOperator.lean) · 34 public theorems · 15 definitions · 434 lines

This module defines the additive group of formal linear differential operators `JetDiffOp R` ($\sum_k a_k D_x^k$ with coefficients $a_k \in R[X_n : n \in \mathbb{N}]$), their $R$-linear action on `MvPolynomial ℕ R`, and the additive group `JetIntDiffOp R` pairing a local formal differential operator with a nonlocal tensor-product term in `MvPolynomial ℕ R ⊗[R] MvPolynomial ℕ R`, together with the canonical bridge proving that bounded-order differential operators act as elements of `TauCeti.differentialOperators`.

**Main definitions**

- `MvPolynomial.JetDiffOp`: formal differential operators $\sum_k a_k D_x^k$ over `MvPolynomial ℕ R`.
- `MvPolynomial.JetIntDiffOp`: additive carrier pairing a local formal differential operator in `JetDiffOp R` with a nonlocal term in `MvPolynomial ℕ R ⊗[R] MvPolynomial ℕ R`.

**Main theorems**

- `MvPolynomial.JetDiffOp.toLinearMap_mem_differentialOperators`: if all nonzero coefficients of `P` have order `≤ m`, then its linear action on `MvPolynomial ℕ R` lies in `TauCeti.differentialOperators R (MvPolynomial ℕ R) (MvPolynomial ℕ R) (MvPolynomial ℕ R) m`.
- `MvPolynomial.JetDiffOp.toLinearMap_term_mem_differentialOperators`, `MvPolynomial.JetDiffOp.toLinearMap_ofPoly_mem_differentialOperators`, and `MvPolynomial.JetDiffOp.toLinearMap_dxPow_mem_differentialOperators`: specializations for single-term, multiplication, and pure derivative operators.
- `MvPolynomial.JetDiffOp.toLinearMap_dxPow_one_not_mem_differentialOperators_zero`: over any nontrivial commutative ring `R`, $D_x$ maps $X_0$ to $X_1 \neq 0$ and does not lie in order `0`.

**Literature-linked results**

- *theorem, related* — Proves evaluation formulas for formal jet differential operators and verifies that their induced linear maps lie in Grothendieck's differential operator filtration. (5 declarations; Grothendieck & Dieudonné 1967; Coutinho 1995)

**Sources**: [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Rosenkranz & Regensburger 2007](https://doi.org/10.1016/j.jsc.2007.11.007), *Solving and factoring boundary problems for linear ordinary differential equations in differential algebras*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*


### Localization of Grothendieck Differential Operators and Localized Module Actions

`PaperLib.RingTheory.DifferentialOperator.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferentialOperator/Localization.lean) · 50 public theorems · 6 definitions · 903 lines

Let `R → A` be a commutative algebra and `M : Submonoid A`. Because any localization `A → B` at `M` is formally étale (`Algebra.FormallyEtale.of_isLocalization`), Grothendieck's filtered lifting (`DifferentialOperator.liftEndOfFormallyEtale`) and `Derivation.restrictOfFormallyEtaleEquiv` induce canonical `R`-algebra homomorphisms on `DifferentialOperator.endSubalgebra` and `DifferentialOperator.derivationMulSubalgebra`, as well as an action on `LocalizedModule M A`.

**Main declarations**

- `DifferentialOperator.endSubalgebraLocalizationAlgHom`: `R`-algebra homomorphism `endSubalgebra R A →ₐ[R] endSubalgebra R B` for `(M : Submonoid A) [IsLocalization M B]`, with defining, evaluation, filtration, `lsmulEndSubalgebraAlgHom`, derivation, uniqueness, and naturality APIs.
- `DifferentialOperator.derivationMulSubalgebraLocalizationAlgHom`: `R`-algebra homomorphism `derivationMulSubalgebra R A →ₐ[R] derivationMulSubalgebra R B` intertwining `endSubalgebraLocalizationAlgHom`, `lsmulAlgHom`, and extended derivations.
- `DifferentialOperator.localizedModuleEnd`: `R`-algebra homomorphism `endSubalgebra R A →ₐ[R] Module.End R (LocalizedModule M A)` with `mkLinearMap` and `lsmulEndSubalgebraAlgHom` formulas.
- `DifferentialOperator.localizedModuleMapOfUnit`, `DifferentialOperator.localizedModuleMapOfLE`, and their naturality theorems `localizedModuleMapOfUnit_localizedModuleEnd`, `map_localizedModuleEnd_of_map_mk_one`, `localizedModuleMapOfLE_localizedModuleEnd`.
- Non-degenerate witnesses on `ℚ[X]` localized at `Submonoid.powers Polynomial.X`.

**Literature-linked results**

- *theorem, close match* — Proves order-filtration preservation, derivation compatibility, injectivity over non-zero-divisors, and functoriality along localization inclusions for localized differential operators. (5 declarations; Grothendieck & Dieudonné 1967; Coutinho 1995)

**Sources**: [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Grothendieck Differential Operators on Multivariate Polynomial Rings

`PaperLib.RingTheory.DifferentialOperator.MvPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferentialOperator/MvPolynomial.lean) · 18 public theorems · 2 definitions · 698 lines

Following Grothendieck (EGA IV, §16.11.2), let `R` be an arbitrary commutative ring and `σ` be a type of indeterminates. Every multivariate Hasse--Schmidt derivative `MvPolynomial.hasseDeriv α` defines an `R`-linear Grothendieck differential operator on `R[X_i]_{i ∈ σ}` of order at most `α.degree`. Taking iterated commutators with left multiplication by the coordinate variables `X_i` yields dual evaluation functionals on the filtration `TauCeti.differentialOperators` that isolate individual Hasse--Schmidt coefficients, proving in arbitrary characteristic that `{hasseDeriv α}` is left `R[X_i]_{i ∈ σ}`-linearly independent for arbitrary `σ` and that, when `[Fintype σ]`, the subfamily `{hasseDeriv α | α.degree ≤ n}` forms a free `R[X_i]_{i ∈ σ}`-module basis of the differential operators of order at most `n`.

**Main declarations**

- `MvPolynomial.hasseDeriv_mem_differentialOperators`: every Hasse--Schmidt derivative `hasseDeriv α` belongs to `TauCeti.differentialOperators` of order `n` whenever `α.degree ≤ n`.
- `MvPolynomial.smulCommutator_X_hasseDeriv`: commutator `[hasseDeriv α, X_i]` equals `hasseDeriv (α - single i 1)` when `α i ≠ 0` and `0` otherwise.
- `MvPolynomial.iterSmulCommutatorX`: iterated commutator operator `∏_{i ∈ supp(β)} [·, X_i]^{β(i)}` on `Module.End R (MvPolynomial σ R)`.
- `MvPolynomial.iterSmulCommutatorX_def`, `MvPolynomial.iterSmulCommutatorX_zero`, `MvPolynomial.iterSmulCommutatorX_single`, `MvPolynomial.iterSmulCommutatorX_add`, `MvPolynomial.iterSmulCommutatorX_smul`: algebraic laws for `iterSmulCommutatorX`.
- `MvPolynomial.iterSmulCommutatorX_hasseDeriv`, `MvPolynomial.iterSmulCommutatorX_hasseDeriv_one`: action of `iterSmulCommutatorX β` on `hasseDeriv α` and Kronecker-delta pairing at `1`.
- `MvPolynomial.iterSmulCommutatorX_mem_differentialOperators`, `MvPolynomial.iterSmulCommutatorX_eq_zero_of_lt_degree`: order drop and vanishing above the operator order.
- `MvPolynomial.eq_zero_of_forall_iterSmulCommutatorX_one_eq_zero`: vanishing criterion for endomorphisms of `MvPolynomial σ R`.
- `MvPolynomial.degLeFinset`, `MvPolynomial.mem_degLeFinset`: finite set of multi-indices of total degree at most `n` when `[Fintype σ]`.
- `MvPolynomial.eq_sum_hasseDeriv_of_mem_differentialOperators`, `MvPolynomial.mem_differentialOperators_iff_exists_sum_hasseDeriv`, `MvPolynomial.linearIndependent_hasseDeriv`: Grothendieck Hasse--Schmidt basis theorem for differential operators on `MvPolynomial σ R`.
- `MvPolynomial.hasseDeriv_two_mem_differentialOperators_zmod_two`, `MvPolynomial.hasseDeriv_two_notMem_differentialOperators_one_zmod_two`: characteristic-`2` witness showing `hasseDeriv (single 0 2)` has exact differential-operator order `2` over `(ZMod 2)[X_0, X_1]`.

**Literature-linked results**

- *theorem, exact match* — Proves Grothendieck's theorem (EGA IV, §16.11.2) that multivariate Hasse-Schmidt derivatives form a basis of the filtered module of Grothendieck differential operators on R[X_i]. (5 declarations; Grothendieck & Dieudonné 1967; Matsumura 1987)

**Sources**: [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*


### Twisted Scalar Commutators and Alternating Subset Expansions

`PaperLib.RingTheory.DifferentialOperator.TwistedCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferentialOperator/TwistedCommutator.lean) · 39 public theorems · 3 definitions · 484 lines

Given commutative `R`-algebras `B` and `A`, a ring homomorphism `φ : B →+* A`, a `B`-module `M` with compatible `R`-action, and an `A`-module `N` (whose underlying additive monoid is an abelian group) with compatible `R`-action, Grothendieck's twisted scalar commutator `DifferentialOperator.smulCommutatorAlong R φ b` acts `R`-linearly on `M →ₗ[R] N` by sending `D` to `x ↦ D (b • x) - φ b • D x`, even when `φ` is not `R`-linear.

**Main declarations**

- `DifferentialOperator.smulCommutatorAlong`, `DifferentialOperator.smulCommutatorAlong_id`, `DifferentialOperator.smulCommutatorAlong_comm`, `DifferentialOperator.smulCommutatorAlong_mul_apply`: twisted scalar commutator along `φ : B →+* A`, agreement with `TauCeti.smulCommutator` along `RingHom.id A`, symmetry, and twisted product rule.
- `DifferentialOperator.iterSmulCommutatorAlong`, `DifferentialOperator.iterSmulCommutatorAlongFin`, `DifferentialOperator.iterSmulCommutatorAlong_perm`, `DifferentialOperator.iterSmulCommutatorAlongFin_comp_perm`: list- and tuple-indexed iterated twisted commutators and permutation symmetry.
- `DifferentialOperator.iterSmulCommutatorAlong_map_apply_eq_sum_powerset`, `DifferentialOperator.iterSmulCommutatorAlongFin_apply_eq_sum_powerset`, `DifferentialOperator.iterSmulCommutatorAlongFin_apply_eq_sum_powerset_compl`: alternating subset and complementary subset expansions along `φ`.
- `DifferentialOperator.list_prod_smulCommutator_apply_eq_sum_powerset`, `DifferentialOperator.list_prod_smulCommutator_apply_eq_sum_powerset_compl`, `DifferentialOperator.commutatorSymbol_apply_eq_sum_powerset`, `DifferentialOperator.commutatorSymbol_apply_eq_sum_powerset_compl`: untwisted subset expansions for `TauCeti.smulCommutator` and `TauCeti.commutatorSymbol`.

**Literature-linked results**

- *theorem, close match* — Proves pairwise commutativity of twisted scalar commutators and alternating powerset sum formulas for iterated commutators and commutator symbols. (5 declarations; Grothendieck & Dieudonné 1967)

**Sources**: [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


