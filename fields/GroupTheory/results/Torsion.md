# Torsion

Area `PaperLib.GroupTheory.Torsion` of DeepMind's PaperLib: 21 modules, 1,059 public theorems, 180 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CherlinFelgner` | 65 | Cherlin–Felgner Model Groups and Beaumont's Co-Hopfian Criterion |
| `CoHopfian` | 67 | Co-Hopfian Groups, Product Splitting, Prüfer $p^\infty$-Subgroups, and Direct Indecomposability |
| `DisjointFamily` | 57 | Disjoint Subsets and Disjoint Families in Groups and Abelian Groups |
| `DivisibleHull` | 85 | Essential Divisible Hulls and Prime-to-$p$ Torsion-Freeness |
| `DivisibleStructure` | 46 | Baer Splitting and the Structure Theorem for Divisible Abelian Groups |
| `DivisionSubgroup` | 75 | Division Subgroups, Divisibility, Rational Rank, and Torsion Permanence |
| `GeneralizedTorsion/Basic` | 106 | Generalized Torsion, Positive Generalized Identities, and Infinite-Order Generation |
| `GeneralizedTorsion/Exponent` | 25 | Generalized Exponent of a Group and the Simple Group Conjecture |
| `Homocyclic` | 66 | Homocyclic Bounded-Exponent $p$-Groups and Prüfer's First Theorem |
| `JannsenSaitoDivisible` | 83 | Inverse-Limit Divisibility, Profinite Vanishing, and Torsion Exactness |
| `KulikovRobinson` | 2 | Kulikov–Robinson Direct Summand Theorem for Abelian Groups |
| `OneRelator/TorsionCoherence` | 6 | Coherence of One-Relator Groups with Torsion (Louder–Wilton / Wise) |
| `Orderable/Basic` | 24 | Left-Orderability Criteria, Extensions, Direct Limits, and Rational Indicability |
| `Orderable/HNN` | 7 | Left-Orderability of HNN Extensions: Finitely Generated Reduction and Free Kernels |
| `Orderable/NilpotentHNN` | 18 | Left-Orderability and Local Indicability of Nilpotent HNN Extensions |
| `Orderable/Unipotent` | 35 | Orderability of Upper-Unitriangular Matrix Groups and Direct Limits |
| `PiCoprimeDecomposition` | 18 | Pairwise-Coprime Periodic Families and Indexed Product Subgroup Splitting |
| `PrimaryDecomposition` | 91 | Extended Element Orders, Primary Decomposition, and Coprime Periodic Splitting |
| `PureSubgroup` | 12 | Pure Subgroups and Splitting of Bounded Cyclic Subgroups |
| `RealElement` | 104 | Real Elements, Reversing Subgroups, and Odd-Order Central Quotient Lifting |
| `ReducedUlm` | 67 | Greatest Divisible Subgroups, Reduced Parts, First Ulm Quotients, and Separable $p$-Group Summands |

### Cherlin–Felgner Model Groups and Beaumont's Co-Hopfian Criterion

`PaperLib.GroupTheory.Torsion.CherlinFelgner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/CherlinFelgner.lean) · 65 public theorems · 15 definitions · 1,200 lines

This module (`namespace PaperLib.GroupTheory.Torsion`) develops co-Hopficity characterizations and $p$-socle disjoint-family rank bounds on homocyclic, Prüfer, and rational direct sums, defines the periodic and general Cherlin–Felgner model groups together with component-wise non-co-Hopfian multiplicity profiles, and proves Beaumont's co-Hopfian criterion as well as the existence of countably infinite disjoint families of every nontrivial extended element order. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.Torsion.CherlinFelgnerPrimary`, `PaperLib.GroupTheory.Torsion.CherlinFelgnerPeriodic`, `PaperLib.GroupTheory.Torsion.CherlinFelgnerGroup`: Cherlin–Felgner primary summands $C_p(e, \iota_p)$, periodic model groups $C_{\mathrm{per}}(\mu, \iota)$, and general model groups $C(\mu, \iota, \iota_0)$.
- `PaperLib.GroupTheory.Torsion.cherlinFelgnerPrimaryCongr`, `PaperLib.GroupTheory.Torsion.cherlinFelgnerPeriodicCongr`, `PaperLib.GroupTheory.Torsion.cherlinFelgnerGroupCongr`, `PaperLib.GroupTheory.Torsion.cherlinFelgnerPeriodicEquivGroupEmpty`, `PaperLib.GroupTheory.Torsion.divisibleEquivCherlinFelgner`: coordinatewise reindexing isomorphisms, empty rational-index identification, and canonical specialization for divisible abelian groups.
- `PaperLib.GroupTheory.Torsion.IsCompNonCoHopfianPeriodic`, `PaperLib.GroupTheory.Torsion.IsCompNonCoHopfian`: component-wise non-co-Hopfian multiplicity profiles.
- `PaperLib.GroupTheory.Torsion.cherlinFelgnerPrimaryToPrimaryComponent`, `PaperLib.GroupTheory.Torsion.cherlinFelgnerPrimaryEquivPrimaryComponent`: canonical primary component inclusion and isomorphism $C_p(\mu_p, \iota_p) \simeq^+ C(\mu, \iota, \iota_0)[p^\infty]$.

**Main results**

- `PaperLib.GroupTheory.Torsion.not_isCoHopfian_directSum_of_infinite`, `PaperLib.GroupTheory.Torsion.isCoHopfian_directSum_zmod_prime_pow_iff`, `PaperLib.GroupTheory.Torsion.isCoHopfian_directSum_pruferGroup_iff`, `PaperLib.GroupTheory.Torsion.isCoHopfian_directSum_rat_iff`, `PaperLib.GroupTheory.Torsion.addOrderSet_univ_directSum_pruferGroup`: co-Hopficity characterizations for direct sums and order sets of Prüfer direct sums.
- `PaperLib.GroupTheory.Torsion.IsDisjointFamily.exists_linearIndependent_pSocle`, `PaperLib.GroupTheory.Torsion.IsDisjointFamily.natCard_le_finrank_pSocle`, `PaperLib.GroupTheory.Torsion.finrank_pSocle_directSum_zmod_prime_pow`, `PaperLib.GroupTheory.Torsion.finrank_pSocle_directSum_pruferGroup`, `PaperLib.GroupTheory.Torsion.IsDisjointFamily.natCard_le_directSum_zmod_prime_pow`, `PaperLib.GroupTheory.Torsion.IsDisjointFamily.natCard_le_directSum_pruferGroup`, `PaperLib.GroupTheory.Torsion.exists_disjointFamily_directSum_zmod_prime_pow`, `PaperLib.GroupTheory.Torsion.exists_disjointFamily_directSum_pruferGroup`, `PaperLib.GroupTheory.Torsion.exists_disjointFamily_directSum_rat`: $p$-socle disjoint-family rank bounds and infinite disjoint families of prescribed order.
- `PaperLib.GroupTheory.Torsion.isCoHopfian_cherlinFelgnerPeriodic_iff`, `PaperLib.GroupTheory.Torsion.isCoHopfian_cherlinFelgnerGroup_iff`, `PaperLib.GroupTheory.Torsion.isCompNonCoHopfian_iff_primaryComponent`, `PaperLib.GroupTheory.Torsion.exists_disjointFamily_cherlinFelgnerPeriodic`, `PaperLib.GroupTheory.Torsion.exists_disjointFamily_cherlinFelgnerGroup`: Beaumont's co-Hopfian criterion and countably infinite disjoint families of arbitrary nontrivial extended order.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*


### Co-Hopfian Groups, Product Splitting, Prüfer $p^\infty$-Subgroups, and Direct Indecomposability

`PaperLib.GroupTheory.Torsion.CoHopfian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/CoHopfian.lean) · 67 public theorems · 11 definitions · 967 lines

Flags: 1 formalization caveat

Co-Hopfian groups (`Group.IsCoHopfian`, `AddGroup.IsCoHopfian`) complementing `Group.IsHopfian` and `AddGroup.IsHopfian` (`PaperLib.GroupTheory.Quotient.Hopfian`), quotient/subgroup characterizations, product obstructions and coprime/torsion-free splitting, Prüfer $p^\infty$-group subgroup dichotomy (`H = ⊤ ∨ Finite H`), co-Hopficity, and non-Hopficity, and directly indecomposable groups (`Group.IsDirectlyIndecomposable`, `AddGroup.IsDirectlyIndecomposable`) bridged to `TauCeti.IsIndecomposableModule ℤ` with essential intersection and cyclic $p$-socle criteria applied to `ℚ`, `Rat.PruferGroup p`, and `ZMod (p ^ k)`.

**Main declarations**

- `Group.IsCoHopfian`, `AddGroup.IsCoHopfian`, `Group.isHopfian_iff_quotient`, `Group.isCoHopfian_iff_subgroup`, `Group.instIsCoHopfianOfFinite`: co-Hopfian mixins, quotient and subgroup characterizations, and finite co-Hopfian instance.
- `Group.not_isHopfian_of_mulEquiv_prod`, `Group.not_isCoHopfian_of_mulEquiv_prod`, `Group.isHopfian_prod_iff_of_areCoprimeMulTorsion`, `Group.isCoHopfian_prod_iff_of_areCoprimeMulTorsion`, `AddGroup.isHopfian_directSum_iff_of_isPairwiseCoprimeAddTorsion`, `AddGroup.isCoHopfian_directSum_iff_of_isPairwiseCoprimeAddTorsion`, `AddGroup.isCoHopfian_prod_iff_of_isAddTorsion_of_isAddTorsionFree`: product obstructions, direct-factor descent, and coprime/torsion-by-torsion-free splitting.
- `Rat.pruferEquivPrimaryComponent`, `Rat.pruferGen`, `Rat.PruferGroup.instCountable`, `Rat.PruferGroup.eq_top_or_finite_addSubgroup`, `Rat.PruferGroup.isCoHopfian`, `Rat.PruferGroup.not_isHopfian`: Prüfer $p^\infty$-group structure, subgroup dichotomy, co-Hopficity, and non-Hopficity.
- `Group.IsDirectlyIndecomposable`, `AddGroup.IsDirectlyIndecomposable`, `Group.isDirectlyIndecomposable_iff_forall_mulEquiv_prod`, `AddCommGroup.isDirectlyIndecomposable_iff_isIndecomposableModule_int`, `AddCommGroup.isDirectlyIndecomposable_of_inf_ne_bot`, `AddCommGroup.isDirectlyIndecomposable_of_pSocle_eq_zmultiples`: direct indecomposability, product and `ℤ`-module characterizations, and essential/socle criteria (`ℚ`, `Rat.PruferGroup p`, `ZMod (p ^ k)`).

**Sources**: [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Disjoint Subsets and Disjoint Families in Groups and Abelian Groups

`PaperLib.GroupTheory.Torsion.DisjointFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/DisjointFamily.lean) · 57 public theorems · 3 definitions · 987 lines

