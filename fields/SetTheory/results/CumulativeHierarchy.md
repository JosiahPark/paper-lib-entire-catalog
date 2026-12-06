# Cumulative Hierarchy

Area `PaperLib.SetTheory.CumulativeHierarchy` of DeepMind's PaperLib: 12 modules, 620 public theorems, 101 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Ackermann` | 46 | Ackermann's Binary Coding of Hereditarily Finite Sets |
| `ElementaryChain` | 8 | Continuous Elementary Chains in $H(\Theta)$ and Chain Exhaustion |
| `ElementaryClub` | 18 | Countable Elementary Submodel Clubs and Embeddings into $H(\Omega)$ |
| `ElementarySubmodel` | 83 | Elementary Submodels of $H(\Theta)$: Definability, Closures, and Disjoint Families |
| `GrothendieckUniverse` | 73 | Grothendieck Universes, Inaccessible Classification, and Universe Lifting |
| `Hereditarily` | 60 | The Hereditary Cardinality Hierarchy `H_ κ` |
| `InaccessibleAxiom` | 43 | Tarski's Inaccessible Cardinal Axiom and Grothendieck's Universe Axiom |
| `MostowskiCollapse` | 50 | Extensional Relations, the Mostowski Collapse, and Rigidity of Transitive Sets |
| `Reflection` | 85 | Lévy Absoluteness, Montague–Lévy Club Reflection, and Countable Transitive Models |
| `RelativeHierarchy` | 66 | The Relative Cumulative Hierarchy $R(\alpha, A)$ and Well-Founded Models of $\mathrm{ZF}^-$ |
| `TransitiveClosure` | 53 | Iterated Unions, Transitive Closure, and Intermediate Ranks for ZFC Sets |
| `VonNeumannModels` | 35 | Models of $\mathrm{Z}$, $\mathrm{ZC}$, and $\mathrm{ZFC}$ in the Von Neumann Hierarchy |

### Ackermann's Binary Coding of Hereditarily Finite Sets

`PaperLib.SetTheory.CumulativeHierarchy.Ackermann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/Ackermann.lean) · 46 public theorems · 5 definitions · 480 lines

Stage $\omega$ of the von Neumann cumulative hierarchy, $V_\omega = \bigcup_{k \in \mathbb{N}} V_k$, consists of all ZFC sets of finite ordinal rank. This module formalizes Wilhelm Ackermann's 1937 binary coding $\mathrm{ack} : \mathbb{N} \to V$, which sends each natural number $m$ by strong recursion to the set of codes of positions where the binary expansion of $m$ has a $1$-bit, and establishes that $\mathrm{ack}$ restricts to bijections $\{0, \dots, t_k - 1\} \xrightarrow{\sim} V_k$ at every finite stage and an isomorphism of binary structures $(\mathbb{N}, \mathrm{bit}) \xrightarrow{\sim} (V_\omega, \in)$.

**Main declarations**

- `ZFSet.ackermannTower`: the finite-stage tower sequence $t_0 = 0$, $t_{k + 1} = 2^{t_k}$, together with `ZFSet.ackermannTower_eq_iterate`, `ZFSet.ackermannTower_strictMono`, and `ZFSet.lt_ackermannTower_succ`.
- `ZFSet.ackermann`: Ackermann's coding map $\mathrm{ack} : \mathbb{N} \to \mathrm{ZFSet}$, defined by strong recursion on $m \in \mathbb{N}$.
- `ZFSet.mem_ackermann_iff`, `ZFSet.ackermann_injective`, `ZFSet.ackermann_inj`, `ZFSet.ackermann_mem_ackermann_iff`, `ZFSet.ackermann_subset_ackermann_iff`: unbounded bit characterization of membership, injectivity, bit-membership equivalence, and bitwise-conjunction characterization of inclusion.
- `ZFSet.ackermann_zero`, `ZFSet.ackermann_one`, `ZFSet.ackermann_two`, `ZFSet.ackermann_three`, `ZFSet.ackermann_two_pow`, `ZFSet.ackermann_lor`, `ZFSet.ackermann_land`: concrete evaluations and bitwise set-algebra homomorphisms sending $0$ to $\emptyset$, $2^n$ to $\{\mathrm{ack}(n)\}$, bitwise disjunction to union, and bitwise conjunction to intersection.
- `ZFSet.ackermann_mem_vonNeumann_natCast_iff`, `ZFSet.mem_vonNeumann_natCast_iff_exists_ackermann`, `ZFSet.ackermann_mem_vonNeumann_omega0`, `ZFSet.ackermann_ne_vonNeumann_omega0`, `ZFSet.mem_vonNeumann_omega0_iff_exists_ackermann`: exact finite-stage stratification $\mathrm{ack}(n) \in V_k \iff n < t_k$ and image identification $\mathrm{ack}(\mathbb{N}) = V_\omega$.
- `ZFSet.ackermannStageEquiv`, `ZFSet.natCard_vonNeumann_natCast`, `ZFSet.ackermannEquiv`, `ZFSet.ackermannRelIso`: canonical bijections $\mathrm{Fin}(t_k) \simeq V_k$ (giving $|V_k| = t_k$), $\mathbb{N} \simeq V_\omega$, and the relational isomorphism $(\mathbb{N}, \mathrm{bit}) \simeq_r (V_\omega, \in)$.

**Literature-linked results**

- *theorem, exact match* — Ackermann's binary coding ack : ℕ → ZFSet intertwining binary bit testing with set membership, bitwise Boolean operations with union/intersection, finite-stage bijections Fin(t_k) ≃ V_k, and relational isomorphism (ℕ, bit) ≃r (V_ω, ∈). (13 declarations; Ackermann 1937)

**Sources**: [Ackermann 1937](https://doi.org/10.1007/bf01594179), *Die Widerspruchsfreiheit der allgemeinen Mengenlehre*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Continuous Elementary Chains in $H(\Theta)$ and Chain Exhaustion

`PaperLib.SetTheory.CumulativeHierarchy.ElementaryChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/ElementaryChain.lean) · 8 public theorems · 4 definitions · 623 lines

This module develops downward Löwenheim–Skolem existence inside $H(\Theta)$ (`ZFSet.hereditarilyLt`), continuous increasing elementary chains (`ZFSet.IsContinuousElementaryChain`), chain exhaustion (`ZFSet.existsUnique_lt_mem_succ_sdiff`), and concrete non-vacuity and sharpness benchmarks on genuine ZFC sets `ZFSet.{u}` in `FirstOrder.Language.setTheory`.

**Main declarations**

