# Forcing

Area `PaperLib.SetTheory.Forcing` of DeepMind's PaperLib: 29 modules, 1,461 public theorems, 358 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 72 | Forcing Preorders, Compatibility, Separative Quotients, and Generic Filters |
| `BooleanCardinalSemantics` | 48 | Boolean-Valued Cardinal, Cofinality, and Continuum Semantics |
| `BooleanCompletion` | 73 | Regular Elements in Frames and Boolean Completions of Forcing Preorders |
| `BooleanSemantics` | 64 | Boolean-Valued First-Order Semantics, $\Delta_0$-Absoluteness, and the Maximum Principle |
| `BooleanValued` | 96 | Boolean-Valued Set Universes, Check Names, Mixing, and the Maximum Principle |
| `ChainCondition` | 49 | Chain Conditions, Knaster Posets, Finite-Support Products, and Cardinal Preservation |
| `ChainConditionPreservation` | 24 | Chain-Condition and Closure Preservation in Boolean-Valued Models |
| `Closure` | 69 | Closure, Distributivity, Baire Dense Intersections, and Product Forcing |
| `CodingPosets` | 56 | Club-Shooting, Almost-Disjoint Coding, and Independent Suslin Trees |
| `CohenCollapse` | 85 | Generalized Cohen Posets, Cohen Reals, and the Countable Lévy Collapse |
| `CohenModel` | 17 | Internal Cohen Forcing Posets and the Cohen Model |
| `CountableSplitting` | 5 | Forcing Equivalence of Countable Splitting Preorders with Cohen Forcing |
| `CrossIntersectingClique` | 29 | Coherent Unbounded Stabilization and Forced-Clique Fibered Forcing |
| `CrossIntersectingPoset` | 26 | Boolean-Valued $\sigma$-Separation and Todorčević's Cross-Intersecting Proper Poset |
| `EastonPreservation` | 6 | Cohen Continuum Forcing and Easton's Lemma |
| `ForcedProperFiber` | 22 | Forced Fiber Properness Criteria, Principal Cones, and Boolean-Valued Countable Collapse |
| `ForcingRelation` | 56 | The Forcing Relation, Generic Evaluation, and the Truth Lemma |
| `GenericUltrafilter` | 97 | Generic $V$-Ultrafilter Names, Nice Forcing Pairs, and Eisworth's Game Theorem |
| `GenericValuation` | 83 | Supremum-Preserving Ultrafilters, Generic Valuations, and the Forcing Truth Lemma |
| `HeytingValued/Basic` | 69 | Heyting-Valued Set Universes, Powerset, Check Absoluteness, and Refinable Frames |
| `HeytingValued/Formula` | 138 | First-Order Set Syntax, Restricted Negation-Free Formulas, and Constructive ZF Axioms |
| `InfiniteSunflower` | 10 | Uncountable Fiber Dichotomy and Finite-Support Root-Agreement Extraction |
| `IteratedProper` | 60 | Iterated Forcing, Shelah Proper Forcing, Martin's Axiom, and PFA |
| `LuzinSubfamily` | 36 | Luzin Subfamily Forcing and Two-Step Properness over Countably Closed Bases |
| `ModelSuitableFilter` | 8 | Internal Encoding of Filters on `ω` and Suitable Filter Witnesses in `ZFClass` |
| `ModelUltrafilter` | 63 | Boolean-Valued Ultrafilters, Relativized Filters, and Wimmers's Lemma |
| `ProductCCC` | 40 | Product c.c.c. Forcing and the c.c.c. Countable Covering Lemma |
| `WeaklyPrecipitousGame` | 56 | Suitable Ideal Parameters and the Weakly Precipitous Game $\Game(\mathbb{J})$ |
| `ZFCSoundness` | 4 | standard Lean axioms and Soundness in the Boolean-Valued Universe $V^{(B)}$ |

### Forcing Preorders, Compatibility, Separative Quotients, and Generic Filters

`PaperLib.SetTheory.Forcing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/Basic.lean) · 72 public theorems · 12 definitions · 801 lines

This module develops the order-theoretic foundation of forcing on an arbitrary preorder `(P, ≤)` in which `q ≤ p` signifies that `q` is a stronger condition extending `p`. We formalize compatibility of conditions, forcing antichains and maximal antichains, downward closures, density, density below a condition, predensity, separativity and the separative quotient poset, splitting (atomless) forcing preorders, `𝒟`-generic filters on `Order.PFilter P`, the Rasiowa–Sikorski theorem, generic avoidance of countable filter families on splitting preorders, and concrete separating witnesses on the finite binary tree `{0, 1}^{<ω}` (`Forcing.BinaryTreeCond`) and `(ℕ, ≤)`.

**Main declarations**

- `Forcing.Compat`: compatibility `∃ r, r ≤ p ∧ r ≤ q` of two forcing conditions.
- `Forcing.IsDense`, `Forcing.IsDenseBelow`, `Forcing.IsPredense`: density, density below a condition `p`, and predensity in a forcing preorder.
- `Forcing.isMaxAntichain_compat_iff`, `Forcing.exists_maxAntichain_compat_superset`, `Forcing.exists_maxAntichain_compat`: equivalence between maximal forcing antichains and predense forcing antichains, and Zorn existence of maximal antichain extensions.
- `Forcing.IsSeparative`, `Forcing.separativeSetoid`, `Forcing.SeparativeQuotient`, `Forcing.toSeparativeQuotient`: separative preorders and the canonical separative partial-order quotient preserving and reflecting compatibility and predensity.
- `Forcing.IsSplitting`: splitting (atomless) forcing preorders in which every condition admits two incompatible strengthenings.
- `Order.PFilter.IsGeneric`: `𝒟`-genericity of an order filter `G : Order.PFilter P`.
- `Forcing.exists_generic_pfilter_of_isDenseBelow`, `Forcing.exists_generic_pfilter`, `Forcing.exists_generic_pfilter_nat`: the Rasiowa–Sikorski theorem for countable families of sets dense below a given condition.
- `Forcing.isDense_compl_pfilter`, `Forcing.not_forall_isDense_isLowerSet_inter_nonempty`, `Forcing.exists_generic_pfilter_avoiding_countable`: open density of filter complements and existence of generic filters avoiding countably many prescribed filters on splitting preorders.
- `Forcing.BinaryTreeCond`, `Forcing.not_isSeparative_nat`, `Forcing.not_isSplitting_nat`: nontrivial positive and negative witnesses for separativity, splitting, density, predensity, and genericity.

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The Mathematics of Metamathematics*


### Boolean-Valued Cardinal, Cofinality, and Continuum Semantics

`PaperLib.SetTheory.Forcing.BooleanCardinalSemantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/BooleanCardinalSemantics.lean) · 48 public theorems · 25 definitions · 1,447 lines

We develop Boolean-valued predicates for functions, injections, surjections, bijections, cofinal maps, regular cardinals, cardinals, cofinalities, and continuum inequalities in the Boolean-valued model $V^{(B)}$ over an arbitrary complete Boolean algebra $B$, together with first-order $\mathcal{L}_{\in}$-formula bridges, Boolean-valued graph builders, and general cardinal/cofinality preservation reductions under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `Forcing.BVSet.bvOrdLe`, `Forcing.BVSet.bvIsFunc`, `Forcing.BVSet.bvIsInj`, `Forcing.BVSet.bvIsSurj`, `Forcing.BVSet.bvIsBij`, `Forcing.BVSet.bvIsCofinal`: Boolean truth values of function, bijection, and cofinality predicates in $V^{(B)}$.
- `Forcing.BVSet.bvIsRegular`, `Forcing.BVSet.bvIsCardinal`, `Forcing.BVSet.bvCofEq`, `Forcing.BVSet.bvContinuumGe`, `Forcing.BVSet.bvContinuumLe`, `Forcing.BVSet.bvContinuumEq`: Boolean-valued regularity, cardinality, cofinality, and continuum predicates.
- `Forcing.BVSet.isFuncFormula`, `Forcing.BVSet.funcCoveredByFormula`, `Forcing.BVSet.continuumGeFormula`, `Forcing.BVSet.continuumEqFormula`: first-order $\mathcal{L}_{\in}$-formulas and evaluation bridges.
- `Forcing.BVSet.mkBVGraph`, `Forcing.BVSet.bvIsCardinal_of_bvIsRegular`, `Forcing.BVSet.bvIsRegular_aleph0`, `Forcing.BVSet.bvIsCardinal_of_lt_aleph0`, `Forcing.BVSet.bvIsCardinal_of_forall_lt_regular`, `Forcing.BVSet.bvCofEq_of_bvIsRegular_cof`: graph builders and unconditional cardinal and cofinality preservation reductions in $V^{(B)}$.

**Sources**: [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Regular Elements in Frames and Boolean Completions of Forcing Preorders

`PaperLib.SetTheory.Forcing.BooleanCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/BooleanCompletion.lean) · 73 public theorems · 7 definitions · 762 lines

Every forcing preorder `(P, ≤)` embeds densely (up to separative quotient) into a complete Boolean algebra via its regular open algebra `Forcing.RegularOpenAlgebra P = Heyting.Regular (LowerSet P)`. Building on the Glivenko–Tarski complete Boolean algebra structure on `Heyting.Regular α` for arbitrary frames (`[Order.Frame α]`) from `PaperLib.Order.BooleanAlgebra.Sikorski` (re-exported via `public import`), we supply the complementary `toRegular` preservation and doubly indexed infimum/supremum API and specialize it to the frame `LowerSet P` of downward-closed (open) subsets of `P`.

**Main declarations**

- `Heyting.IsRegular.biInf`, `Heyting.Regular.coe_iSup₂`: doubly indexed infimum regularity and doubly indexed supremum coercion in `Heyting.Regular α` (extending `Heyting.isRegular_sInf`, `Heyting.Regular.instInfSet`, `Heyting.Regular.instSupSet`, `Heyting.Regular.instCompleteLattice`, `Heyting.Regular.instCompleteBooleanAlgebra`, `Heyting.Regular.coe_sSup`, `Heyting.Regular.coe_sInf`, `Heyting.Regular.coe_iSup`, and `Heyting.Regular.coe_iInf` from `PaperLib.Order.BooleanAlgebra.Sikorski`, re-exported via `public import`).
- `Heyting.Regular.toRegular_bot`, `Heyting.Regular.toRegular_top`, `Heyting.Regular.toRegular_inf`, `Heyting.Regular.toRegular_sup`, `Heyting.Regular.toRegular_compl`, `Heyting.Regular.toRegular_sSup`, `Heyting.Regular.toRegular_iSup`, `Heyting.Regular.toRegular_iSup₂`: preservation laws for `Heyting.Regular.toRegular`.
- `LowerSet.mem_compl_compl_iff`, `LowerSet.mem_compl_compl_iff_forall`, `LowerSet.isRegular_iff`: double-complement density and regularity formulas on `LowerSet P` (building on `LowerSet.mem_himp_iff` and `LowerSet.mem_compl_iff_forall` from `PaperLib.Order.UpperLower.Functoriality`, re-exported via `public import`, together with the explicit-binder compatibility lemma `LowerSet.mem_compl`).
- `Forcing.RegularOpenAlgebra`, `Forcing.NonzeroRegularOpen`, `Forcing.toRegularOpen`, `Forcing.toNonzeroRegularOpen`: the regular open complete Boolean algebra `RO(P)`, its poset `RO(P)⁺` of nonzero elements, and the canonical monotone map `e_P`.
- `Forcing.exists_toRegularOpen_le`, `Forcing.exists_toNonzeroRegularOpen_le`, `Forcing.eq_biSup_toRegularOpen`: dense embedding and canonical join representation in `RO(P)`.
- `Forcing.forall_toRegularOpen_le_imp_iff_isSeparative`, `Forcing.toRegularOpenOrderEmbedding`, `Forcing.toNonzeroRegularOpenOrderEmbedding`: separativity and order-embedding characterizations.
- `Forcing.biSup_toRegularOpen_eq_top_iff_isPredense`, `Forcing.biSup_toRegularOpen_eq_top_of_isDense`, `Forcing.isMaxAntichain_compat_iff_partition_of_unity`: predensity and maximal antichain partition-of-unity characterizations in `RO(P)`.
- `Forcing.properBranchesLowerSet`, `Forcing.not_isRegular_properBranchesLowerSet`, `Forcing.isRegular_falseBranch_binaryTreeCond`, `Forcing.bot_lt_and_lt_top_toRegularOpen_false_binaryTreeCond`, `Forcing.not_injective_toRegularOpen_nat`: nontrivial separating witnesses on `BinaryTreeCond` and `ℕ`.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*


### Boolean-Valued First-Order Semantics, $\Delta_0$-Absoluteness, and the Maximum Principle

`PaperLib.SetTheory.Forcing.BooleanSemantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/BooleanSemantics.lean) · 64 public theorems · 13 definitions · 967 lines

We develop full first-order $\mathcal{L}_{\in}$-semantics in the Boolean-valued universe $V^{(B)}$ (`Forcing.BVSet`), together with the poset-valued name interface `Forcing.PName` over arbitrary forcing preorders `(P, ≤)` via the regular-open Boolean completion `Forcing.RegularOpenAlgebra P`.

**Main declarations**

- `Forcing.SetSentence`: closed sentences in the first-order language `FirstOrder.Language.set`.
- `Forcing.PName`, `Forcing.PName.toBVSet`, `Forcing.exists_pname_bvEq_eq_top`, `Forcing.PName.checkPSet`, `Forcing.PName.checkPName`, `Forcing.PName.toBVSet_checkPName`: $\mathbb{P}$-names, their embedding into $V^{(\mathrm{RO}(\mathbb{P}))}$, surjectivity up to Boolean equality `⊤`, and check names of ground sets.
- `Forcing.BVSet.bvTermVal`, `Forcing.BVSet.bvVal`, `Forcing.bvTruth`: recursive first-order Boolean truth valuation $\llbracket \varphi \rrbracket_B \in B$ and its substitution, variable-lifting, and quantifier-collapse laws.
- `Forcing.BVSet.le_bvVal_of_le_bvEq`, `Forcing.BVSet.bvVal_congr_snoc`, `Forcing.BVSet.isExtensional_bvVal_snoc`, `Forcing.BVSet.bvVal_bdAll_eq_iInf_dom`, `Forcing.BVSet.bvVal_bdEx_eq_iSup_dom`, `Forcing.BVSet.bvVal_ex_witness`: general Boolean equality congruence, bounded-quantifier domain collapse, and the Maximum Principle for first-order formulas.
- `Forcing.BVSet.bvMem_checkZF_eq_biSup`, `Forcing.BVSet.bvVal_checkZF_delta0_dichotomy`, `Forcing.BVSet.bvVal_checkZF_isDelta0_eq_top_iff`, `Forcing.bvTruth_isDelta0_eq_top_iff`: $\Delta_0$-absoluteness on check names.
- `Forcing.BVSet.bvPowerset`, `Forcing.BVSet.bvMem_bvPowerset`, `Forcing.BVSet.bvOPair`, `Forcing.BVSet.bvEq_pair_of_le`, `Forcing.BVSet.bvEq_bvOPair_of_le`, `Forcing.BVSet.bvEq_bvOPair_le`: Boolean powerset and Kuratowski ordered-pair names in $V^{(B)}$.
- Concrete non-degenerate witnesses on `RegularOpenAlgebra BinaryTreeCond` exhibiting both two-valued $\Delta_0$ sentence truth values and genuinely intermediate Boolean truth values strictly between `⊥` and `⊤`.

