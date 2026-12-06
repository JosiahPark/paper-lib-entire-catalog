# Classification

Area `PaperLib.ModelTheory.Classification` of DeepMind's PaperLib: 10 modules, 412 public theorems, 102 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 62 | Partitioned Formulas, Parameter Types, and Order-Indiscernible Sequences |
| `Distal` | 17 | Distal Cut Indiscernibility, Cell-Decomposition Criterion, and Ordered Distality |
| `DistalCell` | 27 | Weak Distal Cell Decompositions and the Strong Erdős–Hajnal Property |
| `DistalHonestDef` | 7 | Strong Honest Definitions in Distal Structures |
| `DistalRegularity` | 14 | Distal Regularity, Strong Erdős–Hajnal Theorem, and Definable Group Products |
| `DistalTheory` | 47 | Multipartite Strong Erdős–Hajnal Relations, Distal Theories, and Definable Groups |
| `Forking` | 83 | Dividing, Forking, Global Invariant Types, and Coheirs |
| `Nip` | 60 | Shattering, VC-Dimension, NIP Formulas, and Keisler Measures |
| `Stability` | 56 | The Order Property, Binary Formula Trees, and Local Stability |
| `StrongOrderProperty` | 39 | Shelah's $n$-Strong Order Property ($\mathrm{SOP}_n$) and 4-Cycle Amalgamation |

### Partitioned Formulas, Parameter Types, and Order-Indiscernible Sequences

`PaperLib.ModelTheory.Classification.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Classification/Basic.lean) · 62 public theorems · 8 definitions · 971 lines

This module develops foundational model-theoretic infrastructure for classification theory on canonical `FirstOrder.Language` carriers:

- Partitioned formulas `φ : L.Formula (α ⊕ β)`, their parameter fibers `Formula.fiber`, variable-swap duals `Formula.opp`, Boolean algebra compatibility, and parameter definability over `A : Set M` (`Formula.definable_fiber_of_mem`, `Formula.definable_fiber`).
- Pointwise stabilizers `Equiv.FixesPointwise` of `L`-automorphisms, syntactic type equality `SameTupleTypeOver` over parameter sets (bridged to `Theory.typeOf` via `sameTupleTypeOver_iff_typeOf_eq`), partial elementary maps `IsPartialElementaryMap`, `κ`-saturation `IsTypeSaturated` (`IsTypeSaturated.realize_finite`), and strong `κ`-homogeneity `IsStronglyHomogeneous` (with the Galois orbit characterization `sameTupleTypeOver_iff_exists_equiv_of_range_lt`, `sameTupleTypeOver_iff_exists_equiv`, and `sameTupleTypeOver_iff_exists_equiv_of_finite`).
- Order-indiscernible sequences `IsIndiscernibleSeq`, parameter monotonicity, strictly monotone reindexing, automorphism equivariance, the constancy-or-injectivity dichotomy (`IsIndiscernibleSeq.const_or_injective`), pure-set indiscernibility of injective sequences in `Language.empty` (`isIndiscernibleSeq_empty_of_injective`), and `[Nontrivial]` separation witnesses on `ℤ`.

**Main declarations**

- `FirstOrder.Language.Formula.fiber`, `FirstOrder.Language.Formula.opp`: parameter fibers and opposite partitioned formulas.
- `FirstOrder.Language.Equiv.FixesPointwise`: pointwise parameter-set stabilizer predicate for `M ≃[L] M`.
- `FirstOrder.Language.SameTupleTypeOver`: syntactic type equality of tuples over `A : Set M`.
- `FirstOrder.Language.IsPartialElementaryMap`: partial elementary maps `D → N` for `D : Set M`.
- `FirstOrder.Language.IsTypeSaturated`, `FirstOrder.Language.IsTypeSaturated.realize_finite`: `κ`-saturation and finite-tuple realization.
- `FirstOrder.Language.IsStronglyHomogeneous`, `FirstOrder.Language.sameTupleTypeOver_iff_exists_equiv_of_range_lt`, `FirstOrder.Language.sameTupleTypeOver_iff_exists_equiv`: strong `κ`-homogeneity and Galois orbit characterization of syntactic types.
- `FirstOrder.Language.IsIndiscernibleSeq`, `FirstOrder.Language.IsIndiscernibleSeq.const_or_injective`, `FirstOrder.Language.isIndiscernibleSeq_empty_of_injective`: order-indiscernible sequences, dichotomy, and pure-set witnesses.

**Literature-linked results**

- *theorem, close match* — Order-indiscernible sequences over parameter sets, invariance under strictly monotone reindexing and A-fixing automorphisms, and the constancy-versus-injectivity dichotomy. (7 declarations; Tent & Ziegler 2012)

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Poizat 2000](https://doi.org/10.1007/978-1-4419-8622-1), *A Course in Model Theory*


### Distal Cut Indiscernibility, Cell-Decomposition Criterion, and Ordered Distality

`PaperLib.ModelTheory.Classification.Distal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Classification/Distal.lean) · 17 public theorems · 5 definitions · 997 lines