- `ZFSet.mem_hereditarilyLt_of_subset_of_card_lt`: for regular `Θ`, every subset `S ⊆ H_ Θ` of cardinality `< Θ` belongs to `H_ Θ`.
- `ZFSet.exists_isElementarySubmodel_hereditarilyLt_card_eq`: downward Löwenheim–Skolem in `H_ Θ` yielding an elementary submodel `ℰ ≺ H_ Θ` of exact cardinality `μ` containing a given `seed`.
- `ZFSet.IsContinuousElementaryChain`, `ZFSet.isContinuousElementaryChain_def`: continuous increasing elementary chain of length `κ.ord` in `H_ Θ` seeded by `x` with step cardinality `lam`.
- `ZFSet.exists_isContinuousElementaryChain`: transfinite construction of continuous elementary chains for all regular `Θ > κ > lam ≥ ℵ₀` and `x ∈ H_ Θ`.
- `ZFSet.existsUnique_lt_mem_succ_sdiff`: chain exhaustion showing every element of a set `U ∈ ℰ 1` of cardinality `κ` enters at a unique successor step `ℰ (α + 1) \ ℰ α` (`α < κ.ord`).
- `ZFSet.exists_proper_countable_elementarySubmodel_aleph_one`, `ZFSet.exists_isContinuousElementaryChain_aleph_two`, `ZFSet.exists_big_set_and_maximal_disjoint_witness`: concrete non-vacuity and sharpness benchmarks in `H_ ℵ₁` and `H_ ℵ₂`.

**Literature-linked results**

- *theorem, close match* — Downward Löwenheim–Skolem existence inside H(Θ), transfinite construction of continuous increasing elementary chains of length κ in H(Θ), and chain exhaustion partitioning sets of cardinality κ across successor steps. (7 declarations; Soukup 2011)
- *theorem, related* — Tarski–Vaught union-of-elementary-chains theorem underlying limit stages of continuous elementary chains in H(Θ). (2 declarations; Tarski & Vaught 1957)

**Sources**: [Soukup 2011](https://doi.org/10.1016/j.disc.2011.01.025), *Elementary submodels in infinite combinatorics*; [Tarski & Vaught 1957](https://openalex.org/W2601523163), *Arithmetical extensions of relational systems*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*


### Countable Elementary Submodel Clubs and Embeddings into $H(\Omega)$

`PaperLib.SetTheory.CumulativeHierarchy.ElementaryClub` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/ElementaryClub.lean) · 18 public theorems · 2 definitions · 452 lines

This module bridges club and stationary filter combinatorics on $[X]^{\le\omega}$ (`Set.CountableSubset`) with first-order elementary submodels `ℰ ≺ M` (`ZFSet.IsElementarySubmodel`) in the language `FirstOrder.Language.setTheory` ($\mathcal{L}_\in$).

**Main definitions**

- `ZFSet.ofCountableSubset`: extracts the ZFC set `M.sep (· ∈ a)` determined by `a : Set.CountableSubset M.toSubstructure`.
- `ZFSet.toCountableSubset`: converts a countable $\mathcal{L}_\in$-elementary substructure `S` of `M.toSubstructure` into an element of `Set.CountableSubset M.toSubstructure`.

**Main results**

- **Counting and substructure bridge**: `ZFSet.ofCountableSubset_def`, `ZFSet.mem_ofCountableSubset_iff`, `ZFSet.ofCountableSubset_subset`, `ZFSet.ofCountableSubset_mono`, `ZFSet.submodelSubstructure_ofCountableSubset_mem_iff`, `ZFSet.card_ofCountableSubset_le_aleph0`, `ZFSet.toCountableSubset_def`, `ZFSet.mem_toCountableSubset_iff`, `ZFSet.ofCountableSubset_toCountableSubset_eq`, and `ZFSet.isElementarySubmodel_ofCountableSubset_toCountableSubset`.
- **Countable elementary submodel clubs**: `ZFSet.isClub_isElementarySubmodel` (for any infinite `M : ZFSet.{u}` and countable seed `s`), `ZFSet.isClub_isElementarySubmodel_hereditarilyLt` (specialized to `H_ Θ` for `ℵ₀ ≤ Θ`), stationary intersection preservation (`ZFSet.isStationary_inter_isElementarySubmodel_hereditarilyLt`), and membership-fiber separation closure `ZFSet.IsElementarySubmodel.sep_mem_mem`.
- **Canonical embeddings into regular $H(\Omega)$**: powerset closure under a cardinal bound (`ZFSet.powerset_mem_hereditarilyLt_of_pow_card_lt`) and embedding any `X : Type u` onto a set `X_zf ∈ H_ Ω` with `powerset X_zf ∈ H_ Ω` for a regular cardinal `Ω > ℵ₀` (`ZFSet.exists_regular_hereditarilyLt_embedding`).
- **Examples on $H(\aleph_1)$**: countable elementary submodels of `H_ ℵ₁` containing `∅` and `ω` (`ZFSet.exists_countable_isElementarySubmodel_aleph_one`), and failure of both $\omega$-chain closure and cofinality for finite subsets of `(H_ ℵ₁).toSubstructure` (`ZFSet.not_isClub_finite_ofCountableSubset_aleph_one`).

**Literature-linked results**

