# Monoid Factorization

Area `PaperLib.Algebra.MonoidFactorization` of DeepMind's PaperLib: 13 modules, 537 public theorems, 122 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 67 | Atomic Monoids, Factorization Sets, Length Sets, and Factorization Classes |
| `CatenaryDegree` | 77 | Catenary Degree of Commutative Monoids |
| `CompleteIntegralClosure` | 12 | Complete Integral Closure of Additive Commutative Monoids |
| `DirectSum` | 16 | Direct-Sum (`Finsupp`) Transfer for Monoid Factorization |
| `Elasticity` | 75 | Elasticity, Acceptable Elasticity, and Strongly Reduced Presentations |
| `FiniteFactorization` | 17 | Idf-Monoids, Divisor Characterizations of Finite Factorization, and Positive Total Orders |
| `FinitelyPrimary` | 36 | Elasticity and Finitely Primary Monoids |
| `Hierarchy` | 11 | Factorization Hierarchy, Weight Criteria, and Characterizations |
| `Noncommutative` | 57 | Noncommutative Atomic Monoids and Ordered Factorizations |
| `StrongAtom` | 82 | Additive Primes and Strong Atoms of Commutative Monoids |
| `TameDegree` | 25 | Tame Degree of Commutative Monoids |
| `Witnesses` | 11 | Separating Witnesses for the Factorization Hierarchy |
| `ZeroSum` | 51 | Zero-Sum Submonoids, Transfer Homomorphisms, and Divisor Theories |

### Atomic Monoids, Factorization Sets, Length Sets, and Factorization Classes

`PaperLib.Algebra.MonoidFactorization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/Basic.lean) · 67 public theorems · 21 definitions · 1,371 lines

This module develops the foundational arithmetic theory of additive commutative monoids under standard Lean axioms: additive atoms (`AddIrreducible`) and their behavior under unit reduction `ReducedAddMonoid`, the free commutative monoid of additive factorizations `PaperLib.AddCommMonoid.AddFactorization M`, factorization sets `addFactorizationsOf` and length sets `addFactorizationLengths`, the seven classical factorization classes (`PaperLib.IsAtomicAddMonoid`, `PaperLib.IsAntimatterAddMonoid`, `PaperLib.IsACCPAddMonoid`, `PaperLib.IsBoundedFactorizationAddMonoid`, `PaperLib.IsFiniteFactorizationAddMonoid`, `PaperLib.IsHalfFactorialAddMonoid`, `PaperLib.IsUniqueFactorizationAddMonoid`), isomorphism and reduction invariance, group and free-monoid instances, and concrete `[Nontrivial]` witnesses (`ℕ`, `ℤ`, and `ℚ≥0`).

**Main declarations**

- `PaperLib.AddCommMonoid.addAtomSet`, `PaperLib.AddCommMonoid.addIrreducible_iff_of_subsingleton_addUnits`, `PaperLib.AddCommMonoid.addIrreducible_toReduced_iff`, `PaperLib.AddCommMonoid.addAtomSet_eq_empty_of_forall_isAddUnit`: additive atoms and unit-reduction transport.
- `PaperLib.AddCommMonoid.AddFactorization`, `PaperLib.AddCommMonoid.addFactorizationMap`, `PaperLib.AddCommMonoid.addFactorizationMap_eq_zero_iff`, `PaperLib.AddCommMonoid.addFactorizationLength`, `PaperLib.AddCommMonoid.addFactorizationsOf`, `PaperLib.AddCommMonoid.addFactorizationLengths`, `PaperLib.IsAddUnit.addFactorizationsOf_eq`, `PaperLib.IsAddUnit.addFactorizationLengths_eq`, `PaperLib.addFactorizationsOf_zero`, `PaperLib.addFactorizationLengths_zero`, `PaperLib.pos_of_mem_addFactorizationLengths`, `PaperLib.add_mem_addFactorizationsOf_add`, `PaperLib.add_mem_addFactorizationLengths_add`, `PaperLib.AddIrreducible.addFactorizationsOf_eq`, `PaperLib.AddIrreducible.addFactorizationLengths_eq`: the free commutative monoid of factorizations, evaluation map, length homomorphism, and factorization and length sets.
- `PaperLib.IsAtomicAddMonoid`, `PaperLib.IsAntimatterAddMonoid`, `PaperLib.IsACCPAddMonoid`, `PaperLib.IsBoundedFactorizationAddMonoid`, `PaperLib.IsFiniteFactorizationAddMonoid`, `PaperLib.IsHalfFactorialAddMonoid`, `PaperLib.IsUniqueFactorizationAddMonoid`: the seven factorization property classes, with `PaperLib.isACCPAddMonoid_iff_not_exists_strict_chain`, `PaperLib.isACCPAddMonoid_iff_not_exists_strict_dvd_chain`, `PaperLib.isACCPAddMonoid_iff_principal_ideal_acc`, and `PaperLib.IsUniqueFactorizationAddMonoid.existsUnique_factorization`.
- `PaperLib.AddEquiv.addFactorizationEquiv`, `PaperLib.AddEquiv.isAtomicAddMonoid_iff`, `PaperLib.AddEquiv.isAntimatterAddMonoid_iff`, `PaperLib.AddEquiv.isACCPAddMonoid_iff`, `PaperLib.AddEquiv.isBoundedFactorizationAddMonoid_iff`, `PaperLib.AddEquiv.isFiniteFactorizationAddMonoid_iff`, `PaperLib.AddEquiv.isHalfFactorialAddMonoid_iff`, `PaperLib.AddEquiv.isUniqueFactorizationAddMonoid_iff`: isomorphism invariance.
- `PaperLib.reducedAddMonoid_isAtomicAddMonoid_iff`, `PaperLib.reducedAddMonoid_isAntimatterAddMonoid_iff`, `PaperLib.reducedAddMonoid_isACCPAddMonoid_iff`, `PaperLib.reducedAddMonoid_isBoundedFactorizationAddMonoid_iff`, `PaperLib.reducedAddMonoid_isFiniteFactorizationAddMonoid_iff`, `PaperLib.reducedAddMonoid_isHalfFactorialAddMonoid_iff`, `PaperLib.reducedAddMonoid_isUniqueFactorizationAddMonoid_iff`: reduction invariance.
- `PaperLib.AddCommGroup.instIsUniqueFactorizationAddMonoid`, `PaperLib.AddCommGroup.instIsAntimatterAddMonoid`, `PaperLib.Finsupp.instIsUniqueFactorizationAddMonoid`: factorization classes for additive abelian groups and free commutative monoids `ι →₀ ℕ`.
- `PaperLib.Nat.instIsUniqueFactorizationAddMonoid`, `PaperLib.Int.isUniqueFactorizationAddMonoid`, `PaperLib.Int.isAntimatterAddMonoid`, `PaperLib.NNRat.instIsAntimatterAddMonoid`, `PaperLib.NNRat.not_isAtomicAddMonoid`: concrete `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Unit-reduction invariance of atoms and factorizations and foundational properties of factorization length sets. (67 declarations; Geroldinger & Halter-Koch 2006; Anderson, Anderson & Zafrullah 1990; Halter-Koch 1992)