This module develops the theory of disjoint subsets and disjoint families of elements in groups and additive commutative groups, their functorial permanence properties, torsion translations and kernel perturbations, finiteness of nontrivial cyclic intersections against finitely generated subgroups, and rational linear independence and cardinality bounds over `ℚ`.

**Main declarations**

- `Group.IsDisjointSubset`, `AddGroup.IsDisjointSubset`: subsets avoiding the identity in which each cyclic subgroup meets the subgroup generated by the remaining elements trivially.
- `Group.IsDisjointFamily`, `AddGroup.IsDisjointFamily`: indexed families of non-identity elements whose cyclic subgroups are supremum-independent (`iSupIndep`), linked to disjoint subsets via `Group.isDisjointSubset_iff_isDisjointFamily` and `AddGroup.isDisjointSubset_iff_isDisjointFamily`.
- `AddGroup.isDisjointSubset_pair_int_prod`, `AddGroup.not_isDisjointSubset_one_two_int`, `Group.exists_nontrivial_isDisjointSubset`, `Group.exists_nontrivial_not_isDisjointSubset`, `Group.exists_nontrivial_isDisjointFamily`, `Group.exists_nontrivial_not_isDisjointFamily`: concrete examples and `[Nontrivial]` non-vacuity and non-tautology witnesses.
- `AddGroup.IsDisjointFamily.directSumZmultiplesEquiv`: canonical direct-sum isomorphism `(⨁ i : ι, AddSubgroup.zmultiples (h i)) ≃+ AddSubgroup.closure (Set.range h)` in abelian groups.
- `Group.IsDisjointFamily.map_of_injective`, `Group.isDisjointFamily_equiv_iff`, `Group.IsDisjointFamily.comp_injective`, `Subgroup.isDisjointFamily_coe_iff`, `Group.IsDisjointFamily.of_map_not_isOfFinOrder`, `AddGroup.isDisjointFamily_directSum_of`, `AddGroup.isDisjointFamily_finsupp_single`: pushforward, isomorphism/inclusion/reindexing invariance, infinite-order pullback, and single-coordinate direct-sum families.
- `AddGroup.not_isOfFinAddOrder_add_of_isOfFinAddOrder`, `AddGroup.IsDisjointFamily.add_left_of_isOfFinAddOrder`, `AddGroup.addOrderOf_add_eq_of_mem_ker`, `AddGroup.IsDisjointFamily.add_left_of_mem_ker`: torsion translation of infinite-order disjoint families and kernel perturbation under homomorphisms preserving element order.
- `AddGroup.IsDisjointFamily.finite_zmultiples_inf_ne_bot`, `AddGroup.IsDisjointFamily.exists_zmultiples_inf_eq_bot`: finite support of nontrivial cyclic intersections with finitely generated subgroups, and trivial intersection for infinite index sets.
- `AddGroup.IsDisjointFamily.linearIndependent_rat`, `AddGroup.IsDisjointFamily.natCard_le_directSum_rat`, `AddGroup.IsDisjointFamily.fintype_card_le_directSum_rat`, `AddGroup.IsDisjointFamily.natCard_le_torsion_prod_fin_rat`, `AddGroup.IsDisjointFamily.fintype_card_le_torsion_prod_fin_rat`, `AddGroup.IsDisjointFamily.natCard_le_torsion_prod_directSum_rat`, `AddGroup.IsDisjointFamily.fintype_card_le_torsion_prod_directSum_rat`: `ℚ`-linear independence of disjoint families in `ℚ`-vector spaces and cardinality bounds in `⨁ _ : ι₀, ℚ`, `T × (Fin n → ℚ)`, and `T × (⨁ _ : ι₀, ℚ)` for periodic abelian groups `T`.

**Sources**: [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Kaplansky 1954](https://openalex.org/W1551313231), *Infinite Abelian groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Essential Divisible Hulls and Prime-to-$p$ Torsion-Freeness

`PaperLib.GroupTheory.Torsion.DivisibleHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/DivisibleHull.lean) · 85 public theorems · 7 definitions · 1,080 lines

This module develops prime-to-$p$ torsion-freeness (`Group.IsPrimeToPTorsionFree`, `AddGroup.IsPrimeToPTorsionFree`), essential group homomorphisms (`MonoidHom.IsEssential`, `AddMonoidHom.IsEssential`), multiplicative divisibility (`CommGroup.IsDivisible`), and universe-preserving essential divisible hulls (`AddCommGroup.EssentialDivisibleHull`, `CommGroup.EssentialDivisibleHull`) built from `TauCeti.exists_isInjectiveEnvelope ℤ`.

**Main declarations**

- `Group.IsPrimeToPTorsionFree`, `AddGroup.IsPrimeToPTorsionFree`: prime-to-$p$ torsion-freeness, prime-order avoidance, `primeToPTorsion` triviality, and `Pi` permanence.
- `MonoidHom.IsEssential`, `AddMonoidHom.IsEssential`: essential extensions, `TauCeti.IsEssential` bridge, prime-order range absorption, and transfer of prime orders and torsion-freeness.
- `AddCommGroup.isDivisible_iff_moduleInjective`: equivalence of `IsDivisible` and `Module.Injective ℤ`.
- `AddCommGroup.EssentialDivisibleHull`, `AddCommGroup.toEssentialDivisibleHull`, `AddCommGroup.exists_addEquiv_essentialDivisibleHull`, `CommGroup.IsDivisible`, `CommGroup.EssentialDivisibleHull`, `CommGroup.toEssentialDivisibleHull`, `CommGroup.exists_mulEquiv_essentialDivisibleHull`: additive and multiplicative essential divisible hulls, uniqueness, and torsion invariants.
- `Group.exists_orderOf_fun_iff`, `AddCommGroup.exists_addOrderOf_fun_essentialDivisibleHull_iff`, `CommGroup.isPrimeToPTorsionFree_fun_essentialDivisibleHull_iff`: Cartesian-power invariants and `[Nontrivial]` witnesses on `ZMod 30` and `ZMod 2`.

**Sources**: [Baer 1940](https://doi.org/10.1090/s0002-9904-1940-07306-9), *Abelian groups that are direct summands of every containing abelian group*; [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Baer Splitting and the Structure Theorem for Divisible Abelian Groups

`PaperLib.GroupTheory.Torsion.DivisibleStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/DivisibleStructure.lean) · 46 public theorems · 18 definitions · 933 lines

This module establishes Baer's criterion for divisible additive commutative groups over $\mathbb{Z}$, constructs direct-summand retractions and product-quotient isomorphisms for divisible additive subgroups, proves divisibility permanence for direct sums, $p$-divisible $p$-groups, torsion subgroups, and primary components, and derives the complete structure theorem decomposing every divisible additive commutative group into Prüfer $p$-groups $\mathbb{Z}(p^\infty)$ and copies of $\mathbb{Q}$.

**Main declarations**

