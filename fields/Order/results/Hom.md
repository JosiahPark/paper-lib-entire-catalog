# Hom

Area `PaperLib.Order.Hom` of DeepMind's PaperLib: 13 modules, 714 public theorems, 156 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompatibleCongruence` | 43 | Quotient Orders and Compatible Congruences on Partially Ordered Sets |
| `CompleteLattice` | 34 | Complete Lattice Structures on Supremum and Infimum Homomorphisms |
| `ConePreserving/Basic` | 43 | Cone-Preserving Maps on Preorders and Posets |
| `ConePreserving/Quotient` | 45 | Strongly Monotone Mappings and $S$-Equivalence Quotients of Posets |
| `ConePreserving/Semilattice` | 41 | Berrone's Theorem, Directly Decomposable Maps, Chain Criteria, and Ordinal Sums |
| `DiscreteFamily` | 99 | Discrete Order Topologies, Partial Integer Iteration, and Continuum-Many Discrete Orders |
| `GaloisCascade` | 36 | Fiber-Cascade Representations and Lower Galois Cascades |
| `Interval` | 86 | Interval Restrictions of Order Isomorphisms |
| `LexicographicFiber` | 41 | Order-Preserving Fibers, Lexicographic Decompositions, and Finite Fiber Rigidity |
| `PatternAvoidance` | 107 | Induced Subposet Pattern Avoidance and Rank-Two Boolean Algebras |
| `RightKan` | 20 | Pointwise Right Kan Extensions on Preorders |
| `SigmaLex` | 63 | Disjoint and Indexed Lexicographic Dependent Sums |
| `SumLex` | 56 | Binary Lexicographic Sums and Universal Copairings |

### Quotient Orders and Compatible Congruences on Partially Ordered Sets

`PaperLib.Order.Hom.CompatibleCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/CompatibleCongruence.lean) · 43 public theorems · 33 definitions · 1,106 lines

This module develops the theory of quotient orders and compatible congruences (order congruences) on partially ordered sets, following Sturm (1972, 1973, 1977), Kolibiar–Rieger–Sturm (2005), and Wille (2024):

1. **Quotient relation and compatible congruences (`Order.QuotientRel`, `Order.IsCompatibleCongruence`, `Order.CompatibleCongruence`)**: for an equivalence relation `θ : Setoid P` on a partial order `P`, defines `[p] ≤_θ [q] ↔ ∃ p' q', p' ∈ [p] ∧ q' ∈ [q] ∧ p' ≤ q'`, proves reflexivity and minimality among relations making `Quotient.mk θ` monotone, defines compatible congruences via antisymmetry of the transitive closure `Relation.TransGen (Order.QuotientRel θ)`, equips `c.Quotient` with its canonical `PartialOrder`, and establishes the universal lifting map `c.lift` and quotient order isomorphism `c.quotientOrderIsoOfQuotient`.
2. **Convexity of classes and Sturm's kernel characterization**: proves that every equivalence class of a compatible congruence is order-convex (`Order.CompatibleCongruence.ordConnected_classOf`) and proves Sturm's theorem (`Order.isCompatibleCongruence_iff_exists_orderHom`) that an equivalence relation on `P` is a compatible congruence if and only if it is the kernel `Setoid.ker f` of an order-preserving map `f : P →o Q` into some partially ordered set `Q`.
3. **Single-convex-set congruences, atomic congruences, and finite decomposition**: constructs `Order.CompatibleCongruence.ofOrdConnected` collapsing an order-convex subset `S : Set P`, defines atomic compatible congruences (`Order.CompatibleCongruence.IsAtomic`) collapsing two elements related by `p ⋖ q` or `IncompRel (· ≤ ·) p q`, and proves that on a finite partial order, an equivalence relation is a compatible congruence if and only if its quotient map factors up to order isomorphism as a finite composition of atomic compatible congruence quotients (`Order.isCompatibleCongruence_iff_atomicQuotientChain`).
4. **Sharpness and non-vacuity witnesses**: explicit finite partial orders and equivalence relations illustrating non-antisymmetric quotient relations (`Fin 3`), non-transitive quotient relations (`Fin 4`), compatible congruences with transitive quotient relations (`Fin 4`), and equivalence relations with all classes order-convex that fail compatibility.

**Main declarations**

- `Order.QuotientRel`, `Order.quotientRel_def`, `Order.quotientRel_mk_iff`, `Order.quotientRel_refl`, `Order.quotientRel_of_le`, `Order.quotientRel_le_of_monotone`, `Order.transGen_quotientRel_le_of_monotone`
- `Order.IsCompatibleCongruence`, `Order.isCompatibleCongruence_def`, `Order.isCompatibleCongruence_iff`, `Order.CompatibleCongruence`, `Order.CompatibleCongruence.ext`, `Order.CompatibleCongruence.ofIsCompatibleCongruence`
- `Order.CompatibleCongruence.Quotient`, `Order.CompatibleCongruence.mk`, `Order.CompatibleCongruence.mk_eq_mk_iff`, `Order.CompatibleCongruence.instPartialOrderQuotient`, `Order.CompatibleCongruence.mk_le_mk_iff`, `Order.CompatibleCongruence.quotientOrderHom`, `Order.CompatibleCongruence.quotientOrderHom_apply`, `Order.CompatibleCongruence.lift`, `Order.CompatibleCongruence.lift_mk`, `Order.CompatibleCongruence.quotientOrderIsoOfQuotient`, `Order.CompatibleCongruence.quotientOrderIsoOfQuotient_mk`
- `Order.CompatibleCongruence.classOf`, `Order.CompatibleCongruence.ordConnected_classOf`, `Order.CompatibleCongruence.ker`, `Order.CompatibleCongruence.ker_rel_iff`, `Order.isCompatibleCongruence_iff_exists_orderHom`
- `Order.collapseSetoid`, `Order.collapseSetoid_rel_iff`, `Order.CompatibleCongruence.ofOrdConnected`, `Order.CompatibleCongruence.ofOrdConnected_rel_iff`, `Order.ordConnected_pair_of_covBy`, `Order.ordConnected_pair_of_incomp`, `Order.ordConnected_pair_of_covBy_or_incomp`, `Order.CompatibleCongruence.IsAtomic`, `Order.CompatibleCongruence.isAtomic_def`, `Order.CompatibleCongruence.isAtomic_iff`
- `Order.AtomicQuotientChain`, `Order.AtomicQuotientChain.toOrderHom`, `Order.AtomicQuotientChain.toOrderHom_refl`, `Order.AtomicQuotientChain.toOrderHom_step`, `Order.AtomicQuotientChain.trans`, `Order.CompatibleCongruence.exists_atomicQuotientChain`, `Order.isCompatibleCongruence_of_atomicQuotientChain`, `Order.isCompatibleCongruence_iff_atomicQuotientChain`

**Literature-linked results**

- *theorem, close match* — Compatible congruences on partially ordered sets, quotient orders, Sturm's kernel characterization via order homomorphisms, and finite atomic quotient-chain decomposition. (9 declarations; Shum, Zhu & Kehayopulu 2007)

**Sources**: [Shum, Zhu & Kehayopulu 2007](https://doi.org/10.1016/j.disc.2007.10.038), *III-Homomorphisms and III-congruences on posets*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Complete Lattice Structures on Supremum and Infimum Homomorphisms

`PaperLib.Order.Hom.CompleteLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/CompleteLattice.lean) · 34 public theorems · 3 definitions · 512 lines