Simon's distality via indiscernible cut extensions (`distalCutEmbed`, `IsDistalIn`), the cell-decomposition criterion (`isDistalIn_of_forall_admitsWeakDistalDecompIn`), weak distal cell decompositions and the strong Erdős–Hajnal property for quantifier-free `Language.order`-formulas, distality of countable dense linear orders without endpoints (`isDistalIn_order_of_countable_dlo`), non-distality of infinite pure sets (`not_isDistalIn_empty_of_infinite`), and `[Nontrivial]` separation witnesses on `(ℚ, ≤)` and `(ℤ, ∅)`.

**Main declarations**

- `FirstOrder.Language.distalCutEmbed`, `FirstOrder.Language.strictMono_distalCutEmbed`, `FirstOrder.Language.IsDistalIn`: cut-avoiding inclusion and Simon's distality in `M`.
- `FirstOrder.Language.isDistalIn_of_forall_admitsWeakDistalDecompIn`: cell-decomposition criterion.
- `FirstOrder.Language.Formula.admitsWeakDistalDecompIn_of_isQF_order`, `FirstOrder.Language.Formula.exists_strong_erdos_hajnal_of_isQF_order`: quantifier-free order cell decompositions and strong Erdős–Hajnal property.
- `FirstOrder.Language.isDistalIn_order_of_countable_dlo`, `FirstOrder.Language.not_isDistalIn_empty_of_infinite`, `FirstOrder.Language.isDistalIn_order_rat`, `FirstOrder.Language.not_isDistalIn_empty_int`: DLO distality, pure-set non-distality, witnesses.

**Literature-linked results**

- *theorem, close match* — Weak distal cell-decomposition criterion implying distality of a structure, instantiated on quantifier-free order formulas. (3 declarations; Chernikov & Simon 2015)
- *theorem, close match* — Strong Erdős–Hajnal property for quantifier-free partitioned order formulas via weak distal cell decompositions. (1 declaration; Chernikov & Starchenko 2018)