- `Module.Baer.of_divisibleBy_nat`, `PaperLib.AddCommGroup.IsDivisible.baer_int`: Baer's criterion over $\mathbb{Z}$ from $\mathbb{N}$-divisibility.
- `AddSubgroup.divisibleRetraction`, `AddSubgroup.isCompl_ker_divisibleRetraction`, `AddSubgroup.divisibleProdQuotientEquiv`: additive retraction onto a divisible subgroup $H \le A$, direct-summand complement $\ker r$, and explicit isomorphism $A \simeq^+ H \times (A / H)$.
- `DFinsupp.instDivisibleBy`, `DirectSum.instDivisibleBy`, `DirectSum.instIsDivisible`: divisibility of finitely supported direct sums.
- `PaperLib.AddCommGroup.isDivisible_of_isAddPGroup`, `AddCommGroup.instIsDivisibleTorsion`, `AddCommGroup.instIsDivisiblePrimaryComponent`, `AddCommGroup.instIsDivisibleQuotient`: divisibility of $p$-divisible $p$-groups, torsion subgroups, primary components, and quotients.
- `AddCommGroup.divisibleByNatOfIsDivisible`, `AddCommGroup.ratModuleOfDivisibleTorsionFree`, `AddCommGroup.ratModuleOfIsDivisibleTorsionFree`, `AddCommGroup.DivisibleTorsionFreeRatIndex`, `AddCommGroup.ratDirectSumEquivOfBasis`, `AddCommGroup.divisibleTorsionFreeEquivRatDirectSum`: canonical $\mathbb{Q}$-vector space structure and $\mathbb{Q}$-basis direct-sum isomorphism on torsion-free divisible abelian groups.
- `AddCommGroup.IsPDivisibleTower`, `Rat.pruferStdTower`, `Rat.pruferTowerHom`, `AddCommGroup.exists_isPDivisibleTower`, `AddCommGroup.pruferDirectSumEquivOfBasis`, `AddCommGroup.divisiblePGroupEquiv`: compatible $p$-divisible towers, Prüfer tower homomorphisms, and Prüfer direct-sum isomorphisms for $p$-divisible $p$-groups.
- `AddCommGroup.divisibleStructureEquiv`, `PaperLib.AddCommGroup.IsDivisible.structureEquiv`: global classification isomorphism $D \simeq^+ (\bigoplus_{p \in \mathbb{P}} \bigoplus_{\kappa_p} \mathbb{Z}(p^\infty)) \times (\bigoplus_{\kappa_0} \mathbb{Q})$.

