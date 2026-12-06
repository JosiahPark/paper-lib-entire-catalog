# Geometric

Area `PaperLib.ModelTheory.Geometric` of DeepMind's PaperLib: 13 modules, 498 public theorems, 130 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DifferenceField/Casorati` | 26 | Casorati Determinants, Linear Difference Equations, and Polynomial Witnesses |
| `DifferenceField/InversiveHull` | 50 | Difference Rings and the Inversive Hull |
| `DifferenceField/InversiveHullTower` | 80 | Level Subring and Subfield Towers of the Inversive Hull |
| `GeometricTheory` | 65 | Infinitary Geometric Logic, Geometric Sequents, and Filtered Colimits |
| `HrushovskiGroupConfig` | 37 | Weil Birational Group Chunk Theorem and Hrushovski Group Configuration Theorem |
| `HrushovskiGroupConfigCore1` | 43 | Pregeometry Dimension, Group Configurations, and Germ Groups |
| `OMinimal/Basic` | 8 | O-Minimal Structures, Definable Completeness, and Connectedness |
| `OMinimal/DenseLinearOrder` | 15 | Quantifier Elimination and O-Minimality for Dense Linear Orders |
| `OMinimal/IntervalAlgebra` | 43 | Open-Interval Boolean Algebra and Ray Dichotomy |
| `Predimension/ExpAlgebraic` | 50 | Khovanskii Systems and Exponential Algebraicity in Exponential Fields |
| `Predimension/OrderedExp` | 27 | Ordered Exponential Maps, Convexity, Growth Bounds, and Root Divisibility |
| `Predimension/SelfSufficient` | 23 | Self-Sufficient Hulls, Finitely Generated Submodule Lattices, and Transcendence Submodularity |
| `Predimension/Zilber` | 31 | Zilber Exponential Predimension, Schanuel Closures, and Free Exponential Witnesses |

### Casorati Determinants, Linear Difference Equations, and Polynomial Witnesses

`PaperLib.ModelTheory.Geometric.DifferenceField.Casorati` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/DifferenceField/Casorati.lean) · 26 public theorems · 5 definitions · 511 lines

This module develops Casorati matrix and determinant calculus, the ring-level and field-level Casorati linear independence criteria, solution spaces of monic linear difference equations, and nontrivial polynomial difference-ring witnesses:

- Casorati matrices (`RingHom.casoratiMatrix`) and Casorati determinants (`RingHom.casorati`), scalar change-of-basis transformation (`RingHom.casorati_sum_smul`), and ring-level linear independence criteria (`RingHom.linearIndependent_of_casorati_mem_nonZeroDivisors`, `RingHom.linearIndependent_of_casorati_ne_zero`).
- The field-level Casorati criterion (`RingHom.casorati_ne_zero_iff`, `RingHom.casorati_ne_zero_iff_eqLocusField`), linear difference operator solution spaces (`RingHom.linearDiffKer`), finite-dimensionality (`RingHom.instFiniteLinearDiffKer`), rank upper bound (`RingHom.rank_linearDiffKer_le`), and full-rank Casorati characterization (`RingHom.rank_linearDiffKer_eq_iff`).
- Nontrivial separation witnesses on $\mathbb{Q}[X]$ (`RingHom.polyRatSqEndo`, `RingHom.polyRatShiftEndo`) separating inversive from non-inversive endomorphisms and nonzero from vanishing Casorati determinants.

**Main declarations**

- `RingHom.casoratiMatrix`, `RingHom.casorati`, `RingHom.casorati_sum_smul`, `RingHom.linearIndependent_of_casorati_mem_nonZeroDivisors`, `RingHom.casorati_ne_zero_iff`: Casorati determinant calculus and linear independence criteria.
- `RingHom.linearDiffKer`, `RingHom.instFiniteLinearDiffKer`, `RingHom.rank_linearDiffKer_le`, `RingHom.rank_linearDiffKer_eq_iff`: linear difference equations over difference fields.
- `RingHom.polyRatSqEndo`, `RingHom.polyRatShiftEndo`: explicit polynomial witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the ring-level and field-level Casorati linear independence criteria over the fixed subfield, the dimension bound rank(ker L) ≤ m for order-m linear difference equations, and the maximal-rank characterization via a fundamental solution tuple with nonvanishing Casorati determinant. (8 declarations; van der Put & Singer 1997)

