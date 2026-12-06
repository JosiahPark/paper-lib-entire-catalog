# Linear Order

Area `PaperLib.ModelTheory.LinearOrder` of DeepMind's PaperLib: 9 modules, 488 public theorems, 142 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtomicDNF` | 51 | Weak-Order Bi-Translation, Non-Axiomatizability of Well-Orders, and Atomic DNF |
| `DenseOrder` | 65 | Effective Quantifier Elimination, Completeness, and Decidability of Dense Linear Orders |
| `DiscreteOrder` | 31 | Failure of Quantifier Elimination and Model Completeness for Discrete Linear Orders |
| `ENatDecidability` | 103 | Effective Quantifier Elimination and Decidability for the Extended Natural Numbers `ℕ∞` |
| `EffectiveQE` | 46 | Model Completeness, Effective Quantifier Elimination, and Sentence Decision |
| `IntervalWitness` | 27 | Finite List Extremal Bounds, Order-Interval Witnesses, and Finite Universality |
| `OrdinalEquivalence` | 66 | Transfinite Back-and-Forth Equivalence of Ordinals |
| `QuantifierElimination` | 41 | Quantifier Elimination, Quantifier-Free Definability, and Clause Criteria |
| `StrictOrder` | 58 | The First-Order Language of Strict Order and Linear Order Axioms |

### Weak-Order Bi-Translation, Non-Axiomatizability of Well-Orders, and Atomic DNF

`PaperLib.ModelTheory.LinearOrder.AtomicDNF` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/LinearOrder/AtomicDNF.lean) · 51 public theorems · 9 definitions · 760 lines

This module develops the mutual syntactic `{<} ↔ {≤}` formula translations between `FirstOrder.Language.strictOrder` and `FirstOrder.Language.order` (bridging `TauCeti.ModelTheory.Order` to prove non-axiomatizability of infinite countable well-orders in `{<}`), together with variable splitting, positive rewriting of negated atoms, the positive atomic clause criterion, and simultaneous positive/negative atomic DNF compilation (`toAtomicDNFPair`, `elimExFromClause`) over strict linear orders.

**Main declarations**

- `FirstOrder.Language.Term.strictOrderToOrder`, `FirstOrder.Language.Term.orderToStrictOrder`, `FirstOrder.Language.BoundedFormula.strictOrderToOrder`, `FirstOrder.Language.BoundedFormula.orderToStrictOrder`: mutual quantifier-free syntactic translations between `Language.strictOrder` and `Language.order`.
- `FirstOrder.Language.Structure.hasQuantifierElimination_strictOrder_iff_order`, `FirstOrder.Language.Theory.hasQuantifierElimination_strictOrder_iff_order`, `FirstOrder.Language.model_dlo_order_iff_union_strictOrderToOrder`, `FirstOrder.Language.exists_countable_model_strictOrder_not_wellFoundedLT`, `FirstOrder.Language.not_exists_strictOrder_theory_model_iff_nonempty_orderIso`: `{<} ↔ {≤}` quantifier-elimination transfers and non-axiomatizability of infinite countable well-orders in `Language.strictOrder` via `TauCeti.exists_countable_model_not_wellFoundedLT`.
- `FirstOrder.Language.Term.lastVar`, `FirstOrder.Language.Term.liftSucc`, `FirstOrder.Language.splitLastVar`: variable splitting and outer-term lifting.
- `FirstOrder.Language.not_bdEqual_iff_bdLt_sup_bdLt`, `FirstOrder.Language.not_bdLt_iff_bdLe`, `Theory.hasQuantifierElimination_iff_ex_listInf_isAtomic_of_strictLinearOrder`, `FirstOrder.Language.BoundedFormula.toAtomicDNFPair`, `FirstOrder.Language.BoundedFormula.realize_toAtomicDNFPair_of_isQF`, `FirstOrder.Language.BoundedFormula.IsQF.iff_toAtomicDNF`, `FirstOrder.Language.BoundedFormula.elimExFromClause`, `FirstOrder.Language.BoundedFormula.iff_elimExFromClause`: positive negated-atom rewritings, positive atomic clause criterion, simultaneous atomic DNF compilation (valid in all empty and nonempty models of `strictLinearOrderTheory L`), and single-clause existential lifting.

**Literature-linked results**

- *theorem, exact match* — Weak/strict order syntactic translations and positive atomic disjunctive normal form compilation. (4 declarations; Hodges 1993; Marker 2002)
- *theorem, exact match* — QE invariance between {&lt;} and {&lt;=}, non-axiomatizability of well-orders in FO, and atomic-clause criterion for linear order quantifier elimination. (4 declarations; Hodges 1993; Marker 2002)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### Effective Quantifier Elimination, Completeness, and Decidability of Dense Linear Orders