**Sources**: [Baer 1940](https://doi.org/10.1090/s0002-9904-1940-07306-9), *Abelian groups that are direct summands of every containing abelian group*; [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Kaplansky 1954](https://openalex.org/W1551313231), *Infinite Abelian groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Division Subgroups, Divisibility, Rational Rank, and Torsion Permanence

`PaperLib.GroupTheory.Torsion.DivisionSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/DivisionSubgroup.lean) · 75 public theorems · 10 definitions · 964 lines

This module develops the division closure (saturation) $\overline{\Gamma}^{\mathrm{div}}$ of an additive subgroup $\Gamma \le M$ inside an additive commutative group $M$, the divisibility mixin `PaperLib.AddCommGroup.IsDivisible`, the finite rational rank mixin `PaperLib.AddCommGroup.HasFiniteRatRank` and rational rank characterizations for `AddCommGroup.ratRank` and `AddCommGroup.cardinalRatRank` via $\mathbb{Q} \otimes_{\mathbb{Z}} \Gamma$, and multiplicative and additive torsion permanence, singleton-centralizer morphisms, and dependent-product equivalences.

**Main declarations**

- `(divisionSubgroup AddSubgroup)`, `AddSubgroup.divisionSubgroup_eq_comap_torsion`, `AddSubgroup.instIsAddTorsionFreeQuotientDivisionSubgroup`: division closure, quotient torsion preimage characterization, and torsion-freeness of $M / \overline{\Gamma}^{\mathrm{div}}$.
- `PaperLib.AddCommGroup.IsDivisible`: `Prop`-valued mixin class for divisible additive commutative groups.
- `PaperLib.AddCommGroup.HasFiniteRatRank`, `AddCommGroup.ratRank_eq_zero_iff`: finite rational rank mixin and periodicity characterization of rational rank zero.
- `(divisionSubgroupRatEquiv AddSubgroup)`, `AddSubgroup.cardinalRatRank_divisionSubgroup_eq`, `AddSubgroup.ratRank_divisionSubgroup_eq`, `AddSubgroup.hasFiniteRatRank_iff_le_divisionSubgroup_fg`: rationalization equivalence, rational rank invariance, and finite-generation division-closure characterization.
- `IsMulTorsion.prod`, `isMulTorsion_prod_iff`, `IsMulTorsion.pi`, `not_isMulTorsion_of_surjective_prod`, `Subgroup.isMulTorsion_iff_of_finiteIndex`, `Subgroup.exists_not_isOfFinOrder_iff_of_finiteIndex`: torsion and infinite-order permanence.
- `MulEquiv.centralizerSingleton`, `Subgroup.centralizerSubgroupHom`, `MulEquiv.piFinZero`, `MulEquiv.piFinSucc`, `MulEquiv.piFinTwo`, `MulEquiv.piCongrLeft'`: centralizer and dependent product morphisms and equivalences.

**Sources**: [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Arnold 1982](https://doi.org/10.1007/bfb0094245), *Finite Rank Torsion Free Abelian Groups and Rings*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Generalized Torsion, Positive Generalized Identities, and Infinite-Order Generation

`PaperLib.GroupTheory.Torsion.GeneralizedTorsion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/GeneralizedTorsion/Basic.lean) · 106 public theorems · 13 definitions · 1,193 lines

Flags: 2 formalization caveats · states conjecture(s)

This module develops right-conjugate group words `PaperLib.Group.evalConjWord`, generalized torsion elements (`PaperLib.Group.IsGeneralizedTorsion`), the generalized torsion subset (`PaperLib.Group.generalizedTorsion`), generalized torsion groups (`PaperLib.Group.IsGeneralizedTorsionGroup`), generalized element order (`PaperLib.Group.generalizedOrder`), positive generalized identities on groups and subsets (`PaperLib.Group.HasPosGenIdentityOfDeg`, `PaperLib.Group.HasPosGenIdentity`, `PaperLib.Group.minPosGenIdentityDeg`, `PaperLib.Group.HasSubsetPosGenIdentityOfDeg`, `PaperLib.Group.HasSubsetPosGenIdentity`), the canonical open squarefree positive generalized identity conjecture (`PaperLib.Group.SquarefreePosGenIdentityConjecture`), Sherman's 1974 infinite-order generation theorem (`PaperLib.Group.closure_not_isOfFinOrder_eq_top_of_forall_torsion_conj_prod_ne_one`), and concrete benchmark witnesses on `Multiplicative ℤ` and `Equiv.Perm (Fin 3)`.

**Main declarations**

- `PaperLib.Group.evalConjWord`, `PaperLib.Group.compConjWord`, `PaperLib.Group.powConjWord`: right-conjugate word evaluation $w_c(x) = \prod_{i=0}^{k-1} c_i^{-1} x c_i$, composition of conjugate words, and power-word composition preserving subgroup membership.
- `PaperLib.Group.IsGeneralizedTorsion`, `PaperLib.Group.generalizedTorsion`, `PaperLib.Group.IsGeneralizedTorsionGroup`: generalized torsion elements, subsets, and groups, with root closure, characteristicity (`PaperLib.Subgroup.characteristic_of_coe_eq_generalizedTorsion`), coincidence with `IsOfFinOrder` in abelian groups (`PaperLib.CommGroup.isGeneralizedTorsion_iff_isOfFinOrder`), and triviality in bi-ordered groups (`PaperLib.Group.not_isGeneralizedTorsion_of_ne_one`, `PaperLib.Group.generalizedTorsion_eq_singleton_one`).
- `PaperLib.Group.generalizedOrder`: minimal positive degree of a trivializing right-conjugate word (with `0` outside generalized torsion), including `PaperLib.Group.generalizedOrder_one`, `PaperLib.Group.two_le_generalizedOrder_of_ne_one`, and `PaperLib.Group.generalizedOrder_eq_two_iff`.
- `PaperLib.Group.HasPosGenIdentityOfDeg`, `PaperLib.Group.HasPosGenIdentity`, `PaperLib.Group.minPosGenIdentityDeg`, `PaperLib.Group.HasSubsetPosGenIdentityOfDeg`, `PaperLib.Group.HasSubsetPosGenIdentity`: uniform positive generalized identities on groups and subsets, closure under positive multiples and surjective homomorphisms, center-exponent divisibility (`PaperLib.Group.exponent_center_dvd_of_hasPosGenIdentityOfDeg`), bounded-exponent sufficiency, and exact degree-1 and degree-2 characterizations (`PaperLib.Group.hasPosGenIdentityOfDeg_one_iff_subsingleton`, `PaperLib.Group.hasPosGenIdentityOfDeg_two_iff`).
- `PaperLib.Group.SquarefreePosGenIdentityConjecture`, `PaperLib.Group.finite_of_hasPosGenIdentityOfDeg_one`, `PaperLib.Group.SquarefreePosGenIdentityConjecture.finite_of_fg_of_isSolvable`: canonical open conjecture on finiteness of finitely generated solvable groups satisfying a squarefree-degree positive generalized identity, unconditional $n = 1$ theorem, and universe-polymorphic elimination.
- `PaperLib.Group.mul_pow_eq_pow_mul_evalConjWord`, `PaperLib.Group.closure_not_isOfFinOrder_eq_top_of_forall_torsion_conj_prod_ne_one`, `PaperLib.Group.closure_not_isOfFinOrder_eq_top_of_not_isGeneralizedTorsion`: Sherman's theorem generating a group by its elements of infinite order.
- Concrete witnesses on `Multiplicative ℤ` and `Equiv.Perm (Fin 3)`.

**Literature-linked results**

- *conjecture, exact match* — Open Squarefree Positive Generalized Identity Conjecture: every finitely generated solvable group satisfying a positive generalized identity of squarefree degree n is finite (Endimioni 2007; Abdollahi–Daoud–Farrokhi–Guerboussa 2017; Bastos–Mendonça 2025). (1 declaration; Endimioni 2007; Abdollahi, Daoud, Farrokhi D. G. & Guerboussa 2017; Bastos & Mendonça 2025)
- *theorem, exact match* — Sherman's theorem (1974): if a group contains an element of infinite order (or non-generalized-torsion element), its elements of infinite order generate the whole group. (3 declarations; Sherman 1974)
- *theorem, close match* — Positive generalized identities of degree k, minimal degree minPosGenIdentityDeg, proved unfolding/characterization lemmas and universe-polymorphic elimination of SquarefreePosGenIdentityConjecture, and small-group witnesses (also studied in Endimioni 2007, Abdollahi et al. 2017, and Bastos–Mendonça 2025). (40 declarations; Clay & Rolfsen 2016; Robinson 1996)
- *theorem, exact match* — Right-conjugate group words, generalized torsion elements and groups, generalized element order, invariance properties, and explicit ℤ and S₃ witnesses. (63 declarations; Clay & Rolfsen 2016; Fuchs 2011)

**Sources**: [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Fuchs 2011](https://openalex.org/W1573036064), *Partially Ordered Algebraic Systems*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Endimioni 2007](https://doi.org/10.1142/9789812708670_0010), *On Certain Classes of Generalized Periodic Groups*; [Abdollahi, Daoud, Farrokhi D. G. & Guerboussa 2017](https://doi.org/10.1142/s0218196717500400), *Groups of prime generalized exponent*; [Bastos & Mendonça 2025](https://doi.org/10.1090/proc/17454), *Generalized torsion elements in infinite groups*; [Sherman 1974](https://doi.org/10.1080/0025570x.1974.11976422), *When do the Periodic Elements of a Group Form a Subgroup?*


### Generalized Exponent of a Group and the Simple Group Conjecture

`PaperLib.GroupTheory.Torsion.GeneralizedTorsion.Exponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/GeneralizedTorsion/Exponent.lean) · 25 public theorems · 5 definitions · 361 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops the generalized exponent $\exp_{\bullet}(G)$ of a group $G$ and states the canonical open conjecture bounding the generalized exponent of finite nonabelian simple groups by $3$.

**Main declarations**

- `PaperLib.Group.HasGenExponent`, `PaperLib.Group.hasGenExponent_def`, `PaperLib.Group.hasGenExponent_iff`: predicate asserting that $k \ge 1$ is the generalized exponent of $G$, together with projections `PaperLib.Group.HasGenExponent.pos`, `PaperLib.Group.HasGenExponent.generalizedTorsion_eq_univ`, `PaperLib.Group.HasGenExponent.isGeneralizedTorsionGroup`, `PaperLib.Group.HasGenExponent.generalizedOrder_le`, and uniqueness `PaperLib.Group.HasGenExponent.unique`.
- `PaperLib.Group.genExponent`, `PaperLib.Group.genExponent_def`: the generalized exponent $\exp_{\bullet}(G) \in \mathbb{N}$, characterized via `PaperLib.Group.hasGenExponent_iff_genExponent_eq`, realized on all finite groups (`PaperLib.Group.hasGenExponent_genExponent_of_finite`, `PaperLib.Group.genExponent_pos_of_finite`, `PaperLib.Group.generalizedOrder_le_genExponent_of_finite`, `PaperLib.Group.genExponent_le_iff_of_finite`), characterized at $1$ by triviality (`PaperLib.Group.hasGenExponent_one_iff`, `PaperLib.Group.genExponent_eq_one_iff`), and shown invariant under group isomorphisms (`PaperLib.Group.hasGenExponent_iff_of_mulEquiv`, `PaperLib.Group.genExponent_eq_of_mulEquiv`).
- `PaperLib.Group.SimpleGroupGenExponentConjectureFor`, `PaperLib.Group.SimpleGroupGenExponentConjecture`: the canonical open conjecture of Bastos, Schneider, and Silveira (*Arch. Math.* 122, 121–131, 2024) that every finite nonabelian simple group has generalized exponent at most $3$, together with reformulations via `PaperLib.Group.genExponent`, `IsSimpleGroup`, isomorphism invariance, and universe transfer (`PaperLib.Group.simpleGroupGenExponentConjecture_iff_univ`).

**Literature-linked results**

- *conjecture, exact match* — Open Generalized Exponent Conjecture for Finite Nonabelian Simple Groups (Bastos, Schneider, and Silveira, Arch. Math. 122, 121–131, 2024; online 2023): every finite nonabelian simple group has generalized exponent at most 3 (related to conjugacy-class covering bounds of Brenner, Cranwell, and Riddell 1975). (2 declarations; Bastos, Schneider & Silveira 2023; Brenner, Cranwell & Riddell 1975)
- *theorem, exact match* — Proved unfolding, simple-group equivalence, isomorphism invariance, and universe-polymorphic transfer lemmas for the Bastos–Schneider–Silveira (2023/2024) generalized exponent conjecture for finite nonabelian simple groups. (7 declarations; Bastos, Schneider & Silveira 2023; Brenner, Cranwell & Riddell 1975)
- *theorem, exact match* — Generalized exponent HasGenExponent and genExponent of a group, uniqueness, finiteness bounds, and isomorphism invariance. (18 declarations; Bastos, Schneider & Silveira 2023; Abdollahi, Daoud, Farrokhi D. G. & Guerboussa 2017; Ito, Motegi & Teragaito 2019; Naylor & Rolfsen 2016)

**Sources**: [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Bastos, Schneider & Silveira 2023](https://doi.org/10.1007/s00013-023-01931-5), *Generalized torsion elements in groups*; [Brenner, Cranwell & Riddell 1975](https://doi.org/10.2140/pjm.1975.58.55), *Covering theorems for finite nonabelian simple groups. V*; [Abdollahi, Daoud, Farrokhi D. G. & Guerboussa 2017](https://doi.org/10.1142/s0218196717500400), *Groups of prime generalized exponent*; [Ito, Motegi & Teragaito 2019](https://doi.org/10.1090/proc/14581), *Generalized torsion and decomposition of 3–manifolds*; [Naylor & Rolfsen 2016](https://doi.org/10.4153/cmb-2015-004-4), *Generalized Torsion in Knot Groups*


### Homocyclic Bounded-Exponent $p$-Groups and Prüfer's First Theorem

`PaperLib.GroupTheory.Torsion.Homocyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/Homocyclic.lean) · 66 public theorems · 10 definitions · 871 lines

This module develops constant socle height $(p, m)$ and modular evaluation homomorphisms for bounded-exponent additive commutative groups, element orders and order sets in homocyclic $p$-groups $\bigoplus_{i \in \iota} (\mathbb{Z}/p^m\mathbb{Z})$, the homocyclic structure theorem and full characterization for groups of constant socle height $(p, m)$, Baer's criterion for arbitrary direct sums $\bigoplus_{i \in \iota} (\mathbb{Z}/N\mathbb{Z})$ over $\mathbb{Z}/N\mathbb{Z}$, and Prüfer's first theorem decomposing every bounded-exponent abelian $p$-group into a direct sum of cyclic $p$-groups.

**Main declarations**

- `AddCommGroup.HasConstantSocleHeight`: predicate expressing that $p^m \cdot x = 0$ on $A$ and every $p$-socle element lifts along multiplication by $p^{m - 1}$.
- `AddCommGroup.zmodEvalHom`, `AddCommGroup.modularEvalHom`, `AddCommGroup.modularEvalLinearMap`: single-generator and indexed modular evaluation homomorphisms and their $(\mathbb{Z}/N\mathbb{Z})$-linear map bridges out of $\mathbb{Z}/N\mathbb{Z}$ and $\bigoplus_{i \in \iota} (\mathbb{Z}/N\mathbb{Z})$.
- `DirectSum.nsmul_zmod_eq_zero`, `DirectSum.isAddPGroup_zmod_pow`, `DirectSum.addOrderOf_of_zmod_prime_pow_sub`, `DirectSum.addOrderSet_univ_zmod_prime_pow`, `AddCommGroup.hasConstantSocleHeight_directSum_zmod_prime_pow`: torsion, element orders, extended order sets, and constant socle height of homocyclic $p$-groups.
- `AddCommGroup.modularEvalHom_injective_of_linearIndependent`, `AddCommGroup.modularEvalHom_bijective_of_basis`, `AddCommGroup.homocyclicAddEquivOfSocleBasis`, `AddCommGroup.HasConstantSocleHeight.homocyclicAddEquiv`, `AddCommGroup.hasConstantSocleHeight_iff_exists_addEquiv_directSum`: constant-socle-height homocyclic structure theorem and isomorphism characterization.
- `Module.Baer.directSum_zmod`, `AddCommGroup.exists_addEquiv_directSum_zmod_prime_pow_of_pow_nsmul_eq_zero`: Baer's criterion for free $(\mathbb{Z}/N\mathbb{Z})$-modules and Prüfer's first theorem.

**Sources**: [Prüfer 1923](https://doi.org/10.1007/bf01504333), *Untersuchungen über die Zerlegbarkeit der abzählbaren primären Abelschen Gruppen*; [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Inverse-Limit Divisibility, Profinite Vanishing, and Torsion Exactness

`PaperLib.GroupTheory.Torsion.JannsenSaitoDivisible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/JannsenSaitoDivisible.lean) · 83 public theorems · 13 definitions · 1,257 lines

This module develops $S$-divisibility for additive commutative groups and its vanishing into finite and profinite groups, Baer splitting and uniqueness of greatest divisible subgroups under bounded-exponent quotients, Jannsen--Saito's inverse-limit divisibility criterion along $(A / sA)_{s \in S}$, Pontryagin dual exactness and prime-to-$p$ torsion permanence, projection-formula transfer of finite perfect pairings, and four-lemma cokernel injectivity.

**Main declarations**

- `AddCommGroup.IsSetDivisible`, `MonoidHom.eq_one_of_isDivisible_of_profinite`, `AddMonoidHom.eq_zero_of_isDivisible_of_profinite`: $S$-divisibility and profinite vanishing.
- `AddSubgroup.le_of_isDivisible_of_nsmul_quotient_eq_zero`, `AddSubgroup.isDivisible_and_maximal_map_of_nsmul_coker`, `AddMonoidHom.cokerMapLeft`, `AddMonoidHom.cokerMapRight`, `AddMonoidHom.exact_cokerMap`, `AddSubgroup.isDivisible_and_isAddTorsion_iSup_map`: Baer splitting, greatest divisible subgroup uniqueness, composition-cokernel exactness, and family-union divisibility.
- `AddCommGroup.nsmulRange`, `AddCommGroup.ModNsmulInvLimit`, `AddCommGroup.toModNsmulInvLimit`, `AddCommGroup.exists_mem_ker_toModNsmulInvLimit_nsmul_eq`, `AddCommGroup.isSetDivisible_ker_toModNsmulInvLimit`, `AddCommGroup.isDivisible_and_maximal_ker_toModNsmulInvLimit_pos`: Jannsen--Saito's inverse-limit divisibility theorem and commutative-diagram chases.
- `AddCircle.instIsDivisible`, `CommGroup.primeToPTorsion`, `AddCommGroup.primeToPTorsion`, `CommGroup.torsionEquivPrimaryProdPrimeToP`, `AddCommGroup.torsionEquivPrimaryProdPrimeToP`, `Function.bijective_of_surjective_of_exists_injective`, `AddCommGroup.homZModEquivCharacterModule`, `AddCommGroup.bijective_pairing_of_projection_formula_zmod`, `AddMonoidHom.existsUnique_cokerLift_and_injective`: `AddCircle` divisibility, character-module contravariant exactness, prime-to-$p$ torsion exactness and primary splitting, finite pigeonhole bijectivity, projection-formula pairing perfection, and four-lemma cokernel injectivity.

**Sources**: [Jannsen 1988](https://doi.org/10.1007/bf01456052), *Continuous étale cohomology*; [Saito & Jannsen 2003](https://doi.org/10.4171/dms/3/13), *Kato homology of arithmetic schemes and higher class field theory over local fields*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*


### Kulikov–Robinson Direct Summand Theorem for Abelian Groups

`PaperLib.GroupTheory.Torsion.KulikovRobinson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/KulikovRobinson.lean) · 2 public theorems · 0 definitions · 395 lines

Under standard Lean axioms, this module proves the Kulikov–Robinson direct summand theorem: every additive or multiplicative commutative group that is not torsion-free admits a nontrivial finite cyclic (`ZMod (p ^ m)` with `m ≥ 1`) or Prüfer quasicyclic (`Rat.PruferGroup p`) direct factor for some prime `p`, together with a concrete non-vacuity check on `ZMod 4 × ℤ`.

**Main definitions**

- None (this module establishes direct-summand theorems on existing group and Prüfer-group carriers).

**Main results**

- `PaperLib.AddCommGroup.exists_addEquiv_zmod_or_pruferGroup_prod_of_not_isAddTorsionFree`: additive Kulikov–Robinson direct summand theorem.
- `PaperLib.CommGroup.exists_mulEquiv_zmod_or_pruferGroup_prod_of_not_isMulTorsionFree`: multiplicative Kulikov–Robinson direct summand theorem.

**Literature-linked results**

- *theorem, exact match* — Kulikov–Robinson direct summand theorem: every abelian group that is not torsion-free has a nontrivial cyclic prime-power (ZMod (p^m), m ≥ 1) or Prüfer quasicyclic (C_{p^∞}) direct summand. (2 declarations; Fuchs 2015; Robinson 1996)

**Sources**: [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Coherence of One-Relator Groups with Torsion (Louder–Wilton / Wise)

`PaperLib.GroupTheory.Torsion.OneRelator.TorsionCoherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/OneRelator/TorsionCoherence.lean) · 6 public theorems · 0 definitions · 202 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module states the Louder–Wilton (2020) and Wise (2020) theorem asserting that every one-relator group containing a nonidentity element of finite order is coherent (`PaperLib.Group.isCoherent_of_isOneRelatorGroup_of_isOfFinOrder`), derives unconditional coherence for arbitrary proper-power one-relator presentations `PresentedGroup {p ^ m}` (`m ≥ 2`), and provides base cases (cyclic and trivial-relator one-relator groups) together with the $F_2 \times F_2$ sharpness witness under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `Group.isCoherent_of_isOneRelatorGroup_of_isOfFinOrder` — Louder–Wilton / Wise Torsion Coherence Theorem [Louder & Wilton 2020; Wise 2020]

**Main results**

- `PaperLib.Group.isCoherent_of_isOneRelatorGroup_of_isOfFinOrder`: Louder–Wilton (2020) / Wise (2020) theorem that every one-relator group with a nonidentity element of finite order is coherent (`megatheorem`).
- `PaperLib.Group.isCoherent_of_isOneRelatorGroup_of_exists_torsion` and `PaperLib.PresentedGroup.isCoherent_of_singleton_pow`: existential torsion and proper-power corollaries (`@[megatheorem_corollary]`).
- `PaperLib.PresentedGroup.isCyclic_of_unit`, `PaperLib.PresentedGroup.isCoherent_singleton_unit_pow`, and `PaperLib.PresentedGroup.isCoherent_singleton_one`: cyclic and free base cases proved under standard Lean axioms.
- `PaperLib.Group.exists_isFinitelyPresented_not_isCoherent`: universe-polymorphic sharpness witness via `ULift (FreeGroup Bool × FreeGroup Bool)` proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem: every one-relator group containing a nonidentity element of finite order is coherent (proved independently by Louder-Wilton and Wise). (1 declaration; Louder & Wilton 2020; Wise 2020)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Louder & Wilton 2020](https://doi.org/10.4310/mrl.2020.v27.n5.a9), *One-relator groups with torsion are coherent*; [Wise 2020](https://doi.org/10.1017/s1474748020000237), *Coherence, Local Indicability and Nonpositive Immersions*; [Grunewald 1978](https://doi.org/10.1112/jlms/s2-17.3.427), *On Some Groups which cannot be Finitely Presented*


### Left-Orderability Criteria, Extensions, Direct Limits, and Rational Indicability

`PaperLib.GroupTheory.Torsion.Orderable.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/Orderable/Basic.lean) · 24 public theorems · 4 definitions · 878 lines

This file develops the finite-tuple subsemigroup criterion for left-orderability, closure of left-orderability under normal extensions, homomorphisms, and semidirect products, Fuchs's conjugation-invariant subsemigroup criterion for bi-orderability, directed-limit and directed-union permanence for left-orderability and bi-orderability without assuming injective transition maps, rational indicability for finitely generated groups admitting a nontrivial homomorphism to `Multiplicative ℚ` (or `Additive G →+ ℚ`), and non-vacuity and separation witnesses including the Klein bottle group, dyadic direct limits, and `ℤˣ`.

**Main declarations**

- `PaperLib.Group.isLeftOrderable_iff_forall_fin_subsemigroup`: finite-tuple sign-choice subsemigroup criterion for left-orderability.
- `PaperLib.Group.IsLeftOrderable.of_normal_quotient`, `PaperLib.Group.IsLeftOrderable.of_monoidHom`, `PaperLib.SemidirectProduct.isLeftOrderable`: closure under normal extensions, homomorphisms with left-orderable kernel and codomain, and semidirect products.
- `PaperLib.Group.isBiOrderable_iff_finset_normal_subsemigroup`: Fuchs's conjugation-invariant finite-subset subsemigroup criterion for bi-orderability.
- `PaperLib.DirectLimit.isLeftOrderable`, `PaperLib.DirectLimit.isBiOrderable`, `PaperLib.Subgroup.isLeftOrderable_iSup_of_directed`, `PaperLib.Subgroup.isBiOrderable_iSup_of_directed`: directed colimit and directed union permanence without assuming injective transition maps.
- `PaperLib.Group.isIndicable_of_fg_of_nontrivial_hom_additive_rat`, `PaperLib.Group.isIndicable_of_fg_of_nontrivial_addMonoidHom_rat`: indicability of finitely generated groups admitting a nontrivial homomorphism to `Multiplicative ℚ` (or `Additive G →+ ℚ`).
- `PaperLib.SemidirectProduct.invMulAut`, `PaperLib.SemidirectProduct.kleinBottleHom`, `PaperLib.SemidirectProduct.isLeftOrderable_kleinBottle`, `PaperLib.SemidirectProduct.not_isBiOrderable_kleinBottle`, `PaperLib.SemidirectProduct.isLeftOrderable_multiplicative_int_trivial`, `PaperLib.DirectLimit.dyadicTransition`, `PaperLib.DirectLimit.isBiOrderable_dyadic`, `PaperLib.DirectLimit.isLeftOrderable_dyadic`, `PaperLib.Group.not_forall_fin_subsemigroup_units_int`: positive non-vacuity and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Conrad's finite-tuple subsemigroup criterion for left-orderability, Fuchs's normal-subsemigroup criterion for bi-orderability, closure under extensions and arbitrary direct limits, rational indicability, and separation on the Klein-bottle group. (10 declarations; Conrad 1959; Burns & Hale 1972; Clay & Rolfsen 2016)

**Sources**: [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Conrad 1959](https://doi.org/10.1307/mmj/1028998233), *Right-ordered groups*; [Burns & Hale 1972](https://doi.org/10.4153/cmb-1972-080-3), *A Note on Group Rings of Certain Torsion-Free Groups*


### Left-Orderability of HNN Extensions: Finitely Generated Reduction and Free Kernels

`PaperLib.GroupTheory.Torsion.Orderable.HNN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/Orderable/HNN.lean) · 7 public theorems · 11 definitions · 600 lines