This file equips the bundled morphism types `sSupHom α β` and `sInfHom α β` between complete lattices with complete lattice structures under the pointwise partial order, establishes the order-dual isomorphism `(sSupHom α β) ≃o (sInfHom αᵒᵈ βᵒᵈ)ᵒᵈ`, and provides concrete witnesses on `Bool` and `Bool × Bool` demonstrating that infima in `sSupHom` (and dually suprema in `sInfHom`) are not computed pointwise in general. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.sSupHom.instSupSet`, `PaperLib.sSupHom.instMax`, `PaperLib.sSupHom.instSemilatticeSup`: pointwise arbitrary and binary joins on `sSupHom α β`, with evaluation lemmas `PaperLib.sSupHom.sSup_apply`, `PaperLib.sSupHom.iSup_apply`, `PaperLib.sSupHom.coe_iSup`, `PaperLib.sSupHom.sup_apply`, and `PaperLib.sSupHom.coe_sup`.
- `PaperLib.sSupHom.instTop`, `PaperLib.sSupHom.instOrderTop`: top element of `sSupHom α β` mapping `⊥` to `⊥` and every `a ≠ ⊥` to `⊤`, with evaluation lemmas `PaperLib.sSupHom.top_apply_eq_ite`, `PaperLib.sSupHom.top_apply_bot`, and `PaperLib.sSupHom.top_apply_of_ne_bot`.
- `PaperLib.sSupHom.instInfSet`, `PaperLib.sSupHom.instMin`, `PaperLib.sSupHom.instCompleteLattice`: complete lattice structure on `sSupHom α β` with `sInf S = sSup {g | ∀ f ∈ S, g ≤ f}` and `a ⊓ b = sInf {a, b}` extending `sSupHom`'s existing `PartialOrder` and `OrderBot`, with universal property lemmas `PaperLib.sSupHom.le_sInf_iff`, `PaperLib.sSupHom.sInf_le`, and `PaperLib.sSupHom.le_inf_iff`.
- `PaperLib.sInfHom.instInfSet`, `PaperLib.sInfHom.instMin`, `PaperLib.sInfHom.instSemilatticeInf`, `PaperLib.sInfHom.instBot`, `PaperLib.sInfHom.instOrderBot`, `PaperLib.sInfHom.instSupSet`, `PaperLib.sInfHom.instMax`, `PaperLib.sInfHom.instCompleteLattice`: dual complete lattice structure and evaluation API on `sInfHom α β`, extending `sInfHom`'s existing `PartialOrder` and `OrderTop`, with `PaperLib.sInfHom.sInf_apply`, `PaperLib.sInfHom.iInf_apply`, `PaperLib.sInfHom.coe_iInf`, `PaperLib.sInfHom.inf_apply`, `PaperLib.sInfHom.coe_inf`, `PaperLib.sInfHom.bot_apply_eq_ite`, `PaperLib.sInfHom.bot_apply_top`, `PaperLib.sInfHom.bot_apply_of_ne_top`, `PaperLib.sInfHom.sSup_le_iff`, `PaperLib.sInfHom.le_sSup`, and `PaperLib.sInfHom.sup_le_iff`.
- `PaperLib.sSupHom.dualOrderIso`: order isomorphism `(sSupHom α β) ≃o (sInfHom αᵒᵈ βᵒᵈ)ᵒᵈ` lifting `sSupHom.dual`.
- `PaperLib.sSupHom.top_bool_eq_id`, `PaperLib.sInfHom.bot_bool_eq_id`: identification of `⊤ : sSupHom Bool Bool` and `⊥ : sInfHom Bool Bool` with the respective identity morphisms.
- `PaperLib.sSupHom.fstDiagBoolProd`, `PaperLib.sSupHom.sndDiagBoolProd`, `PaperLib.sSupHom.fstDiagBoolProd_inf_sndDiagBoolProd`, `PaperLib.sSupHom.fstDiagBoolProd_inf_sndDiagBoolProd_apply_true_true`, `PaperLib.sSupHom.fstDiagBoolProd_inf_sndDiagBoolProd_lt_pointwise`: concrete morphisms on `Bool × Bool` whose meet in `sSupHom` evaluates to `⊥` at `(true, true)`, strictly below their pointwise meet `(true, true)`.

**Literature-linked results**

- *theorem, close match* — Proves pointwise evaluation of joins in sSupHom and meets in sInfHom, universal properties of non-pointwise meets/joins, and exhibits a concrete Bool × Bool witness showing infima in sSupHom are strictly smaller than pointwise meets. (5 declarations; Gierz, Hofmann, Keimel et al. 1980)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Cone-Preserving Maps on Preorders and Posets

`PaperLib.Order.Hom.ConePreserving.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/ConePreserving/Basic.lean) · 43 public theorems · 3 definitions · 554 lines

This module develops the foundational theory of upper-cone-preserving maps and their strict and strong variants between types equipped with `≤`, preorders, and partial orders, proved under standard Lean axioms:

1. **Core predicates and hierarchy (`PaperLib.Order.IsUpperConePreserving`, `PaperLib.Order.IsStrictlyUpperConePreserving`, `PaperLib.Order.IsStronglyUpperConePreserving`)**: a map `f : P → Q` is *upper cone preserving* if `f '' upperBounds {x, y} = upperBounds {f x, f y}` for all `x, y : P`; *strictly upper cone preserving* if this holds whenever `x ≠ y`; and *strongly upper cone preserving* if this holds whenever `f x ≠ f y`. We establish the implication hierarchy, identity, composition, and order isomorphism invariance.
2. **Order-theoretic characterizations and rigidity**: monotone maps map cones into cones (`PaperLib.Order.Monotone.image_upperBounds_subset`, `PaperLib.Order.Monotone.image_lowerBounds_subset`, `PaperLib.Order.Monotone.image_upperBounds_pair_subset`, `PaperLib.Order.Monotone.image_lowerBounds_pair_subset`, `PaperLib.Order.monotone_iff_image_Ici_subset`, `PaperLib.Order.monotone_iff_image_Iic_subset`); every strongly, strictly, or full upper cone preserving map is monotone (`PaperLib.Order.IsStronglyUpperConePreserving.monotone`, `PaperLib.Order.IsStrictlyUpperConePreserving.monotone`, `PaperLib.Order.IsUpperConePreserving.monotone`), and upper cone preserving maps preserve upper sets (`PaperLib.Order.IsUpperConePreserving.image_isUpperSet`). A constant map `Function.const P a` from a nonempty preorder `P` to a partial order `Q` is upper cone preserving iff `P` is upward directed and `a` is maximal in `Q` (`PaperLib.Order.isUpperConePreserving_const_iff_of_nonempty`, specialized to self-maps in `PaperLib.Order.isUpperConePreserving_const_iff`), forcing any preorder in which every monotone self-map preserves upper cones to be a subsingleton (`PaperLib.Order.Subsingleton.of_forall_monotone_isUpperConePreserving`) and, when nonempty, of cardinality `1` (`PaperLib.Order.Nat.card_eq_one_of_forall_monotone_isUpperConePreserving`). Conversely, injective maps preserving principal upper cones are upper cone preserving (`PaperLib.Order.isUpperConePreserving_of_injective_image_Ici`).
3. **Concrete separation witnesses**: witnesses on `Bool`, `ℕ`, and `Fin 3` separating `Monotone`, `StrictMono`, `PaperLib.Order.IsStronglyUpperConePreserving`, `PaperLib.Order.IsStrictlyUpperConePreserving`, and `PaperLib.Order.IsUpperConePreserving`.

**Main definitions**

- `PaperLib.Order.IsUpperConePreserving`: maps preserving all binary upper cones `upperBounds {x, y}`.
- `PaperLib.Order.IsStrictlyUpperConePreserving`: maps preserving binary upper cones of distinct pairs `x ≠ y`.
- `PaperLib.Order.IsStronglyUpperConePreserving`: maps preserving binary upper cones of pairs with `f x ≠ f y`.

**Main results**

- `PaperLib.Order.isUpperConePreserving_def`, `PaperLib.Order.isUpperConePreserving_iff`, `PaperLib.Order.isStrictlyUpperConePreserving_def`, `PaperLib.Order.isStrictlyUpperConePreserving_iff`, `PaperLib.Order.isStronglyUpperConePreserving_def`, `PaperLib.Order.isStronglyUpperConePreserving_iff`: definitional and characterization lemmas.
- `PaperLib.Order.IsUpperConePreserving.image_upperBounds_pair`, `PaperLib.Order.IsStrictlyUpperConePreserving.image_upperBounds_pair`, `PaperLib.Order.IsStronglyUpperConePreserving.image_upperBounds_pair`, `PaperLib.Order.IsUpperConePreserving.image_Ici`, `PaperLib.Order.IsUpperConePreserving.isStrictlyUpperConePreserving`, `PaperLib.Order.IsStrictlyUpperConePreserving.isStronglyUpperConePreserving`, `PaperLib.Order.IsUpperConePreserving.isStronglyUpperConePreserving`, `PaperLib.Order.isStronglyUpperConePreserving_const`, `PaperLib.Order.isUpperConePreserving_id`, `PaperLib.Order.IsUpperConePreserving.comp`, `PaperLib.Order.IsStronglyUpperConePreserving.comp`, `PaperLib.Order.OrderIso.isUpperConePreserving`: structural API and hierarchy.
- `PaperLib.Order.Monotone.image_upperBounds_subset`, `PaperLib.Order.Monotone.image_lowerBounds_subset`, `PaperLib.Order.Monotone.image_upperBounds_pair_subset`, `PaperLib.Order.Monotone.image_lowerBounds_pair_subset`, `PaperLib.Order.monotone_iff_image_Ici_subset`, `PaperLib.Order.monotone_iff_image_Iic_subset`, `PaperLib.Order.IsStronglyUpperConePreserving.monotone`, `PaperLib.Order.IsStrictlyUpperConePreserving.monotone`, `PaperLib.Order.IsUpperConePreserving.monotone`, `PaperLib.Order.IsUpperConePreserving.image_isUpperSet`, `PaperLib.Order.isUpperConePreserving_const_iff_of_nonempty`, `PaperLib.Order.isUpperConePreserving_const_iff`, `PaperLib.Order.Subsingleton.of_forall_monotone_isUpperConePreserving`, `PaperLib.Order.Nat.card_eq_one_of_forall_monotone_isUpperConePreserving`, `PaperLib.Order.isUpperConePreserving_of_injective_image_Ici`: preorder and partial-order characterizations.
- `PaperLib.Order.isUpperConePreserving_const_bool_true`, `PaperLib.Order.not_isUpperConePreserving_const_bool_false`, `PaperLib.Order.exists_monotone_not_isUpperConePreserving_bool`, `PaperLib.Order.strictMono_two_mul_nat`, `PaperLib.Order.not_isStronglyUpperConePreserving_two_mul_nat`, `PaperLib.Order.exists_strictMono_not_isStronglyUpperConePreserving_nat`, `PaperLib.Order.isStronglyUpperConePreserving_const_bool_false`, `PaperLib.Order.not_isStrictlyUpperConePreserving_const_bool_false`, `PaperLib.Order.isStrictlyUpperConePreserving_fin3_collapse`, `PaperLib.Order.not_isUpperConePreserving_fin3_collapse`: non-vacuity and separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Chajda-Langer's implication hierarchy, composition closure, upper-set image transport, monotonicity of upper-cone-preserving maps, and singleton rigidity of posets whose monotone endomorphisms are all upper-cone-preserving. (13 declarations; Chajda & Länger 2022)

