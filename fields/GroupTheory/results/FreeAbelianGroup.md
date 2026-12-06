# Free Abelian Group

Area `PaperLib.GroupTheory.FreeAbelianGroup` of DeepMind's PaperLib: 5 modules, 273 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DiscretelyNormedAbelian` | 36 | Discretely Normed Abelian Groups, Pontryagin's Criterion, and Lawrence's Theorem |
| `NobelingBoundedContinuous/BoundedIntFunctions` | 86 | Nöbeling's Theorem for Bounded Integer-Valued Functions and Free Abelian Subgroups |
| `PontryaginSpeckerBaer/PontryaginBaerSpecker` | 62 | Pontryagin's Criterion, the Prüfer--Kaplansky Splitting Lemma, and the Baer--Specker Group |
| `SmithNormalForm/AlignedBasis` | 47 | Smith Normal Form, Invariant Factors, and Aligned Bases for Free Abelian Subgroups |
| `VanKampenAbelianInterop/VanKampenAbelianization` | 42 | Van Kampen Presentations, Abelianization, and Free Abelian Relation Matrices |

### Discretely Normed Abelian Groups, Pontryagin's Criterion, and Lawrence's Theorem

`PaperLib.GroupTheory.FreeAbelianGroup.DiscretelyNormedAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeAbelianGroup/DiscretelyNormedAbelian.lean) · 36 public theorems · 3 definitions · 691 lines

This module develops discrete group norms on abelian groups, pure closures, finite-rank pigeonhole finiteness, Pontryagin's freeness criterion for countable torsion-free abelian groups, Lawrence's theorem (1984) that every countable discretely normed abelian group is free over $\mathbb{Z}$, and positive and sharpness witnesses.

**Main declarations**

- `PaperLib.AddCommGroup.IsDiscreteGroupNorm`, `PaperLib.CommGroup.IsDiscreteGroupNorm`, `PaperLib.CommGroup.IsDiscreteGroupNorm.toAdditive`: discrete group norms, torsion-freeness, and injective pullbacks.
- `PaperLib.AddCommGroup.pureClosure`, `PaperLib.AddCommGroup.isTorsionFree_quotient_pureClosure`, `PaperLib.AddCommGroup.IsDiscreteGroupNorm.finite_quotient_of_torsion_extension`, `PaperLib.AddCommGroup.IsDiscreteGroupNorm.fg_pureClosure`: pure closures and subcube pigeonhole.
- `PaperLib.AddCommGroup.module_free_of_countable_of_fg_pureClosure`: Pontryagin's freeness criterion.
- `PaperLib.AddCommGroup.IsDiscreteGroupNorm.module_free`, `PaperLib.CommGroup.IsDiscreteGroupNorm.module_free_additive`, `PaperLib.AddCommGroup.exists_basis_nat_of_free_of_countable_of_not_finite`, `PaperLib.AddCommGroup.rank_eq_aleph0_of_free_of_countable_of_not_finite`, `PaperLib.CommGroup.exists_basis_nat_additive_of_isDiscreteGroupNorm`, `PaperLib.CommGroup.rank_additive_eq_aleph0_of_isDiscreteGroupNorm`: Lawrence's theorem.
- `PaperLib.AddCommGroup.isDiscreteGroupNorm_int_abs`, `PaperLib.AddCommGroup.isDiscreteGroupNorm_finsupp_int`, `PaperLib.AddCommGroup.not_isDiscreteGroupNorm_rat_abs`, `PaperLib.AddCommGroup.not_module_free_rat`: positive and sharpness witnesses on $\mathbb{Z}$, $\mathbb{N} \to_0 \mathbb{Z}$, and $\mathbb{Q}$.

**Literature-linked results**

- *theorem, exact match* — Pure-closure torsion-freeness and finite-rank pigeonhole finiteness under a discrete norm, Pontryagin's countable freeness criterion, and Lawrence's theorem (1984) that every countable discretely normed abelian group is free over `ℤ`. (36 declarations; Lawrence 1984; Steprāns 1985; Pontrjagin 1934)

**Sources**: [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Fuchs 1960](https://openalex.org/W3135668875), *Abelian Groups*; [Lawrence 1984](https://doi.org/10.1090/s0002-9939-1984-0728346-9), *Countable Abelian Groups with a Discrete Norm are Free*; [Steprāns 1985](https://doi.org/10.1090/s0002-9939-1985-0770551-0), *A Characterization of Free Abelian Groups*; [Pontrjagin 1934](https://doi.org/10.2307/1968438), *The Theory of Topological Commutative Groups*


### Nöbeling's Theorem for Bounded Integer-Valued Functions and Free Abelian Subgroups

`PaperLib.GroupTheory.FreeAbelianGroup.NobelingBoundedContinuous.BoundedIntFunctions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeAbelianGroup/NobelingBoundedContinuous/BoundedIntFunctions.lean) · 86 public theorems · 18 definitions · 1,099 lines

