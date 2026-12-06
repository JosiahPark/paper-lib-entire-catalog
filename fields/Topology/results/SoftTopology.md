# Soft Topology

Area `PaperLib.Topology.SoftTopology` of DeepMind's PaperLib: 9 modules, 745 public theorems, 106 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 109 | Soft Sets and Soft Topological Spaces |
| `Compact` | 55 | Soft Compactness and Maximal Soft Compact Topologies |
| `Connected` | 59 | Soft Connectedness and Maximal Connected Soft Topologies |
| `Defs` | 151 | Soft Points, Complete Boolean Algebra of Soft Sets, and Soft Topologies |
| `Generation` | 44 | Generating Soft Topologies from Crisp Topologies |
| `Maps` | 117 | Soft Functions, Continuity, Open Maps, and Homeomorphisms |
| `PointSeparation` | 65 | Soft Separation Axioms, Stability, Submaximality, and Maximal Soft Topologies |
| `Separation` | 25 | Soft Separation Axioms |
| `Subspace` | 120 | Soft Subspaces and Relative Soft Topologies |

### Soft Sets and Soft Topological Spaces

`PaperLib.Topology.SoftTopology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SoftTopology/Basic.lean) · 109 public theorems · 18 definitions · 878 lines

This module develops the foundational theory of Molodtsov soft sets over a universe $X$ with parameter set $E$ and Shabir–Naz soft topological spaces:

1. **Soft sets (`SoftSet`)**: parameter-indexed set families $F : E \to \mathcal{P}(X)$, soft points (`SoftSet.point`), soft membership (`x ∈ F` iff $x \in F(e)$ for all $e \in E$), soft inclusion (`F ⊆ G`), set-algebraic operations (`∅`, `SoftSet.univ`, `SoftSet.const`, `ᶜ`, `∪`, `∩`, `SoftSet.sUnion`, `SoftSet.iUnion`, `SoftSet.sInter`, `SoftSet.iInter`), and single-slice soft sets (`SoftSet.singleAt` and `SoftSet.coSingleAt`).
2. **Soft topological spaces (`SoftTopologicalSpace`)**: collections of soft open sets closed under `∅`, `SoftSet.univ`, binary intersections, and arbitrary unions; soft closed sets (`SoftTopologicalSpace.IsSoftClosed`); coarseness/fineness order (`τ₁ ⊆ τ₂`); the indiscrete and discrete soft topologies (`SoftTopologicalSpace.indiscrete`, `SoftTopologicalSpace.discrete`); generated soft topologies (`SoftTopologicalSpace.generateFrom`) and soft bases (`SoftTopologicalSpace.IsSoftBase`).
3. **Parameterized crisp topologies (`SoftTopologicalSpace.crispTopology`)**: the Shabir–Naz parameterized topology $\tau_e = \{F(e) \mid F \in \tau\}$ on $X$, its open/closed characterizations, order reversal under refinement, and concrete separation/witness results on `Bool`.

**Main declarations**

- `SoftSet`, `SoftSet.coe_mk`, `SoftSet.ext`, `SoftSet.ext_iff`.
- `SoftSet.mem_def`, `SoftSet.mem_iff`, `SoftSet.notMem_iff`, `SoftSet.point`, `SoftSet.point_apply`.
- `SoftSet.subset_def`, `SoftSet.subset_refl`, `SoftSet.subset_trans`, `SoftSet.subset_antisymm`, `SoftSet.subset_antisymm_iff`, `SoftSet.empty_apply`, `SoftSet.univ`, `SoftSet.univ_apply`, `SoftSet.const`, `SoftSet.const_apply`, `SoftSet.const_injective`, `SoftSet.compl_apply`, `SoftSet.union_apply`, `SoftSet.inter_apply`, `SoftSet.sUnion`, `SoftSet.iUnion`, `SoftSet.sInter`, `SoftSet.iInter`.
- `SoftSet.singleAt`, `SoftSet.coSingleAt`, `SoftSet.singleAt_self`, `SoftSet.singleAt_ne`, `SoftSet.coSingleAt_self`, `SoftSet.coSingleAt_ne`, `SoftSet.compl_singleAt`, `SoftSet.compl_coSingleAt`, `SoftSet.mem_coSingleAt_iff`, `SoftSet.singleAt_inter_coSingleAt_eq_empty`.
- `SoftTopologicalSpace`, `SoftTopologicalSpace.ext_iff_isSoftOpen`, `SoftTopologicalSpace.IsSoftClosed`, `SoftTopologicalSpace.isSoftClosed_compl_iff`, `SoftTopologicalSpace.isSoftOpen_compl_iff`, `SoftTopologicalSpace.isSoftOpen_iUnion`, `SoftTopologicalSpace.isSoftOpen_sInter_of_finite`, `SoftTopologicalSpace.isSoftOpen_sInter_finset`, `SoftTopologicalSpace.subset_def`, `SoftTopologicalSpace.indiscrete`, `SoftTopologicalSpace.discrete`.
- `SoftTopologicalSpace.GenerateSoftOpen`, `SoftTopologicalSpace.generateFrom`, `SoftTopologicalSpace.generateFrom_subset_iff`, `SoftTopologicalSpace.isSoftOpen_generateFrom_iff_forall`, `SoftTopologicalSpace.IsSoftBase`, `SoftTopologicalSpace.generateFrom_eq_of_isSoftBase`.
- `SoftTopologicalSpace.crispTopology`, `SoftTopologicalSpace.isOpen_crispTopology_iff`, `SoftTopologicalSpace.isClosed_crispTopology_iff`, `SoftTopologicalSpace.crispTopology_mono`, `SoftTopologicalSpace.indiscrete_ne_discrete_bool`, `SoftTopologicalSpace.crispTopology_discrete_bool_true`.

**Literature-linked results**

- *theorem, exact match* — Closure of soft open sets under finite intersections, characterization of soft bases via generated soft topologies, and openness in the e-th induced crisp topology. (3 declarations; Shabir & Naz 2011; Alcantud 2020)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Molodtsov 1999](https://doi.org/10.1016/s0898-1221(99)00056-5), *Soft set theory—First results*; [Shabir & Naz 2011](https://doi.org/10.1016/j.camwa.2011.02.006), *On soft topological spaces*; [Alcantud 2020](https://doi.org/10.3390/math8050672), *Soft Open Bases and a Novel Construction of Soft Topologies from Bases for Topologies*


### Soft Compactness and Maximal Soft Compact Topologies

`PaperLib.Topology.SoftTopology.Compact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SoftTopology/Compact.lean) · 55 public theorems · 5 definitions · 666 lines

