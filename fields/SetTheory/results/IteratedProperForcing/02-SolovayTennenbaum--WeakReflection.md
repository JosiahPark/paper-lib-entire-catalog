# Iterated Proper Forcing — SolovayTennenbaum – WeakReflection

Area `PaperLib.SetTheory.IteratedProperForcing` of DeepMind's PaperLib: 112 modules, 2,560 public theorems, 687 definitions. This file is part 2 of 2 (28 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SolovayTennenbaum/ForcingPreservation` | 30 | Syntactic Forcing Formulas and CCC Cardinal/Cofinality Preservation |
| `SolovayTennenbaum/ForcingRelation` | 51 | Kunen Weak Forcing Relation and Internal Definability |
| `SolovayTennenbaum/ForcingTruth` | 9 | Forcing Truth Lemma over Transitive `ZF`-Model Classes |
| `SolovayTennenbaum/GenericExtension` | 15 | Generic Extensions as Transitive $\mathrm{ZFC}$-Model Classes and Nice Names |
| `SolovayTennenbaum/IteratedBookkeeping` | 13 | Ground Cohen Forcing and Universal Candidate-Name Bookkeeping |
| `SolovayTennenbaum/IteratedClosure` | 3 | Small CCC Subposet Closure and Cardinal Bounds |
| `SolovayTennenbaum/IteratedFactor` | 9 | Intermediate Factoring, Stage-Factor Generics, and Absorption |
| `SolovayTennenbaum/IteratedForcing` | 1 | Length-`κ` Finite-Support CCC Bookkeeping Forcing Iteration |
| `SolovayTennenbaum/IteratedNames` | 23 | Syntactic CCC Forcing Names and Conditional Order-Trimming |
| `SolovayTennenbaum/IteratedPoset` | 31 | Finite-Support Iteration Poset Structure and Definability |
| `SolovayTennenbaum/ModelCardinal` | 11 | Gödel Pairing, Regularity of Successor Cardinals, and Countable Closure in Transitive ZFC Models |
| `SolovayTennenbaum/ModelCombinatorics` | 18 | Internal Finite Combinatorics and Weak-Power Cardinal Bounds |
| `SolovayTennenbaum/ModelDefinability` | 93 | First-Order Definability and Set Operations in Transitive ZF Models |
| `SolovayTennenbaum/ModelDeltaSystem` | 2 | Internal $\Delta$-System Lemma and Maximal Antichains |
| `SolovayTennenbaum/ModelRecursion` | 15 | Transfinite Recursion, Rank, Collection, and Check Names in Transitive ZF Models |
| `SolovayTennenbaum/ModelSuslin` | 1 | Internal Suslin's Hypothesis from Martin's Axiom and `¬ CH` in Transitive ZFC Models |
| `SolovayTennenbaum/ModelWellOrder` | 16 | Internal Well-Ordering, Hartogs Ordinal, and Cardinal Successors in Transitive ZFC Models |
| `SolovayTennenbaum/TwoStepCCC` | 18 | Two-Step CCC Forcing Iterations and Order-Isomorphism Transport |
| `StationarySemiproper` | 2 | Stationary-Preserving Implies Semiproper under `SPFA` |
| `StrongReflection` | 14 | Solovay Splitting and the Strong Reflection Principle (`SRP`) from Martin's Maximum |
| `SuccMaster` | 14 | Successor-Stage Master Conditions for Countable-Support Iterations |
| `SuccStep` | 7 | Successor-Stage Master Condition Extension |
| `Supercompact` | 37 | Supercompact Cardinals, Fine Normal Ultrafilters, Laver Functions, and $\mathrm{NS}_{\omega_1}$ |
| `SupercompactUltrapower` | 10 | Supercompact Ultrapowers, Closure, and Projection Preservation |
| `TwoStep/Basic` | 32 | Fibered Forcing Families, Two-Step Iterations, and Generic Fibers |
| `TwoStep/ChainCondition` | 20 | Solovay–Tennenbaum Two-Step Chain Condition, Closure Permanence, and Maximal-Antichain Names |
| `TwoStep/GenericFilter` | 21 | Two-Step Generic Filter Decomposition and Density Projection |
| `WeakReflection` | 1 | Weak Reflection Principle (`WRP`) from the Semiproper Forcing Axiom (`SPFA`) |

### Syntactic Forcing Formulas and CCC Cardinal/Cofinality Preservation

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.ForcingPreservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/ForcingPreservation.lean) · 30 public theorems · 10 definitions · 1,387 lines

Syntactic first-order formulas (under standard Lean axioms) in `Language.set` (for unordered pairs, Kuratowski pairs, relation membership, single-valuedness, forcing preorders, injections, antichains, and internal ccc), together with their realization and Kunen forcing characterizations, followed by the ccc covering lemma and full preservation of ordinals, inner-model cardinals, inner-model regular cardinals, and $\omega_1^M$ across any $M$-ccc generic extension `M.genericExtension G`.

**Main declarations**

- `ZFClass.upairFormula`, `ZFClass.pairFormula`, `ZFClass.pairMemFormula`, `ZFClass.singleValFormula`, `ZFClass.posetFormula`, `ZFClass.funcFormula`, `ZFClass.injFormula`, `ZFClass.antichainFormula`, `ZFClass.cccFormula`, and their `realize_*` / `forces_*` theorems.
- `ZFSet.nameVal_rank_le`, `ZFClass.ord_mem_genericExtension_iff`.
- `ZFClass.ccc_covering_func`.
- `ZFClass.ccc_isInnerModelRegularCardinal_iff`, `ZFClass.ccc_isInnerModelCardinal_iff`, `ZFClass.ccc_modelOmegaOne_eq`.

**Literature-linked results**

