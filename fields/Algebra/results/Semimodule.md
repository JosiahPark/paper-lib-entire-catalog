# Semimodule

Area `PaperLib.Algebra.Semimodule` of DeepMind's PaperLib: 9 modules, 324 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Boolean` | 55 | The Boolean Semifield, Golan's Theorem, and Zero-Sum-Free Semirings |
| `Category` | 65 | Colimits, Compact Objects, and Monoidal Closed Structure in `SemimoduleCat` |
| `Extraordinary` | 38 | Prime Radical Extensions, Extraordinary, Irreducible, and Lying-Over Submodules |
| `Flat` | 26 | Limit-Preserving Flat Semimodules, Rectifiable Relations, and Lazard's Theorem |
| `Primal` | 35 | Coatoms over Commutative Semirings, Weakly Prime, and Primal Subsemimodules |
| `Projective` | 19 | Permanence of Limit-Flatness and Projectivity of Finitely Presented Flat Semimodules |
| `Reflexive` | 45 | Reflexive Semimodules and the Reflexive Completion |
| `Subtractive` | 34 | Subtractive (`k`-)Subsemimodules, Bourne Congruence, and Strong Subsemimodules |
| `TopSemimodule` | 7 | Top Semimodules |

### The Boolean Semifield, Golan's Theorem, and Zero-Sum-Free Semirings

`PaperLib.Algebra.Semimodule.Boolean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semimodule/Boolean.lean) · 55 public theorems · 7 definitions · 976 lines

This module develops reusable infrastructure for zero-sum-free (negative-free) additive monoids and semirings, the Boolean semifield `BoolSemifield` ($\mathbb{B} = \{0, 1\}$ with $1 + 1 = 1$), Golan's theorem on semiring homomorphisms to $\mathbb{B}$, the Grothendieck group completion $\mathbb{Z} \otimes_{\mathbb{N}} M$, Borger's $\mathbb{B}$-tensor vanishing criterion, and the characterization of universally zero-sum-free semirings.

**Main declarations**

- `IsZeroSumFree`: typeclass for additive monoids with `a + b = 0 → a = 0 ∧ b = 0`, together with canonical instances (`ℕ`, `ℚ≥0`, `ℝ≥0`, `CanonicallyOrderedAdd`, idempotent monoids, `Prod`, `Pi`, `Finsupp`, `DFinsupp`, `AddSubmonoid`, `Submodule`, `ULift`, `Shrink`), `Finset.sum_eq_zero_iff_of_isZeroSumFree`, `subsingleton_of_addGroup_of_isZeroSumFree`, and positive/negative witnesses.
- `BoolSemifield`: the two-element semifield $\mathbb{B} = \{0, 1\}$ with $1 + 1 = 1$, equipped with `Semifield`, `LinearOrder`, `CanonicallyOrderedAdd`, `OrderBot`, `OrderTop`, `DistribLattice`, `IsZeroSumFree`, and `IsLocalRing`.
- `BoolSemifield.castRingHom`, `BoolSemifield.one_add_one_iff_forall_add_idem`, `BoolSemifield.one_add_one_iff_nonempty_ringHom`, `BoolSemifield.ofZeroSumFreeDomain`: identification of additively idempotent semirings with $\mathbb{B}$-algebras and canonical Boolean characters of zero-sum-free domains.
- `BoolSemifield.nonempty_ringHom_iff`, `BoolSemifield.nonempty_ringHom_of_isZeroSumFree`, `BoolSemifield.exists_algHom_of_nontrivial`: Golan's sharp criterion and existence of $\mathbb{B}$-valued homomorphisms for nontrivial zero-sum-free commutative semirings and nontrivial commutative $\mathbb{B}$-algebras.
- `TensorProduct.int_tensor_eq_sub`, `TensorProduct.intTensorAddEquivGrothendieck`, `TensorProduct.mk_int_one_eq_iff`, `TensorProduct.injective_mk_int_one_iff_isCancelAdd`, `TensorProduct.intLift`, `TensorProduct.intLift_injective_of_injective`, `TensorProduct.intTensorEquivAddSubgroupClosure`: group completion $\mathbb{Z} \otimes_{\mathbb{N}} M$ and embedding into ambient abelian groups.
- `TensorProduct.subsingleton_boolSemifield_tensor_iff`, `TensorProduct.subsingleton_int_tensor_iff`, `IsZeroSumFree.of_exists_add_one_eq_self`, `CommSemiring.universally_isZeroSumFree_tfae`: Borger's $\mathbb{B}$-tensor vanishing criterion and the equivalence of universal zero-sum-freeness, $\mathbb{Z} \otimes_{\mathbb{N}} R = 0$, and $\exists r \in R,\, r + 1 = r$.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*


### Colimits, Compact Objects, and Monoidal Closed Structure in `SemimoduleCat`

`PaperLib.Algebra.Semimodule.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semimodule/Category.lean) · 65 public theorems · 25 definitions · 1,081 lines