This module develops soft compactness (`SoftTopology.IsCompactSet`, `SoftTopology.IsCompact`) and maximal compact soft topologies (`SoftTopology.IsMaximalCompact`) over arbitrary base and parameter types `Z : Type u` and `E : Type v`, proved entirely under standard Lean axioms.

**Main declarations**

- `SoftTopology.IsCompactSet`, `SoftTopology.IsCompact`, `SoftTopology.IsMaximalCompact`, `SoftTopology.isCompactSet_iff_isCompact_toPointSet`, `SoftTopology.isCompact_iff_compactSpace`, `SoftTopology.isMaximalCompact_iff_toTopologicalSpace`, `SoftMap.IsHomeomorph.isCompact_iff`, `SoftMap.IsHomeomorph.isMaximalCompact_iff`: soft compactness, maximal soft compactness, crisp equivalences on `SoftPoint Z E`, and homeomorphism invariance.
- `SoftTopology.IsCompactSet.anti`, `SoftTopology.IsCompact.anti`, `SoftTopology.isCompactSet_bot`, `SoftTopology.isCompactSet_point`, `SoftTopology.IsCompactSet.sup`, `SoftTopology.IsCompact.isCompactSet_of_isClosed`, `SoftTopology.isCompact_indiscrete`, `SoftTopology.isCompact_discrete_iff`, `SoftTopology.IsCompactSet.image`, `SoftTopology.simpleExtension_isCompact_iff`: permanence properties and simple-extension compactness criterion.
- `SoftTopology.IsMaximalCompact.isClosed_of_isCompactSet`, `SoftTopology.IsMaximalCompact.isCompactSet_iff_isClosed`, `SoftTopology.isMaximalCompact_iff_isCompactSet_iff_isClosed`, `SoftTopology.IsMaximalCompact.isT1`, `SoftTopology.IsMaximalCompact.isOpenMap_of_isContinuous_bijective`, `SoftTopology.IsMaximalCompact.isHomeomorph_of_isContinuous_bijective`, `SoftTopology.isMaximalCompact_iff_isContinuous_bijective_isOpenMap`, `SoftTopology.isMaximalCompact_iff_isContinuous_bijective_isHomeomorph`, `SoftTopology.isMaximalCompact_tfae`, `SoftTopology.IsT2.isClosed_of_isCompactSet`, `SoftTopology.IsStable.isClosed_of_isCompactSet_of_isT2`, `SoftTopology.isMaximalCompact_of_isCompact_isT2`, `SoftTopology.isMaximalCompact_of_isStable_isCompact_isT2`: characterizations and separation properties of maximal compact soft topologies.
- `SoftTopology.alexandroff`, `SoftTopology.isOpen_alexandroff_iff`, `SoftTopology.isCompact_alexandroff`, `SoftTopology.isT2_alexandroff`, `SoftTopology.isMaximalCompact_alexandroff`, `SoftTopology.cofinite`, `SoftTopology.isCompact_cofinite`, `SoftTopology.isT1_cofinite`, `SoftTopology.not_isMaximalCompact_cofinite_nat_unit`, `SoftTopology.not_isCompact_discrete_nat_unit`, `SoftTopology.vacuous_continuous_bijective_discrete_nat_unit`: Alexandroff and cofinite soft topologies and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Point-set correspondence for soft compactness, closed-subset and soft-continuous image permanence, simple-extension characterization, and maximal soft compactness theorems. (6 declarations; Aygünoğlu & Aygün 2011; Hussain & Ahmad 2011; Smythe & Wilkins 1963)