**Sources**: [Chajda & Länger 2022](https://doi.org/10.21136/mb.2022.0026-21), *Monotone and cone preserving mappings on posets*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Schröder 2003](https://doi.org/10.1007/978-1-4612-0053-6), *Ordered Sets*


### Strongly Monotone Mappings and $S$-Equivalence Quotients of Posets

`PaperLib.Order.Hom.ConePreserving.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/ConePreserving/Quotient.lean) · 45 public theorems · 9 definitions · 650 lines

This module develops strongly monotone mappings between ordered sets (`PaperLib.Order.IsStronglyMonotone`), Chajda–Länger $S$-equivalences (`PaperLib.Order.IsSEquivalence`), and the induced quotient poset `PaperLib.Order.SEquivQuotient Θ`, all proved under standard Lean axioms:

1. **Strongly monotone mappings**: `PaperLib.Order.IsStronglyMonotone f` requires `f : P → Q` to preserve `≤` and lift codomain inequalities `f a ≤ f b` to representative inequalities `a' ≤ b'` in the fibers of `f a` and `f b`.
2. **$S$-equivalences and kernel theorem**: `PaperLib.Order.IsSEquivalence Θ` packages the two relational compatibility laws (`trans_rel` and `antisymm_rel`) ensuring that the one-step fiber order on `P / Θ` is transitive and antisymmetric. For any strongly monotone map `f : P → Q` between posets, `PaperLib.Order.IsStronglyMonotone.isSEquivalence_ker` proves that `Setoid.ker f` is an $S$-equivalence.
3. **Quotient poset, universal property, and bridge to `Quotient Θ`**: `PaperLib.Order.SEquivQuotient Θ` wraps `Quotient Θ` with projection `PaperLib.Order.SEquivQuotient.mk Θ`, one-step lifted order `PaperLib.Order.SEquivQuotient.instLE`, partial order `PaperLib.Order.SEquivQuotient.instPartialOrder`, strong monotonicity of the canonical projection (`PaperLib.Order.SEquivQuotient.stronglyMonotone_mk`), minimality of the quotient order (`PaperLib.Order.SEquivQuotient.le_of_monotone_mk`), universal descending maps (`PaperLib.Order.SEquivQuotient.lift`, `PaperLib.Order.SEquivQuotient.monotone_lift`, `PaperLib.Order.SEquivQuotient.liftOrderHom`), and an explicit order isomorphism `PaperLib.Order.SEquivQuotient.orderIsoQuotient` identifying `PaperLib.Order.SEquivQuotient Θ` with Mathlib's quotient preorder `Quotient Θ`.
4. **Concrete separation witnesses**: positive and negative finite witnesses on `Bool × Bool` and `Fin 3` separating monotonicity from strong monotonicity and general equivalence relations from $S$-equivalences.

**Main definitions**

- `PaperLib.Order.IsStronglyMonotone`: order-preserving maps whose codomain inequalities lift to fibers.
- `PaperLib.Order.IsSEquivalence`: Chajda–Länger $S$-equivalences on an ordered set.
- `PaperLib.Order.SEquivQuotient`: the quotient carrier `Quotient Θ` equipped with the one-step lifted relation `PaperLib.Order.SEquivQuotient.instLE`, canonical projection `PaperLib.Order.SEquivQuotient.mk` (and `PaperLib.Order.SEquivQuotient.mkOrderHom`), partial order `PaperLib.Order.SEquivQuotient.instPartialOrder`, universal quotient map `PaperLib.Order.SEquivQuotient.lift` (and `PaperLib.Order.SEquivQuotient.liftOrderHom`), and order isomorphism `PaperLib.Order.SEquivQuotient.orderIsoQuotient`.
- `PaperLib.Order.collapseZeroTwoSetoid`: equivalence relation on `Fin 3` collapsing `{0, 2}`.

**Main results**

- `PaperLib.Order.isStronglyMonotone_id`, `PaperLib.Order.OrderIso.isStronglyMonotone`, `PaperLib.Order.isStronglyMonotone_prodFst`: strong monotonicity of the identity map, order isomorphisms, and the first product projection.
- `PaperLib.Order.IsStronglyMonotone.isSEquivalence_ker`, `PaperLib.Order.isSEquivalence_ker_prodFst`: the kernel of every strongly monotone map into a poset (in particular `Prod.fst : P × Q → P`) is an $S$-equivalence.
- `PaperLib.Order.SEquivQuotient.stronglyMonotone_mk`, `PaperLib.Order.SEquivQuotient.ker_mk`, `PaperLib.Order.SEquivQuotient.le_of_monotone_mk`, `PaperLib.Order.SEquivQuotient.lift_mk`, `PaperLib.Order.SEquivQuotient.lift_unique`, `PaperLib.Order.SEquivQuotient.lift_map_le`, `PaperLib.Order.SEquivQuotient.monotone_lift`, `PaperLib.Order.SEquivQuotient.liftOrderHom_unique`: strong monotonicity and kernel of the canonical projection, minimality of the quotient order, and the universal property of `PaperLib.Order.SEquivQuotient Θ`.
- `PaperLib.Order.IsSEquivalence.quotient_mk_le_mk_iff`, `PaperLib.Order.isAntisymm_quotient_of_isSEquivalence`: for an $S$-equivalence `Θ` on a preorder, Mathlib's transitive-closure quotient preorder `Quotient Θ` agrees with the one-step lifted order and is antisymmetric.
- `PaperLib.Order.isStronglyMonotone_prodFst_bool`, `PaperLib.Order.isSEquivalence_ker_prodFst_bool`, `PaperLib.Order.exists_monotone_not_isStronglyMonotone`, `PaperLib.Order.not_isSEquivalence_collapseZeroTwoSetoid`: concrete positive and negative separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Chajda-Langer's theorems that the kernel of every strongly monotone map is an S-equivalence and that every S-equivalence induces a quotient poset whose canonical projection is strongly monotone, with minimal quotient order and universal property. (9 declarations; Chajda & Länger 2022)

**Sources**: [Chajda & Länger 2022](https://doi.org/10.21136/mb.2022.0026-21), *Monotone and cone preserving mappings on posets*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Schröder 2003](https://doi.org/10.1007/978-1-4612-0053-6), *Ordered Sets*


### Berrone's Theorem, Directly Decomposable Maps, Chain Criteria, and Ordinal Sums

`PaperLib.Order.Hom.ConePreserving.Semilattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/ConePreserving/Semilattice.lean) · 41 public theorems · 4 definitions · 831 lines

This module develops semilattice, lattice, chain, descending-chain-condition, and ordinal-sum theorems for monotone, strictly monotone, and upper-cone-preserving mappings, proved under standard Lean axioms:

1. **Berrone's characterization of chains**: every monotone map from a linear order into a join- or meet-semilattice preserves joins or meets (`PaperLib.Order.Monotone.map_sup_of_linearOrder`, `PaperLib.Order.Monotone.map_inf_of_linearOrder`); conversely, a join-semilattice, meet-semilattice, or lattice is a chain (`Std.Total (· ≤ ·)`) if and only if every monotone endomap is a semilattice or lattice homomorphism (`PaperLib.Order.stdTotal_iff_forall_monotone_sup_eq`, `PaperLib.Order.stdTotal_iff_forall_monotone_supHom`, `PaperLib.Order.stdTotal_iff_forall_monotone_inf_eq`, `PaperLib.Order.stdTotal_iff_forall_monotone_infHom`, `PaperLib.Order.stdTotal_iff_forall_monotone_lattice_eq`, `PaperLib.Order.stdTotal_iff_forall_monotone_latticeHom`).
2. **Directly decomposable maps**: `PaperLib.Order.IsDirectlyDecomposable g` (`∃ g₁ g₂, Prod.map g₁ g₂ = g`) is characterized on nonempty product domains by coordinate projection constancy (`PaperLib.Order.isDirectlyDecomposable_iff_fst_snd_eq`), satisfies factorwise monotonicity on nonempty posets (`PaperLib.Order.IsDirectlyDecomposable.monotone_factors`), and forces every monotone directly decomposable map from a product of two chains into a product of two lattices to be a lattice homomorphism (`PaperLib.Order.IsDirectlyDecomposable.lattice_eq_of_monotone`, `PaperLib.Order.IsDirectlyDecomposable.toLatticeHom`, `PaperLib.Order.IsDirectlyDecomposable.exists_latticeHom_of_monotone`).
3. **Chain criteria and minimal-upper-bound / DCC obstructions**: monotone and strictly monotone maps between linear orders preserve all binary upper cones if and only if their range is an upper set (`PaperLib.Order.Monotone.isUpperConePreserving_iff_Ici_subset_range`, `PaperLib.Order.Monotone.isUpperConePreserving_iff_isUpperSet_range`, `PaperLib.Order.StrictMono.isUpperConePreserving_iff_isUpperSet_range`). On a partial order, any incomparable pair whose upper cone has a minimal element (`PaperLib.Order.exists_monotone_image_upperBounds_ne_of_minimal`), and hence any non-chain partial order with `WellFoundedLT` (`PaperLib.Order.exists_monotone_not_isStrictlyUpperConePreserving_of_wellFoundedLT`), admits a monotone endomap failing strict upper cone preservation.
4. **Ordinal sum of an antichain and a finite chain**: on `A ⊕ₗ C` where `A` is an antichain and `C` is a finite linear order, every strictly monotone endomap fixes `C` pointwise (`PaperLib.Order.StrictMono.sumLex_inr_eq_self`), maps `A` into `A` (`PaperLib.Order.StrictMono.sumLex_inl_mem_range_inl`), and is strongly upper cone preserving (`PaperLib.Order.StrictMono.isStronglyUpperConePreserving_sumLex`).
5. **Concrete witnesses and sharpness**: a monotone non-join-homomorphism on `Bool × Bool` (`PaperLib.Order.exists_monotone_not_sup_eq_bool_prod`), the nontrivial involutive swap on `Order.DiscreteAntichain (Fin 2) ⊕ₗ Fin 2` (`PaperLib.Order.swapFinTwoSumLex`, `PaperLib.Order.isStronglyUpperConePreserving_swap_finTwo_sumLex`), and sharpness witnesses (`PaperLib.Order.collapseFinTwoSumLex`, `PaperLib.Order.not_isStrictlyUpperConePreserving_collapseFinTwoSumLex`, `PaperLib.Order.exists_strictMono_not_isStronglyUpperConePreserving_empty_sumLex_nat`).

**Main definitions**

- `PaperLib.Order.IsDirectlyDecomposable`: predicate for maps between Cartesian products that factor as `Prod.map g₁ g₂`.
- `PaperLib.Order.IsDirectlyDecomposable.toLatticeHom`: bundled `LatticeHom` induced by a monotone directly decomposable map from a product of two chains into a product of two lattices.
- `PaperLib.Order.swapFinTwoSumLex`: involutive swap on the antichain summand of `Order.DiscreteAntichain (Fin 2) ⊕ₗ Fin 2`.
- `PaperLib.Order.collapseFinTwoSumLex`: non-injective collapse map on `Order.DiscreteAntichain (Fin 2) ⊕ₗ Fin 1`.

**Main results**

- `PaperLib.Order.Monotone.map_sup_of_linearOrder`, `PaperLib.Order.stdTotal_iff_forall_monotone_sup_eq`, `PaperLib.Order.stdTotal_iff_forall_monotone_supHom`, `PaperLib.Order.Monotone.map_inf_of_linearOrder`, `PaperLib.Order.stdTotal_iff_forall_monotone_inf_eq`, `PaperLib.Order.stdTotal_iff_forall_monotone_infHom`, `PaperLib.Order.stdTotal_iff_forall_monotone_lattice_eq`, `PaperLib.Order.stdTotal_iff_forall_monotone_latticeHom`
- `PaperLib.Order.isDirectlyDecomposable_def`, `PaperLib.Order.isDirectlyDecomposable_iff`, `PaperLib.Order.isDirectlyDecomposable_prodMap`, `PaperLib.Order.isDirectlyDecomposable_iff_fst_snd_eq`, `PaperLib.Order.IsDirectlyDecomposable.monotone_factors`, `PaperLib.Order.IsDirectlyDecomposable.monotone_prodMap_iff`, `PaperLib.Order.IsDirectlyDecomposable.lattice_eq_of_monotone`, `PaperLib.Order.IsDirectlyDecomposable.exists_latticeHom_of_monotone`
- `PaperLib.Order.Monotone.isUpperConePreserving_iff_Ici_subset_range`, `PaperLib.Order.Monotone.isUpperConePreserving_iff_isUpperSet_range`, `PaperLib.Order.StrictMono.isUpperConePreserving_iff_isUpperSet_range`, `PaperLib.Order.exists_monotone_image_upperBounds_ne_of_minimal`, `PaperLib.Order.exists_monotone_not_isStrictlyUpperConePreserving_of_wellFoundedLT`
- `PaperLib.Order.StrictMono.sumLex_inr_eq_self`, `PaperLib.Order.StrictMono.sumLex_inl_mem_range_inl`, `PaperLib.Order.StrictMono.isStronglyUpperConePreserving_sumLex`
- `PaperLib.Order.exists_monotone_not_sup_eq_bool_prod`, `PaperLib.Order.strictMono_swapFinTwoSumLex`, `PaperLib.Order.swapFinTwoSumLex_ne_id`, `PaperLib.Order.isStronglyUpperConePreserving_swap_finTwo_sumLex`, `PaperLib.Order.exists_strictMono_ne_id_isStronglyUpperConePreserving_finTwo_sumLex`, `PaperLib.Order.not_isStrictlyUpperConePreserving_collapseFinTwoSumLex`, `PaperLib.Order.exists_strictMono_not_isStronglyUpperConePreserving_empty_sumLex_nat`

**Literature-linked results**

- *theorem, exact match* — Proves Berrone's theorem characterizing chains as semilattices/lattices whose monotone endomorphisms are all homomorphisms, together with lattice homomorphism preservation for monotone directly decomposable maps on products of chains. (10 declarations; Berrone 2020; Chajda & Länger 2022)
- *theorem, exact match* — Proves Chajda-Langer's upper-set range criterion for upper-cone-preserving monotone maps on chains, DCC counterexamples to strict upper-cone preservation, and strong upper-cone preservation of strict-monotone endomorphisms of P +_lex N. (8 declarations; Chajda & Länger 2022)

**Sources**: [Chajda & Länger 2022](https://doi.org/10.21136/mb.2022.0026-21), *Monotone and cone preserving mappings on posets*; [Berrone 2020](https://doi.org/10.1007/s00010-020-00699-1), *The homomorphism equation on semilattices*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Lawvere 1969](https://doi.org/10.1007/bfb0083085), *Ordinal sums and equational doctrines*


### Discrete Order Topologies, Partial Integer Iteration, and Continuum-Many Discrete Orders

`PaperLib.Order.Hom.DiscreteFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/DiscreteFamily.lean) · 99 public theorems · 24 definitions · 1,429 lines

Flags: 1 formalization caveat

Develops discrete linear orders via order topologies, partial integer covering powers, condensation skeleta, and a continuum-sized family of pairwise non-isomorphic countable discrete endless linear orders.

**Main declarations**

- `Order.exists_covBy_of_lt`, `Order.exists_covBy_lt`, `DiscreteTopology.succOrder`, `DiscreteTopology.predOrder`, `Order.discreteTopology_iff_nonempty_predOrder_succOrder`, `Order.discreteTopology_iff_forall_covBy`: converse of `DiscreteTopology.of_predOrder_succOrder`.
- `Order.SuccPowRel`, `Order.SuccPowDom`, `Order.succPow`, `Order.SuccPowRel.unique`, `Order.succPowRel_zero`, `Order.succPowRel_one`, `Order.succPowRel_neg_one`, `Order.succPowRel_neg_iff`, `Order.succPowRel_add`, `Order.succPowRel_lt_iff`, `Order.succInt`, `OrderIso.succPowRel_iff`, `Order.finiteIntervalRel_univ_iff_exists_succPowRel`: partial integer covering iteration, `ℤ`-action, and finite-interval orbit equivalence.
- `Order.DiscreteSkeleton`, `Order.DiscreteSkeleton.mk`, `Order.DiscreteSkeleton.block`, `OrderIso.discreteSkeleton`, `Order.dBlockOf_univ_orderIso_int`, `Order.nonempty_orderIso_discreteSkeleton_prodLex_int`, `Order.discreteSkeletonProdLexInt`: condensation quotient, `ℤ`-block decomposition, and `L ×ₗ ℤ` skeleton recovery.
- `Order.IsLeftBlockAnchor`, `Order.CantorSkeleton`, `Order.CantorDiscreteOrder`, `Order.cantorDiscreteOrder_nonempty_orderIso_iff`, `Order.cardinalMk_nat_bool`, `Order.exists_continuum_countable_discrete_endless_linearOrder`: continuum family of pairwise non-isomorphic countable discrete endless linear orders.
- `Order.isEmpty_cantorDiscreteOrder_true_false_orderIso`, `Order.isEmpty_cantorDiscreteOrder_int_orderIso`, `Order.not_discreteTopology_rat`, `Order.exists_orderClosedTopology_discrete_no_covBy`, `Order.exists_succPowDom_and_not_succPowDom_finTwo`, `Order.not_exists_succPowRel_sumLex_int`: concrete non-isomorphism, non-tautology, and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Characterization of discrete order topologies on linear orders, finite-interval condensation skeleta (L ×ₗ ℤ), and continuum-many non-isomorphic countable discrete endless linear orders. (11 declarations; Rosenstein 1982)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*


### Fiber-Cascade Representations and Lower Galois Cascades

`PaperLib.Order.Hom.GaloisCascade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/GaloisCascade.lean) · 36 public theorems · 7 definitions · 692 lines