Reusable categorical, congruence-presentation, compactness, and closed symmetric monoidal infrastructure for `SemimoduleCat R` over a semiring `R`.

**Main declarations**

- `ModuleCon.moduleConGen`, `ModuleCon.mkLinearMap`, `ModuleCon.lift`, `ModuleCon.moduleConGenLift`, `ModuleCon.moduleConGenLiftEquiv`: generated congruences.
- `SemimoduleCat.coequalizerCofork`, `SemimoduleCat.coequalizerIsCoequalizer`, `SemimoduleCat.instHasCoequalizers`, `SemimoduleCat.coproductCofan`, `SemimoduleCat.coproductIsCoproduct`, `SemimoduleCat.instHasCoproducts`, `SemimoduleCat.instHasColimitsOfSize`, `SemimoduleCat.instHasColimits`: colimits in `SemimoduleCat R`.
- `SemimoduleCat.FilteredColimits.colimit`, `SemimoduleCat.FilteredColimits.colimitCoconeIsColimit`, `SemimoduleCat.instPreservesFilteredColimitsForget₂AddCommMon`, `SemimoduleCat.instPreservesFilteredColimitsForget`: filtered colimits and forgetful preservation.
- `Module.IsFinitelyPresented`, `Module.IsFinitelyPresented.iff_exists_coequalizer`, `Module.isFinitelyPresented_iff_finitePresentation`, `SemimoduleCat.isFinitelyPresented_iff_isFinitelyPresentable`, `SemimoduleCat.finite_iff_preservesFilteredColimits_mono`: finite presentation and compactness.
- `SemimoduleCat.internalHom`, `SemimoduleCat.monoidalClosedHomEquiv`, `SemimoduleCat.instMonoidalClosed`: closed symmetric monoidal structure on `SemimoduleCat.{u} R`.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Positselski 2010](https://doi.org/10.1007/978-3-0346-0436-9), *Homological Algebra of Semimodules and Semicontramodules*


### Prime Radical Extensions, Extraordinary, Irreducible, and Lying-Over Submodules

`PaperLib.Algebra.Semimodule.Extraordinary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semimodule/Extraordinary.lean) · 38 public theorems · 3 definitions · 519 lines

Reusable theory of prime radicals, prime-intersection subsemimodules, extraordinary subsemimodules, meet-irreducibility and complete meet-irreducibility in subsemimodule lattices, and lying-over prime submodule existence over commutative rings.

**Main declarations**

- Prime radical extensions (building on `Submodule.primeRadical` in `PaperLib.RingTheory.Submodule.Multiplication`): `Submodule.primeRadical_idem`, `Submodule.primeRadical_le_of_isCoatom`, `Submodule.primeRadical_eq_self_of_isCoatom`, `Submodule.primeRadical_ne_top_of_isCoatomic`, `Submodule.radical_colon_univ_le_colon_univ_primeRadical`.
- `Submodule.IsPrimeIntersection`: predicate that `N.primeRadical = N`, characterization as an infimum of prime subsemimodules, closure under arbitrary infima, and semiprimality when proper.
- `Submodule.IsExtraordinary`: predicate that a prime subsemimodule `N` is meet-prime with respect to prime-intersection subsemimodules, together with properness reduction and implication from `InfPrime`.
- Lattice irreducibility characterizations (`Submodule.isStronglyIrreducible_iff_infPrime`, `Submodule.isIrreducible_iff_infIrred`) and complete meet-irreducibility (`Submodule.IsCompletelyInfIrred`, `Submodule.isCompletelyInfIrred_iff_sInf_ssubset`, `Submodule.IsCompletelyInfIrred.of_isCoatom`).
- `Submodule.exists_isPrime_colon_eq`, `Submodule.exists_isPrime_colon_eq_iff`: existence of a prime submodule lying over a prime ideal containing `(⊥ : Submodule R M).colon Set.univ` in finitely generated modules over commutative rings.
- Concrete separating witnesses over `ZMod 6`, `ZMod 4`, `ZMod 2`, `ℤ`, `ℤ × ℤ`, and `ℚ × ℚ`.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Steinfeld 1953](https://doi.org/10.1007/bf02127587), *On ideal-quotients and prime ideals*


### Limit-Preserving Flat Semimodules, Rectifiable Relations, and Lazard's Theorem

`PaperLib.Algebra.Semimodule.Flat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semimodule/Flat.lean) · 26 public theorems · 31 definitions · 1,390 lines