**Sources**: [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Boolean-Valued Set Universes, Check Names, Mixing, and the Maximum Principle

`PaperLib.SetTheory.Forcing.BooleanValued` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/BooleanValued.lean) · 96 public theorems · 18 definitions · 872 lines

Given a complete Boolean algebra $B$, this module constructs the Scott–Solovay Boolean-valued universe $V^{(B)}$ (`Forcing.BVSet B`) of $B$-names together with syntactic ordinal ranks, hereditarily countably indexed names and hereditary syntactic subterm sets, the mutually recursive Boolean truth values $\llbracket x = y \rrbracket$ (`Forcing.BVSet.bvEq`) and $\llbracket x \in y \rrbracket$ (`Forcing.BVSet.bvMem`), $B$-extensional predicates (`Forcing.BVSet.IsExtensional`), Boolean extensionality, the Boolean ZFC constructions of empty set, unordered pair, singleton, union, and separation, two-valued check-name faithfulness for `PSet` and `ZFSet`, disjoint Boolean mixing, and the Maximum Principle (existential fullness of $V^{(B)}$).

**Main declarations**

- `Forcing.BVSet`: Inductive universe $V^{(B)}$ of $B$-names $\langle I, f, w \rangle$
- `Forcing.BVSet.rank`: Syntactic ordinal rank $\sup_{i \in I} (\mathrm{rank}(f(i)) + 1)$
- `Forcing.BVSet.IsHereditarilyCountable`: Names with hereditarily countable index domains
- `Forcing.BVSet.subterms`: Hereditary set of syntactic constituent subterms of a $B$-name
- `Forcing.BVSet.bvEq`: Boolean equality truth value $\llbracket x = y \rrbracket \in B$
- `Forcing.BVSet.bvMem`: Boolean membership truth value $\llbracket x \in y \rrbracket \in B$
- `Forcing.BVSet.IsExtensional`: $B$-extensional predicates $\Phi : V^{(B)} \to B$
- `Forcing.BVSet.empty`, `Forcing.BVSet.pair`, `Forcing.BVSet.singleton`, `Forcing.BVSet.bvUnion`, `Forcing.BVSet.bvSep`: Boolean ZFC set operations in $V^{(B)}$
- `Forcing.BVSet.check`, `Forcing.BVSet.checkZF`: Canonical check-name embeddings of `PSet` and `ZFSet` into $V^{(B)}$
- `Forcing.BVSet.mix`, `Forcing.BVSet.le_bvEq_mix`: Disjoint Boolean mixing and the Mixing Lemma
- `Forcing.BVSet.exists_bvSet_eq_iSup`: The Maximum Principle attaining $\bigvee_x \Phi(x)$

**Sources**: [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Chain Conditions, Knaster Posets, Finite-Support Products, and Cardinal Preservation

`PaperLib.SetTheory.Forcing.ChainCondition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/ChainCondition.lean) · 49 public theorems · 7 definitions · 854 lines

This module develops forcing chain conditions, the countable chain condition (`ccc`), the Knaster property (Property K), permanence under products and finite-support products, invariance under separative quotients and regular open Boolean completions, and ground-value approximation and regular-cardinal preservation on preorders `(P, ≤)` in which `q ≤ p` signifies that `q` is a stronger condition extending `p`:

1. **Chain conditions, `ccc`, and the Knaster property**: `Forcing.HasChainCondition P κ` (`#A < κ` for every forcing antichain `A ⊆ P`), `Forcing.HasCCC P` (`A.Countable` for every forcing antichain `A ⊆ P`), equivalence `Forcing.hasChainCondition_aleph_one_iff_hasCCC` at `ℵ₁`, `Forcing.IsKnaster P` (every uncountable `S ⊆ P` contains an uncountable pairwise compatible `T ⊆ S`), equivalence between `T.Pairwise Compat` and `∀ p ∈ T, ∀ q ∈ T, Compat p q` (`Forcing.pairwise_compat_iff_forall`), and automatic `IsKnaster` / `HasCCC` instances for countable preorders.
2. **Knaster permanence, finite-support products, and Boolean completion invariance**: `Forcing.IsKnaster.hasCCC`, binary product permanence `Forcing.hasCCC_prod_of_isKnaster_left`, `Forcing.hasCCC_prod_of_isKnaster_right`, and `Forcing.instIsKnasterProd` via the uncountable fiber-or-section dichotomy, Shanin root-agreement permanence for arbitrary finite-support products of countable preorders with greatest elements (`Forcing.instIsKnasterFinSupportProd`, `Forcing.instHasCCCFinSupportProd`), and dense compatibility-reflecting invariance across `Forcing.NonzeroRegularOpen P` and `Forcing.SeparativeQuotient P` (`Forcing.hasChainCondition_nonzeroRegularOpen_iff`, `Forcing.hasCCC_nonzeroRegularOpen_iff`, `Forcing.isKnaster_nonzeroRegularOpen_iff`).
3. **Ground-value bounding and preservation of regular cardinals**: the candidate ground-value set `Forcing.candidateValues R x = {y | ∃ p, R p x y}` of a single-valued forcing relation `R`, universe-polymorphic and same-universe `< κ` cardinality bounds (`Forcing.lift_card_candidateValues_lt`, `Forcing.card_candidateValues_lt`), regular union bounding `#(⋃ x, candidateValues R x) < κ` and non-surjectivity onto sets of cardinality `≥ κ` (`Forcing.card_iUnion_candidateValues_lt`, `Forcing.nonempty_compl_iUnion_candidateValues`, `Forcing.exists_forall_not_rel_of_hasChainCondition`), and vanishing of Boolean surjectivity truth values `(⨅ y : Y, ⨆ x : X, u x y) = ⊥` in complete Boolean algebras whose nonzero poset satisfies `κ`-cc (`Forcing.iInf_iSup_eq_bot_of_hasChainCondition`).
4. **Concrete `[Nontrivial]` positive and negative witnesses**: countability, `IsKnaster`, `HasCCC`, and failure of `ℵ₀`-cc on `Forcing.BinaryTreeCond`; uncountability, splitting, `IsKnaster`, and `HasCCC` on the finite-support product `FinSupportProd (fun _ : Set ℕ ↦ BinaryTreeCond)`; and failure of `HasCCC`, `ℵ₁`-cc, and `IsKnaster` on the nontrivial nonzero power-set poset `{s : Set (Set ℕ) // s ≠ ⊥}`.

**Main declarations**

- `Forcing.HasChainCondition`, `Forcing.HasCCC`, `Forcing.IsKnaster`: the `κ`-chain condition, countable chain condition, and Knaster property on forcing preorders.
- `Forcing.hasChainCondition_aleph_one_iff_hasCCC`, `Forcing.pairwise_compat_iff_forall`, `Forcing.isKnaster_iff_forall`: `ℵ₁` characterization of `HasCCC` and all-pairs formulation of `IsKnaster`.
- `Forcing.instHasCCCOfCountable`, `Forcing.instIsKnasterOfCountable`, `Forcing.IsKnaster.hasCCC`, `Forcing.instHasCCCOfIsKnaster`: countable and Knaster implication hierarchy.
- `Forcing.hasCCC_prod_of_isKnaster_left`, `Forcing.hasCCC_prod_of_isKnaster_right`, `Forcing.instIsKnasterProd`: binary product permanence of `HasCCC` and `IsKnaster`.
- `Forcing.instIsKnasterFinSupportProd`, `Forcing.instHasCCCFinSupportProd`: Knaster property and `ccc` for finite-support products of countable preorders with `⊤`.
- `Forcing.hasChainCondition_nonzeroRegularOpen_iff`, `Forcing.hasCCC_nonzeroRegularOpen_iff`, `Forcing.isKnaster_nonzeroRegularOpen_iff`, `Forcing.hasChainCondition_separativeQuotient_iff`, `Forcing.hasCCC_separativeQuotient_iff`, `Forcing.isKnaster_separativeQuotient_iff`: invariance of chain conditions and the Knaster property under Boolean completions and separative quotients.
- `Forcing.candidateValues`, `Forcing.lift_card_candidateValues_lt`, `Forcing.card_candidateValues_lt`, `Forcing.card_iUnion_candidateValues_lt`, `Forcing.nonempty_compl_iUnion_candidateValues`, `Forcing.exists_forall_not_rel_of_hasChainCondition`, `Forcing.iInf_iSup_eq_bot_of_hasChainCondition`, `Forcing.iInf_iSup_eq_bot_of_disjoint`: ground-value approximation and regular-cardinal non-collapse under `κ`-cc.
- `Forcing.instCountableBinaryTreeCond`, `Forcing.not_hasChainCondition_aleph0_binaryTreeCond`, `Forcing.isSplitting_finSupportProd_of_isSplitting`, `Forcing.not_countable_finSupportProd_set_nat_binaryTreeCond`, `Forcing.nontrivial_uncountable_isKnaster_finSupportProd`, `Forcing.not_hasCCC_nonzeroPowerset_set_nat`, `Forcing.not_isKnaster_nonzeroPowerset_set_nat`, `Forcing.nontrivial_not_hasCCC_nonzeroPowerset_set_nat`: nontrivial positive and negative witnesses.

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Comfort & Negrepontis 1982](https://doi.org/10.1017/cbo9780511897337), *Chain Conditions in Topology*


### Chain-Condition and Closure Preservation in Boolean-Valued Models

`PaperLib.SetTheory.Forcing.ChainConditionPreservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/ChainConditionPreservation.lean) · 24 public theorems · 5 definitions · 1,363 lines

We establish the $\kappa$-chain-condition approximation lemma, cardinal and cofinality preservation above $\kappa$ for $\kappa$-cc forcing (and for all cardinals and cofinalities under ccc), bounded-sequence ground realization and cardinal/cofinality preservation up to $\kappa$ under ${<}\kappa$-closure, and the Boolean-valued Cantor–Schröder–Bernstein theorem under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `Forcing.exists_ground_cover_of_hasChainCondition`, `Forcing.bvIsRegular_of_hasChainCondition`, `Forcing.bvCofEq_of_hasChainCondition`, `Forcing.bvIsCardinal_of_hasChainCondition`, `Forcing.bvIsRegular_of_hasCCC`, `Forcing.bvCofEq_of_hasCCC`, `Forcing.bvIsCardinal_of_hasCCC`: $\kappa$-cc approximation lemma and cardinal/cofinality preservation.
- `Forcing.isDense_exists_checkZF_eq_of_isClosedBelow`, `Forcing.bvIsRegular_of_isClosedBelow`, `Forcing.bvCofEq_of_isClosedBelow`, `Forcing.bvIsCardinal_of_isClosedBelow`: bounded-sequence ground realization and cardinal/cofinality preservation under ${<}\kappa$-closure.
- `Forcing.bvContinuumEq_of_bvContinuumGe_of_bvContinuumLe`: Boolean-valued Cantor–Schröder–Bernstein theorem for continuum bounds.

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*


### Closure, Distributivity, Baire Dense Intersections, and Product Forcing

`PaperLib.SetTheory.Forcing.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/Closure.lean) · 69 public theorems · 14 definitions · 1,106 lines

This module develops downward chain closure, directed closure, dense-open distributivity, ground sequence realization, and binary, full, and bounded-support product constructions on forcing preorders `(P, ≤)` in which `q ≤ p` signifies that `q` is a stronger condition extending `p`:

1. **Closure and distributivity classes**: `ω`-closure (`Forcing.IsOmegaClosed`), ordinal `< κ`-chain closure (`Forcing.IsClosedBelow`), `< κ`-directed closure (`Forcing.IsDirectedClosedBelow`), `ω`-distributivity (`Forcing.IsOmegaDistributive`), and `< κ`-distributivity (`Forcing.IsDistributiveBelow`), with monotonicity in `κ` and base finite-intersection closure below `ℵ₀`.
2. **Baire dense-open intersections, hierarchy equivalences, and ground sequence realization**: finite intersections of dense lower sets (`Forcing.IsDense.inter_of_isLowerSet`, `Forcing.isDense_biInter_finset`), `κ`-directed closure implying `κ`-closure (`Forcing.IsDirectedClosedBelow.isClosedBelow`), equivalence of `ℵ₁`-closure with `ω`-closure (`Forcing.isClosedBelow_aleph_one_iff_isOmegaClosed`) and `< ℵ₁`-distributivity with `ω`-distributivity (`Forcing.isDistributiveBelow_aleph_one_iff_isOmegaDistributive`), transfinite Baire recursion deriving `< κ`-distributivity from `κ`-closure (`Forcing.IsClosedBelow.isDistributiveBelow`, `Forcing.IsOmegaClosed.isOmegaDistributive`), and ground choice realization for `< κ`-indexed families of downward-persistent densely deciding relations (`Forcing.exists_ground_choice_of_isDistributiveBelow`, `Forcing.exists_ground_seq_of_isOmegaClosed`).
3. **Binary, full, and `< κ`-support product forcing**: coordinatewise compatibility and dense Cartesian products on `P × Q` (`Forcing.compat_prod_iff`, `Forcing.IsDense.prod`; openness of `D₁ ×ˢ D₂` is Mathlib's `IsLowerSet.prod`), filter projections `Order.PFilter.fst` and `Order.PFilter.snd` with `G = G.fst ×ˢ G.snd` (`Order.PFilter.coe_eq_fst_prod_snd`) and projected genericity (`Order.PFilter.IsGeneric.fst`, `Order.PFilter.IsGeneric.snd`), closure preservation on full products `∀ i, P i`, the `< κ`-support product `Forcing.BoundedSupportProd` and finite-support product `Forcing.FinSupportProd`, coordinatewise compatibility in `Forcing.FinSupportProd` (`Forcing.compat_finSupportProd_iff`), and regular-cardinal closure preservation (`Forcing.isClosedBelow_boundedSupportProd`, `Forcing.isDirectedClosedBelow_boundedSupportProd`).
4. **Concrete `[Nontrivial]` witnesses**: positive closure and distributivity witnesses on `(ℕ, ≤)` and `BoundedSupportProd ℵ₁` over `WithTop ℕ`, contrasted with negative witnesses on `ℕᵒᵈ` (`(ℕ, ≥)`) and the Cohen binary tree `Forcing.BinaryTreeCond`.

**Main declarations**

- `Forcing.IsOmegaClosed`, `Forcing.IsClosedBelow`, `Forcing.IsDirectedClosedBelow`: countable chain closure, `< κ`-ordinal chain closure, and `< κ`-directed closure of a forcing preorder.
- `Forcing.IsOmegaDistributive`, `Forcing.IsDistributiveBelow`: density of countable and `< κ`-sized intersections of dense lower (open) sets.
- `Forcing.IsDense.inter_of_isLowerSet`, `Forcing.isDense_biInter_finset`, `Forcing.isDense_iInter_finite`: finite intersections of dense lower sets are dense.
- `Forcing.IsDirectedClosedBelow.isClosedBelow`, `Forcing.isClosedBelow_aleph_one_iff_isOmegaClosed`, `Forcing.isDistributiveBelow_aleph_one_iff_isOmegaDistributive`: hierarchy implications and `ℵ₁` characterizations of `ω`-closure and `ω`-distributivity.
- `Forcing.IsClosedBelow.isDistributiveBelow`, `Forcing.IsOmegaClosed.isOmegaDistributive`: transfinite Baire theorem that `κ`-closure implies `< κ`-distributivity.
- `Forcing.exists_ground_choice_of_isDistributiveBelow`, `Forcing.exists_ground_seq_of_isOmegaDistributive`, `Forcing.exists_ground_seq_of_isOmegaClosed`: ground-model realization of `< κ`-sequences and `ℕ`-sequences under distributivity and `ω`-closure.
- `Forcing.compat_prod_iff`, `Forcing.IsDense.prod`, `Order.PFilter.fst`, `Order.PFilter.snd`, `Order.PFilter.coe_eq_fst_prod_snd`, `Order.PFilter.IsGeneric.fst`, `Order.PFilter.IsGeneric.snd`: binary product compatibility, density, filter decomposition, and projected genericity.
- `Forcing.support`, `Forcing.BoundedSupportProd`, `Forcing.FinSupportProd`, `Forcing.compat_finSupportProd_iff`, `Forcing.isClosedBelow_boundedSupportProd`, `Forcing.isDirectedClosedBelow_boundedSupportProd`: `< κ`-support and finite-support products, coordinatewise compatibility, and closure under regular cardinals.
- `Forcing.isOmegaClosed_nat`, `Forcing.isDirectedClosedBelow_nat`, `Forcing.not_isOmegaClosed_orderDual_nat`, `Forcing.not_isOmegaClosed_binaryTreeCond`, `Forcing.not_isOmegaDistributive_binaryTreeCond`: nontrivial positive and negative witnesses.

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Club-Shooting, Almost-Disjoint Coding, and Independent Suslin Trees

`PaperLib.SetTheory.Forcing.CodingPosets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/CodingPosets.lean) · 56 public theorems · 11 definitions · 1,491 lines

This module formalizes three canonical forcing and tree-combinatorial constructions over $\omega_1$, together with their structural, chain-condition, distributivity, and generic-object properties under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Baumgartner–Harrington–Kleinberg club-shooting forcing (`PaperLib.Forcing.ClubShootCond`)**: For a linear order $\Omega$ and $S \subseteq \Omega$, conditions in $\mathbb{P}_S$ are subsets $p \subseteq S$ closed under existing nonempty directed suprema (`DirSupClosed p`) that are either empty or have a greatest element (`p.Nonempty → ∃ m, IsGreatest p m`), ordered by end-extension. We prove `SetLike`, `PartialOrder`, `OrderTop` (`⊤ = ∅`), equivalence with boundedness above (`ofBddAbove`, `exists_greatest_iff_bddAbove_of_dirSupClosed`), countability on $\omega_1$, one-point extensions, cofinal density, splitting, generic club closure (`genericClub`), the forcing $\omega_1$-club name `genericClubName`, non-preservation of stationary subsets on costationary sets, $\omega$-closure on clubs, Baumgartner–Harrington–Kleinberg $\omega$-distributivity on stationary subsets of $\omega_1$, and a sharpness witness on non-limit countable ordinals.
2. **Jensen–Solovay almost-disjoint coding forcing (`PaperLib.Forcing.ADCodeCond`)**: Given an indexed almost-disjoint family $F = (f_\alpha)_{\alpha \in I}$ of infinite subsets of $\mathbb{N}$ (with witness `isIndexedADFamily_odd_pow_two`) and $X \subseteq I$, conditions are pairs $(r, R) \in \mathrm{Finset}\;\mathbb{N} \times \mathrm{Finset}\;I$ with the standard restraint order. We prove `Preorder`, `OrderTop`, `[Nontrivial]`, `IsKnaster`, `HasCCC`, density, and the generic coding equivalence `finite_codingReal_inter_iff`.
3. **Normal linear-order maps and independent families of Suslin trees (`PaperLib.Order.FinTreeProd`, `PaperLib.Order.IsIndependentSuslinFamily`)**: Equivalence of `Order.IsNormal` with `StrictMono` and `LeftOrdContinuous`, clubness of normal ranges on well-founded linear orders (`isClub_range_of_isNormal`), order-isomorphism invariance of Suslin trees (`isSuslinTree_of_orderIso`, `isSuslinTree_iff_of_orderIso`), levelwise finite tree products `FinTreeProd`, and `IsIndependentSuslinFamily`.

**Main definitions**

- `PaperLib.Forcing.ClubShootCond`, `PaperLib.Forcing.ClubShootCond.ofBddAbove`, `PaperLib.Forcing.ClubShootCond.genericClub`, `PaperLib.Forcing.ClubShootCond.genericClubName`.
- `PaperLib.Forcing.IsIndexedADFamily`, `PaperLib.Forcing.ADCodeCond`, `PaperLib.Forcing.ADCodeCond.codingReal`.
- `PaperLib.Order.FinTreeProd`, `PaperLib.Order.IsIndependentSuslinFamily`.

**Main results**

- `PaperLib.Forcing.ClubShootCond.exists_greatest_iff_bddAbove_of_dirSupClosed`, `PaperLib.Forcing.ClubShootCond.countable_of_omegaOne`, `PaperLib.Forcing.ClubShootCond.exists_le_with_point`, `PaperLib.Forcing.ClubShootCond.isDense_exists_ge`, `PaperLib.Forcing.ClubShootCond.isDense_exists_gt`, `PaperLib.Forcing.ClubShootCond.isSplitting_of_isCofinal`, `PaperLib.Forcing.ClubShootCond.isClub_genericClub`, `PaperLib.Forcing.ClubShootCond.isForcingClubName_genericClubName`,
- `PaperLib.Forcing.ClubShootCond.not_preservesStationaryOmegaOne`, `PaperLib.Forcing.ClubShootCond.isOmegaClosed_of_isClub`, `PaperLib.Forcing.ClubShootCond.isOmegaDistributive_of_isStationary`, `PaperLib.Forcing.ClubShootCond.not_isOmegaDistributive_notIsSuccLimit_omegaOne`.
- `PaperLib.Forcing.isIndexedADFamily_odd_pow_two`, `PaperLib.Forcing.ADCodeCond.instIsKnaster`, `PaperLib.Forcing.ADCodeCond.instHasCCC`, `PaperLib.Forcing.ADCodeCond.finite_codingReal_inter_iff`.
- `PaperLib.Order.isNormal_iff_strictMono_and_leftOrdContinuous`, `PaperLib.Order.isClub_range_of_isNormal`, `PaperLib.Order.isSuslinTree_iff_of_orderIso`, `PaperLib.Order.isSetTheoreticTree_finTreeProd`, `PaperLib.Order.IsIndependentSuslinFamily.isSuslinTree`, `PaperLib.Order.IsIndependentSuslinFamily.comp_injective`.

**Sources**: [Jensen & Solovay 1970](https://doi.org/10.1016/s0049-237x(08)71932-3), *Some Applications of Almost Disjoint Sets*; [Baumgartner, Harrington & Kleinberg 1976](https://doi.org/10.1017/s0022481200051550), *Adding a closed unbounded set*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Generalized Cohen Posets, Cohen Reals, and the Countable Lévy Collapse

`PaperLib.SetTheory.Forcing.CohenCollapse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/CohenCollapse.lean) · 85 public theorems · 16 definitions · 1,041 lines

This module formalizes partial-function forcing posets `Add(κ, I, Y)` (`Forcing.AddPoset`) on `PFun I Y` (`I →. Y`), specializing to Cohen forcing `Cohen(I) = Add(ℵ₀, I × ℕ, Bool)` (`Forcing.CohenPoset`) and the countable Lévy collapse `Col(ω, X) = Add(ℵ₀, ℕ, X)` (`Forcing.LevyCollapse`):

1. **Generalized Cohen poset `Add(κ, I, Y)`**: partial functions `p : I →. Y` with `#(p.Dom) < κ` ordered by reverse extension (`q ≤ p` iff `p.Dom ⊆ q.Dom` and `q` agrees with `p` on `p.Dom`), greatest element `∅` when `0 < κ`, single-point conditions `AddPoset.single` when `1 < κ`, agreeing binary unions `AddPoset.union` forming greatest lower bounds when `ℵ₀ ≤ κ`, and single-point domain extensions `AddPoset.extend`.
2. **Compatibility, separativity, splitting, and regular closure**: characterization of `Forcing.Compat` as agreement on overlapping domains when `ℵ₀ ≤ κ` (`Forcing.compat_iff_agreeOn_inter`), separativity when `2 ≤ #Y` (`[Nontrivial Y]`, `Forcing.isSeparative_addPoset`), splitting when `κ ≤ #I` and `[Nontrivial Y]` (`Forcing.isSplitting_addPoset`), and `κ`-directed closure, `κ`-closure, and `< κ`-distributivity for regular `κ` (`Forcing.isDirectedClosedBelow_addPoset`, `Forcing.isClosedBelow_addPoset`, `Forcing.isDistributiveBelow_addPoset`).
3. **Bounded-support product isomorphism, Knaster property, and countable antichains**: canonical order isomorphism `AddPoset κ I Y ≃o BoundedSupportProd κ (fun _ : I ↦ (Part Y)ᵒᵈ)` (`Forcing.addPosetOrderIsoBoundedSupportProd`, specialized at `ℵ₀` to `Forcing.addPosetAleph0OrderIsoFinSupportProd`), Shanin root-agreement extraction of uncountable pairwise-compatible subsets in `AddPoset ℵ₀ I Y` for countable `Y` and arbitrary `I` (`Forcing.exists_uncountable_pairwise_compat_addPoset_aleph0`), and countability of all forcing antichains in `AddPoset ℵ₀ I Y` (`Forcing.countable_of_isAntichain_compat_addPoset_aleph0`).
4. **Adjoining `I`-many distinct Cohen reals and collapsing `X` to `ℕ`**: open density of the totality sets `Forcing.cohenTotalitySet` and separation sets `Forcing.cohenSepSet` in `Forcing.CohenPoset I`, extraction of an injective `I`-indexed family `Forcing.cohenReal : I → ℕ → Bool` from any generic filter meeting them, open density of the domain sets `Forcing.levyDomSet` and range sets `Forcing.levyRangeSet` in `Forcing.LevyCollapse X`, extraction of a generic surjection `Forcing.levyCollapseFun : ℕ → X`, and existence of uncountable forcing antichains in `Forcing.LevyCollapse X` whenever `X` is uncountable (`Forcing.exists_uncountable_isAntichain_compat_levyCollapse`).

**Main declarations**

- `Forcing.AddPoset`, `Forcing.CohenPoset`, `Forcing.LevyCollapse`: generalized Cohen poset `Add(κ, I, Y)`, Cohen poset `Cohen(I)`, and countable Lévy collapse `Col(ω, X)`.
- `Forcing.AddPoset.le_iff_dom_subset_and_fn_eq`, `Forcing.AddPoset.le_iff_forall_mem`, `Forcing.AddPoset.empty`, `Forcing.AddPoset.single`, `Forcing.AddPoset.union`, `Forcing.AddPoset.isGLB_pair_union`: reverse-extension order characterizations, empty/top, singleton, and binary-union greatest lower bounds.
- `Forcing.compat_iff_agreeOn_inter`, `Forcing.isSeparative_addPoset`, `Forcing.isSplitting_addPoset`: domain-overlap compatibility, separativity, and splitting.
- `Forcing.isDirectedClosedBelow_addPoset`, `Forcing.isClosedBelow_addPoset`, `Forcing.isDistributiveBelow_addPoset`: regular-cardinal directed closure, chain closure, and distributivity of `Add(κ, I, Y)`.
- `Forcing.addPosetOrderIsoBoundedSupportProd`, `Forcing.addPosetAleph0OrderIsoFinSupportProd`, `Forcing.instIsKnasterAddPosetAleph0`, `Forcing.instHasCCCAddPosetAleph0`, `Forcing.exists_uncountable_pairwise_compat_addPoset_aleph0`, `Forcing.countable_of_isAntichain_compat_addPoset_aleph0`: finite-support product order isomorphism, Knaster property, and countable chain condition of `Add(ℵ₀, I, Y)`.
- `Forcing.cohenTotalitySet`, `Forcing.cohenSepSet`, `Forcing.cohenReal`, `Forcing.cohenReal_eq_fn`, `Forcing.cohenReal_injective`: dense open totality/separation sets and injective generic Cohen reals.
- `Forcing.levyDomSet`, `Forcing.levyRangeSet`, `Forcing.levyCollapseFun`, `Forcing.levyCollapseFun_eq_fn`, `Forcing.levyCollapseFun_surjective`, `Forcing.not_hasCCC_levyCollapse`, `Forcing.exists_uncountable_isAntichain_compat_levyCollapse`: generic Lévy collapse surjection and failure of the countable chain condition for uncountable `X`.