`PaperLib.ModelTheory.LinearOrder.DenseOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/LinearOrder/DenseOrder.lean) · 65 public theorems · 21 definitions · 913 lines

This module develops syntactic interval formulas, atomic clause partitioning, and sound effective quantifier elimination procedures for dense linear orders without endpoints in both the strict-order language `FirstOrder.Language.strictOrder` (`{<}`) and the weak-order language `FirstOrder.Language.order` (`{≤}`), and deduces model completeness, completeness, complete axiomatization of nonempty models, computable sentence decision procedures, structure-level quantifier elimination, and elementary inclusions for `ℚ` and `ℝ`.

**Main declarations**

- `FirstOrder.Language.strictDLO.intervalFormula`, `FirstOrder.Language.strictDLO.elimIntervalFormula`, `FirstOrder.Language.strictDLO.ClausePartition`, `FirstOrder.Language.strictDLO.partitionClause`, `FirstOrder.Language.strictDLO.elimAtomicClause`, `FirstOrder.Language.strictDLO.elimEx`, `FirstOrder.Language.strictDLO.effectiveQE`, `FirstOrder.Language.dlo.elimEx`, `FirstOrder.Language.dlo.effectiveQE`: syntactic interval formulas, atomic clause partitioning, and effective quantifier elimination procedures for `strictDLO` (`{<}`) and `dlo` (`{≤}`).
- `FirstOrder.Language.strictDLO.isSound_effectiveQE`, `FirstOrder.Language.strictDLO.hasQuantifierElimination`, `FirstOrder.Language.strictDLO.isModelComplete`, `FirstOrder.Language.strictDLO.isComplete`, `FirstOrder.Language.strictDLO.eq_completeTheory`, `FirstOrder.Language.strictDLO.decidableModels`, `FirstOrder.Language.strictDLO.decidableRealize`: soundness, quantifier elimination, model completeness, completeness, complete axiomatization, and sentence decidability in `{<}`.
- `FirstOrder.Language.dlo.isSound_effectiveQE`, `FirstOrder.Language.dlo.hasQuantifierElimination`, `FirstOrder.Language.dlo.isModelComplete`, `FirstOrder.Language.dlo.eq_completeTheory`, `FirstOrder.Language.dlo.decidableModels`, `FirstOrder.Language.dlo.decidableRealize`: soundness, quantifier elimination, model completeness, complete axiomatization, and sentence decidability in `{≤}`.
- `FirstOrder.Language.Structure.hasQuantifierElimination_of_strictDLO`, `FirstOrder.Language.Structure.hasQuantifierElimination_of_dlo`, `Rat.hasQuantifierElimination_strictOrder`, `Real.hasQuantifierElimination_strictOrder`, `Rat.hasQuantifierElimination_order`, `Real.hasQuantifierElimination_order`, `Rat.elementaryEmbeddingRealStrictOrder`, `Rat.elementaryEmbeddingRealOrder`, `Rat.completeTheory_strictOrder_eq_real`, `Rat.completeTheory_order_eq_real`: structure-level quantifier elimination, elementary inclusions `(ℚ, <) ↪ₑ (ℝ, <)` and `(ℚ, ≤) ↪ₑ (ℝ, ≤)`, and complete-theory agreement between `ℚ` and `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Interval formulas, clause partitioning, computable quantifier elimination procedures, and decision procedure for DLO. (5 declarations; Hodges 1993; Marker 2002)
- *theorem, exact match* — Quantifier elimination, model completeness, completeness of DLO, and elementary equivalence of Q and R as linear orders. (7 declarations; Hodges 1993; Marker 2002; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Failure of Quantifier Elimination and Model Completeness for Discrete Linear Orders

`PaperLib.ModelTheory.LinearOrder.DiscreteOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/LinearOrder/DiscreteOrder.lean) · 31 public theorems · 9 definitions · 446 lines

This module proves order-embedding invariance of quantifier-free formulas in `Language.order` and establishes that the discrete integer order `ℤ` fails quantifier elimination, quantifier-free `∅`-definability of strict betweenness, and model completeness in both the strict-order signature `Language.strictOrder` (`{<}`) and the weak-order signature `Language.order` (`{≤}`).

**Main declarations**

- `FirstOrder.Language.order.Term.toVar`, `FirstOrder.Language.order.realize_term_orderEmbedding`, `FirstOrder.Language.BoundedFormula.IsQF.realize_order_iff_of_orderEmbedding`: variable extraction and order-embedding invariance of quantifier-free formulas in `Language.order`.
- `FirstOrder.Language.existsBetweenFormula`, `FirstOrder.Language.realize_existsBetweenFormula`, `Int.existsBetweenSet`, `Int.definable_existsBetweenSet_strictOrder`, `Int.definable_existsBetweenSet_order`: existential strict-betweenness formula and `∅`-definability of `{(z₀, z₁) ∈ ℤ² | ∃ y ∈ ℤ, z₀ < y < z₁}`.
- `Int.mulTwoOrderEmbedding`, `Int.mulTwoStrictOrderEmbedding`, `Int.mulTwoOrderLangEmbedding`, `Int.mulTwoEmptyConstStrictOrderEmbedding`, `Int.mulTwoEmptyConstOrderEmbedding`: doubling order and first-order embeddings `n ↦ 2 * n` on `ℤ`.
- `Int.not_isQFDefinable_existsBetweenSet_strictOrder`, `Int.not_isQFDefinable_existsBetweenSet_order`, `Int.not_hasQuantifierElimination_strictOrder`, `Int.not_hasQuantifierElimination_order`, `Int.not_hasQuantifierElimination_completeTheory_strictOrder`, `Int.not_hasQuantifierElimination_completeTheory_order`, `FirstOrder.Language.not_hasQuantifierElimination_strictLinearOrderTheory`, `FirstOrder.Language.not_hasQuantifierElimination_linearOrderTheory`: failure of quantifier-free definability and quantifier elimination on `ℤ` and linear-order theories.
- `Int.not_exists_elementaryEmbedding_mulTwo_strictOrder`, `Int.not_exists_elementaryEmbedding_mulTwo_order`, `Int.not_isModelComplete_completeTheory_strictOrder`, `Int.not_isModelComplete_completeTheory_order`, `FirstOrder.Language.not_isModelComplete_strictLinearOrderTheory`, `FirstOrder.Language.not_isModelComplete_linearOrderTheory`: non-elementarity of `n ↦ 2 * n` and failure of model completeness in `{<}` and `{≤}`.

**Literature-linked results**

- *theorem, exact match* — Strict-betweenness formula and doubling embedding Z -> Z witnessing failure of QF-definability. (2 declarations; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — Non-QE of discrete order (Z, &lt;) and (Z, &lt;=) via non-elementary doubling embedding preserving QF formulas. (5 declarations; Hodges 1993; Marker 2002; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Effective Quantifier Elimination and Decidability for the Extended Natural Numbers `ℕ∞`

`PaperLib.ModelTheory.LinearOrder.ENatDecidability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/LinearOrder/ENatDecidability.lean) · 103 public theorems · 51 definitions · 1,485 lines

