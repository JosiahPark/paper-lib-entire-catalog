# NIP

Area `PaperLib.ModelTheory.NIP` of DeepMind's PaperLib: 16 modules, 418 public theorems, 169 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DistalCellDecomp` | 3 | Weak Distal Cell Decompositions from Strong Honest Definitions |
| `DistalCutting` | 5 | Generalized Distal Cuttings, Multipartite Distal Regularity, and Strong Erdős–Hajnal |
| `DistalNip` | 3 | Distal Complete Theories Are NIP |
| `DistalPairTower` | 13 | Strong Honest Definitions in Saturated Pair Extensions of Distal Theories |
| `KeislerMeasure/Basic` | 84 | Keisler Measures: Charge Calculus, Restrictions, Projections, Supports, and Separated Amalgams |
| `KeislerMeasure/DefinableAlgebra` | 51 | Definable-Set Homomorphisms, Cylinders, Existential Projections, and Stone Clopens |
| `KeislerMeasure/DistalSmooth` | 11 | Smoothness of Generically Stable Keisler Measures in Distal Theories |
| `KeislerMeasure/Properties` | 51 | Model-Theoretic Properties of Keisler Measures and Morley Products |
| `KeislerMeasure/Topology` | 43 | Topology, Locally Convex Geometry, and Riesz–Markov–Kakutani Duality for Keisler Measures |
| `KeislerMeasureVapnikDistal/ChernikovSimonDistal` | 1 | Chernikov–Simon Strong Honest Definition Formula for Distal Theories |
| `KeislerMeasureVapnikDistal/DistalCellDecomposition` | 31 | Strong Honest Definitions, Distal Cell Decompositions, and DLO/ACF Separation |
| `KeislerMeasureVapnikDistal/DistalIndiscernibleNip` | 2 | Distal Indiscernible Compactness Criterion and Distality Implies NIP |
| `KeislerMeasureVapnikDistal/KeislerMeasureApproximation` | 15 | NIP VC-Dimension, Sauer–Shelah Bounds, and Keisler Measure Approximation |
| `SauerShelahAlternationDp/AlternationDpRank` | 19 | `ict`-Patterns, Mutual Indiscernibility, `dp`-Rank, and `dp`-Minimality of DLO |
| `SauerShelahAlternationDp/SauerShelahDensity` | 15 | Sauer–Shelah–Perles Shattering Density, Dual VC Bounds, and Alternation Rank |
| `VCDimensionAlternation/SauerShelah` | 71 | NIP Formulas, VC-Dimension, Sauer–Shelah–Perles, and Indiscernible Alternation |

### Weak Distal Cell Decompositions from Strong Honest Definitions

`PaperLib.ModelTheory.NIP.DistalCellDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/DistalCellDecomp.lean) · 3 public theorems · 8 definitions · 780 lines

This module proves Simon's theorem that every partitioned first-order formula over a model of a distal complete theory admits a weak distal cell decomposition (`PaperLib.FirstOrder.Language.Theory.IsDistal.admitsWeakDistalDecompIn` and its arbitrary-finite-variable form `PaperLib.FirstOrder.Language.Theory.IsDistal.admitsWeakDistalDecompIn_of_finite`), together with the resulting characterization of distality of complete theories (`PaperLib.FirstOrder.Language.Theory.isDistal_completeTheory_iff_forall_admitsWeakDistalDecompIn`), under standard Lean axioms.

**Main results**

- `PaperLib.FirstOrder.Language.Theory.IsDistal.admitsWeakDistalDecompIn`: every partitioned formula `φ : L.Formula (Fin p ⊕ Fin q)` over a nonempty model `M` of a distal complete theory admits a weak distal cell decomposition in `M`.
- `PaperLib.FirstOrder.Language.Theory.IsDistal.admitsWeakDistalDecompIn_of_finite`: arbitrary finite-tuple form for `φ : L.Formula (α ⊕ β)` with `[Finite α] [Finite β]`.
- `PaperLib.FirstOrder.Language.Theory.isDistal_completeTheory_iff_forall_admitsWeakDistalDecompIn`: a complete theory `L.completeTheory M` is distal if and only if every partitioned `L`-formula in finite variable tuples admits a weak distal cell decomposition in `M`.

**Sources**: [Simon 2013](https://doi.org/10.1016/j.apal.2012.10.015), *Distal and non-distal NIP theories*; [Chernikov & Starchenko 2018](https://doi.org/10.4171/jems/816), *Regularity lemma for distal structures*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Matoušek 2004](https://doi.org/10.1007/s00454-003-2859-z), *Bounded VC-Dimension Implies a Fractional Helly Theorem*


### Generalized Distal Cuttings, Multipartite Distal Regularity, and Strong Erdős–Hajnal

`PaperLib.ModelTheory.NIP.DistalCutting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/DistalCutting.lean) · 5 public theorems · 3 definitions · 1,152 lines

This module develops the generalized `1 / m`-cutting sample lemma for weak distal cell decompositions, the multipartite distal regularity lemma via iterated cuttings and common refinements, and the resulting multipartite strong Erdős–Hajnal theorem for arbitrary finitary parameter-definable relations in structures whose partitioned formulas admit weak distal cell decompositions, all under standard Lean axioms.

**Main definitions**

- `PaperLib.FirstOrder.Language.distalCuttingSampleSize`, `PaperLib.FirstOrder.Language.distalCuttingSampleSize_def`, `PaperLib.FirstOrder.Language.distalCuttingSampleSize_pos`: explicit sample-size bound for `1 / m`-cuttings.

**Main results**

- `PaperLib.FirstOrder.Language.Formula.IsWeakDistalDecompIn.exists_eps_good_sample`: existence of a bounded sample `B₀ ⊆ B` whose uncrossed cells cover `M^α` and are each crossed by at most a `1 / m` fraction of `B`.
- `Formula.exists_multipartite_regular_partition_of_forall_admitsWeakDistalDecompIn`: multipartite distal regularity lemma producing uniform-size coordinate partitions with at most a `1 / m` fraction of tuples lying in non-homogeneous product boxes.
- `PaperLib.FirstOrder.Language.hasStrongErdosHajnal_of_forall_admitsWeakDistalDecompIn`: every finitary `n`-partite parameter-definable relation in a structure admitting weak distal cell decompositions satisfies `Set.HasStrongErdosHajnal`.