This module develops two structural decompositions for finite-chain valued order extensions (`Fin (D + 1)`) on an arbitrary preorder `P`:

1. **Fiber-cascade representation of `OrderHom.preorderRightKan`**: For `A : Set P` and `F : A → Fin (D + 1)`, `OrderHom.preorderRightKan A F p ≤ d.castSucc` holds if and only if `∃ a : A, p ≤ a.1 ∧ F a ≤ d.castSucc`, yielding an explicit cascade characterization of the level fibers `preorderRightKan A F p = d.castSucc` and `preorderRightKan A F p = Fin.last D` in terms of `lowerClosure` of the fibers of `F`. For any finite set `S : Set P`, `LowerSet.coe_lowerClosure_eq_maximals_of_finite` reduces `lowerClosure S` to `lowerClosure {x | Maximal (· ∈ S) x}`, yielding the maximal-element fiber cascade when `A` is finite.
2. **Lower Galois cascades (`OrderHom.galoisCascade`)**: Given a monotone family `g : Fin D →o P`, `OrderHom.galoisCascade g : P →o Fin (D + 1)` sends `p : P` to the least `d : Fin D` with `p ≤ g d` (via `d.castSucc`), or `Fin.last D` if none. While no untopped `GaloisConnection` between `P` and `Fin (D + 1)` can exist when `P` has no greatest element (`OrderHom.not_exists_galoisConnection_finSucc_of_noTop`), adjoining a top element via `OrderHom.withTopGaloisCascade g` and `OrderHom.withTopLiftCascade g` produces a genuine `GaloisConnection` (`OrderHom.galoisConnection_galoisCascade`).
3. **Cautious approximation theorem**: For `F : A → Fin (D + 1)` and monotone `g : Fin D →o P`, `(∀ a : A, galoisCascade g a.1 ≤ F a) ↔ ∀ (a : A) (d : Fin D), F a ≤ d.castSucc → a.1 ≤ g d`. Whenever `g d` is a least upper bound of `{x : P | ∃ hx : x ∈ A, F ⟨x, hx⟩ ≤ d.castSucc}` for every `d : Fin D`, `g` is automatically monotone, `galoisCascade` is a global lower approximation `∀ p : P, galoisCascade g p ≤ preorderRightKan A F p`, and `g` is pointwise least among all monotone `g'` satisfying `∀ a : A, galoisCascade g' a.1 ≤ F a`.
4. **Separation witnesses on `ℕ × ℕ`**: Explicit non-vacuity and sharpness witnesses showing failure of untopped Galois connections on `ℕ × ℕ`, failure of monotonicity and cautious approximation for exact-fiber LUBs, and a strict inequality `galoisCascade g p < preorderRightKan A F p` for downward-closed level-set LUBs.

**Main declarations**

- `OrderHom.preorderRightKan_le_castSucc_iff_exists`, `OrderHom.preorderRightKan_eq_castSucc_iff`, `OrderHom.preorderRightKan_eq_last_iff`, `LowerSet.lowerClosure_maximals_eq_of_finite`, `LowerSet.coe_lowerClosure_eq_maximals_of_finite`, `OrderHom.preorderRightKan_eq_castSucc_iff_maximals`, `OrderHom.preorderRightKan_eq_last_iff_maximals`.
- `OrderHom.galoisCascade`, `OrderHom.galoisCascade_def`, `OrderHom.galoisCascade_apply`, `OrderHom.galoisCascade_le_castSucc_iff`, `OrderHom.galoisCascade_eq_castSucc_iff`, `OrderHom.galoisCascade_eq_last_iff`.
- `OrderHom.withTopLiftCascade`, `OrderHom.withTopLiftCascade_def`, `OrderHom.withTopLiftCascade_castSucc`, `OrderHom.withTopLiftCascade_last`, `OrderHom.withTopGaloisCascade`, `OrderHom.withTopGaloisCascade_coe`, `OrderHom.withTopGaloisCascade_top`, `OrderHom.withTopGaloisCascade_eq_galoisCascade_comp`, `OrderHom.galoisCascade_le_iff_coe_le_withTopLiftCascade`, `OrderHom.galoisConnection_galoisCascade`, `OrderHom.galoisConnection_galoisCascade_comp`, `OrderHom.not_exists_galoisConnection_finSucc_of_noTop`.
- `OrderHom.forall_galoisCascade_le_iff`, `OrderHom.monotone_of_forall_isLUB_le_castSucc`, `OrderHom.galoisCascade_le_preorderRightKan_of_isLUB`, `OrderHom.le_of_isLUB_of_galoisCascade_le`, `OrderHom.cautious_approximation_of_isLUB`.
- `OrderHom.prodNatCascadeSupport`, `OrderHom.prodNatStaircase`, `OrderHom.prodNatFiberLub`, `OrderHom.prodNatPrefixLub`, `OrderHom.prodNat_not_exists_galoisConnection`, `OrderHom.prodNatFiberLub_isLUB`, `OrderHom.not_monotone_prodNatFiberLub`, `OrderHom.prodNatFiberLub_not_approx`, `OrderHom.prodNatPrefixLub_isLUB`, `OrderHom.galoisCascade_prodNatPrefixLub_lt_preorderRightKan`, `OrderHom.galoisCascade_prodNatPrefixLub_eq_last`.

**Literature-linked results**

- *theorem, broader than source* — Fiber-cascade representation of finite-chain preorder right Kan extensions, lower Galois cascades, top-element obstructions, and cautious approximation. (9 declarations; Erne, Koslowski, Melton & Strecker 1993)