This module establishes effective quantifier elimination, model completeness, and decidability for the first-order theory of the extended natural numbers `ℕ∞` ($\omega^+ = \omega \cup \{\omega\}$) in the expanded successor-order signature `FirstOrder.Language.enatOrder` ($\tau = \{\le, \mathrm{succ}, 0, \top\}$) and deduces decidability of the first-order theory of `(ℕ∞, ≤)` in `FirstOrder.Language.order` together with explicit parameter-free `{≤}`-definability of `0`, `⊤`, and `succ`.

**Main declarations**

- `FirstOrder.Language.ENatOrderFunc`, `FirstOrder.Language.ENatOrderRel`, `FirstOrder.Language.enatOrder`, `ENat.instENatOrderStructure`: the signature `{≤, succ, 0, ⊤}` and its canonical structure on `ℕ∞`.
- `FirstOrder.Language.enatOrder.zeroTerm`, `FirstOrder.Language.enatOrder.topTerm`, `FirstOrder.Language.enatOrder.succTerm`, `FirstOrder.Language.enatOrder.iterSucc`, `FirstOrder.Language.enatOrder.leFormula`, `FirstOrder.Language.enatOrder.ltFormula`: syntactic term and formula constructors with complete `@[simp]` realization lemmas on `ℕ∞`.
- `FirstOrder.Language.enatOrder.TermNorm`, `FirstOrder.Language.enatOrder.TermNorm.ofTerm`, `FirstOrder.Language.enatOrder.TermNorm.toTerm`, `FirstOrder.Language.enatOrder.ENatLit`, `FirstOrder.Language.enatOrder.toDNFPair`: canonical term normal forms (`0 + k`, `⊤`, `v + k`), positive/finiteness literals, exact literal negation, and simultaneous positive/negative DNF compilation on `ℕ∞`.
- `FirstOrder.Language.enatOrder.elimClause`, `FirstOrder.Language.enatOrder.elimEx`, `FirstOrder.Language.enatOrder.isQF_elimEx`, `FirstOrder.Language.enatOrder.realize_elimEx`, `FirstOrder.Language.enatOrder.iff_elimEx`: exact single-existential elimination splitting over `x = ⊤` and finite `x = (m : ℕ)` with Fourier–Motzkin offset bounds and lifting to every model of `enatOrder.completeTheory ℕ∞`.
- `FirstOrder.Language.enatOrder.effectiveQE`, `FirstOrder.Language.enatOrder.isSound_effectiveQE`, `FirstOrder.Language.enatOrder.hasQuantifierElimination`, `FirstOrder.Language.enatOrder.isModelComplete`, `FirstOrder.Language.enatOrder.realize_sentence_iff_decideSentence`, `FirstOrder.Language.enatOrder.decidableRealize`, `FirstOrder.Language.enatOrder.decidableExistsQF`: bundled sound `EffectiveQE` procedure, quantifier elimination, model completeness, and computable sentence / existential decision procedures for `ℕ∞`.
- `FirstOrder.Language.orderToENatOrder`, `ENat.decidableRealizeOrder`, `ENat.isZeroOrderFormula`, `ENat.isTopOrderFormula`, `ENat.isSuccOrderFormula`, `ENat.realize_isZeroOrderFormula`, `ENat.realize_isTopOrderFormula`, `ENat.realize_isSuccOrderFormula`: canonical `{≤} →ᴸ {≤, succ, 0, ⊤}` reduct, decidability of `Language.order` sentences on `(ℕ∞, ≤)`, and parameter-free `{≤}`-definability of `0`, `⊤`, and `succ` in `ℕ∞`.