- *theorem, close match* — Clubness of countable elementary submodels inside [M]^{≤ω} and [H(Θ)]^{≤ω}, stationary-set intersection with countable elementary submodels, and canonical embeddings into regular H(Ω) containing powersets. (7 declarations; Jech 2003)
- *theorem, close match* — Countable elementary submodels of sufficiently large regular H(Ω) enclosing ambient sets and their powersets. (3 declarations; Soukup 2011)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Soukup 2011](https://doi.org/10.1016/j.disc.2011.01.025), *Elementary submodels in infinite combinatorics*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*


### Elementary Submodels of $H(\Theta)$: Definability, Closures, and Disjoint Families

`PaperLib.SetTheory.CumulativeHierarchy.ElementarySubmodel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/ElementarySubmodel.lean) · 83 public theorems · 9 definitions · 1,281 lines

This module develops Soukup's combinatorics of elementary submodels $\mathcal{E} \prec H(\Theta)$ (`ZFSet.IsElementarySubmodel ℰ (H_ Θ)`) on genuine ZFC sets `ZFSet.{u}` in the relational first-order language `FirstOrder.Language.setTheory` ($\mathcal{L}_\in$).

**Main declarations**

- `ZFSet.submodelSubstructure`, `ZFSet.IsElementarySubmodel`, `ZFSet.IsElementarySubmodel.toElementarySubstructure`, `ZFSet.ofElementarySubstructure`, `ZFSet.lift_card_ofElementarySubstructure`, `ZFSet.card_ofElementarySubstructure_eq`, `ZFSet.isElementarySubmodel_self`, `ZFSet.not_isElementarySubmodel_empty_of_ne_empty`.
- `ZFSet.definable_of_iff`, `ZFSet.definable_mem`, `ZFSet.definable_eq`, `ZFSet.definable_coe_eq`, `ZFSet.definable_eq_const`, `ZFSet.definable_coe_eq_const`, `ZFSet.definable_and`, `ZFSet.definable_or`, `ZFSet.definable_not`, `ZFSet.definable_imp`, `ZFSet.definable_iff`, `ZFSet.definable_exists`, `ZFSet.definable_forall`, `ZFSet.definable_mem_const`, `ZFSet.definable_ball_mem`, `ZFSet.definable_bex_mem`, `ZFSet.definable_isOrdinal`, `ZFSet.IsElementarySubmodel.exists_mem_of_definable₁`, `ZFSet.IsElementarySubmodel.mem_of_definable₁_singleton`, `ZFSet.IsElementarySubmodel.mem_of_definable_unique`, `ZFSet.IsElementarySubmodel.sep_mem_of_definable`.
- `ZFSet.instIsTransitiveClassHereditarilyLt`, `ZFSet.IsElementarySubmodel.empty_mem`, `ZFSet.IsElementarySubmodel.singleton_mem`, `ZFSet.IsElementarySubmodel.upair_mem`, `ZFSet.IsElementarySubmodel.insert_mem`, `ZFSet.IsElementarySubmodel.kuratowskiPair_mem`, `ZFSet.IsElementarySubmodel.fst_mem_of_kuratowskiPair_mem`, `ZFSet.IsElementarySubmodel.snd_mem_of_kuratowskiPair_mem`, `ZFSet.IsElementarySubmodel.union_mem`, `ZFSet.IsElementarySubmodel.inter_mem`, `ZFSet.IsElementarySubmodel.sdiff_mem`, `ZFSet.IsElementarySubmodel.sUnion_mem`, `ZFSet.IsElementarySubmodel.nat_toZFSet_mem`, `ZFSet.IsElementarySubmodel.aleph0_le_card`, `ZFSet.IsElementarySubmodel.mem_of_subset_of_card_lt_aleph0`, `ZFSet.IsElementarySubmodel.sep_mem_of_finite_subset`, `ZFSet.sdiffExtFamily`, `ZFSet.posExtDomFamily`, `ZFSet.IsElementarySubmodel.sep_subset_mem`, `ZFSet.IsElementarySubmodel.sep_disjoint_mem`, `ZFSet.IsElementarySubmodel.sdiffExtFamily_mem`, `ZFSet.IsElementarySubmodel.posExtDomFamily_mem`, `ZFSet.IsElementarySubmodel.sep_pairs_fst_mem_mem`, `ZFSet.IsElementarySubmodel.sep_pairs_fst_notMem_mem`, `ZFSet.not_isElementarySubmodel_singleton_empty`.
- `ZFSet.IsZFBijection.toEquiv`, `ZFSet.IsZFBijection.pair_toEquiv_mem`, `ZFSet.ord_card_toZFSet_mem_hereditarilyLt`, `ZFSet.exists_isZFBijection_mem_hereditarilyLt`, `ZFSet.IsElementarySubmodel.ord_card_toZFSet_mem`, `ZFSet.IsElementarySubmodel.exists_isZFBijection_mem`, `ZFSet.IsElementarySubmodel.mem_of_isZFBijection_mem`, `ZFSet.IsElementarySubmodel.card_lt_and_card_inter_eq_of_sdiff_ne_empty`, `ZFSet.IsElementarySubmodel.subset_of_mem_of_card_le`, `ZFSet.IsElementarySubmodel.subset_of_mem_of_card_le_aleph0`.
- `ZFSet.IsPairwiseDisjointZFSet`, `ZFSet.IsMaximalPairwiseDisjoint`, `ZFSet.exists_isMaximalPairwiseDisjoint`, `ZFSet.IsElementarySubmodel.exists_isMaximalPairwiseDisjoint_mem`, `ZFSet.IsElementarySubmodel.card_lt_and_card_inter_eq_of_isMaximalPairwiseDisjoint`.

**Literature-linked results**

- *theorem, exact match* — Elementary submodels ℰ ≺ H(Θ), first-order witness reflection and definable closure laws, finite-subset inclusion, Soukup's Big-Set Theorem (|X \ ℰ| > 0 implies |ℰ| &lt; |X| and |X ∩ ℰ| = |ℰ|), and maximal pairwise disjoint family reflection. (13 declarations; Soukup 2011)

**Sources**: [Soukup 2011](https://doi.org/10.1016/j.disc.2011.01.025), *Elementary submodels in infinite combinatorics*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Grothendieck Universes, Inaccessible Classification, and Universe Lifting

`PaperLib.SetTheory.CumulativeHierarchy.GrothendieckUniverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/GrothendieckUniverse.lean) · 73 public theorems · 4 definitions · 935 lines

This module develops the theory of Grothendieck universes in ZFC set theory (`ZFSet.{u}`), proves the Zermelo–Grothendieck–Verdier classification theorem identifying Grothendieck universes with `∅`, `V_ ω`, and stages `V_ κ.ord` at strongly inaccessible cardinals `κ`, establishes the canonical bijection between uncountable Grothendieck universes (those containing `ZFSet.omega`) and strongly inaccessible cardinals, and constructs the canonical universe lift `ZFSet.ulift : ZFSet.{u} → ZFSet.{u + 1}` via the Mostowski collapse to realize `V_ Ordinal.univ` unconditionally as an uncountable Grothendieck universe in `ZFSet.{u + 1}`.

**Main declarations**

- `ZFSet.mem_omega_iff`, `ZFSet.card_omega`, `ZFSet.transitiveClosure_omega`: membership, cardinality, and transitive-closure identities for `ZFSet.omega`.
- `ZFSet.IsGrothendieckUniverse`, `ZFSet.isGrothendieckUniverse_iff_axioms`: typeclass predicate for Grothendieck universes (transitive sets closed under unordered pairs, powersets, and set-indexed unions) and its defining characterization.
- `ZFSet.IsGrothendieckUniverse.mem_of_subset`, `ZFSet.IsGrothendieckUniverse.sep_mem`, `ZFSet.IsGrothendieckUniverse.empty_mem_of_nonempty`, `ZFSet.IsGrothendieckUniverse.singleton_mem`, `ZFSet.IsGrothendieckUniverse.sUnion_mem`, `ZFSet.IsGrothendieckUniverse.union_mem`, `ZFSet.IsGrothendieckUniverse.insert_mem`, `ZFSet.IsGrothendieckUniverse.inter_mem`, `ZFSet.IsGrothendieckUniverse.sdiff_mem`, `ZFSet.IsGrothendieckUniverse.kuratowskiPair_mem`, `ZFSet.IsGrothendieckUniverse.pairSep_mem`, `ZFSet.IsGrothendieckUniverse.prod_mem`, `ZFSet.IsGrothendieckUniverse.funs_mem`, `ZFSet.IsGrothendieckUniverse.iUnion_subtype_mem`, `ZFSet.IsGrothendieckUniverse.image_mem`, `ZFSet.IsGrothendieckUniverse.map_mem`: derived ZFC set-forming closure laws inside a Grothendieck universe.
- `ZFSet.IsGrothendieckUniverse.vonNeumann_mem_of_lt_rank`, `ZFSet.IsGrothendieckUniverse.isSuccPrelimit_rank`, `ZFSet.IsGrothendieckUniverse.eq_vonNeumann_rank`, `ZFSet.IsGrothendieckUniverse.toZFSet_rank_mem`, `ZFSet.IsGrothendieckUniverse.transitiveClosure_mem`, `ZFSet.IsGrothendieckUniverse.of_relIso_of_isTransitive`: cumulative-stage recovery `U = V_ U.rank`, closure under ordinal ranks and transitive closures, and transfer across `∈`-isomorphisms.
- `ZFSet.instIsGrothendieckUniverseEmpty`, `ZFSet.instIsGrothendieckUniverseVonNeumannOmega0`, `Cardinal.IsInaccessible.isGrothendieckUniverse_vonNeumann_ord`, `Cardinal.IsInaccessible.omega_mem_vonNeumann_ord`, `ZFSet.isGrothendieckUniverse_vonNeumann_iff`, `ZFSet.isGrothendieckUniverse_iff_trichotomy`, `ZFSet.isGrothendieckUniverse_iff_trichotomy_hereditarilyLt`, `ZFSet.IsGrothendieckUniverse.eq_hereditarilyLt_card_of_nonempty`, `ZFSet.isGrothendieckUniverse_and_omega_mem_iff`, `ZFSet.grothendieckUniverseInaccessibleEquiv`, `ZFSet.not_isGrothendieckUniverse_vonNeumann_one`, `ZFSet.exists_isGrothendieckUniverse_and_exists_not`: the Zermelo–Grothendieck–Verdier classification theorem, the bijection `{U // IsGrothendieckUniverse U ∧ omega ∈ U} ≃ {κ // Cardinal.IsInaccessible κ}`, and non-vacuity / non-tautology witnesses.
- `ZFSet.ulift`, `ZFSet.ulift_injective`, `ZFSet.ulift_mem_ulift_iff`, `ZFSet.mem_ulift_iff`, `ZFSet.rank_ulift`, `ZFSet.mostowskiCollapseSet_zfset_mem_eq_vonNeumann_univ`, `ZFSet.mostowskiCollapseSet_zfset_mem_eq_hereditarilyLt_univ`, `ZFSet.range_ulift`, `ZFSet.instIsGrothendieckUniverseVonNeumannUniv`, `ZFSet.omega_mem_vonNeumann_univ`, `ZFSet.exists_uncountable_grothendieckUniverse`, `ZFSet.uliftRelIso`: canonical universe lifting `ZFSet.{u} → ZFSet.{u + 1}`, rank preservation, identification of the collapsed image with `V_ Ordinal.univ`, unconditional realization of an uncountable Grothendieck universe in `ZFSet.{u + 1}`, and the canonical `∈`-isomorphism `ZFSet.uliftRelIso`.

