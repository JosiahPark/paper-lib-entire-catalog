# Poisson

Area `PaperLib.RingTheory.Poisson` of DeepMind's PaperLib: 22 modules, 676 public theorems, 165 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AssociatedGraded/Basic` | 36 | Increasing `ℕ`-Filtrations, Associated Graded Algebras, and Almost-Commutative Filtrations |
| `AssociatedGraded/DifferentialOperator` | 23 | Symbol Poisson Algebra of Grothendieck Differential Operators and Witnesses |
| `AssociatedGraded/Semiclassical` | 11 | Graded Poisson Brackets and the Associated Graded Semiclassical Bracket |
| `Basic/Cohomology` | 28 | Poisson Derivations and Lichnerowicz First Poisson Cohomology |
| `Basic/Product` | 18 | Direct Products and Tensor Products of Poisson Algebras |
| `Basic/Subalgebra` | 50 | Casimir Scaling, Poisson Simplicity, and Poisson Subalgebras |
| `Enveloping` | 26 | Universal Enveloping Algebras of Poisson Algebras |
| `Free` | 37 | Free Poisson Algebras, Standard Grading, Veronese Subalgebras, and Localized Poisson Derivations |
| `FreeAbelianization` | 29 | Functoriality and Abelianization of Free Poisson Algebras |
| `Ideals/Basic` | 65 | Poisson Ideals, Ideal Brackets, Poisson Cores, and Poisson Primes |
| `Ideals/Dixmier` | 14 | Dixmier's Factorial Derivation Law, Dixmier–Goodearl Theorems, and Witnesses |
| `Localization` | 31 | Localization of Poisson Algebras and Zariski-Local Criteria |
| `Module/Basic` | 38 | Poisson Modules, Submodules, Morphisms, and Contragredient Duals |
| `Module/Cotangent` | 44 | Cartan Calculus on Kähler Differentials and the Cotangent Lie–Rinehart Algebra |
| `Module/Huebschmann` | 6 | Lie–Rinehart Modules and Huebschmann's Module Equivalence |
| `Noncommutative` | 36 | Non-Commutative Poisson Algebras |
| `Polynomial/Biderivation` | 17 | Universal Polynomial Biderivations and the Schouten–Jacobi Criterion |
| `Polynomial/Darboux` | 33 | Canonical Darboux Poisson Algebra, Fourier Symmetry, Center, and Simplicity |
| `Polynomial/Groenewold` | 28 | Groenewold's Polynomial Quantization No-Go Theorem and Kostant–Souriau Prequantization |
| `Polynomial/Jacobian` | 22 | Sklyanin–Polishchuk Jacobian Bracket and Klein $E_8$ Hypersurface Descent |
| `Quantization/FilteredQuantization` | 54 | Filtered Quantizations and Filtered Poisson Deformations |
| `Quantization/HamiltonianQuantization` | 30 | Hamiltonian Quantizations, Comomentum Kernels, and Central Uniqueness |

### Increasing `ℕ`-Filtrations, Associated Graded Algebras, and Almost-Commutative Filtrations

`PaperLib.RingTheory.Poisson.AssociatedGraded.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/AssociatedGraded/Basic.lean) · 36 public theorems · 15 definitions · 619 lines

For an increasing `ℕ`-filtration `F : ℕ → Submodule R A` on a unital associative `R`-algebra `A` satisfying `[IsRingFiltration F (Algebra.Filtration.prev F)]`, this module constructs the associated graded `R`-algebra `Algebra.Filtration.AssociatedGraded F = ⨁ n, GradedPiece F n` together with its principal symbol maps `principalSymbol` and `symbol`, functoriality `mapAssociatedGraded` along filtered `R`-algebra homomorphisms (`IsFilteredAlgHom`), and the almost-commutative and commutator-degree conditions `IsAlmostCommutative` and `HasCommutatorDegree F d` (`1 ≤ d`) inducing `CommRing (AssociatedGraded F)` without diamonds.

**Main declarations**

- `Algebra.Filtration.prev`, `Algebra.Filtration.isRingFiltration`, `Algebra.Filtration.GradedPiece`, `Algebra.Filtration.AssociatedGraded`, `Algebra.Filtration.principalSymbol`, `Algebra.Filtration.symbol`.
- `Algebra.Filtration.IsFilteredAlgHom`, `Algebra.Filtration.mapAssociatedGraded`, `Algebra.Filtration.IsAlmostCommutative`, `Algebra.Filtration.HasCommutatorDegree`, `Algebra.Filtration.instGCommRing`, `Algebra.Filtration.HasCommutatorDegree.commRingAssociatedGraded`, `Algebra.Filtration.isAlmostCommutative_iff_mul_comm`.

**Literature-linked results**

- *theorem, exact match* — Functoriality of gr(-) and equivalence of almost-commutativity with commutator degree ≥ 1. (4 declarations; McConnell & Robson 2001; Kassel 1995)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Symbol Poisson Algebra of Grothendieck Differential Operators and Witnesses

`PaperLib.RingTheory.Poisson.AssociatedGraded.DifferentialOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/AssociatedGraded/DifferentialOperator.lean) · 23 public theorems · 7 definitions · 472 lines

Building on `PaperLib.RingTheory.Poisson.AssociatedGraded.Semiclassical` and `PaperLib.RingTheory.DifferentialOperator.Basic`, this module equips Grothendieck's order filtration `TauCeti.differentialOperators R B B B` and the finite-order subalgebra `DifferentialOperator.endSubalgebra R B` with commutator degree `1` and degree-`-1` graded symbol Poisson brackets (`symbolPoissonBracket`, `endSymbolPoissonBracket`) intertwined by the canonical graded Poisson `R`-algebra isomorphism `associatedGradedEndEquiv`, together with concrete `ℤ[X]` and `R[X]` symbol calculations and `[Nontrivial R]` separation witnesses.

**Main declarations**

- `DifferentialOperator.instIsRingFiltrationDifferentialOperators`, `DifferentialOperator.hasCommutatorDegree_differentialOperators`, `DifferentialOperator.instIsAlmostCommutativeDifferentialOperators`.
- `DifferentialOperator.endSubalgebra`, `DifferentialOperator.endFiltration`, `DifferentialOperator.hasCommutatorDegree_endFiltration`, `DifferentialOperator.isFilteredAlgHom_endSubalgebra_val`, `DifferentialOperator.associatedGradedEndEquiv`.
- `DifferentialOperator.symbolPoissonBracket`, `DifferentialOperator.isGradedPoissonBracket_symbolPoissonBracket`, `DifferentialOperator.endSymbolPoissonBracket`, `DifferentialOperator.isGradedPoissonBracket_endSymbolPoissonBracket`, `DifferentialOperator.isPoissonAlgHom_associatedGradedEndEquiv`.
- `DifferentialOperator.lsmul_X_mem_zero_polynomial`, `DifferentialOperator.derivative_mem_one_polynomial`, `DifferentialOperator.symbolPoissonBracket_derivative_lsmul_X_polynomial`, `DifferentialOperator.symbolPoissonBracket_derivative_lsmul_X_intPolynomial`, `DifferentialOperator.endSymbolPoissonBracket_derivative_lsmul_X_intPolynomial`, `DifferentialOperator.not_hasCommutatorDegree_two_differentialOperators`, `DifferentialOperator.not_isGradedPoissonBracket_two_symbolPoissonBracket`, `DifferentialOperator.isFilteredAlgHom_and_not_isFilteredAlgHom_polynomial`.

**Literature-linked results**

- *theorem, exact match* — Degree −1 graded Poisson bracket property for symbols of differential operators and canonical bracket {∂_X, X} = 1. (4 declarations; McConnell & Robson 2001; Laurent-Gengoux, Pichereau & Vanhaecke 2013)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*


### Graded Poisson Brackets and the Associated Graded Semiclassical Bracket