**Literature-linked results**

- *theorem, exact match* — Signature {&lt;=, succ, 0, top} on N_infty, computable QE, decidability of Th(N_infty, &lt;=), and {&lt;=}-definability of 0, top, succ. (6 declarations; Läuchli & Leonard 1966; Handbook of Mathematical Logic 1977)
- *theorem, exact match* — Quantifier elimination, model completeness, and decidability of the ordinal order omega + 1 (Lauchli-Leonard / linear-order decision theory). (5 declarations; Läuchli & Leonard 1966; Handbook of Mathematical Logic 1977)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Handbook of Mathematical Logic 1977](https://openalex.org/W2969873114), *Handbook of Mathematical Logic*; [Läuchli & Leonard 1966](https://doi.org/10.4064/fm-59-1-109-116), *On the elementary theory of linear order*


### Model Completeness, Effective Quantifier Elimination, and Sentence Decision

`PaperLib.ModelTheory.LinearOrder.EffectiveQE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/LinearOrder/EffectiveQE.lean) · 46 public theorems · 20 definitions · 756 lines

This module formulates Robinson's model completeness (`FirstOrder.Language.Theory.IsModelComplete`) and bundled computable quantifier-elimination procedures (`FirstOrder.Language.Theory.EffectiveQE`), proves that quantifier elimination implies model completeness, derives completeness, complete axiomatization, and computable sentence decision procedures from sound effective quantifier elimination, and establishes both universal unsoundness of constant-falsum existential elimination and concrete positive/negative witnesses over `[Nontrivial]` models (`Bool` over `{c₀, c₁}` and the unary-predicate inclusion `{0, 1} ↪ {0, 1, 2}`).

**Main declarations**

- `FirstOrder.Language.Theory.IsModelComplete`, `FirstOrder.Language.Theory.HasQuantifierElimination.elementaryEmbeddingOfEmbedding`, `FirstOrder.Language.Theory.HasQuantifierElimination.isModelComplete`: model completeness and upgrading $L$-embeddings between nonempty models of a quantifier-eliminating theory to elementary embeddings across arbitrary universes.
- `FirstOrder.Language.Theory.EffectiveQE`, `FirstOrder.Language.Theory.EffectiveQE.ofElimEx`, `FirstOrder.Language.Theory.EffectiveQE.elimFormula`, `FirstOrder.Language.Theory.EffectiveQE.evalQFSentence`, `FirstOrder.Language.Theory.EffectiveQE.decideSentence`, `FirstOrder.Language.Theory.EffectiveQE.IsSound`: bundled effective quantifier-elimination procedures, recursive quantifier elimination, closed Boolean sentence evaluation, and soundness.
- `FirstOrder.Language.Theory.EffectiveQE.isQF_elimFormula`, `FirstOrder.Language.Theory.EffectiveQE.iff_elimFormula`, `FirstOrder.Language.Theory.EffectiveQE.hasQuantifierElimination`, `FirstOrder.Language.Theory.EffectiveQE.isModelComplete`, `FirstOrder.Language.Theory.EffectiveQE.models_sentence_iff_decideSentence`, `FirstOrder.Language.Theory.EffectiveQE.isComplete`, `FirstOrder.Language.Theory.EffectiveQE.realize_sentence_iff_decideSentence`, `FirstOrder.Language.Theory.EffectiveQE.eq_completeTheory`, `FirstOrder.Language.Theory.EffectiveQE.decidableModels`, `FirstOrder.Language.Theory.EffectiveQE.decidableRealize`: quantifier elimination, model completeness, completeness, complete axiomatization, and computable `DecidablePred` sentence decision procedures induced by a sound `EffectiveQE` bundle.
- `FirstOrder.Language.Theory.EffectiveQE.not_isSound_of_elimEx_bot`, `FirstOrder.Language.Theory.EffectiveQE.not_isSound_ofElimEx_bot`, `FirstOrder.Language.UnaryPredLang`, `FirstOrder.Language.UnaryPredLang.not_isModelComplete_empty`, `FirstOrder.Language.UnaryPredLang.not_hasQuantifierElimination_empty`: universal unsoundness of constant-falsum existential elimination `ψ ↦ ⊥` on `x₀ = x₀` over any theory with a nonempty model, and the unary-predicate witness `{0, 1} ↪ {0, 1, 2}` refuting model completeness and quantifier elimination for `∅`.

**Literature-linked results**

- *theorem, exact match* — Robinson model completeness, abstract bundled effective quantifier elimination, and induced computable decision instances. (5 declarations; Hodges 1993; Marker 2002)
- *theorem, exact match* — Implications from QE to model completeness, completeness (via prime/joint embeddings), and correctness of computable sentence decision. (6 declarations; Hodges 1993; Marker 2002; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Finite List Extremal Bounds, Order-Interval Witnesses, and Finite Universality

`PaperLib.ModelTheory.LinearOrder.IntervalWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/LinearOrder/IntervalWitness.lean) · 27 public theorems · 1 definitions · 478 lines