**Sources**: [Erne, Koslowski, Melton & Strecker 1993](https://doi.org/10.1111/j.1749-6632.1993.tb52513.x), *A Primer on Galois Connections*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Interval Restrictions of Order Isomorphisms

`PaperLib.Order.Hom.Interval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/Interval.lean) · 86 public theorems · 13 definitions · 829 lines

This module completes the evaluation, functoriality, order-duality, and lexicographic ray-split naturality API for interval restrictions of order isomorphisms `e : α ≃o β`:

1. **Closed-ray and closed-interval evaluation (`[Lattice α] [Lattice β]`)**: supplies the `@[simp, grind =]` coercion evaluation lemmas `OrderIso.Ici_apply_coe`, `OrderIso.Ici_symm_apply_coe`, `OrderIso.Icc_apply_coe`, and `OrderIso.Icc_symm_apply_coe` complementing `TauCeti.Order.Hom.Set` (`OrderIso.Iic_apply_coe`, `OrderIso.Iic_symm_apply_coe`), together with reflexivity, transitivity, and symmetry laws for `Iic`, `Ici`, and `Icc` and lattice-compatibility bridges `OrderIso.IicPreorder_eq_Iic`, `OrderIso.IciPreorder_eq_Ici`, and `OrderIso.IccPreorder_eq_Icc`.
2. **Preorder-general restrictions (`[Preorder α] [Preorder β]`)**: constructs all eight restricted order isomorphisms `OrderIso.IicPreorder`, `OrderIso.IciPreorder`, `OrderIso.IccPreorder`, `OrderIso.Iio`, `OrderIso.Ioi`, `OrderIso.Ioo`, `OrderIso.Ico`, and `OrderIso.Ioc` without lattice hypotheses, with `@[simp, grind =]` coercion evaluation lemmas and full `refl` / `trans` / `symm` functoriality.
3. **Order-duality exchanges (`[Preorder α] [Preorder β]`)**: constructs canonical interval-duality order isomorphisms `OrderIso.IioToDual`, `OrderIso.IoiToDual`, `OrderIso.IooToDual`, `OrderIso.IcoToDual`, and `OrderIso.IocToDual` and proves exact conjugation identities relating `e.dual.Iio` with `(e.Ioi a).dual`, `e.dual.Ioi` with `(e.Iio a).dual`, `e.dual.Ioo` with `(e.Ioo b a).dual`, `e.dual.Ico` with `(e.Ioc b a).dual`, and `e.dual.Ioc` with `(e.Ico b a).dual`.
4. **Lexicographic ray-split naturality (`[LinearOrder α] [LinearOrder β]`)**: proves pointwise and bundled naturality of `OrderIso.sumLexIioIci` and `OrderIso.sumLexIicIoi` with respect to `(e.Iio a).sumLexCongr (e.Ici a)` and `(e.Iic a).sumLexCongr (e.Ioi a)`, together with nonemptiness and non-identity integer translation witnesses.

**Main declarations**

- `OrderIso.Ici_apply_coe`, `OrderIso.Ici_symm_apply_coe`, `OrderIso.Icc_apply_coe`, `OrderIso.Icc_symm_apply_coe`: `@[simp, grind =]` evaluation rules for `OrderIso.Ici` and `OrderIso.Icc`.
- `OrderIso.Iic_refl`, `OrderIso.Ici_refl`, `OrderIso.Icc_refl`, `OrderIso.Iic_trans`, `OrderIso.Ici_trans`, `OrderIso.Icc_trans`, `OrderIso.Iic_symm`, `OrderIso.Ici_symm`, `OrderIso.Icc_symm`: functoriality for closed-interval restrictions on lattices.
- `OrderIso.IicPreorder`, `OrderIso.IciPreorder`, `OrderIso.IccPreorder`, `OrderIso.IicPreorder_apply_coe`, `OrderIso.IicPreorder_symm_apply_coe`, `OrderIso.IciPreorder_apply_coe`, `OrderIso.IciPreorder_symm_apply_coe`, `OrderIso.IccPreorder_apply_coe`, `OrderIso.IccPreorder_symm_apply_coe`, `OrderIso.IicPreorder_refl`, `OrderIso.IciPreorder_refl`, `OrderIso.IccPreorder_refl`, `OrderIso.IicPreorder_trans`, `OrderIso.IciPreorder_trans`, `OrderIso.IccPreorder_trans`, `OrderIso.IicPreorder_symm`, `OrderIso.IciPreorder_symm`, `OrderIso.IccPreorder_symm`, `OrderIso.IicPreorder_eq_Iic`, `OrderIso.IciPreorder_eq_Ici`, `OrderIso.IccPreorder_eq_Icc`: preorder-general closed-ray and closed-interval restrictions, functoriality, and lattice bridges.
- `OrderIso.Iio`, `OrderIso.Ioi`, `OrderIso.Ioo`, `OrderIso.Ico`, `OrderIso.Ioc`: restrictions of `e : α ≃o β` to strict rays and open or half-open bounded intervals in preorders.
- `OrderIso.Iio_refl`, `OrderIso.Ioi_refl`, `OrderIso.Ioo_refl`, `OrderIso.Ico_refl`, `OrderIso.Ioc_refl`, `OrderIso.Iio_trans`, `OrderIso.Ioi_trans`, `OrderIso.Ioo_trans`, `OrderIso.Ico_trans`, `OrderIso.Ioc_trans`, `OrderIso.Iio_symm`, `OrderIso.Ioi_symm`, `OrderIso.Ioo_symm`, `OrderIso.Ico_symm`, `OrderIso.Ioc_symm`: functoriality for strict-ray and open/half-open interval restrictions.
- `OrderIso.IioToDual`, `OrderIso.IoiToDual`, `OrderIso.IooToDual`, `OrderIso.IcoToDual`, `OrderIso.IocToDual`, `OrderIso.dual_Iio`, `OrderIso.dual_Ioi`, `OrderIso.dual_Ioo`, `OrderIso.dual_Ico`, `OrderIso.dual_Ioc`: order-duality isomorphisms and conjugation laws.
- `OrderIso.sumLexIioIci_sumLexCongr_apply`, `OrderIso.sumLexCongr_trans_sumLexIioIci`, `OrderIso.sumLexIioIci_symm_trans_sumLexCongr_trans`, `OrderIso.sumLexIicIoi_sumLexCongr_apply`, `OrderIso.sumLexCongr_trans_sumLexIicIoi`, `OrderIso.sumLexIicIoi_symm_trans_sumLexCongr_trans`: naturality of lexicographic ray splits.
- `OrderIso.instNontrivialIntIcoZeroThree`, `OrderIso.instNontrivialIntIooZeroFour`, `OrderIso.nonempty_int_Iio`, `OrderIso.nonempty_int_Ioi`, `OrderIso.nonempty_int_Ico`, `OrderIso.nonempty_int_Ioc`, `OrderIso.addRight_Iio_apply_coe_ne`, `OrderIso.addRight_Ioi_apply_coe_ne`, `OrderIso.addRight_Ico_apply_coe_ne`, `OrderIso.addRight_Ioc_apply_coe_ne`, `OrderIso.exists_int_Ico_apply_ne`: `[Nontrivial]`, nonemptiness, and non-identity integer translation witnesses on `ℤ`.

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*


### Order-Preserving Fibers, Lexicographic Decompositions, and Finite Fiber Rigidity

`PaperLib.Order.Hom.LexicographicFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/LexicographicFiber.lean) · 41 public theorems · 14 definitions · 725 lines

This module develops the order-theoretic structure of fibers of bundled monotone maps `φ : S →o T`, canonical lexicographic fiber decompositions over partially ordered targets, and finite fiber-cardinality rigidity:

1. **Equal-cardinality chain isomorphism (`OrderIso.nonempty_iff_natCard_eq`)**: two finite linear orders are order-isomorphic if and only if their `Nat.card`s agree, complementing Mathlib's well-founded rigidity instances `OrderIso.subsingleton_of_wellFoundedLT` and `OrderIso.unique_of_wellFoundedLT`.
2. **Order-preserving fibers and convexity (`OrderHom.fiber`, `OrderHom.fiberEmb`)**: subtype fibers `{s : S // φ s = t}` with their canonical subtype order embeddings, singleton fibers of `OrderHom.id` and coerced `OrderIso`s (`OrderHom.instUniqueFiberId`, `OrderHom.uniqueFiberOfOrderIso`), order-connectedness of fibers over partially ordered targets (`OrderHom.ordConnected_preimage_singleton`, `OrderHom.ordConnected_setOf_apply_eq`), and commuting-square congruence of fibers (`OrderHom.fiberCongrOrderIso`).
3. **Canonical lexicographic fiber decompositions (`OrderHom.fiberSigmaOrderIso`, `OrderHom.compFiberOrderIso`)**: for `[LinearOrder S] [PartialOrder T]`, `S` is canonically order-isomorphic to `Σₗ t : T, φ.fiber t` compatibly with `OrderHom.sigmaLexFst`; for composable monotone maps across `[LinearOrder S] [PartialOrder T] [Preorder W]`, `(ψ.comp φ).fiber w ≃o Σₗ t : ψ.fiber w, φ.fiber t.1`; together with explicit fiber identifications for `OrderHom.sumLexMap`, `OrderHom.sigmaLexMap`, and `OrderHom.sigmaLexFst`.
4. **Finite fiber-cardinality rigidity (`OrderHom.eq_iff_forall_natCard_fiber_eq`)**: two monotone maps from a finite linear order into a partial order are equal if and only if all of their fibers have equal `Nat.card`.
5. **Sharpness and non-vacuity witnesses**: indiscrete-preorder counterexamples showing sharpness of `[PartialOrder T]` in both fiber convexity and `fiberSigmaOrderIso`, a `Bool × Bool` counterexample showing sharpness of `[LinearOrder S]` in `fiberSigmaOrderIso`, an infinite-chain shift counterexample on `ℤ →o Bool` showing sharpness of `[Finite S]` in fiber rigidity even up to fiberwise order isomorphism, and a positive multi-element fiber witness on `Fin 4 →o Fin 2`.

**Main declarations**