**Sources**: Engelking 1989, *General Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Aygünoğlu & Aygün 2011](https://doi.org/10.1007/s00521-011-0722-3), *Some notes on soft topological spaces*; [Hussain & Ahmad 2011](https://doi.org/10.1016/j.camwa.2011.09.051), *Some properties of soft topological spaces*; [El-Shafei, Abo-Elhamayel & Al-shami 2018](https://doi.org/10.2298/fil1813755e), *Partial soft separation axioms and soft compact spaces*; [Smythe & Wilkins 1963](https://doi.org/10.1017/s1446788700027907), *Minimal Hausdorff and maximal compact spaces*


### Soft Connectedness and Maximal Connected Soft Topologies

`PaperLib.Topology.SoftTopology.Connected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SoftTopology/Connected.lean) · 59 public theorems · 7 definitions · 695 lines

Soft connectedness (`SoftTopology.IsConnected`, `SoftSubtopology.IsConnected`, `SoftTopology.IsConnectedSet`) and maximal connected soft topologies (`SoftTopology.IsMaximalConnected`, `SoftSubtopology.IsMaximalConnected`) over an arbitrary base type `Z : Type u` and parameter type `E : Type v`.

**Main declarations**

- `SoftTopology.IsConnected`, `SoftTopology.isConnected_def`, `SoftTopology.isConnected_iff`, `SoftTopology.isConnected_iff_connectedSpace`, `SoftTopology.IsConnected.anti`, `SoftTopology.isConnected_indiscrete`, `SoftMap.IsHomeomorph.isConnected_iff`: soft connectedness and its crisp topology bridge.
- `SoftTopology.IsConnectedSet`, `SoftTopology.isConnectedSet_def`, `SoftTopology.isConnectedSet_iff`, `SoftTopology.isConnectedSet_iff_isConnected_toPointSet`, `SoftTopology.IsConnectedSet.closure`, `SoftTopology.simpleExtension_isConnected_of_isDense`: soft connected subsets, closure preservation, and dense simple extensions.
- `SoftTopology.IsMaximalConnected`, `SoftTopology.isMaximalConnected_def`, `SoftTopology.isMaximalConnected_iff`, `SoftTopology.isMaximalConnected_iff_toTopologicalSpace`, `SoftTopology.IsMaximalConnected.isSubmaximal`, `SoftTopology.IsMaximalConnected.isT0`, `SoftTopology.IsMaximalConnected.isOpen_or_isOpen_compl_of_isConnectedSet`, `SoftTopology.IsMaximalConnected.subspace_of_isOpen`, `SoftTopology.IsMaximalConnected.subspace_of_isClosed`, `SoftTopology.IsMaximalConnected.subspace`: maximal connected soft topologies and subspaces.
- `SoftTopology.particularPoint`, `SoftTopology.isOpen_particularPoint_iff`, `SoftTopology.isMaximalConnected_particularPoint`, `SoftTopology.excludedPoint`, `SoftTopology.isOpen_excludedPoint_iff`, `SoftTopology.isMaximalConnected_excludedPoint`, `SoftTopology.not_isMaximalConnected_fin3_unit`: concrete maximal connected soft topologies and sharpness counterexample on `(Fin 3, Unit)`.
- `SoftSubtopology.IsConnected`, `SoftSubtopology.isConnected_def`, `SoftSubtopology.isConnected_iff`, `SoftSubtopology.isConnected_iff_connectedSpace`, `SoftSubtopology.simpleExtension_isConnected_of_isDense`, `SoftSubtopology.IsMaximalConnected`, `SoftSubtopology.isMaximalConnected_def`, `SoftSubtopology.isMaximalConnected_iff`, `SoftSubtopology.isMaximalConnected_iff_toTopologicalSpace`, `SoftSubtopology.IsMaximalConnected.isSubmaximal`: soft connectedness and maximal connectedness for soft subtopologies.

**Literature-linked results**

- *theorem, close match* — Equivalence of soft connectedness with connectedness of the soft point space, closure preservation, dense simple-extension connectedness, and soft Thomas-style maximal connectedness theorems. (6 declarations; Hussain & Ahmad 2011; Thomas 1968)

**Sources**: Engelking 1989, *General Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Hussain & Ahmad 2011](https://doi.org/10.1016/j.camwa.2011.09.051), *Some properties of soft topological spaces*; [Shabir & Naz 2011](https://doi.org/10.1016/j.camwa.2011.02.006), *On soft topological spaces*; [Thomas 1968](https://doi.org/10.1017/s1446788700006510), *Maximal connected topologies*


### Soft Points, Complete Boolean Algebra of Soft Sets, and Soft Topologies

`PaperLib.Topology.SoftTopology.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SoftTopology/Defs.lean) · 151 public theorems · 26 definitions · 1,090 lines

Foundational definitions and lattice-theoretic API for soft points, Molodtsov's soft sets, and Shabir--Naz soft topologies over an arbitrary base type `Z : Type u` and parameter type `E : Type v`, extending `PaperLib.Topology.SoftTopology.Basic`.