**Literature-linked results**

- *theorem, close match* — Zermelo's characterization of cumulative set domains closed under powersets and indexed unions as stages V_κ indexed by strongly inaccessible boundary numbers (plus ∅ and V_ω). (5 declarations; Zermelo 1930)

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0061319), *Théorie des Topos et Cohomologie Etale des Schémas*; [Zermelo 1930](https://doi.org/10.4064/fm-16-1-29-47), *Über Grenzzahlen und Mengenbereiche*; [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### The Hereditary Cardinality Hierarchy `H_ κ`

`PaperLib.SetTheory.CumulativeHierarchy.Hereditarily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/Hereditarily.lean) · 60 public theorems · 3 definitions · 907 lines

This module formalizes the hereditary cardinality hierarchy `ZFSet.hereditarilyLt κ` (scoped notation `H_ κ`), consisting of ZFC sets whose transitive closure has cardinality strictly below a cardinal `κ`. Using the rank-cardinality bound `x.rank.card ≤ x.transitiveClosure.card`, membership `x ∈ H_ κ ↔ x.transitiveClosure.card < κ` holds unconditionally for every cardinal `κ` (zero, finite, singular, or regular).

**Main declarations**

- `ZFSet.hereditarilyLt` (`H_ κ`), `ZFSet.hereditarilyLt_def`, `ZFSet.mem_hereditarilyLt_iff`: the set of ZFC sets hereditarily of cardinality strictly below `κ` and its unconditional transitive-closure cardinality criterion.
- `ZFSet.hereditarilyLt_subset_vonNeumann_ord`, `ZFSet.isTransitive_hereditarilyLt`, `ZFSet.transitiveClosure_hereditarilyLt`, `ZFSet.rank_hereditarilyLt`, `ZFSet.hereditarilyLt_mono`, `ZFSet.hereditarilyLt_zero`, `ZFSet.empty_mem_hereditarilyLt_iff`: transitivity, exact ordinal rank `κ.ord`, monotonicity, and zero/empty boundary laws.
- `ZFSet.mem_hereditarilyLt_of_subset`, `ZFSet.sep_mem_hereditarilyLt`, `ZFSet.inter_mem_hereditarilyLt`, `ZFSet.sdiff_mem_hereditarilyLt`, `ZFSet.sUnion_mem_hereditarilyLt`, `ZFSet.empty_mem_hereditarilyLt`, `ZFSet.singleton_mem_hereditarilyLt`, `ZFSet.union_mem_hereditarilyLt`, `ZFSet.insert_mem_hereditarilyLt`, `ZFSet.upair_mem_hereditarilyLt`, `ZFSet.kuratowskiPair_mem_hereditarilyLt`, `ZFSet.prod_mem_hereditarilyLt`: closure properties of `H_ κ` for general and infinite cardinals.
- `ZFSet.card_lt_of_mem_hereditarilyLt`, `ZFSet.hereditarily_card_lt_of_mem_hereditarilyLt`, `ZFSet.mem_hereditarilyLt_iff_hereditarily`, `ZFSet.mem_hereditarilyLt_iff_forall_mem_insert`, `ZFSet.alephOmegaCounterexample`, `ZFSet.hereditarily_card_lt_alephOmegaCounterexample`, `ZFSet.not_mem_hereditarilyLt_alephOmegaCounterexample`, `ZFSet.exists_hereditarily_card_lt_and_not_mem_hereditarilyLt`: elementwise hereditary bounds, regular converse, and the singular counterexample `{ω_ n | n ∈ ℕ}` at `ℵ_ ω`.
- `Cardinal.IsRegular.iUnion_mem_hereditarilyLt`, `ZFSet.iUnion_mem_hereditarilyLt_iff_isRegular`, `ZFSet.powerset_mem_hereditarilyLt_iff_isStrongPrelimit`, `Cardinal.IsStrongLimit.powerset_mem_hereditarilyLt`, `ZFSet.powerset_mem_hereditarilyLt_iff_isStrongLimit`: characterizations of regular cardinals via `H_ κ`-indexed unions and strong limit cardinals via powersets.
- `ZFSet.card_hereditarilyLt`, `ZFSet.hereditarilyLt_aleph0`, `ZFSet.card_vonNeumann_omega0`, `ZFSet.card_hereditarilyLt_aleph0`, `ZFSet.ackermannHereditarilyLtAleph0Equiv`, `ZFSet.card_hereditarilyLt_succ`, `ZFSet.card_hereditarilyLt_aleph_one`, `ZFSet.rank_lt_omega_one_of_mem_hereditarilyLt_aleph_one`, `ZFSet.exists_lt_omega_one_forall_rank_lt_of_countable_subset_hereditarilyLt_aleph_one`, `ZFSet.boundedRankOn_of_countable_subset_hereditarilyLt_aleph_one`, `Cardinal.IsStrongLimit.card_hereditarilyLt`: exact cardinality formulas, Ackermann's coding bijection onto `H_ ℵ₀`, and countable rank bounds on `H_ ℵ₁`.
- `ZFSet.hereditarilyLt_eq_vonNeumann_ord_iff`, `ZFSet.hereditarilyLt_natCast_eq_vonNeumann_iff`, `ZFSet.vonNeumann_three_mem_vonNeumann_four_and_not_mem_hereditarilyLt_four`, `ZFSet.iteratedSingleton_three_mem_hereditarilyLt_four_and_not_mem_vonNeumann_three`, `ZFSet.hereditarilyLt_eq_vonNeumann_ord_iff_preBeth`, `Cardinal.IsInaccessible.hereditarilyLt_eq_vonNeumann_ord`, `ZFSet.hereditarilyLt_univ`, `ZFSet.exists_mem_hereditarilyLt_and_exists_not_mem`: exact coincidence criteria with `V_ κ.ord`, finite `n ≤ 3` classification and `n = 4` separation witnesses, inaccessible coincidence, and nontriviality witnesses.

**Literature-linked results**

- *theorem, exact match* — Hereditary cardinality hierarchy H_κ = {x | |tc(x)| &lt; κ}, transitivity and ordinal rank ord(κ), recursive characterization at regular κ with singular counterexample at ℵ_ω, regularity/strong-limit characterizations, cardinality |H_κ| = ⨆_{μ &lt; κ} 2^μ, and coincidence H_κ = V_{ord(κ)} at beth fixed points and strongly inaccessible cardinals. (15 declarations; Kunen 1980)
- *theorem, close match* — Identification H_{ℵ₀} = V_ω and Ackermann's coding bijection ℕ ≃ H_{ℵ₀}. (2 declarations; Ackermann 1937)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Ackermann 1937](https://doi.org/10.1007/bf01594179), *Die Widerspruchsfreiheit der allgemeinen Mengenlehre*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Tarski's Inaccessible Cardinal Axiom and Grothendieck's Universe Axiom

`PaperLib.SetTheory.CumulativeHierarchy.InaccessibleAxiom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/InaccessibleAxiom.lean) · 43 public theorems · 3 definitions · 510 lines