`PaperLib.RingTheory.Poisson.AssociatedGraded.Semiclassical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/AssociatedGraded/Semiclassical.lean) · 11 public theorems · 4 definitions · 437 lines

Building on `PaperLib.RingTheory.Poisson.AssociatedGraded.Basic` and `PaperLib.Algebra.QuantizationMomentumMap.PoissonAlgebra`, this module defines graded Poisson brackets of homogeneous degree `-d` (`LinearMap.IsGradedPoissonBracket`) and constructs the unique semiclassical Poisson bracket `Algebra.Filtration.semiclassicalBracket` on `AssociatedGraded F` for any filtered `R`-algebra with `HasCommutatorDegree F d` (`1 ≤ d`), proving its Poisson axioms, grading, uniqueness from symbols, and functoriality under `mapAssociatedGraded`.

**Main declarations**

- `LinearMap.IsGradedPoissonBracket`, `LinearMap.isGradedPoissonBracket_iff`.
- `Algebra.Filtration.semiclassicalHomogeneous`, `Algebra.Filtration.semiclassicalBracket`, `Algebra.Filtration.semiclassicalBracket_def`, `Algebra.Filtration.semiclassicalBracket_symbol`, `Algebra.Filtration.semiclassicalBracket_symbol_of_lt`, `Algebra.Filtration.semiclassicalBracket_symbol_of_le`.
- `Algebra.Filtration.isPoissonBracket_semiclassicalBracket`, `Algebra.Filtration.isGradedPoissonBracket_semiclassicalBracket`, `Algebra.Filtration.eq_semiclassicalBracket_of_symbol`, `Algebra.Filtration.existsUnique_semiclassicalBracket`, `Algebra.Filtration.isPoissonAlgHom_mapAssociatedGraded`.

**Literature-linked results**

- *theorem, exact match* — Existence, uniqueness, graded Poisson bracket axioms, and functoriality of the associated graded semiclassical bracket. (4 declarations; Laurent-Gengoux, Pichereau & Vanhaecke 2013; Kassel 1995)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Poisson Derivations and Lichnerowicz First Poisson Cohomology

`PaperLib.RingTheory.Poisson.Basic.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Basic/Cohomology.lean) · 28 public theorems · 7 definitions · 319 lines

Building on `PaperLib.Algebra.QuantizationMomentumMap.PoissonAlgebra`, this module develops evaluation maps on derivations (`Derivation.evalLinear`), Poisson derivations (`Derivation.IsPoissonDerivation`), the Lie subalgebra `LinearMap.poissonDerivations` and Lie ideal of Hamiltonian derivations `LinearMap.IsPoissonBracket.hamiltonianLieIdeal`, Lichnerowicz first Poisson cohomology `LinearMap.IsPoissonBracket.FirstPoissonCohomology`, the four-term exact sequence `0 → Z_Pois(P) → P → Der_Pois(P) → H¹_Pois(P) → 0`, and `[Nontrivial R]` positive and negative separation witnesses.

**Main declarations**

- `Derivation.evalLinear`, `Derivation.IsPoissonDerivation`, `LinearMap.poissonDerivations`, `LinearMap.IsPoissonBracket.hamiltonianPoissonDerivation`, `LinearMap.IsPoissonBracket.commutator_hamiltonianPoissonDerivation`, `LinearMap.IsPoissonBracket.hamiltonianLieIdeal`, `LinearMap.IsPoissonBracket.FirstPoissonCohomology`, `LinearMap.IsPoissonBracket.exact_poissonCenter_hamiltonianPoissonDerivation`, `LinearMap.IsPoissonBracket.exact_hamiltonianPoissonDerivation_mkFirstPoissonCohomology`.

**Literature-linked results**

- *theorem, exact match* — Lie-homomorphism law [X_f, X_g] = X_{{f,g}} and exactness of the Casimir–Hamiltonian–H¹_π sequence. (4 declarations; Lichnerowicz 1977; Laurent-Gengoux, Pichereau & Vanhaecke 2013)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Dufour & Zung 2005](https://doi.org/10.1007/b137493), *Poisson Structures and Their Normal Forms*; [Lichnerowicz 1977](https://doi.org/10.4310/jdg/1214433987), *Les variétés de Poisson et leurs algèbres de Lie associées*


### Direct Products and Tensor Products of Poisson Algebras

`PaperLib.RingTheory.Poisson.Basic.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Basic/Product.lean) · 18 public theorems · 4 definitions · 426 lines

Building on `PaperLib.RingTheory.Poisson.Basic.Subalgebra`, this module constructs the direct product Poisson bracket (`LinearMap.prodPoisson`) and the characteristic-free tensor product Poisson bracket (`LinearMap.tensorPoisson`) on commutative `R`-algebras over an arbitrary commutative ring `R`, proves their universal product and coproduct properties (`LinearMap.prodPoissonAlgHomEquiv`, `LinearMap.IsPoissonBracket.isPoissonAlgHom_productMap_iff`), and provides `[Nontrivial R]` non-Casimir rescaling witnesses on the tensor square of the Heisenberg Lie-Poisson algebra.

**Main declarations**

- `LinearMap.prodPoisson`, `LinearMap.IsPoissonBracket.prodPoisson`, `LinearMap.isPoissonAlgHom_fst`, `LinearMap.isPoissonAlgHom_snd`, `LinearMap.isPoissonAlgHom_prod_iff`, `LinearMap.prodPoissonAlgHomEquiv`.
- `LinearMap.tensorPoisson`, `LinearMap.eq_tensorPoisson_of_tmul`, `LinearMap.existsUnique_tensorPoisson`, `LinearMap.IsPoissonBracket.tensorPoisson`, `LinearMap.isPoissonAlgHom_includeLeft`, `LinearMap.isPoissonAlgHom_includeRight`, `LinearMap.tensorPoisson_includeLeft_includeRight`, `LinearMap.IsPoissonBracket.isPoissonAlgHom_productMap_iff`.
- `LinearMap.not_mem_center_and_not_isPoissonBracket_casimirScale`, `LinearMap.not_jacobi_casimirScale_heisenberg_tensor`.

**Literature-linked results**

- *theorem, exact match* — Universal property of product Poisson algebras and existence, uniqueness, and bracket axioms for the tensor product Poisson structure. (4 declarations; Weinstein 1983; Laurent-Gengoux, Pichereau & Vanhaecke 2013)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Weinstein 1983](https://doi.org/10.4310/jdg/1214437787), *The local structure of Poisson manifolds*


### Casimir Scaling, Poisson Simplicity, and Poisson Subalgebras

`PaperLib.RingTheory.Poisson.Basic.Subalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Basic/Subalgebra.lean) · 50 public theorems · 5 definitions · 529 lines

Building on `PaperLib.Algebra.QuantizationMomentumMap.PoissonAlgebra`, this module develops bracket scaling and Casimir rescaling (`LinearMap.casimirScale`), derivation-pair brackets (`LinearMap.derivPairBracket`), Poisson simplicity (`LinearMap.IsPoissonSimple`), Poisson subalgebras (`LinearMap.IsPoissonSubalgebra`) and `Algebra.adjoin` generator extension criteria, and `[Nontrivial R]` positive and negative separation witnesses.

**Main declarations**

- `LinearMap.casimirScale`, `LinearMap.IsPoissonBracket.casimirScale`, `LinearMap.IsPoissonBracket.isPoissonIdeal_span_singleton_of_mem_poissonCenter`, `LinearMap.derivPairBracket`, `LinearMap.isPoissonBracket_derivPairBracket`, `LinearMap.isPoissonBracket_casimirScale_derivPairBracket`.
- `LinearMap.IsPoissonAlgHom.isPoissonIdeal_comap`, `LinearMap.IsPoissonAlgHom.symm_of_algEquiv`, `LinearMap.IsPoissonAlgHom.symm_of_bijective`, `LinearMap.IsPoissonSimple`, `LinearMap.isPoissonSimple_of_isField`, `LinearMap.isPoissonSimple_iff_of_bijective`, `LinearMap.IsPoissonSimple.of_algEquiv`.
- `LinearMap.IsPoissonSubalgebra`, `LinearMap.restrictSubalgebra`, `LinearMap.IsPoissonBracket.isPoissonSubalgebra_adjoin_iff`, `LinearMap.IsPoissonBracket.eq_iff_eq_on_generators`, `LinearMap.IsPoissonBracket.isPoissonAlgHom_iff_eq_on_generators`.

**Literature-linked results**

- *theorem, exact match* — Poisson subalgebra closure of the Casimir center and idealizer, generator check for Poisson homomorphisms, and simplicity of fields with zero bracket. (5 declarations; Laurent-Gengoux, Pichereau & Vanhaecke 2013; Vaisman 1994)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*


### Universal Enveloping Algebras of Poisson Algebras