**Main declarations**

- `SoftPoint`, `SoftPoint.equivProd`, `SoftPoint.equivProdSwap`: soft points over `(Z, E)` and their product equivalences.
- `SoftSet.instCompleteBooleanAlgebra`, `SoftSet.singlePoint`, `SoftSet.IsStable`, `SoftSet.toPointSet`, `SoftSet.ofPointSet`, `SoftSet.orderIsoSet`: complete Boolean algebra structure on `SoftSet Z E`, singleton soft points, stable soft sets, and the order isomorphism with `Set (SoftPoint Z E)`.
- `SoftTopology`, `SoftTopology.instCompleteLattice`, `SoftTopology.indiscrete`, `SoftTopology.discrete`, `SoftTopology.generateFrom`, `SoftTopology.join_eq_generateFrom_inter`, `SoftTopology.toTopologicalSpace`, `SoftTopology.ofTopologicalSpace`, `SoftTopology.orderIsoTopologicalSpaceDual`, `SoftTopology.equivSoftTopologicalSpace`: soft topologies, complete lattice of soft topologies, generated topologies, joins via meets, and correspondence with crisp topologies and `SoftTopologicalSpace`.
- `SoftTopology.IsClosed`, `SoftTopology.interior`, `SoftTopology.closure`, `SoftTopology.IsDense`, `SoftTopology.IsBase`, `SoftTopology.simpleExtension`, `SoftTopology.sliceTopology`: soft closed sets, interior, closure, density, bases, simple extensions, and slice crisp topologies.

**Literature-linked results**

- *theorem, close match* — Canonical lattice isomorphism between soft topologies on (Z, E) and ordinary topologies on Z × E intertwining soft interior, soft closure, soft bases, and simple extensions. (5 declarations; Shabir & Naz 2011; Alcantud 2021)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Molodtsov 1999](https://doi.org/10.1016/s0898-1221(99)00056-5), *Soft set theory—First results*; [Shabir & Naz 2011](https://doi.org/10.1016/j.camwa.2011.02.006), *On soft topological spaces*; [Alcantud 2021](https://doi.org/10.3390/math9141656), *An Operational Characterization of Soft Topologies by Crisp Topologies*


### Generating Soft Topologies from Crisp Topologies

`PaperLib.Topology.SoftTopology.Generation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SoftTopology/Generation.lean) · 44 public theorems · 5 definitions · 651 lines

This module develops the Terepeta–Alcantud constructions for generating Shabir–Naz soft topologies on `X` with parameter set `E` from crisp topologies on `X`, together with the associated soft topology of a given soft topological space:

1. **Formula 1 (`SoftTopologicalSpace.formula1`, `SoftTopologicalSpace.constFormula1`)**: given a parameter-indexed family of crisp topologies `τ : E → TopologicalSpace X`, a soft set `F` is soft open iff `F e` is `τ e`-open for every `e : E`. Its parameterized crisp topologies recover `τ`, its order reverses refinement of crisp topologies (finer crisp topologies yield finer soft topologies), and constant families yield `SoftTopologicalSpace.constFormula1`.
2. **Formula 2 (`SoftTopologicalSpace.formula2`)**: the single-set soft topology generated by a crisp topology `τ : TopologicalSpace X`, whose soft open sets are the constant soft sets `SoftSet.const U` with `U` open in `τ`. It embeds into `SoftTopologicalSpace.constFormula1 τ` and recovers `τ` as every parameterized crisp topology.
3. **Alcantud's Formula 1 basis (`SoftTopologicalSpace.formula1Base`)**: given crisp bases `β : E → Set (Set X)` for `τ`, the collection of soft sets `F` with `F e ∈ β e ∨ F e = ∅` for all `e : E` forms a soft base generating `SoftTopologicalSpace.formula1 τ`.
4. **Associated soft topology (`SoftTopologicalSpace.associated`)**: applying Formula 1 to the parameterized crisp topologies `τ.crispTopology` yields the finest soft topology sharing the same crisp slices as `τ`. Concrete witnesses on `Bool` distinguish Formula 2 from constant Formula 1 and identify the discrete case.

**Main declarations**

- `SoftTopologicalSpace.formula1`, `SoftTopologicalSpace.formula1_def`, `SoftTopologicalSpace.isSoftOpen_formula1_iff`, `SoftTopologicalSpace.isSoftClosed_formula1_iff`, `SoftTopologicalSpace.crispTopology_formula1`, `SoftTopologicalSpace.formula1_mono`, `SoftTopologicalSpace.formula1_injective`, `SoftTopologicalSpace.isSoftOpen_formula1_singleAt`, `SoftTopologicalSpace.isSoftOpen_formula1_coSingleAt`, `SoftTopologicalSpace.isSoftClosed_formula1_singleAt`, `SoftTopologicalSpace.isSoftClosed_formula1_coSingleAt`.
- `SoftTopologicalSpace.constFormula1`, `SoftTopologicalSpace.constFormula1_def`, `SoftTopologicalSpace.isSoftOpen_constFormula1_iff`, `SoftTopologicalSpace.isSoftClosed_constFormula1_iff`, `SoftTopologicalSpace.crispTopology_constFormula1`, `SoftTopologicalSpace.constFormula1_mono`.
- `SoftTopologicalSpace.formula2`, `SoftTopologicalSpace.formula2_def`, `SoftTopologicalSpace.isSoftOpen_formula2_iff`, `SoftTopologicalSpace.isSoftOpen_formula2_iff_const`, `SoftTopologicalSpace.isSoftOpen_formula2_const`, `SoftTopologicalSpace.isSoftOpen_formula2_const_iff`, `SoftTopologicalSpace.isSoftClosed_formula2_iff`, `SoftTopologicalSpace.crispTopology_formula2`, `SoftTopologicalSpace.formula2_subset_constFormula1`, `SoftTopologicalSpace.formula2_mono`, `SoftTopologicalSpace.generateFrom_iUnion_formula2`.
- `SoftTopologicalSpace.formula1Base`, `SoftTopologicalSpace.formula1Base_def`, `SoftTopologicalSpace.mem_formula1Base_iff`, `SoftTopologicalSpace.singleAt_mem_formula1Base`, `SoftTopologicalSpace.isSoftBase_formula1Base`, `SoftTopologicalSpace.formula1_eq_generateFrom_formula1Base`.
- `SoftTopologicalSpace.associated`, `SoftTopologicalSpace.associated_def`, `SoftTopologicalSpace.crispTopology_associated`, `SoftTopologicalSpace.isSoftOpen_associated_iff`, `SoftTopologicalSpace.subset_associated`, `SoftTopologicalSpace.associated_mono`, `SoftTopologicalSpace.associated_associated`, `SoftTopologicalSpace.associated_formula1`, `SoftTopologicalSpace.associated_constFormula1`, `SoftTopologicalSpace.associated_formula2`.
- `SoftTopologicalSpace.formula2_ne_constFormula1_bool`, `SoftTopologicalSpace.formula1_discrete_eq`, `SoftTopologicalSpace.constFormula1_discrete_eq`, `SoftTopologicalSpace.formula2_indiscrete_eq`, `SoftTopologicalSpace.exists_ne_associated_bool`.

**Literature-linked results**

- *theorem, exact match* — Recovery of parameterwise crisp topologies from Formula 1, generation of Formula 1 from single-slice soft bases, idempotence of the associated soft topology operator, and strictness between Formula 2 and constant Formula 1. (5 declarations; Alcantud 2020; Alcantud 2021)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Alcantud 2020](https://doi.org/10.3390/math8050672), *Soft Open Bases and a Novel Construction of Soft Topologies from Bases for Topologies*; [Alcantud 2021](https://doi.org/10.3390/math9141656), *An Operational Characterization of Soft Topologies by Crisp Topologies*; [Al Ghour & Bin-Saadon 2019](https://doi.org/10.1016/j.heliyon.2019.e02061), *On some generated soft topological spaces and soft homogeneity*


### Soft Functions, Continuity, Open Maps, and Homeomorphisms

`PaperLib.Topology.SoftTopology.Maps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SoftTopology/Maps.lean) · 117 public theorems · 12 definitions · 861 lines