This module develops the theory of the `ℤ`-module `PaperLib.GroupTheory.FreeAbelianGroup.boundedIntFunctions X` of bounded integer-valued functions on an arbitrary type `X`, establishes its canonical `ℤ`-linear equivalence with the module `LocallyConstant (Profinite.of (Ultrafilter X)) ℤ` of locally constant integer-valued functions on the Stone–Čech compactification `Ultrafilter X`, and deduces Nöbeling's theorem with an explicit `{0, 1}`-valued (characteristic-function) basis as well as the freeness of every subgroup of a free abelian group. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.FreeAbelianGroup.IsBoundedInt`: predicate asserting that `f : X → ℤ` is uniformly bounded in absolute value (equivalently, has finite range).
- `PaperLib.GroupTheory.FreeAbelianGroup.boundedIntFunctions`: the `ℤ`-submodule of `X → ℤ` consisting of bounded integer-valued functions.
- `PaperLib.GroupTheory.FreeAbelianGroup.constBoundedInt`, `PaperLib.GroupTheory.FreeAbelianGroup.constBoundedIntLinearMap`: constant bounded integer-valued functions and the associated `ℤ`-linear inclusion.
- `PaperLib.GroupTheory.FreeAbelianGroup.indicatorBoundedInt`: `{0, 1}`-valued indicator functions in `boundedIntFunctions X`.
- `PaperLib.GroupTheory.FreeAbelianGroup.boundedIntFunctionsComap`, `PaperLib.GroupTheory.FreeAbelianGroup.boundedIntFunctionsCongr`, `PaperLib.GroupTheory.FreeAbelianGroup.boundedIntFunctionsEquivPi`: contravariant pullback, bijection-induced `ℤ`-linear equivalence, and finite-domain identification with `X → ℤ`.
- `PaperLib.GroupTheory.FreeAbelianGroup.boundedIntFunctionsEquivLocallyConstantUltrafilter`: canonical `ℤ`-linear equivalence between `boundedIntFunctions X` and `LocallyConstant (Profinite.of (Ultrafilter X)) ℤ`.
- `PaperLib.GroupTheory.FreeAbelianGroup.profiniteNobelingBasis`, `PaperLib.GroupTheory.FreeAbelianGroup.nobelingBasis`: explicit `ℤ`-bases whose elements are `{0, 1}`-valued clopen / subset indicator functions.
- `PaperLib.GroupTheory.FreeAbelianGroup.profiniteContinuousMapEquivLocallyConstant`: canonical `ℤ`-linear equivalence `C(S, ℤ) ≃ₗ[ℤ] LocallyConstant S ℤ` for profinite `S`.
- `PaperLib.GroupTheory.FreeAbelianGroup.addSubgroupEquivToIntSubmodule`: canonical `ℤ`-linear equivalence `H ≃ₗ[ℤ] H.toIntSubmodule` for an additive subgroup `H`.

**Main results**

- `PaperLib.GroupTheory.FreeAbelianGroup.isBoundedInt_iff_finite_range`, `PaperLib.GroupTheory.FreeAbelianGroup.boundedIntFunctions_eq_top_iff_finite`: finite-range characterization of boundedness and equality with `X → ℤ` if and only if `X` is finite.
- `PaperLib.GroupTheory.FreeAbelianGroup.profinite_clopenIndicator_nobelingBasis`: existence of a clopen-indicator basis for `LocallyConstant S ℤ` for any `S : Profinite`.
- `PaperLib.GroupTheory.FreeAbelianGroup.characteristicFlag_binaryValued_nobelingBasis`: existence of a `{0, 1}`-valued indicator basis for `boundedIntFunctions X` over `ℤ`.
- `PaperLib.GroupTheory.FreeAbelianGroup.nobelingTheorem_boundedZValuedFunctions_isFree`, `PaperLib.GroupTheory.FreeAbelianGroup.nobelingTheorem_profinite_continuousMap_isFree`: Nöbeling's theorem for `boundedIntFunctions X` and `C(S, ℤ)`.
- `PaperLib.GroupTheory.FreeAbelianGroup.freeAbelian_subgroup_isFreeAbelian_wellOrder`, `PaperLib.GroupTheory.FreeAbelianGroup.freeAbelianGroup_subgroup_isFree`, `PaperLib.GroupTheory.FreeAbelianGroup.freeAbelianGroup_subgroup_equiv_freeAbelianGroup`, `PaperLib.GroupTheory.FreeAbelianGroup.freeAbelian_of_injective_addMonoidHom`: every additive subgroup of a free abelian group (and any abelian group embedding into one) is free abelian, derived via `Submodule.free_of_isPrincipalIdealRing` over `ℤ`.