This module develops genuine categorical (limit-preserving) flatness for semimodules over commutative semirings (`Module.IsLimitFlat`), rectifiable linear relations (`Module.IsRectifiableRelation`), finite coequalizer presentations (`LinearMap.IsCoequalizerPresentation`), Lazard's theorem for commutative semirings (`Module.isLimitFlat_tfae`), the matrix equational criterion for flatness (`Module.isLimitFlat_iff_matrix_eq`), and agreement with `Module.Flat` over commutative rings (`Module.isLimitFlat_iff_flat`).

**Main declarations**

- `TensorProduct.eqLocusMap`, `Module.IsLimitFlat`, `Module.isLimitFlat_iff_preservesFiniteLimits`, `Module.isLimitFlat_iff_flat`: canonical equalizer comparison map, genuine limit-preserving flatness over commutative semirings, finite-limit preservation characterization, and agreement with mono-flatness over commutative rings.
- `Module.eqLocusMap_bijective_of_free`, `Module.IsLimitFlat.of_free`, `Module.IsLimitFlat.self`, `Module.eqLocusMap_bijective_of_isColimit`: equalizer preservation for free semimodules and filtered colimits.
- `Module.IsRectifiableRelation`, `Module.isRectifiableRelation_iff_exists_factorization`, `Module.isRectifiableRelation_of_eqLocusMap_surjective`, `Module.IsLimitFlat.isRectifiableRelation`, `Module.exists_factorization_of_comp_eq`: rectifiable linear relations, coordinate/equalizer characterizations, and simultaneous rectification.
- `LinearMap.IsCoequalizerPresentation`, `SemimoduleCat.FiniteFreeOver`, `SemimoduleCat.FPOver`, `SemimoduleCat.instIsFilteredFPOver`, `SemimoduleCat.fpOverColimitCoconeIsColimit`, `Module.isLimitFlat_iff_rectifiable`, `Module.IsLimitFlat.eqLocusMap_bijective`, `Module.isLimitFlat_tfae`, `Module.isLimitFlat_iff_matrix_eq`: finite coequalizer presentations, filtered category of finitely presented semimodules over `M`, Lazard's theorem, universe-polymorphic equalizer preservation, and the matrix equational criterion.
- `Module.isLimitFlat_nat_witness`, `Module.not_isLimitFlat_zmod_two`: nontrivial positive and negative witnesses for `Module.IsLimitFlat`.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Positselski 2010](https://doi.org/10.1007/978-3-0346-0436-9), *Homological Algebra of Semimodules and Semicontramodules*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Coatoms over Commutative Semirings, Weakly Prime, and Primal Subsemimodules

`PaperLib.Algebra.Semimodule.Primal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semimodule/Primal.lean) · 35 public theorems · 3 definitions · 340 lines

Reusable theory of maximal (coatomic), weakly prime, and primal subsemimodules over commutative semirings, extending `PaperLib.RingTheory.Submodule.Prime` and `PaperLib.RingTheory.Submodule.Primary`.

**Main declarations**

- `Submodule.IsPrime.of_isCoatom_semiring`: every coatom in the subsemimodule lattice over an arbitrary commutative semiring is prime.
- `Submodule.IsWeaklyPrime`: predicate that a proper subsemimodule `N ≠ ⊤` satisfies `0 ≠ r • x ∈ N → x ∈ N ∨ r ∈ N.colon Set.univ`, together with implications from primality, to weak primarity, universal `⊥` witness in nontrivial modules, and equivalence invariance.
- `Submodule.primeToSet`: the multiplicatively closed set `{r : R | ∀ x : M, r • x ∈ N → x ∈ N}` of scalars prime to `N`.
- `Submodule.IsPrimal`: predicate that `N ≠ ⊤` and `N.primeToSetᶜ` is the underlying set of an ideal of `R`, additive closure criterion `Submodule.isPrimal_iff_add_notMem`, and proofs that every primary and every prime subsemimodule is primal.
- Concrete separating witnesses over `ZMod 12`, `ZMod 6`, `ℤ`, and `ℤ × ℤ`.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*


### Permanence of Limit-Flatness and Projectivity of Finitely Presented Flat Semimodules

`PaperLib.Algebra.Semimodule.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semimodule/Projective.lean) · 19 public theorems · 1 definitions · 658 lines