This module develops foundational left-orderability criteria for Higman–Neumann–Neumann extensions `HNNExtension G A B φ` (`φ : A ≃* B` with `A, B ≤ G`):

1. **Restricted Subgroup Isomorphism (`PaperLib.HNNExtension.restrictSubgroupEquiv`)**: restricting `φ` to a subgroup `A₀ ≤ A` inside any ambient subgroup `G₀ ≤ G` containing both `A₀` and `φ(A₀)` yields an explicit isomorphism between `(A₀.map A.subtype).subgroupOf G₀` and `(A₀.map (B.subtype.comp (φ : A →* B))).subgroupOf G₀`.
2. **Finitely Generated Reduction (`PaperLib.HNNExtension.isLeftOrderable_of_forall_fg`)**: `HNNExtension G A B φ` is left-orderable whenever every local HNN extension over finitely generated `A₀ ≤ A` and `G₀ ≤ G` containing `A₀` and `φ(A₀)` is left-orderable. The proof expresses `HNNExtension G A B φ` as the direct limit of these local HNN extensions and transfers left-orderability via the finite-subset subsemigroup criterion without requiring injectivity of the transition maps.
3. **Free Kernels and Left-Orderable Quotients**: any homomorphism `ψ : HNNExtension G A B φ →* Q` that is injective on `HNNExtension.of` has a free kernel `ψ.ker` (by Bass–Serre theory on `HNNExtension.bassSerreGTree`), and therefore `HNNExtension G A B φ` is left-orderable whenever `Q` is left-orderable.