**Sources**: [Simon 2013](https://doi.org/10.1016/j.apal.2012.10.015), *Distal and non-distal NIP theories*; [Chernikov & Simon 2015](https://doi.org/10.1090/s0002-9947-2015-06210-2), *Externally definable sets and dependent pairs II*; [Chernikov & Starchenko 2018](https://doi.org/10.4171/jems/816), *Regularity lemma for distal structures*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*


### Weak Distal Cell Decompositions and the Strong Erdős–Hajnal Property

`PaperLib.ModelTheory.Classification.DistalCell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Classification/DistalCell.lean) · 27 public theorems · 6 definitions · 808 lines

Flags: 1 formalization caveat

This module formalizes weak distal cell decompositions of partitioned first-order formulas `φ : L.Formula (α ⊕ β)` in an `L`-structure `M`, invariance under semantic equivalence, Boolean closure (`⊤`, `⊥`, `∼`, `⊓`, `⊔`, `imp`), the Chernikov–Starchenko polynomial-density strong Erdős–Hajnal theorem, failure of weak distal cell decomposability for equality over infinite pure sets in `Language.empty`, and `[Nontrivial]` positive and negative separation witnesses on `ℤ`.

**Main declarations**

- `FirstOrder.Language.Formula.IsWeakDistalDecompIn`, `FirstOrder.Language.Formula.AdmitsWeakDistalDecompIn`, `FirstOrder.Language.Formula.AdmitsWeakDistalDecompIn.congr`: weak distal cell decompositions in `M` and transfer across semantic equivalence.
- `FirstOrder.Language.Formula.admitsWeakDistalDecompIn_top`, `FirstOrder.Language.Formula.admitsWeakDistalDecompIn_bot`, `FirstOrder.Language.Formula.IsWeakDistalDecompIn.not`, `FirstOrder.Language.Formula.AdmitsWeakDistalDecompIn.not`, `FirstOrder.Language.Formula.AdmitsWeakDistalDecompIn.inf`, `FirstOrder.Language.Formula.AdmitsWeakDistalDecompIn.sup`, `FirstOrder.Language.Formula.AdmitsWeakDistalDecompIn.imp`: Boolean closure.
- `FirstOrder.Language.distalSampleSize`, `FirstOrder.Language.distalErdosHajnalDelta`, `FirstOrder.Language.Formula.IsWeakDistalDecompIn.strong_erdos_hajnal`, `FirstOrder.Language.Formula.AdmitsWeakDistalDecompIn.exists_strong_erdos_hajnal`: the Chernikov–Starchenko strong Erdős–Hajnal theorem.
- `FirstOrder.Language.Formula.not_admitsWeakDistalDecompIn_empty_eq_of_infinite`, `FirstOrder.Language.exists_nontrivial_admitsWeakDistalDecompIn`, `FirstOrder.Language.exists_nontrivial_not_admitsWeakDistalDecompIn`: pure-set equality obstruction and `[Nontrivial]` separation witnesses on `ℤ`.

**Literature-linked results**

- *theorem, close match* — Chernikov–Starchenko binary strong Erdős–Hajnal theorem deriving uniform polynomial-density homogeneous product subsets from a weak distal cell decomposition via finite-net sampling. (5 declarations; Chernikov & Starchenko 2018)

**Sources**: [Chernikov & Simon 2015](https://doi.org/10.1090/s0002-9947-2015-06210-2), *Externally definable sets and dependent pairs II*; [Chernikov & Starchenko 2018](https://doi.org/10.4171/jems/816), *Regularity lemma for distal structures*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*


### Strong Honest Definitions in Distal Structures

`PaperLib.ModelTheory.Classification.DistalHonestDef` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Classification/DistalHonestDef.lean) · 7 public theorems · 3 definitions · 1,214 lines

This module proves the **Strong Honest Definitions** theorem for distal first-order structures (Chernikov–Simon 2013, Proposition 19; Simon 2015, Theorem 9.19) under standard Lean axioms.

**Main declarations**

- `FirstOrder.Language.ElementaryEmbedding.reduct`, `FirstOrder.Language.ElementaryEmbedding.reduct_apply`: elementary-embedding reducts along a language expansion $\iota : L' \to L$.
- `FirstOrder.Language.IsLambdaSaturated.isTypeSaturated`, `FirstOrder.Language.IsTypeSaturated.exists_realize_countable`: saturation bridges from $\lambda$-saturation to type saturation and countable tuple realization across elementarily equivalent structures.
- `FirstOrder.Language.ultrafilterCoheir`, `FirstOrder.Language.formula_mem_ultrafilterCoheir_iff`, `FirstOrder.Language.isCoheirOver_ultrafilterCoheir`: global coheir complete types induced by ultrafilters along elementary embeddings.
- `FirstOrder.Language.exists_strongHonestDef_of_isDistalIn`: Strong Honest Definitions in distal structures for an arbitrary unary expansion formula $\varphi_P$.
- `FirstOrder.Language.exists_nontrivial_strongHonestDef`: nontrivial base witness on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Strong Honest Definitions theorem in distal structures: external traces of L-definable sets on a subset A ⊆ M cut out in an expansion L' admit positive honest L(N')-definitions valid on A and contained in φ(M'; b). (2 declarations; Chernikov & Simon 2015)
- *theorem, close match* — Ultrafilter global coheir construction and Theorem 9.19 establishing strong honest definitions in distal structures. (4 declarations; Simon 2015)
- *theorem, related* — Elementary embedding reducts along language expansions and saturation realization bridges. (3 declarations; Tent & Ziegler 2012)

**Sources**: [Chernikov & Simon 2015](https://doi.org/10.1090/s0002-9947-2015-06210-2), *Externally definable sets and dependent pairs II*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Distal Regularity, Strong Erdős–Hajnal Theorem, and Definable Group Products

`PaperLib.ModelTheory.Classification.DistalRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Classification/DistalRegularity.lean) · 14 public theorems · 0 definitions · 405 lines