**Sources**: [Cohen 1963](https://doi.org/10.1073/pnas.50.6.1143), *The Independence of the Continuum Hypothesis*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Internal Cohen Forcing Posets and the Cohen Model

`PaperLib.SetTheory.Forcing.CohenModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/CohenModel.lean) · 17 public theorems · 4 definitions · 310 lines

This module formalizes the internal Cohen forcing poset $\mathrm{Fn}^M(I, 2)$ inside a class `M : ZFClass.{u}` together with the canonical set-theoretic predicates for Cohen generic extensions and the Cohen model obtained by adding $\omega_2$ Cohen reals to a model of $\mathrm{ZFC} + \mathsf{CH}$ (Cohen 1963; Kunen 1980, Ch. VII, §5; Jech 2003, Ch. 15), proved under standard Lean axioms:

1. **Internal Cohen forcing preorder (`ZFClass.cohenForcingPoset`, `ZFClass.cohenForcingLe`)**: the set $\mathrm{Fn}^M(I, 2)$ of $M$-finite partial functions $I \rightharpoonup_{\mathrm{fin}} \{0, 1\}$ inside $M$, ordered by reverse inclusion $q \le p \iff p \subseteq q$ with top element $\emptyset$, together with `M`-membership and forcing-preorder verification.
2. **Cohen-extension and Cohen-model hypotheses (`ZFClass.IsCohenExtensionAt`, `ZFClass.IsCohenModel`)**: canonical independent set-theoretic predicates characterizing $\kappa$-Cohen extensions over $\mathrm{ZFC} + \mathsf{CH}$ and asserting that the ambient universe `Set.univ : ZFClass.{u}` is an $\omega_2^M$-Cohen generic extension $M[G]$.
3. **Countable-model consistency and boundary witnesses (`ZFClass.exists_countable_cohenExtension`, `ZFClass.isCohenExtensionAt_zero_of_continuumHypothesis`, `ZFClass.not_isCohenExtensionAt_empty_filter`)**: countable-model existence via Rasiowa--Sikorski, the trivial $\kappa = 0$ witness on `Set.univ` under $\mathsf{CH}$, and refutation of empty filters.

**Main declarations**

- `ZFClass.cohenForcingPoset`, `ZFClass.cohenForcingLe`, `ZFClass.IsZFModel.cohenForcingPoset_mem`, `ZFClass.IsZFModel.cohenForcingLe_mem`, `ZFClass.empty_mem_cohenForcingPoset`, `ZFClass.cohenForcingPoset_empty`, `ZFClass.cohenForcingLe_empty`, `ZFClass.isZFForcingPoset_cohenForcing`.
- `ZFClass.IsCohenExtensionAt`, `ZFClass.isCohenExtensionAt_def`, `ZFClass.isCohenExtensionAt_iff`, `ZFClass.IsCohenModel`, `ZFClass.isCohenModel_def`, `ZFClass.isCohenModel_iff`.
- `ZFClass.exists_countable_cohenExtension`, `ZFClass.isCohenExtensionAt_zero_of_continuumHypothesis`, `ZFClass.not_isCohenExtensionAt_empty_filter`.

**Sources**: [Cohen 1963](https://doi.org/10.1073/pnas.50.6.1143), *The Independence of the Continuum Hypothesis*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Forcing Equivalence of Countable Splitting Preorders with Cohen Forcing

`PaperLib.SetTheory.Forcing.CountableSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/CountableSplitting.lean) · 5 public theorems · 7 definitions · 488 lines

Every countable nonempty splitting forcing preorder `(Q, ≤)` (`Forcing.IsSplitting Q`) has regular open completion isomorphic to that of Cohen forcing: specifically, the binary tree `Forcing.BinaryTreeCond` (`{0, 1}^{<ω}`) embeds densely into `Forcing.NonzeroRegularOpen Q`, so any Cohen-generic filter over `{0, 1}^{<ω}` pulls back to a generic filter for `Q`.

**Main results**

- `PaperLib.Forcing.NonzeroRegularOpen.instIsSplitting`: if `Q` is splitting, then `NonzeroRegularOpen Q` is splitting (atomless).
- `PaperLib.Forcing.BinaryTreeCond.exists_denseEmbedding_of_isSplitting`: every countable nonempty splitting preorder `Q` admits a dense embedding `i : BinaryTreeCond → NonzeroRegularOpen Q`.
- `PaperLib.Forcing.BinaryTreeCond.exists_isGeneric_of_isDenseEmbedding`: given a dense embedding `i : BinaryTreeCond → NonzeroRegularOpen Q` into a countable preorder `Q` and a family `𝒟` of dense subsets of `Q`, there exists a family `ℰ` of dense subsets of `BinaryTreeCond` (countable whenever `𝒟` is countable) such that any `ℰ`-generic filter pulls back along `i` to a `𝒟`-generic filter on `Q`.
- `PaperLib.Forcing.BinaryTreeCond.exists_isGeneric_of_isSplitting`: given a family `𝒟` of dense subsets of a countable nonempty splitting preorder `Q`, there exist a dense embedding `i : BinaryTreeCond → NonzeroRegularOpen Q` and a family `ℰ` of dense subsets of `BinaryTreeCond` (countable whenever `𝒟` is countable) such that any `ℰ`-generic filter on `BinaryTreeCond` pulls back along `i` to a `𝒟`-generic filter on `Q`.
- `PaperLib.Forcing.BinaryTreeCond.exists_isGeneric_of_countable`: Rasiowa–Sikorski existence of an `ℰ`-generic filter on `BinaryTreeCond` for any countable family `ℰ` of dense sets (convenience specialization of `Forcing.exists_generic_pfilter`).
- `PaperLib.Forcing.BinaryTreeCond.not_exists_denseEmbedding_unit`: negative theorem showing that the trivial one-element poset `Unit` (which fails `IsSplitting`) admits no dense embedding from `BinaryTreeCond`.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The Mathematics of Metamathematics*


### Coherent Unbounded Stabilization and Forced-Clique Fibered Forcing

`PaperLib.SetTheory.Forcing.CrossIntersectingClique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/CrossIntersectingClique.lean) · 29 public theorems · 16 definitions · 1,382 lines

This module develops coherent unbounded stabilization on `ω₁` over proper forcing preorders `[Preorder P] [IsProper P]` together with the contravariant fibered forcing family `Forcing.cliqueFiber W` of local names for finite cliques with respect to a binary `RegularOpenAlgebra P`-valued relation `W` on `(Ordinal.omega 1 : Ordinal.{u}).ToType`:

1. **Coherent unbounded stabilization over proper preorders (`namespace Forcing`)**:
- `Forcing.IsCoherentlyUnbounded`, `Forcing.exists_coherent_stabilization_of_isProper`, and `Forcing.exists_coherentlyUnbounded_of_isProper`: countable covering on `[IsProper P]` extracts coherently unbounded witnesses on `ω₁` across any countable parameter type `K` without requiring `P` to be `ω`-closed.
2. **Forced-clique names and fibered forcing (`Forcing.CliqueName`, `Forcing.cliqueFiber`)**:
- `Forcing.IsForcedClique`, `Forcing.CliqueName`, `Forcing.cliqueConst`, and `Forcing.cliqueFiber`, ordered by forced reverse inclusion of finite subsets of `ω₁`, with unconditional `HasAntichainMixing` (`Forcing.hasAntichainMixing_cliqueFiber`).
3. **Root-and-petal reduction and cofinal generic clique cones**:
- `Forcing.exists_compat_or_root_petals_cliqueFiber`: given any `ω₁`-family in `CliqueName W p₀` over `[IsProper P]`, either two distinct members restrict compatibly below `p₀` or there exist `r₁ ≤ p₀`, a root `R : Finset ω₁`, and `k > 0` admitting disjoint petals of size `k` above every countable ordinal threshold.
- `Forcing.memClique`, `Forcing.memClique_inf_le`, `Forcing.cofinalMemClique`, and `Forcing.inl_inf_cofinalMemClique_ne_bot`: pairwise forced edge bounds and base-nontriviality of the cofinal generic clique cone when `(cliqueFiber W).HasForcedChainCondition ℵ₁` holds, with concrete `[Nontrivial]` proper witness `Forcing.nontrivial_isProper_twoStep_cliqueFiber_top`.

**Main declarations**

- `Forcing.IsCoherentlyUnbounded`, `Forcing.IsCoherentlyUnbounded.mono_cond`, `Forcing.exists_coherent_stabilization_of_isProper`, `Forcing.exists_coherentlyUnbounded_of_isProper`.
- `Forcing.IsForcedClique`, `Forcing.isForcedClique_mono`, `Forcing.isForcedClique_empty`, `Forcing.isForcedClique_singleton`, `Forcing.isForcedClique_union`.
- `Forcing.CliqueLocalRep`, `Forcing.cliqueNameSetoid`, `Forcing.CliqueName`, `Forcing.cliqueConst`, `Forcing.cliqueConst_le_cliqueConst_iff`, `Forcing.cliqueFiber`, `Forcing.res_cliqueConst`, `Forcing.exists_cliqueConst_eq_res`, `Forcing.hasAntichainMixing_cliqueFiber`.
- `Forcing.exists_compat_or_root_petals_cliqueFiber`, `Forcing.memClique`, `Forcing.memClique_inf_le`, `Forcing.cofinalMemClique`, `Forcing.inl_inf_cofinalMemClique_ne_bot`, `Forcing.nontrivial_isProper_twoStep_cliqueFiber_top`.
- `Forcing.bvSepFactor`, `Forcing.bvSepFactor_self`, `Forcing.inf_bvSepFactor_le_of_inf_eq`, `Forcing.crossPair`, `Forcing.crossWithVal`, `Forcing.crossValPair`, `Forcing.CrossWitnessBox`, `Forcing.MatchesCrossBox`, `Forcing.exists_coherentlyUnbounded_crossBox`, `Forcing.compat_of_matchesCrossBox`, `Forcing.exists_twoStep_of_crossClique`.

**Sources**: [Todorcevic 2000](https://doi.org/10.1016/s0166-8641(98)00112-6), *Chain-condition methods in topology*; [Todorčević 1989](https://doi.org/10.1090/conm/084), *Partition Problems in Topology*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*


### Boolean-Valued $\sigma$-Separation and Todorčević's Cross-Intersecting Proper Poset

`PaperLib.SetTheory.Forcing.CrossIntersectingPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/CrossIntersectingPoset.lean) · 26 public theorems · 9 definitions · 1,348 lines

This module develops set-theoretic and Boolean-valued $\sigma$-separation for $\omega_1$-indexed pairs of subsets of $\mathbb{N}$ together with Todorčević's proper two-step forcing theorem producing uncountable cross-intersecting subfamilies from non-$\sigma$-separated disjoint pairs:

1. **Set-theoretic exact, mod-finite, and strong $\sigma$-separation (`namespace Set`)**:
- `Set.IsSigmaSeparated`, `Set.IsModFiniteSigmaSeparated`, and `Set.IsStronglyNonSigmaSeparated`, each equipped with its `_def` and `@[simp, grind =]` `_iff` characterization.
- `Set.IsSigmaSeparated.isModFiniteSigmaSeparated`, `Set.IsStronglyNonSigmaSeparated.not_isModFiniteSigmaSeparated`, `Set.IsStronglyNonSigmaSeparated.not_isSigmaSeparated`, and `Set.isSigmaSeparated_iff_isModFiniteSigmaSeparated` (equivalence of exact and mod-finite $\sigma$-separation on countable domains for disjoint pairs).
2. **Boolean-valued $\sigma$-separation over complete Boolean algebras (`namespace Forcing`)**:
- `Forcing.bvExactSeparates` and `Forcing.bvModFiniteSeparates` on arbitrary complete Boolean algebras `B`, together with `Forcing.bvExactSeparates_le_bvModFiniteSeparates`, `Forcing.exists_bvModFiniteSeparates_le_bvExactSeparates`, and `Forcing.forall_bvExactSeparates_eq_bot_iff` proving via finite Boolean case-splitting that exact and mod-finite Boolean non-$\sigma$-separation coincide whenever `a α n ⊓ b α n = ⊥`.
- Ground-set Boolean embedding `Forcing.bvOfSet` and the two-valued characterization over `RegularOpenAlgebra PUnit.{u + 1}` (`Forcing.forall_bvModFiniteSeparates_punit_eq_bot_iff`).
3. **Dedekind-cut base case and hypothesis-sharpness counterexample (standard Lean axioms)**:
- Unconditional rational Dedekind-cut pre-gap base case (`Forcing.exists_dedekind_nonSigmaSeparated_crossIntersecting_base`): at every universe level `u`, there exists a disjoint non-$\sigma$-separated family `a, b : ω₁ → Set ℕ` satisfying all hypotheses of Todorčević's theorem whose cross-intersecting forcing conclusion holds unconditionally under standard Lean axioms over the trivial proper poset `PUnit.{u + 1}`.
- Sharpness counterexample (`Forcing.not_exists_crossIntersecting_const_disjoint_sharpness`): the constant disjoint pair `a α = {0}`, `b α = {1}` is $\sigma$-separated and refutes the existence of any cofinal cross-intersecting family over every `[Preorder P] [OrderTop P]`.
4. **Todorčević's proper two-step cross-intersecting forcing theorem and $\mathrm{PFA}$ dichotomy**:
- `Forcing.todorcevic_exists_proper_twoStep_crossIntersecting` (Todorčević; Farah 2000, *Mem. Amer. Math. Soc.* 148, no. 702, Proposition 3.9.1 / Theorem 3.9.2, p. 145): over any proper forcing preorder `P`, a `P`-name for a disjoint mod-finitely non-$\sigma$-separated $\omega_1$-family admits a proper two-step extension `TwoStep F` adding an uncountable cross-intersecting subset of $\omega_1$.
- Ground-model specialization `Forcing.exists_proper_poset_crossIntersecting` (via `P = PUnit.{u + 1}`) and the $\mathrm{PFA}$ dichotomy `Forcing.ProperForcingAxiom.exists_uncountable_crossIntersecting`.

**Main declarations**

- `Set.IsSigmaSeparated`, `Set.IsModFiniteSigmaSeparated`, `Set.IsStronglyNonSigmaSeparated`, `Set.IsSigmaSeparated.isModFiniteSigmaSeparated`, `Set.IsStronglyNonSigmaSeparated.not_isModFiniteSigmaSeparated`, `Set.IsStronglyNonSigmaSeparated.not_isSigmaSeparated`, `Set.isSigmaSeparated_iff_isModFiniteSigmaSeparated`.
- `Forcing.bvExactSeparates`, `Forcing.bvModFiniteSeparates`, `Forcing.bvExactSeparates_le_bvModFiniteSeparates`, `Forcing.exists_bvModFiniteSeparates_le_bvExactSeparates`, `Forcing.forall_bvExactSeparates_eq_bot_iff`, `Forcing.bvOfSet`, `Forcing.forall_bvModFiniteSeparates_punit_eq_bot_iff`.
- `Forcing.exists_dedekind_nonSigmaSeparated_crossIntersecting_base`, `Forcing.not_exists_cofinal_pairwise_disjoint_omegaOne`, `Forcing.not_exists_crossIntersecting_const_disjoint_sharpness`.
- `Forcing.todorcevic_exists_proper_twoStep_crossIntersecting`, `Forcing.exists_proper_poset_crossIntersecting`, `Forcing.ProperForcingAxiom.exists_uncountable_crossIntersecting`.