**Sources**: [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech compactification*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Pontryagin's Criterion, the Prüfer--Kaplansky Splitting Lemma, and the Baer--Specker Group

`PaperLib.GroupTheory.FreeAbelianGroup.PontryaginSpeckerBaer.PontryaginBaerSpecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeAbelianGroup/PontryaginSpeckerBaer/PontryaginBaerSpecker.lean) · 62 public theorems · 8 definitions · 1,260 lines

This module develops the classical structure theory of countable and uncountable torsion-free abelian groups unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), using canonical `Mathlib` carriers (`AddCommGroup`, `AddSubgroup`, `FreeAbelianGroup`, `Module.Free ℤ`, `IsAddTorsionFree`, and `AddGroup.FG`).

**Main definitions**

- `PaperLib.GroupTheory.FreeAbelianGroup.IsPureSubgroup`: purity of an additive subgroup `H ≤ A`.
- `PaperLib.GroupTheory.FreeAbelianGroup.pureClosure`: the pure closure of `S ≤ A`.
- `PaperLib.GroupTheory.FreeAbelianGroup.IsFiniteRankSubgroup`: finite-rank subgroups of `A`.
- `PaperLib.GroupTheory.FreeAbelianGroup.IsFreeAbelian`: freeness as a `ℤ`-module (`Module.Free ℤ A`).
- `PaperLib.GroupTheory.FreeAbelianGroup.slenderDualEquivFinsupp`, `PaperLib.GroupTheory.FreeAbelianGroup.slenderDualEquivFreeAbelianGroup`: canonical duality isomorphisms `((ℕ → ℤ) →+ ℤ) ≃+ (ℕ →₀ ℤ)` and `((ℕ → ℤ) →+ ℤ) ≃+ FreeAbelianGroup ℕ`.

**Main results**

- `PaperLib.GroupTheory.FreeAbelianGroup.pureSubgroup_fgQuotient_directSummand`: the Prüfer--Kaplansky splitting lemma; a pure subgroup of a torsion-free abelian group with finitely generated quotient is a direct summand.
- `PaperLib.GroupTheory.FreeAbelianGroup.pontryagin_countableSubgroupFree_iff`: Pontryagin's criterion characterizing when a countable torsion-free abelian group is free abelian.
- `PaperLib.GroupTheory.FreeAbelianGroup.baerSpeckerGroup_notFreeAbelian`: Baer's theorem that the Baer--Specker group `ℕ → ℤ` is not free abelian.
- `PaperLib.GroupTheory.FreeAbelianGroup.specker_slenderDual_zNatHom_freeCountable`: Specker's theorem that every homomorphism `(ℕ → ℤ) →+ ℤ` has finite coordinate support, so `((ℕ → ℤ) →+ ℤ) ≃+ (ℕ →₀ ℤ)` and `((ℕ → ℤ) →+ ℤ) ≃+ FreeAbelianGroup ℕ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*


### Smith Normal Form, Invariant Factors, and Aligned Bases for Free Abelian Subgroups

`PaperLib.GroupTheory.FreeAbelianGroup.SmithNormalForm.AlignedBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeAbelianGroup/SmithNormalForm/AlignedBasis.lean) · 47 public theorems · 11 definitions · 1,328 lines

Flags: 1 formalization caveat

This module develops the existence and uniqueness of Smith normal form over Euclidean domains and integral domains, together with the aligned basis theorem for subgroups of finitely generated free abelian groups and the lattice index determinant formula.

**Main definitions**

- `PaperLib.GroupTheory.SylowSmithArtin.smithDiag`: the rectangular `m × n` diagonal matrix with diagonal entries given by `d : Fin r → R` in the first `r` positions and `0` elsewhere.
- `PaperLib.GroupTheory.SylowSmithArtin.IsDivisibilityChain`: predicate asserting `d i ∣ d j` whenever `i ≤ j`.
- `PaperLib.GroupTheory.SylowSmithArtin.determinantalIdeal`: the `k`-th determinantal ideal of a matrix `A`, generated by all `k × k` minors of `A`.

**Main results**

- `PaperLib.GroupTheory.SylowSmithArtin.determinantalIdeal_unit_mul_unit`: invariance of determinantal ideals under left and right multiplication by matrix units.
- `PaperLib.GroupTheory.SylowSmithArtin.determinantalIdeal_smithDiag_eq_span`: explicit principal generator of the `k`-th determinantal ideal of a Smith diagonal matrix whose diagonal forms a divisibility chain.
- `PaperLib.GroupTheory.SylowSmithArtin.smithNormalForm_exists_divisibilityChain`: existence of Smith normal form with nonzero divisibility-chain invariant factors over any Euclidean domain, and positive invariant factors over `ℤ` (`smithNormalForm_exists_int_pos`).
- `PaperLib.GroupTheory.SylowSmithArtin.smithNormalForm_invariantFactors_unique`: uniqueness of the rank `r` and invariant factors up to associates over any integral domain (and exact equality over `ℤ` in `smithNormalForm_invariantFactors_unique_int`).
- `PaperLib.GroupTheory.SylowSmithArtin.alignedBasis_subgroup_freeAbelian`: aligned `ℤ`-basis theorem for any subgroup `H ≤ (Fin n → ℤ)`, along with versions for `Submodule ℤ (Fin n → ℤ)` and `FreeAbelianGroup (Fin n)`.
- `PaperLib.GroupTheory.SylowSmithArtin.natCard_quotient_range_mulVecLin_eq_natAbs_det`, `PaperLib.GroupTheory.SylowSmithArtin.index_range_mulVecLin_eq_natAbs_det`, and `PaperLib.GroupTheory.SylowSmithArtin.natCard_quotient_range_mulVecLin_eq_prod_invariantFactors`: index and quotient cardinality of a full-rank integer lattice equal `|det A|` and the product of the positive invariant factors.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Existence and determinantal-ideal uniqueness of Smith normal form and invariant factors. (6 declarations; Smith 1861)
- *theorem, exact match* — Aligned Z-basis theorem for subgroups of finitely generated free abelian groups and lattice quotient index equality with |det A| and the product of invariant factors. (5 declarations; Bourbaki 1990)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra II. Chapters 4-7*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*; [Smith 1861](https://doi.org/10.1098/rstl.1861.0016), *XV. On systems of linear indeterminate equations and congruences*


### Van Kampen Presentations, Abelianization, and Free Abelian Relation Matrices

`PaperLib.GroupTheory.FreeAbelianGroup.VanKampenAbelianInterop.VanKampenAbelianization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeAbelianGroup/VanKampenAbelianInterop/VanKampenAbelianization.lean) · 42 public theorems · 24 definitions · 1,384 lines