**Sources**: [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Anderson, Anderson & Zafrullah 1990](https://doi.org/10.1016/0022-4049(90)90074-r), *Factorization in integral domains*; [Halter-Koch 1992](https://doi.org/10.1007/bf02574329), *Finiteness theorems for factorizations*


### Catenary Degree of Commutative Monoids

`PaperLib.Algebra.MonoidFactorization.CatenaryDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/CatenaryDegree.lean) · 77 public theorems · 16 definitions · 1,456 lines

Flags: 1 formalization caveat

This module develops the factorization distance, factorization chains, elementwise and global catenary degrees, equivariance and reduction invariance, binary product and prime-splitting formulas, and explicit computations for `ℕ` and the numerical cusp monoid `⟨2, 3⟩_ℕ`.

**Main declarations**

- `AddCommMonoid.addFactorizationDist`, `AddCommMonoid.addFactorizationDist_eq_zero_iff`, `AddCommMonoid.addFactorizationDist_symm`, `AddCommMonoid.addFactorizationDist_triangle`, `AddCommMonoid.addFactorizationDist_add_left`, `AddCommMonoid.addFactorizationDist_add_right`, `AddEquiv.addFactorizationDist_addFactorizationEquiv`, `AddCommMonoid.addFactorizationDist_reduced`: factorization metric and invariance lemmas.
- `AddCommMonoid.IsFactorizationChain`, `AddCommMonoid.IsChainConnected`, `AddCommMonoid.catenaryDegreeOf`, `AddCommMonoid.positiveCatenaryDegrees`, `AddCommMonoid.catenaryDegree`: chains, connectivity, and catenary degree invariants.
- `AddCommMonoid.catenaryDegree_eq_iSup`, `AddCommMonoid.two_le_catenaryDegreeOf_of_pos`, `AddCommMonoid.catenaryDegree_eq_zero_iff_isUniqueFactorizationAddMonoid`, `AddEquiv.catenaryDegree_congr`, `AddCommMonoid.reducedAddMonoid_catenaryDegree`: structural characterizations and isomorphism/reduction invariance.
- `AddCommMonoid.catenaryDegree_prod`, `AddCommMonoid.catenaryDegree_finsupp_prod`, `AddCommMonoid.AddAssociated`, `AddCommMonoid.AddPrime`, `AddCommMonoid.primeComplSubmonoid`, `AddCommMonoid.primeSumHom`, `AddCommMonoid.primeSplittingAddEquiv`, `AddCommMonoid.catenaryDegree_eq_catenaryDegree_submonoid_of_primes`: binary product and prime-splitting theorems.
- `AddCommMonoid.catenaryDegree_nat`, `AddCommMonoid.catenaryDegree_cuspSubmonoid`: explicit catenary degrees `0` and `3`.

**Literature-linked results**

- *theorem, close match* — Metric properties of factorization distance, chain-connectivity characterizations, product formulas, and explicit catenary-degree computations. (77 declarations; Geroldinger & Halter-Koch 2006; Chapman, García-Sánchez, Llena et al. 2006)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Chapman, García-Sánchez, Llena et al. 2006](https://doi.org/10.1007/s00229-006-0008-8), *The Catenary and Tame Degree in Finitely Generated Commutative Cancellative Monoids*


### Complete Integral Closure of Additive Commutative Monoids

`PaperLib.Algebra.MonoidFactorization.CompleteIntegralClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/CompleteIntegralClosure.lean) · 12 public theorems · 3 definitions · 508 lines

This module develops the complete integral closure of an additive commutative monoid `M` inside its Grothendieck group `Algebra.GrothendieckAddGroup M`:

1. `AddCommMonoid.completeIntegralClosure M`: the additive submonoid of elements `x : GrothendieckAddGroup M` admitting a conductor `c : M` with `GrothendieckAddGroup.of c + n • x ∈ mrange GrothendieckAddGroup.of` for all `n > 0`.
2. `IsCompletelyIntegrallyClosedAddMonoid M`: typeclass asserting that `AddCommMonoid.completeIntegralClosure M ≤ mrange GrothendieckAddGroup.of`, together with the bridge instance `IsCompletelyIntegrallyClosedAddMonoid.toIsNormalAddMonoid`, intrinsic divisibility and `AddSubmonoid` characterizations, `AddEquiv` invariance, and canonical instances for `AddCommGroup` and `ℕ`.
3. `AddSubmonoid.mem_completeIntegralClosure_iff_nonneg` and `AddSubmonoid.isCompletelyIntegrallyClosedAddMonoid_iff_nonneg`: explicit characterization of the complete integral closure of any additive submonoid of `ℚ≥0` via the Frobenius coin bound.

**Main declarations**

- `AddCommMonoid.completeIntegralClosure`, `AddCommMonoid.completeIntegralClosure_def`, `AddCommMonoid.mem_completeIntegralClosure_iff`, `AddCommMonoid.mrange_of_le_completeIntegralClosure`, `AddCommMonoid.of_mem_completeIntegralClosure`, `AddCommMonoid.normalization_le_completeIntegralClosure`.
- `IsCompletelyIntegrallyClosedAddMonoid`, `isCompletelyIntegrallyClosedAddMonoid_iff`, `isCompletelyIntegrallyClosedAddMonoid_iff_eq`, `IsCompletelyIntegrallyClosedAddMonoid.toIsNormalAddMonoid`, `isCompletelyIntegrallyClosedAddMonoid_iff_of_isCancelAdd`, `AddSubmonoid.isCompletelyIntegrallyClosedAddMonoid_iff`, `AddEquiv.isCompletelyIntegrallyClosedAddMonoid_iff`, `AddCommGroup.instIsCompletelyIntegrallyClosedAddMonoid`, `Nat.instIsCompletelyIntegrallyClosedAddMonoid`.
- `AddSubmonoid.mem_completeIntegralClosure_iff_nonneg`, `AddSubmonoid.isCompletelyIntegrallyClosedAddMonoid_iff_nonneg`.

**Literature-linked results**