This module develops soft functions between pairs of base and parameter types `(Z, E)` and `(Y, E')`, their soft images and preimages, bijective soft functions and inverses, soft continuity, soft open maps, soft homeomorphisms, and the coinduced (pushforward) soft topology.

**Main declarations**

- `SoftMap`, `SoftMap.id`, `SoftMap.comp`, `SoftMap.toPointMap`: soft functions, identity, composition, and induced map on soft points.
- `SoftMap.image`, `SoftMap.image_def`, `SoftMap.image_apply`, `SoftMap.mem_image_iff`, `SoftMap.toPointSet_image`, `SoftMap.image_bot`, `SoftMap.image_sup`, `SoftMap.image_sSup`, `SoftMap.image_mono`, `SoftMap.image_id`, `SoftMap.image_comp`, `SoftMap.image_point`: soft image and its lattice/point-set API.
- `SoftMap.preimage`, `SoftMap.preimage_def`, `SoftMap.preimage_apply`, `SoftMap.mem_preimage_iff`, `SoftMap.toPointSet_preimage`, `SoftMap.preimage_bot`, `SoftMap.preimage_top`, `SoftMap.preimage_compl`, `SoftMap.preimage_inf`, `SoftMap.preimage_sup`, `SoftMap.preimage_sSup`, `SoftMap.preimage_sInf`, `SoftMap.preimage_mono`, `SoftMap.preimage_id`, `SoftMap.preimage_comp`, `SoftMap.image_le_iff`: soft preimage and adjunction with `image`.
- `SoftMap.Bijective`, `SoftMap.bijective_def`, `SoftMap.bijective_iff`, `SoftMap.Bijective.toPointMap`, `SoftMap.bijective_id`, `SoftMap.Bijective.comp`, `SoftMap.image_compl_of_bijective`, `SoftMap.image_preimage_of_bijective`, `SoftMap.preimage_image_of_bijective`, `SoftMap.symm`: bijective soft functions, preservation of complements, and inverse soft functions.
- `SoftMap.IsContinuous`, `SoftMap.isContinuous_def`, `SoftMap.isContinuous_iff`, `SoftMap.isContinuous_iff_continuous_toPointMap`, `SoftMap.isContinuous_id`, `SoftMap.isContinuous_id_iff_le`, `SoftMap.IsContinuous.comp`, `SoftMap.IsContinuous.continuous_sliceTopology`: soft continuity and slice continuity.
- `SoftMap.IsOpenMap`, `SoftMap.isOpenMap_def`, `SoftMap.isOpenMap_iff`, `SoftMap.isOpenMap_iff_isOpenMap_toPointMap`, `SoftMap.isOpenMap_id_iff_le`, `SoftMap.IsOpenMap.comp`: soft open maps.
- `SoftMap.IsHomeomorph`, `SoftMap.isHomeomorph_def`, `SoftMap.isHomeomorph_iff`, `SoftMap.isHomeomorph_iff_isHomeomorph_toPointMap`, `SoftMap.isHomeomorph_id_iff`, `SoftMap.IsHomeomorph.symm`, `SoftMap.IsHomeomorph.comp`: soft homeomorphisms.
- `SoftTopology.coinduced`, `SoftTopology.coinduced.isOpen_iff`, `SoftTopology.coinduced.isOpen_iff_exists_image`, `SoftTopology.le_coinduced_iff`, `SoftTopology.isHomeomorph_coinduced`, `SoftTopology.toTopologicalSpace_coinduced`: coinduced (pushforward) soft topology and its universal and homeomorphism properties.