**Sources**: [Chernikov & Starchenko 2018](https://doi.org/10.4171/jems/816), *Regularity lemma for distal structures*; [Matoušek 2004](https://doi.org/10.1007/s00454-003-2859-z), *Bounded VC-Dimension Implies a Fractional Helly Theorem*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*


### Distal Complete Theories Are NIP

`PaperLib.ModelTheory.NIP.DistalNip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/DistalNip.lean) · 3 public theorems · 15 definitions · 754 lines

This module proves Simon's theorem that every distal complete first-order theory is NIP (`PaperLib.FirstOrder.Language.Theory.IsDistal.isNIPIn`, `PaperLib.FirstOrder.Language.Theory.IsDistal.isNIP`, and the arbitrary-finite-variable corollary `PaperLib.FirstOrder.Language.Theory.IsDistal.isNIPIn_of_finite`) under standard Lean axioms.

**Main results**

- `PaperLib.FirstOrder.Language.Theory.IsDistal.isNIPIn`: if `L.completeTheory M` is distal for a nonempty `L`-structure `M`, then every partitioned formula `φ : L.Formula (Fin p ⊕ Fin q)` is NIP in `M`.
- `PaperLib.FirstOrder.Language.Theory.IsDistal.isNIP`: if `L.completeTheory M` is distal for a nonempty `L`-structure `M`, then `L.completeTheory M` is NIP.
- `PaperLib.FirstOrder.Language.Theory.IsDistal.isNIPIn_of_finite`: arbitrary finite-variable-tuple form of `Theory.IsDistal.isNIPIn`.

**Sources**: [Simon 2013](https://doi.org/10.1016/j.apal.2012.10.015), *Distal and non-distal NIP theories*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*


### Strong Honest Definitions in Saturated Pair Extensions of Distal Theories

`PaperLib.ModelTheory.NIP.DistalPairTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/DistalPairTower.lean) · 13 public theorems · 8 definitions · 1,376 lines

This module constructs the expanded first-order pair language `pairExtLang` naming a tuple of parameters `a₀ : Fin p → M` and a distinguished `q`-ary predicate `B ⊆ (Fin q → M)`, together with its canonical inclusion `pairExtHom`, expansion constructor `pairExtStructure`, and elementary reduct transport. Using a three-model elementary tower `(M₀, B₀) ≺ (N, B*) ≺ (N', B**)` built by two applications of the omega-chain type-realizing elementary extension and a global `B₀`-finitely-satisfiable coheir Morley sequence `I₁ + d* + I₂` contradicting `FirstOrder.Language.IsDistalIn`, it establishes Simon's strong honest definition theorem in an elementary extension of any pair `(M₀, B₀)` modeling a distal theory under standard Lean axioms.

**Main definitions**

- `PaperLib.FirstOrder.Language.pairExtLang`, `PaperLib.FirstOrder.Language.pairExtHom`, `PaperLib.FirstOrder.Language.pairExtHom_injective`, `PaperLib.FirstOrder.Language.pairExtConst`, `PaperLib.FirstOrder.Language.pairExtRel`: universe-preserving expansion of `L` by `p` constants and one `q`-ary relation symbol.
- `PaperLib.FirstOrder.Language.pairExtPred`, `PaperLib.FirstOrder.Language.pairExtPred_def`, `PaperLib.FirstOrder.Language.mem_pairExtPred_iff`, `PaperLib.FirstOrder.Language.pairExtParam`, `PaperLib.FirstOrder.Language.pairExtParam_def`, `PaperLib.FirstOrder.Language.pairExtParam_apply`: interpretation of the distinguished `q`-ary predicate and `p`-tuple of constants.
- `PaperLib.FirstOrder.Language.pairExtStructure`, `PaperLib.FirstOrder.Language.pairExtHom_isExpansionOn_pairExtStructure`, `PaperLib.FirstOrder.Language.pairExtHom_reduct_pairExtStructure`, `PaperLib.FirstOrder.Language.pairExtPred_pairExtStructure`, `PaperLib.FirstOrder.Language.pairExtParam_pairExtStructure`: canonical pair expansion of an `L`-structure.
- `PaperLib.FirstOrder.Language.pairExtReductEmbedding`, `PaperLib.FirstOrder.Language.pairExtReductEmbedding_apply`, `PaperLib.FirstOrder.Language.pairExtPred_comp_iff`, `PaperLib.FirstOrder.Language.map_pairExtParam`: elementary reduct and predicate/parameter preservation.

**Main results**

- `PaperLib.FirstOrder.Language.exists_strongHonestDef_in_saturated_extension`: Simon's strong honest definition theorem in a saturated elementary extension of a pair `(M₀, B₀)` in a distal theory.