- `OrderIso.nonempty_iff_natCard_eq`: equal-cardinality criterion for `Nonempty (L₁ ≃o L₂)` on finite linear orders.
- `OrderHom.fiber`, `OrderHom.fiberEmb`: order-preserving fiber `{s : S // φ s = t}` and its canonical `OrderEmbedding` into `S`.
- `OrderHom.instUniqueFiberId`, `OrderHom.uniqueFiberOfOrderIso`: `Unique` structures on fibers of identity maps and order isomorphisms.
- `OrderHom.ordConnected_preimage_singleton`, `OrderHom.ordConnected_setOf_apply_eq`: order-connectedness of fibers over partially ordered targets.
- `OrderHom.fiberCongrOrderIso`: order isomorphism between fibers across a commuting square of order isomorphisms.
- `OrderHom.fiberSigmaOrderIso`, `OrderHom.compFiberOrderIso`: canonical lexicographic fiber decompositions of a linear order over a poset and along compositions.
- `OrderHom.sumLexMapInlFiberOrderIso`, `OrderHom.sumLexMapInrFiberOrderIso`, `OrderHom.sigmaLexMapFiberOrderIso`, `OrderHom.sigmaLexFstFiberOrderIso`: fiber order isomorphisms for binary and indexed lexicographic sum maps and first projection.
- `OrderHom.eq_iff_forall_natCard_fiber_eq`: finite fiber-cardinality rigidity for `S →o T`.
- `OrderHom.exists_preorder_orderHom_not_ordConnected_fiber`, `OrderHom.isEmpty_boolProd_fiberSigmaOrderIso`, `OrderHom.exists_preorder_isEmpty_finTwo_fiberSigmaOrderIso`, `OrderHom.intStepZero`, `OrderHom.intStepOne`, `OrderHom.intStepFiberOrderIso`, `OrderHom.exists_ne_orderHom_int_bool_forall_fiber_orderIso`, `OrderHom.finFourDivTwo`, `OrderHom.exists_finFour_lt_fiberSigmaOrderIso_fst_eq`: sharpness and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Canonical lexicographic fiber decomposition S ≃o Σₗ t : T, φ⁻¹(t) for monotone maps from linear orders and iterated fiber compositions. (7 declarations; Rosenstein 1982)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*


### Induced Subposet Pattern Avoidance and Rank-Two Boolean Algebras

`PaperLib.Order.Hom.PatternAvoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/PatternAvoidance.lean) · 107 public theorems · 12 definitions · 775 lines

General order-theoretic API for induced subposet pattern containment and avoidance over arbitrary relational types `[LE Q] [LE P]`, specialized to the rank-2 Boolean algebra $B_2 = \mathrm{Finset}\,(\mathrm{Fin}\,2)$ and characterized via diamond quadruples in partial orders.

**Main declarations**

- `IsPosetPatternSubposet`, `HasPosetPattern`, `IsPosetPatternFree`: induced subposet pattern predicates over `[LE Q] [LE P]`.
- `OrderEmbedding.orderIsoImage`, `isPosetPatternSubposet_range_of_orderEmbedding`, `hasPosetPattern_iff_nonempty_orderEmbedding`, `isPosetPatternFree_iff_isEmpty_orderEmbedding`: equivalence between induced pattern subposets and order embeddings.
- `HasPosetPattern.refl`, `HasPosetPattern.trans`, `HasPosetPattern.of_orderEmbedding`, `IsPosetPatternFree.of_orderEmbedding`, `OrderEmbedding.isPosetPatternSubposet_image_iff`, `OrderIso.isPosetPatternSubposet_image_iff`, `OrderIso.isPosetPatternSubposet_left_iff`, `OrderIso.isPosetPatternSubposet_congr`, `OrderIso.hasPosetPattern_iff`, `OrderIso.hasPosetPattern_left_iff`, `OrderIso.hasPosetPattern_congr`, `OrderIso.isPosetPatternFree_iff`, `OrderIso.isPosetPatternFree_left_iff`, `OrderIso.isPosetPatternFree_congr`, `hasPosetPattern_subtype_iff`, `isPosetPatternFree_subtype_iff`: functoriality, isomorphism invariance, and subtype restrictions.
- `orderIsoFinsetFinTwoBoolProd`, `IsB2PatternSubposet`, `HasB2Pattern`, `IsB2FreePoset`, `hasB2Pattern_iff_nonempty_orderEmbedding_bool_prod`: rank-2 Boolean algebra $B_2$ API.
- `IsDiamondQuadruple`, `IsDiamondQuadruple.card_eq_four`, `IsDiamondQuadruple.toOrderEmbedding`, `IsDiamondQuadruple.orderIsoFinsetFinTwo`, `isB2PatternSubposet_iff_exists_isDiamondQuadruple`, `hasB2Pattern_iff_exists_isDiamondQuadruple`, `hasB2Pattern_subtype_iff_exists_isDiamondQuadruple`, `isB2FreePoset_iff_not_exists_isDiamondQuadruple`, `isB2FreePoset_orderDual_iff`.
- `isB2FreePoset_of_linearOrder`, `isB2FreePoset_of_isChain`, `isB2FreePoset_of_card_lt_four`, `isB2FreePoset_of_comparable_trans`, `isB2FreePoset_sigma_of_forall`, `isB2FreePoset_sigma_iff`.
- `hasB2Pattern_finset_fin_two`, `hasB2Pattern_bool_prod`, `isB2FreePoset_fin_four`, `exists_isDiamondQuadruple_finset_fin_two`, `isB2FreePoset_sigma_fin_two_fin_four`: concrete nontrivial witnesses and sharpness examples.

**Sources**: [Methuku & Pálvölgyi 2017](https://doi.org/10.1017/s0963548317000013), *Forbidden Hypermatrices Imply General Bounds on Induced Forbidden Subposet Problems*; [Griggs & Lu 2009](https://doi.org/10.1017/s096354830999037x), *On Families of Subsets With a Forbidden Subposet*; Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*


### Pointwise Right Kan Extensions on Preorders

`PaperLib.Order.Hom.RightKan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/RightKan.lean) · 20 public theorems · 5 definitions · 246 lines

This module develops monotone rectification and pointwise right Kan extensions of functions from a subset `A : Set P` of a preordered type `P` into a complete lattice `L`, together with the categorical bridge identifying this formula with Mathlib's `CategoryTheory.Functor.KanExtension`:

1. **Monotone rectification (`OrderHom.rectify`)**: given any function `F : A → L`, its monotone rectification `OrderHom.rectify A F : A →o L` sends `a' : A` to `⨅ a : {a : A // a'.1 ≤ a.1}, F a.1`. It is pointwise bounded by `F`, fixes every bundled monotone map `F : A →o L`, and is idempotent.
2. **Preorder right Kan extension (`OrderHom.preorderRightKan`)**: sends `p : P` to `⨅ a : {a : A // p ≤ a.1}, F a.1`. It is invariant under replacing `F` by `OrderHom.rectify A F`, agrees with `OrderHom.rectify A F` on `A`, and satisfies the right-Kan universal property `E ≤ preorderRightKan A F ↔ ∀ a : A, E a.1 ≤ F a` for all monotone `E : P →o L`.
3. **Categorical bridge**: when `F : A →o L` is monotone, viewing `ι := (OrderHom.Subtype.val (· ∈ A)).toFunctor : ↥A ⥤ P` and `F.toFunctor : ↥A ⥤ L` as functors between preorder categories, `OrderHom.preorderRightKanCounit A F` makes `(OrderHom.preorderRightKan A F).toFunctor` a pointwise right Kan extension of `F.toFunctor` along `ι` (hence a right Kan extension, witnessing `HasPointwiseRightKanExtension` and a canonical natural isomorphism `(OrderHom.preorderRightKan A F).toFunctor ≅ ι.pointwiseRightKanExtension F.toFunctor`).

**Main declarations**

- `OrderHom.rectify`, `OrderHom.rectify_def`, `OrderHom.rectify_apply`, `OrderHom.rectify_le`, `OrderHom.le_rectify_iff`, `OrderHom.le_rectify_of_monotone`, `OrderHom.rectify_eq_self`, `OrderHom.rectify_idempotent`.
- `OrderHom.preorderRightKan`, `OrderHom.preorderRightKan_def`, `OrderHom.preorderRightKan_apply`, `OrderHom.preorderRightKan_le_of_le`, `OrderHom.le_preorderRightKan_iff`, `OrderHom.preorderRightKan_rectify`, `OrderHom.preorderRightKan_eq_rectify_on`, `OrderHom.preorderRightKan_le_on`, `OrderHom.preorderRightKan_comp_subtype_val`, `OrderHom.hom_le_preorderRightKan_iff`, `OrderHom.hom_le_preorderRightKan_iff_comp_le`.
- `OrderHom.preorderRightKanCounit`, `OrderHom.preorderRightKanIsPointwiseRightKanExtension`, `OrderHom.preorderRightKan_isRightKanExtension`, `OrderHom.preorderRightKan_hasPointwiseRightKanExtension`, `OrderHom.preorderRightKanIsoPointwiseRightKanExtension`.

**Literature-linked results**

- *theorem, exact match* — Pointwise right Kan extensions along subset inclusions of preorders into complete lattices via the explicit infimum (end/limit) formula. (9 declarations; Mac Lane 1971)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*