**Main declarations**

- `PaperLib.HNNExtension.restrictSubgroupEquiv`, `PaperLib.HNNExtension.coe_restrictSubgroupEquiv_apply`, `PaperLib.HNNExtension.coe_restrictSubgroupEquiv_symm_apply`: restricted subgroup isomorphism and its coercion formulas.
- `PaperLib.HNNExtension.isLeftOrderable_of_forall_fg`: finitely generated reduction for left-orderability of HNN extensions.
- `PaperLib.HNNExtension.isFreeGroup_ker_of_injective`: freeness of kernels of homomorphisms injective on the base group.
- `PaperLib.HNNExtension.isLeftOrderable_of_injective_quotient`: left-orderability of HNN extensions admitting a homomorphism injective on the base group into a left-orderable group.
- `PaperLib.HNNExtension.isLeftOrderable_multiplicative_int_self`, `PaperLib.HNNExtension.not_isLeftOrderable_units_int_bot`: positive and negative left-orderability witnesses on `Multiplicative ℤ` and `ℤˣ`.

**Literature-linked results**

- *theorem, close match* — Proves reduction of HNN left-orderability to finitely generated data, freeness of kernels of HNN retraction homomorphisms, and left-orderability of HNN extensions admitting base-injective homomorphisms onto left-orderable quotients. (4 declarations; Bludov & Glass 2009; Lyndon & Schupp 2001; Clay & Rolfsen 2016)

**Sources**: [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Bludov & Glass 2009](https://doi.org/10.1112/plms/pdp008), *Word problems, embeddings, and free products of right-ordered groups with amalgamated subgroup*


### Left-Orderability and Local Indicability of Nilpotent HNN Extensions

`PaperLib.GroupTheory.Torsion.Orderable.NilpotentHNN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/Orderable/NilpotentHNN.lean) · 18 public theorems · 4 definitions · 1,360 lines

This module establishes the rational homomorphism extension theorem for finitely generated nilpotent groups, nontrivial rational characters on finitely generated torsion-free nilpotent groups, leaf deletion on finite Serre trees and nontrivial rational characters on trees of finitely generated torsion-free nilpotent groups, and the main local indicability and left-orderability theorems for HNN extensions of torsion-free nilpotent groups:

1. **Extension of rational characters on finitely generated nilpotent groups**: `PaperLib.Group.exists_hom_multiplicative_rat_ext_of_isNilpotent` extends any homomorphism `f : H →* Multiplicative ℚ` from a subgroup `H ≤ K` whose abelianization image has finite index in `Abelianization K` to `K →* Multiplicative ℚ`, via upward/downward finite-index induction along the lower central series using the Three-Subgroups Lemma and commutator bilinearity.
2. **Nontrivial rational characters**: `PaperLib.Group.exists_nontrivial_hom_multiplicative_rat_of_fg_isNilpotent` constructs a nontrivial homomorphism `K →* Multiplicative ℚ` for every nontrivial finitely generated torsion-free nilpotent group `K`.
3. **Finite Serre trees of nilpotent groups**: `PaperLib.SerreGraph.IsTree.exists_leaf_of_finite` extracts a leaf and convex leaf-deleted subtree from any finite Serre tree with at least two vertices, and `PaperLib.GraphOfGroups.π₁Tree.exists_nontrivial_hom_multiplicative_rat_of_tree_isNilpotent` constructs a nontrivial homomorphism `π₁Tree 𝔸 Set.univ →* Multiplicative ℚ` whenever every vertex group is finitely generated torsion-free nilpotent and at least one is nontrivial.
4. **Local indicability and left-orderability of nilpotent HNN extensions**: `PaperLib.HNNExtension.isLocallyIndicable_of_fg_isNilpotent_isMulTorsionFree`, `PaperLib.HNNExtension.isLeftOrderable_of_fg_isNilpotent_isMulTorsionFree`, `PaperLib.HNNExtension.isLeftOrderable_of_isNilpotent_of_isMulTorsionFree`, and `PaperLib.Group.isLeftOrderable_of_isNilpotent_of_isMulTorsionFree`, together with the non-central-to-central witness on `TauCeti.HeisenbergGroup ℤ` (`PaperLib.HNNExtension.isLeftOrderable_heisenberg_zpowers_x_z`) and torsion sharpness witnesses on `ℤˣ`.

**Main declarations**

- `PaperLib.Group.exists_hom_multiplicative_rat_ext_of_isNilpotent`: rational character extension from abelianization-full-rank subgroups of finitely generated nilpotent groups.
- `PaperLib.Group.exists_nontrivial_hom_multiplicative_rat_of_fg_isNilpotent`: nontrivial rational character on any nontrivial finitely generated torsion-free nilpotent group.
- `PaperLib.SerreGraph.IsTree.exists_leaf_of_finite`: leaf extraction and convex leaf deletion on finite Serre trees.
- `PaperLib.GraphOfGroups.π₁Tree.exists_nontrivial_hom_multiplicative_rat_of_tree_isNilpotent`: nontrivial rational character on the fundamental group of a finite Serre tree of finitely generated torsion-free nilpotent groups.
- `PaperLib.HNNExtension.isLocallyIndicable_of_fg_isNilpotent_isMulTorsionFree`, `PaperLib.HNNExtension.isLeftOrderable_of_fg_isNilpotent_isMulTorsionFree`, `PaperLib.HNNExtension.isLeftOrderable_of_isNilpotent_of_isMulTorsionFree`, `PaperLib.Group.isLocallyIndicable_of_isNilpotent_of_isMulTorsionFree`, `PaperLib.Group.isLeftOrderable_of_isNilpotent_of_isMulTorsionFree`.
- `PaperLib.HeisenbergGroup.mem_zpowers_genX_iff`, `PaperLib.HeisenbergGroup.mem_zpowers_genZ_iff`, `PaperLib.HeisenbergGroup.zpowersXEquivZ`, `PaperLib.HNNExtension.isLocallyIndicable_heisenberg_zpowers_x_z`, `PaperLib.HNNExtension.isLeftOrderable_heisenberg_zpowers_x_z`, `PaperLib.HNNExtension.not_isLocallyIndicable_units_int_bot`, `PaperLib.HNNExtension.not_isLeftOrderable_units_int_top`: positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves rational character extension on nilpotent groups and finite trees of torsion-free nilpotent groups, deducing local indicability and left-orderability (via Burns-Hale) for HNN extensions of torsion-free nilpotent groups. (7 declarations; Burns & Hale 1972; Rhemtulla & Rolfsen 2002; Bludov & Glass 2009; Serre 1980)

**Sources**: [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Burns & Hale 1972](https://doi.org/10.4153/cmb-1972-080-3), *A Note on Group Rings of Certain Torsion-Free Groups*; [Rhemtulla & Rolfsen 2002](https://doi.org/10.1090/s0002-9939-02-06413-4), *Local indicability in ordered groups: Braids and elementary amenable groups*; [Bludov & Glass 2009](https://doi.org/10.1112/plms/pdp008), *Word problems, embeddings, and free products of right-ordered groups with amalgamated subgroup*


### Orderability of Upper-Unitriangular Matrix Groups and Direct Limits

`PaperLib.GroupTheory.Torsion.Orderable.Unipotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/Orderable/Unipotent.lean) · 35 public theorems · 9 definitions · 1,001 lines