This module establishes order-theoretic foundations for quantifier elimination, back-and-forth extension, and finite universality in dense linear orders without endpoints:

1. **Extremal bounds for right folds on lists (`List`)**: Over any `LinearOrder M` (without assuming `OrderBot` or `OrderTop`), `l.foldr max a` belongs to `a :: l`, bounds every element of `a :: l` from above, and satisfies universal `@[simp]` upper-bound characterizations for `≤` and `<`; dually, `l.foldr min a` belongs to `a :: l`, bounds every element of `a :: l` from below, and satisfies universal `@[simp]` lower-bound characterizations.
2. **Order-interval witness equivalences (`Order`)**: In any nonempty dense linear order without endpoints `M`, finite families of strict lower bounds, strict upper bounds, and equality constraints—presented either as lists (`List M`) or as `Fin`-indexed tuples (`Fin l → M`)—admit a simultaneous witness in `M` if and only if the quantifier-free pairwise compatibility conditions hold.
3. **One-point order-cut extension and finite universality (`Order`)**: Any strict-order-preserving matching between finite tuples `xs : Fin n → N` (in an arbitrary linear order `N`) and `ys : Fin n → M` extends by any `a : N` to some `b : M` realizing the exact same strict inequalities and equalities, yielding tuple embeddings and a strict order embedding `Order.orderEmbeddingOfFinite M N : N ↪o M` for every finite linear order `N`.
4. **Nontrivial witnesses and hypothesis sharpness (`Order`)**: Positive witness on `ℚ` and sharp counterexample witnesses on `ℤ` and `Set.Icc (0 : ℚ) 1` demonstrating the independent necessity of `[DenselyOrdered M]`, `[NoMaxOrder M]`, and `[NoMinOrder M]`.

**Main declarations**