**Literature-linked results**

- *theorem, close match* — Galois connection between soft image and preimage, closure characterization of soft continuity, and exact equivalence of soft continuity, soft openness, soft homeomorphisms, and coinduced soft topologies with their crisp counterparts on Z × E. (5 declarations; Majumdar & Samanta 2010; Aygünoğlu & Aygün 2011; Hussain & Ahmad 2011)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Majumdar & Samanta 2010](https://doi.org/10.1016/j.camwa.2010.09.004), *On soft mappings*; [Aygünoğlu & Aygün 2011](https://doi.org/10.1007/s00521-011-0722-3), *Some notes on soft topological spaces*; [Hussain & Ahmad 2011](https://doi.org/10.1016/j.camwa.2011.09.051), *Some properties of soft topological spaces*


### Soft Separation Axioms, Stability, Submaximality, and Maximal Soft Topologies

`PaperLib.Topology.SoftTopology.PointSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SoftTopology/PointSeparation.lean) · 65 public theorems · 10 definitions · 784 lines

Soft point separation axioms (`IsT0`, `IsT1`, `IsT2`), stable soft topologies (`IsStable`) and constant soft topology lifting (`ofConst`), soft submaximality (`SoftTopology.IsSubmaximal` and `SoftSubtopology.IsSubmaximal`), and general `Γ`-maximality (`SoftTopology.IsMaximalWith` and `SoftSubtopology.IsMaximalWith`).

**Main declarations**

- `SoftTopology.IsT0`, `SoftTopology.isT0_def`, `SoftTopology.isT0_iff`, `SoftTopology.isT0_iff_t0Space`, `SoftTopology.isT0_discrete`, `SoftMap.IsHomeomorph.isT0_iff`: soft $T_0$ separation axiom and homeomorphism invariance.
- `SoftTopology.IsT1`, `SoftTopology.isT1_def`, `SoftTopology.isT1_iff`, `SoftTopology.isT1_iff_t1Space`, `SoftTopology.IsT1.isT0`, `SoftTopology.isT1_iff_isClosed_point`, `SoftTopology.isT1_of_isClosed_point`, `SoftTopology.IsT1.isClosed_point`, `SoftTopology.isT1_discrete`, `SoftMap.IsHomeomorph.isT1_iff`: soft $T_1$ separation axiom, closedness of soft points, and homeomorphism invariance.
- `SoftTopology.IsT2`, `SoftTopology.isT2_def`, `SoftTopology.isT2_iff`, `SoftTopology.isT2_iff_t2Space`, `SoftTopology.IsT2.isT1`, `SoftTopology.IsT2.isT0`, `SoftTopology.isT2_discrete`, `SoftMap.IsHomeomorph.isT2_iff`: soft $T_2$ (Hausdorff) separation axiom and homeomorphism invariance.
- `SoftTopology.IsStable`, `SoftTopology.isStable_def`, `SoftTopology.isStable_iff`, `SoftTopology.IsStable.isClosed`, `SoftTopology.isStable_of_subsingleton`, `SoftTopology.IsStable.subsingleton_of_isT2`: stable soft topologies and collapse of parameters for stable soft $T_2$ topologies over nonempty base types.
- `SoftTopology.ofConst`, `SoftTopology.ofConst_def`, `SoftTopology.isOpen_ofConst_iff`, `SoftTopology.isClosed_ofConst_iff`, `SoftTopology.isStable_ofConst`, `SoftTopology.sliceTopology_ofConst`, `SoftTopology.isT2_ofConst`, `SoftTopology.isT2_ofConst_iff`: lifting a crisp topology to a constant stable soft topology.
- `SoftTopology.IsSubmaximal`, `SoftTopology.isSubmaximal_def`, `SoftTopology.isSubmaximal_iff`, `SoftTopology.isSubmaximal_iff_isSubmaximalSpace`, `SoftTopology.IsSubmaximal.isOpen_of_isDense`, `SoftTopology.isSubmaximal_discrete`, `SoftMap.IsHomeomorph.isSubmaximal_iff`: soft submaximal ambient spaces.
- `SoftSubtopology.IsSubmaximal`, `SoftSubtopology.isSubmaximal_def`, `SoftSubtopology.isSubmaximal_iff`, `SoftSubtopology.isSubmaximal_iff_isSubmaximalSpace`, `SoftSubtopology.IsSubmaximal.isOpen_of_isDense`, `SoftSubtopology.isSubmaximal_top`: soft submaximal subspaces.
- `SoftTopology.IsMaximalWith`, `SoftTopology.isMaximalWith_def`, `SoftTopology.isMaximalWith_iff`, `SoftTopology.IsMaximalWith.prop`, `SoftTopology.IsMaximalWith.not_prop_of_lt`, `SoftTopology.IsMaximalWith.eq_of_le`, `SoftTopology.IsMaximalWith.congr`, `SoftTopology.isMaximalWith_iff_toTopologicalSpace`, `SoftTopology.isMaximalWith_iff_toTopologicalSpace_of`, `SoftTopology.isMaximalWith_coinduced_iff`, `SoftTopology.isMaximalWith_coinduced_iff_of`, `SoftMap.IsHomeomorph.coinduced_eq`, `SoftMap.IsHomeomorph.isMaximalWith_iff`, `SoftTopology.isMaximalWith_isT2_discrete`: general `Γ`-maximality for soft topologies.
- `SoftSubtopology.IsMaximalWith`, `SoftSubtopology.isMaximalWith_def`, `SoftSubtopology.isMaximalWith_iff`, `SoftSubtopology.IsMaximalWith.prop`, `SoftSubtopology.IsMaximalWith.not_prop_of_lt`, `SoftSubtopology.IsMaximalWith.eq_of_le`, `SoftSubtopology.IsMaximalWith.congr`, `SoftSubtopology.isMaximalWith_iff_toTopologicalSpace`, `SoftSubtopology.isMaximalWith_iff_toTopologicalSpace_of`: general `Γ`-maximality for soft subtopologies.

**Literature-linked results**

- *theorem, close match* — Equivalence of soft-point T_0, T_1, T_2, and submaximality with their crisp counterparts on Z × E, closedness of soft points in soft T_1 spaces, and parameter-set collapse of stable soft T_2 spaces. (5 declarations; El-Shafei, Abo-Elhamayel & Al-shami 2018; Hussain 2015)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [El-Shafei, Abo-Elhamayel & Al-shami 2018](https://doi.org/10.2298/fil1813755e), *Partial soft separation axioms and soft compact spaces*; [Hussain 2015](https://doi.org/10.15672/hjms.2015449426), *Soft Separation Axioms in Soft Topological Spaces*; [Shabir & Naz 2011](https://doi.org/10.1016/j.camwa.2011.02.006), *On soft topological spaces*


### Soft Separation Axioms

`PaperLib.Topology.SoftTopology.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SoftTopology/Separation.lean) · 25 public theorems · 7 definitions · 443 lines