This module proves the Chernikov–Starchenko distal strong Erdős–Hajnal theorem (`FirstOrder.Language.chernikov_starchenko_strong_erdos_hajnal`) for finitary `n`-partite parameter-definable relations in distal structures unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), derives corollaries for restricted vertex sets, arbitrary finite coordinate index types, multiplication and 6-ary triple-product relations in definable groups, non-distality of `(ℕ, bit)`, and undefinability of bit arithmetic in `(ℚ, ≤)`, and establishes direct base cases (`n ≤ 1`, finite structures, and binary definable relations in dense linear orders without endpoints) together with sharpness counterexamples.

**Main declarations**

- `FirstOrder.Language.chernikov_starchenko_base_arity_le_one`, `FirstOrder.Language.chernikov_starchenko_base_finite_structure`, `FirstOrder.Language.chernikov_starchenko_base_dlo_binary`: direct strong Erdős–Hajnal theorems under standard Lean axioms for arity `n ≤ 1`, finite ambient structures, and binary parameter-definable relations in models of `Language.order.dlo`.
- `FirstOrder.Language.not_chernikov_starchenko_without_isDistal`, `FirstOrder.Language.not_chernikov_starchenko_without_definable`: sharpness counterexamples under standard Lean axioms showing that neither distality of `L.completeTheory M` nor definability of `R` can be omitted.
- `FirstOrder.Language.chernikov_starchenko_strong_erdos_hajnal`: the Chernikov–Starchenko distal strong Erdős–Hajnal theorem, proved unconditionally under standard Lean axioms from `PaperLib.FirstOrder.Language.Theory.IsDistal.admitsWeakDistalDecompIn` and `PaperLib.FirstOrder.Language.hasStrongErdosHajnal_of_forall_admitsWeakDistalDecompIn`.
- `FirstOrder.Language.chernikov_starchenko_strong_erdos_hajnal_of_definable`, `FirstOrder.Language.chernikov_starchenko_strong_erdos_hajnal_subsets`, `FirstOrder.Language.chernikov_starchenko_strong_erdos_hajnal_subtype`, `FirstOrder.Language.chernikov_starchenko_strong_erdos_hajnal_finite_index`: corollaries for `A`-definable relations, injective coordinate restrictions, subtype boxes, and arbitrary finite coordinate index types.
- `FirstOrder.Language.IsDefinableGroup.hasStrongErdosHajnal_mulEq`, `FirstOrder.Language.IsDefinableGroup.hasStrongErdosHajnal_tripleProdEq`, `FirstOrder.Language.not_isDistal_completeTheory_natBitStructure`, `FirstOrder.Language.not_definable_natBitRel_rat_order`: corollaries for definable groups in distal structures, non-distality of the bit structure on `ℕ`, and undefinability of the bit relation in `(ℚ, ≤)`.

**Literature-linked results**

- *theorem, exact match* — Chernikov–Starchenko multipartite distal strong Erdős–Hajnal theorem for n-partite parameter-definable relations in structures with distal complete theory, with restrictions and definable-group multiplication/triple-product corollaries. (7 declarations; Chernikov & Starchenko 2018)
- *theorem, close match* — Base cases of the multipartite strong Erdős–Hajnal property and sharpness counterexamples via the binary bit-extraction relation witnessing non-distality of (ℕ, bit) and undefinability in (ℚ, ≤). (7 declarations; Chernikov & Starchenko 2018)