**Sources**: [Simon 2013](https://doi.org/10.1016/j.apal.2012.10.015), *Distal and non-distal NIP theories*; [Chernikov & Starchenko 2018](https://doi.org/10.4171/jems/816), *Regularity lemma for distal structures*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Keisler Measures: Charge Calculus, Restrictions, Projections, Supports, and Separated Amalgams

`PaperLib.ModelTheory.NIP.KeislerMeasure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/KeislerMeasure/Basic.lean) · 84 public theorems · 16 definitions · 1,045 lines

This module develops the foundational algebraic and model-theoretic API for Keisler measures `FirstOrder.Language.KeislerMeasure L A α` on the Boolean algebra `L.DefinableSet A α`:

1. **Equivalence with Probability Charges** (`PaperLib.FirstOrder.Language.KeislerMeasure.toCharge`, `PaperLib.FirstOrder.Language.KeislerMeasure.ofCharge`): bridges `L.KeislerMeasure A α` with `BooleanAlgebra.Charge (L.DefinableSet A α)` satisfying `IsProb`, transferring inclusion–exclusion, subadditivity, set-difference, finite disjoint additivity, basis uniqueness (`PaperLib.FirstOrder.Language.KeislerMeasure.eq_of_eq_on_basis`), and the Bhaskara Rao–Bhaskara Rao extension theorems.
2. **Pullbacks, Restrictions, and Coordinate Projections** (`PaperLib.FirstOrder.Language.KeislerMeasure.comap`, `PaperLib.FirstOrder.Language.KeislerMeasure.restrict`, `PaperLib.FirstOrder.Language.KeislerMeasure.relabel`, `PaperLib.FirstOrder.Language.KeislerMeasure.projLeft`, `PaperLib.FirstOrder.Language.KeislerMeasure.projRight`, `PaperLib.FirstOrder.Language.KeislerMeasure.swap`): functorial restriction `μ|_B` (`B ⊆ A`) and coordinate marginals `π_x`, `π_y` on `L.KeislerMeasure A (α ⊕ β)`, commuting with restriction, together with `ω (DefinableSet.cylLeft β D ⊓ S) = ω S` when `projLeft ω D = 1` and `ω S ≤ projLeft ω (DefinableSet.existsRight S)`.
3. **Convex Combinations, Localizations, Pushforwards, and Automorphism Actions** (`PaperLib.FirstOrder.Language.KeislerMeasure.convexComb`, `PaperLib.FirstOrder.Language.KeislerMeasure.localize`, `PaperLib.FirstOrder.Language.KeislerMeasure.pushforward`, `PaperLib.FirstOrder.Language.KeislerMeasure.diag`, `PaperLib.FirstOrder.Language.KeislerMeasure.autPushforward`): convex combinations `r μ + s ν`, conditioning `μ_{[C]}` on a definable set `C` of positive measure, pushforward `f(μ)` along any definable map, diagonal measure `Δ_{xy}(μ)`, and automorphism pushforward `σ_*(ω)`.
4. **Dirac Type Measures and Supports** (`PaperLib.FirstOrder.Language.KeislerMeasure.diracType`, `PaperLib.FirstOrder.Language.KeislerMeasure.support`): the Stone-space Dirac measure `δ_p` of a complete type `p` and the support `supp(μ) := {p | ∀ D, DefinableSet.memCompleteType D p → 0 < μ D}`, proved nonempty and compact closed, with disjoint-support clopen separation: `PaperLib.FirstOrder.Language.KeislerMeasure.exists_separating_definableSet_of_disjoint_support`.
5. **Separated Amalgams** (`PaperLib.FirstOrder.Language.KeislerMeasure.IsSeparatedAmalgam`): product factorization `λ (DefinableSet.cylLeft β D ⊓ DefinableSet.cylRight α E) = π_x(λ)(D) * π_y(λ)(E)`, equivalent characterization via marginal measures, existence of separated amalgams (`PaperLib.FirstOrder.Language.KeislerMeasure.exists_separatedAmalgam`), and automatic separatedness when one marginal is a Dirac type measure `δ_p`.

**Main definitions**

- `PaperLib.FirstOrder.Language.KeislerMeasure.toCharge`, `PaperLib.FirstOrder.Language.KeislerMeasure.ofCharge`, `PaperLib.FirstOrder.Language.KeislerMeasure.comap`, `PaperLib.FirstOrder.Language.KeislerMeasure.restrict`, `PaperLib.FirstOrder.Language.KeislerMeasure.relabel`, `PaperLib.FirstOrder.Language.KeislerMeasure.projLeft`, `PaperLib.FirstOrder.Language.KeislerMeasure.projRight`, `PaperLib.FirstOrder.Language.KeislerMeasure.swap`
- `PaperLib.FirstOrder.Language.KeislerMeasure.convexComb`, `PaperLib.FirstOrder.Language.KeislerMeasure.localize`, `PaperLib.FirstOrder.Language.KeislerMeasure.pushforward`, `PaperLib.FirstOrder.Language.KeislerMeasure.diag`, `PaperLib.FirstOrder.Language.KeislerMeasure.autPushforward`
- `PaperLib.FirstOrder.Language.KeislerMeasure.diracType`, `PaperLib.FirstOrder.Language.KeislerMeasure.support`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsSeparatedAmalgam`

**Main results**

- `PaperLib.FirstOrder.Language.KeislerMeasure.eq_of_eq_on_basis`, `PaperLib.FirstOrder.Language.KeislerMeasure.support_nonempty`, `PaperLib.FirstOrder.Language.KeislerMeasure.isClosed_support`, `PaperLib.FirstOrder.Language.KeislerMeasure.isCompact_support`, `PaperLib.FirstOrder.Language.KeislerMeasure.exists_separating_definableSet_of_disjoint_support`
- `PaperLib.FirstOrder.Language.KeislerMeasure.isSeparatedAmalgam_iff_exists_mul`, `PaperLib.FirstOrder.Language.KeislerMeasure.exists_separatedAmalgam`, `PaperLib.FirstOrder.Language.KeislerMeasure.isSeparatedAmalgam_of_projLeft_eq_diracType`, `PaperLib.FirstOrder.Language.KeislerMeasure.isSeparatedAmalgam_of_projRight_eq_diracType`

**Literature-linked results**

- *theorem, exact match* — Charge equivalence, parameter restriction, coordinate projections, Stone-space support, Dirac type measure, and separated amalgams. (8 declarations; Keisler 1987; Simon 2015; Bhaskara Rao & Bhaskara Rao 1983)
- *theorem, exact match* — Basis uniqueness, compact nonempty support in Stone type space, and existence of separated amalgams. (4 declarations; Keisler 1987; Simon 2015; Hrushovski, Peterzil & Pillay 2007)

**Sources**: [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Bhaskara Rao & Bhaskara Rao 1983](https://doi.org/10.1016/s0079-8169(09)x6004-6), *Theory of Charges - A Study of Finitely Additive Measures*; [Keisler 1987](https://doi.org/10.1016/0168-0072(87)90069-8), *Measures and forking*; [Hrushovski, Peterzil & Pillay 2007](https://doi.org/10.1090/s0894-0347-07-00558-9), *Groups, measures, and the NIP*


### Definable-Set Homomorphisms, Cylinders, Existential Projections, and Stone Clopens

`PaperLib.ModelTheory.NIP.KeislerMeasure.DefinableAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/KeislerMeasure/DefinableAlgebra.lean) · 51 public theorems · 19 definitions · 662 lines

This module develops the Boolean-algebraic infrastructure on `FirstOrder.Language.DefinableSet` used throughout the theory of Keisler measures:

1. **Parameter monotonicity, reindexing, and cylinders** (`mono`, `monoHom`, `relabel`, `relabelHom`, `cylLeft`, `cylLeftHom`, `cylRight`, `cylRightHom`): bounded lattice homomorphisms embedding `L.DefinableSet A α` under parameter expansion `A ⊆ B`, variable reindexing `α → β`, and coordinate cylinders `φ(x) ∧ y = y`, `x = x ∧ ψ(y)`, together with Boolean independence `cylLeft β D ⊓ cylRight α E = ⊥ ↔ D = ⊥ ∨ E = ⊥`.
2. **Existential projections and definable-map preimages** (`existsRight`, `existsLeft`, `preimage`, `preimageHom`): existential quantifier projections `∃ y, θ(x, y)` and `∃ x, θ(x, y)` and pullback homomorphisms along definable maps `f : (α → M) → (β → M)`.
3. **Automorphism action on global definable sets** (`mapEquiv`, `mapEquivHom`): pushforward along `σ : M ≃[L] M`, fixing `A`-definable sets when `σ.FixesPointwise A`.
4. **Stone clopen correspondence with complete types** (`ofFormula`, `memCompleteType`, `typeSet`): Boolean isomorphism between `L.DefinableSet A α` and the clopen subsets of `(L[[A]].completeTheory M).CompleteType α`.

**Main definitions**

- `PaperLib.FirstOrder.Language.DefinableSet.mono`, `PaperLib.FirstOrder.Language.DefinableSet.monoHom`, `PaperLib.FirstOrder.Language.DefinableSet.relabel`, `PaperLib.FirstOrder.Language.DefinableSet.relabelHom`, `PaperLib.FirstOrder.Language.DefinableSet.cylLeft`, `PaperLib.FirstOrder.Language.DefinableSet.cylLeftHom`, `PaperLib.FirstOrder.Language.DefinableSet.cylRight`, `PaperLib.FirstOrder.Language.DefinableSet.cylRightHom`
- `PaperLib.FirstOrder.Language.DefinableSet.existsRight`, `PaperLib.FirstOrder.Language.DefinableSet.existsLeft`, `PaperLib.FirstOrder.Language.DefinableSet.preimage`, `PaperLib.FirstOrder.Language.DefinableSet.preimageHom`, `PaperLib.FirstOrder.Language.DefinableSet.mapEquiv`, `PaperLib.FirstOrder.Language.DefinableSet.mapEquivHom`
- `PaperLib.FirstOrder.Language.DefinableSet.ofFormula`, `PaperLib.FirstOrder.Language.DefinableSet.ofFiber`, `PaperLib.FirstOrder.Language.DefinableSet.ofFiberOver`, `PaperLib.FirstOrder.Language.DefinableSet.memCompleteType`, `PaperLib.FirstOrder.Language.DefinableSet.typeSet`

**Main results**

- `PaperLib.FirstOrder.Language.DefinableSet.ext`, `PaperLib.FirstOrder.Language.DefinableSet.cylLeft_inf_cylRight_eq_bot_iff`, `PaperLib.FirstOrder.Language.DefinableSet.cylLeftHom_injective`, `PaperLib.FirstOrder.Language.DefinableSet.cylRightHom_injective`
- `PaperLib.FirstOrder.Language.DefinableSet.isClopen_typeSet`, `PaperLib.FirstOrder.Language.DefinableSet.typeSet_injective`, `PaperLib.FirstOrder.Language.DefinableSet.isClopen_iff_exists_typeSet`

**Literature-linked results**

- *theorem, exact match* — Parameter/cylinder Boolean homomorphisms, quantifier projections, and Stone clopen sets [D] on S_alpha(A). (7 declarations; Simon 2015; Hodges 1993)
- *theorem, exact match* — Coordinate-cylinder disjointness criterion and Stone-duality correspondence between definable sets and clopen subsets of complete types. (3 declarations; Simon 2015; Hodges 1993)

**Sources**: [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Smoothness of Generically Stable Keisler Measures in Distal Theories

`PaperLib.ModelTheory.NIP.KeislerMeasure.DistalSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/KeislerMeasure/DistalSmooth.lean) · 11 public theorems · 9 definitions · 1,151 lines

This module proves Simon's theorem on smoothness of generically stable Keisler measures in distal theories (Simon 2013, Theorem 1.1; Simon 2015, Lemma 7.17 and Proposition 9.26) completely under standard Lean axioms via Strong Honest Definitions (`PaperLib.ModelTheory.Classification.DistalHonestDef`), derives its reduct consequences (used directly for distal-reduct smoothness), and proves both base-case witnesses and a hypothesis-sharpness counterexample showing that distality (`L.IsDistalIn M`) cannot be dropped.

**Main definitions**

- `PaperLib.FirstOrder.Language.ElementarySubstructure.reduct`: reduct of an elementary substructure along an expansion `ι : L' →ᴸ L`.
- `PaperLib.FirstOrder.Language.emptyElementarySubstructureOfInfinite`: elementary substructure of `(M, Language.empty)` induced by any infinite subset.
- `PaperLib.FirstOrder.Language.cofiniteKeislerMeasure`: global cofinite `0-1` Keisler measure on an infinite pure set `(M, Language.empty)`.

**Main results**

- `PaperLib.FirstOrder.Language.IsTypeSaturated.reduct`, `PaperLib.FirstOrder.Language.ElementarySubstructure.coe_reduct`: reduct stability of `κ`-saturation and carrier equality for elementary substructure reducts.
- `PaperLib.FirstOrder.Language.KeislerMeasure.isGenericallyStableOver_dirac_of_mem`, `PaperLib.FirstOrder.Language.KeislerMeasure.distalSmooth_baseCase_rat`: base cases where realized Dirac measures are simultaneously generically stable and smooth (including on `(ℚ, ≤)`).
- `PaperLib.FirstOrder.Language.isTypeSaturated_empty_of_le_mk`, `PaperLib.FirstOrder.Language.KeislerMeasure.distalSmooth_sharpness_not_isDistalIn`: sharpness counterexample on `(ℝ, Language.empty)` with `κ = ℵ₁` and countable elementary submodel `ℕ ≺ ℝ`, where the global cofinite `0-1` measure is generically stable over `ℕ` yet fails to be smooth over `ℕ` because `Language.empty` on `ℝ` is not distal.
- Simon's distal smoothness theorem (Simon 2013, Thm 1.1; Simon 2015, Lem 7.17 / Prop 9.26): `PaperLib.FirstOrder.Language.KeislerMeasure.isSmoothOver_of_isDistalIn_of_isGenericallyStableOver`
- Reduct smoothness and agreement corollaries for distal reducts in `PaperLib.FirstOrder.Language.KeislerMeasure`: `KeislerMeasure.isSmoothOver_reduct_of_isDistalIn_of_isGenericallyStableOver`, `KeislerMeasure.apply_ofExpansion_eq_of_isDistalIn_of_isGenericallyStableOver`.

**Literature-linked results**

- *theorem, exact match* — Non-smooth cofinite invariant measure on an infinite pure set witnessing sharpness of distality. (1 declaration; Simon 2013; Simon 2015)
- *theorem, exact match* — Simon's theorem: every generically stable Keisler measure in a distal theory is smooth (with reduct preservation and non-distal sharpness witness). (3 declarations; Simon 2013; Simon 2015)

**Sources**: [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Simon 2013](https://doi.org/10.1016/j.apal.2012.10.015), *Distal and non-distal NIP theories*


### Model-Theoretic Properties of Keisler Measures and Morley Products

`PaperLib.ModelTheory.NIP.KeislerMeasure.Properties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/KeislerMeasure/Properties.lean) · 51 public theorems · 16 definitions · 1,397 lines

This module develops the core model-theoretic classes of global Keisler measures `μ : L.KeislerMeasure (Set.univ : Set M) α` and the Borel-definable Morley product:

1. **Fiber Decomposition and Language Reducts**: `PaperLib.FirstOrder.Language.DefinableSet.exists_ofFiber_fin` expresses every global definable set as a fiber `PaperLib.FirstOrder.Language.DefinableSet.ofFiber φ b` for a finite tuple `b : Fin d → M`. Given a language homomorphism `ι : L' →ᴸ L` with `[ι.IsExpansionOn M]`, `PaperLib.FirstOrder.Language.DefinableSet.ofExpansionHom ι` embeds `L'`-definable sets into `L`-definable sets and `PaperLib.FirstOrder.Language.KeislerMeasure.reduct ι` pulls Keisler measures back to `L'`.
2. **Invariance (`PaperLib.FirstOrder.Language.KeislerMeasure.IsInvariantOver`)**: `A`-invariance on parameter fibers, monotonicity in `A`, automorphism invariance (`PaperLib.FirstOrder.Language.KeislerMeasure.IsInvariantOver.autPushforward_eq`), and equivalence with `Aut(M/A)`-invariance under strong `κ`-homogeneity (`PaperLib.FirstOrder.Language.KeislerMeasure.isInvariantOver_iff_forall_autPushforward`).
3. **Smoothness (`PaperLib.FirstOrder.Language.KeislerMeasure.IsSmoothOver`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsSmoothOn`)**: unique global extension over `A`, monotonicity, invariance of smooth measures, and smoothness of realized Dirac measures over `A`.
4. **Finite Satisfiability (`PaperLib.FirstOrder.Language.KeislerMeasure.IsFinitelySatisfiableIn`)**: every positive-measure definable set meets `A^α`, monotonicity, automatic `A`-invariance (`PaperLib.FirstOrder.Language.KeislerMeasure.IsFinitelySatisfiableIn.isInvariantOver`), and preservation under language reducts.
5. **Definability and Generic Stability (`PaperLib.FirstOrder.Language.KeislerMeasure.IsDefinableOver`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsGenericallyStableOver`)**: continuous fiber maps `F_{μ, A}^φ : C(S_d(A), ℝ)` (`PaperLib.FirstOrder.Language.KeislerMeasure.IsDefinableOver.fiberFunc`), uniqueness by density of realized types, generic stability (definable and finitely satisfiable), and **reduct preservation of generic stability** (`PaperLib.FirstOrder.Language.KeislerMeasure.IsGenericallyStableOver.reduct`) under standard Lean axioms.
6. **Borel-Definable Morley Product (`PaperLib.FirstOrder.Language.KeislerMeasure.IsBorelDefinableOver`, `PaperLib.FirstOrder.Language.KeislerMeasure.morleyProd`)**: integration of the fiber function `q ↦ μ(D_b)` (`b ⊨ q`) against `(ν|_N).toBorelMeasure` for `μ` Borel-definable over a small set `A` in a `κ`-saturated structure `M`, establishing well- definedness, marginals `projLeft = μ` and `projRight = ν`, and the separated-amalgam property.

**Main definitions**

- `PaperLib.FirstOrder.Language.DefinableSet.ofExpansion`, `PaperLib.FirstOrder.Language.DefinableSet.ofExpansionHom`, `PaperLib.FirstOrder.Language.DefinableSet.completeTypeComap`, `PaperLib.FirstOrder.Language.DefinableSet.completeTypeReduct`, `PaperLib.FirstOrder.Language.DefinableSet.completeTypeRestrict`, `PaperLib.FirstOrder.Language.KeislerMeasure.DefinableSet.sectionRight`
- `PaperLib.FirstOrder.Language.KeislerMeasure.reduct`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsInvariantOver`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsSmoothOver`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsSmoothOn`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsFinitelySatisfiableIn`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsDefinableOver`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsDefinableOver.fiberFunc`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsGenericallyStableOver`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsBorelDefinableOver`, `PaperLib.FirstOrder.Language.KeislerMeasure.morleyProd`

**Main results**

- `PaperLib.FirstOrder.Language.DefinableSet.exists_ofFiber_fin`, `PaperLib.FirstOrder.Language.DefinableSet.surjective_completeTypeReduct`, `PaperLib.FirstOrder.Language.DefinableSet.dense_range_typeOf`
- `PaperLib.FirstOrder.Language.KeislerMeasure.IsInvariantOver.autPushforward_eq`, `PaperLib.FirstOrder.Language.KeislerMeasure.isInvariantOver_iff_forall_autPushforward`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsSmoothOver.isInvariantOver`, `PaperLib.FirstOrder.Language.KeislerMeasure.isSmoothOver_dirac_of_mem`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsFinitelySatisfiableIn.isInvariantOver`
- `PaperLib.FirstOrder.Language.KeislerMeasure.IsGenericallyStableOver.reduct`, `PaperLib.FirstOrder.Language.KeislerMeasure.IsDefinableOver.isBorelDefinableOver`, `PaperLib.FirstOrder.Language.KeislerMeasure.morleyProd_apply_eq_integral`, `PaperLib.FirstOrder.Language.KeislerMeasure.projLeft_morleyProd`, `PaperLib.FirstOrder.Language.KeislerMeasure.projRight_morleyProd`, `PaperLib.FirstOrder.Language.KeislerMeasure.isSeparatedAmalgam_morleyProd`

**Literature-linked results**

- *theorem, exact match* — Global Keisler-measure tameness classes (invariance, smoothness, finite satisfiability, definability, generic stability, Borel definability) and Morley product. (7 declarations; Hrushovski & Pillay 2011; Hrushovski, Pillay & Simon 2012; Simon 2015)
- *theorem, exact match* — Automorphism invariance under saturation, Borel definability from continuous definability, integral formula for Morley product, and amalgam property. (4 declarations; Hrushovski & Pillay 2011; Hrushovski, Pillay & Simon 2012; Simon 2015)

**Sources**: [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Hrushovski & Pillay 2011](https://doi.org/10.4171/jems/274), *On NIP and invariant measures*; [Hrushovski, Pillay & Simon 2012](https://doi.org/10.1090/s0002-9947-2012-05626-1), *Generically stable and smooth measures in NIP theories*


### Topology, Locally Convex Geometry, and Riesz–Markov–Kakutani Duality for Keisler Measures

`PaperLib.ModelTheory.NIP.KeislerMeasure.Topology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/KeislerMeasure/Topology.lean) · 43 public theorems · 8 definitions · 1,091 lines

This module equips `FirstOrder.Language.KeislerMeasure L A α` with its canonical evaluation (weak-star) topology and establishes its topological, convex-geometric, and measure-theoretic foundations:

1. **Evaluation Topology and Compact Convexity**: `PaperLib.FirstOrder.Language.KeislerMeasure.instTopologicalSpace` induces the subspace topology from the product space `L.DefinableSet A α → ℝ` via `PaperLib.FirstOrder.Language.KeislerMeasure.toFunMap`. Its image is closed in `[0, 1]^{L.DefinableSet A α}` and convex, yielding `CompactSpace`, `T2Space`, continuity of evaluations, restrictions, coordinate projections, pushforwards, automorphism homeomorphisms `PaperLib.FirstOrder.Language.KeislerMeasure.autPushforwardHomeomorph`, and the topological embedding `diracType : S_α(A) ↪ 𝔐_α(A)`.
2. **Automorphism Fixed-Point Theorem**: `PaperLib.FirstOrder.Language.KeislerMeasure.exists_autPushforward_fixedPoint` applies the Markov–Kakutani fixed-point theorem in the Hausdorff locally convex space `L.DefinableSet Set.univ α → ℝ` to prove that every nonempty compact convex subset of `L.KeislerMeasure Set.univ α` invariant under `autPushforward σ` contains a `σ`-fixed measure.
3. **Riesz–Markov–Kakutani Borel Measure Correspondence and Weak-Star Embedding**: for `X := (L[[A]].completeTheory M).CompleteType α` (equipped with its Borel σ-algebra), every Keisler measure `μ : L.KeislerMeasure A α` defines a positive norm-`1` linear functional `PaperLib.FirstOrder.Language.KeislerMeasure.integralCLM μ : StrongDual ℝ C(X, ℝ)` and corresponds bijectively to a unique regular Borel probability measure `PaperLib.FirstOrder.Language.KeislerMeasure.toBorelMeasure μ` on `X` satisfying `(μ.toBorelMeasure).real D.typeSet = μ D`. Moreover, `PaperLib.FirstOrder.Language.KeislerMeasure.toWeakDual` embeds `L.KeislerMeasure A α` topologically as a compact convex subset of `WeakDual ℝ C(X, ℝ)`.

**Main definitions**

- `PaperLib.FirstOrder.Language.KeislerMeasure.toFunMap`, `PaperLib.FirstOrder.Language.KeislerMeasure.instTopologicalSpace`, `PaperLib.FirstOrder.Language.KeislerMeasure.autPushforwardHomeomorph`, `PaperLib.FirstOrder.Language.KeislerMeasure.clopenIndicator`, `PaperLib.FirstOrder.Language.KeislerMeasure.integralLinearMap`, `PaperLib.FirstOrder.Language.KeislerMeasure.integralCLM`, `PaperLib.FirstOrder.Language.KeislerMeasure.toWeakDual`, `PaperLib.FirstOrder.Language.KeislerMeasure.toBorelMeasure`, `PaperLib.FirstOrder.Language.KeislerMeasure.ofBorelMeasure`

**Main results**

- `PaperLib.FirstOrder.Language.KeislerMeasure.isEmbedding_toFunMap`, `PaperLib.FirstOrder.Language.KeislerMeasure.instCompactSpace`, `PaperLib.FirstOrder.Language.KeislerMeasure.instT2Space`, `PaperLib.FirstOrder.Language.KeislerMeasure.isCompact_range_toFunMap`, `PaperLib.FirstOrder.Language.KeislerMeasure.convex_range_toFunMap`, `PaperLib.FirstOrder.Language.KeislerMeasure.continuous_eval`, `PaperLib.FirstOrder.Language.KeislerMeasure.continuous_comap`, `PaperLib.FirstOrder.Language.KeislerMeasure.continuous_restrict`, `PaperLib.FirstOrder.Language.KeislerMeasure.continuous_projLeft`, `PaperLib.FirstOrder.Language.KeislerMeasure.continuous_projRight`, `PaperLib.FirstOrder.Language.KeislerMeasure.continuous_autPushforward`, `PaperLib.FirstOrder.Language.KeislerMeasure.isEmbedding_diracType`
- `PaperLib.FirstOrder.Language.KeislerMeasure.exists_autPushforward_fixedPoint`
- `PaperLib.FirstOrder.Language.KeislerMeasure.toBorelMeasure_isProbabilityMeasure`, `PaperLib.FirstOrder.Language.KeislerMeasure.toBorelMeasure_regular`, `PaperLib.FirstOrder.Language.KeislerMeasure.toBorelMeasure_real_typeSet`, `PaperLib.FirstOrder.Language.KeislerMeasure.borelMeasure_eq_of_forall_typeSet_eq`, `PaperLib.FirstOrder.Language.KeislerMeasure.ofBorelMeasure_toBorelMeasure`, `PaperLib.FirstOrder.Language.KeislerMeasure.toBorelMeasure_ofBorelMeasure`, `PaperLib.FirstOrder.Language.KeislerMeasure.isEmbedding_toWeakDual`, `PaperLib.FirstOrder.Language.KeislerMeasure.convex_range_toWeakDual`

**Literature-linked results**

- *theorem, exact match* — Compact evaluation topology on Keisler measures, weak-* dual embedding, and Riesz-Markov-Kakutani bijection with regular Borel probability measures on Stone type spaces. (5 declarations; Simon 2015; Hrushovski, Peterzil & Pillay 2007)
- *theorem, exact match* — Compactness of Keisler measures in [0,1]^{DefSet}, Markov-Kakutani automorphism fixed points, and inverse Riesz-Markov-Kakutani homeomorphism/bijection. (6 declarations; Hrushovski, Peterzil & Pillay 2007; Simon 2015; Rudin 1987)

**Sources**: [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Rudin 1987](https://openalex.org/W39337161), *Real and complex analysis, 3rd ed.*; [Hrushovski, Peterzil & Pillay 2007](https://doi.org/10.1090/s0894-0347-07-00558-9), *Groups, measures, and the NIP*


### Chernikov–Simon Strong Honest Definition Formula for Distal Theories

`PaperLib.ModelTheory.NIP.KeislerMeasureVapnikDistal.ChernikovSimonDistal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/KeislerMeasureVapnikDistal/ChernikovSimonDistal.lean) · 1 public theorems · 14 definitions · 1,258 lines

This module proves the pointwise strong honest definition formula theorem for distal theories under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.ModelTheory.NIP.exists_strongHonestDef_formula_of_isDistal`: in every nonempty model `M ⊨ T` of a distal theory `T`, for any partitioned formula `φ(x; y)`, any nonempty set `B ⊆ M^n`, and any `m`-tuple `a`, there exists a single formula `ψ(x; d̄)` witnessing strong honest definitions of the `φ`-type of `a` over every nonempty finite subset `B₀ ⊆ B`.

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Hodges 1997, *A Shorter Model Theory*


### Strong Honest Definitions, Distal Cell Decompositions, and DLO/ACF Separation

`PaperLib.ModelTheory.NIP.KeislerMeasureVapnikDistal.DistalCellDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/KeislerMeasureVapnikDistal/DistalCellDecomposition.lean) · 31 public theorems · 12 definitions · 1,471 lines

This module develops Simon's strong honest definitions, weak distal cell decompositions, the full Chernikov–Simon characterization of distal theories, and canonical separation results for `DLO` and `ACF_p` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.ModelTheory.NIP.HasStrongHonestDefOver`: pointwise strong honest definition of a partitioned formula on a global complete type over a parameter set.
- `PaperLib.ModelTheory.NIP.HasUniformStrongHonestDefOver`: uniform strong honest definition with a single finite cell template list valid across all global complete types.
- `PaperLib.ModelTheory.NIP.TheoryHasStrongHonestDef`: theory-level strong honest definitions.
- `PaperLib.ModelTheory.NIP.TheoryAdmitsWeakDistalDecomp`: theory-level weak distal cell decompositions.

**Main results**

- `PaperLib.ModelTheory.NIP.hasUniformStrongHonestDefOver_univ_iff_admitsWeakDistalDecompIn`: equivalence between uniform strong honest definitions over `Set.univ` and weak distal cell decompositions in any nonempty structure.
- `PaperLib.ModelTheory.NIP.admitsWeakDistalDecompIn_isNIPIn`: weak distal cell decompositions imply `NIP` at the formula-in-structure level.
- `PaperLib.ModelTheory.NIP.TheoryAdmitsWeakDistalDecomp.of_isDistal`, `PaperLib.ModelTheory.NIP.TheoryHasStrongHonestDef.of_isDistal`, and `PaperLib.ModelTheory.NIP.simonStrongHonestDef_distalCellDecomp_equiv`: full equivalence between distality, weak distal cell decompositions, and strong honest definitions.
- `PaperLib.ModelTheory.NIP.theoryAdmitsWeakDistalDecomp_dlo`, `PaperLib.ModelTheory.NIP.theoryHasStrongHonestDef_dlo`, `PaperLib.ModelTheory.NIP.isNIP_dlo`, `PaperLib.ModelTheory.NIP.isOmegaStable_acf`, and `PaperLib.ModelTheory.NIP.not_isDistal_acf`: `DLO` is distal, `NIP`, and admits strong honest definitions and weak distal cell decompositions, whereas `ACF_p` is `ω`-stable and `NIP` yet non-distal.

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*


### Distal Indiscernible Compactness Criterion and Distality Implies NIP

`PaperLib.ModelTheory.NIP.KeislerMeasureVapnikDistal.DistalIndiscernibleNip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/KeislerMeasureVapnikDistal/DistalIndiscernibleNip.lean) · 2 public theorems · 10 definitions · 566 lines

This module proves the finite-cut compactness criterion for non-distality and deduces that every distal first-order theory is `NIP` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.ModelTheory.NIP.not_isDistal_of_finiteCut`: finite-cut indiscernibility witnesses over finite formula sets certify `¬ T.IsDistal` by compactness on `(ULift ℚ ⊕ₗ Unit) ⊕ₗ ULift ℚ`.
- `PaperLib.ModelTheory.NIP.isNIP_of_isDistal`: every distal first-order theory `T` is `NIP`, proved via the finite two-color hypergraph Ramsey theorem and the finite-cut compactness criterion.

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*


### NIP VC-Dimension, Sauer–Shelah Bounds, and Keisler Measure Approximation

`PaperLib.ModelTheory.NIP.KeislerMeasureVapnikDistal.KeislerMeasureApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/KeislerMeasureVapnikDistal/KeislerMeasureApproximation.lean) · 15 public theorems · 4 definitions · 1,330 lines

This module develops the Vapnik–Chervonenkis dimension theory of partitioned first-order formulas, the VC uniform finite-approximation theorem for `NIP` Keisler measures, and the finite VC `(k₀, k₀)`-transversal theorem under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Formula VC-Dimension Witnesses and Sauer–Shelah–Perles Polynomial Bounds** (`sauerShelah_vcDensity_polynomialShatterBound`, `formulaVCDim_leFormula_int`, `formulaVCDim_bitFormula_nat`): connects first-order shattering `Formula.HasShatteredSetOfCard` to `ModelTheory.TypesNIPSimple.formulaVCDim`, proves exact binomial-sum, polynomial `(n + 1)^d`, and exponential `(e · n / d)^d` bounds on definable trace families, and records non-degenerate positive and negative witnesses on `(ℤ, ≤)` and `(ℕ, bit)`.
2. **Empirical Type Measures and VC Uniform Approximation** (`vcApproxSampleSize`, `toGlobalCompleteType`, `empiricalTypeMeasure`, `nipKeislerMeasure_uniformLaw_finiteApprox`, `coheirKeislerMeasure_uniformLaw_finiteApprox`): proves the VC uniform `ε`-approximation theorem for global Keisler measures on any `NIP` formula via finite double-sampling, Rademacher Hoeffding bounds, and Stone-space compactness, preserving global coheir invariance for finitely satisfiable measures.
3. **Finite VC Transversal Lemma** (`finite_vc_transversal_of_k_intersection`): derives the bounded transversal theorem from dual and primal finite VC-dimension bounds via Hahn–Banach separation (`geometric_hahn_banach_compact_closed`) and finite VC `ε`-approximation.

**Public declarations** (extracted from source; the module docstring lists none)

`sum_choose_le_succ_pow`, `sauerShelah_vcDensity_polynomialShatterBound`, `formulaVCDim_leFormula_int`, `formulaVCDim_bitFormula_nat`, `vcApproxSampleSize`, `vcApproxSampleSize_def`, `vcApproxSampleSize_pos`, `toGlobalCompleteType`, `toGlobalCompleteType_def`, `mem_toGlobalCompleteType_iff`, `isCoheirOver_toGlobalCompleteType_iff`, `empiricalTypeMeasure`, `empiricalTypeMeasure_apply`, `empiricalTypeMeasure_isFinitelySatisfiableIn`, `empiricalTypeMeasure_isInvariantOver`, `nipKeislerMeasure_uniformLaw_finiteApprox`, `coheirKeislerMeasure_uniformLaw_finiteApprox`, `finite_vc_transversal_of_k_intersection`

**Sources**: [Vapnik & Chervonenkis 1971](https://doi.org/10.1137/1116025), *On the Uniform Convergence of Relative Frequencies of Events to Their Probabilities*; [Sauer 1972](https://doi.org/10.1016/0097-3165(72)90019-2), *On the density of families of sets*; [Shelah 1972](https://doi.org/10.2140/pjm.1972.41.247), *A combinatorial problem; stability and order for models and theories in infinitary languages*; [Hrushovski, Peterzil & Pillay 2007](https://doi.org/10.1090/s0894-0347-07-00558-9), *Groups, measures, and the NIP*; [Matoušek 2004](https://doi.org/10.1007/s00454-003-2859-z), *Bounded VC-Dimension Implies a Fractional Helly Theorem*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*


### `ict`-Patterns, Mutual Indiscernibility, `dp`-Rank, and `dp`-Minimality of DLO

`PaperLib.ModelTheory.NIP.SauerShelahAlternationDp.AlternationDpRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/SauerShelahAlternationDp/AlternationDpRank.lean) · 19 public theorems · 6 definitions · 1,458 lines