- *theorem, close match* — Conductor characterizations, inclusion of root/normal closure in the complete integral closure, and permanence properties. (12 declarations; Geroldinger & Halter-Koch 2006; Halter-Koch 1998; Gilmer 1984)

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Halter-Koch 1998](https://openalex.org/W1267258532), *Ideal Systems: An Introduction to Multiplicative Ideal Theory*; [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*


### Direct-Sum (`Finsupp`) Transfer for Monoid Factorization

`PaperLib.Algebra.MonoidFactorization.DirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/DirectSum.lean) · 16 public theorems · 4 definitions · 756 lines

This module establishes that all seven factorization classes on additive commutative monoids (`IsAtomicAddMonoid`, `IsAntimatterAddMonoid`, `IsACCPAddMonoid`, `IsBoundedFactorizationAddMonoid`, `IsFiniteFactorizationAddMonoid`, `IsHalfFactorialAddMonoid`, and `IsUniqueFactorizationAddMonoid`) transfer along direct sums `ι →₀ M`: forward for every index type `ι`, and equivalently whenever `Nonempty ι`.

**Main declarations**

- `Finsupp.reducedAddEquiv`: canonical additive equivalence `ReducedAddMonoid (ι →₀ M) ≃+ (ι →₀ ReducedAddMonoid M)`.
- `Finsupp.addIrreducible_iff_of_subsingleton_addUnits`: characterization of additive atoms of `ι →₀ M` as standard singletons `Finsupp.single i a` for pointed `M`.
- `Finsupp.pointedAtomEquiv`: canonical bijection between reduced atoms of `ι →₀ M` and `ι × {a : ReducedAddMonoid M // AddIrreducible a}` for pointed `M`.
- `Finsupp.addFactorizationEquiv`: canonical additive equivalence `AddFactorization (ι →₀ M) ≃+ (ι →₀ AddFactorization M)` for pointed `M`.
- `Finsupp.isAtomicAddMonoid`, `Finsupp.isAntimatterAddMonoid`, `Finsupp.isACCPAddMonoid`, `Finsupp.isBoundedFactorizationAddMonoid`, `Finsupp.isFiniteFactorizationAddMonoid`, `Finsupp.isHalfFactorialAddMonoid`, `Finsupp.isUniqueFactorizationAddMonoid`: forward transfer from `M` to `ι →₀ M`.
- `Finsupp.isAtomicAddMonoid_iff`, `Finsupp.isAntimatterAddMonoid_iff`, `Finsupp.isACCPAddMonoid_iff`, `Finsupp.isBoundedFactorizationAddMonoid_iff`, `Finsupp.isFiniteFactorizationAddMonoid_iff`, `Finsupp.isHalfFactorialAddMonoid_iff`, `Finsupp.isUniqueFactorizationAddMonoid_iff`: exact equivalence between `ι →₀ M` and `M` for `[Nonempty ι]`.

**Literature-linked results**

- *theorem, close match* — Transfer of atomicity, ACCP, bounded factorization, finite factorization, half-factoriality, and unique factorization across direct sums. (16 declarations; Geroldinger & Halter-Koch 2006; Anderson, Anderson & Zafrullah 1990)

**Sources**: [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Anderson, Anderson & Zafrullah 1990](https://doi.org/10.1016/0022-4049(90)90074-r), *Factorization in integral domains*


### Elasticity, Acceptable Elasticity, and Strongly Reduced Presentations

`PaperLib.Algebra.MonoidFactorization.Elasticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/Elasticity.lean) · 75 public theorems · 12 definitions · 1,456 lines

Flags: 2 formalization caveats

This module develops additive element and monoid elasticities (`addElementElasticity`, `addMonoidElasticity`), acceptable elasticity (`HasAcceptableAddElasticity`), pointed indexed atom-sum characterizations of `addFactorizationLengths`, guarded `ℝ`-supremum formulas, strongly reduced presentations (`presentationLattice`, `IsStronglyReducedPresentation`, `presentationPairSubmonoid`, `IsMinimalGeneratingFamily`), and the Hilbert-basis elasticity formula of Rosales, García-Sánchez, and García-García (*Semigroup Forum* 68 (2004), Theorem 15), together with a concrete `[Nontrivial]` benchmark on `AffineAddMonoid.cuspSubmonoid = ⟨2, 3⟩ ⊆ ℕ`.

**Main declarations**

- `AddCommMonoid.addElementElasticity`, `AddCommMonoid.addMonoidElasticity`, `AddCommMonoid.HasAcceptableAddElasticity`, `IsAddUnit.addElementElasticity_eq_zero`, `AddIrreducible.addElementElasticity_eq_one`, `AddCommMonoid.one_le_addElementElasticity`, `AddCommMonoid.isHalfFactorialAddMonoid_iff_addMonoidElasticity_le_one`, `AddCommMonoid.isHalfFactorialAddMonoid_iff_addMonoidElasticity_eq_one`.
- `AddEquiv.addElementElasticity_apply`, `AddEquiv.addMonoidElasticity_congr`, `AddEquiv.hasAcceptableAddElasticity_iff`, `AddCommMonoid.addElementElasticity_toReduced`, `AddCommMonoid.addMonoidElasticity_reducedAddMonoid`, `AddCommMonoid.hasAcceptableAddElasticity_reducedAddMonoid_iff`.
- `AddCommMonoid.mem_addFactorizationLengths_iff_exists_fin_sum`, `AddCommMonoid.addElementElasticity_eq_sSup_div_sInf`, `AddCommMonoid.toReal_addElementElasticity_eq_sSup`, `AddCommMonoid.toReal_addElementElasticity_eq_sSup_atomSum`, `AddCommMonoid.toReal_addMonoidElasticity_eq_sSup`, `AddCommMonoid.hasAcceptableAddElasticity_iff_toReal`.
- `AddCommMonoid.presentationLattice`, `AddCommMonoid.presentationLattice_eq_closure_toricIdeal`, `AddCommMonoid.IsStronglyReducedPresentation`, `AddCommMonoid.isStronglyReducedPresentation_of_pos_weight`, `AddCommMonoid.presentationPairSubmonoid`, `AddCommMonoid.IsMinimalGeneratingFamily`, `AddCommMonoid.IsStronglyReducedPresentation.isFiniteFactorizationAddMonoid_closure`, `AddCommMonoid.IsStronglyReducedPresentation.addMonoidElasticity_closure_lt_top`, `AddCommMonoid.addMonoidElasticity_closure_eq_iSup_hilbertBasis`, `AddCommMonoid.toReal_addMonoidElasticity_closure_eq_sup'_hilbertBasis`, `AddCommMonoid.hasAcceptableAddElasticity_closure_of_isCancelAdd`.
- `AffineAddMonoid.addElementElasticity_six_cuspSubmonoid`, `AffineAddMonoid.addMonoidElasticity_cuspSubmonoid`, `AffineAddMonoid.hasAcceptableAddElasticity_cuspSubmonoid`.

**Literature-linked results**

- *theorem, close match* — Bounds and half-factorial characterizations of elasticity and finiteness properties of presentation lattices. (75 declarations; Geroldinger & Halter-Koch 2006; Chapman, García-Sánchez, Llena et al. 2006; Halter-Koch 1992)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Chapman, García-Sánchez, Llena et al. 2006](https://doi.org/10.1007/s00229-006-0008-8), *The Catenary and Tame Degree in Finitely Generated Commutative Cancellative Monoids*; [Halter-Koch 1992](https://doi.org/10.1007/bf02574329), *Finiteness theorems for factorizations*


### Idf-Monoids, Divisor Characterizations of Finite Factorization, and Positive Total Orders

`PaperLib.Algebra.MonoidFactorization.FiniteFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/FiniteFactorization.lean) · 17 public theorems · 4 definitions · 694 lines

This module develops additive idf-monoids (`IsIdfAddMonoid`), the Anderson--Anderson--Zafrullah equivalence characterizing cancellative finite factorization monoids, and Levi's positive total order extension theorem for pointed cancellative torsion-free commutative monoids:

1. **Additive idf-monoids (`IsIdfAddMonoid`)**: an additive commutative monoid `M` is an *idf-monoid* (irreducible divisor finite) if every `x : M` has only finitely many reduced additive atom divisors `a : ReducedAddMonoid M` dividing `toReduced x`. Establishes isomorphism invariance (`AddEquiv.isIdfAddMonoid_iff`), reduction invariance (`AddCommMonoid.reducedAddMonoid_isIdfAddMonoid_iff`), simplification on pointed monoids (`isIdfAddMonoid_iff_of_subsingleton_addUnits`), and the bridge instances `IsFiniteFactorizationAddMonoid.toIsIdfAddMonoid` and `IsAntimatterAddMonoid.toIsIdfAddMonoid`.
2. **Anderson--Anderson--Zafrullah characterization**: for any cancellative additive commutative monoid `M`, proves via Dickson's lemma (`Pi.wellQuasiOrderedLE`) that finite factorization, atomicity plus idf, and finiteness of reduced principal divisor sets are pairwise equivalent (`isFiniteFactorizationAddMonoid_tfae`, `isFiniteFactorizationAddMonoid_iff_isAtomic_and_isIdf`, `isFiniteFactorizationAddMonoid_iff_finite_reducedDivisors`, `isFiniteFactorizationAddMonoid_iff_finite_divisors`), and deduces `AffineAddMonoid.instIsFiniteFactorizationAddMonoid` for every pointed affine additive monoid.
3. **Levi's positive total order extension**: proves via Zorn's lemma on pointed submonoids of the Grothendieck group that every pointed cancellative torsion-free additive commutative monoid `M` admits a translation-invariant total order on `Algebra.GrothendieckAddGroup M` making `of M` nonnegative (and strictly positive off `0`), inducing a compatible positive total order on `M` (`AddCommMonoid.exists_linearOrder_grothendieck_of_subsingleton_addUnits`, `AddCommMonoid.grothendieck_of_pos_of_ne_zero`, `AddCommMonoid.exists_linearOrder_of_subsingleton_addUnits`).
4. **Separating witnesses**: verifies that `ℚ≥0` is idf (being antimatter) without being FFM (`NNRat.instIsIdfAddMonoid`, `NNRat.not_isFiniteFactorizationAddMonoid`), while `AddCommMonoid.hfNotFfSubmonoid` is atomic (in fact half-factorial) without being idf (`AddCommMonoid.not_isIdfAddMonoid_hfNotFfSubmonoid`).

**Main declarations**

- `AddCommMonoid.IsIdfAddMonoid`, `AddCommMonoid.isIdfAddMonoid_iff`, `AddEquiv.isIdfAddMonoid_iff`, `AddCommMonoid.reducedAddMonoid_isIdfAddMonoid_iff`, `AddCommMonoid.isIdfAddMonoid_iff_of_subsingleton_addUnits`, `IsFiniteFactorizationAddMonoid.toIsIdfAddMonoid`, `IsAntimatterAddMonoid.toIsIdfAddMonoid`.
- `AddCommMonoid.isFiniteFactorizationAddMonoid_iff_isAtomic_and_isIdf`, `AddCommMonoid.isFiniteFactorizationAddMonoid_iff_finite_reducedDivisors`, `AddCommMonoid.isFiniteFactorizationAddMonoid_tfae`, `AddCommMonoid.isFiniteFactorizationAddMonoid_iff_finite_divisors`, `IsFiniteFactorizationAddMonoid.finite_divisors`, `AddSubmonoid.isFiniteFactorizationAddMonoid_of_subsingleton_addUnits`, `AffineAddMonoid.instIsFiniteFactorizationAddMonoid`, `AffineAddMonoid.isFiniteFactorizationAddMonoid_cuspSubmonoid`.
- `AddCommMonoid.exists_linearOrder_grothendieck_of_subsingleton_addUnits`, `AddCommMonoid.grothendieck_of_pos_of_ne_zero`, `AddCommMonoid.exists_linearOrder_of_subsingleton_addUnits`, `AddCommMonoid.exists_linearOrder_hfNotFfSubmonoid`.
- `NNRat.instIsIdfAddMonoid`, `NNRat.not_isFiniteFactorizationAddMonoid`, `AddCommMonoid.not_isIdfAddMonoid_hfNotFfSubmonoid`.

**Literature-linked results**

- *theorem, close match* — Anderson–Anderson–Zafrullah characterization of finite-factorization monoids via atomic idf-monoids and Levi's positive total order extension theorem. (17 declarations; Geroldinger & Halter-Koch 2006; Anderson, Anderson & Zafrullah 1990; Halter-Koch 1992)

**Sources**: [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Grillet 2001](https://doi.org/10.1007/978-1-4757-3389-1), *Commutative Semigroups*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Anderson, Anderson & Zafrullah 1990](https://doi.org/10.1016/0022-4049(90)90074-r), *Factorization in integral domains*; [Halter-Koch 1992](https://doi.org/10.1007/bf02574329), *Finiteness theorems for factorizations*


### Elasticity and Finitely Primary Monoids

`PaperLib.Algebra.MonoidFactorization.FinitelyPrimary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/FinitelyPrimary.lean) · 36 public theorems · 9 definitions · 1,000 lines

This module develops the elasticity invariant `AddCommMonoid.monoidElasticity` of an additive commutative monoid and studies finitely primary submonoids `AddSubmonoid.IsFinitelyPrimary`:

1. **Elasticity (`AddCommMonoid.monoidElasticity`)**: defined in `ENNReal` as the supremum of `1` and all length ratios `(l : ENNReal) / (k : ENNReal)` arising from factorizations of the same element `x : M`, satisfying `1 ≤ monoidElasticity M`, `monoidElasticity M = 1 ↔ IsHalfFactorialAddMonoid M` for atomic monoids, and invariance under additive equivalences (`AddEquiv.monoidElasticity_congr`) and unit reduction (`reducedAddMonoid_monoidElasticity`).
2. **Finitely primary monoids (`AddSubmonoid.IsFinitelyPrimary`)**: submonoids `H ≤ F₀ × (Fin s → ℕ)` of rank `s > 0` and exponent `α > 0` whose non-units have strictly positive `(Fin s → ℕ)`-coordinates and which contain all pairs `(u, e)` with `∀ i, α ≤ e i`. Every finitely primary monoid is a bounded factorization monoid, has finite elasticity `monoidElasticity H < ⊤` iff `s = 1` (`≤ 2 * α - 1` when `s = 1`, `= ⊤` when `2 ≤ s`), and satisfies `AddMonoid.FG H ↔ s = 1 ∧ Finite (F₀ ⧸ H.unitZeroSubgroup) ∧ AddMonoid.FG H.unitZeroSubgroup` (specializing to `AddMonoid.FG H ↔ s = 1 ∧ Finite F₀` when `Subsingleton (AddUnits H)`).
3. **Rank-1 elasticity formula and concrete witnesses**: when `s = 1` and `Finite (F₀ ⧸ H.unitZeroSubgroup)` (in particular when `AddMonoid.FG H` or `Finite F₀`), if all atoms `a ∈ addAtomSet H` satisfy `n_min ≤ a.1.2 0 ≤ n_max` with both bounds attained, then `monoidElasticity H = (n_max : ENNReal) / (n_min : ENNReal)`. Concrete witnesses compute `monoidElasticity ℕ = 1` and `monoidElasticity AffineAddMonoid.cuspSubmonoid = 3 / 2`.

**Main declarations**

- `AddCommMonoid.monoidElasticity`, `AddCommMonoid.monoidElasticity_def`, `AddCommMonoid.one_le_monoidElasticity`, `AddCommMonoid.div_le_monoidElasticity`, `AddCommMonoid.monoidElasticity_le_iff`, `AddCommMonoid.monoidElasticity_eq_one_iff`, `AddCommMonoid.monoidElasticity_eq_one_iff_isHalfFactorialAddMonoid`, `AddCommMonoid.monoidElasticity_of_isHalfFactorialAddMonoid`, `AddEquiv.monoidElasticity_congr`, `AddCommMonoid.reducedAddMonoid_monoidElasticity`: definition, characterization, and invariance of monoid elasticity.
- `AddSubmonoid.IsFinitelyPrimary`, `AddSubmonoid.isFinitelyPrimary_def`, `AddSubmonoid.isFinitelyPrimary_iff`, `AddSubmonoid.unitZeroSubgroup`, `AddSubmonoid.IsFinitelyPrimary.isBoundedFactorizationAddMonoid`, `AddSubmonoid.IsFinitelyPrimary.isAtomicAddMonoid`: finitely primary monoids, their unit subgroup, and bounded-factorization atomicity.
- `AddSubmonoid.IsFinitelyPrimary.monoidElasticity_eq_top_of_two_le`, `AddSubmonoid.IsFinitelyPrimary.monoidElasticity_le`, `AddSubmonoid.IsFinitelyPrimary.monoidElasticity_lt_top_iff`, `AddSubmonoid.IsFinitelyPrimary.fg_iff`, `AddSubmonoid.IsFinitelyPrimary.fg_iff_of_subsingleton_addUnits`, `AddSubmonoid.IsFinitelyPrimary.monoidElasticity_eq_div_of_finite_quotient`, `AddSubmonoid.IsFinitelyPrimary.monoidElasticity_eq_div`, `AddSubmonoid.IsFinitelyPrimary.monoidElasticity_eq_div_of_finite`: elasticity finiteness dichotomy, finite-generation characterizations, and rank-1 formula.
- `AddCommMonoid.monoidElasticity_nat`, `AddCommMonoid.monoidElasticity_cuspSubmonoid`: concrete computations for `ℕ` and `AffineAddMonoid.cuspSubmonoid`.

**Literature-linked results**

- *theorem, close match* — Half-factoriality criterion ρ(M) = 1 and unbounded elasticity of non-cyclic finitely primary monoids. (36 declarations; Geroldinger & Halter-Koch 2006; Geroldinger, Hassler & Lettl 2007)

**Sources**: [Halter-Koch 1998](https://openalex.org/W1267258532), *Ideal Systems: An Introduction to Multiplicative Ideal Theory*; [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Geroldinger, Hassler & Lettl 2007](https://doi.org/10.1007/s00233-007-0721-y), *On the Arithmetic of Strongly Primary Monoids*


### Factorization Hierarchy, Weight Criteria, and Characterizations

`PaperLib.Algebra.MonoidFactorization.Hierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/Hierarchy.lean) · 11 public theorems · 2 definitions · 605 lines

This module develops the structural hierarchy and characterizations of additive commutative monoid factorizations above `PaperLib.Algebra.MonoidFactorization.Basic`:

1. The six-property implication hierarchy: `UF → HF → BF → ACCP` and `UF → FF → BF` for arbitrary additive commutative monoids, and `ACCP → Atomic` for cancellative additive commutative monoids.
2. Additive weight criteria (`isBoundedFactorizationAddMonoid_of_weight` and `isFiniteFactorizationAddMonoid_of_weight`) for pointed monoids admitting a uniformly positive real-valued additive homomorphism.
3. The length-homomorphism characterization of half-factoriality (`isHalfFactorialAddMonoid_iff_exists_addMonoidHom_nat`).
4. The `ℚ`-linear independence characterization of unique factorization for pointed atomic submonoids of `ℚ`-vector spaces (`AddSubmonoid.isUniqueFactorizationAddMonoid_iff_linearIndependent`).

**Main declarations**

- `IsUniqueFactorizationAddMonoid.toIsHalfFactorialAddMonoid`, `IsUniqueFactorizationAddMonoid.toIsFiniteFactorizationAddMonoid`, `IsHalfFactorialAddMonoid.toIsBoundedFactorizationAddMonoid`, `IsFiniteFactorizationAddMonoid.toIsBoundedFactorizationAddMonoid`, `IsBoundedFactorizationAddMonoid.toIsACCPAddMonoid`, `IsACCPAddMonoid.toIsAtomicAddMonoid`: the six-property implication hierarchy.
- `AddCommMonoid.toReducedEquiv`, `AddCommMonoid.addFactorizationLength_mul_le_of_weight`, `AddCommMonoid.addFactorizationLength_le_div_of_weight`, `AddCommMonoid.isBoundedFactorizationAddMonoid_of_weight`, `AddCommMonoid.isFiniteFactorizationAddMonoid_of_weight`: additive weight criteria.
- `IsHalfFactorialAddMonoid.lengthHom`, `IsHalfFactorialAddMonoid.lengthHom_mem_addFactorizationLengths`, `IsHalfFactorialAddMonoid.lengthHom_eq_of_mem_addFactorizationLengths`, `IsHalfFactorialAddMonoid.lengthHom_of_addIrreducible`, `isHalfFactorialAddMonoid_iff_exists_addMonoidHom_nat`: length-homomorphism characterization of half-factoriality.
- `AddSubmonoid.isUniqueFactorizationAddMonoid_iff_linearIndependent`: `ℚ`-linear independence characterization of unique factorization.

**Literature-linked results**

- *theorem, close match* — Additive weight criteria for bounded and finite factorization and properties of the canonical length homomorphism on half-factorial monoids. (11 declarations; Geroldinger & Halter-Koch 2006; Anderson, Anderson & Zafrullah 1990; Halter-Koch 1992)

**Sources**: [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Anderson, Anderson & Zafrullah 1990](https://doi.org/10.1016/0022-4049(90)90074-r), *Factorization in integral domains*; [Halter-Koch 1992](https://doi.org/10.1007/bf02574329), *Finiteness theorems for factorizations*


### Noncommutative Atomic Monoids and Ordered Factorizations

`PaperLib.Algebra.MonoidFactorization.Noncommutative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/Noncommutative.lean) · 57 public theorems · 12 definitions · 964 lines

This module develops the foundational factorization theory of arbitrary (not necessarily commutative) multiplicative monoids `M`:

1. Ordered atomic factorizations (`Monoid.AtomicFactorization`), evaluation homomorphisms (`Monoid.atomicFactorizationMap`), factorization sets (`Monoid.atomicFactorizationsOf`), length sets (`Monoid.lengthSet`), length-set systems (`Monoid.lengthSetSystem`, `Monoid.posLengthSetSystem`), and unions of length sets (`Monoid.unionOfLengthSets`).
2. Arbitrary-monoid and Dedekind-finite identities for atoms, unit products, and length sets.
3. Noncommutative factorization and cancellation classes (`IsAtomicMulMonoid`, `IsAcyclicMonoid`, `IsUnitCancellativeMonoid`), their implication hierarchy, and Dedekind-finiteness.
4. Multiplicative-equivalence invariance (`MulEquiv`) and canonical instances for `FreeMonoid` and `Group`.
5. Unified characterization of units, non-units, irreducibles, and atomicity for submonoids `Submonoid.closure (A ∪ U)` generated by a two-sided `U`-invariant set `A` mapping into a Dedekind-finite target monoid.

**Main declarations**

- `Monoid.atomSet`, `Monoid.AtomicFactorization`, `Monoid.atomicFactorizationMap`, `Monoid.atomicFactorizationsOf`, `Monoid.lengthSet`, `Monoid.lengthSetSystem`, `Monoid.posLengthSetSystem`, `Monoid.unionOfLengthSets`: ordered atomic factorizations and length-set invariants.
- `Irreducible.mul_ne_one`, `Irreducible.ne_one_of_mul`, `Monoid.irreducible_units_mul_units_iff`, `IsDedekindFiniteMonoid.isUnit_list_prod_iff`, `Monoid.atomicFactorizationMap_eq_one_iff`, `Monoid.lengthSet_units_mul_units`: arbitrary-monoid and Dedekind-finite factorization lemmas.
- `Monoid.IsAtomicMulMonoid`, `Monoid.IsAcyclicMonoid`, `Monoid.IsUnitCancellativeMonoid`, `Monoid.IsAtomicMulMonoid.toIsDedekindFiniteMonoid`, `Monoid.IsAcyclicMonoid.toIsUnitCancellativeMonoid`, `Monoid.IsAcyclicMonoid.toIsDedekindFiniteMonoid`, `IsCancelMul.toIsUnitCancellativeMonoid`, `CommMonoid.isUnitCancellativeMonoid_iff_isAcyclicMonoid`: classes and hierarchy.
- `MulEquiv.atomicFactorizationEquiv`, `MulEquiv.lengthSet_apply`, `MulEquiv.isAtomicMulMonoid_iff`, `MulEquiv.isAcyclicMonoid_iff`, `MulEquiv.isUnitCancellativeMonoid_iff`, `FreeMonoid.irreducible_iff`, `FreeMonoid.instIsAtomicMulMonoid`, `FreeMonoid.instIsAcyclicMonoid`, `Group.instIsAtomicMulMonoid`, `Group.instIsAcyclicMonoid`: isomorphism invariance and standard instances.
- `Monoid.isUnit_submonoidClosure_union_iff`, `Monoid.not_isUnit_submonoidClosure_union_iff`, `Monoid.irreducible_submonoidClosure_union_iff`, `Monoid.isAtomicMulMonoid_submonoidClosure_union`: unified submonoid closure characterization.

**Literature-linked results**

- *theorem, close match* — Homomorphism invariance, product laws, and structural properties of ordered factorizations and length sets in noncommutative monoids. (57 declarations; Baeth & Smertnig 2015; Geroldinger & Halter-Koch 2006)

**Sources**: [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; Okniński 1991, *Semigroup algebras*; [Baeth & Smertnig 2015](https://doi.org/10.1016/j.jalgebra.2015.06.007), *Factorization theory: From commutative to noncommutative settings*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*


### Additive Primes and Strong Atoms of Commutative Monoids

`PaperLib.Algebra.MonoidFactorization.StrongAtom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/StrongAtom.lean) · 82 public theorems · 12 definitions · 1,433 lines

This module develops additive primes (`AddCommMonoid.IsAddPrime`) and strong additive atoms (`AddCommMonoid.IsAddStrongAtom`) over arbitrary additive commutative monoids `M`, extending `PaperLib.Algebra.MonoidFactorization.Basic`, `PaperLib.Algebra.MonoidFactorization.DirectSum`, and `PaperLib.Algebra.MonoidFactorization.Witnesses`:

1. `AddCommMonoid.IsAddPrime`, `AddCommMonoid.IsAddStrongAtom`, `AddCommMonoid.addPrimeSet`, and `AddCommMonoid.addStrongAtomSet`, together with reduction invariance (`toReduced`), zero/unit behavior, singleton factorization characterization, and the pointed cancellative non-strong-atom witness (`AddCommMonoid.isAddStrongAtom_iff_not_exists_nsmul_eq_sum_atoms`).
2. The canonical inclusions `addPrimeSet M ⊆ addStrongAtomSet M ⊆ addAtomSet M` (requiring `[IsCancelAdd M]` for the first inclusion) and the UFM characterizations `AddCommMonoid.addStrongAtomSet_eq_addAtomSet_of_isUniqueFactorizationAddMonoid` and `AddCommMonoid.isUniqueFactorizationAddMonoid_iff_addPrimeSet_eq_addAtomSet`.
3. `AddEquiv` transport and `Set.encard` invariance for `addAtomSet`, `addStrongAtomSet`, and `addPrimeSet`.
4. Direct-sum (`Finsupp`) and direct-product (`Pi`) characterizations and `Set.encard` formulas for pointed monoids and unit-only monoids/groups.
5. Canonical concrete witnesses (`ℕ`, `ℤ`, `ℚ≥0`, `Fin d → ℕ`, `Fin d → ℤ`) and the strict separation `∅ = addPrimeSet hfNotUfSubmonoid ⊂ addStrongAtomSet hfNotUfSubmonoid ⊂ addAtomSet hfNotUfSubmonoid` on `AddCommMonoid.hfNotUfSubmonoid`.

**Main declarations**

- `AddCommMonoid`: `IsAddPrime`, `isAddPrime_def`, `isAddPrime_iff`, `IsAddStrongAtom`, `isAddStrongAtom_def`, `isAddStrongAtom_iff`, `IsAddStrongAtom.addIrreducible`, `isAddStrongAtom_iff_eq_singleton`, `isAddStrongAtom_of_addIrreducible_forall_pos`, `addStrongAtomSet`, `addStrongAtomSet_def`, `mem_addStrongAtomSet_iff`, `addStrongAtomSet_subset_addAtomSet`, `addPrimeSet`, `addPrimeSet_def`, `mem_addPrimeSet_iff`, `addPrimeSet_eq_empty_of_forall_isAddUnit`, `addStrongAtomSet_eq_empty_of_forall_isAddUnit`, `not_isAddPrime_zero`, `not_isAddStrongAtom_zero`, `IsAddPrime.not_isAddUnit`, `IsAddStrongAtom.not_isAddUnit`, `isAddPrime_toReduced_iff`, `isAddStrongAtom_toReduced_iff`, `exists_pos_nsmul_eq_sum_atoms_of_not_isAddStrongAtom`, `isAddStrongAtom_iff_not_exists_nsmul_eq_sum_atoms`, `IsAddPrime.addIrreducible`, `IsAddPrime.subsingleton_addFactorizationsOf`, `IsAddPrime.isAddStrongAtom`, `addPrimeSet_subset_addStrongAtomSet`, `addStrongAtomSet_eq_addAtomSet_of_isUniqueFactorizationAddMonoid`, `isUniqueFactorizationAddMonoid_iff_addPrimeSet_eq_addAtomSet`.
- `AddEquiv`: `isAddPrime_map_iff`, `isAddStrongAtom_map_iff`, `addAtomSet_image`, `addStrongAtomSet_image`, `addPrimeSet_image`, `addAtomSet_encard_eq`, `addStrongAtomSet_encard_eq`, `addPrimeSet_encard_eq`.
- `Finsupp` & `Pi`: `Finsupp.isAddStrongAtom_iff_of_subsingleton_addUnits`, `Finsupp.addAtomSetEquivSigma`, `Finsupp.addStrongAtomSetEquivSigma`, `Finsupp.addAtomSet_encard`, `Finsupp.addStrongAtomSet_encard`, `Pi.addIrreducible_iff_of_subsingleton_addUnits`, `Pi.isAddStrongAtom_iff_of_subsingleton_addUnits`, `Pi.addAtomSet_encard`, `Pi.addStrongAtomSet_encard`, `Pi.addAtomSet_eq_empty_of_forall_isAddUnit`, `Pi.addStrongAtomSet_eq_empty_of_forall_isAddUnit`, `Pi.addAtomSet_encard_of_forall_isAddUnit`, `Pi.addStrongAtomSet_encard_of_forall_isAddUnit`.
- Concrete witnesses: `Nat.{addAtomSet_eq,addStrongAtomSet_eq,addPrimeSet_eq}`, `Nat.{addAtomSet_encard,addStrongAtomSet_encard,addPrimeSet_encard}`, `Int.{addAtomSet_eq_empty,addStrongAtomSet_eq_empty,addPrimeSet_eq_empty}`, `Int.{addAtomSet_encard,addStrongAtomSet_encard,addPrimeSet_encard}`, `NNRat.{addPrimeSet_eq_empty,addStrongAtomSet_eq_empty,addAtomSet_eq_empty}`, `NNRat.{addPrimeSet_encard,addStrongAtomSet_encard,addAtomSet_encard}`, `Pi.{finNat_addAtomSet_encard,finNat_addStrongAtomSet_encard}`, `Pi.{finInt_addAtomSet_eq_empty,finInt_addStrongAtomSet_eq_empty,finInt_addPrimeSet_eq_empty}`, `Pi.{finInt_addAtomSet_encard,finInt_addStrongAtomSet_encard,finInt_addPrimeSet_encard}`, `AddCommMonoid.{addAtomSet_hfNotUfSubmonoid,addStrongAtomSet_hfNotUfSubmonoid}`, `AddCommMonoid.addPrimeSet_hfNotUfSubmonoid`, `AddCommMonoid.addPrimeSet_ssubset_addStrongAtomSet_hfNotUfSubmonoid`, `AddCommMonoid.addStrongAtomSet_ssubset_addAtomSet_hfNotUfSubmonoid`.

**Literature-linked results**

- *theorem, close match* — Implications Prime ⇒ StrongAtom ⇒ Irreducible, singleton-factorization characterizations of strong atoms, and direct-sum transfer. (82 declarations; Geroldinger & Halter-Koch 2006; Anderson, Anderson & Zafrullah 1990)

**Sources**: [Halter-Koch 1998](https://openalex.org/W1267258532), *Ideal Systems: An Introduction to Multiplicative Ideal Theory*; [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Anderson, Anderson & Zafrullah 1990](https://doi.org/10.1016/0022-4049(90)90074-r), *Factorization in integral domains*


### Tame Degree of Commutative Monoids

`PaperLib.Algebra.MonoidFactorization.TameDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/TameDegree.lean) · 25 public theorems · 8 definitions · 1,286 lines

This module develops the local and global tame degrees of additive commutative monoids, proving the fundamental inequality `catenaryDegree M ≤ tameDegree M`, the characterization of factoriality (`tameDegree M = 0`), the minimal-multiple characterization of the local tame degree, invariance under additive equivalences and unit reduction, binary product and prime-splitting formulas, and explicit computations for `ℕ` and the numerical cusp monoid `⟨2, 3⟩_ℕ`.

**Main declarations**

- `AddCommMonoid.localTameDegree`, `AddCommMonoid.localTameDegree_def`, `AddCommMonoid.localTameDegree_le_iff`, `AddCommMonoid.localTameDegree_le_natCast_iff`, `AddCommMonoid.natCast_lt_localTameDegree_iff`, `AddCommMonoid.localTameDegree_eq_zero_iff`, `AddCommMonoid.two_le_localTameDegree_of_pos`: local tame degree at a reduced atom.
- `AddCommMonoid.tameDegree`, `AddCommMonoid.tameDegree_def`, `AddCommMonoid.localTameDegree_le_tameDegree`, `AddCommMonoid.tameDegree_le_iff`, `AddCommMonoid.tameDegree_le_natCast_iff`, `AddCommMonoid.two_le_tameDegree_of_pos`, `AddCommMonoid.catenaryDegree_le_tameDegree`, `AddCommMonoid.tameDegree_eq_zero_of_isUniqueFactorizationAddMonoid`, `AddCommMonoid.tameDegree_eq_zero_iff_isUniqueFactorizationAddMonoid`: global tame degree, comparison with the catenary degree, and characterization of unique factorization.
- `AddCommMonoid.localTameDegree_le_natCast_iff_minimal`, `AddCommMonoid.localTameDegree_toReduced_le_natCast_iff`: minimal-multiple characterization of the local tame degree.
- `AddEquiv.localTameDegree_congr`, `AddEquiv.tameDegree_congr`, `AddCommMonoid.reducedAddMonoid_tameDegree`, `AddCommMonoid.tameDegree_prod`, `AddCommMonoid.tameDegree_finsupp_prod`, `AddCommMonoid.tameDegree_eq_tameDegree_submonoid_of_primes`: invariance, direct-product, and prime-splitting formulas.
- `AddCommMonoid.tameDegree_nat`, `AddCommMonoid.tameDegree_cuspSubmonoid`: explicit tame degrees `0` and `3`.

**Literature-linked results**

- *theorem, close match* — Inequality catenaryDegree M ≤ tameDegree M, factoriality criterion tameDegree M = 0, and product/splitting formulas. (25 declarations; Geroldinger & Halter-Koch 2006; Chapman, García-Sánchez, Llena et al. 2006; Geroldinger & Hassler 2008)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Chapman, García-Sánchez, Llena et al. 2006](https://doi.org/10.1007/s00229-006-0008-8), *The Catenary and Tame Degree in Finitely Generated Commutative Cancellative Monoids*; [Geroldinger & Hassler 2008](https://doi.org/10.1016/j.jpaa.2007.10.020), *Local tameness of v-noetherian monoids*


### Separating Witnesses for the Factorization Hierarchy

`PaperLib.Algebra.MonoidFactorization.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/Witnesses.lean) · 11 public theorems · 6 definitions · 993 lines

This module constructs concrete `[Nontrivial]` pointed additive submonoids separating every strict arrow in the six-property factorization hierarchy `UF → HF → BF → ACCP → Atomic` and `UF → FF → BF`:

1. `AddCommMonoid.hfNotUfSubmonoid = ⟨(1, 0), (1, 1), (1, 2)⟩ ⊆ ℕ × ℕ`: half-factorial (and finite-factorization) but not unique factorization.
2. `AddCommMonoid.hfNotFfSubmonoid = {(n, k) : ℕ × ℤ | n = 0 → k = 0}`: half-factorial but not finite-factorization.
3. `AddCommMonoid.ffNotHfSubmonoid = ⟨2, 3⟩ ⊆ ℕ`: finite-factorization but not half-factorial.
4. `AddCommMonoid.accpNotBfSubmonoid = ⟨1 / p : p prime⟩ ⊆ ℚ`: satisfies ACCP but not bounded factorization.
5. `AddCommMonoid.atomicNotAccpSubmonoid = ⟨(2 / 3) ^ n : n ∈ ℕ⟩ ⊆ ℚ`: atomic but does not satisfy ACCP.

**Main declarations**

- `AddCommMonoid.hfNotUfSubmonoid`, `AddCommMonoid.isHalfFactorialAddMonoid_hfNotUfSubmonoid`, `AddCommMonoid.not_isUniqueFactorizationAddMonoid_hfNotUfSubmonoid`.
- `AddCommMonoid.hfNotFfSubmonoid`, `AddCommMonoid.isHalfFactorialAddMonoid_hfNotFfSubmonoid`, `AddCommMonoid.not_isFiniteFactorizationAddMonoid_hfNotFfSubmonoid`.
- `AddCommMonoid.ffNotHfSubmonoid`, `AddCommMonoid.isFiniteFactorizationAddMonoid_ffNotHfSubmonoid`, `AddCommMonoid.not_isHalfFactorialAddMonoid_ffNotHfSubmonoid`.
- `AddCommMonoid.accpNotBfSubmonoid`, `AddCommMonoid.isACCPAddMonoid_accpNotBfSubmonoid`, `AddCommMonoid.not_isBoundedFactorizationAddMonoid_accpNotBfSubmonoid`.
- `AddCommMonoid.atomicNotAccpSubmonoid`, `AddCommMonoid.isAtomicAddMonoid_atomicNotAccpSubmonoid`, `AddCommMonoid.not_isACCPAddMonoid_atomicNotAccpSubmonoid`.

**Literature-linked results**

- *theorem, close match* — Verification of strictness of every implication in the six-class monoid factorization hierarchy. (11 declarations; Geroldinger & Halter-Koch 2006; Anderson, Anderson & Zafrullah 1990; Halter-Koch 1992)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Anderson, Anderson & Zafrullah 1990](https://doi.org/10.1016/0022-4049(90)90074-r), *Factorization in integral domains*; [Halter-Koch 1992](https://doi.org/10.1007/bf02574329), *Finiteness theorems for factorizations*


### Zero-Sum Submonoids, Transfer Homomorphisms, and Divisor Theories

`PaperLib.Algebra.MonoidFactorization.ZeroSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidFactorization/ZeroSum.lean) · 51 public theorems · 13 definitions · 1,049 lines

Zero-sum submonoids `AddSubmonoid.zeroSum`, transfer homomorphisms `AddMonoidHom.IsTransferAddHom`, divisor theories `AddCommMonoid.IsDivisorTheory` with their class-group transfer homomorphisms, and concrete `ZMod 2` / `ZMod 3` witnesses.

**Main declarations**

- `AddSubmonoid.zeroSum`, `AddSubmonoid.zeroSumWeight`, `AddSubmonoid.fg_zeroSum`, `AddSubmonoid.isAffineAddMonoid_zeroSum`, `AddSubmonoid.finite_addAtomSet_zeroSum`, `AddSubmonoid.isFiniteFactorizationAddMonoid_zeroSum`, `AddSubmonoid.zeroSum_sum_le_card_of_addIrreducible`.
- `AddMonoidHom.IsTransferAddHom`, `AddMonoidHom.addIrreducible_map_iff_of_isTransferAddHom`, `AddMonoidHom.transferAddFactorization`, `AddMonoidHom.addFactorizationsOf_map_of_isTransferAddHom`, `AddMonoidHom.addFactorizationLengths_map_of_isTransferAddHom`, `AddMonoidHom.isAtomicAddMonoid_iff_of_isTransferAddHom`.
- `AddCommMonoid.IsDivisorTheory`, `AddCommMonoid.DivisorClassGroup`, `AddCommMonoid.toDivisorClass`, `AddCommMonoid.primeDivisorClasses`, `AddCommMonoid.divisorTransferHom`, `AddCommMonoid.IsDivisorTheory.isTransferAddHom`.
- `AddSubmonoid.addAtomSet_zeroSum_zmod_two`, `AddSubmonoid.addAtomSet_zeroSum_zmod_three`, `AddSubmonoid.not_isHalfFactorialAddMonoid_zeroSum_zmod_three`.

**Literature-linked results**

- *theorem, close match* — Bounded factorization, complete integral closure, and finiteness of zero-sum monoids, and preservation of length sets along transfer homomorphisms. (51 declarations; Geroldinger & Halter-Koch 2006; Halter-Koch 1992)

**Sources**: [Halter-Koch 1998](https://openalex.org/W1267258532), *Ideal Systems: An Introduction to Multiplicative Ideal Theory*; [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Halter-Koch 1992](https://doi.org/10.1007/bf02574329), *Finiteness theorems for factorizations*