This module formalizes Tarski's Inaccessible Cardinal Axiom (`PaperLib.Cardinal.InaccessibleCardinalAxiom`) and Grothendieck's Universe Axiom (`PaperLib.ZFSet.GrothendieckUniverseAxiom`, together with the uncountable variant `PaperLib.ZFSet.UncountableGrothendieckUniverseAxiom`) as canonical `Prop` hypotheses under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), proves their three-way equivalence, derives conditional model-existence corollaries producing arbitrarily large transitive stages `V_ κ.ord` satisfying `ZFSet.SatisfiesZFC`, and proves unconditional universe-lifted realizations in `Cardinal.{u + 1}` / `ZFSet.{u + 1}` alongside countable sharpness refutations.

**Main definitions**

- `PaperLib.Cardinal.InaccessibleCardinalAxiom`: Tarski's Inaccessible Cardinal Axiom asserting that every cardinal `μ : Cardinal.{u}` is strictly bounded above by a strongly inaccessible cardinal `κ`.
- `PaperLib.ZFSet.GrothendieckUniverseAxiom`: Grothendieck's Universe Axiom asserting that every set `x : ZFSet.{u}` belongs to some Grothendieck universe `U`.
- `PaperLib.ZFSet.UncountableGrothendieckUniverseAxiom`: the uncountable variant requiring every set `x : ZFSet.{u}` to belong to a Grothendieck universe `U` that also contains `ZFSet.omega`.

**Main results**

- `PaperLib.Cardinal.inaccessibleCardinalAxiom_iff_not_bddAbove`, `PaperLib.Cardinal.InaccessibleCardinalAxiom.exists_gt`, `PaperLib.Cardinal.InaccessibleCardinalAxiom.exists_ge`, `PaperLib.Cardinal.InaccessibleCardinalAxiom.exists_isInaccessible`, `PaperLib.Cardinal.InaccessibleCardinalAxiom.not_bddAbove_isInaccessible`, `PaperLib.Cardinal.InaccessibleCardinalAxiom.exists_gt_mk`, `PaperLib.Cardinal.InaccessibleCardinalAxiom.exists_ord_gt`, `PaperLib.Cardinal.InaccessibleCardinalAxiom.exists_vonNeumann_satisfiesZFC_gt`, `PaperLib.Cardinal.InaccessibleCardinalAxiom.exists_vonNeumann_satisfiesZFC_gt_mk`: unboundedness characterization and conditional extraction of arbitrarily large strongly inaccessible cardinals and transitive stages modeling full first-order $\mathrm{ZFC}$.
- `PaperLib.Cardinal.exists_isInaccessible_gt_lift`, `PaperLib.Cardinal.exists_isInaccessible_gt_mk_ulift`, `PaperLib.Cardinal.exists_vonNeumann_satisfiesZFC_gt_lift`, `PaperLib.Cardinal.exists_vonNeumann_satisfiesZFC_gt_mk_ulift`, `PaperLib.Cardinal.not_isInaccessible_of_le_aleph0`, `PaperLib.Cardinal.not_isInaccessible_aleph0`, `PaperLib.Cardinal.not_isInaccessible_natCast`, `PaperLib.Cardinal.not_isInaccessible_zero`: unconditional two-universe realizations under standard Lean axioms and sharpness refutations at `≤ ℵ₀`.
- `PaperLib.ZFSet.IsGrothendieckUniverse.card_transitiveClosure_lt_card`, `PaperLib.ZFSet.IsGrothendieckUniverse.card_lt_card`, `PaperLib.ZFSet.grothendieckUniverseAxiom_iff_uncountableGrothendieckUniverseAxiom`, `PaperLib.Cardinal.inaccessibleCardinalAxiom_iff_uncountableGrothendieckUniverseAxiom`, `PaperLib.Cardinal.inaccessibleCardinalAxiom_iff_grothendieckUniverseAxiom`, `PaperLib.ZFSet.tarski_grothendieck_tfae`: hereditary cardinality bounds inside Grothendieck universes and the three-way Tarski–Grothendieck equivalence (`List.TFAE`).
- `PaperLib.ZFSet.GrothendieckUniverseAxiom.exists_satisfiesZFC_mem`, `PaperLib.ZFSet.card_ulift`, `PaperLib.ZFSet.exists_isGrothendieckUniverse_satisfiesZFC_ulift_mem`, `PaperLib.ZFSet.not_satisfiesZFCAxiom_empty_infinity`, `PaperLib.ZFSet.not_satisfiesZFC_empty`, `PaperLib.ZFSet.not_satisfiesZFC_of_isGrothendieckUniverse_of_card_le_aleph0`: conditional and universe-lifted Grothendieck universes modeling $\mathrm{ZFC}$, together with countable sharpness.

**Literature-linked results**

- *theorem, exact match* — Grothendieck's Universe Axiom (every set belongs to a Grothendieck universe), equivalence with the uncountable variant and with Tarski's Inaccessible Cardinal Axiom, and transitive ZFC model corollaries. (6 declarations; Artin, Grothendieck & Verdier 1972)