Builds the `ict`-pattern and theory-level `dp`-rank framework on top of `PaperLib.ModelTheory.NIP.SauerShelahAlternationDp.SauerShelahDensity`:

1. Finite and infinite `ict`-patterns (`HasICTPatternIn`, `HasInfICTPatternIn`, `HasTheoryICTPattern`), `dpRank`, and `IsDpMinimal`.
2. Hypergraph-Ramsey mutual indiscernible extraction (`exists_mutuallyIndiscernible_ictPattern_of_hasTheoryICTPattern`), single-formula `ict` characterization of NIP (`isNIPFormula_iff_bounded_singleFormulaICTPattern`), and `isNIPFormula_of_dpRank_lt_top`.
3. Constant-expansion invariance (`dpRank_withConstants_eq`), rank-zero additivity (`dpRank_add_eq_of_dpRank_zero`), interval-complexity upper bounds on `ict`-patterns (`not_hasICTPattern_two_of_ordConnected`), and exact `dp`-minimality `dpRank Language.order Language.order.dlo 1 = 1` (`ictPattern_dpRank_subadditivity_minimality`).

**Main definitions**

- `PaperLib.ModelTheory.NIPSimpleImaginaries.HasICTPatternIn`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.HasInfICTPatternIn`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.HasTheoryICTPattern`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.dpRank`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.IsDpMinimal`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.IsMutuallyIndiscernibleSeq`

**Main results**

- `exists_mutuallyIndiscernible_ictPattern_of_hasTheoryICTPattern` in `PaperLib.ModelTheory.NIPSimpleImaginaries`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.isNIPFormula_iff_bounded_singleFormulaICTPattern`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.isNIPFormula_of_dpRank_lt_top`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.dpRank_withConstants_eq`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.dpRank_add_eq_of_dpRank_zero`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.not_hasICTPattern_two_of_ordConnected`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.ictPattern_dpRank_subadditivity_minimality`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for `ict`-Patterns, Mutual Indiscernibility, `dp`-Rank, and `dp`-Minimality of DLO. (19 declarations; Simon 2015; Onshuus & Usvyatsov 2011; Kaplan, Onshuus & Usvyatsov 2013)

**Sources**: [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Onshuus & Usvyatsov 2011](https://doi.org/10.2178/jsl/1309952519), *On dp-minimality, strong dependence and weight*; [Kaplan, Onshuus & Usvyatsov 2013](https://doi.org/10.1090/s0002-9947-2013-05782-0), *Additivity of the dp-rank*


### Sauer–Shelah–Perles Shattering Density, Dual VC Bounds, and Alternation Rank

`PaperLib.ModelTheory.NIP.SauerShelahAlternationDp.SauerShelahDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/SauerShelahAlternationDp/SauerShelahDensity.lean) · 15 public theorems · 1 definitions · 608 lines