**Sources**: [Chernikov & Starchenko 2018](https://doi.org/10.4171/jems/816), *Regularity lemma for distal structures*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*


### Multipartite Strong Erdős–Hajnal Relations, Distal Theories, and Definable Groups

`PaperLib.ModelTheory.Classification.DistalTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Classification/DistalTheory.lean) · 47 public theorems · 8 definitions · 1,040 lines

This module develops multipartite relation homogeneity (`Set.IsRelHomogeneous`), the finitary multipartite strong Erdős–Hajnal property (`Set.HasStrongErdosHajnal`), theory-level distality of first-order theories (`FirstOrder.Language.Theory.IsDistal`), parameter-definable groups in first-order structures (`FirstOrder.Language.IsDefinableGroup`), and uniform product-free density predicates and Stonestrom's distal product-free conjecture (`Group.HasUniformMulFreeDensity`, `FirstOrder.Language.DistalGroupUniformMulFreeConjecture`) under standard Lean axioms.

**Main declarations**

- `Set.IsRelHomogeneous`, `Set.isRelHomogeneous_def`, `Set.isRelHomogeneous_iff`: homogeneity of an `ι`-partite relation `R : Set (∀ i, X i)` on a product box `∏ i, U i`.
- `Set.HasStrongErdosHajnal`, `Set.hasStrongErdosHajnal_def`, `Set.hasStrongErdosHajnal_iff`, `Set.HasStrongErdosHajnal.preimage_pi`, `Set.HasStrongErdosHajnal.reindex`, `Set.HasStrongErdosHajnal.preimage_piCongrLeft`: uniform polynomial-density homogeneous subboxes inside arbitrary finite vertex sets, together with pullback along coordinatewise injections and index equivalences.
- `Set.hasStrongErdosHajnal_of_isEmpty`, `Set.hasStrongErdosHajnal_of_unique`, `Set.hasStrongErdosHajnal_of_finite`, `Set.not_hasStrongErdosHajnal_natBitRel`: unconditional base cases for arity `0`, arity `1`, and finite ambient domains, contrasted with failure of the strong Erdős–Hajnal property for the binary bit-extraction relation on `ℕ`.
- `FirstOrder.Language.Formula.AdmitsWeakDistalDecompIn.hasStrongErdosHajnal`, `FirstOrder.Language.Formula.AdmitsWeakDistalDecompIn.hasStrongErdosHajnal_homogeneous`: bridge from weak distal cell decompositions of partitioned formulas to `Set.HasStrongErdosHajnal`.
- `FirstOrder.Language.Theory.IsDistal`, `FirstOrder.Language.isDistal_dlo`, `FirstOrder.Language.isDistal_completeTheory_rat_order`, `FirstOrder.Language.isDistal_completeTheory_real_order`, `FirstOrder.Language.isDistalIn_of_finite`, `FirstOrder.Language.isDistal_completeTheory_of_finite`, `FirstOrder.Language.not_isDistal_completeTheory_empty_int`: theory-level distality for dense linear orders without endpoints and finite structures, plus separation on infinite pure sets.
- `FirstOrder.Language.IsDefinableGroup`, `FirstOrder.Language.definable_range_of_definable_mulGraph`, `FirstOrder.Language.definable_tripleProdEq_of_definable_mulGraph`, `FirstOrder.Language.definable_tripleProdEq_of_isDefinableGroup`, `FirstOrder.Language.isDefinableGroup_self_of_structureOfGroup`, `FirstOrder.Language.isDefinableGroup_perm_fin_three`, `FirstOrder.Language.not_isDefinableGroup_of_finite_of_infinite`: parameter-definable groups, domain and 6-ary triple-product definability, and non-abelian and negative witnesses.
- `Group.HasUniformMulFreeDensity`, `Group.hasUniformMulFreeDensity_of_finite`, `FirstOrder.Language.DistalGroupUniformMulFreeConjecture`, `FirstOrder.Language.DistalGroupUniformMulFreeConjecture.hasUniformMulFreeDensity`: uniform linear-density product-free subsets in groups, unconditional finite-group case, and Stonestrom's conjecture for groups definable in distal structures.

**Literature-linked results**

- *theorem, related* — Product-free subsets of finite subsets of groups (Babai–Sós 1985; Gowers 2008), formalized alongside parameter-definable groups and the uniform linear-density product-free conjecture for groups definable in distal structures. (5 declarations; Babai & Sós 1985)
- *theorem, related* — Quasirandom obstructions to linear-density product-free subsets in general finite groups, contrasting with the conjectured uniform linear lower bound in distal definable groups. (2 declarations; Gowers 2008)

**Sources**: [Chernikov & Starchenko 2018](https://doi.org/10.4171/jems/816), *Regularity lemma for distal structures*; [Simon 2013](https://doi.org/10.1016/j.apal.2012.10.015), *Distal and non-distal NIP theories*; [Babai & Sós 1985](https://doi.org/10.1016/s0195-6698(85)80001-9), *Sidon Sets in Groups and Induced Subgraphs of Cayley Graphs*; [Gowers 2008](https://doi.org/10.1017/s0963548307008826), *Quasirandom Groups*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*


### Dividing, Forking, Global Invariant Types, and Coheirs

`PaperLib.ModelTheory.Classification.Forking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Classification/Forking.lean) · 83 public theorems · 14 definitions · 1,098 lines

Shelah's syntactic calculus of dividing, forking, non-forking type extensions, global invariant types, global coheirs, and Morley sequences over an arbitrary `L`-structure `M`, with `[Nontrivial]` separation witnesses on `ℤ` in `Language.empty`.

**Main declarations**