`PaperLib.RingTheory.Poisson.Enveloping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Enveloping.lean) · 26 public theorems · 10 definitions · 588 lines

Building on `PaperLib.RingTheory.Poisson.Module.Basic` and `PaperLib.RingTheory.Poisson.Polynomial.Darboux`, this module constructs the associative universal enveloping algebra `LinearMap.PoissonEnveloping B` of a commutative `R`-algebra `P` equipped with an `R`-bilinear bracket `B : P →ₗ[R] P →ₗ[R] P`, proved under standard Lean axioms:

- Presentation of `B.PoissonEnveloping` as the quotient of `TensorAlgebra R (P × P)` by Umirbaev's five defining relations on the multiplicative generator map `B.poissonEnvelopingM : P →ₐ[R] B.PoissonEnveloping` and Hamiltonian generator map `B.poissonEnvelopingH : P →ₗ[R] B.PoissonEnveloping`.
- Universal property `B.poissonEnvelopingLift` and uniqueness `B.poissonEnveloping_algHom_ext` for compatible pairs `(f, g)` into any associative unital `R`-algebra, plus functoriality along Poisson algebra homomorphisms.
- Equivalence `B.poissonEnvelopingModuleEquiv` between left `B.PoissonEnveloping`-algebra actions extending the scalar `P`-action on a `P`-module `M` and Poisson module connections `{ conn : P →ₗ[R] Module.End R M // B.IsPoissonModule conn }`.
- Commutativity of `(0 : P →ₗ[R] P →ₗ[R] P).PoissonEnveloping` contrasted with non-commutativity and nontriviality of `(MvPolynomial.darbouxBracket R ι).PoissonEnveloping` over any nontrivial commutative ring `R` and nonempty index type `ι`.

**Main definitions**

- `LinearMap.PoissonEnvelopingRel`, `LinearMap.PoissonEnveloping`: defining relations and the quotient `R`-algebra `RingQuot (PoissonEnvelopingRel B)`.
- `LinearMap.poissonEnvelopingM`, `LinearMap.poissonEnvelopingH`: canonical multiplicative and Hamiltonian generator maps into `B.PoissonEnveloping`.
- `LinearMap.IsPoissonEnvelopingPair`, `LinearMap.poissonEnvelopingLift`, `LinearMap.IsPoissonAlgHom.poissonEnvelopingMap`: compatible enveloping pairs, universal lift, and functorial map on Poisson algebra homomorphisms.
- `LinearMap.poissonEnvelopingModuleEquiv`: equivalence between `B.PoissonEnveloping`-module actions extending scalar multiplication and Poisson module connections.

**Main results**

- `LinearMap.poissonEnvelopingH_bracket`, `LinearMap.poissonEnvelopingM_bracket`, `LinearMap.poissonEnvelopingH_mul`, `LinearMap.poissonEnvelopingH_one`, `LinearMap.poissonEnvelopingH_algebraMap`, `LinearMap.poissonEnveloping_induction`.
- `LinearMap.isPoissonEnvelopingPair_canonical`, `LinearMap.poissonEnveloping_algHom_ext`, `LinearMap.existsUnique_poissonEnveloping_algHom`, `PaperLib.LinearMap.IsPoissonAlgHom.poissonEnvelopingMap_id`, `PaperLib.LinearMap.IsPoissonAlgHom.poissonEnvelopingMap_comp`.
- `LinearMap.poissonEnveloping_mul_comm_zero`, `LinearMap.nontrivial_poissonEnveloping_darbouxBracket`, `LinearMap.exists_mul_ne_mul_poissonEnveloping_darbouxBracket`.

**Literature-linked results**

- *theorem, exact match* — Universal property of the Poisson enveloping algebra, commutativity for trivial bracket, and noncommutativity for the Darboux bracket. (4 declarations; Oh 1999; Laurent-Gengoux, Pichereau & Vanhaecke 2013)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Oh 1999](https://doi.org/10.1080/00927879908826556), *Poisson enveloping algebras*


### Free Poisson Algebras, Standard Grading, Veronese Subalgebras, and Localized Poisson Derivations

`PaperLib.RingTheory.Poisson.Free` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Free.lean) · 37 public theorems · 18 definitions · 1,190 lines

This module develops four interconnected algebraic constructions over arbitrary commutative rings `R` and fields `K`:

1. **Localized Poisson derivations** (`namespace Derivation`): every Poisson derivation `D : Derivation R P P` of `(P, B)` extends uniquely to a Poisson derivation `D.localization S T` of the localized Poisson algebra `(T, hB.localization S T)` at any multiplicative submonoid `S : Submonoid P`.
2. **Free Poisson algebras** (`FreePoissonAlgebra R σ`): modeled canonically as `SymmetricAlgebra R (FreeLieAlgebra R σ)` equipped with the Kirillov-Kostant-Souriau / Lie-Poisson bracket `FreePoissonAlgebra.bracket R σ`, satisfying the universal property of the free Poisson `R`-algebra on generators `σ` (`FreePoissonAlgebra.lift`, `FreePoissonAlgebra.isPoissonAlgHom_lift`, `FreePoissonAlgebra.existsUnique_poissonAlgHom`).
3. **Basis-free standard `ℕ`-grading and Veronese Poisson subalgebras** (over arbitrary `[CommRing R]`): assigning degree `n` to `SymmetricAlgebra.ι R (FreeLieAlgebra R σ) x` for `x ∈ TauCeti.FreeLieAlgebra.homogeneousSubmodule R σ n` endows `FreePoissonAlgebra R σ` with an internal `ℕ`-grading `FreePoissonAlgebra.homogeneousSubmodule R σ` for which the Poisson bracket is homogeneous of degree `0`, so every `d`-th Veronese subalgebra is a Poisson subalgebra carrying `FreePoissonAlgebra.veroneseBracket R σ d`.
4. **Homogeneous basis and weighted polynomial realization** (over any `[Field K]`): combining the degree-`1` generators `FreeLieAlgebra.of K i` with vector-space bases of the homogeneous pieces of degree `≥ 2` yields a homogeneous basis `FreeLieAlgebra.homogeneousBasis K σ` and a graded `K`-algebra isomorphism `FreePoissonAlgebra.equivMvPolynomial K σ` onto the weighted polynomial ring `MvPolynomial (FreeLieAlgebra.HomogeneousBasisIndex K σ) K`, restricting on Veronese subalgebras to `FreePoissonAlgebra.veroneseEquivMvPolynomial K σ d`.

**Main declarations**

- `Derivation.IsPoissonDerivation.localization`, `Derivation.existsUnique_localization_isPoissonDerivation`: localization of Poisson derivations.
- `FreePoissonAlgebra`, `FreePoissonAlgebra.bracket`, `FreePoissonAlgebra.isPoissonBracket_bracket`, `FreePoissonAlgebra.of`, `FreePoissonAlgebra.lift`, `FreePoissonAlgebra.lift_of`, `FreePoissonAlgebra.isPoissonAlgHom_lift`, `FreePoissonAlgebra.poissonAlgHom_ext`, `FreePoissonAlgebra.existsUnique_poissonAlgHom`: free Poisson algebra and universal property.
- `FreePoissonAlgebra.homogeneousSubmodule`, `FreePoissonAlgebra.instGradedMonoidHomogeneousSubmodule`, `FreePoissonAlgebra.instGradedAlgebraHomogeneousSubmodule`, `FreePoissonAlgebra.of_mem_homogeneousSubmodule_one`, `FreePoissonAlgebra.ι_mem_homogeneousSubmodule`, `FreePoissonAlgebra.mem_homogeneousSubmodule_zero_iff`, `FreePoissonAlgebra.bracket_mem_homogeneousSubmodule`, `FreePoissonAlgebra.isPoissonSubalgebra_veroneseSubalgebra`, `FreePoissonAlgebra.veroneseBracket`, `FreePoissonAlgebra.isPoissonBracket_veroneseBracket`: basis-free standard grading and Veronese Poisson subalgebras.
- `FreeLieAlgebra.HomogeneousBasisIndex`, `FreeLieAlgebra.homogeneousBasisWeight`, `FreeLieAlgebra.homogeneousBasis`, `FreePoissonAlgebra.equivMvPolynomial`, `FreePoissonAlgebra.equivMvPolynomial_mem_weightedHomogeneousSubmodule_iff`, `FreePoissonAlgebra.equivMvPolynomial_mem_veroneseSubalgebra_iff`, `FreePoissonAlgebra.veroneseEquivMvPolynomial`: homogeneous basis and weighted polynomial isomorphism over a field.
- `FreePoissonAlgebra.bracket_of_zero_one_rat_ne_zero`, `FreePoissonAlgebra.of_zero_notMem_veroneseSubalgebra_two_rat`, `FreePoissonAlgebra.of_zero_sq_mem_veroneseSubalgebra_two_rat`, `FreePoissonAlgebra.bracket_of_zero_one_mem_veroneseSubalgebra_two_rat`: concrete separation witnesses over `ℚ` and `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Weighted-homogeneous identification of the free Poisson algebra with a multivariate polynomial ring on a Hall/Lyndon Lie basis. (3 declarations; Shestakov 1993; Makar-Limanov & Shestakov 2011)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Shestakov 1993](https://doi.org/10.1007/bf02261711), *Quantization of Poisson superalgebras and speciality of Jordan Poisson superalgebras*; [Makar-Limanov & Shestakov 2011](https://doi.org/10.1016/j.jalgebra.2011.08.008), *Polynomial and Poisson dependence in free Poisson algebras and free Poisson fields*


### Functoriality and Abelianization of Free Poisson Algebras

`PaperLib.RingTheory.Poisson.FreeAbelianization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/FreeAbelianization.lean) · 29 public theorems · 6 definitions · 599 lines