Extends `PaperLib.ModelTheory.NIP.VCDimensionAlternation.SauerShelah` with:

1. Combinatorial Sauer–Shelah–Perles polynomial shattering density bounds (`(n + 1) ^ d` and exact binomial sums for abstract finite set families and formula trace families) together with Shelah's exponential dual VC-dimension bound `formulaDualVCDim M φ < 2 ^ (formulaVCDim M φ + 1)`.
2. Quantitative primal-VC indiscernible alternation bounds, Boolean closure of alternation bounds, and an unrestricted-arity characterization `formulaIsNIP_iff_boundedIndiscernibleAlt` removing finiteness hypotheses on object variable index types.

**Main definitions**

- `PaperLib.ModelTheory.NIPSimpleImaginaries.traceFamilyOnFinset`: restriction traces of a finite set family onto a base finset.

**Main results**

- `PaperLib.ModelTheory.NIPSimpleImaginaries.sauerShelahPerles_shatterDensity_polyBound`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.dualVCDim_lt_two_pow_vcDim_add_one`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.vcDim_lt_two_pow_dualVCDim_add_one`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.not_hasAlternationAt_of_vcDim_le`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.formulaIsNIP_iff_boundedIndiscernibleAlt`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Sauer–Shelah–Perles Shattering Density, Dual VC Bounds, and Alternation Rank. (15 declarations; Sauer 1972; Shelah 1972; Simon 2015)