- `List.foldr_max_mem`, `List.le_foldr_max_of_mem`, `List.foldr_max_le_iff`, `List.foldr_max_lt_iff`: membership, upper-bound, and universal `@[simp]` characterizations for `l.foldr max a` in a linear order.
- `List.foldr_min_mem`, `List.foldr_min_le_of_mem`, `List.le_foldr_min_iff`, `List.lt_foldr_min_iff`: membership, lower-bound, and universal `@[simp]` characterizations for `l.foldr min a` in a linear order.
- `Order.exists_gt_and_lt_list`, `Order.exists_gt_and_lt_and_eq_list`, `Order.exists_gt_and_lt_fin`, `Order.exists_gt_and_lt_and_eq_fin`: list and `Fin`-tuple order-interval witness equivalences with and without equality constraints.
- `Order.exists_order_cut_extension`, `Order.exists_snoc_lt_iff_lt`, `Order.exists_tuple_lt_iff_lt`: back-and-forth one-point order-cut extension, `Fin.snoc` strict-order extension, and finite-tuple strict-order realization.
- `Order.orderEmbeddingOfFinite`, `Order.orderEmbeddingOfFinite_def`, `Order.orderEmbeddingOfFinite_apply`, `Order.orderEmbeddingOfFinite_strictMono`, `Order.orderEmbeddingOfFinite_lt_iff_lt`, `Order.orderEmbeddingOfFinite_le_iff_le`, `Order.orderEmbeddingOfFinite_eq_iff`, `Order.orderEmbeddingOfFinite_injective`, `Order.nonempty_orderEmbedding_of_finite`: canonical strict order embedding of any finite linear order into a nonempty dense linear order without endpoints and its evaluation/order API.
- `Order.exists_between_zero_one_rat`, `Order.not_exists_between_zero_one_int`, `Order.not_exists_gt_rat_Icc_zero_one`, `Order.not_exists_lt_rat_Icc_zero_one`: concrete nontrivial positive and hypothesis-sharpness witnesses on `ℚ`, `ℤ`, and `Set.Icc (0 : ℚ) 1`.

**Literature-linked results**