Building on the canonical free Poisson algebra `FreePoissonAlgebra R X` and its universal property in `PaperLib.RingTheory.Poisson.Free`, this module develops the functorial, induction, and abelianization theory over arbitrary commutative rings `R` and generator sets `X`:

1. **Uniqueness and structural induction** (`FreePoissonAlgebra.lift_unique`, `FreePoissonAlgebra.induction`): Poisson-algebra structural induction generated by scalars, generators `of R x`, addition, multiplication, and `bracket R X`.
2. **Covariant functoriality** (`FreePoissonAlgebra.map`): functorial action on maps `X → Y`, together with identity and composition laws.
3. **Abelianization and splitting** (`FreePoissonAlgebra.abelianize`, `FreePoissonAlgebra.polySection`): the canonical surjective Poisson homomorphism onto `MvPolynomial X R` with zero bracket and its right-inverse `R`-algebra section.
4. **Iterated brackets and kernel characterizations** (`FreePoissonAlgebra.iterBracket`, `FreePoissonAlgebra.ker_abelianize_eq_span_iterBracket`, `FreePoissonAlgebra.ker_abelianize_eq_poissonIdealClosure`, `FreePoissonAlgebra.ker_abelianize_eq_sInf_isPoissonIdeal`): identification of `RingHom.ker abelianize` with both the ideal generated by left-normed iterated brackets of length at least two and (for linearly ordered `X`) the smallest Poisson ideal containing the generator brackets `{of R i, of R j}` (`j < i`), together with subsingleton vanishing and `[Nontrivial R]` separation witnesses.

**Main declarations**

- `FreePoissonAlgebra.lift_unique`, `FreePoissonAlgebra.induction`: uniqueness of universal lifts and structural induction on `FreePoissonAlgebra R X`.
- `FreePoissonAlgebra.map`, `FreePoissonAlgebra.map_of`, `FreePoissonAlgebra.isPoissonAlgHom_map`, `FreePoissonAlgebra.map_id`, `FreePoissonAlgebra.map_comp`: functoriality in generator sets.
- `FreePoissonAlgebra.abelianize`, `FreePoissonAlgebra.polySection`, `FreePoissonAlgebra.abelianize_polySection`, `FreePoissonAlgebra.abelianize_surjective`, `FreePoissonAlgebra.sub_polySection_abelianize_mem_ker`: abelianization onto `MvPolynomial X R` and its polynomial section.
- `FreePoissonAlgebra.iterBracket`, `FreePoissonAlgebra.ker_abelianize_eq_span_iterBracket`, `FreePoissonAlgebra.isPoissonIdeal_ker_abelianize`, `FreePoissonAlgebra.ker_abelianize_le_of_isPoissonIdeal`, `FreePoissonAlgebra.ker_abelianize_eq_poissonIdealClosure`, `FreePoissonAlgebra.ker_abelianize_eq_sInf_isPoissonIdeal`: left-normed iterated brackets and ideal/Poisson-ideal characterizations of `RingHom.ker abelianize`.
- `FreePoissonAlgebra.bracket_eq_zero_of_subsingleton`, `FreePoissonAlgebra.bracket_of_zero_one_ne_zero`, `FreePoissonAlgebra.bracket_ne_zero`, `FreePoissonAlgebra.ker_abelianize_ne_bot`: subsingleton vanishing and `[Nontrivial R]` separation witnesses.

**Literature-linked results**

- *theorem, close match* — Identification of ker(abelianize) with the span of length ≥ 2 iterated brackets and nontriviality of brackets on ≥ 2 generators. (4 declarations; Shestakov 1993; Makar-Limanov & Shestakov 2011)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Shestakov 1993](https://doi.org/10.1007/bf02261711), *Quantization of Poisson superalgebras and speciality of Jordan Poisson superalgebras*; [Makar-Limanov & Shestakov 2011](https://doi.org/10.1016/j.jalgebra.2011.08.008), *Polynomial and Poisson dependence in free Poisson algebras and free Poisson fields*


### Poisson Ideals, Ideal Brackets, Poisson Cores, and Poisson Primes

`PaperLib.RingTheory.Poisson.Ideals.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Ideals/Basic.lean) · 65 public theorems · 4 definitions · 706 lines

Building on `PaperLib.RingTheory.Poisson.Basic.Subalgebra`, this module develops the basic ideal theory of commutative `R`-algebras `(P, B)` equipped with an algebraic Poisson bracket `B : P →ₗ[R] P →ₗ[R] P` over an arbitrary commutative ring `R`: ideal brackets `{I, J}`, iterated Hamiltonian evaluations, the Poisson core `𝒫(I)`, Poisson prime ideals, lattice/product/colon/power closure laws, the First Isomorphism Theorem for Poisson algebras, adic power-filtration bounds, and the universal Galois adjunction for `poissonCore`.

**Main declarations**

- `LinearMap.idealBracket`, `LinearMap.iteratedBracket`, `LinearMap.IsPoissonBracket.poissonCore`, `LinearMap.IsPoissonPrime`: ideal brackets `{I, J}`, iterated Hamiltonian evaluations, the Poisson core `𝒫(I)`, and Poisson prime ideals.
- `LinearMap.isPoissonIdeal_top`, `LinearMap.isPoissonIdeal_sInf`, `LinearMap.isPoissonIdeal_sSup`, `LinearMap.IsPoissonIdeal.mul`, `LinearMap.IsPoissonIdeal.pow`, `LinearMap.IsPoissonIdeal.colon`, `LinearMap.IsPoissonIdeal.annihilator`, `LinearMap.IsPoissonBracket.isPoissonIdeal_span_iff`: complete lattice, product, power, colon, annihilator, and generator closure for Poisson ideals.
- `LinearMap.IsPoissonAlgHom.isPoissonIdeal_ker`, `LinearMap.IsPoissonAlgHom.isPoissonIdeal_map_of_surjective`, `LinearMap.IsPoissonAlgHom.isPoissonSubalgebra_range`, `LinearMap.IsPoissonAlgHom.isPoissonAlgHom_quotientKerEquivRange`, `LinearMap.IsPoissonAlgHom.isPoissonAlgHom_quotientKerEquivRange_symm`: functoriality of Poisson ideals and the First Isomorphism Theorem for Poisson algebras.
- `LinearMap.IsPoissonBracket.idealBracket_comm`, `LinearMap.idealBracket_sup_left`, `LinearMap.IsPoissonBracket.idealBracket_pow_succ_pow_succ_le`, `LinearMap.IsCoisotropicIdeal.idealBracket_pow_succ_pow_succ_le`, `LinearMap.IsPoissonIdeal.forall_idealBracket_pow_le_iff`, `LinearMap.IsPoissonIdeal.idealBracket_self_le_sq_of_isPrincipal`: ideal-bracket algebra and adic power-filtration laws.
- `LinearMap.IsPoissonBracket.le_poissonCore_iff`, `LinearMap.IsPoissonBracket.poissonCore_eq_sSup`, `LinearMap.IsPoissonIdeal.isPoissonPrime_of_isPrime`, `LinearMap.IsPoissonBracket.isPoissonPrime_poissonCore_of_isPrime`, `LinearMap.IsPoissonIdeal.isPoissonPrime_of_isPoissonSimple_quotient`: universal Galois core adjunction and prime cores.

**Literature-linked results**

- *theorem, exact match* — Universal property of the Poisson core and Poisson-primality of the Poisson core of any prime ideal. (5 declarations; Oh 1999; Goodearl 2006)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Oh 1999](https://doi.org/10.1080/00927879908826555), *Symplectic ideals of Poisson algebras and the Poisson structure associated to quantum matrices*; [Goodearl 2006](https://doi.org/10.1090/conm/419/08001), *A Dixmier–Moeglin equivalence for Poisson algebras with torus actions*


### Dixmier's Factorial Derivation Law, Dixmier–Goodearl Theorems, and Witnesses

`PaperLib.RingTheory.Poisson.Ideals.Dixmier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Ideals/Dixmier.lean) · 14 public theorems · 1 definitions · 523 lines

Building on `PaperLib.RingTheory.Poisson.Ideals.Basic`, this module proves Dixmier's universal factorial derivation law, the characteristic-zero Dixmier–Goodearl radical, minimal-prime, and Poisson-prime theorems, and concrete positive/negative separation witnesses (including non-principal ideal-bracket failure and characteristic-`2` counterexamples on `MvPolynomial (Fin 2) (ZMod 2)`).

**Main declarations**