**Sources**: [Tarski 1938](https://doi.org/10.4064/fm-30-1-68-89), *Über unerreichbare Kardinalzahlen*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0061319), *Théorie des Topos et Cohomologie Etale des Schémas*; [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*


### Extensional Relations, the Mostowski Collapse, and Rigidity of Transitive Sets

`PaperLib.SetTheory.CumulativeHierarchy.MostowskiCollapse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/MostowskiCollapse.lean) · 50 public theorems · 4 definitions · 573 lines

This module formalizes extensional binary relations, the universe-polymorphic Mostowski collapse of set-like well-founded relations into `ZFSet`, the equivalence between extensionality of a set-like well-founded relation and injectivity of its Mostowski collapse, Mostowski uniqueness, rigidity of transitive sets under membership isomorphisms, and canonical collapses of ordinals, ZFC sets, and two-element benchmark structures.

**Main declarations**

- `Relation.IsExtensional`: extensionality of a binary relation `r : α → α → Prop`.
- `Relation.isExtensional_iff`, `Relation.not_isExtensional_iff`, `Relation.IsExtensional.ext_iff`: predecessor characterizations of `Relation.IsExtensional`.
- `Relation.instIsExtensionalOfSubsingleton`, `Subrel.isExtensional_of_downwardClosed`, `Subrel.instSmallPredecessors`, `RelEmbedding.isExtensional_of_downwardClosed_range`, `RelIso.isExtensional`, `RelIso.isExtensional_iff`: subsingleton, downward-closed subrelation, predecessor smallness, and embedding/isomorphism transfer results for `Relation.IsExtensional`.
- `Relation.isExtensional_of_trichotomous_of_irrefl`, `ZFSet.instIsExtensionalMem`, `ZFSet.isExtensional_subrel_of_transitive`, `ZFSet.IsTransitive.isExtensional_subrel`: extensionality instances and transitive-subrelation criteria.
- `ZFSet.mostowskiCollapse`, `ZFSet.mostowskiCollapseSet`: the Mostowski collapse map on any set-like well-founded relation and the collapsed transitive `ZFSet` of a small carrier.
- `ZFSet.mostowskiCollapse_injective`, `ZFSet.mostowskiCollapse_injective_iff_isExtensional`, `ZFSet.mostowskiCollapseRelIso`: equivalence of injectivity and extensionality, and the induced relation isomorphism onto the collapsed transitive set.
- `ZFSet.eq_mostowskiCollapse_iff`, `ZFSet.eq_and_class_eq_range_mostowskiCollapse_of_relIso`, `ZFSet.eq_and_set_eq_mostowskiCollapseSet_of_relIso`: Mostowski's recursion uniqueness and isomorphism uniqueness theorems.
- `ZFSet.IsTransitive.eq_and_relIso_apply_eq`, `ZFSet.IsTransitive.relIso_self_eq_refl`, `ZFSet.IsTransitive.subsingleton_relIso`: rigidity of transitive ZFC sets and triviality of their membership automorphisms.
- `ZFSet.mostowskiCollapse_ordinal_lt`, `ZFSet.mostowskiCollapse_zfset_mem`, `ZFSet.mostowskiCollapseSet_fin_two_lt`, `ZFSet.mostowskiCollapseSet_fin_two_false`: canonical collapses of `(Ordinal, <)`, `(ZFSet, ∈)`, and `Fin 2` benchmark relations.

**Literature-linked results**

- *theorem, exact match* — Extensional set-like well-founded relations, Mostowski's collapsing isomorphism onto a unique transitive set or class, equivalence between extensionality and injectivity of the collapse, and rigidity of transitive sets under ∈-isomorphisms. (11 declarations; Mostowski 1949)

**Sources**: [Mostowski 1949](https://doi.org/10.4064/fm-36-1-143-164), *An undecidable arithmetical statement*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Lévy Absoluteness, Montague–Lévy Club Reflection, and Countable Transitive Models

`PaperLib.SetTheory.CumulativeHierarchy.Reflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/Reflection.lean) · 85 public theorems · 16 definitions · 999 lines

This module connects the von Neumann cumulative hierarchy `V_ α` on `ZFSet.{u}` to first-order model theory in the relational language `FirstOrder.Language.setTheory` ($\mathcal{L}_\in$) whose sole non-logical symbol is a binary membership relation symbol `FirstOrder.Language.setTheory.memSymb`.

**Main declarations**

- `FirstOrder.Language.setTheoryRel`, `FirstOrder.Language.setTheory`, `FirstOrder.Language.setTheory.memSymb`, `FirstOrder.Language.setTheory.card_eq_one`: the purely relational first-order language $\mathcal{L}_\in$ with a single binary membership symbol of cardinality `1`.
- `ZFSet.instStructureSetTheory`, `ZFSet.classSubstructure`, `ZFSet.toSubstructure`, `ZFSet.stageSubstructure`, `ZFSet.classSubstructureEquivOfRelIso`, `ZFSet.relIsoOfClassSubstructureEquiv`, `ZFSet.relIsoEquivClassSubstructureEquiv`: canonical $\mathcal{L}_\in$-structure on `ZFSet.{u}`, induced substructures, and equivalence between `≃r` and `≃[Language.setTheory]`.
- `ZFSet.IsTransitiveClass` and `ZFSet.IsTransitiveClass.*`: transitive classes `M : Set ZFSet.{u}` and $\Delta_0$-absoluteness equivalences for `⊆`, `=`, `∅`, `{x, y}`, `{x}`, `x ∪ y`, `x ∩ y`, `x \ y`, `⋃₀ x`, `ZFSet.IsTransitive`, and `ZFSet.IsOrdinal`.
- `ZFSet.elementaryReflectingStages`, `ZFSet.isElementary_stageSubstructure_sSup`, `ZFSet.sSup_mem_elementaryReflectingStages`, `ZFSet.exists_gt_isSuccLimit_mem_elementaryReflectingStages`, `ZFSet.exists_gt_isSuccLimit_stageSubstructure_realize_iff`, `ZFSet.not_mem_elementaryReflectingStages_zero`: Montague–Lévy club reflection and limit elementary reflecting stages.
- `ZFSet.isExtensional_subrel_of_isElementary`, `ZFSet.exists_countable_transitive_elementaryEmbedding_of_mk_le_aleph0`, `ZFSet.exists_countable_transitive_elementaryEmbedding`, `ZFSet.exists_countable_transitive_elementarilyEquivalent`: countable transitive elementary models and Skolem's paradox.

**Literature-linked results**

- *theorem, close match* — Montague–Lévy reflection theorem showing that cumulative stages V_α reflecting formulas (or forming elementary substructures in a fixed universe level) are unbounded and closed under bounded suprema. (7 declarations; Lévy 1960)
- *theorem, close match* — Δ₀-absoluteness of elementary set-theoretic operations and ordinality across transitive classes, reflection in V_α, and construction of countable transitive elementary submodels via Löwenheim–Skolem and Mostowski collapse. (8 declarations; Kunen 1980)