- `FirstOrder.Language.Formula.toAmbient`, `FirstOrder.Language.Formula.instParam`, `FirstOrder.Language.Equiv.mapAmbientFormula`: ambient formula transport and instantiation.
- `FirstOrder.Language.Formula.IsKInconsistentIn`, `FirstOrder.Language.Formula.KDividesOver`, `FirstOrder.Language.Formula.DividesOver`, `FirstOrder.Language.Formula.ForksOver`, `FirstOrder.Language.PartialTypeForksOver`, `FirstOrder.Language.NonForking`, `FirstOrder.Language.not_partialTypeForksOver_iff_exists_completeType`: dividing, forking, non-forking independence, and syntactic non-forking complete-type extensions.
- `FirstOrder.Language.Theory.CompleteType.IsInvariantOver`, `FirstOrder.Language.Theory.CompleteType.IsCoheirOver`, `FirstOrder.Language.Theory.CompleteType.IsMorleySeq`, `FirstOrder.Language.Theory.CompleteType.IsMorleySeq.isIndiscernibleSeq`, `FirstOrder.Language.Theory.CompleteType.exists_morleySeq_nat`, `FirstOrder.Language.ElementarySubstructure.exists_coheir_extension`: global invariant types, coheirs, Morley sequences, and coheir extensions over elementary substructures.

**Literature-linked results**

- *theorem, close match* — Coheirs over elementary substructures, A-invariant global types, non-forking of global invariant types, and indiscernibility and non-forking of Morley sequences. (11 declarations; Lascar & Poizat 1979)

**Sources**: [Shelah 1971](https://doi.org/10.1016/0003-4843(71)90015-5), *Stability, the f.c.p., and superstability; model theoretic properties of formulas in first order theory*; [Lascar & Poizat 1979](https://doi.org/10.2307/2273127), *An introduction to forking*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Pillay 1996](https://doi.org/10.1093/oso/9780198534372.001.0001), *Geometric Stability Theory*


### Shattering, VC-Dimension, NIP Formulas, and Keisler Measures

`PaperLib.ModelTheory.Classification.Nip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Classification/Nip.lean) · 60 public theorems · 22 definitions · 1,095 lines

Shelah's combinatorial and measure-theoretic local `NIP` theory for partitioned formulas `φ : L.Formula (α ⊕ β)`: formula shattering, definable trace families, local/theory-level `IP` and `NIP`, Keisler measures on `L.DefinableSet A α`, the Sauer–Shelah trace bound, Assouad's dual shatter bound, stability inclusion, Boolean closure, Shelah's indiscernible alternation bound, Keisler measure convergence, and `[Nontrivial]` separation witnesses on `(ℤ, ≤)` and `(ℕ, bit)`.

**Main declarations**

- `FirstOrder.Language.Formula.Shatters`, `FirstOrder.Language.Formula.traceFamily`, `FirstOrder.Language.Formula.HasShatteredSetOfCard`, `FirstOrder.Language.Formula.HasIPIn`, `FirstOrder.Language.Formula.IsNIPIn`: formula shattering, traces, local `IP`, and local `NIP`.
- `FirstOrder.Language.Theory.HasIP`, `FirstOrder.Language.Theory.IsNIPFormula`, `FirstOrder.Language.Theory.IsNIP`: theory-level `IP` and `NIP`.
- `FirstOrder.Language.KeislerMeasure`, `FirstOrder.Language.KeislerMeasure.dirac`: finitely additive `[0, 1]`-valued Keisler probability measures and Dirac point masses.
- `FirstOrder.Language.Formula.ncard_traceFamily_le_sum_choose`, `FirstOrder.Language.Formula.not_hasShatteredSetOfCard_opp_two_pow`, `FirstOrder.Language.Theory.IsStable.isNIP`, `FirstOrder.Language.Formula.IsNIPIn.inf`, `FirstOrder.Language.Theory.IsNIPFormula.inf`: Sauer–Shelah, dual VC, stability, Boolean closure.
- `FirstOrder.Language.KeislerMeasure.sum_abs_sub_le_of_alternation_bound`, `FirstOrder.Language.Formula.not_forall_alternating_of_not_hasShatteredSetOfCard`, `FirstOrder.Language.KeislerMeasure.bounded_variation_and_tendsto_fiber_of_isNIPIn`: total variation, Shelah's alternation bound, and convergence of global Keisler measures.
- `FirstOrder.Language.bitLanguage`, `FirstOrder.Language.bitFormula`: binary bit-membership `IP`.

**Literature-linked results**

- *theorem, exact match* — Sauer–Shelah–VC polynomial trace bound |T_φ(S)| ≤ ∑_{i &lt; d} C(|S|, i) for formulas failing to shatter any d-element subset. (2 declarations; Sauer 1972)
- *theorem, close match* — Shelah's shatter-density lemma and closure of NIP formulas under Boolean combinations. (5 declarations; Shelah 1972)
- *theorem, exact match* — Assouad's exponential dual VC-dimension bound (excluding 2^d-shattering of φ^opp when φ shatters no d-set) and variable-swap symmetry of NIP. (3 declarations; Assouad 1983)

**Sources**: [Shelah 1971](https://doi.org/10.1016/0003-4843(71)90015-5), *Stability, the f.c.p., and superstability; model theoretic properties of formulas in first order theory*; [Sauer 1972](https://doi.org/10.1016/0097-3165(72)90019-2), *On the density of families of sets*; [Shelah 1972](https://doi.org/10.2140/pjm.1972.41.247), *A combinatorial problem; stability and order for models and theories in infinitary languages*; [Vapnik & Chervonenkis 1971](https://doi.org/10.1137/1116025), *On the Uniform Convergence of Relative Frequencies of Events to Their Probabilities*; [Assouad 1983](https://doi.org/10.5802/aif.938), *Densité et dimension*; [Keisler 1987](https://doi.org/10.1016/0168-0072(87)90069-8), *Measures and forking*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*


### The Order Property, Binary Formula Trees, and Local Stability

`PaperLib.ModelTheory.Classification.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Classification/Stability.lean) · 56 public theorems · 24 definitions · 1,020 lines