- *theorem, close match* — Parameter-free first-order formulas in the language of set theory expressing unordered/Kuratowski pairs, single-valuedness, forcing posets, functions, injections, antichains, and ccc. (9 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Rank bound rank(val_G(τ)) ≤ rank(τ) and equality of ordinals between M and M[G]. (2 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — CCC covering lemma (every function f : A → B in M[G] is covered by a relation F ∈ M with M-countable fibers) and preservation of regular cardinals, cardinals, and ω₁^M in ccc generic extensions. (4 declarations; Cohen 1963; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Cohen 1963](https://doi.org/10.1073/pnas.50.6.1143), *The Independence of the Continuum Hypothesis*


### Kunen Weak Forcing Relation and Internal Definability

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.ForcingRelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/ForcingRelation.lean) · 51 public theorems · 9 definitions · 1,274 lines

Development (under standard Lean axioms) of Kunen's weak forcing relation over an arbitrary transitive $\mathrm{ZF}$-model class `M : ZFClass.{u}` and forcing preorder `(pSet, leSet, one)`:

1. **Atomic forcing (`ZFSet.StFrcsEq`, `ZFSet.StFrcsMem`)**: well-founded definition of equality forcing by recursion on `max τ₁.rank τ₂.rank`, non-recursive membership forcing, algebraic laws (symmetry, reflexivity, transitivity, monotonicity, density, congruence), and syntactic check-name decidability (`stFrcsEq_checkName_iff`, `stFrcsMem_checkName_iff`).
2. **Internal definability (`isDef_forcesEq`, `isDef_forcesMem`)**: transitive forcing witnesses (`ZFClass.IsForcesWitness`) constructed in `M` by transfinite recursion on rank, yielding uniform first-order definability of `StFrcsEq` and `StFrcsMem` in `(pSet, leSet, p, τ₁, τ₂)`.
3. **General forcing (`ZFClass.StFrcs`)**: structural recursion on `Language.set.BoundedFormula`, monotonicity, density, congruence, derived connective rules (`∼`, `⊓`, `⊔`, `ex`, bounded check-name quantifiers), and uniform definability (`isDef_forces`).

**Main declarations**

- `ZFSet.StFrcsEq`, `ZFSet.stFrcsEq_iff`, `ZFSet.StFrcsMem`, `ZFSet.stFrcsMem_iff`.
- `ZFClass.IsForcesWitness`, `ZFClass.isDef_forcesEq`, `ZFClass.isDef_forcesMem`.
- `ZFClass.evalNameM`, `ZFClass.StFrcs`, `ZFClass.StFrcs.mono`, `ZFClass.StFrcs.dense`, `ZFClass.StFrcs.congr`, `ZFClass.isDef_forces`.

**Literature-linked results**

- *theorem, exact match* — Kunen's weak atomic forcing relations (equality by recursion on max rank, membership) and general forcing relation StFrcs over a transitive ZF-model class, plus canonical pair names. (8 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Forcing Definability Lemma (uniform first-order definability of atomic and general Kunen weak forcing in M), monotonicity, density, extensional congruence, and check-name decidability. (8 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Forcing Truth Lemma over Transitive `ZF`-Model Classes

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.ForcingTruth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/ForcingTruth.lean) · 9 public theorems · 0 definitions · 618 lines

Proof (under standard Lean axioms) of the Forcing Truth Lemma for Kunen's weak forcing relation (`ZFSet.StFrcsEq`, `ZFSet.StFrcsMem`, `ZFClass.StFrcs`) over any transitive `ZF`-model class `M : ZFClass.{u}` and any `M`-generic filter `G` for a forcing preorder `(pSet, leSet, one)` in `M`:

1. **Generic filter density helpers**: `ZFClass.IsGenericFilter.exists_le_three`, `ZFClass.IsGenericFilter.exists_dense_below`, and `ZFClass.IsGenericFilter.exists_dense_below_of_isDef`.
2. **Atomic truth**: `ZFClass.forcesEq_truth_iff` (by well-founded induction on `ZFSet.pairRank`) and `ZFClass.forcesMem_truth_iff`.
3. **General truth**: `ZFClass.forces_truth_iff` (by structural induction on `FirstOrder.Language.set.BoundedFormula`) and `ZFClass.forces_truth_iff_of_val` for arbitrary assignments into `M.genericExtension G`.

**Main declarations**

- `ZFClass.IsGenericFilter.exists_le_three`, `ZFClass.IsGenericFilter.exists_dense_below`, `ZFClass.IsGenericFilter.exists_dense_below_of_isDef`.
- `ZFClass.forcesEq_truth_iff`, `ZFClass.forcesMem_truth_iff`.
- `ZFClass.forces_truth_iff`, `ZFClass.forces_truth_iff_of_val`.

**Literature-linked results**

- *theorem, exact match* — Atomic and general Forcing Truth Lemma: M[G] ⊨ φ(val_G(τ⃗)) iff ∃ p ∈ G, p ⊩* φ(τ⃗). (4 declarations; Cohen 1963; Kunen 1980; Jech 2003)
- *theorem, close match* — Dense-below intersection lemmas for M-generic filters and fixed-parameter definability of forcing predicates used in the Truth Lemma induction. (5 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Cohen 1963](https://doi.org/10.1073/pnas.50.6.1143), *The Independence of the Continuum Hypothesis*


### Generic Extensions as Transitive $\mathrm{ZFC}$-Model Classes and Nice Names

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.GenericExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/GenericExtension.lean) · 15 public theorems · 0 definitions · 818 lines

Proof (under standard Lean axioms) of the Fundamental Theorem of Forcing for any transitive $\mathrm{ZF}$- or $\mathrm{ZFC}$-model class `M : ZFClass.{u}` and any `M`-generic filter `G` for a forcing preorder `(pSet, leSet, one)` in `M`:

1. **Ground embedding, transitivity, and generic filter membership**: `ZFClass.stSubs_genericExtension`, `ZFClass.stTransitiveClass_genericExtension`, `ZFClass.gSet_mem_genericExtension`.
2. **$\mathrm{ZF}$ axioms in `M.genericExtension G`**: `ZFClass.stSatsComprehension_genericExtensionMod`, `ZFClass.stSatsPowerset_genericExtensionMod`, `ZFClass.stRudimentaryClosed_genericExtension`, `ZFClass.stSatsReplacement_genericExtensionMod`, `ZFClass.stZFModel_genericExtension`.
3. **Axiom of Choice in `M.genericExtension G`**: `ZFClass.stSatsChoice_genericExtensionMod`, `ZFClass.isZFCModel_genericExtension_of_generic`.
4. **Uniform Nice Name Lemma**: `ZFClass.exists_niceName_subset` constructs, purely inside `M`, a nice name `σ ∈ M` on a ground set `X ∈ M` whose fibers are antichains in `(pSet, leSet)` and which evaluates to `nameVal G ρ` for every `M`-generic `G` with `nameVal G ρ ⊆ X`.

**Main declarations**

- `ZFClass.stSubs_genericExtension`, `ZFClass.stTransitiveClass_genericExtension`, `ZFClass.gSet_mem_genericExtension`.
- `ZFClass.stZFModel_genericExtension`, `ZFClass.isZFCModel_genericExtension_of_generic`.
- `ZFClass.exists_niceName_subset`.

**Literature-linked results**

- *theorem, exact match* — Fundamental Theorem of Forcing: for any transitive ZF- (resp. ZFC-) model class M and M-generic filter G, M[G] is a transitive ZF- (resp. ZFC-) model class with M ⊆ M[G] and G ∈ M[G]. (10 declarations; Cohen 1963; Cohen 1964; Kunen 1980; Jech 2003)
- *theorem, exact match* — Nice Name Lemma: every P-name for a subset of a ground set X ∈ M is equivalent to a nice name σ ∈ M whose fibers on X are antichains in P. (1 declaration; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Cohen 1963](https://doi.org/10.1073/pnas.50.6.1143), *The Independence of the Continuum Hypothesis*; [Cohen 1964](https://doi.org/10.1073/pnas.51.1.105), *The Independence of the Continuum Hypothesis, II*


### Ground Cohen Forcing and Universal Candidate-Name Bookkeeping

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.IteratedBookkeeping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/IteratedBookkeeping.lean) · 13 public theorems · 3 definitions · 1,140 lines

Flags: 2 formalization caveats

Ground Cohen forcing and bookkeeping infrastructure (under standard Lean axioms) inside a transitive `ZFC`-model class `M` for the Solovay–Tennenbaum ccc forcing iteration of length $\kappa$:

1. **Ground Cohen forcing `(ω, leCohen, ∅)`**: `ZFClass.IsZFCModel.exists_cohenPoset` builds a forcing poset `(ω, leCohen, ∅) ∈ M` isomorphic in `M` to `(ω ⇀_fin 2)^M` with top condition `∅` corresponding to the empty finite function. `ZFClass.cohenRealSet_notMem_of_isGenericFilter` shows that for any transitive `ZF`-model `N ⊇ M` and `N`-generic filter `H`, the Cohen real `cohenRealSet eC Hset ⊆ ω` does not belong to `N`.
2. **Candidate-name decoding `decodeRelName`**: decodes a pair `(θ, g)` where `θ < κ` (`∅ ∈ θ`) and `g : (θ × θ) → [U]^{≤ω}` (`U = (κ ⇀_fin κ)^M`) into a `U`-name for a subset of `θ × θ`, with uniform first-order definability `ZFClass.isDef_isDecodeRelName`.
3. **Universal candidate pool and bookkeeping surjection**: under `ω < κ`, `M.IsInnerModelRegularCardinal κ`, and `M.HasModelWeakPowerEq κ`, `ZFClass.IsZFCModel.exists_bookkeeping` shows that `M.candidatePool κ ∈ M` and builds a function `Φ ∈ M` from `κ.toZFSet` onto `M.candidatePool κ` hitting every candidate at a nonzero ordinal `γ ∈ κ.toZFSet`.

**Main declarations**

- `ZFClass.cohenRealSet`, `ZFClass.IsZFModel.cohenRealSet_mem`
- `ZFClass.IsZFCModel.exists_cohenPoset`, `ZFClass.cohenRealSet_notMem_of_isGenericFilter`
- `ZFClass.decodeRelName`, `ZFClass.IsZFModel.decodeRelName_mem`, `ZFClass.isDef_isDecodeRelName`
- `ZFClass.candidatePool`, `ZFClass.IsZFCModel.exists_bookkeeping`

**Literature-linked results**

- *theorem, close match* — Cohen real extraction from a generic filter on (ω, leCohen, ∅), decoding of candidate relation names, and universal candidate pool of ccc forcing codes below κ. (3 declarations; Solovay & Tennenbaum 1971; Kunen 1980; Jech 2003)
- *theorem, exact match* — Construction of Cohen forcing Add(ω, 1) coded on ω inside M and genericity proof that its Cohen real lies outside every transitive ZF-model N ⊇ M for which H is N-generic. (2 declarations; Cohen 1963; Kunen 1980; Jech 2003)
- *theorem, close match* — Existence of a bookkeeping surjection Φ : κ ↠ candidatePool(κ) in M under regularity of κ > ω and (2^{&lt;κ})^M = κ. (3 declarations; Solovay & Tennenbaum 1971; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Solovay & Tennenbaum 1971](https://doi.org/10.2307/1970860), *Iterated Cohen Extensions and Souslin's Problem*; [Cohen 1963](https://doi.org/10.1073/pnas.50.6.1143), *The Independence of the Continuum Hypothesis*


### Small CCC Subposet Closure and Cardinal Bounds

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.IteratedClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/IteratedClosure.lean) · 3 public theorems · 0 definitions · 1,182 lines

Provides internal `ZFC` cardinality and subposet closure tools for the final Solovay–Tennenbaum proof of `(2^{ℵ₀})^{M[G]} = κ` and `MA`:

1. `ZFClass.IsZFModel.exists_funcSpaceIn_postcomp_inj`: post-composition along an injection `ι : C ↪ D` injects `(C^A)^M` into `(D^A)^M`.
2. `ZFClass.IsZFModel.exists_prod_inj_cardinal`: for any ordinals `α, β ≤ μ` below an infinite `M`-cardinal `μ`, `α × β` injects inside `M` into `μ`.
3. `ZFClass.IsZFCModel.exists_small_ccc_subposet`: inside any transitive `ZFC`-model `N`, given an `N`-ccc poset `(Q, leQ, oneQ)` and a family `𝒟 ∈ N` of dense subsets of `N`-size `≤ λ`, constructs an `N`-cardinal `θ₀ ≤ max λ ω` (`∅ ∈ θ₀.toZFSet`), an order-isomorphic `N`-ccc subposet `(θ₀, le₀, ∅)` via `b : θ₀ ≃ Qs ⊆ Q` with `pair ∅ oneQ ∈ b`, and a code `Dcode ⊆ λ × θ₀` whose slices are dense in `(θ₀, le₀)` and map under `b` into the corresponding sets in `𝒟`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsZFModel.exists_funcSpaceIn_postcomp_inj`, `IsZFModel.exists_prod_inj_cardinal`, `IsZFCModel.exists_small_ccc_subposet`

**Literature-linked results**

- *theorem, close match* — Reflection/closure reduction of MA(λ): given an N-ccc poset Q and ≤ λ dense subsets in N, constructs an order-isomorphic N-ccc subposet on an ordinal θ₀ ≤ max(λ, ω) preserving compatibility and density. (1 declaration; Martin & Solovay 1970; Solovay & Tennenbaum 1971; Kunen 1980; Jech 2003)
- *theorem, exact match* — Internal post-composition injection on function spaces and cardinal absorption α × β ↪ μ for ordinals α, β ≤ μ with μ an infinite M-cardinal. (2 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal cohen extensions*; [Solovay & Tennenbaum 1971](https://doi.org/10.2307/1970860), *Iterated Cohen Extensions and Souslin's Problem*


### Intermediate Factoring, Stage-Factor Generics, and Absorption

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.IteratedFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/IteratedFactor.lean) · 9 public theorems · 1 definitions · 1,079 lines

Develops the generic-extension factoring and absorption infrastructure for the length-`κ` finite-support ccc iteration constructed in `IteratedForcing.lean`:

1. **Minimality of generic extensions**: `ZFClass.IsZFModel.nameVal_mem_of_gSet_mem` and `ZFClass.genericExtension_subset_of_gSet_mem` show via internal transfinite recursion that any transitive `ZF`-model `N ⊇ M` containing the set `gSet` of elements of `G` contains the entire generic extension `M.genericExtension G`.
2. **Downward absoluteness of ccc**: `ZFClass.hasModelCCC_of_subset_of_modelOmegaOne_eq` shows that if `N₁ ⊆ N₂` are transitive `ZFC`-models with `N₁.modelOmegaOne = N₂.modelOmegaOne`, then any poset in `N₁` that is `N₂`-ccc is already `N₁`-ccc.
3. **Intermediate and stage-factor generic filters**: `ZFClass.isGenericFilter_iterRestrict` extracts intermediate `M`-generic filters `G_α = G ∩ P_α`, and `ZFClass.isGenericFilter_stageFactor` extracts the `M[G_α]`-generic stage-factor filter `H_α` for `(θ_α, nameVal G_α (leName α), ∅)` inside `M[G_{α+1}]`.
4. **Absorption lemma**: `ZFClass.exists_stage_absorb_subset` and `ZFClass.nameVal_restrictRelName_decodeRelName_eq` show that every subset `Y ∈ M[G]` of a ground set `X ∈ M` of `M`-size `< κ` is coded by a ground function `g` from `X` into countable subsets of `U` whose conditions all lie in `P_β` for some stage `β < κ`, so `Y ∈ M[G_β]` and `restrictRelName (P_α) ∅ θ₀ (decodeRelName U ∅ θ₀ g)` evaluates to `Y` in `M[G_α]` for every `β ≤ α ≤ κ`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsZFModel.nameVal_mem_of_gSet_mem`, `genericExtension_subset_of_gSet_mem`, `hasModelCCC_of_subset_of_modelOmegaOne_eq`, `denseFormula`, `denseFormula_def`, `realize_denseFormula`, `isGenericFilter_iterRestrict`, `isGenericFilter_stageFactor`, `exists_stage_absorb_subset`, `nameVal_restrictRelName_decodeRelName_eq`

**Literature-linked results**

- *theorem, close match* — Parameter-free first-order formula expressing downward density of a subset inside a forcing poset. (1 declaration; Kunen 1980)
- *theorem, exact match* — Minimality of generic extensions: any transitive ZF-model class N ⊇ M containing a set coding G satisfies M[G] ⊆ N. (2 declarations; Cohen 1963; Kunen 1980; Jech 2003)
- *theorem, exact match* — Downward absoluteness of the countable chain condition between transitive ZFC-model classes sharing the same ω₁. (1 declaration; Kunen 1980; Jech 2003)
- *theorem, close match* — Intermediate M-generic filter restriction G_α = G ∩ P_α, M[G_α]-generic stage-factor extraction H_α ∈ M[G_{α+1}], and absorption of every subset Y ∈ M[G] of a ground set X of M-size &lt; κ at some stage β &lt; κ. (4 declarations; Solovay & Tennenbaum 1971; Kunen 1980; Jech 2003; Baumgartner 1983)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*; [Cohen 1963](https://doi.org/10.1073/pnas.50.6.1143), *The Independence of the Continuum Hypothesis*; [Solovay & Tennenbaum 1971](https://doi.org/10.2307/1970860), *Iterated Cohen Extensions and Souslin's Problem*


### Length-`κ` Finite-Support CCC Bookkeeping Forcing Iteration

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.IteratedForcing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/IteratedForcing.lean) · 1 public theorems · 0 definitions · 1,197 lines

Constructs inside any transitive $\mathrm{ZFC}$-model class `M` (with regular cardinal $\kappa > (\omega_1)^M$ satisfying $(2^{<\kappa})^M = \kappa$) a length-$\kappa$ finite-support forcing iteration `(P_α, leP_α, ∅)_{α ≤ κ}` in `M` via internal transfinite recursion (`ZFClass.IsZFModel.transfiniteRecursion`), interspersing ground Cohen forcing with all trimmed candidate ccc names from `M.candidatePool κ`.

**Main declarations**

- `ZFClass.IsZFCModel.exists_solovayTennenbaum_iteration`: constructs the complete length-`κ` ccc bookkeeping iteration in `M` with subposet, projection, amalgamation, and successor characterization lemmas.

**Literature-linked results**

- *theorem, exact match* — Internal transfinite-recursion construction of the length-κ finite-support ccc bookkeeping iteration (P_α, ≤_α, ∅)_{α ≤ κ} over M for regular κ > ω₁^M with (2^{&lt;κ})^M = κ, preserving ccc at successor and limit stages. (1 declaration; Solovay & Tennenbaum 1971; Martin & Solovay 1970; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*; [Cummings 2010](https://doi.org/10.1007/978-1-4020-5764-9_13), *Iterated Forcing and Elementary Embeddings*; [Solovay & Tennenbaum 1971](https://doi.org/10.2307/1970860), *Iterated Cohen Extensions and Souslin's Problem*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal cohen extensions*


### Syntactic CCC Forcing Names and Conditional Order-Trimming

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.IteratedNames` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/IteratedNames.lean) · 23 public theorems · 4 definitions · 962 lines

Flags: 2 formalization caveats

Syntactic forcing lemmas (under standard Lean axioms) for `posetFormula`, `cccFormula`, and conditional name-trimming inside a transitive `ZF`-model class `M`, built on `TwoStepCCC`:

1. **Syntactic pair injectivity**: `ZFSet.StFrcsEq.pairName_injective` shows that forcing equality of two Kuratowski pair names forces componentwise equality.
2. **Syntactic forcing of ground posets and ccc**: `ZFClass.forces_posetFormula_checkName`, `ZFClass.forces_cccFormula_checkName_omega0` (every ground forcing poset on `ω` is forced to satisfy `cccFormula`), and `ZFClass.forces_cccFormula_indiscrete` (the indiscrete preorder `(θ, θ × θ, ∅)` is forced to satisfy `cccFormula`).
3. **Conditional trimming `trimLeName`**: given a candidate relation name `R` for a subset of `θ × θ`, `ZFClass.trimLeName M P leP oneP θ R` agrees with `restrictRelName P oneP θ R` below any condition forcing `cccFormula` and collapses to the indiscrete preorder `check (θ × θ)` below any condition forcing `∼cccFormula`, so `oneP` unconditionally forces `cccFormula` for `trimLeName`.

**Main declarations**

- `ZFSet.StFrcsEq.pairName_injective`
- `ZFClass.forces_posetFormula_checkName`
- `ZFClass.forces_cccFormula_checkName_omega0`
- `ZFClass.forces_cccFormula_indiscrete`
- `ZFClass.ForcesCCCOn`, `ZFClass.ForcesNotCCCOn`, `ZFClass.restrictRelName`, `ZFClass.trimLeName`
- `ZFClass.isDef_forcesCCCOn`, `ZFClass.isDef_forcesNotCCCOn`, `ZFClass.isDef_isRestrictRelName`, `ZFClass.isDef_isTrimLeName`
- `ZFClass.forcesEq_trimLeName_of_forcesCCC`, `ZFClass.forcesEq_trimLeName_of_forcesNotCCC`, `ZFClass.forces_cccFormula_trimLeName`

**Literature-linked results**

- *theorem, close match* — Unbundled ccc-forcing predicates and conditional order-trimming (retaining the candidate order where forced ccc and collapsing to the trivial indiscrete preorder where forced non-ccc). (4 declarations; Solovay & Tennenbaum 1971; Kunen 1980; Jech 2003)
- *theorem, close match* — Every trimmed candidate order name is unconditionally forced by 1_P to satisfy cccFormula, agrees with the original candidate below conditions forcing ccc, and is first-order definable over M. (10 declarations; Solovay & Tennenbaum 1971; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*; [Solovay & Tennenbaum 1971](https://doi.org/10.2307/1970860), *Iterated Cohen Extensions and Souslin's Problem*


### Finite-Support Iteration Poset Structure and Definability

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.IteratedPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/IteratedPoset.lean) · 31 public theorems · 3 definitions · 531 lines

Flags: 1 formalization caveat

Defines the coordinate lookup `ZFSet.coordVal`, the finite-support iteration poset `ZFClass.iterPoset`, and its pointwise forcing preorder `ZFClass.iterLe`, together with first-order definability in any transitive `ZF`-model `M`, `ForcesCCCOn` poset-axiom helpers, partial-function algebra lemmas, and limit-ordinal finiteness / `(ω₁)^M`-unboundedness lemmas.

**Main declarations**

- `ZFSet.coordVal`: coordinate lookup on partial functions (defaulting to `∅`).
- `ZFClass.iterPoset`, `ZFClass.iterLe`: finite-support stage poset and pointwise forcing order, with membership characterizations (`mem_iterPoset_iff`, `pair_mem_iterLe_iff`) and definability (`isDef_mem_iterPoset`, `isDef_isIterPoset`, `isDef_mem_iterLe`, `isDef_isIterLe`).
- `ZFClass.exists_lt_of_isModelFinite_subset_limit`: every `M`-finite subset of a limit ordinal is bounded below it.

**Literature-linked results**

- *theorem, close match* — Finite-support stage-α iteration poset (as finite partial functions with nonzero values) and pointwise forcing preorder determined by a stage prefix sequence. (3 declarations; Solovay & Tennenbaum 1971; Kunen 1980; Jech 2003; Baumgartner 1983)
- *theorem, close match* — First-order definability and M-membership of finite-support iteration posets/orders, uncountability of unbounded subsets of ω₁^M, and boundedness of M-finite subsets of limit ordinals. (6 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*; [Solovay & Tennenbaum 1971](https://doi.org/10.2307/1970860), *Iterated Cohen Extensions and Souslin's Problem*


### Gödel Pairing, Regularity of Successor Cardinals, and Countable Closure in Transitive ZFC Models

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.ModelCardinal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/ModelCardinal.lean) · 11 public theorems · 0 definitions · 832 lines

Cardinal arithmetic and regularity (under standard Lean axioms) inside arbitrary transitive $\mathrm{ZF}$- and $\mathrm{ZFC}$-model classes `M : ZFClass.{u}`:

1. **Limit cardinals and Gödel pairing**: `IsZFModel.stSuccLimit_of_isInnerModelCardinal`, `IsZFModel.exists_godelPairing` (bijection `κ ≃ κ × κ` in `M` with `β ≤ α` and `γ ≤ α`), and `IsZFModel.stExst_isZFInjection_prod_self`.
2. **Regularity of successor cardinals and countable-union closure**: `IsZFModel.bdd_of_isInnerModelRegularCardinal`, `IsZFCModel.stInnerModelRegCardinal_innerModelOrdSuccCard`, `IsZFCModel.stInnerModelRegCardinal_modelOmegaOneCard`, `IsZFCModel.isModelCountable_sUnion`, and `IsZFCModel.isModelCountable_union`.

**Main declarations**

- `ZFClass.IsZFModel.stSuccLimit_of_isInnerModelCardinal`, `ZFClass.IsZFModel.exists_godelPairing`, `ZFClass.IsZFModel.stExst_isZFInjection_prod_self`.
- `ZFClass.IsZFModel.bdd_of_isInnerModelRegularCardinal`, `ZFClass.IsZFCModel.stInnerModelRegCardinal_innerModelOrdSuccCard`, `ZFClass.IsZFCModel.stInnerModelRegCardinal_modelOmegaOneCard`, `ZFClass.IsZFCModel.isModelCountable_sUnion`, `ZFClass.IsZFCModel.isModelCountable_union`.

**Literature-linked results**

- *theorem, exact match* — Internal Gödel canonical pairing bijection κ ≃ κ × κ in M for any infinite M-cardinal κ, satisfying β ≤ α and γ ≤ α whenever e(α) = (β, γ). (2 declarations; Gödel 1940; Kunen 1980; Jech 2003)
- *theorem, exact match* — Infinite cardinals are limit ordinals; successor cardinals (in particular ω₁^M) are regular under AC; and a countable union of countable sets is countable inside M. (6 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Gödel 1940](https://doi.org/10.1515/9781400881635), *The Consistency of the Continuum Hypothesis*


### Internal Finite Combinatorics and Weak-Power Cardinal Bounds

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.ModelCombinatorics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/ModelCombinatorics.lean) · 18 public theorems · 2 definitions · 1,278 lines

Internal finite combinatorics and cardinal bounds (under standard Lean axioms) inside an arbitrary transitive $\mathrm{ZF}$/$\mathrm{ZFC}$ model class `M`, built on `ModelCardinal`:

1. **Model-finite sets and finite partial functions**: `ZFClass.IsModelFinite`, `ZFClass.isDef_isModelFinite`, absoluteness `ZFClass.IsZFModel.isModelFinite_iff_card_lt_aleph0`, closure properties, and `ZFClass.finPartialFuncsIn`.
2. **Cardinal bounds inside `M`**:
- `ZFClass.IsZFModel.finPartialFuncsIn_inj`: for any infinite `M`-cardinal $\kappa$, the set of finite partial functions from $\kappa$ to $\kappa$ injects in `M` into $\kappa$.
- `ZFClass.IsZFCModel.funcSpaceIn_inj_of_hasModelWeakPowerEq`: if $\kappa$ is `M`-regular with $\omega < \kappa$ and $(2^{<\kappa})^M = \kappa$, then $(\kappa^\mu)^M$ injects in `M` into $\kappa$ for every $\mu < \kappa$.
- `ZFClass.IsZFCModel.countableSubsets_inj_of_hasModelWeakPowerEq`: under the same hypotheses, the family of `M`-countable subsets of any `X ∈ M` injecting into $\kappa$ injects in `M` into $\kappa$.

**Main declarations**

- `ZFClass.IsModelFinite`, `ZFClass.isDef_isModelFinite`, `ZFClass.IsZFModel.isModelFinite_iff_card_lt_aleph0`, `ZFClass.finPartialFuncsIn`, `ZFClass.IsZFModel.finPartialFuncsIn_mem`.
- `ZFClass.IsZFModel.finPartialFuncsIn_inj`, `ZFClass.IsZFCModel.funcSpaceIn_inj_of_hasModelWeakPowerEq`, `ZFClass.IsZFCModel.countableSubsets_inj_of_hasModelWeakPowerEq`.

**Literature-linked results**

- *theorem, exact match* — Internal finiteness and the set (A ⇀_fin B)^M of M-finite partial functions inside a transitive class M. (2 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Absoluteness of finiteness, cardinality |κ ⇀_fin κ| = κ for infinite M-cardinals κ, and function-space / countable-subset cardinality bounds under regular κ > ω and (2^{&lt;κ})^M = κ. (6 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### First-Order Definability and Set Operations in Transitive ZF Models

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.ModelDefinability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/ModelDefinability.lean) · 93 public theorems · 12 definitions · 886 lines

Flags: 5 formalization caveats

Metamathematical definability calculus and internal set-theoretic operations (in Lean with standard axioms) inside arbitrary transitive $\mathrm{ZF}$-model classes `M : ZFClass.{u}` (without assuming `M` contains all ambient ordinals):

1. **First-order definability (`ZFClass.StDef`)**: closure under Boolean connectives, quantifiers, parameter specialization, relabeling, bounded formulas, Comprehension (`StDef.sep_mem`), and Replacement (`StDef.replacement`).
2. **Set-theoretic operations and definable relations**: domains, ranges, restrictions, compositions, inverses, identity maps, partial functions, internal powersets, and function spaces, together with `StDef` witnesses for all basic ZF relations and forcing posets.
3. **Basic `ZF`-model closure**: membership of `ω`, bounded ordinals, domains, ranges, restrictions, compositions, inverses, identity maps, internal powersets, and function spaces.

**Main declarations**

- `ZFClass.StDef`, `ZFClass.StDef.sep_mem`, `ZFClass.StDef.replacement`, `ZFClass.StDef.of_boundedFormula`.
- `ZFSet.dom`, `ZFSet.ran`, `ZFSet.funcRestrict`, `ZFSet.funcComp`, `ZFSet.funcInv`, `ZFSet.funcId`, `ZFSet.IsPartialFunc`, `ZFClass.powersetIn`, `ZFClass.funcSpaceIn`.
- `ZFClass.IsZFModel.funcSpaceIn_mem`, `ZFClass.IsZFModel.powersetIn_mem`.

**Literature-linked results**

- *theorem, close match* — First-order definability with parameters over (M, ∈), Kuratowski-pair domain/range/restriction/composition/converse/identity operations, partial functions, and relativized powerset and function space. (10 declarations; Kunen 1980; Jech 2003)
- *theorem, close match* — Comprehension and Replacement schemas for first-order definable predicates over M, definability of elementary set-theoretic and forcing predicates, and internal membership of powersetIn and funcSpaceIn. (15 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Internal $\Delta$-System Lemma and Maximal Antichains

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.ModelDeltaSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/ModelDeltaSystem.lean) · 2 public theorems · 0 definitions · 708 lines

Internal $\Delta$-system lemma (under standard Lean axioms) on $(\omega_1)^M$ and maximal antichain existence inside an arbitrary transitive $\mathrm{ZFC}$-model class `M`, built on `ModelCombinatorics`.

**Main declarations**

- `ZFClass.IsZFCModel.deltaSystem_modelOmegaOne`, `ZFClass.IsZFCModel.exists_maximal_antichain`.

**Literature-linked results**

- *theorem, narrower than source* — The (ω₁)^M case of the Δ-system / sunflower lemma (originally due to Shanin 1946 and Erdős–Rado 1960) for families of finite sets, formalized inside an arbitrary transitive ZFC-model class M. (1 declaration; Erdős & Rado 1960; Kunen 1980; Jech 2003)
- *theorem, exact match* — Every subset S ∈ M of a forcing poset in M contains a maximal antichain A ∈ M. (1 declaration; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Erdős & Rado 1960](https://doi.org/10.1112/jlms/s1-35.1.85), *Intersection Theorems for Systems of Sets*


### Transfinite Recursion, Rank, Collection, and Check Names in Transitive ZF Models

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.ModelRecursion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/ModelRecursion.lean) · 15 public theorems · 3 definitions · 1,114 lines

Internal recursion principles (under standard Lean axioms) inside arbitrary transitive $\mathrm{ZF}$-model classes `M : ZFClass.{u}` (without assuming `M` contains all ambient ordinals):

1. **Transitive closure and rank**: `IsZFModel.stTransitiveClsre_mem`, `IsZFModel.stRk_toZFSet_mem`, and first-order definability of the von Neumann rank function (`isDef_isRank`).
2. **Ordinal transfinite recursion (`IsZFModel.transfiniteRecursion`)**: general definable transfinite recursion along any ordinal `θ` with `θ.toZFSet ∈ M`.
3. **Rank slices and Scott-trick Collection**: `IsZFModel.stRnkSlic_mem` and `IsZFModel.collection`.
4. **Canonical check names**: `IsZFModel.stChckNam_mem` and `isDef_isCheckName`.

**Main declarations**

- `ZFClass.IsZFModel.stTransitiveClsre_mem`, `ZFClass.IsZFModel.stRk_toZFSet_mem`, `ZFClass.isDef_isRank`.
- `ZFClass.IsRecSeq`, `ZFClass.IsZFModel.transfiniteRecursion`.
- `ZFClass.IsZFModel.stRnkSlic_mem`, `ZFClass.IsZFModel.collection`.
- `ZFClass.IsZFModel.stChckNam_mem`, `ZFClass.isDef_isCheckName`.

**Literature-linked results**

- *theorem, close match* — Internal witness predicates certifying von Neumann rank functions, ordinal recursion approximations, and canonical check-name functions inside M. (3 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Existence and definability of transitive closure, von Neumann rank, general ordinal transfinite recursion, rank slices V_α ∩ M, Collection (via Scott's trick), and canonical check names inside M. (8 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Internal Suslin's Hypothesis from Martin's Axiom and `¬ CH` in Transitive ZFC Models

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.ModelSuslin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/ModelSuslin.lean) · 1 public theorems · 0 definitions · 678 lines

Internal proof (under standard Lean axioms) that any transitive $\mathrm{ZFC}$-model class `M` satisfying Martin's Axiom `M.SatisfiesModelMA` together with `(2^{ℵ₀})^M = κ > (ω₁)^M` satisfies Suslin's Hypothesis `M.SatisfiesModelSuslinHypothesis`.

**Main declarations**

- `ZFClass.IsZFCModel.satisfiesModelSuslinHypothesis_of_ma`.

**Literature-linked results**

- *theorem, exact match* — Martin's Axiom together with (2^{ℵ₀})^M > (ω₁)^M implies Suslin's Hypothesis inside any transitive ZFC-model class M. (1 declaration; Solovay & Tennenbaum 1971; Martin & Solovay 1970; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Fremlin 1984](https://doi.org/10.1017/cbo9780511896972), *Consequences of Martin's Axiom*; [Devlin & Johnsbråten 1974](https://doi.org/10.1007/bfb0065979), *The Souslin Problem*; [Solovay & Tennenbaum 1971](https://doi.org/10.2307/1970860), *Iterated Cohen Extensions and Souslin's Problem*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal cohen extensions*


### Internal Well-Ordering, Hartogs Ordinal, and Cardinal Successors in Transitive ZFC Models

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.ModelWellOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/ModelWellOrder.lean) · 16 public theorems · 0 definitions · 763 lines

Internal well-ordering and basic cardinal theory (under standard Lean axioms) inside arbitrary transitive $\mathrm{ZF}$- and $\mathrm{ZFC}$-model classes `M : ZFClass.{u}`:

1. **Internal Mostowski collapse**: `IsZFModel.exists_ord_relIso_internal` and `IsZFModel.stExst_ord_relIso` (yielding `ξ.toZFSet ∈ M` automatically).
2. **Hartogs ordinal, relational choice, and Zermelo well-ordering**: `IsZFModel.exists_hartogs`, `IsZFCModel.exists_choice_func`, `IsZFCModel.exists_wellOrder`.
3. **Internal cardinals, Cantor–Bernstein, and cardinal successors**: `IsZFModel.stNot_exists_isZFInjection_of_isInnerModelCrdnal`, `IsZFCModel.exists_isInnerModelCardinal_bij`, `IsZFCModel.cantorBernstein`, `IsZFModel.stInnrModelOrdSucc_spc`, `IsZFModel.modelOmegaOne_spec`, `IsZFCModel.hasModelCCC_iff_countable`.

**Main declarations**

- `ZFClass.IsZFModel.exists_ord_relIso_internal`, `ZFClass.IsZFModel.stExst_ord_relIso`.
- `ZFClass.IsZFModel.exists_hartogs`, `ZFClass.IsZFCModel.exists_choice_func`, `ZFClass.IsZFCModel.exists_wellOrder`.
- `ZFClass.IsZFCModel.cantorBernstein`, `ZFClass.IsZFModel.stInnrModelOrdSucc_spc`, `ZFClass.IsZFModel.modelOmegaOne_spec`, `ZFClass.IsZFCModel.hasModelCCC_iff_countable`.

**Literature-linked results**

- *theorem, exact match* — Mostowski collapse for well-ordered sets (and subsets of ordinals): every well-ordered set in M is order-isomorphic in M to a unique von Neumann ordinal in M. (3 declarations; Mostowski 1949; Kunen 1980; Jech 2003)
- *theorem, exact match* — Hartogs' theorem inside any transitive ZF-model class M: every set X ∈ M has an ordinal η ∈ M not injecting into X in M. (1 declaration; Hartogs 1915; Kunen 1980; Jech 2003)
- *theorem, exact match* — Zermelo's well-ordering theorem inside any transitive ZFC-model class M: every set X ∈ M bijects in M with a von Neumann ordinal in M. (1 declaration; Zermelo 1904; Zermelo 1908; Kunen 1980; Jech 2003)
- *theorem, close match* — Relational Axiom of Choice and internal Cantor–Bernstein equivalence proved inside a transitive ZFC-model class M. (2 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Internal cardinal initial-ordinal properties, cardinal successor and ω₁^M specifications, and equivalence between ccc and countability of all antichains in M. (9 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Mostowski 1949](https://doi.org/10.4064/fm-36-1-143-164), *An undecidable arithmetical statement*; [Hartogs 1915](https://doi.org/10.1007/bf01458215), *Über das Problem der Wohlordnung*; [Zermelo 1904](https://doi.org/10.1007/bf01445300), *Beweis, daß jede Menge wohlgeordnet werden kann*; [Zermelo 1908](https://doi.org/10.1007/bf01450054), *Neuer Beweis für die Möglichkeit einer Wohlordnung*


### Two-Step CCC Forcing Iterations and Order-Isomorphism Transport

`PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.TwoStepCCC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SolovayTennenbaum/TwoStepCCC.lean) · 18 public theorems · 3 definitions · 1,037 lines

Construction (under standard Lean axioms) of the two-step forcing iteration `P * Q̇` (for a ground forcing poset `(pSet, leP, oneP)` and a ground carrier `θ` equipped with a `P`-name `leName` forced by `oneP` to be a ccc forcing preorder with top `oneQ`), together with:

1. Definability and internal membership of `(twoStepPoset, twoStepLe, twoStepOne)` in any transitive $\mathrm{ZF}$-model `M`.
2. Syntactic forcing consequences of `posetFormula` (`oneQ ∈ θ`, reflexivity, transitivity, top element), establishing `ZFSet.IsZFForcingPoset` for `P * Q̇`.
3. Direct constructive, purely-syntactic proof inside `M` (requiring no generic filter) that `M.HasModelCCC (P * Q̇)` holds whenever `M.HasModelCCC P` and `oneP ⊩ cccFormula(θ̌, leName, oneQ̌, ω̌)` (`ZFClass.hasModelCCC_twoStep`).
4. Transport of `M.HasModelCCC` across internal order isomorphisms (`ZFClass.hasModelCCC_of_orderIso`).

**Main declarations**

- `ZFSet.StFrcsEq.pairName_congr`.
- `ZFSet.twoStepPoset`, `ZFSet.twoStepOne`, `ZFSet.twoStepLe`.
- `ZFClass.isZFForcingPoset_twoStep`.
- `ZFClass.IsZFCModel.isModelCountable_of_surj`, `ZFClass.IsZFCModel.isModelCountable_of_def_image`.
- `ZFClass.hasModelCCC_twoStep`, `ZFClass.hasModelCCC_of_orderIso`.

**Literature-linked results**

- *theorem, close match* — Two-step forcing iteration P * Q̇ with ground carrier θ and P-name leName for the second-stage preorder. (3 declarations; Solovay & Tennenbaum 1971; Kunen 1980; Jech 2003)
- *theorem, exact match* — The two-step iteration P * Q̇ is a forcing poset and preserves ccc (if P is ccc and 1_P ⊩ Q̇ is ccc, then P * Q̇ is ccc), plus ccc invariance under internal order isomorphisms. (3 declarations; Solovay & Tennenbaum 1971; Kunen 1980; Jech 2003; Baumgartner 1983)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*; [Solovay & Tennenbaum 1971](https://doi.org/10.2307/1970860), *Iterated Cohen Extensions and Souslin's Problem*


### Stationary-Preserving Implies Semiproper under `SPFA`

`PaperLib.SetTheory.IteratedProperForcing.StationarySemiproper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/StationarySemiproper.lean) · 2 public theorems · 6 definitions · 764 lines

This module completes the Foreman–Magidor–Shelah / Shelah theorem showing that under the Semiproper Forcing Axiom (`Forcing.SemiproperForcingAxiom`), every stationary-$\omega_1$-preserving forcing preorder (`Forcing.PreservesStationaryOmegaOne`) is semiproper (`Forcing.IsSemiproper`), yielding `SPFA → MM`.

**Main declarations**

- `Forcing.SemiproperForcingAxiom.isSemiproper_of_preservesStationaryOmegaOne`: under `SPFA`, every forcing preorder satisfying `Forcing.PreservesStationaryOmegaOne` satisfies `Forcing.IsSemiproper`.
- `Forcing.SemiproperForcingAxiom.martinsMaximum`: Foreman–Magidor–Shelah / Shelah theorem `SPFA → MM`.

**Literature-linked results**

- *theorem, exact match* — Foreman--Magidor--Shelah / Shelah equivalence SPFA -> MM: under SPFA, every forcing preorder preserving stationary subsets of omega_1 is semiproper, whence SPFA implies Martin's Maximum. (2 declarations; Foreman, Magidor & Shelah 1988; Shelah 1987; Shelah 1998)

**Sources**: [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Foreman, Magidor & Shelah 1988](https://doi.org/10.2307/1971415), *Martin's Maximum, Saturated Ideals, and Non-Regular Ultrafilters. Part I*; [Shelah 1987](https://doi.org/10.2307/2274385), *Semiproper forcing axiom implies Martin maximum but not PFA+*


### Solovay Splitting and the Strong Reflection Principle (`SRP`) from Martin's Maximum

`PaperLib.SetTheory.IteratedProperForcing.StrongReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/StrongReflection.lean) · 14 public theorems · 10 definitions · 1,004 lines

Flags: 1 formalization caveat

This module develops two ingredients (under standard Lean axioms) needed for Foreman–Magidor–Shelah's and Veličković's regular-cardinal $\aleph_0$-power theorem under `Forcing.MartinsMaximum`:

1. **Solovay splitting of $E_\omega^\theta$**: for every regular uncountable cardinal $\theta$, the stationary set `Forcing.cofinalOmegaSet θ` ($E_\omega^\theta$) of ordinals of countable cofinality in `θ.ord.ToType` splits into $\theta$-many pairwise disjoint stationary sets (`Forcing.exists_pairwise_disjoint_stationary_cofinalOmegaSet`), yielding in particular a partition of $\omega_1$ into $\omega$-many pairwise disjoint stationary sets (`Forcing.exists_partition_aleph_one_stationary_nat`).
2. **Strong Reflection Principle (`SRP`) from `MM`**: for every projective stationary family `S : Set (Set.CountableSubset X)` (`Forcing.IsProjectiveStationary`) relative to an injection `ι : (ℵ₁).ord.ToType → X`, the forcing poset `Forcing.SRPPoset S` of continuous monotone sequences in `S` preserves stationary subsets of $\omega_1$ (`Forcing.preservesStationaryOmegaOne_srpPoset`), so `Forcing.MartinsMaximum` yields a continuous monotone $\omega_1$-chain in `S` covering `Set.range ι` (`Forcing.strongReflectionPrinciple_of_martinsMaximum`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_gt_of_mk_lt_regular`, `exists_gt_of_countable_regular`, `mk_Iio_toType_lt`, `isLimitElement_of_isLUB_strictMono`, `cofinalOmegaSet`, `mem_cofinalOmegaSet_iff`, `isStationary_cofinalOmegaSet`, `exists_pairwise_disjoint_stationary_cofinalOmegaSet`, `exists_partition_aleph_one_stationary_nat`, `isLimitElement_iff_isSuccLimit`, `IsProjectiveStationary`, `isProjectiveStationary_iff`, `SRPPoset`, `SRPPoset.le_iff`, `preservesStationaryOmegaOne_srpPoset`, `strongReflectionPrinciple_of_martinsMaximum`, `isClub_preimage_eq_Iio_of_continuous_chain`

**Literature-linked results**

- *theorem, exact match* — Solovay's stationary splitting theorem for E_omega^theta on regular uncountable cardinals theta and countable stationary partition of omega_1. (9 declarations; Solovay 1971; Jech 2003)
- *theorem, exact match* — Stationary-omega_1 preservation of SRPPoset for projective stationary families and derivation of Todorcevic/Feng--Jech's Strong Reflection Principle SRP from Martin's Maximum. (6 declarations; Feng & Jech 1998; Veličković 1992; Foreman, Magidor & Shelah 1988)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*; [Feng & Jech 1998](https://doi.org/10.1112/s0024610798006462), *Projective Stationary Sets and a Strong Reflection Principle*; [Veličković 1992](https://doi.org/10.1016/0001-8708(92)90038-m), *Forcing axioms and stationary sets*; [Solovay 1971](https://doi.org/10.1090/pspum/013.1/0290961), *Real-valued measurable cardinals*; [Foreman, Magidor & Shelah 1988](https://doi.org/10.2307/1971415), *Martin's Maximum, Saturated Ideals, and Non-Regular Ultrafilters. Part I*


### Successor-Stage Master Conditions for Countable-Support Iterations

`PaperLib.SetTheory.IteratedProperForcing.SuccMaster` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SuccMaster.lean) · 14 public theorems · 5 definitions · 1,496 lines

This module proves the successor-stage master condition extension lemma for Shelah's countable-support properness preservation theorem:

1. **Projected dense names and generic witnesses**:
- `projDenseName`: projects a dense subset `D ⊆ P_{α+1}` to a `P_α`-name for a dense subset of `(Q_α, leDot_α)`.
- `IsZFCModel.forces_dense_and_inBase_of_checkName_sub` and `IsClassCSIter.projDenseName_forces_dense`.
- `IsZFCModel.exists_gen_witness_below`: extracts ground-model witnesses in `Xbase` from a forced `(Xname, Q)`-generic condition.
2. **Base names and master ordinal names**:
- `inBaseNames`: ground-model set of `P`-names in `nameSlice M P (Q.rank + 1)` forced to lie in `properBase Q`.
- `IsZFCModel.exists_master_ordName`: builds an ordinal name `σ ∈ ordNameSpace M P Q` forced to extend `aDot` and be `(Xbase × {∅}, Q)`-generic from a Kueker club surjection `hDot`.

**Public declarations** (extracted from source; the module docstring lists none)

`fInBase0`, `fIsDense0`, `fIsGenCond0`, `projDenseName`, `mem_projDenseName_iff`, `IsClassCSIter.projDenseName_mem`, `IsClassCSIter.projDenseName_mem_nameSlice`, `IsZFModel.ordNameSpace_subset_nameSlice`, `IsZFCModel.forces_inBase_of_forcesMem`, `IsZFCModel.forces_dense_and_inBase_of_checkName_sub`, `IsClassCSIter.projDenseName_forces_dense`, `IsZFCModel.exists_gen_witness_below`, `inBaseNames`, `mem_inBaseNames_iff`, `IsZFModel.inBaseNames_mem`, `IsZFModel.insert_mem_finSubsetsM`, `IsZFCModel.forces_fMasterWit_elim`, `IsZFCModel.forces_fInBase_of_fAppValEq`, `IsZFCModel.exists_master_ordName`

**Literature-linked results**

- *theorem, close match* — Forced density of projected dense subsets, ground-model witness extraction below forced master conditions, and construction of canonical master ordinal names from Kueker club surjections. (14 declarations; Shelah 1982; Shelah 1998; Kueker 1977; Baumgartner 1984)

**Sources**: [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baumgartner 1984](https://doi.org/10.1016/b978-0-444-86580-9.50024-0), *Applications of the Proper Forcing Axiom*; [Shelah 1982](https://doi.org/10.1007/978-3-662-21543-2), *Proper Forcing*; [Kueker 1977](https://doi.org/10.1016/0003-4843(77)90010-9), *Countable approximations and Löwenheim-Skolem theorems*


### Successor-Stage Master Condition Extension

`PaperLib.SetTheory.IteratedProperForcing.SuccStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SuccStep.lean) · 7 public theorems · 2 definitions · 451 lines

This module completes the successor step of Shelah's countable-support properness preservation theorem by combining `SuccMaster.exists_master_ordName` and `SuccMaster.exists_gen_witness_below` with two dense sets in `P_α`:

- `decideOrdDense`: decides whether a `P_α`-name `τ` equals `checkName ∅ a` for some `a ∈ Q_α`.
- `projWitDense`: witnesses membership of `checkName ∅ a` in `projDenseName F α D` via a condition `d ∈ D`.
- `IsClassCSIter.exists_succ_master_cond`: given a countable model `X ∈ M` closed under the successor-stage Skolem operations, `p ∈ P_{α+1}`, and an `(X, P_α)`-generic `q₀ ≤ p ↾ α`, builds an `(X, P_{α+1})`-generic master condition `q ≤ p` with `q ↾ α = q₀` and `pfaDm q \ α ⊆ X`.

**Public declarations** (extracted from source; the module docstring lists none)

`decideOrdDense`, `mem_decideOrdDense_iff`, `IsZFModel.decideOrdDense_mem`, `decideOrdDense_isDense`, `projWitDense`, `mem_projWitDense_iff`, `IsClassCSIter.projWitDense_mem`, `projWitDense_isDense`, `IsClassCSIter.exists_succ_master_cond`

**Literature-linked results**

- *theorem, exact match* — Successor-stage master condition extension lemma: lifting an (X, P_alpha)-generic condition q_0 &lt;= p|_alpha to an (X, P_{alpha+1})-generic master condition q &lt;= p with q|_alpha = q_0. (7 declarations; Shelah 1982; Shelah 1998; Baumgartner 1984)

**Sources**: [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baumgartner 1984](https://doi.org/10.1016/b978-0-444-86580-9.50024-0), *Applications of the Proper Forcing Axiom*; [Shelah 1982](https://doi.org/10.1007/978-3-662-21543-2), *Proper Forcing*


### Supercompact Cardinals, Fine Normal Ultrafilters, Laver Functions, and $\mathrm{NS}_{\omega_1}$

`PaperLib.SetTheory.IteratedProperForcing.Supercompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/Supercompact.lean) · 37 public theorems · 9 definitions · 579 lines

Foundations (under standard Lean axioms) for supercompact cardinals, fine normal ultrafilters on $\mathcal{P}_\kappa(\lambda)$, $\lambda$-supercompact elementary embeddings, Laver's universal guessing functions, and $\aleph_2$-saturation of the nonstationary ideal $\mathrm{NS}_{\omega_1}$ on canonical Layer 1–3 carriers (`Ultrafilter`, `Filter.IsKappaComplete`, `Cardinal.IsMeasurable`, `ZFClass.IsInnerModelZFC`, `ZFClass.HasCriticalPoint`, `IsStationary`):

1. **$\mathcal{P}_\kappa(\lambda)$ and fine normal ultrafilters**: `Cardinal.SmallSubsets κ lam`, diagonal intersection `Cardinal.smallSubsetsDiagInter`, `Ultrafilter.IsFineNormalOnSmallSubsets`, Fodor pressing-down equivalence `Ultrafilter.isFineNormalOnSmallSubsets_iff_regressive`, negative witness `Ultrafilter.not_isFineNormalOnSmallSubsets_pure`, and canonical projection to a $\kappa$-complete nonprincipal ultrafilter on $\kappa$ via least omitted ordinal (`Ultrafilter.IsFineNormalOnSmallSubsets.exists_isMeasurable_ultrafilter`).
2. **$\lambda$-supercompact and supercompact cardinals**: `Cardinal.IsLambdaSupercompact` and `Cardinal.IsSupercompact`, with implications (in Lean with standard axioms) implications to `Cardinal.IsMeasurable`, `Cardinal.IsRegular`, `Cardinal.IsStrongLimit`, and `Cardinal.IsInaccessible`, plus negative witnesses at `0`, `ℵ₀`, `Order.succ μ`, `ℵ₁`, and `lam < κ`.
3. **$\lambda$-supercompact elementary embeddings and Laver functions**: `ZFClass.IsLambdaSupercompactEmbedding` directly over `ZFClass.IsInnerModelZFC` and `ZFClass.HasCriticalPoint` (with negative witness `ZFClass.not_isLambdaSupercompactEmbedding_id`), `Cardinal.laverGraph`, and `Cardinal.IsLaverFunction` (with negative witnesses `Cardinal.not_isLaverFunction_const_empty` and `Cardinal.not_isLaverFunction_of_not_isSupercompact`).
4. **$\aleph_2$-saturation of $\mathrm{NS}_{\omega_1}$**: `Order.IsAlephTwoSaturatedNSOmegaOne` directly over Mathlib's `IsStationary` on `(Cardinal.aleph 1 : Cardinal.{u}).ord.ToType`, with characterization (in Lean with standard axioms) `Order.isAlephTwoSaturatedNSOmegaOne_iff_le_aleph_one` and sharpness refutation `Order.not_isAlephTwoSaturatedNSOmegaOne_of_exists_antichain`.

**Main declarations**

- `Cardinal.SmallSubsets`, `Cardinal.smallSubsetsDiagInter`, `Ultrafilter.IsFineNormalOnSmallSubsets`, `Ultrafilter.isFineNormalOnSmallSubsets_iff_regressive`, `Ultrafilter.not_isFineNormalOnSmallSubsets_pure`, `Ultrafilter.IsFineNormalOnSmallSubsets.exists_isMeasurable_ultrafilter`.
- `Cardinal.IsLambdaSupercompact`, `Cardinal.IsSupercompact`, `Cardinal.IsLambdaSupercompact.isMeasurable`, `Cardinal.IsSupercompact.isMeasurable`, `Cardinal.IsSupercompact.isRegular`, `Cardinal.IsSupercompact.isStrongLimit`, `Cardinal.IsSupercompact.isInaccessible`, `Cardinal.not_isSupercompact_zero`, `Cardinal.not_isSupercompact_aleph0`, `Cardinal.not_isSupercompact_succ`, `Cardinal.not_isSupercompact_aleph_one`, `Cardinal.not_isLambdaSupercompact_of_lt`.
- `ZFClass.IsLambdaSupercompactEmbedding`, `ZFClass.IsLambdaSupercompactEmbedding.isMeasurable`, `ZFClass.not_isLambdaSupercompactEmbedding_id`, `Cardinal.laverGraph`, `Cardinal.IsLaverFunction`, `Cardinal.IsLaverFunction.isSupercompact`, `Cardinal.not_isLaverFunction_const_empty`, `Cardinal.not_isLaverFunction_of_not_isSupercompact`.
- `Order.IsAlephTwoSaturatedNSOmegaOne`, `Order.isAlephTwoSaturatedNSOmegaOne_iff_le_aleph_one`, `Order.not_isAlephTwoSaturatedNSOmegaOne_of_exists_antichain`.

**Literature-linked results**

- *theorem, exact match* — Fodor's regressive characterization of normality on P_kappa(lambda), projection to a measurable ultrafilter on kappa, and implications from supercompactness to measurability and strong inaccessibility. (26 declarations; Solovay, Reinhardt & Kanamori 1978; Jech 1973; Kanamori 1997)
- *theorem, exact match* — Supercompactness of any cardinal carrying a Laver function and non-Laver sharpness witnesses. (7 declarations; Laver 1978; Kanamori 1997)
- *theorem, exact match* — Antichain cardinality characterizations and sharpness of aleph_2-saturation for P(omega_1)/NS_{omega_1}. (4 declarations; Foreman, Magidor & Shelah 1988; Baumgartner & Taylor 1982; Jech 2003)

**Sources**: [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Solovay, Reinhardt & Kanamori 1978](https://doi.org/10.1016/0003-4843(78)90031-1), *Strong axioms of infinity and elementary embeddings*; [Jech 1973](https://doi.org/10.1016/0003-4843(73)90014-4), *Some combinatorial problems concerning uncountable cardinals*; [Laver 1978](https://doi.org/10.1007/bf02761175), *Making the supercompactness of κ indestructible under κ-directed closed forcing*; [Foreman, Magidor & Shelah 1988](https://doi.org/10.2307/1971415), *Martin's Maximum, Saturated Ideals, and Non-Regular Ultrafilters. Part I*; [Baumgartner & Taylor 1982](https://doi.org/10.1090/s0002-9947-1982-0645330-7), *Saturation Properties of Ideals in Generic Extensions. I*


### Supercompact Ultrapowers, Closure, and Projection Preservation

`PaperLib.SetTheory.IteratedProperForcing.SupercompactUltrapower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/SupercompactUltrapower.lean) · 10 public theorems · 5 definitions · 882 lines

For any fine normal ultrafilter `U` on `Cardinal.SmallSubsets κ lam` ($\aleph_0 < \kappa \le \lambda$), the Mostowski-collapsed class ultrapower `(Ultrafilter.ultModel U, Ultrafilter.ultEmbed U)`:

1. Represents the diagonal set `j '' lam` and `κ` via `diagFun` and `diagSubFun`.
2. Satisfies `ZFClass.IsLambdaSupercompactEmbedding κ lam`, contains every set `z` with `z.transitiveClosure.card ≤ lam`, and preserves guessing pairs `⟨κ, x⟩ ∈ j(L)` under canonical restriction projections `W.map (projSmallSubsets hlamμ)` whenever `x.transitiveClosure.card ≤ lam`.

**Main declarations**

- `Ultrafilter.diagFun`, `Ultrafilter.diagSubFun`, `Ultrafilter.mem_ultCollapse_diagFun`, `Ultrafilter.ultCollapse_diagSubFun`, `Ultrafilter.IsFineNormalOnSmallSubsets.isLambdaSupercompactEmbedding`, `ZFClass.IsLambdaSupercompactEmbedding.of_le`, `Cardinal.projSmallSubsets`, `Ultrafilter.IsFineNormalOnSmallSubsets.map_proj`, `Ultrafilter.IsFineNormalOnSmallSubsets.mem_ultModel_of_card_tc_le`, `Ultrafilter.IsFineNormalOnSmallSubsets.mem_ultModel_of_mem_vonNeumann`, `Ultrafilter.IsFineNormalOnSmallSubsets.proj_pair_mem_ultEmbed`.

**Literature-linked results**

- *theorem, exact match* — Solovay--Reinhardt--Kanamori supercompact ultrapower theorem: fine normal ultrafilters on P_kappa(lambda) induce lambda-supercompact embeddings closed under |tc(z)| &lt;= lambda and preserve Laver guessing pairs under restriction projections. (10 declarations; Solovay, Reinhardt & Kanamori 1978; Laver 1978; Kanamori 1997)

**Sources**: [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Solovay, Reinhardt & Kanamori 1978](https://doi.org/10.1016/0003-4843(78)90031-1), *Strong axioms of infinity and elementary embeddings*; [Laver 1978](https://doi.org/10.1007/bf02761175), *Making the supercompactness of κ indestructible under κ-directed closed forcing*


### Fibered Forcing Families, Two-Step Iterations, and Generic Fibers

`PaperLib.SetTheory.IteratedProperForcing.TwoStep.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/TwoStep/Basic.lean) · 32 public theorems · 13 definitions · 390 lines

This module defines contravariant fibered forcing families `Forcing.FiberedForcing P Q`, their antichain-mixing, forced chain-condition, and chain-bound properties, the two-step iterated forcing poset `Forcing.TwoStep F` (`P * Q`) with its canonical base embedding `TwoStep.inl` and constant-fiber isomorphism `TwoStep.constOrderIso`, and the generic fiber preorder `Forcing.GenericFiber F G` (`Q / G`) over an order filter `G : Order.PFilter P`.

**Main declarations**

- `Forcing.FiberedForcing`, `Forcing.FiberedForcing.const`, `Forcing.FiberedForcing.HasAntichainMixing`, `Forcing.FiberedForcing.HasForcedChainCondition`, `Forcing.FiberedForcing.HasOmegaChainBounds`, `Forcing.FiberedForcing.HasChainBoundsBelow`
- `Forcing.TwoStep`, `Forcing.TwoStep.instPreorder`, `Forcing.TwoStep.instOrderTop`, `Forcing.TwoStep.inl`, `Forcing.TwoStep.inl_le_inl_iff`, `Forcing.TwoStep.compat_inl_iff`, `Forcing.TwoStep.compat_inl_of_le_fst`, `Forcing.TwoStep.constOrderIso`
- `Forcing.GenericFiber`, `Forcing.GenericFiber.mkQuot`, `Forcing.GenericFiber.instPreorder`, `Forcing.GenericFiber.instOrderTop`

**Literature-linked results**

- *theorem, close match* — Abstract contravariant-fiber formalization of two-step iterated forcing P * Q, antichain mixing, forced chain conditions, descending-chain bounds, and the generic fiber quotient Q / G. (13 declarations; Baumgartner 1983; Kunen 1980; Jech 2003; Cummings 2010)
- *theorem, close match* — Order and compatibility preservation plus explicit reduct witnesses for the base embedding P ↪ P * Q, and constant-fiber closure/chain-condition instances. (7 declarations; Baumgartner 1983; Kunen 1980; Jech 2003)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*; [Cummings 2010](https://doi.org/10.1007/978-1-4020-5764-9_13), *Iterated Forcing and Elementary Embeddings*


### Solovay–Tennenbaum Two-Step Chain Condition, Closure Permanence, and Maximal-Antichain Names

`PaperLib.SetTheory.IteratedProperForcing.TwoStep.ChainCondition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/TwoStep/ChainCondition.lean) · 20 public theorems · 8 definitions · 612 lines

This module establishes the Solovay–Tennenbaum chain condition and `ccc` preservation theorems for two-step iterated forcing `Forcing.TwoStep F` (`P * Q`), two-step `ω`-closure and `κ`-closure permanence, the maximal-antichain name construction `Forcing.MaxAntichainName P R` (providing a canonical non-product fibered forcing family with unconditional antichain mixing and forced chain condition), and concrete `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `Forcing.TwoStep.hasChainCondition`, `Forcing.TwoStep.hasCCC`, `Forcing.TwoStep.hasCCC_base_of_twoStep`, `Forcing.TwoStep.isOmegaClosed`, `Forcing.TwoStep.isClosedBelow`
- `Forcing.IsLocalName`, `Forcing.maxAntichainNameSetoid`, `Forcing.MaxAntichainName`, `Forcing.MaxAntichainName.RawLe`, `Forcing.MaxAntichainName.rawLe_congr`, `Forcing.MaxAntichainName.instPreorder`, `Forcing.MaxAntichainName.const`, `Forcing.MaxAntichainName.ofAntichain`, `Forcing.MaxAntichainName.const_le_const_iff`, `Forcing.MaxAntichainName.const_inj`, `Forcing.MaxAntichainName.instNontrivial`, `Forcing.MaxAntichainName.instOrderTop`, `Forcing.MaxAntichainName.const_top`, `Forcing.MaxAntichainName.fiberedForcing`, `Forcing.MaxAntichainName.res_const`, `Forcing.MaxAntichainName.exists_const_eq_res`, `Forcing.MaxAntichainName.hasAntichainMixing`, `Forcing.MaxAntichainName.hasForcedChainCondition`, `Forcing.MaxAntichainName.hasForcedChainCondition_aleph_one`, `Forcing.MaxAntichainName.instHasCCCTwoStep`
- `Forcing.nontrivial_and_hasCCC_twoStep_maxAntichainName`, `Forcing.nontrivial_and_isOmegaClosed_twoStep_nat_withTop`, `Forcing.nontrivial_and_not_hasCCC_twoStep_of_base`, `Forcing.nontrivial_and_not_hasCCC_twoStep_of_fiber`, `Forcing.nontrivial_and_not_isOmegaClosed_twoStep_of_base`, `Forcing.nontrivial_and_not_isOmegaClosed_twoStep_of_fiber`

**Literature-linked results**

- *theorem, close match* — Two-step preservation of the κ-chain condition for any regular cardinal κ (generalizing Solovay–Tennenbaum's ccc theorem), formalized on FiberedForcing. (1 declaration; Kunen 1980; Jech 2003; Baumgartner 1983; Cummings 2010)
- *theorem, close match* — Solovay–Tennenbaum two-step countable chain condition preservation theorem and ccc descent to the base poset P. (2 declarations; Solovay & Tennenbaum 1971; Kunen 1980; Jech 2003; Baumgartner 1983)
- *theorem, close match* — Two-step permanence of ω-closure and κ-closure under fiber descending-chain bounds. (2 declarations; Kunen 1980; Jech 2003; Baumgartner 1983; Cummings 2010)
- *theorem, close match* — Maximal-antichain forcing names modeled as locally constant dense partial valuations modulo dense agreement. (7 declarations; Kunen 1980; Jech 2003)
- *theorem, close match* — Antichain mixing (mixing lemma) and forced κ-cc / ccc for maximal-antichain forcing names. (4 declarations; Kunen 1980; Jech 2003)
- *theorem, related* — Nontrivial positive and negative witnesses showing that failure of ccc or ω-closure in either stage destroys the property in P * Q. (6 declarations; Kunen 1980; Jech 2003)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*; [Cummings 2010](https://doi.org/10.1007/978-1-4020-5764-9_13), *Iterated Forcing and Elementary Embeddings*; [Solovay & Tennenbaum 1971](https://doi.org/10.2307/1970860), *Iterated Cohen Extensions and Souslin's Problem*


### Two-Step Generic Filter Decomposition and Density Projection

`PaperLib.SetTheory.IteratedProperForcing.TwoStep.GenericFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/TwoStep/GenericFilter.lean) · 21 public theorems · 6 definitions · 288 lines

This module develops the generic filter decomposition and density-projection theory for two-step iterated forcing `Forcing.TwoStep F` (`P * Q`) over a contravariant fibered forcing family `F : Forcing.FiberedForcing P Q`: the base filter projection `TwoStep.baseFilter`, fiber slice filter `TwoStep.fiberFilter`, composite filter `TwoStep.compFilter`, canonical filter bijection `TwoStep.pfilterEquiv`, base decision sets `TwoStep.decisionSet`, and generic fiber slices `TwoStep.sliceSet`.

**Main declarations**

- `Forcing.TwoStep.baseFilter`, `Forcing.TwoStep.mem_baseFilter_def`, `Forcing.TwoStep.mem_baseFilter_iff`, `Forcing.TwoStep.mem_baseFilter_iff_inl_mem`, `Forcing.TwoStep.mem_of_le_res`
- `Forcing.TwoStep.fiberFilter`, `Forcing.TwoStep.mem_fiberFilter_mkQuot_iff`, `Forcing.TwoStep.compFilter`, `Forcing.TwoStep.mem_compFilter_def`, `Forcing.TwoStep.mem_compFilter_iff`, `Forcing.TwoStep.baseFilter_compFilter`, `Forcing.TwoStep.compFilter_baseFilter_fiberFilter`, `Forcing.TwoStep.sigma_baseFilter_fiberFilter_compFilter`, `Forcing.TwoStep.pfilterEquiv`, `Forcing.TwoStep.pfilterEquiv_apply`, `Forcing.TwoStep.pfilterEquiv_symm_apply`
- `Forcing.TwoStep.decisionSet`, `Forcing.TwoStep.decisionSet_def`, `Forcing.TwoStep.mem_decisionSet_iff`, `Forcing.TwoStep.isLowerSet_decisionSet`, `Forcing.TwoStep.isDense_decisionSet`, `Forcing.TwoStep.sliceSet`, `Forcing.TwoStep.sliceSet_def`, `Forcing.TwoStep.mem_sliceSet_iff`, `Forcing.TwoStep.isDense_sliceSet`, `Forcing.TwoStep.nonempty_inter_compFilter_of_sliceSet`, `Forcing.TwoStep.isLowerSet_sliceSet_and_nonempty_inter`

**Literature-linked results**

- *theorem, close match* — Base filter projection π_P(H), fiber slice filter H_G on Q / G, composite filter G * K, filter bijection, base decision set E_{D,q}, and generic fiber slice D / G. (6 declarations; Kunen 1980; Jech 2003; Baumgartner 1983; Cummings 2010)
- *theorem, close match* — Bijective factorization of filters on P * Q into (G, K) and density projection/lifting lemmas characterizing generic filters on two-step iterations. (10 declarations; Kunen 1980; Jech 2003; Baumgartner 1983; Cummings 2010)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*; [Cummings 2010](https://doi.org/10.1007/978-1-4020-5764-9_13), *Iterated Forcing and Elementary Embeddings*


### Weak Reflection Principle (`WRP`) from the Semiproper Forcing Axiom (`SPFA`)

`PaperLib.SetTheory.IteratedProperForcing.WeakReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/IteratedProperForcing/WeakReflection.lean) · 1 public theorems · 23 definitions · 1,372 lines

This module proves Foreman–Magidor–Shelah's weak reflection theorem from `SPFA`: under `Forcing.SemiproperForcingAxiom`, every stationary family `S` in $[X]^{\le\omega}$ (with an embedding of $\omega_1$ into $X$) reflects to a subset $W \subseteq X$ of cardinality $\le \aleph_1$ containing the image of $\omega_1$.

**Main declarations**

- `Forcing.SemiproperForcingAxiom.weakReflection`: under `SPFA`, every stationary subset of `Set.CountableSubset X` reflects to a subset `W : Set X` of cardinality at most `ℵ₁` containing a prescribed embedded copy of `ω₁`.

**Literature-linked results**

- *theorem, exact match* — Foreman--Magidor--Shelah Weak Reflection Theorem: under SPFA, every stationary subset of [X]^{&lt;=omega} reflects to a subset W subseteq X of cardinality &lt;= aleph_1 containing an embedded omega_1. (1 declaration; Foreman, Magidor & Shelah 1988; Jech 2003)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Foreman, Magidor & Shelah 1988](https://doi.org/10.2307/1971415), *Martin's Maximum, Saturated Ideals, and Non-Regular Ultrafilters. Part I*