**Sources**: [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*


### Difference Rings and the Inversive Hull

`PaperLib.ModelTheory.Geometric.DifferenceField.InversiveHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/DifferenceField/InversiveHull.lean) · 50 public theorems · 9 definitions · 765 lines

This module develops inversive ring endomorphisms and the colimit inversive hull (perfection) of commutative difference rings `(R, σ)` modeled on canonical ring endomorphisms `σ : R →+* R`:

- Inversiveness (`RingHom.IsInversive`) and basic closure properties (`RingHom.isInversive_id`, `RingHom.IsInversive.comp`, `RingEquiv.isInversive`).
- The colimit inversive hull (`RingHom.InversiveHull`) realized as the quotient of `R × ℕ` by `RingHom.inversiveHullSetoid`, equipped with its canonical `CommRing` and `Nontrivial` structures, level homomorphisms (`RingHom.toInversiveHullAt`, `RingHom.toInversiveHull`), and canonical inversive automorphism (`RingHom.inversiveHullAut`).
- The universal property (`RingHom.inversiveHullLift`, `RingHom.existsUnique_inversiveHull_ringHom`) characterizing `(σ.InversiveHull, σ.inversiveHullAut)` as initial among inversive difference rings under `(R, σ)`, together with preservation of integral domains (`RingHom.isDomain_inversiveHull`), fields (`RingHom.InversiveHull.instField` with `toCommRing` definitionally equal to `RingHom.InversiveHull.instCommRing`), and algebraic closure (`RingHom.InversiveHull.instIsAlgClosed`).

**Main declarations**

- `RingHom.IsInversive`, `RingHom.inversiveHullSetoid`, `RingHom.InversiveHull`, `RingHom.InversiveHull.mk`: inversiveness and the inversive hull quotient on `R × ℕ`.
- `RingHom.toInversiveHullAt`, `RingHom.toInversiveHull`, `RingHom.inversiveHullAut`, `RingHom.inversiveHullEquivOfIsInversive`: canonical level maps, base morphism, and automorphism on the inversive hull.
- `RingHom.inversiveHullLift`, `RingHom.existsUnique_inversiveHull_ringHom`: universal property into difference rings with bijective endomorphism.
- `RingHom.isDomain_inversiveHull`, `RingHom.InversiveHull.instField`, `RingHom.InversiveHull.instIsAlgClosed`: preservation of domains, fields, and algebraic closure.

**Literature-linked results**

- *theorem, exact match* — Proves the universal property characterizing the inversive hull as initial among inversive difference rings under (R, σ), injectivity/bijectivity criteria, and preservation of integral domains and algebraic closure. (7 declarations; Levin 2008)

**Sources**: [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; [Chatzidakis & Hrushovski 1999](https://doi.org/10.1090/s0002-9947-99-02498-8), *Model theory of difference fields*


### Level Subring and Subfield Towers of the Inversive Hull

`PaperLib.ModelTheory.Geometric.DifferenceField.InversiveHullTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/DifferenceField/InversiveHullTower.lean) · 80 public theorems · 7 definitions · 859 lines

This module develops the canonical ascending level filtration of the inversive hull `σ.InversiveHull` of a commutative difference ring `(R, σ)` and the corresponding level subfield tower $K_0 \subseteq K_1 \subseteq K_2 \subseteq \cdots$ of a difference field `(K, σ)`, together with level isomorphisms, shift equivalences, flatness of transition maps, characterizations of inversiveness, and an unconditional strict-tower witness on univariate rational function fields. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `RingHom.inversiveHullSubringLevel`: the $m$-th level subring $R_m = (\sigma.\mathrm{toInversiveHullAt}\,m).\mathrm{range}$ inside `σ.InversiveHull`.
- `RingHom.inversiveHullSubringLevelEquivOfInjective`: ring isomorphism $R \simeq_{+\cdot} R_m$ when $\sigma : R \to R$ is injective.
- `RingHom.inversiveHullLevel`: the $m$-th level subfield $K_m = (\sigma.\mathrm{toInversiveHullAt}\,m).\mathrm{fieldRange}$ inside `σ.InversiveHull`.
- `RingHom.inversiveHullLevelEquiv`, `RingHom.inversiveHullLevelAutSuccEquiv`: canonical field isomorphisms $K \simeq_{+\cdot} K_m$ and one-step shift equivalences $K_{m+1} \simeq_{+\cdot} K_m$.
- `RingHom.toInversiveHullAtZeroHom`: base-field embedding $K \to K_m$ sending $c \mapsto [c, 0]$.
- `RatFunc.diffSqEndo`: the squaring difference endomorphism $X \mapsto X^2$ on `RatFunc k`.

**Main results**

- `RingHom.inversiveHullSubringLevel_mono`, `RingHom.iSup_inversiveHullSubringLevel`, `RingHom.map_inversiveHullAut_inversiveHullSubringLevel_succ`, `RingHom.mem_inversiveHullSubringLevel_iff_iterate_mem_zero`, `RingHom.inversiveHullSubringLevel_eq_comap_pow`: monotonicity, directed exhaustion, and automorphism shift/preimage identities for the subring filtration.
- `RingHom.toSubring_inversiveHullLevel`, `RingHom.inversiveHullLevel_mono`, `RingHom.iSup_inversiveHullLevel`, `RingHom.mem_inversiveHullLevel_iff_iterate_mem_zero`, `RingHom.inversiveHullLevel_eq_comap_pow`, `RingHom.inversiveHullLevel_eq_map_symm_pow`: matching filtration and preimage identities for the subfield tower.
- `RingHom.inversiveHullLevelAutSuccEquiv_comp_toInversiveHullAtZeroHom`, `RingHom.flat_inclusion_inversiveHullLevel`, `RingHom.flat_toInversiveHull`: $\sigma$-semilinear intertwining of base-field embeddings and flatness of all transition and level homomorphisms.
- `RingHom.isInversive_iff_inversiveHullLevel_zero_eq_top`, `RingHom.isInversive_iff_inversiveHullLevel_zero_eq_one`, `RingHom.strictMono_inversiveHullLevel_iff`: characterizations of inversiveness via collapse vs. strict ascent of the level tower.
- `RatFunc.not_isSquare_X_ratFunc`, `RatFunc.mk_diffSqEndo_X_succ_notMem_inversiveHullLevel`, `RatFunc.inversiveHullLevel_diffSqEndo_lt_succ`, `RatFunc.strictMono_inversiveHullLevel_diffSqEndo`, `RatFunc.not_isInversive_diffSqEndo`: strict level tower witness on `RatFunc k` over any field.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, colimit exhaustion, inverse-iterate preimage characterizations, flatness of transition maps, equivalence of inversiveness with tower stabilization, and strict ascent for X ↦ X^2 on k(X). (10 declarations; Levin 2008)