- `Derivation.factorial_mul_pow_mem_of_pow_mem`, `Derivation.factorial_smul_pow_mem_of_pow_mem`, `Derivation.factorial_mul_pow_mem_of_pow_mem_int`: Dixmier's universal factorial derivation law and its additive scalar-multiple and `ℤ`-linear specializations.
- `LinearMap.IsPoissonIdeal.of_mem_minimalPrimes_of_intCast_mem_imp_zero`, `LinearMap.IsPoissonIdeal.radical`, `LinearMap.IsPoissonBracket.isPoissonIdeal_nilradical`, `LinearMap.IsPoissonIdeal.of_mem_minimalPrimes`, `LinearMap.IsPoissonBracket.isPoissonIdeal_of_mem_minimalPrimes`, `LinearMap.IsPoissonBracket.isPoissonPrime_iff_isPrime_and_isPoissonIdeal`: residual-char-`0` minimal primes, radical and nilradical closure, and the Goodearl–Dixmier theorem over Noetherian `ℚ`-algebras.
- `LinearMap.isPoissonIdeal_span_XY_and_not_idealBracket_le_sq`, `LinearMap.charTwo_span_X0_sq_not_isPoissonIdeal_radical`, `LinearMap.charTwo_span_X0_sq_X1_sq_isPoissonSimple_and_isPoissonPrime`, `LinearMap.isPoissonPrime_span_two_int`, `LinearMap.not_isPoissonPrime_span_four_int`: non-principal adic-bracket, characteristic-`2`, and `(ℤ, 0)` separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Dixmier's factorial lemma, invariance of radicals and minimal primes of Poisson ideals in characteristic 0, equivalence of Poisson-prime with prime Poisson ideal, and characteristic-2 counterexample. (6 declarations; Dixmier 1996; Goodearl 2006; Oh 1999)

**Sources**: [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Goodearl 2006](https://doi.org/10.1090/conm/419/08001), *A Dixmier–Moeglin equivalence for Poisson algebras with torus actions*; [Oh 1999](https://doi.org/10.1080/00927879908826555), *Symplectic ideals of Poisson algebras and the Poisson structure associated to quantum matrices*


### Localization of Poisson Algebras and Zariski-Local Criteria

`PaperLib.RingTheory.Poisson.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Localization.lean) · 31 public theorems · 6 definitions · 741 lines

Building on `PaperLib.Algebra.QuantizationMomentumMap.PoissonAlgebra` and `TauCeti.RingTheory.Derivation.Localization`, this module develops the localization theory of commutative `R`-algebras `(P, B)` equipped with an algebraic Poisson bracket `B : P →ₗ[R] P →ₗ[R] P` over an arbitrary commutative ring `R`: unique quotient-rule localization `LinearMap.IsPoissonBracket.localization` on any localization `T` of `P` at `S : Submonoid P`, explicit fraction formulas on `IsLocalization.mk'` and unit inverses, the universal Poisson localization property along `IsLocalization.liftAlgHom`, extension and contraction of Poisson ideals, the order isomorphism `LinearMap.IsPoissonBracket.localizationPrimePoissonOrderIso` on prime Poisson ideals, Zariski local-global criteria at maximal and prime ideals, and `[Nontrivial R]` Heisenberg `Localization.Away` witnesses.

**Main declarations**

- `LinearMap.IsPoissonBracket.localizationBaseDerivation`, `LinearMap.IsPoissonBracket.localization`, `LinearMap.IsPoissonBracket.localization_algebraMap`, `LinearMap.IsPoissonBracket.localization_mk'`, `LinearMap.IsPoissonBracket.localization_mul_inv`, `LinearMap.IsPoissonBracket.isPoissonBracket_localization`, `LinearMap.IsPoissonBracket.isPoissonAlgHom_toAlgHom`, `LinearMap.IsPoissonBracket.eq_localization_of_isPoissonAlgHom`, `LinearMap.IsPoissonBracket.existsUnique_localization_isPoissonBracket`.
- `LinearMap.IsPoissonBracket.isPoissonAlgHom_localization_iff_comp_toAlgHom`, `LinearMap.IsPoissonBracket.isPoissonAlgHom_liftAlgHom_iff`, `LinearMap.IsPoissonBracket.existsUnique_algHom_localization_of_isPoissonAlgHom`.
- `LinearMap.IsPoissonIdeal.map_localization`, `LinearMap.IsPoissonBracket.isPoissonIdeal_comap_localization`, `LinearMap.IsPoissonBracket.localizationPrimePoissonOrderIso`, `LinearMap.IsPoissonBracket.isPoissonIdeal_iff_forall_isMaximal_localization`, `LinearMap.IsPoissonBracket.isPoissonIdeal_iff_forall_isPrime_localization`.
- `LinearMap.localization_away_heisenberg_invSelf_ιY`, `LinearMap.localization_away_heisenberg_invSelf_ιY_ne_zero`, `LinearMap.isPoissonIdeal_span_heisenbergZ_away_and_ne_bot_ne_top`, `LinearMap.not_isPoissonIdeal_span_heisenbergY_away`, `LinearMap.exists_isPoissonAlgHom_and_not_isPoissonAlgHom_liftAlgHom`.

**Literature-linked results**

- *theorem, exact match* — Existence/uniqueness of the localized Poisson bracket, localization universal property, and Zariski local-to-global criterion for Poisson ideals. (5 declarations; Laurent-Gengoux, Pichereau & Vanhaecke 2013; Goodearl 2006)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Goodearl 2006](https://doi.org/10.1090/conm/419/08001), *A Dixmier–Moeglin equivalence for Poisson algebras with torus actions*


### Poisson Modules, Submodules, Morphisms, and Contragredient Duals

`PaperLib.RingTheory.Poisson.Module.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Module/Basic.lean) · 38 public theorems · 6 definitions · 462 lines

Building on `PaperLib.Algebra.QuantizationMomentumMap.PoissonAlgebra`, this module develops the representation theory of commutative Poisson `R`-algebras `(P, B)` over an arbitrary commutative ring `R`: left Poisson modules (`LinearMap.IsPoissonModule`), the regular module (`IsPoissonBracket.isPoissonModule_self`), Poisson submodules (`LinearMap.IsPoissonSubmodule`) and their equivalence on `P` with Poisson ideals, restricted and quotient actions (`IsPoissonSubmodule.restrict` and `IsPoissonSubmodule.quotient`), Poisson module morphisms (`LinearMap.IsPoissonModuleHom`) with the first isomorphism theorem, the contragredient dual (`LinearMap.dualPoissonAction`) on `M →ₗ[P] P`, and `[Nontrivial R]` separation witnesses.

**Main declarations**

- `LinearMap.IsPoissonModule`, `LinearMap.IsPoissonSubmodule`, `LinearMap.IsPoissonModuleHom`, `LinearMap.IsPoissonSubmodule.restrict`, `LinearMap.IsPoissonSubmodule.quotient`, `LinearMap.IsPoissonModule.restrictSubmodule`, `LinearMap.IsPoissonModule.quotient`, `LinearMap.dualPoissonAction`, `LinearMap.IsPoissonModule.dual`.

**Literature-linked results**

- *theorem, exact match* — Closure of Poisson modules under duals, kernels, images, and the first isomorphism theorem. (4 declarations; Oh 1999; Laurent-Gengoux, Pichereau & Vanhaecke 2013)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Oh 1999](https://doi.org/10.1080/00927879908826556), *Poisson enveloping algebras*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*


### Cartan Calculus on Kähler Differentials and the Cotangent Lie–Rinehart Algebra

`PaperLib.RingTheory.Poisson.Module.Cotangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Module/Cotangent.lean) · 44 public theorems · 10 definitions · 738 lines

Building on `PaperLib.Algebra.QuantizationMomentumMap.PoissonAlgebra`, `Mathlib.RingTheory.Kaehler.Basic`, and `Mathlib.Algebra.LieRinehartAlgebra.Defs`, this module develops differential calculus on commutative Poisson `R`-algebras `(P, B)` over an arbitrary commutative ring `R`:

1. **Lie derivative and Cartan's magic formula on `Ω[P⁄R]`**: the biderivation extension `Derivation.tensorBiderivation` (`D ⊗ id + id ⊗ D`) on `P ⊗[R] P`, its invariance on `KaehlerDifferential.ideal R P` and its square, the induced Lie `R`-algebra homomorphism `KaehlerDifferential.lieDerivative : Derivation R P P →ₗ⁅R⁆ Module.End R Ω[P⁄R]`, generator uniqueness, and Cartan's magic formula `lieDerivative_smul_derivation`.
2. **Huebschmann's cotangent Lie–Rinehart algebra**: the unique `P`-linear anchor `IsPoissonBracket.cotangentAnchor : Ω[P⁄R] →ₗ[P] Derivation R P P`, the alternating `P`-bilinear bivector `IsPoissonBracket.cotangentBivector`, the Koszul–Dorfman–Huebschmann bracket `IsPoissonBracket.koszulBracket`, the carrier `IsPoissonBracket.CotangentLieRinehart` with Mathlib `LieRinehartRing` and `LieRinehartAlgebra` instances whose `LieRinehartAlgebra.anchor` agrees with `cotangentAnchor`, and `[Nontrivial R]` nonvanishing witnesses for `koszulBracket`.