This file develops bi-orderability, left-orderability, commutator witnesses, and direct-limit orderability for upper-unitriangular matrix groups $U_n(R)$ over linearly ordered rings:

1. **Superdiagonal bi-order (`superdiagBiPositiveCone`)**: ordering non-identity elements of $U_n(R)$ by the sign of the nonzero strictly upper-triangular entry at the lexicographically minimal pair $(j - i, i)$ produces a genuine conjugation-invariant bi-positive cone on `upperUnitriangularGroup (Fin n) R`, yielding bi-orderability for all finite linearly ordered index types (`isBiOrderable`, `isBiOrderable_order`).
2. **Antidiagonal left-order and conjugation failure (`antidiagLeftPositiveCone`)**: ordering by the lexicographically minimal pair $(i + j, i)$ yields a genuine left-positive cone (`isLeftOrderable_antidiag`), which already fails conjugation invariance at $n = 3$ (`not_conj_invariant_antidiagLeftPositiveCone_three`, `not_exists_biPositiveCone_antidiag_three`).
3. **Elementary transvections and $U_4$ commutator witnesses (`elemTransvection`)**: upper- triangular elementary matrices $I + r E_{ij}$ ($i < j$) satisfy additivity, inversion, disjoint commutation, adjacent Chevalley commutator formulas, and commuting adjacent commutators in $U_4(R)$ (`commute_commutator_elemTransvection_four`).
4. **Infinite upper-unitriangular group (`InfiniteUpperUnitriangular`)**: the direct limit of $U_{2n+1}(R)$ under centered block embeddings $A \mapsto \mathrm{diag}(I, A, I)$ admits a compatible bi-positive cone (`InfiniteUpperUnitriangular.biPositiveCone`) and is therefore bi-orderable (`InfiniteUpperUnitriangular.isBiOrderable`).

**Main declarations**

- `PaperLib.UpperUnitriangularGroup.superdiagBiPositiveCone`, `superdiagBiPositiveCone_def`, `mem_superdiagBiPositiveCone_iff`, `isBiOrderable`, `isBiOrderable_order`, `antidiagLeftPositiveCone`, `antidiagLeftPositiveCone_def`, `mem_antidiagLeftPositiveCone_iff`, `isLeftOrderable_antidiag`, `not_conj_invariant_antidiagLeftPositiveCone_three`, `exists_conj_notMem_antidiagLeftPositiveCone_three`, `not_exists_biPositiveCone_antidiag_three`.
- `PaperLib.UpperUnitriangularGroup.elemTransvection`, `coe_elemTransvection`, `coe_elemTransvection_apply`, `elemTransvection_zero`, `elemTransvection_add`, `elemTransvection_inv`, `commute_elemTransvection`, `elemTransvection_one_comm`, `commutator_elemTransvection_adjacent`, `elemTransvection_mem_superdiagBiPositiveCone`, `elemTransvection_notMem_superdiagBiPositiveCone`, `commute_commutator_elemTransvection_four`, `commutator_elemTransvection_four_ne_one`.
- `PaperLib.UpperUnitriangularGroup.embedOddStep`, `embedOddStep_def`, `coe_embedOddStep_apply`, `embedOddStep_injective`, `mem_superdiagBiPositiveCone_embedOddStep_iff`, `embedOddSystem`, `coe_embedOddSystem_apply`, `embedOddSystem_injective`, `mem_superdiagBiPositiveCone_embedOddSystem_iff`, `instDirectedSystemEmbedOddSystem`, `InfiniteUpperUnitriangular`, `ofOdd`, `ofOdd_embedOddSystem`, `ofOdd_embedOddStep`, `ofOdd_injective`, `InfiniteUpperUnitriangular.biPositiveCone`, `InfiniteUpperUnitriangular.biPositiveCone_def`, `InfiniteUpperUnitriangular.mem_biPositiveCone_ofOdd_iff`, `InfiniteUpperUnitriangular.isBiOrderable`, `InfiniteUpperUnitriangular.instNontrivial`.

**Literature-linked results**

- *theorem, close match* — Proves bi-orderability of U_n(R) over linearly ordered rings via the superdiagonal cone, non-conjugation-invariance of the antidiagonal left-positive cone for n >= 3, and bi-orderability of the infinite upper-unitriangular direct limit. (5 declarations; Clay & Rolfsen 2016; Glass 1999)

**Sources**: [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*


### Pairwise-Coprime Periodic Families and Indexed Product Subgroup Splitting

`PaperLib.GroupTheory.Torsion.PiCoprimeDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/PiCoprimeDecomposition.lean) · 18 public theorems · 2 definitions · 318 lines

This module extends `PaperLib.GroupTheory.Torsion.PrimaryDecomposition` with finite-cardinality bridges for binary and indexed coprime periodic families, the noncommutative group-theoretic predicate `ArePairwiseCoprimeMulTorsion` (and its additive counterpart `ArePairwiseCoprimeAddTorsion`, bridged to `IsPairwiseCoprimeAddTorsion` on `AddCommMonoid`s), Goursat subgroup splitting, normality transfer, and subgroup-count factorization on finite indexed direct products `∀ i, G i`.

**Main declarations**

- `areCoprimeMulTorsion_of_natCoprime_card`, `AreCoprimeMulTorsion.natCard_subgroup_prod_eq`: finite-cardinality criterion for `AreCoprimeMulTorsion` and subgroup-cardinality factorization for binary coprime periodic products.
- `ArePairwiseCoprimeMulTorsion`, `ArePairwiseCoprimeAddTorsion`, `arePairwiseCoprimeMulTorsion_iff`, `arePairwiseCoprimeMulTorsion_of_pairwise_natCoprime_card`, `ArePairwiseCoprimeMulTorsion.areCoprimeMulTorsion`, `arePairwiseCoprimeAddTorsion_iff_isPairwiseCoprimeAddTorsion`: pairwise-coprime periodic monoid families (without commutativity), their finite-cardinality criterion, binary restriction, and equivalence with `IsPairwiseCoprimeAddTorsion` on additive commutative monoids.
- `ArePairwiseCoprimeMulTorsion.eq_pi_map`, `ArePairwiseCoprimeMulTorsion.piSubgroupOrderIso`, `Subgroup.pi_normal_iff`, `ArePairwiseCoprimeMulTorsion.normal_iff`, `ArePairwiseCoprimeMulTorsion.natCard_subgroup_pi_eq`, `ArePairwiseCoprimeMulTorsion.natCard_subgroup_pi_eq_prod`: finite-index product subgroup splitting, lattice order isomorphism, normality criteria, and subgroup-count factorization.
- `exists_nontrivial_arePairwiseCoprimeMulTorsion`, `not_arePairwiseCoprimeMulTorsion_const`: `[Nontrivial]` non-vacuity and non-tautology witnesses.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Extended Element Orders, Primary Decomposition, and Coprime Periodic Splitting

`PaperLib.GroupTheory.Torsion.PrimaryDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/PrimaryDecomposition.lean) · 91 public theorems · 20 definitions · 1,137 lines

Flags: 1 formalization caveat

This module develops extended element orders in $\mathbb{N}_\infty$, `enatLcm`, order sets and order-characteristic subsets and subgroups, the $p$-socle `AddCommGroup.pSocle` with its canonical $(\mathbb{Z}/p\mathbb{Z})$-module structure, Bézout primary cyclic factorizations and primary direct-sum decompositions over `Nat.Primes`, and Goursat subgroup, normal-subgroup, homomorphism, and isomorphism splitting for coprime periodic products and pairwise-coprime direct sums.

**Main declarations**

- `extOrderOf`, `enatLcm`, `mulOrderSet`, `IsMulOrderCharacteristic`: extended element orders in $\mathbb{N}_\infty$, extended LCM, order sets, and order-characteristic subsets.
- `AddCommGroup.pSocle`, `AddCommGroup.instModuleZModPSocle`, `AddCommGroup.HomocyclicSocleIndex`: $p$-socle, $(\mathbb{Z}/p\mathbb{Z})$-module, and basis.
- `Group.coprimeFactorFst`, `Group.coprimeFactorSnd`, `Subgroup.mem_of_pow_mem_of_coprime`, `AddCommGroup.primaryDirectSumEquivTorsion`, `IsAddTorsion.primaryDirectSumEquiv`: Bézout coprime factorizations and primary direct-sum isomorphisms indexed by `Nat.Primes`.
- `AreCoprimeMulTorsion`, `AreCoprimeAddTorsion`, `AreCoprimeMulTorsion.eq_prod_map`, `AreCoprimeMulTorsion.subgroupOrderIso`, `coprimeProdMonoidHomEquiv`, `coprimeProdMulEquiv`: coprime periodic binary direct-product subgroup, homomorphism, and isomorphism splitting.
- `IsPairwiseCoprimeAddTorsion`, `IsPairwiseCoprimeAddTorsion.directSumAddSubgroupOrderIso`, `directSumAddMonoidHomEquiv`, `directSumAddEquiv`: pairwise-coprime periodic direct-sum subgroup, homomorphism, and isomorphism splitting.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Pure Subgroups and Splitting of Bounded Cyclic Subgroups