Bridges `TauCeti.AlgebraicTopology.FundamentalGroup.VanKampen.Presentation.Basic` with abelianization, pushouts in `CommGrpCat`, free abelian targets, trivial-intersection collapses, and integer degree-one Mayer--Vietoris relation matrices under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.VanKampenCompactSuppInterop.abelianizedVanKampenRelations`, `abelianVanKampenQuotientEquiv`, `abelianVanKampenDesc`: abelianized van Kampen relations, quotient presentation, and descent into abelian groups.
- `PaperLib.AlgebraicTopology.VanKampenCompactSuppInterop.mayerVietorisRelator`, `mayerVietorisRelationMatrix`, `abelianFundamentalGroupEquivFreeAbelianQuotient`, `abelianFundamentalGroupHomEquivLeftKernel`: degree-one Mayer--Vietoris relation matrices and free abelian quotient presentations.

**Main results**

- `PaperLib.AlgebraicTopology.VanKampenCompactSuppInterop.isPushout_abelianize_fundamentalGroup` and `vanKampenQuotientEquiv_abelianPushout`: pushout preservation under abelianization.
- `PaperLib.AlgebraicTopology.VanKampenCompactSuppInterop.vanKampenDesc_freeAbelianTarget_ext` and `eq_vanKampenDesc_freeAbelianTarget_iff`: extensionality for free abelian targets.
- `PaperLib.AlgebraicTopology.VanKampenCompactSuppInterop.vanKampenRelations_trivialInter_simp`, `abelianizedVanKampenRelations_trivialInter_simp`, and `vanKampenWideRelations_trivialInter_simp`: trivial-intersection collapses.
- `PaperLib.AlgebraicTopology.VanKampenCompactSuppInterop.mayerVietoris_vanishes_iff_vecMul`: left-kernel characterization of vanishing on Mayer--Vietoris relators.

**Literature-linked results**

- *theorem, close match* — Pushout preservation under abelianization of the fundamental group, trivial-intersection collapse, and matrix kernel characterization of degree-one Mayer-Vietoris relations. (4 declarations; Rotman 1988)

**Sources**: [Hatcher 2002](https://mathlib-bib.local/hatcher02), *Algebraic topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Rotman 1988](https://doi.org/10.1007/978-1-4612-4576-6), *An Introduction to Algebraic Topology*