This module develops the Shabir–Naz separation axioms for soft topological spaces (`SoftTopologicalSpace`), their hierarchy and monotonicity under refinement of soft topologies, Min's constant-slice theorem for soft regular spaces and its consequences for induced crisp topologies, and positive and negative separation witnesses on the discrete and indiscrete soft topologies.

**Main declarations**

- `SoftT0Space`, `softT0Space_iff`, `SoftT1Space`, `softT1Space_iff`, `SoftT2Space`, `softT2Space_iff`, `SoftRegularSpace`, `softRegularSpace_iff`, `SoftNormalSpace`, `softNormalSpace_iff`, `SoftT3Space`, `instSoftT3Space`, `softT3Space_iff`, `SoftT4Space`, `instSoftT4Space`, `softT4Space_iff`: the Shabir–Naz soft separation axioms $T_0, T_1, T_2$, soft regularity, soft normality, $T_3$, and $T_4$.
- `SoftT1Space.toSoftT0Space`, `SoftT2Space.toSoftT1Space`, `SoftT3Space.toSoftT2Space`: hierarchy implications among soft separation axioms (with `SoftT2Space.toSoftT1Space` requiring `[Nonempty E]`, while `SoftT3Space.toSoftT2Space` holds unconditionally).
- `SoftT0Space.mono`, `SoftT1Space.mono`, `SoftT2Space.mono`: preservation of soft $T_0, T_1, T_2$ separation under passage to a finer soft topology (`τ₁ ⊆ τ₂`).
- `SoftTopologicalSpace.isSoftOpen_const_of_softRegular`, `SoftTopologicalSpace.crispTopology_eq_of_softRegular`, `SoftTopologicalSpace.regularSpace_crispTopology`, `SoftTopologicalSpace.t2Space_crispTopology`, `SoftTopologicalSpace.t3Space_crispTopology`: Min's constant-slice theorem showing that every soft open set in a soft regular space evaluates to the same crisp subset at every parameter `e : E`, equality of the induced crisp topologies `τ.crispTopology e`, and inheritance of crisp separation properties.
- `discrete_softT2Space`, `discrete_softNormalSpace`, `discrete_softT4Space`, `discrete_softRegularSpace_of_subsingleton`, `discrete_softT3Space_of_subsingleton`, `discrete_not_softRegularSpace_bool`, `discrete_not_softT3Space_bool`, `indiscrete_softRegularSpace`, `indiscrete_softNormalSpace`, `indiscrete_not_softT0Space_bool`: positive and negative separation witnesses on the discrete and indiscrete soft topologies.