This module establishes mono-flatness, inheritance of additive cancellation and zero-sum-freeness, permanence properties (retracts, equivalences, subsingletons, binary products, direct sums, finitely supported functions, base change, scalar-tower transitivity, tensor products, directed colimits, and localizations) for limit-flat semimodules (`Module.IsLimitFlat`), as well as the equivalence between projectivity and limit-flatness for finitely presented semimodules over a commutative semiring.

**Main declarations**

- `Module.IsLimitFlat.lTensor_injective`, `Module.IsLimitFlat.rTensor_injective`, `Module.IsLimitFlat.instFlat`: preservation of injective linear maps under left and right tensor products and agreement with mono-flatness (`Module.Flat`).
- `Module.IsLimitFlat.isCancelAdd`, `Module.IsLimitFlat.eq_zero_of_add_eq_zero`, `Module.IsLimitFlat.isZeroSumFree`: inheritance of additive cancellation and zero-sum-freeness from the base semiring to limit-flat semimodules.
- `Module.IsLimitFlat.of_retract`, `Module.IsLimitFlat.of_linearEquiv`, `Module.IsLimitFlat.equiv_iff`, `Module.IsLimitFlat.instSubsingleton`, `Module.IsLimitFlat.instProd`, `Module.IsLimitFlat.instDFinsupp`, `Module.IsLimitFlat.instDirectSum`, `Module.IsLimitFlat.instFinsupp`, `Module.IsLimitFlat.instBaseChange`, `Module.IsLimitFlat.trans`, `Module.IsLimitFlat.instTensorProduct`, `Module.IsLimitFlat.instDirectLimit`: permanence of limit-flatness under retracts, linear equivalences, subsingletons, products, direct sums, base change, scalar-tower transitivity, tensor products, and directed colimits.
- `IsLocalization.isLimitFlat`, `IsLocalizedModule.isLimitFlat`, `IsLocalizedModule.isLimitFlat_of_isLocalization`: limit-flatness of localized semirings and localized semimodules.
- `Module.exists_isCoequalizerPresentation_of_projective`, `Module.IsLimitFlat.of_projective`, `Module.projective_of_isCoequalizerPresentation_of_isLimitFlat`, `Module.isLimitFlat_iff_projective_of_isCoequalizerPresentation`, `Module.finite_of_isCoequalizerPresentation`, `Module.finite_and_projective_iff_exists_isCoequalizerPresentation_and_isLimitFlat`: finite coequalizer presentations of finitely generated projectives, limit-flatness of projectives, projectivity of finitely presented limit-flats, and the equivalence of finite generation plus projectivity with finite presentation plus limit-flatness.
- `Module.isLimitFlat_nat_cancel_zeroSumFree_witness`, `Module.isLimitFlat_and_not_projective_rat`: nontrivial positive, negative, and sharpness witnesses.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Positselski 2010](https://doi.org/10.1007/978-3-0346-0436-9), *Homological Algebra of Semimodules and Semicontramodules*; [Chase 1960](https://doi.org/10.1090/s0002-9947-1960-0120260-3), *Direct Products of Modules*


### Reflexive Semimodules and the Reflexive Completion

`PaperLib.Algebra.Semimodule.Reflexive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semimodule/Reflexive.lean) · 45 public theorems · 3 definitions · 562 lines

This module develops the Dixmier projection, double-dual identities, the universal property of the reflexive completion $M \to M^{\vee\vee}$, finite-product and cancellation/zero-sum-free transfer results over an arbitrary commutative semiring $R$, extending Mathlib's `Module.Dual` and `Module.IsReflexive` API.

**Main declarations**

- `Module.Dual.eval_dualMap_comp_eval`, `Module.Dual.eval_dualMap_apply_eval`, `Module.Dual.eval_dual_dualMap_comp_eval_dualMap_dualMap`, `Module.Dual.eval_dual_dualMap_apply_eval_dualMap_dualMap`, `Module.Dual.dixmierProj_comp_self`, `Module.Dual.surjective_eval_dualMap`, `Module.Dual.injective_eval_dual`, `Module.Dual.bijective_eval_dual_dualMap_of_isReflexive`, `Module.Dual.eval_dualMap_dualMap_eq_eval_of_isReflexive`, `Module.Dual.bijective_eval_dualMap_of_isReflexive`, `Module.Dual.eval_dual_comp_eval_dualMap_of_isReflexive`, `Module.Dual.eval_dualMap_eq_evalEquiv_symm_of_isReflexive`: Dixmier retraction, idempotence of the Dixmier projection on triple duals, and double-dual identities.
- `Module.IsReflexive.reflexiveCompletionLift`, `Module.IsReflexive.reflexiveCompletionLift_comp_eval`, `Module.IsReflexive.reflexiveCompletionLift_comp`, `Module.IsReflexive.reflexiveCompletionLift_comp_left`, `Module.IsReflexive.reflexiveCompletionLift_eval`, `Module.IsReflexive.exists_comp_eval_eq`, `Module.IsReflexive.eq_reflexiveCompletionLift_of_comp_eval_eq`, `Module.IsReflexive.existsUnique_comp_eval_eq`, `Module.IsReflexive.reflexiveCompletionHomEquiv`, `Module.IsReflexive.isReflexive_iff_exists_retraction`: universal property and naturality of the reflexive completion, and retraction characterization when $M^{\vee\vee}$ is reflexive.
- `Module.IsReflexive.isReflexive_iff`, `Module.IsReflexive.equiv_iff`, `Module.IsReflexive.injective_comp_eval_of_injective`, `Module.IsReflexive.isCancelAdd_of_isReflexive`, `Module.IsReflexive.eq_zero_of_add_eq_zero_of_isReflexive`, `Module.dualPiEquiv`, `Pi.instModuleIsReflexive`, `Module.IsReflexive.self`: characterizations, equivalence invariance, embeddings into `Dual R M →ₗ[R] S`, inheritance of additive cancellation and zero-sum-freeness, finite indexed product reflexivity, and self-reflexivity of commutative semirings.
- `Module.IsReflexive.isReflexive_int`, `Module.IsReflexive.isReflexive_nat`, `Module.IsReflexive.isReflexive_fin_nat`, `Module.IsReflexive.reflexiveCompletionLift_nat_witness`, `Module.IsReflexive.not_isReflexive_zmod_two`, `Module.IsReflexive.isReflexive_dual_zmod_two`: nontrivial positive, active, and negative witnesses.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Cohen, Gaubert & Quadrat 2003](https://doi.org/10.1016/j.laa.2003.08.010), *Duality and separation theorems in idempotent semimodules*


### Subtractive (`k`-)Subsemimodules, Bourne Congruence, and Strong Subsemimodules

`PaperLib.Algebra.Semimodule.Subtractive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semimodule/Subtractive.lean) · 34 public theorems · 6 definitions · 392 lines