**Sources**: [Todorcevic 2000](https://doi.org/10.1016/s0166-8641(98)00112-6), *Chain-condition methods in topology*; [Todorčević 1989](https://doi.org/10.1090/conm/084), *Partition Problems in Topology*; [Todorcevic 2011](https://doi.org/10.2178/bsl/1294186662), *Combinatorial Dichotomies in Set Theory*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*


### Cohen Continuum Forcing and Easton's Lemma

`PaperLib.SetTheory.Forcing.EastonPreservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/EastonPreservation.lean) · 6 public theorems · 3 definitions · 1,360 lines

We establish Cohen continuum forcing via the $\Delta$-system lemma and nice-name counting, and Easton's lemma for products of $\kappa^+$-cc and ${\le}\kappa$-closed forcing preorders.

**Main declarations**

- `Forcing.cohenPoset_forces_continuum_ge`, `Forcing.cohenPoset_forces_continuum_eq`: Cohen continuum forcing via the $\Delta$-system lemma and nice-name counting.
- `Forcing.eastonLemma_dense_ground_name`, `Forcing.eastonLemma_preserves_succ_regular`, `Forcing.eastonLemma_no_new_subsets`, `Forcing.eastonLemma_bvContinuumLe`: Easton's lemma for $\kappa^+$-cc $\times$ ${\le}\kappa$-closed products.

**Sources**: [Easton 1970](https://doi.org/10.1016/0003-4843(70)90012-4), *Powers of regular cardinals*; [Cohen 1963](https://doi.org/10.1073/pnas.50.6.1143), *The Independence of the Continuum Hypothesis*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Forced Fiber Properness Criteria, Principal Cones, and Boolean-Valued Countable Collapse

`PaperLib.SetTheory.Forcing.ForcedProperFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/ForcedProperFiber.lean) · 22 public theorems · 6 definitions · 1,308 lines

This module develops general stage/fiber properness criteria for two-step iterated forcing `Forcing.TwoStep F` over proper forcing preorders `[Preorder P] [OrderTop P] [IsProper P]`, properness of principal lower cones and Boolean-valued regular-open cone fibers, and the Boolean-valued countable partial-map collapse fiber forcing a surjection from `ω₁` onto any target type without adding new countable sequences over `P`:

1. **Forced-`ω`-closed and forced-`ccc` fiber properness (`namespace Forcing.FiberedForcing`)**:
- `Forcing.FiberedForcing.hasProperFiber_of_exists_lowerBound_nat` and `Forcing.TwoStep.isProper_of_exists_lowerBound_nat`: any fibered forcing family `F` over `[Preorder P] [OrderTop P]` satisfying `HasAntichainMixing` whose top fiber `Q ⊤` admits lower bounds for descending `ℕ`-chains satisfies `HasProperFiber` (hence `IsProper (TwoStep F)` whenever `[IsProper P]`).
- `Forcing.FiberedForcing.hasProperFiber_of_hasForcedChainCondition_aleph_one` and `Forcing.TwoStep.isProper_of_hasForcedChainCondition_aleph_one`: any fibered forcing family `F` over `[Preorder P] [OrderTop P]` satisfying `HasAntichainMixing` and `HasForcedChainCondition ℵ₁` satisfies `HasProperFiber` (hence `IsProper (TwoStep F)` whenever `[IsProper P]`, without requiring `P` to be `ccc` or `ω`-closed).
2. **Principal lower cones and Boolean-valued cone fibers (`namespace Forcing`)**:
- `Forcing.isProper_Iic`: every principal lower cone `Set.Iic p₀` in a proper forcing preorder `[IsProper P]` is proper.
- `Forcing.BooleanConeCond` and `Forcing.booleanConeFiber`: given a complete Boolean algebra homomorphism `ψ : CompleteLatticeHom (RegularOpenAlgebra P) (RegularOpenAlgebra S)` into a proper target `[IsProper S]` and `U : RegularOpenAlgebra S` meeting `ψ b` nontrivially for all `b ≠ ⊥`, the relativized cone fiber yields a proper `TwoStep` extension transferring Boolean cofinality and pairwise upper bounds from `RegularOpenAlgebra S` to `TwoStep`.
3. **Boolean-valued countable collapse fiber (`Forcing.BVCollapseCond`, `Forcing.bvCollapseFiber`)**:
- Over `[Preorder P] [OrderTop P]` and any type `X`, `BVCollapseCond P X p` consists of pairwise-orthogonal `RegularOpenAlgebra P`-valued partial maps from `ω₁` to `X` bounded by `toRegularOpen p` with `IsBooleanCountable` domain.
- `hasAntichainMixing_bvCollapseFiber`, `instIsOmegaClosedBVCollapseCondTop`, `instIsProperTwoStepBVCollapseFiber`, relative countable decision lifting over `P` (`exists_antichain_seq_bvCollapseFiber`, `exists_regularOpen_seq_eq_bvCollapseFiber`), and surjective generic evaluation (`bvCollapseEval`, `bvCollapseEval_inf_eq_bot_of_ne`, `exists_le_bvCollapseEval`).

**Main declarations**

- `Forcing.FiberedForcing.hasProperFiber_of_exists_lowerBound_nat`, `Forcing.TwoStep.isProper_of_exists_lowerBound_nat`, `Forcing.FiberedForcing.hasProperFiber_of_hasForcedChainCondition_aleph_one`, `Forcing.TwoStep.isProper_of_hasForcedChainCondition_aleph_one`.
- `Forcing.isProper_Iic`, `Forcing.BooleanConeCond`, `Forcing.booleanConeFiber`, `Forcing.isProper_twoStep_booleanConeFiber`, `Forcing.exists_twoStep_booleanCone_transfer`.
- `Forcing.BVCollapseCond`, `Forcing.bvCollapseFiber`, `Forcing.hasAntichainMixing_bvCollapseFiber`, `Forcing.instIsOmegaClosedBVCollapseCondTop`, `Forcing.instIsProperTwoStepBVCollapseFiber`, `Forcing.exists_antichain_seq_bvCollapseFiber`, `Forcing.exists_regularOpen_seq_eq_bvCollapseFiber`, `Forcing.bvCollapseEval`, `Forcing.bvCollapseEval_inf_eq_bot_of_ne`, `Forcing.exists_le_bvCollapseEval`, `Forcing.nontrivial_isProper_twoStep_bvCollapseFiber_binaryTreeCond`.

**Sources**: [Cummings 2010](https://doi.org/10.1007/978-1-4020-5764-9_13), *Iterated Forcing and Elementary Embeddings*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*


### The Forcing Relation, Generic Evaluation, and the Truth Lemma

`PaperLib.SetTheory.Forcing.ForcingRelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/ForcingRelation.lean) · 56 public theorems · 14 definitions · 1,001 lines

We develop the poset forcing relation $p \Vdash \varphi$ (`Forcing.Forces`) and its calculus over arbitrary preorders via `Forcing.RegularOpenAlgebra P`, construct generic valuations `Forcing.evalPName` of $\mathbb{P}$-names along order filters, prove the Forcing Truth Lemma (`Forcing.truth_lemma`) and its Rasiowa–Sikorski existence corollary under standard Lean axioms, and exhibit concrete generic Cohen real names over `Forcing.CohenPoset`.

**Main declarations**

- `Forcing.Forces`, `Forcing.ForcesSentence`, `Forcing.Forces.mono_cond`, `Forcing.forces_not_iff`, `Forcing.forces_inf_iff`, `Forcing.forces_imp_iff_forall_le`, `Forcing.forces_iff_isDenseBelow`, `Forcing.forces_all_iff`, `Forcing.forces_ex_iff_isDenseBelow`, `Forcing.decisionSet`, `Forcing.decisionSetSentence`: forcing relation, forcing calculus, and dense decision sets.
- `Forcing.evalPName`, `Forcing.evalPName_checkPName`, `Forcing.memWitnessSet`, `Forcing.eqWitnessSet`, `Forcing.forallWitnessSet`, `Forcing.evalClass`, `Forcing.isTransitiveClass_evalClass`, `Forcing.truthDenseFamily`, `Forcing.evalPName_eq_iff_exists_forces`, `Forcing.evalPName_mem_iff_exists_forces`, `Forcing.truth_lemma`, `Forcing.exists_generic_pfilter_truth_lemma`: generic name evaluation and the Forcing Truth Lemma.
- `Forcing.cohenRealName`, `Forcing.evalPName_cohenRealName_eq`, `Forcing.forces_cohenRealName_ne_checkPName`, `Forcing.forces_cohenRealName_ne_of_ne`, `Forcing.cohenAvoidSet`, `Forcing.exists_generic_cohenReal`: Cohen real witnesses.

**Sources**: [Cohen 1963](https://doi.org/10.1073/pnas.50.6.1143), *The Independence of the Continuum Hypothesis*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*


### Generic $V$-Ultrafilter Names, Nice Forcing Pairs, and Eisworth's Game Theorem

`PaperLib.SetTheory.Forcing.GenericUltrafilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/GenericUltrafilter.lean) · 97 public theorems · 27 definitions · 1,471 lines

This module develops Boolean-valued names `Forcing.GenericUltrafilter P Ω` for generic $V$-ultrafilters on $\mathcal{P}(\Omega)^V$ in `Forcing.RegularOpenAlgebra P`, Foreman's hopeless ideals $J^t_p$, Shelah's pre-nice and $\kappa$-nice forcing pairs (`IsPreNice`, `IsNiceTo`), comparison modulo $\dot{D}$ and extension order-types $\mathrm{otp}(\mathrm{ext}(f))$, dense subposet restriction invariance, and Eisworth's game theorem showing that $\kappa$-niceness for $\kappa = (2^{2^{|\Omega|}})^+$ yields everywhere weakly precipitous hopeless-ideal families.

**Main declarations**

- `Forcing.GenericUltrafilter`, `val`, `ofVal`, `ForcesMem`, `ForcesNotMem`, `hopelessIdeal`, `notMem_hopelessIdeal_iff_exists_le_forcesMem`, `restrict_hopelessIdeal_le_iff`
- `idealFamily`, `IsPreNice`, `IsVNormal`, `IsPreNice.isSuitableParam_idealFamily`, `isPreNice_iff_isVNormal`, `isPreNice_iff_forall_regressive`
- `ultLeVal`, `ultLtVal`, `ultEqVal`, `IsNiceTo`, `ForcesExtWellOrdered`, `isNiceTo_iff_isPreNice_and_forall_forcesExtWellOrdered`, `IsPreNice.isNiceTo_of_dense_ordinal_assignment`
- `otpLtVal`, `otpLeVal`, `otpEqVal`, `ForcesExtOrderType`, `lt_of_forcesExtOrderType_of_forcesLt`, `IsNiceTo.isDense_forcesExtOrderType`
- `Forcing.DenseSubposet`, `Forcing.denseSubposetOrderTop`, `Forcing.restrictRegularOpen`, `restrictDense`, `hopelessIdeal_restrictDense`, `IsPreNice.restrictDense`, `IsNiceTo.restrictDense`, `IsNiceTo.exists_denseSubposet_forall_hopelessIdeal`
- `IsNiceTo.isEverywhereWeaklyPrecipitous_idealFamily`, `IsNiceTo.isEverywhereWeaklyPrecipitous_idealFamily_aleph_one`, `principal`, `isNiceTo_principal_top`, `binarySplit`, `hopelessIdeal_binarySplit_ne`, `not_exists_isPreNice_aleph_one_of_subsingleton`