**Sources**: [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; [Chatzidakis & Hrushovski 1999](https://doi.org/10.1090/s0002-9947-99-02498-8), *Model theory of difference fields*


### Infinitary Geometric Logic, Geometric Sequents, and Filtered Colimits

`PaperLib.ModelTheory.Geometric.GeometricTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/GeometricTheory.lean) · 65 public theorems · 43 definitions · 1,406 lines

This module develops the syntax, semantics, homomorphism preservation, and directed-colimit preservation theorem for infinitary geometric logic over arbitrary first-order languages `L` under standard Lean axioms:

1. **Bounded geometric formulas (`FirstOrder.Language.GeometricFormula`)**: inductive syntax built from `⊤`, `⊥`, equality atoms, relational atoms, binary conjunctions `⊓`, infinitary disjunctions `iSup` over a branching carrier `ι`, and existential quantification `ex`, together with derived finite `Finset` conjunctions `iInfFinset`, reindexed disjunctions `iSupAlong`, iterated existential quantifiers `exFin` and `exs`, bound-variable relabeling `mapBound`, variable lifting `liftAt`, arity weakening `castLE`, and the semantic embedding `toBoundedFormulaInf` into `FirstOrder.Language.BoundedFormulaInf`.
2. **Semantics and forward homomorphism preservation**: realization `GeometricFormula.Realize`, `@[simp, grind =]` realization laws, `realize_toBoundedFormulaInf`, forward preservation along arbitrary `L`-homomorphisms `GeometricFormula.realize_hom`, and invariance under `L`-equivalences.
3. **Geometric sequents, theories, and axiomatizability**: universe-polymorphic `GeometricSequent`, `GeometricSequent.Realize`, `GeometricSequent.realize_equiv`, `GeometricTheory`, `GeometricTheory.Realize`, and `IsGeometricAxiomatizable`.
4. **Directed colimits of `L`-structures along arbitrary homomorphisms and preservation**: quotient colimit `HomDirectLimit` of a directed family `(M : I → Type w')` equipped with `L`-homomorphisms `f : ∀ i j : I, i ≤ j → M i →[L] M j` and Mathlib's `DirectedSystem M fun i j h ↦ f i j h` over nonempty directed preorders, canonical `L.Structure` via `FirstOrder.Language.Prestructure`, cocone homomorphisms `HomDirectLimit.cocone`, the finite-stage reflection theorem `GeometricFormula.realize_homDirectLimit_iff`, and colimit closure `GeometricTheory.realize_homDirectLimit` and `IsGeometricAxiomatizable.homDirectLimit`.
5. **Concrete witnesses in `FirstOrder.Language.group`**: countable geometric axiomatizability and directed-colimit closure of torsion-free abelian groups and torsion groups, contrasted with failure of directed-colimit closure (and non-axiomatizability) for bounded-exponent groups, finite groups (via `∏_{k < m} ZMod 2`), and cyclic groups (via `ℤ` under dyadic scaling).

**Main declarations**

- `FirstOrder.Language.GeometricFormula`, `FirstOrder.Language.GeometricFormula.iInfFinset`, `FirstOrder.Language.GeometricFormula.iSupAlong`, `FirstOrder.Language.GeometricFormula.exFin`, `FirstOrder.Language.GeometricFormula.liftAt`, `FirstOrder.Language.GeometricFormula.toBoundedFormulaInf`, `FirstOrder.Language.GeometricFormula.realize_toBoundedFormulaInf`, `FirstOrder.Language.GeometricFormula.realize_hom`.
- `FirstOrder.Language.GeometricSequent`, `FirstOrder.Language.GeometricSequent.Realize`, `FirstOrder.Language.GeometricSequent.realize_equiv`, `FirstOrder.Language.GeometricTheory`, `FirstOrder.Language.GeometricTheory.Realize`, `FirstOrder.Language.IsGeometricAxiomatizable`.
- `FirstOrder.Language.HomDirectLimit`, `FirstOrder.Language.HomDirectLimit.cocone`, `FirstOrder.Language.GeometricFormula.realize_homDirectLimit_iff`, `FirstOrder.Language.GeometricTheory.realize_homDirectLimit`, `FirstOrder.Language.IsGeometricAxiomatizable.homDirectLimit`, `FirstOrder.Language.IsGeometricAxiomatizable.homDirectLimit_small`.

**Literature-linked results**

- *theorem, close match* — Proves forward preservation of geometric formulas along homomorphisms, reflection and preservation of geometric formulas and theories in directed colimits, and closure of geometrically axiomatizable classes under directed colimits. (6 declarations; Johnstone 2002)
- *theorem, close match* — Demonstrates geometric axiomatizability for torsion-free abelian groups and torsion groups, and non-axiomatizability via directed colimit obstructions for bounded-exponent, finite, and cyclic groups. (5 declarations; Caramello 2018)

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant A Topos Theory Compendium*; [Makkai & Reyes 1977](https://doi.org/10.1007/bfb0066201), *First Order Categorical Logic*; [Caramello 2018](https://doi.org/10.1093/oso/9780198758914.001.0001), *Theories, Sites, Toposes*


### Weil Birational Group Chunk Theorem and Hrushovski Group Configuration Theorem

`PaperLib.ModelTheory.Geometric.HrushovskiGroupConfig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/HrushovskiGroupConfig.lean) · 37 public theorems · 10 definitions · 1,272 lines

Building on `PaperLib.ModelTheory.Geometric.HrushovskiGroupConfigCore1` (which develops finite pregeometry dimension `HasPregeomDim`, algebraic independence `IsAlgIndepOver`, abstract group configurations `GroupConfig` and `GroupConfig.IsMinimal`, generic partial bijections `GenericEquiv`, the germ group `GermEquiv`, and generic filters `irredGenericFilter` and `coClosedFilter`), this module develops:

1. **Weil Birational Group Chunk Theorem**: `WeilGroupChunk X ℱ`, its recovered subgroup `WeilGroupChunk.weilGroup ≤ GermEquiv ℱ`, universal property `WeilGroupChunk.existsUnique_liftHom`, uniqueness up to unique isomorphism `WeilGroupChunk.existsUnique_mulEquiv`, and `weil_birational_group_chunk`.
2. **Independence and Dimension in Abstract Group Configurations**: Dimension and algebraic independence theorems proved directly on `GroupConfig` from `HrushovskiGroupConfigCore1`: `GroupConfig.dim_ac`, `GroupConfig.dim_bc`, pairwise algebraic independence of the configuration lines, and independence of `x` from `(a, b)` over `B`.
3. **Hrushovski's Group Configuration Theorem and Pregeometry Realization**: Derivation of generic associativity from quadrangle compatibility and faithful germ action (`comp_assoc_eventually_of_germAction`, `hrushovski_group_configuration`), and pregeometry realizations (`hrushovski_group_config_interalgebraic`, `hrushovski_group_configuration_of_pregeometry`) deriving interalgebraicity, pairwise independence, minimal `GroupConfig cl B 1 1`, and the recovered acting group from pregeometry and Steinitz-exchange hypotheses.

**Public declarations** (extracted from source; the module docstring lists none)

`WeilGroupChunk`, `ofEventually`, `leftTranslation`, `leftTranslation_toFun`, `leftTranslation_invFun`, `embed`, `embed_injective`, `embed_mul_eventually`, `weilGroup`, `weilEmbed`, `coe_weilEmbed`, `weilEmbed_injective`, `weilEmbed_mul_eventually`, `closure_generic_eq_top`, `hom_ext_generic`, `existsUnique_liftHom`, `existsUnique_mulEquiv`, `weil_birational_group_chunk`, `hasPregeomDim_over_eq_of_add`, `isAlgIndepOver_of_dim_add`, `dim_ac`, `dim_bc`, `isAlgIndepOver_a_b`, `isAlgIndepOver_a_c`, `isAlgIndepOver_b_c`, `isAlgIndepOver_x_y`, `isAlgIndepOver_y_z`, `isAlgIndepOver_x_z`, `isAlgIndepOver_x_ab`, `isAlgIndepOver_x_a`, `isAlgIndepOver_x_b`, `isAlgIndepOver_a_x`, `IsMinimal.swapXY`, `comp_assoc_eventually_of_germAction`, `weilGroupChunkOfGermAction`, `actionGroup`, `actionEmbed`, `coe_actionEmbed`, `actionEmbed_injective`, `faithful_of_actParam` …

**Literature-linked results**

- *theorem, exact match* — Weil's birational group chunk theorem, dimension and algebraic independence properties of GroupConfig, generic associativity via faithful germ action, and pregeometry realizations of Hrushovski's group configuration theorem. (37 declarations; Pillay 1996)

**Sources**: [Pillay 1996](https://doi.org/10.1093/oso/9780198534372.001.0001), *Geometric Stability Theory*


### Pregeometry Dimension, Group Configurations, and Germ Groups

`PaperLib.ModelTheory.Geometric.HrushovskiGroupConfigCore1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/HrushovskiGroupConfigCore1.lean) · 43 public theorems · 16 definitions · 1,160 lines

This module develops foundational tools for geometric stability theory and generic group actions:

1. **Finite Pregeometry Dimension and Algebraic Independence**: Interalgebraicity (`IsInteralgebraic`), finite dimension (`HasPregeomDim`) with uniqueness and the addition formula, and algebraic independence (`IsAlgIndepOver`) with finite-dimensional symmetry.
2. **Abstract Group Configurations (Hrushovski Quadrangles)**: The structure `GroupConfig` and minimality predicate `GroupConfig.IsMinimal`, dimension identities, invariance under interalgebraicity (`GroupConfig.of_isInteralgebraic`), quadrangle involution symmetry (`GroupConfig.swapXY`), and the forward construction from an algebraic group action (`GroupConfig.of_groupAction`).
3. **Generic Partial Bijections and the Germ Group**: The structure `GenericEquiv ℱ` of `ℱ`-generic partial bijections and the quotient group `GermEquiv ℱ` modulo `ℱ`-almost-everywhere agreement.
4. **Generic Filters on Irreducible Spaces and Pregeometries**: The Zariski-open generic filter `irredGenericFilter` on an irreducible topological space and the co-closed filter `coClosedFilter` in a pregeometry, together with properness (`NeBot`) results.

**Public declarations** (extracted from source; the module docstring lists none)

`IsInteralgebraic`, `isInteralgebraic_refl`, `isInteralgebraic_symm`, `isInteralgebraic_trans`, `isInteralgebraic_iff_subset`, `HasPregeomDim`, `hasPregeomDim_empty`, `hasPregeomDim_zero_iff`, `HasPregeomDim.unique`, `HasPregeomDim.of_closure_eq`, `HasPregeomDim.of_isInteralgebraic`, `HasPregeomDim.add`, `HasPregeomDim.mono_base_le`, `IsAlgIndepOver`, `isAlgIndepOver_self_left`, `isAlgIndepOver_mono_left`, `isAlgIndepOver_mono_right`, `isAlgIndepOver_base_mono`, `isAlgIndepOver_trans`, `IsAlgIndepOver.dim_eq`, `IsAlgIndepOver.of_dim_eq`, `IsAlgIndepOver.symm_of_finiteDim`, `GroupConfig`, `GroupConfig.IsMinimal`, `GroupConfig.closure_all_eq_abx`, `GroupConfig.dim_all`, `GroupConfig.dim_abc`, `GroupConfig.of_isInteralgebraic`, `GroupConfig.swapXY`, `GroupConfig.of_groupAction`, `GenericEquiv`, `refl`, `symm`, `comp`, `setoid`, `GermEquiv`, `mk`, `irredGenericFilter`, `tendsto_irredGenericFilter_of_denseRange`, `coClosedFilter` …

**Literature-linked results**

- *theorem, exact match* — Textbook foundation module (HrushovskiGroupConfigCore1): Hrushovski Group Configuration Theorem in Pregeometries (1156 lines, 20 verified public declarations, standard Lean axioms only). (20 declarations; Pillay 1996)

**Sources**: [Pillay 1996](https://doi.org/10.1093/oso/9780198534372.001.0001), *Geometric Stability Theory*


### O-Minimal Structures, Definable Completeness, and Connectedness

`PaperLib.ModelTheory.Geometric.OMinimal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/OMinimal/Basic.lean) · 8 public theorems · 1 definitions · 268 lines

This module defines o-minimal first-order structures and establishes their fundamental one-dimensional consequences:

- The o-minimality typeclass (`FirstOrder.Language.IsOMinimal`), its characterizations (`FirstOrder.Language.isOMinimal_iff`, `FirstOrder.Language.isOMinimal_def`), and parameter-set monotonicity (`Set.Definable₁.isFiniteUnionOfPointsAndIntervals`).
- The infinite-interior dichotomy for unary definable sets (`FirstOrder.Language.infinite_iff_exists_Ioo_subset_of_definable₁`).
- Definable Dedekind completeness (`FirstOrder.Language.exists_isLUB_of_definable₁`, `FirstOrder.Language.exists_isGLB_of_definable₁`) and definable connectedness in the order topology (`FirstOrder.Language.not_exists_definable₁_open_partition_Icc`, `FirstOrder.Language.not_exists_definable₁_open_partition_univ`).

**Main declarations**

- `FirstOrder.Language.IsOMinimal`, `FirstOrder.Language.isOMinimal_iff`, `FirstOrder.Language.isOMinimal_def`, `Set.Definable₁.isFiniteUnionOfPointsAndIntervals`.
- `FirstOrder.Language.infinite_iff_exists_Ioo_subset_of_definable₁`.
- `FirstOrder.Language.exists_isLUB_of_definable₁`, `FirstOrder.Language.exists_isGLB_of_definable₁`.
- `FirstOrder.Language.not_exists_definable₁_open_partition_Icc`, `FirstOrder.Language.not_exists_definable₁_open_partition_univ`.

**Literature-linked results**

- *theorem, exact match* — Proves the infinite-interior dichotomy, definable Dedekind completeness (existence of suprema and infima for bounded nonempty unary definable sets), and definable connectedness of closed intervals and the ambient carrier. (6 declarations; van den Dries 1998)

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*


### Quantifier Elimination and O-Minimality for Dense Linear Orders

`PaperLib.ModelTheory.Geometric.OMinimal.DenseLinearOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/OMinimal/DenseLinearOrder.lean) · 15 public theorems · 11 definitions · 678 lines

This module establishes Fourier–Motzkin quantifier elimination and o-minimality for dense linear orders without endpoints, together with explicit positive and negative witnesses:

- Basic coordinate and parameter order loci (`FirstOrder.Language.basicOrderLoci`), Fourier–Motzkin quantifier elimination (`FirstOrder.Language.mem_generateSetAlgebra_basicOrderLoci_of_definable`, `FirstOrder.Language.mem_generateSetAlgebra_basicOrderLoci_fin_of_definable`), and o-minimality of dense linear orders without endpoints (`FirstOrder.Language.instIsOMinimalOrder`, `FirstOrder.Language.isOMinimal_rat_order`).
- Failure of o-minimality for `(ℚ, ≤, ℤ)` (`FirstOrder.Language.OrderUnaryPredRel`, `FirstOrder.Language.orderWithUnaryPred`, `FirstOrder.Language.ratOrderIntPredStructure`, `FirstOrder.Language.not_isFiniteUnionOfPointsAndIntervals_range_intCast_rat`, `FirstOrder.Language.not_isOMinimal_ratOrderIntPred`).
- Nontrivial positive and negative witnesses for `FirstOrder.Language.IsOMinimal`, `Set.IsOpenIntervalOrRay`, and `Set.IsFiniteUnionOfPointsAndIntervals`.

**Main declarations**

- `FirstOrder.Language.basicOrderLoci`, `FirstOrder.Language.mem_generateSetAlgebra_basicOrderLoci_of_definable`, `FirstOrder.Language.mem_generateSetAlgebra_basicOrderLoci_fin_of_definable`.
- `FirstOrder.Language.instIsOMinimalOrder`, `FirstOrder.Language.isOMinimal_rat_order`, `FirstOrder.Language.not_isOMinimal_ratOrderIntPred`.
- `FirstOrder.Language.exists_nontrivial_isOMinimal`, `FirstOrder.Language.exists_nontrivial_not_isOMinimal`.
- `Set.exists_nontrivial_isOpenIntervalOrRay`, `Set.exists_nontrivial_not_isOpenIntervalOrRay`, `Set.exists_nontrivial_isFiniteUnionOfPointsAndIntervals`, `Set.exists_nontrivial_not_isFiniteUnionOfPointsAndIntervals`.

**Literature-linked results**

- *theorem, exact match* — Proves quantifier elimination for dense linear orders without endpoints in the pure language of order and deduces that every dense linear order without endpoints, in particular (ℚ, ≤), is o-minimal. (4 declarations; Pillay & Steinhorn 1986)
- *theorem, close match* — Proves that expanding (ℚ, ≤) by a unary predicate for ℤ destroys o-minimality because ℤ ⊆ ℚ is not a finite union of points and open intervals. (2 declarations; van den Dries 1998)

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*


### Open-Interval Boolean Algebra and Ray Dichotomy

`PaperLib.ModelTheory.Geometric.OMinimal.IntervalAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/OMinimal/IntervalAlgebra.lean) · 43 public theorems · 2 definitions · 561 lines

This module develops the order-theoretic foundation of o-minimality on linear orders:

- Open intervals and rays (`Set.IsOpenIntervalOrRay`) and finite unions of points and open intervals (`Set.IsFiniteUnionOfPointsAndIntervals`).
- Closure of finite unions of points and open intervals under all order intervals, finite unions, intersections, complements, and set differences (`Set.isSetAlgebra_isFiniteUnionOfPointsAndIntervals`), plus invariance under order isomorphisms (`OrderIso.isFiniteUnionOfPointsAndIntervals_image_iff`, `OrderIso.isFiniteUnionOfPointsAndIntervals_preimage_iff`) and order duality (`Set.isFiniteUnionOfPointsAndIntervals_preimage_ofDual_iff`).
- Upward- and downward-closed ray characterizations and the infinite-interior dichotomy in dense linear orders (`Set.IsFiniteUnionOfPointsAndIntervals.exists_Ici_or_Ioi_of_isUpperSet`, `Set.IsFiniteUnionOfPointsAndIntervals.exists_Iic_or_Iio_of_isLowerSet`, `Set.IsFiniteUnionOfPointsAndIntervals.infinite_iff_exists_Ioo_subset`).

**Main declarations**

- `Set.IsOpenIntervalOrRay`, `Set.IsFiniteUnionOfPointsAndIntervals`, `Set.isSetAlgebra_isFiniteUnionOfPointsAndIntervals`.
- `OrderIso.isFiniteUnionOfPointsAndIntervals_image_iff`, `OrderIso.isFiniteUnionOfPointsAndIntervals_preimage_iff`.
- `Set.IsFiniteUnionOfPointsAndIntervals.exists_Ici_or_Ioi_of_isUpperSet`, `Set.IsFiniteUnionOfPointsAndIntervals.exists_Iic_or_Iio_of_isLowerSet`, `Set.IsFiniteUnionOfPointsAndIntervals.infinite_iff_exists_Ioo_subset`.

**Literature-linked results**

- *theorem, close match* — Proves that finite unions of points and open intervals form a Boolean algebra of sets invariant under order isomorphisms and order duality, together with upper/lower-set ray characterizations and the infinite-interior dichotomy in dense linear orders. (6 declarations; van den Dries 1998)

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Knight, Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833698-1), *Definable Sets in Ordered Structures. II*


### Khovanskii Systems and Exponential Algebraicity in Exponential Fields

`PaperLib.ModelTheory.Geometric.Predimension.ExpAlgebraic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/Predimension/ExpAlgebraic.lean) · 50 public theorems · 8 definitions · 676 lines

Develops Khovanskii systems and exponentially algebraic elements for characteristic-zero fields $F$ equipped with $E : \mathrm{AddChar}\,F\,F$ (Macintyre 1991; Wilkie 1996; Kirby 2010): formal Khovanskii derivatives and Jacobians, block extensions, the intermediate field `E.expAlgSubfield` and its exponential/logarithmic/algebraic closure, vanishing of exponential derivations, and trivial-character degeneracy versus countability on $(\mathbb{R}, \exp)$.

**Main declarations**

- `AddChar.expEvalTuple`, `AddChar.khovanskiiDerivPoly`, `AddChar.khovanskiiJacobian`, `AddChar.IsKhovanskiiSystem`, `AddChar.IsExpAlgebraic`, `AddChar.expAlgSubfield`.
- `AddChar.IsKhovanskiiSystem.snoc`, `AddChar.IsKhovanskiiSystem.addCases`, `AddChar.isExpAlgebraic_of_isAlgebraic_expAlgSubfield`, `AddChar.instIsAlgClosedExpAlgSubfield`.
- `AddChar.IsExpDerivation`, `AddChar.IsExpDerivation.map_eq_zero_of_isExpAlgebraic`, `AddChar.expAlgSubfield_oneAddChar`, `AddChar.countable_expAlgSubfield_realExpAddChar`.

**Literature-linked results**

- *theorem, exact match* — Proves block-triangular and block-diagonal closure of Khovanskii systems, exponential/logarithmic/relative algebraic closure of the exponentially algebraic subfield, vanishing of every exponential derivation on exponentially algebraic elements, and countability of the exponentially algebraic reals. (11 declarations; Kirby 2010)

**Sources**: [Kirby 2010](https://doi.org/10.1112/blms/bdq044), *Exponential algebraicity in exponential fields*; [Wilkie 1996](https://doi.org/10.1090/s0894-0347-96-00216-0), *Model completeness results for expansions of the ordered field of real numbers by restricted Pfaffian functions and the exponential function*; [Macintyre 1991](https://doi.org/10.1016/0168-0072(91)90017-g), *Schanuel's conjecture and free exponential rings*


### Ordered Exponential Maps, Convexity, Growth Bounds, and Root Divisibility

`PaperLib.ModelTheory.Geometric.Predimension.OrderedExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/Predimension/OrderedExp.lean) · 27 public theorems · 4 definitions · 347 lines

This module develops the algebraic and order-theoretic foundations of tangent-bounded additive characters and ordered exponential maps on linearly ordered fields:

- Nonvanishing and strict positivity of additive characters on ordered fields (`AddChar.apply_ne_zero`, `AddChar.apply_pos`).
- Tangent-bounded additive characters (`AddChar.IsTangentBounded`) and ordered exponential maps (`AddChar.IsOrderedExp`), strict tangent inequality (`AddChar.IsTangentBounded.one_add_lt`), strict monotonicity, injectivity, strict convexity (`AddChar.IsTangentBounded.strictConvex`), and explicit super-polynomial power growth bounds (`AddChar.IsTangentBounded.pow_div_lt`, `AddChar.IsTangentBounded.mul_pow_lt`).
- Exact image characterization (`AddChar.IsOrderedExp.range_eq_Ioi`), the induced order isomorphism onto $(0, \infty)$ (`AddChar.orderedExpIso`), multiplicative root divisibility (`AddChar.IsOrderedExp.exists_pos_pow_eq`), and concrete positive and negative separation witnesses on $\mathbb{R}$ and $\mathbb{Q}$ (`AddChar.realExpAddChar`, `AddChar.isOrderedExp_realExpAddChar`, `AddChar.not_isTangentBounded_one`, `AddChar.not_exists_isOrderedExp_rat`).

**Main declarations**

- `AddChar.IsTangentBounded`, `AddChar.IsOrderedExp`: tangent-bounded additive characters and ordered exponential homomorphisms on linearly ordered fields.
- `AddChar.IsTangentBounded.strictMono`, `AddChar.IsTangentBounded.strictConvex`, `AddChar.IsTangentBounded.pow_div_lt`, `AddChar.IsTangentBounded.mul_pow_lt`: monotonicity, strict convexity, and super-polynomial domination.
- `AddChar.orderedExpIso`, `AddChar.IsOrderedExp.exists_pos_pow_eq`: order isomorphism $K \simeq_o (0, \infty)$ and multiplicative root divisibility.
- `AddChar.realExpAddChar`, `AddChar.isOrderedExp_realExpAddChar`, `AddChar.not_exists_isOrderedExp_rat`: concrete witnesses on $\mathbb{R}$ and obstruction on $\mathbb{Q}$.

**Literature-linked results**

- *theorem, close match* — Proves positivity, strict tangent inequality, strict monotonicity, strict convexity, super-polynomial growth bounds, exact range (0, ∞), multiplicative root divisibility, and nonexistence of an ordered exponential map on ℚ. (10 declarations; van den Dries 1984)

**Sources**: [van den Dries 1984](https://doi.org/10.2140/pjm.1984.113.51), *Exponential rings, exponential polynomials and exponential functions*; [Ressayre 1993](https://doi.org/10.1093/oso/9780198536901.003.0013), *Integer Parts of Real Closed Exponential Fields*


### Self-Sufficient Hulls, Finitely Generated Submodule Lattices, and Transcendence Submodularity

`PaperLib.ModelTheory.Geometric.Predimension.SelfSufficient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/Predimension/SelfSufficient.lean) · 23 public theorems · 4 definitions · 448 lines

This module develops abstract Hrushovski self-sufficient hulls for submodular predimensions, the lattice and finite-dimension infrastructure on finitely generated submodules, and submodularity of transcendence degree across field composita and intersections:

- Self-sufficient elements (`TauCeti.IsSelfSufficient`) for predimensions on preorders and submodular functions on lattices, meet stability (`TauCeti.IsSelfSufficient.inf`), unique least minimizers (`TauCeti.IsSubmodular.existsUnique_isLeast_isMinOn_Ici`), and Hrushovski's canonical self-sufficient hull and closure operator (`TauCeti.IsSubmodular.selfSufficientHull`, `TauCeti.IsSubmodular.selfSufficientClosure`) on lattices with well-founded strict order.
- Lattice structure on `{P : Submodule R M // P.FG}` over commutative Noetherian rings (`Submodule.instOrderBotSubtypeFG`, `Submodule.instSemilatticeInfSubtypeFG`, `Submodule.instLatticeSubtypeFG`), natural-number finite dimension (`Submodule.fgDimNat`), well-foundedness of strict inclusion (`Submodule.instWellFoundedLTSubtypeFG`), and Grassmann modularity (`Submodule.fgDimNat_sup_add_inf`).
- Submodularity of transcendence degree across field composita and intersections (`IntermediateField.trdeg_sup_add_trdeg_inf_le`).

**Main declarations**

- `TauCeti.IsSelfSufficient`, `TauCeti.IsSelfSufficient.inf`, `TauCeti.IsSubmodular.selfSufficientHull`, `TauCeti.IsSubmodular.selfSufficientClosure`: self-sufficient elements and Hrushovski's canonical hull closure operator for nonnegative integer-valued submodular predimensions.
- `Submodule.instOrderBotSubtypeFG`, `Submodule.instSemilatticeInfSubtypeFG`, `Submodule.instLatticeSubtypeFG`, `Submodule.instWellFoundedLTSubtypeFG`, `Submodule.fgDimNat`, `Submodule.fgDimNat_sup_add_inf`: well-founded lattice structure and modular $\mathbb{N}$-valued dimension on `{P : Submodule k V // P.FG}`.
- `IntermediateField.trdeg_sup_add_trdeg_inf_le`: submodularity of transcendence degree on `IntermediateField k M`.

**Literature-linked results**

- *theorem, exact match* — Proves meet stability of self-sufficiency under submodular predimensions, existence and uniqueness of the least minimizer above any element, and characterization of self-sufficient elements as closed points of the hull closure operator. (5 declarations; Hrushovski 1993)
- *theorem, close match* — Proves Grassmann modularity for finitely generated subspaces and submodularity of transcendence degree across field composita and intersections. (2 declarations; Zilber 2004)

**Sources**: [Hrushovski 1993](https://doi.org/10.1016/0168-0072(93)90171-9), *A new strongly minimal set*; [Zilber 2004](https://doi.org/10.1016/j.apal.2004.07.001), *Pseudo-exponentiation on algebraically closed fields of characteristic zero*


### Zilber Exponential Predimension, Schanuel Closures, and Free Exponential Witnesses

`PaperLib.ModelTheory.Geometric.Predimension.Zilber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Geometric/Predimension/Zilber.lean) · 31 public theorems · 10 definitions · 665 lines

This module develops Zilber's exponential predimension on finitely generated $\mathbb{Q}$-subspaces of characteristic-zero fields equipped with an additive character $E : F \to F$, Schanuel's inequality and its induced self-sufficient hull closure operator, and concrete negative and positive separation witnesses:

- The generated exponential field `AddChar.expField` ($\mathbb{Q}(A, E(A))$), its monotonicity, compositum identity (`AddChar.expField_sup`), intersection inclusion (`AddChar.expField_inf_le`), and transcendence-degree finiteness bound (`AddChar.trdeg_expField_le`, `AddChar.trdeg_expField_lt_aleph0`).
- Natural-number exponential transcendence degree (`AddChar.expTrdegNat`), its submodularity (`AddChar.expTrdegNat_sup_add_inf_le`), Zilber's exponential predimension (`AddChar.zilberPredim`), and its submodularity (`AddChar.isSubmodular_zilberPredim`).
- Schanuel's inequality predicate (`AddChar.IsSchanuelExp`) and the canonical Zilber--Schanuel self-sufficient closure operator (`AddChar.schanuelClosure`).
- Concrete separation witnesses: failure of Schanuel's inequality and $\bot$-self-sufficiency for the trivial character on $\mathbb{Q}$ (`AddChar.not_isSchanuelExp_one_rat`, `AddChar.not_isSelfSufficient_zilberPredim_one_bot`, `AddChar.isSelfSufficient_zilberPredim_one_top`), and an unconditional positive `[Nontrivial]` Schanuel exponential witness (`AddChar.FreeExpField`, `AddChar.freeSchanuelExp`, `AddChar.isSchanuelExp_freeSchanuelExp`).

**Main declarations**

- `AddChar.expField`, `AddChar.expTrdegNat`, `AddChar.zilberPredim`, `AddChar.isSubmodular_zilberPredim`: Zilber's exponential predimension and its submodularity.
- `AddChar.IsSchanuelExp`, `AddChar.schanuelClosure`: Schanuel's inequality and its induced Hrushovski self-sufficient closure operator.
- `AddChar.not_isSchanuelExp_one_rat`, `AddChar.FreeExpGroup`, `AddChar.FreeExpRing`, `AddChar.FreeExpField`, `AddChar.freeExpLinearEmb`, `AddChar.freeSchanuelExp`, `AddChar.isSchanuelExp_freeSchanuelExp`: negative and positive Schanuel witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves compositum and intersection laws for ℚ(A, E(A)), the bound trdeg ≤ 2 dim A, submodularity of exponential transcendence degree and Zilber's predimension, and self-sufficiency properties of the Zilber–Schanuel closure operator. (7 declarations; Zilber 2004)
- *theorem, close match* — Constructs a nontrivial free exponential field witness satisfying Schanuel's inequality unconditionally, contrasted with the trivial-character failure on ℚ. (2 declarations; Macintyre 1991)

**Sources**: [Zilber 2004](https://doi.org/10.1016/j.apal.2004.07.001), *Pseudo-exponentiation on algebraically closed fields of characteristic zero*; [Ax 1971](https://doi.org/10.2307/1970774), *On Schanuel's Conjectures*; [Macintyre 1991](https://doi.org/10.1016/0168-0072(91)90017-g), *Schanuel's conjecture and free exponential rings*