Reusable infrastructure for subtractive (`k`-)subsemimodules, the subtractive closure operator, Bourne module congruences and quotient semimodules, and strong subsemimodules over general unital semirings.

**Main declarations**

- `Submodule.IsSubtractive`: typeclass predicate for subtractive (`k`-)subsemimodules (`x + y ∈ N → y ∈ N → x ∈ N`), with closure under `⊥`, `⊤`, intersections, linear preimages, kernels, and all submodules over rings.
- `Submodule.subtractiveClosure`: the smallest subtractive subsemimodule containing `N`, with minimality, monotonicity, idempotence, and fixed-point characterizations.
- `Submodule.bourneCon`, `Submodule.mkBourne`, `Submodule.liftBourne`: the Bourne module congruence on `M` induced by `N`, canonical projection `M →ₗ[R] N.bourneCon.Quotient` with kernel `N.subtractiveClosure`, and universal property for maps vanishing on `N`.
- `Submodule.IsStrong`: typeclass predicate for strong subsemimodules (`x + y ∈ N → x ∈ N ∧ y ∈ N`), implication to `Submodule.IsSubtractive`, equivalence `(⊥ : Submodule R M).IsStrong ↔ IsZeroSumFree M`, and collapse to `⊤` over additive groups.
- Concrete separating witnesses over `ℕ` and `ℤ`: `Submodule.isStrong_bot_nat`, `Submodule.isSubtractive_span_two_nat`, `Submodule.not_isStrong_span_two_nat`, `Submodule.not_isSubtractive_span_two_three_nat`, and `Submodule.not_isStrong_bot_int`.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Bourne 1951](https://doi.org/10.1073/pnas.37.3.163), *The Jacobson Radical of a Semiring*


### Top Semimodules

`PaperLib.Algebra.Semimodule.TopSemimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semimodule/TopSemimodule.lean) · 7 public theorems · 1 definitions · 383 lines

A semimodule $M$ over a commutative semiring $R$ is a *top semimodule* (`Module.IsTopSemimodule`) if the family of closed prime-support sets $\{P \le M \mid P \text{ prime},\; N \le P\}$ is closed under binary unions, i.e., for all submodules $N_1, N_2 \le M$ there exists a submodule $N_3 \le M$ with $V(N_1) \cup V(N_2) = V(N_3)$. This module develops the defining class, its subsingleton instance, the at-most-two bound on submodules that are simultaneously atoms and prime, and positive and negative witnesses over $\mathbb{Z}$.

**Main declarations**

- `Module.IsTopSemimodule`, `Module.isTopSemimodule_iff`, `Module.IsTopSemimodule.of_subsingleton`: top-semimodule typeclass, characterization, and subsingleton instance.
- `Module.IsTopSemimodule.atMostTwo_isAtom_isPrime`: a top semimodule has at most two distinct submodules that are simultaneously atoms and prime.
- `Module.isTopSemimodule_zmod_four`, `Module.not_isTopSemimodule_int_prod_int`, `Module.zmod_two_prod_three_isPrime_iff`, `Module.isTopSemimodule_zmod_two_prod_three`, `Module.not_isTopSemimodule_zmod_two_prod_two`: positive top-module witnesses ($\mathbb{Z}/4\mathbb{Z}$ and $(\mathbb{Z}/2\mathbb{Z}) \times (\mathbb{Z}/3\mathbb{Z})$) and negative witnesses ($\mathbb{Z} \times \mathbb{Z}$ and $(\mathbb{Z}/2\mathbb{Z}) \times (\mathbb{Z}/2\mathbb{Z})$).

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*