This file develops Shelah's local stability theory for partitioned first-order formulas `φ : L.Formula (α ⊕ β)` over arbitrary variable index types `α` and `β`, including the finite and infinite order properties, constant-expansion compactness, variable-swap and negation symmetries, local `2`-rank, binary `φ`-trees, the Ramsey monochromatic subtree dichotomy, the Hodges–Shelah finite order extraction theorem, and nontrivial separation witnesses.

**Main declarations**

- `FirstOrder.Language.Formula.HasOrderPropertyAt`: the `k`-order property of `φ` in `M`.
- `FirstOrder.Language.Formula.HasOrderPropertyIn`: the infinite order property of `φ` in `M`.
- `FirstOrder.Language.Formula.IsStableIn`: local stability of `φ` in `M`.
- `FirstOrder.Language.Theory.HasOrderProperty`: `T` admits a nonempty model giving `φ` the order property.
- `FirstOrder.Language.Theory.hasOrderProperty_iff_forall_nat`: compactness characterization via finite `k`-order configurations.
- `FirstOrder.Language.Theory.IsStableFormula` / `FirstOrder.Language.Theory.IsStable`: formula and theory stability.
- `FirstOrder.Language.Formula.HasLocalTwoRankAtLeast`: recursive finite local `2`-rank predicate.
- `FirstOrder.Language.Formula.HasBinaryPhiTreeIn` / `FirstOrder.Language.Formula.HasBinaryPhiTree`: existence of a binary `φ`-tree of height `h`.
- `FirstOrder.Language.hodgesShelahHeight`: explicit Ramsey tree height bound.
- `FirstOrder.Language.Formula.HasBinaryPhiTree.exists_lt_or_le_pattern`: Hodges–Shelah finite order extraction from binary `φ`-trees.
- `FirstOrder.Language.Theory.hasOrderProperty_of_forall_hasBinaryPhiTree`: Shelah's unstable formula tree criterion.
- `FirstOrder.Language.eqFormula` / `FirstOrder.Language.leFormula`: canonical stable and unstable formulas on nontrivial structures.

**Literature-linked results**

- *theorem, close match* — Shelah's local stability theorem for partitioned formulas: equivalence between failure of the order property, bounded finite order patterns, variable-swap and negation invariance, and bounded local 2-rank / binary φ-tree height. (15 declarations; Shelah 1971)
- *theorem, close match* — Finite binary-tree Ramsey monochromatic subtree dichotomy and explicit Hodges–Shelah height bound extracting finite order patterns from tall binary φ-trees. (6 declarations; Hodges 1993)