**Sources**: [Shelah 1994](https://doi.org/10.1093/oso/9780198537854.001.0001), *Cardinal Arithmetic*; [Foreman 2009](https://doi.org/10.1007/978-1-4020-5764-9_14), *Ideals and Generic Elementary Embeddings*; [Jech 1984](https://doi.org/10.1016/0168-0072(84)90039-3), *Some properties of κ-complete ideals defined in terms of infinite games*; [Eisworth 2025](https://doi.org/10.1090/proc/17299), *Galvin’s conjecture and weakly precipitous ideals*


### Supremum-Preserving Ultrafilters, Generic Valuations, and the Forcing Truth Lemma

`PaperLib.SetTheory.Forcing.GenericValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/GenericValuation.lean) · 83 public theorems · 8 definitions · 1,017 lines

Given a complete Boolean algebra `B`, this module develops proper filters, prime filters (Boolean ultrafilters), supremum preservation (`Order.PFilter.PreservesSup`), and `𝒮`-complete ultrafilters (`Order.PFilter.IsSupCompleteUltrafilter`) on `Order.PFilter B`, constructs the recursive generic valuation `Forcing.BVSet.eval` (`val_G : BVSet B → PSet`) and its extensional ZFC quotient `Forcing.BVSet.evalZF` (`BVSet B → ZFSet`), and establishes the three parts of the Generic Quotient and Forcing Truth and Completeness Theorem:

1. **Check Recovery**: for every filter `G` on a preorder with top element, `eval G (check x)` is extensionally equivalent to `x` and `evalZF G (checkZF x) = x`.
2. **Existence of `𝒮`-Complete Ultrafilters**: on the nonzero poset `B⁺ = {b : B // b ≠ ⊥}`, every decision set `Forcing.supDecisionSet S` is dense open (`IsLowerSet` and `Forcing.IsDense`), so by the Rasiowa–Sikorski lemma and Zorn's lemma every nonzero `b ≠ ⊥` and countable family `𝒮` admit an `𝒮`-complete ultrafilter `G` with `b ∈ G`.
3. **Forcing Truth and Completeness Theorem**: every pair of names `x, y : BVSet B` determines a subterm-indexed family `Forcing.BVSet.truthFamily x y` (countable whenever `x` and `y` are hereditarily countably indexed) such that every `(truthFamily x y)`-complete ultrafilter `G` satisfies `PSet.Equiv (eval G x) (eval G y) ↔ bvEq x y ∈ G` and `eval G x ∈ eval G y ↔ bvMem x y ∈ G`, yielding the four Boolean completeness characterizations of `bvEq x y = ⊤`, `bvEq x y ≠ ⊥`, `bvMem x y = ⊤`, and `bvMem x y ≠ ⊥`.

**Main declarations**

- `Order.PFilter.IsPrime.mem_or_mem_of_sup_mem`, `Order.PFilter.IsPrime.sup_mem_iff`, `Order.PFilter.IsPrime.of_mem_or_mem`, `Order.PFilter.isPrime_iff_isProper_and_mem_or_mem`, `Order.PFilter.IsProper.exists_le_isPrime`, `Order.PFilter.IsPrime.mem_or_compl_mem`, `Order.PFilter.IsPrime.compl_mem_iff_notMem`, `Order.PFilter.IsPrime.mem_iff_compl_notMem`, `Order.PFilter.IsPrime.himp_mem_iff`, `Order.PFilter.isPrime_iff_mem_iff_compl_notMem`: proper filters, prime filters, Zorn extension to prime filters on distributive lattices, and Boolean ultrafilter laws.
- `Order.PFilter.PreservesSup`, `Order.PFilter.IsSupCompleteUltrafilter`: supremum preservation and `𝒮`-complete ultrafilters on complete lattices and complete Boolean algebras, including De Morgan infimum preservation (`Order.PFilter.IsSupCompleteUltrafilter.iInf_mem_iff_of_range_compl_mem`) and `[Nontrivial]` positive and negative witnesses on `Bool` and `Set ℕ`.
- `Forcing.supDecisionSet`, `Forcing.isLowerSet_supDecisionSet`, `Forcing.isDense_supDecisionSet`, `Forcing.exists_isSupCompleteUltrafilter_mem`, `Forcing.exists_isSupCompleteUltrafilter`, `Forcing.eq_top_iff_forall_isSupCompleteUltrafilter_mem`, `Forcing.ne_bot_iff_exists_isSupCompleteUltrafilter_mem`: open density of supremum decision sets in `B⁺` and Rasiowa–Sikorski existence of `𝒮`-complete ultrafilters.
- `Forcing.BVSet.eval`, `Forcing.BVSet.evalZF`, `Forcing.BVSet.eval_check_equiv`, `Forcing.BVSet.evalZF_check`, `Forcing.BVSet.evalZF_checkZF`: generic valuation of `B`-names in `PSet` and `ZFSet` and ground check-name recovery.
- `Forcing.BVSet.memSupSet`, `Forcing.BVSet.inclComplSet`, `Forcing.BVSet.truthFamily`, `Forcing.BVSet.countable_truthFamily`, `Forcing.BVSet.eval_equiv_iff_bvEq_mem`, `Forcing.BVSet.eval_mem_iff_bvMem_mem`, `Forcing.BVSet.evalZF_eq_iff_bvEq_mem`, `Forcing.BVSet.evalZF_mem_iff_bvMem_mem`: the Forcing Truth Lemma.
- `Forcing.BVSet.bvEq_eq_top_iff_forall_eval_equiv`, `Forcing.BVSet.bvEq_ne_bot_iff_exists_eval_equiv`, `Forcing.BVSet.bvMem_eq_top_iff_forall_eval_mem`, `Forcing.BVSet.bvMem_ne_bot_iff_exists_eval_mem`, and `evalZF` counterparts: the Forcing Completeness Theorem.

**Sources**: [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The Mathematics of Metamathematics*


### Heyting-Valued Set Universes, Powerset, Check Absoluteness, and Refinable Frames

`PaperLib.SetTheory.Forcing.HeytingValued.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/HeytingValued/Basic.lean) · 69 public theorems · 11 definitions · 960 lines

This module develops Heyting-valued truth values (`hvEq`, `hvMem`) on the Scott–Solovay name universe `Forcing.BVSet` over any complete Heyting algebra (`Order.Frame A`), complete Heyting homomorphisms (`CompleteHeytingHom`) and induced name transport (`hvMap`), set-theoretic operations including the Heyting powerset name (`hvPower`), small collection witness extraction (`hvCollectionWitness`), Russell's separation contradiction (`iInf_hvMem_eq_bot`), two-valued check-name absoluteness (`check`, `checkZF`, including unique check representation in `BVSet Bool`), the Mixing Lemma (`le_hvEq_mix`), and refinable frames (`Order.Frame.IsRefinable`, proved for all complete Boolean algebras and finite linear frames).

**Main declarations**

- `Order.CompleteHeytingHom`, `Order.CompleteHeytingHom.bool`, `Order.CompleteHeytingHom.bool_injective`.
- `Forcing.BVSet.hvEq`, `Forcing.BVSet.hvMem`, `Forcing.BVSet.hvEq_refl`, `Forcing.BVSet.hvEq_symm`, `Forcing.BVSet.hvEq_trans`, `Forcing.BVSet.val_le_hvMem_elem`, `Forcing.BVSet.hvMem_congr_left`, `Forcing.BVSet.hvMem_congr_right`, `Forcing.BVSet.IsHVExtensional`, `Forcing.BVSet.hvEq_eq_iInf_himp`, `Forcing.BVSet.hvEq_eq_iInf_bihimp`.
- `Forcing.BVSet.hvMem_empty`, `Forcing.BVSet.hvMem_pair`, `Forcing.BVSet.hvMem_singleton`, `Forcing.BVSet.hvMem_bvUnion`, `Forcing.BVSet.hvMem_bvUnion_eq_iSup`, `Forcing.BVSet.hvMem_bvSep_of_isHVExtensional`, `Forcing.BVSet.hvPower`, `Forcing.BVSet.hvMem_hvPower`, `Forcing.BVSet.hvCollectionWitness`, `Forcing.BVSet.hvMem_self_eq_bot`, `Forcing.BVSet.iInf_hvMem_eq_bot`.
- `Forcing.BVSet.hvEq_eq_bvEq`, `Forcing.BVSet.hvMem_eq_bvMem`, `Forcing.BVSet.hvMap`, `Forcing.BVSet.hvEq_hvMap`, `Forcing.BVSet.hvMem_hvMap`, `Forcing.BVSet.hvMem_checkZF_eq_iSup`, `Forcing.BVSet.hvEq_checkZF_eq_top_iff`, `Forcing.BVSet.hvMem_checkZF_eq_top_iff`, `Forcing.BVSet.exists_unique_checkZF_of_bool`, `Forcing.BVSet.le_hvEq_mix`.
- `Order.Frame.IsRefinable`, `Order.Frame.isRefinable_of_completeBooleanAlgebra`, `Order.Frame.isRefinable_of_finite_linearOrder`, `Order.Frame.isRefinable_fin_three`.

**Sources**: [Grayson 1979](https://doi.org/10.1007/bfb0061825), *Heyting-valued models for intuitionistic set theory*; [Fourman & Scott 1979](https://doi.org/10.1007/bfb0061824), *Sheaves and logic*; [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*


### First-Order Set Syntax, Restricted Negation-Free Formulas, and Constructive ZF Axioms

`PaperLib.SetTheory.Forcing.HeytingValued.Formula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/HeytingValued/Formula.lean) · 138 public theorems · 39 definitions · 1,054 lines

This module defines well-scoped De Bruijn syntax (`Forcing.SetTerm P n`, `Forcing.SetFormula P n`) for first-order set theory in signature `{≈, ∈}` with parameters `p : P`, bounded quantifiers (`bex`, `ball`), substitution (`subst`), closing (`close`), parameter functoriality (`map`), syntactic predicates (`IsNegFree`, `IsRestricted`), classical ground truth (`HoldsZF`, `HoldsZF0`, `HoldsZFClosed`), and standard constructive $\mathrm{IZF}$ sentences and axiom schemas alongside the comprehension paradox sentence (`comprehensionParadoxSentence`) and ground verification of `infinitySentence` on `ZFSet.omega`.

**Main declarations**

- `Forcing.SetTerm`, `Forcing.SetTerm.shift`, `Forcing.SetTerm.subst`, `Forcing.SetTerm.liftSubst`, `Forcing.SetTerm.map`, `Forcing.SetTerm.eval`, `Forcing.SetTerm.paramOfZero`.
- `Forcing.SetFormula`, `Forcing.SetFormula.biimp`, `Forcing.SetFormula.bex`, `Forcing.SetFormula.ball`, `Forcing.SetFormula.size`, `Forcing.SetFormula.negCount`, `Forcing.SetFormula.unneg`, `Forcing.SetFormula.negPow`, `Forcing.SetFormula.subst`, `Forcing.SetFormula.inst`, `Forcing.SetFormula.inst1`, `Forcing.SetFormula.close`, `Forcing.SetFormula.close_subst`, `Forcing.SetFormula.map`.
- `Forcing.SetFormula.IsNegFree`, `Forcing.SetFormula.IsRestricted`.
- `Forcing.SetFormula.HoldsZF`, `Forcing.SetFormula.HoldsZF0`, `Forcing.SetFormula.HoldsZFClosed`.
- `Forcing.SetFormula.extensionalitySentence`, `Forcing.SetFormula.extensionalityBidirSentence`, `Forcing.SetFormula.pairingSentence`, `Forcing.SetFormula.unionSentence`, `Forcing.SetFormula.powersetSentence`, `Forcing.SetFormula.separationAxiom`, `Forcing.SetFormula.collectionAxiom`, `Forcing.SetFormula.emptySetSentence`, `Forcing.SetFormula.infinitySentence`, `Forcing.SetFormula.inductionAxiom`, `Forcing.SetFormula.comprehensionParadoxSentence`, `Forcing.SetFormula.holdsZF0_infinitySentence`.

**Sources**: [Grayson 1979](https://doi.org/10.1007/bfb0061825), *Heyting-valued models for intuitionistic set theory*; [Fourman & Scott 1979](https://doi.org/10.1007/bfb0061824), *Sheaves and logic*; [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*


### Uncountable Fiber Dichotomy and Finite-Support Root-Agreement Extraction

`PaperLib.SetTheory.Forcing.InfiniteSunflower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/InfiniteSunflower.lean) · 10 public theorems · 0 definitions · 280 lines

This module develops uncountable fiber-section extraction and simultaneous finite-support coordinate root-agreement extraction (building on Shanin's uncountable sunflower lemma from `PaperLib.SetTheory.BanachBiorthogonalConsistency.DeltaSystem`) used in chain-condition and Knaster-poset proofs in forcing:

1. **Uncountable fiber dichotomy and injective section extraction**: for any uncountable set `S : Set α` and map `f : α → β`, either some fiber `S ∩ f ⁻¹' {b}` over `b ∈ f '' S` is uncountable or the image `f '' S` is uncountable (`Set.exists_uncountable_fiber_or_uncountable_image`). When every fiber `S ∩ f ⁻¹' {b}` is countable, choosing a section over `f '' S` produces an uncountable subset `T ⊆ S` on which `f` is injective (`Set.exists_uncountable_injOn_of_countable_fibers`).
2. **Root-agreement extraction for finite-support countable coordinates**: given an uncountable index set `S : Set ι`, finite supports `supp : ι → Set α`, and coordinate assignments `val : ι → ∀ a, β a` into countable types `β a` whose `(supp, restriction)` fibers in `S` are countable (in particular, when elements of `S` are determined by their support and values on that support), there exist a finite core `r : Set α` and an uncountable subset `T ⊆ S` such that any two distinct `i, j ∈ T` satisfy `supp i ∩ supp j = r` and agree on `r` (`Forcing.exists_uncountable_sunflower_agree_on_core`, `Forcing.exists_uncountable_sunflower_agree_on_core_of_ext`).
3. **Concrete `[Nontrivial]` witnesses**: on `Set (ℕ → Bool)`, the family `{{f} | f : ℕ → Bool}` of singletons over Cantor space is an uncountable pairwise disjoint sunflower with core `∅`, whereas on `Set ℕ` the strictly increasing chain `{Set.Iio n | n : ℕ}` of finite initial segments is infinite and fails to be a sunflower.

**Main declarations**

- `Set.exists_uncountable_fiber_or_uncountable_image`: uncountable fiber vs. uncountable image dichotomy for maps on uncountable sets.
- `Set.exists_uncountable_injOn_of_countable_fibers`: extraction of an uncountable subset on which a countable-fiber map is injective.
- `Forcing.exists_uncountable_sunflower_agree_on_core`, `Forcing.exists_uncountable_sunflower_agree_on_core_of_ext`: simultaneous finite-support sunflower and root-value agreement extraction over countable coordinate types.
- `Set.not_countable_range_singleton_cantor`, `Set.isSunflowerWithCore_range_singleton_cantor`, `Set.exists_nontrivial_uncountable_isSunflowerWithCore_cantor`, `Set.infinite_range_Iio_nat`, `Set.not_isSunflower_range_Iio_nat`, `Set.exists_nontrivial_infinite_finite_not_isSunflower_nat`: concrete `[Nontrivial]` positive and negative infinite set-family witnesses.

**Sources**: [Erdős & Rado 1960](https://doi.org/10.1112/jlms/s1-35.1.85), *Intersection Theorems for Systems of Sets*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Iterated Forcing, Shelah Proper Forcing, Martin's Axiom, and PFA

`PaperLib.SetTheory.Forcing.IteratedProper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/IteratedProper.lean) · 60 public theorems · 14 definitions · 1,215 lines

This module develops ordinal-indexed iterated forcing, Shelah's proper forcing hierarchy and preservation theorems, Martin's Axiom $\mathrm{MA}(\kappa)$ (including meager additivity on second-countable spaces and Lebesgue-null additivity via the Amoeba poset), and consequences of the Proper Forcing Axiom $\mathrm{PFA}$, all under standard Lean axioms:

1. **Two-step and transfinite iterated forcing**:
- Two-step complete embedding (`Forcing.TwoStep.inl_isCompleteEmbedding`), two-step `ccc` (`Forcing.TwoStep.hasCCC_twoStep`), and two-step properness (`Forcing.TwoStep.isProper_twoStep`, `Forcing.TwoStep.isProper_base`, `Forcing.TwoStep.isProper_maxAntichainName`).
- Ordinal-indexed finite-support iterations `Forcing.FiniteSupportIter` (`I.Poset γ`, `I.ForcesStepCCC β hβ`) and Solovay–Tennenbaum finite-support `ccc` theorems (`Forcing.FiniteSupportIter.hasCCC`, `Forcing.FiniteSupportIter.hasCCC_poset`).
- Ordinal-indexed countable-support Shelah properness (`Forcing.CountableSupportIter.isProper_ordinal`) and initial-segment / stationary / $\omega_1$-preservation corollaries.
2. **Properness hierarchy and preservation**:
- Every `ccc` preorder (`Forcing.HasCCC.isProper_preorder`) and $\sigma$-closed preorder (`Forcing.IsOmegaClosed.isProper_preorder`) is proper.
- Ground countable bounding and covering of forced ordinal sequences (`Forcing.IsProper.exists_countable_ordinal_bound`, `Forcing.IsProper.exists_countable_ordinal_cover`, `Forcing.IsProper.exists_countable_ordinal_cover_boolean`) and stationary preservation for $\omega_1$ and $[X]^{\le \aleph_0}$.
3. **Martin's Axiom, the Amoeba poset, and PFA**:
- $\mathrm{MA}(\aleph_0)$, $\mathrm{CH} \implies \mathrm{MA}$, and $\mathrm{MA}(\kappa) \implies \kappa < 2^{\aleph_0}$ via Cohen forcing (`Cardinal.MartinsAxiom.lt_two_power_aleph0`, `Cardinal.MartinsAxiom.exists_notMem_range_cohenPoset`).
- Meager additivity under $\mathrm{MA}(\kappa)$ on any second-countable topological space (`Cardinal.MartinsAxiom.isMeagre_sUnion_of_secondCountable`, `Cardinal.MartinsAxiom.isMeagre_iUnion_of_secondCountable`).
- The Amoeba poset `Forcing.AmoebaPoset ε` of open subsets $U \subseteq \mathbb{R}$ with Lebesgue measure $< \varepsilon$, its `ccc` property (`Forcing.AmoebaPoset.hasCCC`), density of null-covering conditions (`Forcing.isDense_amoebaCoverSet`), and Lebesgue-null additivity (`Cardinal.MartinsAxiom.volume_sUnion_eq_zero`, `Cardinal.MartinsAxiom.lt_addLebesgueNull`).
- $\mathrm{PFA} \implies \mathrm{MA}(\aleph_1)$ and $\mathrm{PFA} \implies 2^{\aleph_0} \ge \aleph_2$.
4. **Non-degenerate classical positive and negative witnesses**.

**Public declarations** (extracted from source; the module docstring lists none)

`FiniteSupportIter`, `ofCountableSupportIter`, `const`, `Poset`, `poset_ext_toPoset`, `poset_le_iff`, `poset_top_toPoset`, `eval`, `poset_ext`, `top_eval`, `posetOrderIso`, `posetOrderIso_apply`, `ForcesStepCCC`, `forcesStepCCC_def`, `forcesStepCCC_iff`, `hasCCC`, `hasCCC_poset`, `TwoStep.inl_isCompleteEmbedding`, `TwoStep.hasCCC_twoStep`, `TwoStep.isProper_twoStep`, `CountableSupportIter.isProper`, `CountableSupportIter.isProper_ordinal`, `CountableSupportIter.isProper_initialLt_ordinal`, `CountableSupportIter.isProper_initialLe_ordinal`, `CountableSupportIter.preserves_stationary_ordinal`, `CountableSupportIter.exists_not_rel_of_uncountable_ordinal`, `TwoStep.isProper_base`, `TwoStep.preservesStationaryOmegaOne`, `TwoStep.isProper_maxAntichainName`, `HasCCC.isProper_preorder`, `IsOmegaClosed.isProper_preorder`, `IsProper.exists_countable_ordinal_bound`, `IsProper.exists_countable_ordinal_cover`, `IsProper.exists_countable_ordinal_cover_boolean`, `IsProper.preserves_stationary_omegaOne`, `IsProper.preserves_stationary_countableSubset`, `martinsAxiom_aleph0_holds`, `ContinuumHypothesis.martinsAxiom_full`, `MartinsAxiom.lt_two_power_aleph0`, `MartinsAxiom.exists_notMem_range_cohenPoset` …

**Sources**: [Solovay & Tennenbaum 1971](https://doi.org/10.2307/1970860), *Iterated Cohen Extensions and Souslin's Problem*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal cohen extensions*; [Bartoszyński & Judah 1995](https://doi.org/10.1201/9781439863466), *Set Theory: On the Structure of the Real Line*; [Cummings 2010](https://doi.org/10.1007/978-1-4020-5764-9_13), *Iterated Forcing and Elementary Embeddings*


### Luzin Subfamily Forcing and Two-Step Properness over Countably Closed Bases

`PaperLib.SetTheory.Forcing.LuzinSubfamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/LuzinSubfamily.lean) · 36 public theorems · 13 definitions · 1,497 lines

This module develops combinatorial Luzin families of subsets of `ℕ`, the Dow–Shelah finite-support forcing poset adding an uncountable Luzin subfamily to an `ω₁`-indexed family under an ultrafilter non-splitting hypothesis, a general two-step properness criterion combining a countably closed base poset with a forced-`ccc` fibered forcing family, and the Boolean-valued two-step forced Luzin subfamily theorem over countably closed forcing preorders:

1. **Almost disjoint and Luzin families (`namespace PaperLib.Set`)**: indexed almost disjointness `PaperLib.Set.IsAlmostDisjoint`, the Luzin finite-intersection property `PaperLib.Set.HasLuzinIntersectionProperty`, and `ω₁`-indexed Luzin families `PaperLib.Set.IsLuzinFamily` (`IsAlmostDisjoint a ∧ HasLuzinIntersectionProperty a`), with pullbacks, separation witnesses, and Luzin's existence theorem under standard Lean axioms.
2. **Dow–Shelah Luzin subfamily poset (`namespace PaperLib.Forcing`)**: the finite-condition partial order `PaperLib.Forcing.LuzinSubfamilyPoset` with `bound : ℕ` ordered monotonically (`p.bound ≤ q.bound` for `q ≤ p`), cross-pair compatibility, cofinal index and threshold density lemmas, failure of `IsOmegaClosed`, and the Dow–Shelah `ccc` theorem `PaperLib.Forcing.hasCCC_luzinSubfamilyPoset`.
3. **Two-step properness over `ω`-closed bases (`namespace PaperLib.Forcing`)**: `PaperLib.Forcing.TwoStep.isProper_of_isOmegaClosed_of_hasForcedChainCondition`, proving that if `P` is `ω`-closed and `F : FiberedForcing P Q` satisfies `HasAntichainMixing` and `HasForcedChainCondition ℵ₁`, then `TwoStep F` is proper.
4. **Boolean-valued two-step forced Luzin subfamily theorem (`namespace PaperLib.Forcing`)**: `PaperLib.Forcing.exists_proper_twoStep_luzinSubfamily`, constructing a proper two-step extension `TwoStep F` over any `[IsOmegaClosed P]` carrying regular-open names for an `ω₁`-family of infinite subsets of `ℕ` and a ground-deciding ultrafilter-like tail predicate `u`.

**Main declarations**

- `PaperLib.Set.IsAlmostDisjoint`, `PaperLib.Set.HasLuzinIntersectionProperty`, `PaperLib.Set.IsLuzinFamily`, `PaperLib.Set.IsLuzinFamily.comp_strictMono`, `PaperLib.Set.hasLuzinIntersectionProperty_const_univ`, `PaperLib.Set.not_isLuzinFamily_const_univ`, `PaperLib.Set.exists_isLuzinFamily`
- `PaperLib.Forcing.LuzinSubfamilyPoset`, `PaperLib.Forcing.LuzinSubfamilyPoset.compat_of_cross`, `PaperLib.Forcing.LuzinSubfamilyPoset.compat_iff_cross`, `PaperLib.Forcing.isDense_luzinSubfamilyPoset_ge`, `PaperLib.Forcing.isDense_luzinSubfamilyPoset_bound_ge`, `PaperLib.Forcing.not_isOmegaClosed_luzinSubfamilyPoset`, `PaperLib.Forcing.hasCCC_luzinSubfamilyPoset`, `PaperLib.Forcing.hasCCC_luzinSubfamilyPoset_const_univ`
- `PaperLib.Forcing.TwoStep.isProper_of_isOmegaClosed_of_hasForcedChainCondition`, `PaperLib.Forcing.nontrivial_isProper_twoStep_alephOneCohenBase_luzinConstUniv`
- `PaperLib.Forcing.exists_proper_twoStep_luzinSubfamily`

**Literature-linked results**

- *theorem, exact match* — Existence of Luzin families, countable chain condition of LuzinSubfamilyPoset under ultrafilter non-splitting, two-step properness over omega-closed bases, and forced uncountable Luzin subfamily existence. (4 declarations; Dow & Shelah 2018; Shelah 1998)

**Sources**: [Dow & Shelah 2018](https://doi.org/10.1016/j.indag.2017.01.010), *On the cofinality of the splitting number*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Internal Encoding of Filters on `ω` and Suitable Filter Witnesses in `ZFClass`

`PaperLib.SetTheory.Forcing.ModelSuitableFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/ModelSuitableFilter.lean) · 8 public theorems · 9 definitions · 542 lines

This module defines the canonical `ZFSet` encoding `ZFSet.natFilter F` of a filter `F : Filter ℕ` on `Ordinal.omega0.toZFSet`, relates external filter properties (`NeBot`, `IsFree`, `Ultrafilter`, and `Filter.IsSuitable`) to their internal `ZFClass` counterparts in `(Set.univ : ZFClass.{u})`, and provides positive and negative sharpness witnesses for `ZFClass.IsModelSuitableFilter`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ZFSet.natFilter`: internal `ZFSet` encoding of a filter `F : Filter ℕ` inside `Ordinal.omega0.toZFSet.powerset`.

**Main results**

- `ZFSet.natFilter_def`, `ZFSet.mem_natFilter_iff`: unfolding and membership characterization of `ZFSet.natFilter`.
- `ZFClass.isModelProperFilterOn_univ_natFilter_iff`: `IsModelProperFilterOn` on `natFilter F` iff `F.NeBot`.
- `ZFClass.isModelFreeFilterOn_univ_natFilter_iff`: `IsModelFreeFilterOn` on `natFilter F` iff `F.IsFree`.
- `ZFClass.isModelUltrafilterOn_univ_natFilter`: every `U : Ultrafilter ℕ` encodes to an internal ultrafilter on `ω` in `Set.univ`.
- `ZFClass.isModelSuitableFilter_univ_natFilter_iff`: `IsModelSuitableFilter` on `natFilter F` in `Set.univ` iff `F.NeBot ∧ F.IsSuitable`.
- `ZFClass.isModelSuitableFilter_hyperfilter_univ`, `ZFClass.not_isModelSuitableFilter_cofinite_univ`: positive and negative sharpness witnesses for `ZFClass.IsModelSuitableFilter`.

**Sources**: [Wimmers 1982](https://doi.org/10.1007/bf02761683), *The Shelah P-point independence theorem*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Boolean-Valued Ultrafilters, Relativized Filters, and Wimmers's Lemma

`PaperLib.SetTheory.Forcing.ModelUltrafilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/ModelUltrafilter.lean) · 63 public theorems · 19 definitions · 1,136 lines

This module develops ground-model filters induced by forcing names for ultrafilters, internal filters/ideals/ultrafilters inside transitive `ZFC` models `M : ZFClass.{u}`, and **Wimmers's Lemma** showing that any ultrafilter in a $\kappa$-cc forcing extension contains a $\kappa$-saturated ground-model filter:

1. **Boolean-valued generic filters (`Forcing.GenericUltrafilter.groundFilter` and `groundFilterBelow`)**: the ground-model filter `{A : Set Ω | t.val A = ⊤}` (and `{A | t.ForcesMem p₀ A}` below a condition `p₀`), its identification with `(t.hopelessIdeal p₀).complFilter`, non-principality, and **Wimmers's Lemma** (`isSaturated_groundFilter_of_hasChainCondition` and `isSaturated_groundFilterBelow_of_hasChainCondition`), plus positive (`BinaryTreeCond`) and negative (non-ccc powerset forcing) sharpness witnesses.
2. **Internal filters, ideals, saturation, Katětov reducibility, and suitability in `ZFClass`**: relativized predicates `ZFClass.IsModelIdealOn`, `ZFClass.IsModelProperIdealOn`, `ZFClass.IsModelFilterOn`, `ZFClass.IsModelProperFilterOn`, `ZFClass.IsModelFreeFilterOn`, `ZFClass.IsModelUltrafilterOn`, `ZFClass.IsModelModAntichainOn`, `ZFClass.IsModelIdealSaturated`, `ZFClass.IsModelFilterSaturated`, `ZFClass.IsModelKatetovLe`, and `ZFClass.IsModelSuitableFilter`.
3. **Model-theoretic Wimmers's Lemma (`ZFClass.IsZFCModel.isModelFilterSaturated_forcedGroundFilter`)**: if `(pSet, leSet, one) ∈ M` has the `κ`-chain condition inside a transitive `ZFC` model `M` and forces `uDot` to be an ultrafilter on `X̌`, then `M.forcedGroundFilter pSet leSet one X uDot` belongs to `M`, is an `M`-proper filter on `X` forced to lie inside `uDot`, and is internally `κ`-saturated in `M`.

**Main declarations**

- `Forcing.GenericUltrafilter.groundFilter`, `Forcing.GenericUltrafilter.groundFilterBelow`: ground-model filters extracted from a Boolean-valued generic ultrafilter.
- `Forcing.GenericUltrafilter.lift_card_lt_of_isModAntichain_groundFilter`, `Forcing.GenericUltrafilter.isSaturated_groundFilter_of_hasChainCondition`, `Forcing.GenericUltrafilter.isSaturated_groundFilterBelow_of_hasChainCondition`: Boolean-valued Wimmers's Lemma.
- `Forcing.GenericUltrafilter.isSaturated_aleph_one_groundFilter_binarySplit`, `Forcing.GenericUltrafilter.nonemptyPowerset`, `Forcing.GenericUltrafilter.not_isSaturated_aleph_one_groundFilter_nonemptyPowerset_set_nat`: positive and negative sharpness witnesses.
- `ZFClass.IsModelIdealOn`, `ZFClass.IsModelProperIdealOn`, `ZFClass.negIdealM`, `ZFClass.IsModelFilterOn`, `ZFClass.IsModelProperFilterOn`, `ZFClass.IsModelFreeFilterOn`, `ZFClass.IsModelUltrafilterOn`, `ZFClass.IsModelModAntichainOn`, `ZFClass.IsModelIdealSaturated`, `ZFClass.IsModelFilterSaturated`, `ZFClass.IsModelKatetovLe`, `ZFClass.IsModelSuitableFilter`.
- `ZFClass.forcedGroundFilter`, `ZFClass.IsZFModel.forcedGroundFilter_mem`, `ZFClass.IsZFCModel.isModelFilterSaturated_forcedGroundFilter`: internal ground-model filter extraction and Wimmers's Lemma in `M.IsZFCModel`.

**Sources**: [Wimmers 1982](https://doi.org/10.1007/bf02761683), *The Shelah P-point independence theorem*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*


### Product c.c.c. Forcing and the c.c.c. Countable Covering Lemma

`PaperLib.SetTheory.Forcing.ProductCCC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/ProductCCC.lean) · 40 public theorems · 7 definitions · 650 lines

This module formalizes Kunen's countable covering lemma for c.c.c. forcing preorders and Kunen's characterization of when a product forcing preorder $\mathbb{P} \times \mathbb{Q}$ satisfies the countable chain condition (Kunen, *Set Theory: An Introduction to Independence Proofs*, Chapter VII, Lemma 5.5, and Chapter VIII, Lemma 5.3). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Maximal antichains inside a subset**: via Zorn's lemma, every subset $S \subseteq \mathbb{P}$ contains a forcing antichain $A \subseteq S$ maximal in $S$ (`Forcing.exists_maxAntichain_compat_subset`).
2. **Countable covering for c.c.c. forcing**: for a single-valued forcing relation $R : \mathbb{P} \to \iota \to Y \to \mathrm{Prop}$ (where compatible conditions cannot force distinct values for the same index), we define the possible-range sets `Forcing.possibleRange R` and `Forcing.possibleRangeBelow p₀ R`. Under `[HasCCC P]` and `[Countable ι]`, every possible range is countable (`Forcing.countable_possibleRange_of_hasCCC`, `Forcing.countable_possibleRangeBelow_of_hasCCC`), yielding the c.c.c. countable covering lemma (`Forcing.exists_countable_cover_of_hasCCC`, `Forcing.exists_countable_cover_nat_of_hasCCC`), together with its regular $\kappa$-c.c. generalization (`Forcing.card_possibleRange_lt_of_hasChainCondition`).
3. **Check-names for subsets of $\check{\mathbb{Q}}$**: a $\mathbb{P}$-name for a subset of $\check{\mathbb{Q}}$ is represented by a set $A \subseteq \mathbb{P} \times \mathbb{Q}$. We define the forcing relation $p \Vdash \check{q} \in A$ (`Forcing.ForcesMemCheck`), forcing that $A$ is an antichain in $\check{\mathbb{Q}}$ (`Forcing.ForcesAntichainCheck`, together with its direct pairwise characterization `Forcing.forcesAntichainCheck_iff_pairs`), forcing that $A$ is countable via a $\mathbb{P}$-name for a surjection from $\omega$ (`Forcing.ForcesCountableCheck`), and ground-model countable covering (`Forcing.ForcesCoveredByCountable`). Using the c.c.c. countable covering lemma, we prove that `ForcesCountableCheck` and `ForcesCoveredByCountable` coincide whenever `[HasCCC P]` (`Forcing.forcesCountableCheck_iff_forcesCoveredByCountable`).
4. **Kunen's product c.c.c. characterization**: defining `Forcing.ForcesCheckCCC p₀ Q` ($p_0 \Vdash_{\mathbb{P}} \text{``}\check{\mathbb{Q}}\text{ is c.c.c.''}$), we prove:
- `Forcing.HasCCC.forcesCheckCCC`: `HasCCC (P × Q) → ∀ p₀ : P, ForcesCheckCCC p₀ Q`;
- `Forcing.hasCCC_prod_iff_forall_forcesCheckCCC`: under `[HasCCC P]`, `HasCCC (P × Q) ↔ ∀ p₀ : P, ForcesCheckCCC p₀ Q`;
- `Forcing.hasCCC_prod_iff_forcesCheckCCC_top`: under `[OrderTop P]` and `[HasCCC P]`, `HasCCC (P × Q) ↔ ForcesCheckCCC (⊤ : P) Q`;
- `Forcing.hasCCC_prod_iff_and_forcesCheckCCC_top`: under `[OrderTop P]` and `[Nonempty Q]`, `HasCCC (P × Q) ↔ HasCCC P ∧ ForcesCheckCCC (⊤ : P) Q`.
5. **Concrete `[Nontrivial]` witnesses**: `BinaryTreeCond` forces `BinaryTreeCond` to be c.c.c. (`Forcing.forcesCheckCCC_top_binaryTreeCond`), whereas `BinaryTreeCond` does not force the nonzero power-set poset `{s : Set (Set ℕ) // s ≠ ⊥}` to be c.c.c. (`Forcing.not_forcesCheckCCC_top_binaryTreeCond_nonzeroPowerset`).

**Main definitions**

- `Forcing.possibleRange`, `Forcing.possibleRangeBelow`: global and localized sets of ground-model candidate values forced by a relation `R : P → ι → Y → Prop`.
- `Forcing.ForcesMemCheck`, `Forcing.ForcesAntichainCheck`, `Forcing.ForcesCountableCheck`, `Forcing.ForcesCoveredByCountable`: check-name forcing predicates for subsets of $\check{Q}$.
- `Forcing.ForcesCheckCCC`: predicate expressing that $p_0$ forces $\check{Q}$ to satisfy c.c.c.

**Main results**

- `Forcing.exists_maxAntichain_compat_subset`: Zorn existence of maximal antichains inside any subset `S ⊆ P`.
- `Forcing.countable_candidateValues_of_hasCCC`, `Forcing.countable_possibleRange_of_hasCCC`, `Forcing.countable_possibleRangeBelow_of_hasCCC`, `Forcing.exists_countable_cover_of_hasCCC`, `Forcing.exists_countable_cover_nat_of_hasCCC`, `Forcing.card_possibleRange_lt_of_hasChainCondition`: c.c.c. countable covering lemma and its regular $\kappa$-c.c. cardinal generalization.
- `Forcing.forcesAntichainCheck_iff_pairs`, `Forcing.forcesCountableCheck_iff_forcesCoveredByCountable`, `Forcing.forcesCheckCCC_iff_forcesCoveredByCountable`: pairwise check-antichain characterization and equivalence between forced countability and ground countable covering under `[HasCCC P]`.
- `Forcing.HasCCC.fst`, `Forcing.HasCCC.snd`, `Forcing.HasCCC.forcesCheckCCC`, `Forcing.hasCCC_prod_iff_forall_forcesCheckCCC`, `Forcing.hasCCC_prod_iff_forcesCheckCCC_top`, `Forcing.hasCCC_prod_iff_and_forcesCheckCCC_top`: Kunen's product c.c.c. characterization.
- `Forcing.forcesCheckCCC_top_binaryTreeCond`, `Forcing.not_forcesCheckCCC_top_binaryTreeCond_nonzeroPowerset`: positive and negative nontrivial witnesses on `BinaryTreeCond` and `{s : Set (Set ℕ) // s ≠ ⊥}`.

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Comfort & Negrepontis 1982](https://doi.org/10.1017/cbo9780511897337), *Chain Conditions in Topology*; [Todorčević 1989](https://doi.org/10.1090/conm/084), *Partition Problems in Topology*


### Suitable Ideal Parameters and the Weakly Precipitous Game $\Game(\mathbb{J})$

`PaperLib.SetTheory.Forcing.WeaklyPrecipitousGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/WeaklyPrecipitousGame.lean) · 56 public theorems · 10 definitions · 768 lines

This module formalizes Shelah's $OB_2$ suitable parameters of fine normal ideals and Jech–Eisworth's parameterized weakly precipitous infinite game $\Game(\mathbb{J})$ on an ordered set `α`:

1. **Suitable parameters (`Order.Ideal.IsSuitableParam`)**: a family `𝕁 : Set (Order.Ideal (Set α))` of ideals on a preorder `α` is a *suitable parameter* if every `J ∈ 𝕁` is a fine normal ideal (`Order.Ideal.IsFineNormal`), `𝕁` possesses a `≤`-least element $\min(\mathbb{J}) \in \mathbb{J}$, and for every `J ∈ 𝕁` and `J`-positive set `A ∉ J` there is an ideal `I ∈ 𝕁` extending `J.restrict A`. Every suitable parameter is nonempty with a unique minimum (`Order.Ideal.IsSuitableParam.minIdeal`), is closed under passing to upper cones `{I ∈ 𝕁 | J ≤ I}` (`Order.Ideal.IsSuitableParam.tail`), and includes both the full family `{J | J.IsFineNormal}` on `(ℵ₁ : Cardinal.{u}).ord.ToType` (with minimum `Order.nonstationaryIdeal`) and the restriction family `{J₀.restrict A | A ∉ J₀}` of any fine normal ideal `J₀` (`Order.Ideal.IsFineNormal.isSuitableParam_image_restrict`).
2. **The weakly precipitous game $\Game(\mathbb{J})$**: in a play of $\Game(\mathbb{J})$ beyond `J_start`, Player I (`Empty`) and Player II (`Non-empty`) alternate for `n : ℕ` stages: setting `J_{-1} := J_start`, at stage `n` Player I plays a `J_{n-1}`-positive subset `A_n ⊆ α` and Player II responds with an ideal `J_n ∈ 𝕁` satisfying `(J_{n-1}).restrict A_n ≤ J_n`. Player I wins the infinite run iff `⋂ n : ℕ, A_n = ∅`. We model Player I strategies via `Order.Ideal.WeaklyPrecipitousStrategy α`, define validity (`IsLegalPartialPlay`, `WeaklyPrecipitousStrategy.IsLegalFrom`, `WeaklyPrecipitousStrategy.IsLegalResponse`) and winning strategies (`WeaklyPrecipitousStrategy.IsWinningFrom`), prove that every valid strategy admits a full infinite valid response (`Order.Ideal.IsSuitableParam.exists_isLegalResponse`), and extract nonempty-intersection counter-plays against any valid non-winning strategy (`Order.Ideal.WeaklyPrecipitousStrategy.exists_nonempty_iInter_of_not_isWinningFrom`).
3. **Weakly precipitous and everywhere weakly precipitous parameters**: `Order.Ideal.IsWeaklyPrecipitous` asserts that `𝕁` is a suitable parameter on which Player I has no winning strategy from `min(𝕁)`, while `Order.Ideal.IsEverywhereWeaklyPrecipitous` asserts that every tail `{I ∈ 𝕁 | J ≤ I}` (`J ∈ 𝕁`) is weakly precipitous, proved equivalent to the absence of a Player I winning strategy in $\Game(\mathbb{J})$ beyond every `J ∈ 𝕁` (`Order.Ideal.isEverywhereWeaklyPrecipitous_iff`).
4. **Canonical witnesses under standard Lean axioms**: `{Order.Ideal.principal ({(⊤ : WithTop ℕ)}ᶜ)}` on `WithTop ℕ` is a nontrivial positive witness of `Order.Ideal.IsEverywhereWeaklyPrecipitous` (hence `Order.Ideal.IsWeaklyPrecipitous`), whereas `(∅ : Set (Order.Ideal (Set α)))` refutes `IsSuitableParam` and `IsWeaklyPrecipitous`, and the constant `Set.univ` strategy vs. the constant `∅` strategy furnish concrete valid non-winning and invalid strategy benchmarks on `(ℵ₁ : Cardinal.{u}).ord.ToType`.

**Main declarations**

- `Order.Ideal.IsSuitableParam`, `Order.Ideal.IsSuitableParam.nonempty`, `Order.Ideal.IsSuitableParam.minIdeal`, `Order.Ideal.IsSuitableParam.tail`, `Order.Ideal.IsFineNormal.isSuitableParam_image_restrict`, `Order.Ideal.isSuitableParam_setOf_isFineNormal`, `Order.Ideal.isSuitableParam_setOf_isFineNormal_aleph_one`
- `Order.Ideal.WeaklyPrecipitousStrategy`, `Order.Ideal.prevIdeal`, `Order.Ideal.IsLegalPartialPlay`, `Order.Ideal.WeaklyPrecipitousStrategy.IsLegalFrom`, `Order.Ideal.WeaklyPrecipitousStrategy.IsLegalResponse`, `Order.Ideal.WeaklyPrecipitousStrategy.IsWinningFrom`
- `Order.Ideal.IsSuitableParam.exists_isLegalResponse`, `Order.Ideal.WeaklyPrecipitousStrategy.exists_nonempty_iInter_of_not_isWinningFrom`
- `Order.Ideal.IsWeaklyPrecipitous`, `Order.Ideal.IsEverywhereWeaklyPrecipitous`, `Order.Ideal.isEverywhereWeaklyPrecipitous_iff`, `Order.Ideal.IsEverywhereWeaklyPrecipitous.isWeaklyPrecipitous`, `Order.Ideal.IsEverywhereWeaklyPrecipitous.tail`, `Order.Ideal.IsEverywhereWeaklyPrecipitous.exists_nonempty_iInter_of_isLegalFrom`
- `Order.Ideal.isEverywhereWeaklyPrecipitous_singleton_principal_compl_top`, `Order.Ideal.isEverywhereWeaklyPrecipitous_withTop_nat`, `Order.Ideal.not_isSuitableParam_empty`, `Order.Ideal.not_isWeaklyPrecipitous_empty`

**Sources**: [Jech 1984](https://doi.org/10.1016/0168-0072(84)90039-3), *Some properties of κ-complete ideals defined in terms of infinite games*; [Shelah 1994](https://doi.org/10.1093/oso/9780198537854.001.0001), *Cardinal Arithmetic*; [Donder & Levinski 1989](https://doi.org/10.1007/bf02937297), *On weakly precipitous filters*; [Eisworth 2025](https://doi.org/10.1090/proc/17299), *Galvin’s conjecture and weakly precipitous ideals*; [Foreman 2009](https://doi.org/10.1007/978-1-4020-5764-9_14), *Ideals and Generic Elementary Embeddings*


### standard Lean axioms and Soundness in the Boolean-Valued Universe $V^{(B)}$

`PaperLib.SetTheory.Forcing.ZFCSoundness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Forcing/ZFCSoundness.lean) · 4 public theorems · 14 definitions · 765 lines

We formalize the first-order standard Lean axioms and schemas in $\mathcal{L}_{\in}$ (`FirstOrder.Language.set`), prove Boolean-valued soundness of every standard Lean axioms in $V^{(B)}$ (`Forcing.BVSet`) using standard Lean axioms, and certify the de Bruijn encodings by proving satisfaction of every axiom in `ZFSet.{u}`.

**Main declarations**

- `Forcing.axExtensionality`, `Forcing.axEmpty`, `Forcing.axPairing`, `Forcing.axUnion`, `Forcing.axPowerset`, `Forcing.axInfinity`, `Forcing.axFoundation`, `Forcing.axSeparation`, `Forcing.axReplacement`, `Forcing.axChoice`, `Forcing.zfcAxioms`, `Forcing.mem_zfcAxioms_iff`: standard Lean axioms, schemas, and membership characterization.
- `Forcing.bvTruth_eq_top_of_mem_zfcAxioms`, `Forcing.BVSet.bvVal_zfcAxiom_eq_top`, `Forcing.realize_zfcAxioms_zfSet`: ZFC soundness in $V^{(B)}$ and `ZFSet` realization check.

**Sources**: [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Solovay 1970](https://doi.org/10.2307/1970696), *A Model of Set-Theory in Which Every Set of Reals is Lebesgue Measurable*