**Main declarations**

- `Derivation.tensorBiderivation`, `KaehlerDifferential.lieDerivative`, `KaehlerDifferential.eq_lieDerivative_of_D_of_smul`, `KaehlerDifferential.lieDerivative_smul_derivation`.
- `LinearMap.IsPoissonBracket.cotangentAnchor`, `LinearMap.IsPoissonBracket.cotangentBivector`, `LinearMap.IsPoissonBracket.koszulBracket`, `LinearMap.IsPoissonBracket.CotangentLieRinehart`, `LinearMap.IsPoissonBracket.toCotangentLieRinehart`.

**Literature-linked results**

- *theorem, exact match* — Skew-symmetry, [df, dg] = d{f, g}, anchor-morphism identity, Jacobi identity, and Leibniz rule for the Koszul bracket on Ω¹_{P/R}. (5 declarations; Huebschmann 1990; Koszul 1985; Laurent-Gengoux, Pichereau & Vanhaecke 2013)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Koszul 1985](https://openalex.org/W7008767060), *Crochet de Schouten-Nijenhuis et cohomologie*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Kosmann-Schwarzbach 1996](https://doi.org/10.5802/aif.1547), *From Poisson algebras to Gerstenhaber algebras*


### Lie–Rinehart Modules and Huebschmann's Module Equivalence

`PaperLib.RingTheory.Poisson.Module.Huebschmann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Module/Huebschmann.lean) · 6 public theorems · 6 definitions · 278 lines

Building on `PaperLib.RingTheory.Poisson.Module.Basic` and `PaperLib.RingTheory.Poisson.Module.Cotangent`, this module defines Lie–Rinehart module representations (`LieRinehartAlgebra.IsModule`), constructs Huebschmann's canonical equivalence `LinearMap.IsPoissonBracket.cotangentLieRinehartModuleEquiv` between Lie–Rinehart module structures over the cotangent Lie–Rinehart algebra `hB.CotangentLieRinehart` and Poisson module structures over `(P, B)`, and provides `[Nontrivial R]` positive and negative separation witnesses over the Heisenberg Lie–Poisson algebra.

**Main declarations**

- `LieRinehartAlgebra.IsModule`, `LieRinehartAlgebra.isModule_iff`, `LieRinehartAlgebra.IsModule.map_smul_apply`, `LieRinehartAlgebra.IsModule.leibniz_smul`.
- `LinearMap.IsPoissonBracket.cotangentLieRinehartModuleEquiv`, `LinearMap.IsPoissonBracket.cotangentLieRinehartModuleEquiv_apply`, `LinearMap.IsPoissonBracket.cotangentLieRinehartModuleEquiv_symm_apply`.
- `LinearMap.exists_isModule_and_exists_not_isModule_heisenberg`.

**Literature-linked results**

- *theorem, exact match* — Characterization of Lie–Rinehart module actions and inverse identities for Huebschmann's equivalence. (3 declarations; Huebschmann 1990; Laurent-Gengoux, Pichereau & Vanhaecke 2013)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*


### Non-Commutative Poisson Algebras

`PaperLib.RingTheory.Poisson.Noncommutative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Noncommutative.lean) · 36 public theorems · 8 definitions · 423 lines

Coordinate-free theory of non-commutative Poisson algebras over an arbitrary commutative ring `R`, using diamond-free bilinear brackets `B : P →ₗ[R] P →ₗ[R] P` on a (not necessarily commutative or unital) associative `R`-algebra `P` (`[NonUnitalRing P] [Module R P] [SMulCommClass R P P] [IsScalarTower R P P]`).

**Main declarations**

- `PaperLib.IsNoncommPoissonBracket`: predicate for a Lie bracket satisfying the right Leibniz rule `B x (y * z) = B x y * z + y * B x z` on a non-unital associative `R`-algebra `P`.
- `PaperLib.IsNoncommPoissonBracket.skew`, `PaperLib.IsNoncommPoissonBracket.leibniz_left`, `PaperLib.IsNoncommPoissonBracket.leibniz_bracket`: skew-symmetry, left Leibniz rule, and adjoint derivation form of Jacobi.
- `PaperLib.noncommCommutatorBracket`, `PaperLib.isNoncommPoissonBracket_commutatorBracket`: canonical commutator non-commutative Poisson structure on any non-unital associative `R`-algebra.
- `PaperLib.IsNoncommPoissonSubalgebra`, `PaperLib.IsNoncommPoissonIdeal`, `PaperLib.noncommPoissonCenter`, `PaperLib.IsNoncommPoissonSimple`: subalgebras, two-sided Poisson ideals, center/annihilator submodule, and simplicity.
- `PaperLib.NoncommPoisson.matrixTwoWitness`: nontrivial separation witness on `Matrix (Fin 2) (Fin 2) R` showing non-commutativity, nonzero commutator bracket, and failure of associative multiplication to be a Poisson bracket.

**Literature-linked results**

- *theorem, exact match* — Left/right Leibniz and adjoint Jacobi identities, canonical commutator noncommutative Poisson structure on any non-unital associative algebra, ideal lattice closure, ideal property of `noncommPoissonCenter`, and vanishing of the center in simple noncommutative Poisson algebras. (36 declarations; Xu 1994; Kubo 1996; Van den Bergh 2008)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Xu 1994](https://doi.org/10.2307/2374983), *Noncommutative Poisson Algebras*; [Kubo 1996](https://doi.org/10.1016/0022-4049(95)00151-4), *Finite-dimensional non-commutative Poisson algebras*; [Van den Bergh 2008](https://doi.org/10.1090/s0002-9947-08-04518-2), *Double Poisson algebras*


### Universal Polynomial Biderivations and the Schouten–Jacobi Criterion

`PaperLib.RingTheory.Poisson.Polynomial.Biderivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Polynomial/Biderivation.lean) · 17 public theorems · 4 definitions · 331 lines

Building on `PaperLib.Algebra.QuantizationMomentumMap.PoissonAlgebra` and `MvPolynomial.mkDerivation`, this module constructs the universal polynomial `R`-biderivation `MvPolynomial.polyBiderivation π` on `MvPolynomial σ R` attached to an arbitrary generator matrix `π : σ → σ → MvPolynomial σ R` over any commutative ring `R` and arbitrary index type `σ` (without `Fintype` or `DecidableEq` hypotheses), proves its finite-support sum expansions, existence and uniqueness (`MvPolynomial.eq_polyBiderivation_of_biderivation`, `MvPolynomial.existsUnique_biderivation_of_X_X`), the characteristic-free Schouten–Jacobi Poisson bracket criterion (`MvPolynomial.isPoissonBracket_polyBiderivation_iff`), and the constant skew-symmetric biderivation construction (`MvPolynomial.constBiderivation`, `MvPolynomial.isPoissonBracket_constBiderivation`).

**Main declarations**

- `MvPolynomial.polyBiderivation`, `MvPolynomial.polyBiderivation_def`, `MvPolynomial.polyBiderivation_X_X`, `MvPolynomial.polyBiderivation_mul_left`, `MvPolynomial.polyBiderivation_mul_right`, `MvPolynomial.polyBiderivation_eq_sum_of_vars_subset`, `MvPolynomial.polyBiderivation_eq_sum_vars`, `MvPolynomial.polyBiderivation_eq_sum`.
- `MvPolynomial.eq_polyBiderivation_of_biderivation`, `MvPolynomial.existsUnique_biderivation_of_X_X`, `MvPolynomial.isPoissonBracket_polyBiderivation_iff`.
- `MvPolynomial.constBiderivation`, `MvPolynomial.constBiderivation_def`, `MvPolynomial.constBiderivation_X_X`, `MvPolynomial.isPoissonBracket_constBiderivation`.

**Literature-linked results**

- *theorem, exact match* — Uniqueness of polynomial biderivations from generator brackets and skew-symmetry + generator Jacobi criterion for Poisson brackets. (3 declarations; Laurent-Gengoux, Pichereau & Vanhaecke 2013; Dufour & Zung 2005)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Dufour & Zung 2005](https://doi.org/10.1007/b137493), *Poisson Structures and Their Normal Forms*


### Canonical Darboux Poisson Algebra, Fourier Symmetry, Center, and Simplicity

`PaperLib.RingTheory.Poisson.Polynomial.Darboux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Polynomial/Darboux.lean) · 33 public theorems · 4 definitions · 520 lines