**Literature-linked results**

- *theorem, exact match* — Min's (2011) theorem that soft regularity forces soft open sets to have constant parameter slices and equates all induced crisp topologies, together with Shabir-Naz discrete/indiscrete separation witnesses. (5 declarations; Min 2011; Shabir & Naz 2011)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Shabir & Naz 2011](https://doi.org/10.1016/j.camwa.2011.02.006), *On soft topological spaces*; [Min 2011](https://doi.org/10.1016/j.camwa.2011.08.068), *A note on soft topological spaces*


### Soft Subspaces and Relative Soft Topologies

`PaperLib.Topology.SoftTopology.Subspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SoftTopology/Subspace.lean) · 120 public theorems · 16 definitions · 1,128 lines

Relative soft topologies (`SoftSubtopology Y`) on an arbitrary soft subset `Y : SoftSet Z E` and subspace restriction (`SoftTopology.subspace`) of an ambient soft topology `τ : SoftTopology Z E`. `SoftSubtopology Y` forms a `CompleteLattice` order-anti-isomorphic to `TopologicalSpace {p : SoftPoint Z E // p ∈ Y}` (`SoftSubtopology.orderIsoTopologicalSpaceDual`), and `SoftTopology Z E ≃o SoftSubtopology (⊤ : SoftSet Z E)` (`SoftTopology.orderIsoTopSubtopology`).

**Main declarations**

- `SoftSubtopology`, `SoftSubtopology.instCompleteLattice`, `SoftSubtopology.ext_iff_isOpen`, `SoftSubtopology.isOpen_sup`, `SoftSubtopology.isOpen_iSup`: relative soft topologies on `Y`.
- `SoftSubtopology.generateFrom`, `SoftSubtopology.isOpen_generateFrom_of_mem`, `SoftSubtopology.generateFrom_le_iff`, `SoftSubtopology.simpleExtension`, `SoftSubtopology.isOpen_simpleExtension_iff`, `SoftSubtopology.simpleExtension_le_iff`, `SoftSubtopology.simpleExtension_lt_of_not_isOpen`: generated subtopologies and extensions.
- `SoftSubtopology.toTopologicalSpace`, `SoftSubtopology.ofTopologicalSpace`, `SoftSubtopology.orderIsoTopologicalSpaceDual`, `SoftSubtopology.toTopologicalSpace_generateFrom`, `SoftSubtopology.toTopologicalSpace_simpleExtension`: crisp topology correspondence.
- `SoftSubtopology.IsClosed`, `SoftSubtopology.interior`, `SoftSubtopology.closure`, `SoftSubtopology.IsDense`, `SoftSubtopology.isDense_iff_inter_nonempty`, `SoftSubtopology.isDense_iff_dense_toPointSet`, `SoftSubtopology.subspace`, `SoftSubtopology.toSoftTopology`: closed sets, interior, closure, density, restriction.
- `SoftTopology.subspace`, `SoftTopology.subspace_mono`, `SoftTopology.toTopologicalSpace_subspace`, `SoftTopology.subspace_simpleExtension`, `SoftTopology.subspace_subspace`, `SoftTopology.isClosed_subspace_iff`, `SoftTopology.closure_subspace`, `SoftTopology.orderIsoTopSubtopology`: ambient subspace restriction and compatibility API.

**Literature-linked results**

- *theorem, close match* — Point-set subspace correspondence for relative soft topologies, compatibility of subspace restriction with simple extensions, and relative closure formula (τ.subspace Y).closure A = τ.closure (A ⊓ Y) ⊓ Y. (5 declarations; Shabir & Naz 2011; Hussain & Ahmad 2011)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Shabir & Naz 2011](https://doi.org/10.1016/j.camwa.2011.02.006), *On soft topological spaces*; [Hussain & Ahmad 2011](https://doi.org/10.1016/j.camwa.2011.09.051), *Some properties of soft topological spaces*