**Sources**: [Lévy 1960](https://doi.org/10.2140/pjm.1960.10.223), *Axiom schemata of strong infinity in axiomatic set theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### The Relative Cumulative Hierarchy $R(\alpha, A)$ and Well-Founded Models of $\mathrm{ZF}^-$

`PaperLib.SetTheory.CumulativeHierarchy.RelativeHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/RelativeHierarchy.lean) · 66 public theorems · 32 definitions · 1,098 lines

Flags: 1 formalization caveat

This module formalizes Kunen's construction of the relative cumulative hierarchy $R(\alpha, A)$ and the class $\mathbf{WF}(A)$ inside an arbitrary universe `(V : Type u) [Membership V V]` satisfying $\mathrm{ZF}^-$ (Zermelo–Fraenkel set theory without the Axiom of Foundation), following Kunen, *Set Theory: An Introduction to Independence Proofs*, Chapter III, §4:

1. **Axioms of $\mathrm{ZF}^-$, Foundation, and $\mathrm{AC}$ on classes**: for any class `M : Set V` inside `(V, ∈)`, we define transitivity (`SetTheory.IsTransitiveClass`), extensionality, empty set, pairing, union, powerset, infinity, comprehension, replacement, foundation, and choice (`SetTheory.SatisfiesZFMinus`, `SetTheory.SatisfiesFoundation`, `SetTheory.SatisfiesAC`).
2. **Internal set-forming operations and transitive closures without Foundation**: under `SatisfiesZFMinus (Set.univ : Set V)`, we derive canonical set-forming operations (`emptySet`, `pairSet`, `singletonSet`, `sUnionSet`, `unionSet`, `succSet`, `powersetSet`, `sepSet`, `imageSet`, `kuratowskiPair`), prove injectivity of the finite von Neumann numerals `natEmbed : ℕ → V` without ambient Foundation, and construct the transitive closure `SetTheory.trcl A` of any `A : V` using the least inductive set `SetTheory.omegaSet`.
3. **Internal ordinals and well-founded recursion**: we define internal von Neumann ordinals `SetTheory.IsInternalOrdinal`, prove trichotomy, successor and union closure, ordinality of `omegaSet`, and external well-foundedness of `(· ∈ ·)` on internal ordinals.
4. **The relative hierarchy $R(\alpha, A)$ and $\mathbf{WF}(A)$**: using well-founded recursion on internal ordinals, we define $$R(\alpha, A) = \mathrm{trcl}(A) \cup \bigcup_{\beta \in \alpha} \mathcal{P}(R(\beta, A))$$ (`SetTheory.relStage`), establish the boundary and step equations $R(0, A) = \mathrm{trcl}(A)$, $R(\alpha + 1, A) = \mathcal{P}(R(\alpha, A))$, and $R(\lambda, A) = \bigcup_{\beta \in \lambda} R(\beta, A)$ for limit $\lambda > 0$, prove transitivity and monotonicity of $R(\alpha, A)$, and define $\mathbf{WF}(A)$ (`SetTheory.wfClass`).
5. **Kunen's theorem**: for every `A : V`, $\mathbf{WF}(A)$ is a transitive class containing `A` that satisfies $\mathrm{ZF}^-$ (`SetTheory.satisfiesZFMinus_wfClass`) and preserves the Axiom of Choice (`SetTheory.satisfiesAC_wfClass`); moreover, $\mathbf{WF}(\emptyset)$ satisfies full Foundation (`SetTheory.satisfiesFoundation_wfClass_empty`).
6. **Concrete witnesses on `ZFSet.{u}`**: `Set.univ : Set ZFSet.{u}` satisfies both `SatisfiesZFMinus` and `SatisfiesAC`, while `{∅}` fails `SatisfiesZFMinus` and `{{∅}}` is not a transitive class.

**Main declarations**

- `SetTheory.IsTransitiveClass`, `SetTheory.RelKuratowskiPair`, `SetTheory.SatisfiesZFMinus`, `SetTheory.SatisfiesFoundation`, `SetTheory.SatisfiesAC`
- `SetTheory.trcl`, `SetTheory.omegaSet`, `SetTheory.IsInternalOrdinal`, `SetTheory.wf_internalOrdinal`
- `SetTheory.relStage`, `SetTheory.relStage_zero`, `SetTheory.relStage_mem_of_mem`, `SetTheory.relStage_succ`, `SetTheory.relStage_limit`, `SetTheory.wfClass`
- `SetTheory.isTransitiveClass_wfClass`, `SetTheory.mem_wfClass_self`, `SetTheory.internalOrdinal_mem_wfClass`, `SetTheory.relStage_mem_wfClass`, `SetTheory.satisfiesZFMinus_wfClass`, `SetTheory.satisfiesAC_wfClass`, `SetTheory.satisfiesFoundation_wfClass_empty`
- `SetTheory.satisfiesZFMinus_zfset_univ`, `SetTheory.satisfiesAC_zfset_univ`, `SetTheory.not_isTransitiveClass_singleton_singleton_empty`, `SetTheory.not_satisfiesZFMinus_singleton_empty`

**Literature-linked results**

- *theorem, exact match* — Axioms of ZF⁻ without ambient Foundation, internal von Neumann ordinals and transitive closures, transfinite construction of relative cumulative stages R(α, A) and WF(A), and proof that WF(A) is a transitive model of ZF⁻ (+ AC) and WF(∅) satisfies Foundation. (17 declarations; Kunen 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Iterated Unions, Transitive Closure, and Intermediate Ranks for ZFC Sets

`PaperLib.SetTheory.CumulativeHierarchy.TransitiveClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/TransitiveClosure.lean) · 53 public theorems · 2 definitions · 583 lines

This module develops the finite iterated union hierarchy `ZFSet.iteratedSUnion` and the transitive closure operator `ZFSet.transitiveClosure` on `ZFSet.{u}`, together with its Galois-closure laws, recursive and membership-chain characterizations, `ZFSet.Hereditarily` bridges, constructor identities, ordinal rank invariance, the intermediate-rank (Darboux) theorem, the rank-cardinality inequality, and countable rank boundedness below `ω₁`.

**Main declarations**