**Sources**: [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Sauer 1972](https://doi.org/10.1016/0097-3165(72)90019-2), *On the density of families of sets*; [Shelah 1972](https://doi.org/10.2140/pjm.1972.41.247), *A combinatorial problem; stability and order for models and theories in infinitary languages*


### NIP Formulas, VC-Dimension, Sauer–Shelah–Perles, and Indiscernible Alternation

`PaperLib.ModelTheory.NIP.VCDimensionAlternation.SauerShelah` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/NIP/VCDimensionAlternation/SauerShelah.lean) · 71 public theorems · 20 definitions · 1,486 lines

Combinatorial and model-theoretic theory of NIP (not the independence property) first-order formulas `φ : L.Formula (α ⊕ β)` under standard Lean axioms: shattering, IP/NIP and swap invariance; VC-dimension, dual VC-dimension, and Sauer–Shelah–Perles (`isNIPFormulaIn_tfae`); closure under finite Boolean combinations (`isNIP_booleanCombination`); indiscernible alternation bounds and Shelah's Ramsey–compactness characterization (`indiscernibleAlternationBound_of_isNIP`, `isNIPFormula_iff_bounded_indiscernibleAlternation`); and canonical examples/separations (stable theories, o-minimal structures, `Language.order.dlo`, and the Rado random graph).