Building on `PaperLib.RingTheory.Poisson.Polynomial.Biderivation` and `PaperLib.RingTheory.Poisson.Basic.Subalgebra`, this module constructs the canonical Darboux Poisson bracket `MvPolynomial.darbouxBracket R ι` on `MvPolynomial (ι ⊕ ι) R` over an arbitrary commutative ring `R` and arbitrary index type `ι` (without `Fintype` or `DecidableEq` hypotheses), establishes its Hamiltonian partial-derivative identities and finite-index symplectic expansion, constructs the symplectic Fourier Poisson automorphism `MvPolynomial.darbouxFourierEquiv`, computes the torsion-free Poisson center (`MvPolynomial.darbouxBracket_poissonCenter_eq_bot_of_nsmul`, `MvPolynomial.darbouxPoissonCenterEquiv`), proves Poisson simplicity over fields of characteristic zero (`MvPolynomial.isPoissonSimple_darbouxBracket`), and exhibits positive-characteristic `p`-center proper Poisson ideals (`MvPolynomial.not_isPoissonSimple_darbouxBracket_of_charP`).

**Main declarations**

- `MvPolynomial.darbouxBracket`, `MvPolynomial.darbouxBracket_def`, `MvPolynomial.isPoissonBracket_darbouxBracket`.
- `MvPolynomial.darbouxBracket_X_inl_X_inl`, `MvPolynomial.darbouxBracket_X_inr_X_inr`, `MvPolynomial.darbouxBracket_X_inl_X_inr_self`, `MvPolynomial.darbouxBracket_X_inl_X_inr_of_ne`, `MvPolynomial.darbouxBracket_X_inr_X_inl_self`, `MvPolynomial.darbouxBracket_X_inr_X_inl_of_ne`, `MvPolynomial.darbouxBracket_X_inl_X_inr`, `MvPolynomial.darbouxBracket_X_inl_left`, `MvPolynomial.darbouxBracket_X_inr_left`, `MvPolynomial.darbouxBracket_X_inr_right`, `MvPolynomial.darbouxBracket_X_inl_right`, `MvPolynomial.darbouxBracket_eq_sum`.
- `MvPolynomial.darbouxFourierEquiv`, `MvPolynomial.darbouxFourierEquiv_def`, `MvPolynomial.isPoissonAlgHom_darbouxFourierEquiv`, `MvPolynomial.isPoissonAlgHom_darbouxFourierEquiv_symm`.
- `MvPolynomial.darbouxBracket_poissonCenter_eq_bot_of_nsmul`, `MvPolynomial.darbouxBracket_poissonCenter_eq_bot`, `MvPolynomial.darbouxPoissonCenterEquivOfNsmul`, `MvPolynomial.darbouxPoissonCenterEquiv`, `MvPolynomial.isPoissonSimple_darbouxBracket`.
- `MvPolynomial.X_inl_pow_mem_poissonCenter_darbouxBracket`, `MvPolynomial.X_inr_pow_mem_poissonCenter_darbouxBracket`, `MvPolynomial.isPoissonIdeal_span_X_inl_pow_darbouxBracket`, `MvPolynomial.isPoissonIdeal_span_X_inr_pow_darbouxBracket`, `MvPolynomial.not_isPoissonSimple_darbouxBracket_of_charP`.

**Literature-linked results**

- *theorem, exact match* — Trivial Poisson center and Poisson simplicity of the Darboux polynomial algebra over characteristic-0 fields versus non-simplicity in positive characteristic. (5 declarations; Laurent-Gengoux, Pichereau & Vanhaecke 2013; Vaisman 1994)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Dufour & Zung 2005](https://doi.org/10.1007/b137493), *Poisson Structures and Their Normal Forms*; [Weinstein 1983](https://doi.org/10.4310/jdg/1214437787), *The local structure of Poisson manifolds*


### Groenewold's Polynomial Quantization No-Go Theorem and Kostant–Souriau Prequantization

`PaperLib.RingTheory.Poisson.Polynomial.Groenewold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Polynomial/Groenewold.lean) · 28 public theorems · 4 definitions · 873 lines

Building on `PaperLib.RingTheory.Poisson.Polynomial.Darboux`, this module proves Groenewold's algebraic obstruction theorem (H. J. Groenewold, *Physica* **12** (1946), 405–460) for polynomial canonical quantization over arbitrary commutative base rings and index sets under standard Lean axioms, paired with the Kostant–Souriau prequantization sharpness construction showing that the cubic von Neumann power condition is essential:

1. **Heisenberg–Weyl cubic commutator identities**: for elements `Q, P` of an associative `R`-algebra `A` satisfying `⁅Q, P⁆ = algebraMap R A c`, explicit normal-ordered formulas for `⁅Q ^ 3, P ^ 2⁆`, `⁅Q ^ 2, P ^ 3⁆`, and `⁅Q ^ 3, P ^ 3⁆`, culminating in Groenewold's universal associative identity `⁅⁅Q ^ 3, P ^ 2⁆, ⁅Q ^ 2, P ^ 3⁆⁆ - (12 : R) • (algebraMap R A (c ^ 2) * ⁅Q ^ 3, P ^ 3⁆) = -(36 : R) • algebraMap R A (c ^ 5)`.
2. **Cubic Darboux Poisson brackets and Groenewold's no-go theorem**: exact Darboux brackets on `q_i ^ 3`, `p_i ^ 3`, `q_i ^ 2 * p_i`, `q_i * p_i ^ 2`, definitions `PaperLib.MvPolynomial.IsDiracQuantization` and `PaperLib.MvPolynomial.IsVonNeumannPowerQuantization`, the torsion identity `(36 : R) • algebraMap R A (c ^ 5) = 0`, and nonexistence `PaperLib.MvPolynomial.not_exists_isVonNeumannPowerQuantization` for nonzero `c` in characteristic zero.
3. **Sharpness via Kostant–Souriau prequantization and classical limit**: the momentum Euler derivation `PaperLib.MvPolynomial.momentumEulerDerivation`, the unital prequantization map `PaperLib.MvPolynomial.kostantSouriauPrequant` satisfying `IsDiracQuantization` at `c = 1` on all polynomials without finiteness assumptions, and `PaperLib.MvPolynomial.isVonNeumannPowerQuantization_zero` at `c = 0`.

**Main definitions**

- `PaperLib.MvPolynomial.IsDiracQuantization`: unital `R`-linear Poisson-to-commutator representation of weight `c`.
- `PaperLib.MvPolynomial.IsVonNeumannPowerQuantization`: Dirac quantization respecting squares and cubes of canonical coordinate and momentum generators.
- `PaperLib.MvPolynomial.momentumEulerDerivation`: momentum Euler `R`-derivation `∑ p_i ∂_{p_i}`.
- `PaperLib.MvPolynomial.kostantSouriauPrequant`: Kostant–Souriau prequantization operator map.

**Main results**

- `PaperLib.Ring.heisenberg_commutator_cube_sq`, `PaperLib.Ring.heisenberg_commutator_sq_cube`, `PaperLib.Ring.heisenberg_commutator_cube_cube`, `PaperLib.Ring.groenewold_commutator_identity`.
- `PaperLib.MvPolynomial.darbouxBracket_cube_sq`, `PaperLib.MvPolynomial.darbouxBracket_sq_cube`, `PaperLib.MvPolynomial.darbouxBracket_cube_cube`, `PaperLib.MvPolynomial.darbouxBracket_sq_mul_mul_sq`.
- `PaperLib.MvPolynomial.groenewold_smul_pow_five_eq_zero`, `PaperLib.MvPolynomial.not_exists_isVonNeumannPowerQuantization`, `PaperLib.MvPolynomial.isVonNeumannPowerQuantization_zero`.
- `PaperLib.MvPolynomial.darbouxBracket_momentumEulerDerivation_add`, `PaperLib.MvPolynomial.isDiracQuantization_kostantSouriauPrequant`.

**Literature-linked results**

- *theorem, exact match* — Groenewold's polynomial no-go theorem for canonical quantization alongside verification that Kostant–Souriau prequantization is a Dirac Lie representation. (3 declarations; Groenewold 1946; Kostant 1970)

**Sources**: [Souriau 1970](https://openalex.org/W627192836), *Structure des systèmes dynamiques*; [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Groenewold 1946](https://doi.org/10.1016/s0031-8914(46)80059-4), *On the principles of elementary quantum mechanics*; [Kostant 1970](https://doi.org/10.1007/bfb0079068), *Quantization and unitary representations*


### Sklyanin–Polishchuk Jacobian Bracket and Klein $E_8$ Hypersurface Descent

`PaperLib.RingTheory.Poisson.Polynomial.Jacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Polynomial/Jacobian.lean) · 22 public theorems · 3 definitions · 321 lines