- `ZFSet.iteratedSUnion`, `ZFSet.iteratedSUnion_def`, `ZFSet.iteratedSUnion_zero`, `ZFSet.iteratedSUnion_succ`, `ZFSet.iteratedSUnion_add`, `ZFSet.iteratedSUnion_mono`, `ZFSet.iteratedSUnion_empty`: finite `n`-fold iterated unions on `ZFSet.{u}` and their addition, monotonicity, and empty-set laws.
- `ZFSet.transitiveClosure`, `ZFSet.transitiveClosure_def`, `ZFSet.transitiveClosure_eq_iUnion_iterate_sUnion`, `ZFSet.mem_transitiveClosure_iff`: the transitive closure `⋃ n, iteratedSUnion n x` of a ZFC set `x`.
- `ZFSet.iteratedSUnion_subset_transitiveClosure`, `ZFSet.subset_transitiveClosure`, `ZFSet.mem_transitiveClosure_of_mem`, `ZFSet.isTransitive_transitiveClosure`, `ZFSet.transitiveClosure_subset_iff`, `ZFSet.transitiveClosure_subset`, `ZFSet.transitiveClosure_mono`, `ZFSet.transitiveClosure_subset_of_mem`, `ZFSet.mem_transitiveClosure_of_mem_of_mem`, `ZFSet.IsTransitive.transitiveClosure_eq`, `ZFSet.transitiveClosure_eq_self`, `ZFSet.transitiveClosure_idem`: closure-operator and least-transitive-superset laws.
- `ZFSet.iteratedSUnion_succ_eq_iUnion`, `ZFSet.transitiveClosure_eq_self_union_iUnion`, `ZFSet.mem_transitiveClosure_iff_mem_or`, `ZFSet.mem_transitiveClosure_iff_transGen`, `ZFSet.mem_insert_transitiveClosure_iff_reflTransGen`, `ZFSet.hereditarily_iff_transitiveClosure`, `ZFSet.hereditarily_iff_reflTransGen`: recursive equations, `Relation.TransGen` / `Relation.ReflTransGen` membership chains, and `ZFSet.Hereditarily` characterizations.
- `ZFSet.transitiveClosure_empty`, `ZFSet.transitiveClosure_singleton`, `ZFSet.transitiveClosure_union`, `ZFSet.transitiveClosure_insert`, `ZFSet.transitiveClosure_sUnion_subset`, `ZFSet.transitiveClosure_iUnion`, `ZFSet.transitiveClosure_powerset`, `ZFSet.transitiveClosure_vonNeumann`, `ZFSet.transitiveClosure_toZFSet`, `ZFSet.instNontrivial`, `ZFSet.isTransitive_singleton_empty`, `ZFSet.not_isTransitive_singleton_singleton_empty`, `ZFSet.transitiveClosure_singleton_singleton_empty_ne`, `ZFSet.transitiveClosure_singleton_singleton_empty`, `ZFSet.exists_isTransitive_and_exists_not_isTransitive`: constructor identities and concrete nontriviality / non-transitivity witnesses.
- `ZFSet.rank_iteratedSUnion_le`, `ZFSet.rank_transitiveClosure`, `ZFSet.exists_mem_transitiveClosure_rank_eq`, `ZFSet.IsTransitive.exists_mem_rank_eq`, `ZFSet.card_rank_le_card_transitiveClosure`, `ZFSet.boundedRankOn_rank_iff_subset_vonNeumann`, `ZFSet.mk_ofNat_eq_toZFSet`, `ZFSet.omega_eq_toZFSet_omega0`, `ZFSet.rank_omega`, `ZFSet.isOrdinal_omega`, `ZFSet.isTransitive_omega`: exact rank invariance, the intermediate-rank property, `x.rank.card ≤ x.transitiveClosure.card`, equivalence between `TauCeti.BoundedRankOn ZFSet.rank K` and containment in a countable stage `V_ β` (`β < ω₁`), and von Neumann ordinal / transitivity bridges for `ZFSet.omega`.

**Literature-linked results**

- *theorem, close match* — Iterated unions ⋃^n x, transitive closure tc(x) = ⋃_{n ∈ ℕ} ⋃^n x as least transitive superset, equivalence with Hereditarily, rank invariance rank(tc(x)) = rank(x), intermediate-rank (Darboux) attainment in tc(x), and rank-cardinality bound |rank(x)| ≤ |tc(x)|. (11 declarations; Kunen 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Models of $\mathrm{Z}$, $\mathrm{ZC}$, and $\mathrm{ZFC}$ in the Von Neumann Hierarchy

`PaperLib.SetTheory.CumulativeHierarchy.VonNeumannModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/CumulativeHierarchy/VonNeumannModels.lean) · 35 public theorems · 17 definitions · 998 lines

This module classifies which axioms of Zermelo–Fraenkel set theory with Choice ($\mathrm{ZFC}$) hold in stages $V_\alpha$ of the von Neumann cumulative hierarchy on `ZFSet.{u}`, using the first-order relational language `FirstOrder.Language.setTheory` ($\mathcal{L}_\in$) and its induced substructures `M.toSubstructure` from `Reflection.lean`, together with the Grothendieck universe characterization from `GrothendieckUniverse.lean`.

**Main declarations**

- `ZFSet.ZFCAxiom`, `ZFSet.RelKuratowskiPair`, `ZFSet.SatisfiesZFCAxiom`, `ZFSet.SatisfiesZ`, `ZFSet.SatisfiesZC`, `ZFSet.SatisfiesZFC`
- `ZFSet.satisfiesZFCAxiom_vonNeumann_of_omega0_lt_isSuccLimit`, `ZFSet.satisfiesZ_vonNeumann_of_omega0_lt_isSuccLimit`, `ZFSet.satisfiesZC_vonNeumann_of_omega0_lt_isSuccLimit`
- `ZFSet.satisfiesZFCAxiom_vonNeumann_omega0_iff`, `ZFSet.not_satisfiesZ_vonNeumann_omega0`
- `ZFSet.not_satisfiesZFCAxiom_vonNeumann_omega0_add_omega0_replacement`, `ZFSet.satisfiesZFCAxiom_vonNeumann_omega0_add_omega0_iff`, `ZFSet.satisfiesZC_and_not_satisfiesZFC_vonNeumann_omega0_add_omega0`
- `ZFSet.satisfiesZFCAxiom_replacement_of_isGrothendieckUniverse`, `ZFSet.satisfiesZFC_of_isGrothendieckUniverse_of_omega_mem`, `ZFSet.satisfiesZFC_vonNeumann_ord_of_isInaccessible`, `ZFSet.satisfiesZFC_vonNeumann_univ`
- `ZFSet.not_satisfiesZFCAxiom_vonNeumann_succ_powerset`, `ZFSet.not_satisfiesZFCAxiom_vonNeumann_one_pairing`, `ZFSet.exists_satisfiesZFC_and_exists_not`

**Literature-linked results**

- *theorem, exact match* — Classification of Z, ZC, and ZFC axioms in cumulative stages V_α: V_ω satisfies all ZFC axioms iff ≠ Infinity, V_γ for limit γ > ω satisfies ZC (with V_{ω+ω} failing Replacement), and V_{ord(κ)} for strongly inaccessible κ satisfies full ZFC. (10 declarations; Kunen 1980)
- *theorem, exact match* — Axiom-by-axiom evaluation of first-order ZFC axioms across finite, successor, limit (V_ω, V_{ω+ω}), and strongly inaccessible von Neumann stages V_α. (5 declarations; Schindler 2014)
- *theorem, close match* — Zermelo's theorem that cumulative domains V_κ at uncountable strongly inaccessible cardinals model full second/first-order ZFC including Replacement and Infinity. (2 declarations; Zermelo 1930)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Schindler 2014](https://doi.org/10.1007/978-3-319-06725-4), *Set Theory: Exploring Independence and Truth*; [Zermelo 1930](https://doi.org/10.4064/fm-16-1-29-47), *Über Grenzzahlen und Mengenbereiche*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