**Public declarations** (extracted from source; the module docstring lists none)

`FormulaShatters`, `formulaShatters_iff`, `FormulaShatters.mono`, `formulaShatters_congr`, `HasShatteredFinsetOfCard`, `hasShatteredFinsetOfCard_zero`, `HasIndependencePropertyIn`, `IsNIPFormulaIn`, `HasIndependenceProperty`, `IsNIPFormula`, `IsNIPTheory`, `isNIPFormula_congr`, `formulaTraceFinset`, `formulaTraceFinset_def`, `mem_formulaTraceFinset_iff`, `mem_formulaTraceFinset_iff_filter`, `formulaTraceFinset_subset_powerset`, `formulaShatters_iff_traceFinset_eq_powerset`, `formulaShatters_iff_card_traceFinset_eq_two_pow`, `formulaDualTraceFinset`, `formulaDualTraceFinset_def`, `mem_formulaDualTraceFinset_iff`, `formulaVCDim`, `formulaVCDim_def`, `formulaDualVCDim`, `formulaDualVCDim_def`, `coe_le_formulaVCDim_of_hasShatteredFinsetOfCard`, `formulaVCDim_le_coe_iff`, `formulaDualVCDim_le_coe_iff`, `formulaDualVCDim_swap`, `card_formulaTraceFinset_le_sum_choose`, `card_formulaDualTraceFinset_le_sum_choose`, `formulaVCDim_le_coe_iff_polynomial_trace_bound`, `isNIPFormulaIn_iff_vcDim_lt_top`, `isNIPFormulaIn_iff_dualVCDim_lt_top`, `isNIPFormulaIn_iff_polynomial_trace_bound`, `isNIPFormulaIn_tfae`, `BooleanCombination`, `BooleanCombination.of_isQF`, `isNIPFormulaIn_bot` …

**Sources**: [Shelah 1972](https://doi.org/10.2140/pjm.1972.41.247), *A combinatorial problem; stability and order for models and theories in infinitary languages*; [Sauer 1972](https://doi.org/10.1016/0097-3165(72)90019-2), *On the density of families of sets*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*