Building on `PaperLib.RingTheory.Poisson.Polynomial.Biderivation` and `PaperLib.RingTheory.Poisson.Basic.Subalgebra`, this module constructs the 3-variable Sklyanin–Polishchuk Nambu–Jacobian bracket `MvPolynomial.jacobianBracket Φ` on `MvPolynomial (Fin 3) R` for an arbitrary potential `Φ` over any commutative ring `R`, establishes its `3 × 3` determinant and `polyBiderivation` curl-matrix representations, proves the Poisson bracket axioms and Casimir centrality of `Φ`, constructs the quotient hypersurface Poisson bracket `MvPolynomial.jacobianHypersurfaceBracket Φ c`, verifies the nonzero Klein $E_8$ hypersurface coordinate brackets (`MvPolynomial.kleinE8Potential`), and supplies a `[Nontrivial R]` witness showing that alternating skew-symmetric polynomial biderivations need not satisfy the Schouten–Jacobi identity (`MvPolynomial.not_isPoissonBracket_polyBiderivation_witness`).

**Main declarations**

- `MvPolynomial.jacobianBracket`, `MvPolynomial.jacobianBracket_apply`, `MvPolynomial.jacobianBracket_apply_eq_det`, `MvPolynomial.jacobianBracket_X_zero_X_one`, `MvPolynomial.jacobianBracket_X_one_X_two`, `MvPolynomial.jacobianBracket_X_two_X_zero`, `MvPolynomial.jacobianBracket_eq_polyBiderivation`.
- `MvPolynomial.isPoissonBracket_jacobianBracket`, `MvPolynomial.mem_poissonCenter_jacobianBracket_self`, `MvPolynomial.isPoissonIdeal_span_sub_C_jacobianBracket`.
- `MvPolynomial.jacobianHypersurfaceBracket`, `MvPolynomial.jacobianHypersurfaceBracket_def`, `MvPolynomial.jacobianHypersurfaceBracket_mk_mk`, `MvPolynomial.isPoissonBracket_jacobianHypersurfaceBracket`.
- `MvPolynomial.kleinE8Potential`, `MvPolynomial.kleinE8Potential_def`, `MvPolynomial.pderiv_zero_kleinE8Potential`, `MvPolynomial.pderiv_one_kleinE8Potential`, `MvPolynomial.pderiv_two_kleinE8Potential`, `MvPolynomial.jacobianHypersurfaceBracket_kleinE8Potential_X_zero_X_one`, `MvPolynomial.jacobianHypersurfaceBracket_kleinE8Potential_X_one_X_two`, `MvPolynomial.jacobianHypersurfaceBracket_kleinE8Potential_X_two_X_zero`, `MvPolynomial.jacobianHypersurfaceBracket_kleinE8Potential_coords`, `MvPolynomial.jacobianHypersurfaceBracket_kleinE8Potential_zero_ne_zero`.
- `MvPolynomial.not_isPoissonBracket_polyBiderivation_witness`, `MvPolynomial.exists_alternating_skew_polyBiderivation_not_isPoissonBracket`.

**Literature-linked results**

- *theorem, exact match* — Determinantal Jacobian formula, Poisson bracket verification, Casimir property of Φ, and induced Poisson structure on hypersurface quotients. (4 declarations; Polishchuk 1997; Laurent-Gengoux, Pichereau & Vanhaecke 2013)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Dufour & Zung 2005](https://doi.org/10.1007/b137493), *Poisson Structures and Their Normal Forms*; [Polishchuk 1997](https://doi.org/10.1007/bf02399197), *Algebraic geometry of Poisson brackets*


### Filtered Quantizations and Filtered Poisson Deformations

`PaperLib.RingTheory.Poisson.Quantization.FilteredQuantization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Quantization/FilteredQuantization.lean) · 54 public theorems · 22 definitions · 1,226 lines

This module develops the general algebraic theory of filtered quantizations and filtered Poisson deformations of `ℕ`-graded commutative Poisson `R`-algebras `(A, 𝒜, B_P)` of homogeneous bracket degree `-d` (`1 ≤ d`), built over `Algebra.Filtration` (`PaperLib.RingTheory.Poisson.AssociatedGraded` and `PaperLib.RingTheory.FilteredAlgebra.Basic.Exhaustive`).

**Main declarations**

- `Algebra.Filtration.FilteredQuantization`, `Algebra.Filtration.FilteredQuantizationEquiv`, `Algebra.Filtration.FilteredQuantization.Isomorphic`, `Algebra.Filtration.FilteredQuantization.isomorphic_equivalence`.
- `Algebra.Filtration.HasPoissonDegree`, `Algebra.Filtration.gradedPoissonBracket`, `Algebra.Filtration.isPoissonBracket_gradedPoissonBracket`, `Algebra.Filtration.isGradedPoissonBracket_gradedPoissonBracket`, `Algebra.Filtration.isPoissonAlgHom_mapAssociatedGraded_of_isPoissonAlgHom`, `Algebra.Filtration.FilteredPoissonDeformation`, `Algebra.Filtration.FilteredPoissonDeformationEquiv`, `Algebra.Filtration.FilteredPoissonDeformation.Isomorphic`, `Algebra.Filtration.FilteredPoissonDeformation.isomorphic_equivalence`.
- `Algebra.Filtration.gradedFiltration`, `Algebra.Filtration.associatedGradedGradedFiltrationEquiv`, `Algebra.Filtration.FilteredQuantization.ofGradedAlgebra`, `Algebra.Filtration.FilteredPoissonDeformation.ofGradedAlgebra`, `Algebra.Filtration.nonempty_filteredQuantization_mvPolynomial`, `Algebra.Filtration.nonempty_filteredPoissonDeformation_mvPolynomial`.

**Literature-linked results**

- *theorem, exact match* — Equivalence relation on filtered Poisson deformations and canonical graded filtration witnesses on polynomial algebras. (4 declarations; Losev 2012; Braden, Proudfoot & Webster 2016)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Losev 2012](https://doi.org/10.1016/j.aim.2012.06.017), *Isomorphisms of quantizations via quantization of resolutions*; [Braden, Proudfoot & Webster 2016](https://doi.org/10.24033/ast.1010), *Quantizations of conical symplectic resolutions I: local and global structure*


### Hamiltonian Quantizations, Comomentum Kernels, and Central Uniqueness

`PaperLib.RingTheory.Poisson.Quantization.HamiltonianQuantization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Poisson/Quantization/HamiltonianQuantization.lean) · 30 public theorems · 11 definitions · 462 lines

This module develops the theory of Hamiltonian quantizations of `ℕ`-graded commutative Poisson `R`-algebras `(A, 𝒜, B_P)` of homogeneous bracket degree `-d` (`1 ≤ d`) with respect to a Lie `R`-algebra `L`, built on `Algebra.Filtration.FilteredQuantization` (`PaperLib.RingTheory.Poisson.Quantization.FilteredQuantization`) and `LieHom.IsQuantumMomentumMap` (`PaperLib.Algebra.QuantizationMomentumMap.Basic`).

**Main declarations**

- `Algebra.Filtration.HamiltonianQuantization`, `Algebra.Filtration.HamiltonianQuantization.envelopingMap`, `Algebra.Filtration.HamiltonianQuantization.comomentKernel`, `Algebra.Filtration.HamiltonianQuantization.comomentKernel_isCompletelyPrime_of_isDomain`, `Algebra.Filtration.HamiltonianQuantizationEquiv`, `Algebra.Filtration.HamiltonianQuantization.comomentKernel_eq_of_equiv`, `Algebra.Filtration.HamiltonianQuantization.Isomorphic`, `Algebra.Filtration.HamiltonianQuantization.isomorphic_equivalence`.
- `Algebra.Filtration.comomentMap_sub_mem_center`, `Algebra.Filtration.comomentMap_eq_on_lie`, `Algebra.Filtration.comomentMapDiffCenter`, `Algebra.Filtration.comomentMapDiffCharacter`, `Algebra.Filtration.eq_comomentMapDiffCharacter`, `Algebra.Filtration.existsUnique_comomentMapDiffCharacter_of_field`.
- `Algebra.Filtration.HamiltonianQuantization.ofGradedAlgebra`, `Algebra.Filtration.nonempty_hamiltonianQuantization_mvPolynomial`.

**Literature-linked results**

- *theorem, exact match* — Centrality of differences of quantum comomentum maps, coincidence on [L, L], and unique Lie-character parametrization over fields. (4 declarations; Losev 2012; Braden, Proudfoot & Webster 2016)

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2013](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Losev 2012](https://doi.org/10.1016/j.aim.2012.06.017), *Isomorphisms of quantizations via quantization of resolutions*; [Braden, Proudfoot & Webster 2016](https://doi.org/10.24033/ast.1010), *Quantizations of conical symplectic resolutions I: local and global structure*