**Sources**: [Shelah 1971](https://doi.org/10.1016/0003-4843(71)90015-5), *Stability, the f.c.p., and superstability; model theoretic properties of formulas in first order theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Pillay 1996](https://doi.org/10.1093/oso/9780198534372.001.0001), *Geometric Stability Theory*


### Shelah's $n$-Strong Order Property ($\mathrm{SOP}_n$) and 4-Cycle Amalgamation

`PaperLib.ModelTheory.Classification.StrongOrderProperty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Classification/StrongOrderProperty.lean) · 39 public theorems · 12 definitions · 1,323 lines

This module formalizes Shelah's $n$-strong order property hierarchy ($\mathrm{SOP}_n$ and $\mathrm{NSOP}_n$ for $n \ge 3$), its standard Lean axioms implication to the order property and stability, and Shelah's 4-cycle amalgamation criterion for $\mathrm{NSOP}_4$ (`[Sh:500, Claim 2.5]`):

1. **Cyclic chains, $\mathrm{SOP}_n$, and $\mathrm{NSOP}_n$**: `Formula.HasCyclicChainIn`, the first-order cyclic-chain sentence `Formula.cyclicChainSentence`, `Formula.HasSOPIn`, universe-independent `Formula.HasSOP` via downward Löwenheim–Skolem (`HasSOPIn.hasSOP`), and `Theory.HasSOP` / `Theory.IsNSOP`.
2. **Relation to stability**: `Formula.HasSOPIn.hasOrderPropertyIn`, `Formula.HasSOP.hasOrderProperty`, `Theory.HasSOP.hasOrderProperty`, and `Theory.IsStable.isNSOP`.
3. **4-cycle amalgamation criterion for $\mathrm{NSOP}_4$**: `Theory.HasFourCycleAmalgamation` and `Theory.isNSOP_four_of_hasFourCycleAmalgamation` over finite relational languages with quantifier elimination, proved via Infinite Ramsey extraction of an equality-homogeneous core and completeness transfer.
4. **Concrete separation and non-vacuity witnesses**: `Theory.hasSOP_strictDLO` and `Theory.hasSOP_dlo` witnessing $\mathrm{SOP}_n$ for every $n \ge 3$, `Theory.isNSOP_empty_int` witnessing $\mathrm{NSOP}_n$ for every $n$ via stability in `Language.empty`, and a joint non-vacuity witness `exists_nontrivial_isNSOP_four_of_hasFourCycleAmalgamation` satisfying all hypotheses of the 4-cycle amalgamation criterion.

**Main declarations**

- `FirstOrder.Language.Formula.HasCyclicChainIn`, `FirstOrder.Language.Formula.cyclicChainSentence`, `FirstOrder.Language.Formula.realize_cyclicChainSentence_iff`: cyclic `n`-chains and their first-order sentence encoding.
- `FirstOrder.Language.Formula.HasSOPIn`, `FirstOrder.Language.Formula.HasSOP`, `FirstOrder.Language.Formula.HasSOPIn.hasSOP`, `FirstOrder.Language.Theory.HasSOP`, `FirstOrder.Language.Theory.IsNSOP`: $n$-strong order property and its negation.
- `FirstOrder.Language.Formula.HasSOPIn.hasOrderPropertyIn`, `FirstOrder.Language.Theory.HasSOP.hasOrderProperty`, `FirstOrder.Language.Theory.IsStable.isNSOP`: standard Lean axioms implication from $\mathrm{SOP}_n$ ($n \ge 3$) to the order property and instability.
- `FirstOrder.Language.Theory.HasFourCycleAmalgamation`, `FirstOrder.Language.Theory.isNSOP_four_of_hasFourCycleAmalgamation`: Shelah's 4-cycle amalgamation criterion for $\mathrm{NSOP}_4$.
- `FirstOrder.Language.Theory.hasSOP_strictDLO`, `FirstOrder.Language.Theory.hasSOP_dlo`, `FirstOrder.Language.Theory.isNSOP_empty_int`, `FirstOrder.Language.exists_nontrivial_isNSOP_four_of_hasFourCycleAmalgamation`: concrete $\mathrm{SOP}_n$, $\mathrm{NSOP}_n$, and joint criterion witnesses.

**Literature-linked results**

- *theorem, exact match* — Shelah's 4-cycle amalgamation criterion ([Sh:500, Claim 2.5]) proving NSOP_4 for quantifier-eliminable complete theories over finite relational languages whose universal part amalgamates 4-cycles of finite substructures. (4 declarations; Shelah 1996)

**Sources**: [Shelah 1996](https://doi.org/10.1016/0168-0072(95)00066-6), *Toward classifying unstable theories*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