`PaperLib.GroupTheory.Torsion.PureSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/PureSubgroup.lean) · 12 public theorems · 1 definitions · 469 lines

This module develops basic permanence properties of pure subgroups `AddSubgroup.IsPure` and `Subgroup.IsPure` (defined in `PaperLib.GroupTheory.Equations.VerballyClosed.Abelian`), establishes Baer splitting of bounded pure cyclic subgroups in arbitrary abelian groups (Robinson 4.3.8), and proves that cyclic subgroups generated by elements of maximal $p^k$-height above a prime-order element are pure direct summands. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `AddSubgroup.IsPure.of_addRetract`, `AddSubgroup.IsPure.of_isCompl`, `AddSubgroup.IsPure.trans`, `AddSubgroup.IsPure.inf_nsmul_range_eq_bot`, `Subgroup.IsPure.of_isCompl`: purity of retracts and direct summands, transitivity, and disjointness from $N A$ for $N$-bounded pure subgroups.
- `AddSubgroup.IsPure.exists_isCompl_of_zmultiples`, `Subgroup.IsPure.exists_isCompl_of_zpowers`: every finite-order pure cyclic subgroup of an abelian group is a direct summand.
- `AddSubgroup.isPure_zmultiples_of_max_prime_pow_height`, `AddSubgroup.exists_pure_zmultiples_isCompl_of_prime_order`: an element of prime order $p$ with maximal $p$-height $k$ lifts to a pure cyclic direct summand of order $p^{k + 1}$.
- `AddSubgroup.isPure_zmod_two_prod_zmod_four_witness`, `AddSubgroup.not_isPure_two_zmultiples_int`, `AddSubgroup.not_isPure_two_zmod_four`: positive and negative witnesses in $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$, $\mathbb{Z}$, and $\mathbb{Z}/4\mathbb{Z}$.

**Sources**: [Prüfer 1923](https://doi.org/10.1007/bf01504333), *Untersuchungen über die Zerlegbarkeit der abzählbaren primären Abelschen Gruppen*; [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Real Elements, Reversing Subgroups, and Odd-Order Central Quotient Lifting

`PaperLib.GroupTheory.Torsion.RealElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/RealElement.lean) · 104 public theorems · 11 definitions · 1,013 lines

Reversing elements, real and strongly real elements, reversing subgroups (extended centralizers), real and strongly real conjugacy classes (extending `TauCeti.Algebra.Group.Conj`), and canonical lifting of real and strongly real elements and classes across finite central subgroups of odd order. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Group.IsReversingElem`, `PaperLib.Group.IsRealElem`, `PaperLib.Group.IsRealElem.reversingElem`, `PaperLib.Group.IsStronglyRealElem`, `PaperLib.Group.IsStronglyRealElem.reversingInvolution`: reversing relation $x g x^{-1} = g^{-1}$, reality ($g$ conjugate to $g^{-1}$), strong reality ($x^2 = 1$), and chosen witnesses.
- `PaperLib.Group.reversingSubgroup`: the reversing subgroup (extended centralizer) $R_G(g)$ containing $C_G(\{g\})$ of index $1$ or $2$.
- `PaperLib.ConjClasses.IsStronglyReal`, `PaperLib.ConjClasses.realMapEquiv`, `PaperLib.ConjClasses.stronglyRealMapEquiv`: strongly real conjugacy classes and canonical bijections along group isomorphisms.
- `PaperLib.ConjClasses.realQuotientCenterOddEquiv`, `PaperLib.ConjClasses.stronglyRealQuotientCenterOddEquiv`: canonical bijections on real and strongly real conjugacy classes across finite odd-order central quotients $H / Z$.

**Main results**

- `PaperLib.Group.isStronglyRealElem_iff_exists_mul_sq_eq_one`: an element is strongly real iff it is a product of two elements of square $1$.
- `PaperLib.Group.index_centralizer_subgroupOf_reversingSubgroup_dvd_two`, `PaperLib.Group.reversingSubgroup_eq_centralizer_iff`, `PaperLib.Group.card_reversingSubgroup_eq_two_mul`, `PaperLib.Group.isRealElem_subtype_mk_iff_of_odd_index`, `PaperLib.Group.isStronglyRealElem_subtype_mk_iff_of_odd_index`: index-$\le 2$ structure of $R_G(g)$ and descent to normal subgroups of finite odd index.
- `PaperLib.ConjClasses.isRealClass_mk_iff_isRealElem`, `PaperLib.ConjClasses.isRealClass_map`, `PaperLib.ConjClasses.isRealClass_conjClassesEquiv_iff`: bridge to `TauCeti.IsRealClass` and functoriality of real conjugacy classes.
- `PaperLib.Group.exists_isRealElem_mul_of_quotient_center_odd`, `PaperLib.Group.isConj_mul_of_isRealElem_of_center_odd`, `PaperLib.Group.pow_eq_one_iff_quotient_center_odd`, `PaperLib.Group.orderOf_eq_quotient_center_odd`, `PaperLib.Group.exists_isStronglyRealElem_mul_of_quotient_center_odd`, `PaperLib.Group.isStronglyRealElem_iff_quotient_center_odd`: lifting of real and strongly real elements across finite odd-order central subgroups.

**Sources**: [Tiep & Zalesski 2005](https://doi.org/10.1515/jgth.2005.8.3.291), *Real conjugacy classes in algebraic groups and finite groups of Lie type*; [Gill & Singh 2010](https://doi.org/10.1515/jgt.2010.054), *Real and strongly real classes in SL n (q)*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; Gorenstein 2007, *Finite Groups*


### Greatest Divisible Subgroups, Reduced Parts, First Ulm Quotients, and Separable $p$-Group Summands

`PaperLib.GroupTheory.Torsion.ReducedUlm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/ReducedUlm.lean) · 67 public theorems · 13 definitions · 1,152 lines

This module develops multiplicative divisibility and $S$-divisibility on arbitrary groups with additive-multiplicative bridges on commutative groups, greatest divisible subgroups and reduced groups in both additive and multiplicative commutative settings, Baer direct-product splittings into divisible and reduced parts with uniqueness up to isomorphism and bounded-exponent transfer, the first Ulm subgroup $A^1$ and $p$-first Ulm subgroup $A^{1, p}$, Kurosh's first-Ulm quotient theorem and unbounded-exponent persistence on reduced abelian $p$-groups, Fuchs's cyclic direct-summand extraction for unbounded separable abelian $p$-groups, and concrete domain witnesses.

**Main declarations**

- `Group.IsDivisible`, `Group.IsSetDivisible`, `Group.isDivisible_multiplicative_iff`, `AddCommGroup.isDivisible_additive_iff`: multiplicative divisibility and $S$-divisibility on arbitrary groups and bridges to `PaperLib.AddCommGroup.IsDivisible` and `AddCommGroup.IsSetDivisible`.
- `AddCommGroup.maxDivisibleSubgroup`, `AddCommGroup.IsReduced`, `AddCommGroup.instIsReducedQuotientMaxDivisibleSubgroup`, `AddCommGroup.maxDivisibleProdQuotientEquiv`, `AddCommGroup.reducedPartEquivOfProdEquiv`, `AddCommGroup.exponentExists_of_prodEquiv_iff`: greatest divisible subgroup, reduced abelian groups, canonical divisible-reduced decomposition, and uniqueness of reduced parts.
- `CommGroup.maxDivisibleSubgroup`, `CommGroup.IsReduced`, `CommGroup.instIsReducedQuotientMaxDivisibleSubgroup`, `CommGroup.maxDivisibleProdQuotientEquiv`, `CommGroup.reducedPartEquivOfProdEquiv`, `CommGroup.exponentExists_of_prodEquiv_iff`: multiplicative commutative group counterparts.
- `AddCommGroup.firstUlmSubgroup`, `AddCommGroup.pUlmSubgroup`, `AddCommGroup.firstUlmSubgroup_quotient_eq_bot`, `AddCommGroup.pUlmSubgroup_quotient_eq_bot`, `AddCommGroup.not_exponentExists_quotient_pUlmSubgroup`, `AddCommGroup.exists_cyclic_retraction_of_pUlmSubgroup_eq_bot`: first Ulm subgroups, Kurosh's quotient criteria, and Fuchs's extraction of arbitrarily large cyclic direct summands.
- `AddCommGroup.instIsReducedInt`, `AddCommGroup.not_isReduced_rat`, `AddCommGroup.isAddPGroup_two_directSum_zmod_pow_succ`, `AddCommGroup.pUlmSubgroup_two_directSum_zmod_pow_succ`, `AddCommGroup.isReduced_directSum_zmod_pow_succ`, `AddCommGroup.not_exponentExists_directSum_zmod_pow_succ`: concrete domain witnesses.

**Sources**: [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Kaplansky 1954](https://openalex.org/W1551313231), *Infinite Abelian groups*; [Baer 1940](https://doi.org/10.1090/s0002-9904-1940-07306-9), *Abelian groups that are direct summands of every containing abelian group*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