- *theorem, exact match* — Canonical order embedding of any finite linear order into a nonempty dense linear order without endpoints. (1 declaration; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — One-point order-cut extension and finite universality of dense linear orders without endpoints. (3 declarations; Hodges 1993; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Transfinite Back-and-Forth Equivalence of Ordinals

`PaperLib.ModelTheory.LinearOrder.OrdinalEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/LinearOrder/OrdinalEquivalence.lean) · 66 public theorems · 3 definitions · 1,387 lines

This module develops modulo-`ω ^ ξ` congruence of ordinals (`Ordinal.ModOmegaPowEquiv`), its one-point interval-splitting property and gap-wise tuple lifting (`Ordinal.ModOmegaPowGapEquiv`), the transfinite back-and-forth equivalence criterion (`TauCeti.BFEquiv`) for well-ordered ordinal carriers in both `FirstOrder.Language.strictOrder` (`{<}`) and `FirstOrder.Language.order` (`{≤}`), Karp's countable limit ordinal family `α = ω ^ (γ + 1)` vs `α * ω = ω ^ (γ + 2)` below `ω₁`, and finite-rank sharpness counterexamples on `Fin 1` vs `Fin 2` and `ω` vs `ω * 2`.

**Main declarations**

- `FirstOrder.Language.sameAtomicType_strictOrder_iff`, `FirstOrder.Language.sameAtomicType_strictOrder_iff_lt`, `FirstOrder.Language.sameAtomicType_order_iff_lt`, `FirstOrder.Language.sameAtomicType_strictOrder_iff_sameAtomicType_order`, `FirstOrder.Language.bfEquiv_strictOrder_iff_bfEquiv_order`: atomic-type characterizations and equivalence of transfinite back-and-forth equivalence across `Language.strictOrder` and `Language.order` on linear orders.
- `Ordinal.ModOmegaPowEquiv`, `Ordinal.modOmegaPowEquiv_iff_eq_or_le_and_mod_eq`, `Ordinal.modOmegaPowEquiv_zero_iff`, `Ordinal.ModOmegaPowEquiv.anti`, `Ordinal.ModOmegaPowEquiv.exists_lt_split_left`, `Ordinal.ModOmegaPowEquiv.exists_lt_split_right`: modulo-`ω ^ ξ` congruence of ordinals, equivalence laws, Euclidean remainder characterization, downward monotonicity, and one-point interval splitting from `η + 1` to `η`.
- `Ordinal.ModOmegaPowGapEquiv`, `Ordinal.ModOmegaPowGapEquiv.exists_snoc_left`, `Ordinal.ModOmegaPowGapEquiv.exists_snoc_right`, `Ordinal.ModOmegaPowGapEquiv.bfEquiv_one_add_strictOrder`, `Ordinal.ModOmegaPowGapEquiv.bfEquiv_strictOrder`, `Ordinal.ModOmegaPowGapEquiv.bfEquiv_one_add_order`, `Ordinal.ModOmegaPowGapEquiv.bfEquiv_order`, `Ordinal.ModOmegaPowEquiv.bfEquiv_strictOrder`, `Ordinal.ModOmegaPowEquiv.bfEquiv_order`: gap-wise `ω ^ ξ`-congruence of finite tuples in `Θ.ToType` and `Λ.ToType` and induced transfinite back-and-forth equivalence at depth `1 + ξ` and depth `ξ` (including lifted depths).
- `Ordinal.exists_countable_isSuccLimit_bfEquiv_mul_omega0`, `Ordinal.isEmpty_orderIso_omega0_opow_add_one_mul_omega0`, `FirstOrder.Language.bfEquiv_one_fin_one_fin_two`, `FirstOrder.Language.not_bfEquiv_two_fin_one_fin_two`, `Ordinal.bfEquiv_two_omega0_omega0_mul_two`, `Ordinal.not_bfEquiv_three_omega0_omega0_mul_two`: Karp's non-isomorphic countable limit ordinal pairs `α = ω ^ (γ + 1)` and `α * ω` back-and-forth equivalent up to depth `γ` (and `γ + 1`), and sharpness witnesses at depths `1, 2, 3`.

**Literature-linked results**

- *theorem, exact match* — Modulo-omega^xi ordinal congruence and gap-splitting equivalence for Ehrenfeucht-Fraisse back-and-forth games. (2 declarations; Ehrenfeucht 1961; Karp 2014)
- *theorem, exact match* — Karp-Ehrenfeucht-Fraisse theorem for well-ordered ordinals, countable limit ordinals omega^{gamma+1} ~_xi omega^{gamma+2}, and rank separation on omega vs omega*2. (5 declarations; Ehrenfeucht 1961; Karp 2014)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Handbook of Mathematical Logic 1977](https://openalex.org/W2969873114), *Handbook of Mathematical Logic*; [Ehrenfeucht 1961](https://doi.org/10.4064/fm-49-2-129-141), *An application of games to the completeness problem for formalized theories*; [Karp 2014](https://doi.org/10.1016/b978-0-7204-2233-7.50043-5), *Finite-Quantifier Equivalence*


### Quantifier Elimination, Quantifier-Free Definability, and Clause Criteria

`PaperLib.ModelTheory.LinearOrder.QuantifierElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/LinearOrder/QuantifierElimination.lean) · 41 public theorems · 5 definitions · 765 lines

This module develops general first-order quantifier elimination at both the theory level and the structure level, universe-polymorphic and finite-variable lifting, quantifier-free parameter definability, and the primitive existential, literal-clause, and positive atomic-clause criteria for quantifier elimination.

**Main declarations**

- `FirstOrder.Language.Theory.Iff.of_models`, `FirstOrder.Language.Theory.Iff.mono`, `FirstOrder.Language.Theory.Iff.sup`, `FirstOrder.Language.Theory.Iff.inf`, `FirstOrder.Language.BoundedFormula.realize_listSup_append`, `FirstOrder.Language.BoundedFormula.realize_listInf_append`, `FirstOrder.Language.BoundedFormula.realize_listSup_map_listInf`, `FirstOrder.Language.BoundedFormula.ex_listSup`, `FirstOrder.Language.BoundedFormula.listSup_congr`, `FirstOrder.Language.BoundedFormula.listInf_congr`: semantic-equivalence monotonicity and Boolean congruence over theories together with list-connective realization and congruence laws.
- `FirstOrder.Language.Theory.HasQuantifierElimination`, `FirstOrder.Language.Theory.hasQuantifierElimination_iff_fin`, `FirstOrder.Language.Theory.HasQuantifierElimination.of_models`, `FirstOrder.Language.Theory.HasQuantifierElimination.mono`, `FirstOrder.Language.Theory.HasQuantifierElimination.exists_isQF`, `FirstOrder.Language.Structure.HasQuantifierElimination`, `FirstOrder.Language.Structure.hasQuantifierElimination_iff_fin`, `FirstOrder.Language.Structure.HasQuantifierElimination.exists_isQF`, `FirstOrder.Language.Theory.HasQuantifierElimination.structure_of_model`, `FirstOrder.Language.Structure.hasQuantifierElimination_iff_completeTheory`: theory-level and structure-level quantifier elimination, finite-variable reductions, universe-polymorphic free-variable lifting, and equivalence with quantifier elimination of $\mathrm{Th}(M)$.
- `Set.IsQFDefinable`, `Set.IsQFDefinable.mem_comp_embedding_iff`, `Set.empty_definable_iff_isQFDefinable`, `FirstOrder.Language.Structure.hasQuantifierElimination_iff_definable_iff_isQFDefinable`: quantifier-free definability over parameter subsets, Boolean algebra closure, embedding invariance, and the full biconditional characterizing structure-level quantifier elimination via coincidence of $\emptyset$-definable and $\emptyset$-quantifier-free definable sets.
- `FirstOrder.Language.Theory.hasQuantifierElimination_iff_ex_isQF`, `FirstOrder.Language.BoundedFormula.IsQF.exists_literal_dnf`, `FirstOrder.Language.Theory.hasQuantifierElimination_iff_ex_listInf_isLiteral`, `FirstOrder.Language.Theory.hasQuantifierElimination_iff_ex_listInf_isAtomic_of_neg_atomic`: primitive existential, literal-clause, and positive atomic-clause criteria for quantifier elimination.

**Literature-linked results**

- *theorem, exact match* — Quantifier elimination for theories and structures and quantifier-free parameter definability. (3 declarations; Hodges 1993; Marker 2002)
- *theorem, exact match* — Single-existential DNF criterion for quantifier elimination and equivalence with QF-definability of all definable sets. (4 declarations; Hodges 1993; Marker 2002; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### The First-Order Language of Strict Order and Linear Order Axioms

`PaperLib.ModelTheory.LinearOrder.StrictOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/LinearOrder/StrictOrder.lean) · 58 public theorems · 23 definitions · 744 lines

This module develops the relational strict-order language `FirstOrder.Language.strictOrder` (`{<}`), strict-ordered languages (`FirstOrder.Language.IsStrictOrdered`) with canonical injective language morphisms (`FirstOrder.Language.strictOrderLHom`), compatible strictly ordered structures (`FirstOrder.Language.StrictOrderedStructure`), strict-order embeddings and quantifier-free invariance, and the finite axiom systems `FirstOrder.Language.strictLinearOrderTheory` and `FirstOrder.Language.strictDLO` together with their semantic characterizations, `LinearOrder` recovery, and `(ℤ, <)` separating witness.

**Main declarations**

- `FirstOrder.Language.StrictOrderRel`, `FirstOrder.Language.strictOrder`, `FirstOrder.Language.IsStrictOrdered`, `FirstOrder.Language.strictOrderLHom`, `FirstOrder.Language.StrictOrderedStructure`: the relational strict-order signature `{<}`, strict-ordered languages, canonical injective language morphisms, and strictly ordered structures.
- `FirstOrder.Language.Term.bdLt`, `FirstOrder.Language.Term.bdLe`, `FirstOrder.Language.strictOrder.embeddingOfStrictOrderMap`, `FirstOrder.Language.strictOrder.embeddingOfOrderEmbedding`, `FirstOrder.Language.BoundedFormula.IsQF.realize_strictOrder_iff_of_lt_iff_lt`, `FirstOrder.Language.BoundedFormula.IsQF.realize_strictOrder_iff_of_orderEmbedding`: strict and weak inequality bounded formulas, strict-order embeddings, and quantifier-free invariance.
- `FirstOrder.Language.axiomO1`..`FirstOrder.Language.axiomO6`, `FirstOrder.Language.strictLinearOrderTheory`, `FirstOrder.Language.strictDLO`, `FirstOrder.Language.onTheory_strictOrderLHom_strictLinearOrderTheory`, `FirstOrder.Language.onTheory_strictOrderLHom_strictDLO`, `FirstOrder.Language.model_strictLinearOrderTheory_iff`, `FirstOrder.Language.linearOrderOfModelStrictLinearOrder`, `FirstOrder.Language.model_strictDLO_iff`, `FirstOrder.Language.model_strictDLO_iff_model_dlo`, `Int.model_strictLinearOrderTheory_strictOrder`, `Int.not_model_strictDLO_strictOrder`: axioms, theory pushforwards, semantic characterizations, canonical `LinearOrder` recovery, and `ℤ` separating witness.

**Literature-linked results**

- *theorem, exact match* — Relational strict-order language {&lt;}, strict total order axioms (O1-O3), strict DLO axioms (O1-O6), and model-class instance. (4 declarations; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — Equivalence of strict linear order / strict DLO models with LinearOrder / DenselyOrdered types and (Z, &lt;) separation. (5 declarations; Hodges 1993; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