### Disjoint and Indexed Lexicographic Dependent Sums

`PaperLib.Order.Hom.SigmaLex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/SigmaLex.lean) · 63 public theorems · 17 definitions · 955 lines

This module develops the order-isomorphism, order-embedding, and monotone-map theory of disjoint dependent sums `Σ a, β a` and indexed lexicographic (ordinal) dependent sums `Σₗ a, β a`:

1. **Order isomorphisms (`OrderIso`)**: fiber-family transport (`OrderIso.castFiber`), base-and-fiber congruences and inverse formulas for disjoint sums (`OrderIso.sigmaCongr`, `OrderIso.sigmaCongrRight`, `OrderIso.sigmaCongr_symm`) and indexed lexicographic sums (`OrderIso.sigmaLexCongr`, `OrderIso.sigmaLexCongr_symm`), associativity of nested lexicographic dependent sums (`OrderIso.sigmaLexAssoc`), bridges to binary lexicographic products and binary linear sums (`OrderIso.sigmaLexProdLex`, `OrderIso.boolSigmaLexSumLex`), and unit-index / unit-fiber collapses (`OrderIso.uniqueSigmaLex`, `OrderIso.sigmaLexUnique`).
2. **Order embeddings (`OrderEmbedding`)**: fiber inclusion `OrderEmbedding.sigmaLexMk` and base-and-fiber functoriality `OrderEmbedding.sigmaLexMap`.
3. **Order homomorphisms (`OrderHom`)**: fiberwise functoriality `OrderHom.sigmaLexMap`, first projection `OrderHom.sigmaLexFst`, universal descender `OrderHom.sigmaLexDesc`, uniqueness characterization `OrderHom.eq_sigmaLexDesc_iff`, and bundled universal order isomorphism `OrderHom.sigmaLexDescOrderIso`.
4. **Sharpness and non-vacuity witnesses**: an indiscrete-preorder counterexample showing that `[PartialOrder α]` in `OrderIso.sigmaLexUnique` cannot be weakened to `[Preorder α]` (`OrderIso.exists_preorder_nontrivial_isEmpty_sigmaLex_punit`), and an explicit nontrivial witness for `OrderHom.sigmaLexDesc` over `Fin 2` into `ℤ` (`OrderHom.finTwoBoolSigmaLexDesc_witness`).

**Main declarations**

- `OrderIso.castFiber`: transport of a fiber `β a₁` along an index equality `a₁ = a₂`.
- `OrderIso.sigmaCongr`, `OrderIso.sigmaCongr_symm`, `OrderIso.sigmaCongrRight`: congruences and morphism-level inverse identity for disjoint dependent sums.
- `OrderIso.sigmaLexCongr`, `OrderIso.sigmaLexCongr_symm`: base-and-fiber congruence and morphism-level inverse identity for indexed lexicographic sums `Σₗ a, β a`.
- `OrderIso.sigmaLexAssoc`: associativity of nested indexed lexicographic sums.
- `OrderIso.sigmaLexProdLex`: constant-fiber bridge `(Σₗ _ : α, β) ≃o α ×ₗ β`.
- `OrderIso.boolSigmaLexSumLex`: two-element index bridge `(Σₗ b : Bool, β b) ≃o β false ⊕ₗ β true`.
- `OrderIso.uniqueSigmaLex`, `OrderIso.sigmaLexUnique`: unit-index and unit-fiber collapses.
- `OrderEmbedding.sigmaLexMk`, `OrderEmbedding.sigmaLexMap`: fiber embedding and functorial map of order embeddings on `Σₗ`.
- `OrderHom.sigmaLexMap`, `OrderHom.sigmaLexFst`, `OrderHom.sigmaLexDesc`, `OrderHom.eq_sigmaLexDesc_iff`, `OrderHom.sigmaLexDescOrderIso`: fiberwise functoriality, first projection, universal monotone descender, uniqueness characterization, and bundled universal order isomorphism out of `Σₗ`.
- `OrderIso.exists_preorder_nontrivial_isEmpty_sigmaLex_punit`, `OrderHom.finTwoBoolSigmaLexDesc`, `OrderHom.finTwoBoolSigmaLexDesc_witness`: sharpness and non-vacuity witnesses on nontrivial carriers.

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*


### Binary Lexicographic Sums and Universal Copairings

`PaperLib.Order.Hom.SumLex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Hom/SumLex.lean) · 56 public theorems · 12 definitions · 654 lines

This module develops the morphism, summand-geometry, functoriality, and universal copairing theory of binary lexicographic (ordinal) sums `α ⊕ₗ β`:

- **Summand order embeddings and range geometry** (`OrderEmbedding.sumLexInl`, `OrderEmbedding.sumLexInr`, `OrderEmbedding.isLowerSet_range_sumLexInl`, `OrderEmbedding.isUpperSet_range_sumLexInr`, `OrderEmbedding.disjoint_range_sumLexInl_range_sumLexInr`, `OrderEmbedding.range_sumLexInl_union_range_sumLexInr`, `OrderEmbedding.sumLexMap`): canonical order embeddings of the left and right summands into `α ⊕ₗ β`, partition of `α ⊕ₗ β` into a lower set and a disjoint upper set, and functoriality on order embeddings.
- **Unbundled copairing monotonicity criterion** (`Sum.Lex.monotone_sumElim_ofLex_iff`): an arbitrary copairing `x ↦ Sum.elim f₁ f₂ (ofLex x)` out of `S₁ ⊕ₗ S₂` is monotone if and only if `f₁` is monotone, `f₂` is monotone, and `∀ s₁ s₂, f₁ s₁ ≤ f₂ s₂`.
- **Bundled monotone maps and functoriality** (`OrderHom.sumLexInl`, `OrderHom.sumLexInr`, `OrderHom.sumLexMap`): canonical monotone inclusions, binary functoriality `sumLexMap f g` with identity, composition, pointwise-monotonicity, injectivity, and surjectivity characterizations.
- **Universal copairing / descender and bundled order isomorphism** (`OrderHom.sumLexDesc`, `OrderHom.eq_sumLexDesc_iff`, `OrderHom.sumLexDescOrderIso`): universal monotone copairing out of `S₁ ⊕ₗ S₂` for pairs `(f₁, f₂)` satisfying `∀ s₁ s₂, f₁ s₁ ≤ f₂ s₂`, naturality on both sides, and the bundled order isomorphism between `(S₁ ⊕ₗ S₂) →o T` and ordered pairs of monotone maps.
- **Non-vacuity and sharpness witnesses** (`OrderHom.not_monotone_sumElim_id_int`, `OrderHom.exists_orderHom_int_not_monotone_sumElim`, `OrderHom.not_monotone_sumElim_const_finTwo`, `OrderHom.exists_orderHom_finTwo_not_monotone_sumElim`, `OrderHom.intMinZero`, `OrderHom.intMaxZero`, `OrderHom.surjective_sumLexDesc_intMinZero_intMaxZero`, `OrderHom.exists_nonconst_surjective_sumLexDesc_int`, `OrderHom.finTwoLowerToInt`, `OrderHom.finTwoUpperToInt`, `OrderHom.injective_sumLexDesc_finTwo_int`, `OrderHom.exists_nonconst_injective_sumLexDesc_finTwo_int`): sharpness of the cross-summand dominance hypothesis on both `ℤ` and `Fin 2`, a surjective copairing of non-constant bounded monotone maps `ℤ →o ℤ`, and an injective copairing of non-constant maps `Fin 2 →o ℤ`.

**Main declarations**

- `OrderEmbedding.sumLexInl`, `OrderEmbedding.sumLexInr`, `OrderEmbedding.sumLexMap`
- `OrderEmbedding.isLowerSet_range_sumLexInl`, `OrderEmbedding.isUpperSet_range_sumLexInr`, `OrderEmbedding.disjoint_range_sumLexInl_range_sumLexInr`, `OrderEmbedding.range_sumLexInl_union_range_sumLexInr`
- `Sum.Lex.monotone_sumElim_ofLex_iff`
- `OrderHom.sumLexInl`, `OrderHom.sumLexInr`, `OrderHom.sumLexMap`
- `OrderHom.sumLexDesc`, `OrderHom.eq_sumLexDesc_iff`, `OrderHom.sumLexDescOrderIso`
- `OrderHom.not_monotone_sumElim_id_int`, `OrderHom.not_monotone_sumElim_const_finTwo`, `OrderHom.intMinZero`, `OrderHom.intMaxZero`, `OrderHom.surjective_sumLexDesc_intMinZero_intMaxZero`, `OrderHom.exists_nonconst_surjective_sumLexDesc_int`, `OrderHom.injective_sumLexDesc_finTwo_int`, `OrderHom.exists_nonconst_injective_sumLexDesc_finTwo_int`

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*


