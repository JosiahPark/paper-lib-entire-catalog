# Compact Open

Area `PaperLib.Topology.CompactOpen` of DeepMind's PaperLib: 11 modules, 727 public theorems, 131 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Ascoli` | 45 | Converse Ascoli Equicontinuity and the Two-Sided Compact-Open Arzelà–Ascoli Theorem |
| `CompactSeminorm` | 33 | Compact Supremum Seminorms, Fréchet Presentation, and Kolmogorov Non-Normability |
| `CoreCompact` | 45 | Core-Compact Spaces, the Isbell Topology, and the Day--Kelly Theorem |
| `JacksonSubbasis` | 53 | Jackson's Subbasis Theorem, Indexed Target Products, and Compact-Covering Pullbacks |
| `MappingSpace/Basic` | 111 | Based Mapping Spaces, Exponential Homeomorphisms, and Homotopy Functoriality |
| `MappingSpace/Fibration` | 78 | Restriction Hurewicz Fibrations, Singleton NDR Pairs, and Fiber Homotopy Invariance |
| `MappingSpace/FreeLoop` | 110 | Free-Loop Symmetries, Dihedral Actions, and Sphere Mapping Spaces |
| `MappingSpace/Group` | 94 | Topological-Group Mapping Spaces, Semidirect Splitting Laws, and Path Components |
| `MappingSpace/HomotopyAlgebra` | 80 | Additive, Ring, and Product Structures on Free Homotopy Quotients |
| `MappingSpace/HomotopyFiber` | 23 | Weak Homotopy Invariance of Homotopy Fibers and Eventual Deformation Retractions |
| `SplittingConjoining` | 55 | Splitting and Conjoining Function-Space Topologies |

### Converse Ascoli Equicontinuity and the Two-Sided Compact-Open Arzelà–Ascoli Theorem

`PaperLib.Topology.CompactOpen.Ascoli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactOpen/Ascoli.lean) · 45 public theorems · 4 definitions · 497 lines

This module establishes the closedness of the canonical compact-convergence embedding of $C(X, Y)$ into $X \to_u[\{K \mid \mathrm{IsCompact}\ K\}] Y$ over compactly coherent spaces, proves the converse Ascoli equicontinuity theorem for totally bounded families in $C(X, Y)$, derives the two-sided compact-open Arzelà–Ascoli compactness characterizations on compactly coherent and weakly locally compact domains together with sequential Arzelà–Ascoli extraction on hemicompact compactly coherent domains, and constructs nontrivial positive and hypothesis-sharpness witnesses in $C(\mathbb{R}, \mathbb{R})$ and $C([0, 1], \mathbb{R})$.

**Main declarations**

- `PaperLib.ContinuousMap.isClosed_range_toUniformOnFunIsCompact`: closedness of the range of `toUniformOnFunIsCompact` when $X$ is compactly coherent (companion to `TauCeti`'s `ContinuousMap.isClosedEmbedding_toUniformOnFunIsCompact`).
- `PaperLib.ContinuousMap.uniformContinuous_eval_const`, `PaperLib.ContinuousMap.totallyBounded_eval_image`, `PaperLib.ContinuousMap.isCompact_eval_image`, `PaperLib.ContinuousMap.isCompact_closure_eval_image`: uniform continuity of point evaluation and total boundedness / compactness of evaluation slices.
- `PaperLib.ContinuousMap.equicontinuousOn_of_totallyBounded`, `PaperLib.ContinuousMap.equicontinuousOn_of_isCompact`, `PaperLib.ContinuousMap.equicontinuousOn_of_isCompact_closure`, `PaperLib.ContinuousMap.equicontinuous_iff_forall_isCompact_equicontinuousOn`, `PaperLib.ContinuousMap.equicontinuous_of_totallyBounded`, `PaperLib.ContinuousMap.equicontinuous_of_isCompact_closure`: converse Ascoli equicontinuity on compact subsets and globally on weakly locally compact spaces (complementing `TauCeti`'s `IsCompact.equicontinuous`).
- `PaperLib.ContinuousMap.isCompact_closure_iff`, `PaperLib.ContinuousMap.isCompact_iff`, `PaperLib.ContinuousMap.isCompact_iff_isCompact_eval_image`, `PaperLib.ContinuousMap.isCompact_closure_iff_equicontinuous`, `PaperLib.ContinuousMap.isCompact_iff_equicontinuous`, `PaperLib.ContinuousMap.isCompact_iff_equicontinuous_isCompact_eval_image`, `PaperLib.ContinuousMap.exists_subseq_tendsto_of_equicontinuousOn`: two-sided compact-open Arzelà–Ascoli equivalences and sequential subsequence extraction.
- `PaperLib.ContinuousMap.linearSlopeSet`, `PaperLib.ContinuousMap.unitPowSeq`, `PaperLib.ContinuousMap.unitPowSet`, `PaperLib.ContinuousMap.natConstSet`: nontrivial positive compact family and sharpness counterexamples isolating equicontinuity and pointwise relative compactness.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Arzelà-Ascoli compactness theorems and counterexample families in the compact-open topology. (14 declarations; Gale 1950)
- *theorem, close match* — Main theorems and characterizations for Arzelà-Ascoli compactness theorems and counterexample families in the compact-open topology. (14 declarations; Arens & Dugundji 1951)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Arens 1946](https://doi.org/10.2307/1969087), *A Topology for Spaces of Transformations*; [Gale 1950](https://doi.org/10.1090/s0002-9939-1950-0036503-x), *Compact Sets of Functions and Function Rings*; [Arens & Dugundji 1951](https://doi.org/10.2140/pjm.1951.1.5), *Topologies for function spaces*


### Compact Supremum Seminorms, Fréchet Presentation, and Kolmogorov Non-Normability

`PaperLib.Topology.CompactOpen.CompactSeminorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactOpen/CompactSeminorm.lean) · 33 public theorems · 4 definitions · 471 lines

For a topological space `X`, a normed field `𝕜`, and a seminormed `𝕜`-space `E`, every compact subset `K : TopologicalSpace.Compacts X` induces the *compact supremum seminorm* `PaperLib.ContinuousMap.compactSeminorm 𝕜 E K : Seminorm 𝕜 C(X, E)` given by `f ↦ ‖f.restrict K‖`.

**Main declarations**

- `PaperLib.ContinuousMap.restrictLinearMap`: `R`-linear restriction `C(X, E) →ₗ[R] C(s, E)`.
- `PaperLib.ContinuousMap.compactSeminorm`: compact supremum seminorm `f ↦ ‖f.restrict K‖` on `C(X, E)`.
- `PaperLib.ContinuousMap.withSeminorms_compactSeminorm`: compact-open seminorm generation on arbitrary topological spaces `X` (bridging `TauCeti`'s `ContinuousMap.instPolynormableSpace`).
- `PaperLib.ContinuousMap.exhaustionCompacts`, `PaperLib.ContinuousMap.exhaustionSeminorm`, `PaperLib.ContinuousMap.withSeminorms_exhaustionSeminorm`, `PaperLib.ContinuousMap.frechet_exhaustion_package`: countable cofinal seminorms and Fréchet presentation over hemicompact domains.
- `PaperLib.ContinuousMap.withSeminorms_compactSeminorm_top`, `PaperLib.ContinuousMap.instIsNormableSpaceOfCompactSpace`, `PaperLib.ContinuousMap.isNormableSpace_tfae`, `PaperLib.ContinuousMap.isNormableSpace_iff_compactSpace`, `PaperLib.ContinuousMap.exists_isVonNBounded_nhds_zero_iff_compactSpace`, `PaperLib.ContinuousMap.not_isNormableSpace_real_real`: Kolmogorov–Bourbaki normability characterization and non-normability of `C(ℝ, ℝ)`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for compact-convergence seminorms generating the compact-open topology on C(X, E) and Fréchet metrizability under compact exhaustions. (14 declarations; Nachbin 1954)
- *theorem, close match* — Main theorems and characterizations for compact-convergence seminorms generating the compact-open topology on C(X, E) and Fréchet metrizability under compact exhaustions. (14 declarations; Arens 1946)

**Sources**: [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; [McCoy & Ntantu 1988](https://doi.org/10.1007/bfb0098389), *Topological Properties of Spaces of Continuous Functions*; [Nachbin 1954](https://doi.org/10.1073/pnas.40.6.471), *TOPOLOGICAL VECTOR SPACES OF CONTINUOUS FUNCTIONS*; [Arens 1946](https://doi.org/10.2307/1969087), *A Topology for Spaces of Transformations*


### Core-Compact Spaces, the Isbell Topology, and the Day--Kelly Theorem

`PaperLib.Topology.CompactOpen.CoreCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactOpen/CoreCompact.lean) · 45 public theorems · 6 definitions · 944 lines

This module develops core-compact topological spaces, dense interpolation and topological characterizations of the way-below relation `Order.WayBelow` on the open-set frame `TopologicalSpace.Opens X`, the Hofmann--Lawson equivalence between core-compactness and local compactness on regular spaces, Isbell's function-space topology `PaperLib.ContinuousMap.isbellTopology` built from the Scott topology `Topology.scott (Opens X) Set.univ` on `Opens X`, and the Day--Kelly--Isbell five-way exponentiability theorem characterizing core-compact spaces via conjoiningness of `isbellTopology`, Sierpiński function-space admissibility on `C(X, Prop)`, and stability of quotient maps under `(- × X)`.

**Main declarations**

- `PaperLib.OrderIso.wayBelow_iff`, `PaperLib.OrderIso.isContinuousPreorder`, `PaperLib.OrderIso.isContinuousPreorder_iff`: invariance of `Order.WayBelow` and `Order.IsContinuousPreorder` under order isomorphisms (reusing `Order.wayBelowIoi`, `Order.WayBelow.exists_between`, and `Topology.IsScott.isOpen_wayBelowIoi` from `PaperLib.Topology.Order.ScottLawson`).
- `PaperLib.Topology.isOpen_scott_univ_iff`: complete-lattice bridge for Scott-open sets in `Topology.scott L Set.univ`.
- `PaperLib.CoreCompactSpace`, `PaperLib.instCoreCompactSpaceOfLocallyCompactSpace`, `PaperLib.Homeomorph.coreCompactSpace`, `PaperLib.Homeomorph.coreCompactSpace_iff`, `PaperLib.IsOpen.coreCompactSpace`: core-compact topological spaces (`Order.IsContinuousPreorder (Opens X)`), local-compactness instance, homeomorphism invariance, and open-subspace inheritance.
- `PaperLib.TopologicalSpace.Opens.wayBelow_tfae`, `PaperLib.TopologicalSpace.Opens.wayBelow_iff_finite_subcover`, `PaperLib.TopologicalSpace.Opens.wayBelow_iff_ultrafilter`, `PaperLib.TopologicalSpace.Opens.closure_subset_of_wayBelow`, `PaperLib.coreCompactSpace_iff_locallyCompactSpace`: finite-subcover and ultrafilter characterizations of `Order.WayBelow` in `Opens X` and the Hofmann--Lawson regular equivalence.
- `PaperLib.TopologicalSpace.Opens.isOpen_scott_wayBelowIoi`, `PaperLib.TopologicalSpace.Opens.openNhdsOfSet`, `PaperLib.TopologicalSpace.Opens.isOpen_scott_openNhdsOfSet`, `PaperLib.ContinuousMap.isbellSubbasic`, `PaperLib.ContinuousMap.isbellTopology`, `PaperLib.ContinuousMap.setOf_mapsTo_eq_isbellSubbasic`, `PaperLib.ContinuousMap.isbellTopology_le_compactOpen`, `PaperLib.ContinuousMap.isSplittingTopology_isbellTopology`, `PaperLib.ContinuousMap.isbellTopology_eq_compactOpen`, `PaperLib.ContinuousMap.isConjoiningTopology_isbellTopology`, `PaperLib.ContinuousMap.eq_isbellTopology_of_isSplittingTopology_of_isConjoiningTopology`: open neighborhood filters of sets in `Opens X`, the Isbell topology on `C(X, Y)`, unconditional splitting, comparison with `compactOpen`, and universal conjoiningness over core-compact domains.
- `PaperLib.Topology.IsQuotientMap.prodMap_id_of_coreCompactSpace`, `PaperLib.coreCompactSpace_tfae`, `PaperLib.coreCompactSpace_iff_forall_isConjoiningTopology_isbellTopology`, `PaperLib.coreCompactSpace_iff_isConjoiningTopology_isbellTopology_prop`, `PaperLib.coreCompactSpace_iff_exists_splitting_conjoining_prop`, `PaperLib.coreCompactSpace_iff_forall_isQuotientMap_prodMap_id`: the Day--Kelly--Isbell five-way exponentiability theorem and universe-polymorphic quotient product stability.
- `PaperLib.coreCompactSpace_real`, `PaperLib.coreCompactSpace_prop`, `PaperLib.not_regularSpace_prop`, `PaperLib.Rat.not_locallyCompactSpace`, `PaperLib.Rat.not_coreCompactSpace`, `PaperLib.exists_nontrivial_coreCompactSpace_not_regularSpace`, `PaperLib.exists_nontrivial_not_coreCompactSpace`: `[Nontrivial]` positive, non-regular, and negative witnesses on `ℝ`, `Prop`, and `ℚ`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for core-compact spaces, continuous open-set lattices, Isbell function-space topology, and Day-Kelly exponentiability. (9 declarations; Day & Kelly 1970)
- *theorem, close match* — Main theorems and characterizations for core-compact spaces, continuous open-set lattices, Isbell function-space topology, and Day-Kelly exponentiability. (9 declarations; Hofmann & Lawson 1978)
- *theorem, close match* — Main theorems and characterizations for core-compact spaces, continuous open-set lattices, Isbell function-space topology, and Day-Kelly exponentiability. (10 declarations; Hofmann & Mislove 1981)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; Engelking 1989, *General Topology*; [Isbell 1975](https://doi.org/10.7146/math.scand.a-11581), *Function spaces and adjoints.*; [Day & Kelly 1970](https://doi.org/10.1017/s0305004100045850), *On topological quotient maps preserved by pullbacks or products*; [Hofmann & Lawson 1978](https://doi.org/10.1090/s0002-9947-1978-0515540-7), *The Spectral Theory of Distributive Continuous Lattices*; [Hofmann & Mislove 1981](https://doi.org/10.1007/bfb0089908), *Local compactness and continuous lattices*


### Jackson's Subbasis Theorem, Indexed Target Products, and Compact-Covering Pullbacks

`PaperLib.Topology.CompactOpen.JacksonSubbasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactOpen/JacksonSubbasis.lean) · 53 public theorems · 6 definitions · 792 lines

This module develops Jackson's subbasis theorem for the compact-open topology on `C(X, Y)`, the exponential homeomorphism `C(X, ∀ i, Y i) ≃ₜ ∀ i, C(X, Y i)` for arbitrary indexed target products over locally compact or regular domains, permanence properties of compact-covering maps (including surjective Bourbaki-proper maps and the Bourbaki–Michael theorem for surjective continuous open maps from weakly locally compact spaces onto Hausdorff spaces), and Engelking's characterization of compact-covering maps into Tychonoff targets via topological embeddings and topology-inducing precomposition maps on function spaces.

**Main declarations**

- `PaperLib.Topology.IsCompactCoveringMap`: compact-covering maps `φ : X → Y` sending compact subsets of `X` onto every compact subset of `Y`, with `PaperLib.Topology.isCompactCoveringMap_def`, `PaperLib.Topology.isCompactCoveringMap_iff`, `PaperLib.Topology.IsCompactCoveringMap.surjective`, `PaperLib.Topology.IsCompactCoveringMap.id`, `PaperLib.Homeomorph.isCompactCoveringMap`, `PaperLib.Topology.IsCompactCoveringMap.comp`, `PaperLib.IsProperMap.isCompactCoveringMap_of_surjective`, and the Bourbaki–Michael theorem `PaperLib.IsOpenMap.isCompactCoveringMap`.
- `PaperLib.ContinuousMap.compactOpen_eq_generateFrom_of_subbasis_of_compact_family`, `PaperLib.ContinuousMap.compactOpen_eq_generateFrom_of_subbasis`, `PaperLib.ContinuousMap.compactOpen_eq_generateFrom_of_subbasis_of_locallyCompactSpace`, `PaperLib.ContinuousMap.compactOpen_eq_generateFrom_of_subbasis_of_regularSpace`: Jackson's subbasis theorem generating `ContinuousMap.compactOpen` from subbasic open sets of `Y` along a local compact-neighborhood family or over any locally compact or regular domain `X`.
- `PaperLib.ContinuousMap.compactOpen_eq_generateFrom_strictBounds`, `PaperLib.ContinuousMap.compactOpen_eq_generateFrom_strictBounds_of_locallyCompactSpace`, `PaperLib.ContinuousMap.compactOpen_eq_generateFrom_strictBounds_of_regularSpace`: order-topology specialization generating `ContinuousMap.compactOpen` from strict compact upper- and lower-bound sets `{f : C(X, Y) | ∀ x ∈ K, f x < b}` and `{f : C(X, Y) | ∀ x ∈ K, a < f x}`.
- `PaperLib.ContinuousMap.piProjEquiv`, `PaperLib.ContinuousMap.continuous_piProjEquiv`, `PaperLib.ContinuousMap.continuous_piEquiv_symm`: unconditional coordinate-projection bijection `C(X, ∀ i, Y i) ≃ ∀ i, C(X, Y i)` and its unconditional continuity.
- `PaperLib.Homeomorph.continuousMapPiOfOr`, `PaperLib.Homeomorph.continuousMapPi`, `PaperLib.Homeomorph.continuousMapPiOfLocallyCompact`: indexed target-product exponential homeomorphism `C(X, ∀ i, Y i) ≃ₜ ∀ i, C(X, Y i)` over locally compact or regular domains `X`.
- `PaperLib.ContinuousMap.compRightContinuousMap_injective_of_denseRange`, `PaperLib.ContinuousMap.isEmbedding_compRightContinuousMap_of_isCompactCoveringMap`, `PaperLib.ContinuousMap.range_compRightContinuousMap_of_isQuotientMap`, `PaperLib.ContinuousMap.isClosed_range_compRightContinuousMap_of_isQuotientMap`, `PaperLib.ContinuousMap.isClosedEmbedding_compRightContinuousMap`: injectivity, embedding, fiber-constant range formula, and closed embedding of precomposition `compRightContinuousMap Z φ`.
- `PaperLib.ContinuousMap.isCompactCoveringMap_tfae`, `PaperLib.ContinuousMap.isCompactCoveringMap_iff_forall_isEmbedding_compRight`, `PaperLib.ContinuousMap.isCompactCoveringMap_iff_isInducing_compRight_real`: Engelking's three-way characterization of compact-covering maps into Tychonoff spaces `Y`.
- `PaperLib.Topology.isCompactCoveringMap_id_real`, `PaperLib.ContinuousMap.discreteToReal`, `PaperLib.Topology.not_isCompactCoveringMap_discreteToReal`, `PaperLib.ContinuousMap.not_isInducing_compRight_discreteToReal`, `PaperLib.Topology.exists_nontrivial_isCompactCoveringMap`, `PaperLib.Topology.exists_nontrivial_continuous_bijective_not_isCompactCoveringMap`: nontrivial positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Jackson's subbasis theorem for the compact-open topology, target-product homeomorphisms, and compact-covering pullbacks. (14 declarations; Jackson 1952)
- *theorem, close match* — Main theorems and characterizations for Jackson's subbasis theorem for the compact-open topology, target-product homeomorphisms, and compact-covering pullbacks. (14 declarations; Arens & Dugundji 1951)

**Sources**: Engelking 1989, *General Topology*; [McCoy & Ntantu 1988](https://doi.org/10.1007/bfb0098389), *Topological Properties of Spaces of Continuous Functions*; [Jackson 1952](https://doi.org/10.1090/s0002-9939-1952-0047322-4), *Spaces of Mappings on Topological Products with Applications to Homotopy Theory*; [Arens & Dugundji 1951](https://doi.org/10.2140/pjm.1951.1.5), *Topologies for function spaces*


### Based Mapping Spaces, Exponential Homeomorphisms, and Homotopy Functoriality

`PaperLib.Topology.CompactOpen.MappingSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactOpen/MappingSpace/Basic.lean) · 111 public theorems · 22 definitions · 1,111 lines

Point-set, exponential, and homotopy-functoriality foundations for compact-open mapping spaces `C(B, X)` and based mapping spaces `TauCeti.BasedMap B X b₀ x₀`:

1. **Based mapping spaces and closed embeddings**: canonical basepoint `PaperLib.BasedMap.const`, pointwise extensionality `PaperLib.BasedMap.ext`, subsingleton collapse `PaperLib.BasedMap.instUniqueOfSubsingleton`, closed evaluation fibers and closed subtype embeddings when `{x₀}` is closed (in particular when `X` is `T₁`), closed constant-map embeddings for nonempty `B` and Hausdorff `X`, and concrete witnesses on `(ℝ, ℝ)`.
2. **Pointed functoriality and congruence**: bundled continuous postcomposition `PaperLib.BasedMap.mapContinuousMap`, contravariant pointed precomposition `PaperLib.BasedMap.precomp` and `PaperLib.BasedMap.precompContinuousMap`, strict commutation `PaperLib.BasedMap.map_precomp`, and pointed homeomorphism congruence `PaperLib.BasedMap.congrHomeomorph`.
3. **Exponential homeomorphisms**: unconditional coproduct decompositions `PaperLib.Homeomorph.sumContinuousMapProd` and `PaperLib.Homeomorph.sigmaContinuousMapPi` on all topological spaces, alongside regular-domain target-product homeomorphisms `PaperLib.Homeomorph.continuousMapProd` and `PaperLib.BasedMap.prodHomeomorph`.
4. **Parameterized composition and homotopy functoriality**: unconditional postcomposition continuity `PaperLib.ContinuousMap.continuous_postcomp_prod`, locally-compact-parameter precomposition continuity `PaperLib.ContinuousMap.continuous_precomp_prod`, bundled postcomposition `PaperLib.ContinuousMap.compLeftContinuousMap`, and induced homotopies and homotopy equivalences on unbased and based mapping spaces (`PaperLib.ContinuousMap.HomotopyEquiv.arrowCongr`, `PaperLib.ContinuousMap.HomotopyEquiv.constContinuousMap`, `PaperLib.BasedMap.mapHomotopyEquiv`, `PaperLib.BasedMap.precompHomotopyEquiv`).

**Main definitions**

- `PaperLib.BasedMap.const`, `PaperLib.BasedMap.mapContinuousMap`, `PaperLib.BasedMap.precomp`, `PaperLib.BasedMap.precompContinuousMap`, `PaperLib.BasedMap.congrHomeomorph`.
- `PaperLib.ContinuousMap.inl`, `PaperLib.ContinuousMap.inr`, `PaperLib.ContinuousMap.sumElim`, `PaperLib.Homeomorph.sumContinuousMapProd`, `PaperLib.Homeomorph.sigmaContinuousMapPi`, `PaperLib.Homeomorph.continuousMapProd`, `PaperLib.BasedMap.prodHomeomorph`.
- `PaperLib.ContinuousMap.compLeftContinuousMap`, `PaperLib.ContinuousMap.Homotopy.compLeftContinuousMap`, `PaperLib.ContinuousMap.Homotopy.compRightContinuousMap`, `PaperLib.ContinuousMap.HomotopyEquiv.arrowCongr`, `PaperLib.ContinuousMap.HomotopyEquiv.constContinuousMap`, `PaperLib.BasedMap.homotopyMapOfHomotopyRel`, `PaperLib.BasedMap.homotopyPrecompOfHomotopyRel`, `PaperLib.BasedMap.mapHomotopyEquiv`, `PaperLib.BasedMap.precompHomotopyEquiv`.

**Main results**

- `PaperLib.BasedMap.ext`, `PaperLib.BasedMap.instUniqueOfSubsingleton`, `PaperLib.isClosed_setOf_eval_eq`, `PaperLib.nonempty_setOf_eval_eq`, `PaperLib.setOf_eval_eq_ne_univ`, `PaperLib.BasedMap.isClosedEmbedding_subtypeVal`, `PaperLib.ContinuousMap.range_const_eq_setOf_forall_eq`, `PaperLib.ContinuousMap.isClosed_range_const`, `PaperLib.ContinuousMap.isClosedEmbedding_const`, `PaperLib.BasedMap.instNontrivialSelf`, `PaperLib.BasedMap.instNontrivialRealZero`.
- `PaperLib.BasedMap.continuous_precomp`, `PaperLib.BasedMap.map_precomp`, `PaperLib.ContinuousMap.continuous_postcomp_prod`, `PaperLib.ContinuousMap.continuous_precomp_prod`, `PaperLib.ContinuousMap.Homotopic.compLeftContinuousMap`, `PaperLib.ContinuousMap.Homotopic.compRightContinuousMap`.

**Literature-linked results**

- *theorem, exact match* — Closedness of evaluation fibers and based mapping subspaces in T_1 targets, exponential homeomorphisms C(A + B, X) ~= C(A, X) x C(B, X) and C(B, X x Y) ~= C(B, X) x C(B, Y), continuity of composition on locally compact spaces, and induced homotopy equivalences. (113 declarations; Fox 1945; Whitehead 1978; Hatcher 2002; Munkres 2000)

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Fox 1945](https://doi.org/10.1090/s0002-9904-1945-08370-0), *On topologies for function spaces*


### Restriction Hurewicz Fibrations, Singleton NDR Pairs, and Fiber Homotopy Invariance

`PaperLib.Topology.CompactOpen.MappingSpace.Fibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactOpen/MappingSpace/Fibration.lean) · 78 public theorems · 22 definitions · 1,103 lines

For `A ⊆ K` and `g : C(A, X)`, the relative mapping space `PaperLib.RelMap K X A g` is the fiber over `g` of bundled restriction `PaperLib.ContinuousMap.restrictContinuousMap X A : C(K, X) → C(A, X)` in the compact-open topology. This module establishes: (1) universal lifts, Hausdorff closed embeddings, functorial postcomposition, fiber homeomorphisms, and singleton identification with `TauCeti.BasedMap`; (2) explicit radial and chordal norm-cutoff singleton NDR pairs in arbitrary real normed spaces and on their unit spheres (with uniform chord lower bound `1 / 4`); (3) pointed evaluation Hurewicz fibrations and path fiber transport for closed cofibration basepoints and all Euclidean spheres `S^k` (`k : ℕ`); (4) homotopy invariance of `RelMap` and `BasedMap` under unbased target homotopy equivalences `ψ : X ≃ₕ Y`; and (5) contractibility of `TauCeti.BasedMap B X b₀ x₀` for pointedly contractible domains `(B, b₀)`, cofibration basepoint upgrade, and witnesses on `(I, 0)`, normed spaces, and `(Circle, 1)`.

**Main definitions**

- `PaperLib.ContinuousMap.restrictContinuousMap`, `PaperLib.ContinuousMap.restrictFiberHomeomorphRelMap`, `PaperLib.RelMap`, `PaperLib.RelMap.lift`, `PaperLib.RelMap.map`, `PaperLib.RelMap.mapContinuousMap`, `PaperLib.RelMap.singletonHomeomorphBasedMap`, `PaperLib.mappingSpaceEvalFiberHomeomorphBasedMap`.
- `PaperLib.NDRPair.singletonNormed`, `PaperLib.sphereSingletonChord`, `PaperLib.NDRPair.singletonSphere`.
- `PaperLib.HasHomotopyExtensionProperty.relMapHomotopyEquivOfPath`, `PaperLib.HasHomotopyExtensionProperty.basedMapHomotopyEquivOfPath`, `PaperLib.NDRPair.basedMapHomotopyEquivOfPath`, `PaperLib.basedMapSphereHomotopyEquivOfPath`, `PaperLib.HasHomotopyExtensionProperty.relMapHomotopyEquiv`, `PaperLib.NDRPair.relMapHomotopyEquiv`, `PaperLib.HasHomotopyExtensionProperty.basedMapHomotopyEquiv`, `PaperLib.NDRPair.basedMapHomotopyEquiv`, `PaperLib.basedMapSphereHomotopyEquiv`.

**Main results**

- `PaperLib.RelMap.isClosedEmbedding_subtypeVal`, `PaperLib.hasHomotopyExtensionProperty_singleton_normed`, `PaperLib.one_fourth_le_norm_sphereSingletonChord`, `PaperLib.hasHomotopyExtensionProperty_singleton_sphere_normed`.
- `PaperLib.HasHomotopyExtensionProperty.isHurewiczFibration_restrictContinuousMap`, `PaperLib.NDRPair.isHurewiczFibration_mappingSpaceEval`.
- `PaperLib.BasedMap.contractibleSpace_of_id_homotopicRel_const`, `PaperLib.HasHomotopyExtensionProperty.id_homotopicRel_const_of_contractibleSpace`, `PaperLib.HasHomotopyExtensionProperty.contractibleSpace_basedMap`, `PaperLib.BasedMap.instContractibleSpaceUnitIntervalZero`, `PaperLib.BasedMap.contractibleSpace_normed`, `PaperLib.BasedMap.not_contractibleSpace_circle_one`.

**Literature-linked results**

- *theorem, exact match* — Homotopy extension property for singleton inclusions in normed spaces and unit spheres, Hurewicz fibration property of basepoint evaluation for NDR basepoints, path transport and target homotopy invariance of RelMap and BasedMap, and contractibility over pointedly contractible cofibration domains. (79 declarations; Hurewicz 1955; Strøm 1966; Strøm 1968; Dold 1963)

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Hurewicz 1955](https://doi.org/10.1073/pnas.41.11.956), *On the concept of fiber space*; [Strøm 1966](https://doi.org/10.7146/math.scand.a-10791), *Note on Cofibrations*; [Strøm 1968](https://doi.org/10.7146/math.scand.a-10877), *Note on Cofibrations II*; [Dold 1963](https://doi.org/10.2307/1970341), *Partitions of Unity in the Theory of Fibrations*


### Free-Loop Symmetries, Dihedral Actions, and Sphere Mapping Spaces

`PaperLib.Topology.CompactOpen.MappingSpace.FreeLoop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactOpen/MappingSpace/FreeLoop.lean) · 110 public theorems · 15 definitions · 1,027 lines

Functoriality, involutive reversal, and circle rotation on `C(Circle, Q)`, `TauCeti.ClosedUnitPath`, and `TauCeti.contractibleLoops`; naturality and reversal intertwining of the Moore free-loop comparison; polar and equatorial involutions on `TauCeti.Sphere2` and `C(TauCeti.Sphere2, Q)`; phase lifting, nullhomotopy, and path-connectedness of higher-sphere circle mapping spaces; and sharpness witnesses on `Circle`.

**Main declarations**

- `PaperLib.ClosedUnitPath.map`, `PaperLib.ClosedUnitPath.symmHomeomorph`, `PaperLib.freeLoopSymmHomeomorph`, `PaperLib.basedMapCircleOneSymmHomeomorph`
- `PaperLib.circleRotateFreeLoop`, `PaperLib.circleRotateFreeLoopMap`, `PaperLib.joined_circleRotateFreeLoop`, `PaperLib.mapContractibleLoops`, `PaperLib.contractibleLoopsSymmHomeomorph`, `PaperLib.circleRotateContractibleLoops`
- `PaperLib.MooreFreeLoopSpace.ofCircleMap_comp`, `PaperLib.MooreFreeLoopSpace.toCircleMap_symm`, `PaperLib.MooreFreeLoopSpace.ofCircleMap_freeLoopSymmHomeomorph`
- `PaperLib.Sphere2.polarReflect`, `PaperLib.Sphere2.equatorialConj`, `PaperLib.basedMapSphere2EquatorialConjHomeomorph`, `PaperLib.ContinuousMap.hasPhaseLift_sphere`, `PaperLib.instPathConnectedSpaceBasedMapSphereCircle`, `PaperLib.ContinuousMap.instPathConnectedSpaceSphereCircle`

**Literature-linked results**

- *theorem, close match* — Dihedral group relations between circle rotation and loop reversal, path-connectedness of circle rotations, compatibility with Moore free loops, and phase lifting and path-connectedness of C(S^n, S^1) for n >= 2. (112 declarations; Whitehead 1978; Hatcher 2002; Spanier 1981)

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Topological-Group Mapping Spaces, Semidirect Splitting Laws, and Path Components

`PaperLib.Topology.CompactOpen.MappingSpace.Group` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactOpen/MappingSpace/Group.lean) · 94 public theorems · 17 definitions · 1,025 lines

For a topological space `B` and a topological group `G`, the compact-open mapping space `C(B, G)` carries pointwise group operations, an unconditional involutive inversion homeomorphism `PaperLib.ContinuousMap.invHomeomorph`, and—whenever `B` is regular (or `G` is commutative)—a full topological-group structure. Evaluation at a basepoint `b₀ : B` and constant maps form continuous monoid homomorphisms splitting on `G`, with normal kernel `PaperLib.basedMapSubgroup B b₀` whose underlying subtype `TauCeti.BasedMap B G b₀ 1` inherits group and topological-group structures.

**Main declarations**

- `PaperLib.ContinuousMap.instInvolutiveInv`, `PaperLib.ContinuousMap.instContinuousInv`, `PaperLib.ContinuousMap.invHomeomorph`, `PaperLib.ContinuousMap.instContinuousMulOfRegularSpace`, `PaperLib.ContinuousMap.instIsTopologicalGroupOfRegularSpace`
- `PaperLib.mappingSpaceEvalMonoidHom`, `PaperLib.mappingSpaceConstMonoidHom`, `PaperLib.mappingSpaceEvalContinuousMonoidHom`, `PaperLib.mappingSpaceConstContinuousMonoidHom`, `PaperLib.basedMapSubgroup`, `PaperLib.isClosed_basedMapSubgroup`
- `PaperLib.BasedMap.instGroup`, `PaperLib.BasedMap.instCommGroup`, `PaperLib.BasedMap.invHomeomorph`, `PaperLib.BasedMap.instIsTopologicalGroupOfRegularSpace`, `PaperLib.BasedMap.instIsTopologicalGroupOfCommGroup`, `PaperLib.BasedMap.mapContinuousMonoidHom`, `PaperLib.BasedMap.leftTranslateHomeomorph`
- `PaperLib.isOpenMap_mappingSpaceEval_group`, `PaperLib.isHurewiczFibration_mappingSpaceEval_group`, `PaperLib.mappingSpaceGroupHomeomorph_mul`, `PaperLib.mappingSpaceGroupHomeomorph_map_mul_iff`, `PaperLib.mappingSpaceCommGroupContinuousMulEquiv`
- `PaperLib.PosRealAffine`, `PaperLib.PosRealAffine.circleLoop`, `PaperLib.exists_mappingSpaceGroupHomeomorph_circle_mul_ne`
- `PaperLib.ZerothHomotopy.prodEquiv`, `PaperLib.zerothHomotopyMappingSpaceGroupEquiv`, `PaperLib.zerothHomotopySphereGroupEquiv`, `PaperLib.sphereGroupHomeomorphIteratedLoopSpace_postcomp`, `PaperLib.zerothHomotopySphereGroupEquiv_postcomp`

**Literature-linked results**

- *theorem, close match* — Topological-group structure on C(B, G) for regular B or commutative G, global Hurewicz-fibration product splitting G x BasedMap(B, G, b_0, 1) ~= C(B, G), conjugation-twisted semidirect multiplication law, and isomorphism pi_0(C(S^k, G)) ~= pi_0(G) x pi_k(G, 1). (120 declarations; Arhangel'skii & Tkachenko 2008; Whitehead 1978; Hatcher 2002; Hurewicz 1955)

**Sources**: [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Hurewicz 1955](https://doi.org/10.1073/pnas.41.11.956), *On the concept of fiber space*


### Additive, Ring, and Product Structures on Free Homotopy Quotients

`PaperLib.Topology.CompactOpen.MappingSpace.HomotopyAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactOpen/MappingSpace/HomotopyAlgebra.lean) · 80 public theorems · 18 definitions · 857 lines

For topological spaces `X` and `Y`, the free homotopy quotient `ContinuousMap.Homotopic.Quotient X Y` represents the set `[X, Y]` of free homotopy classes of continuous maps `C(X, Y)`. Complementing the multiplicative cohomotopy group structure from `PaperLib.Topology.Circle.Bruschlinsky`, this module develops:

1. Pointwise additive operations (`add`, `neg`, `sub`, `nsmul`, `zsmul`) on homotopies and free homotopy relations, together with `AddGroup`, `AddCommGroup`, `Ring`, and `CommRing` instances on `ContinuousMap.Homotopic.Quotient` when the target is a topological additive group or a topological ring.
2. Canonical quotient homomorphisms (`mkAddHom`, `mkRingHom`), explicit kernel characterizations in terms of nullhomotopy to `1` or `0`, and computable First Isomorphism equivalences (`quotientKerMulEquiv`, `quotientKerAddEquiv`, `quotientKerRingEquiv`).
3. Contravariant pullback homomorphisms (`precompAddHom`, `precompRingHom`) and additive-group and ring isomorphisms induced by domain homotopy equivalences `X ≃ₕ X'` (`homotopicQuotientAddEquivLeft`, `homotopicQuotientRingEquivLeft`).
4. Unconditional target-product homotopy characterization (`PaperLib.ContinuousMap.Homotopic.prodMk_iff`), target-product equivalences and algebraic isomorphisms (`prodEquiv`, `prodMulEquiv`, `prodAddEquiv`, `prodRingEquiv`), and contractible-target vanishing (`homotopic_of_contractibleSpace_target`, `instSubsingletonOfContractibleTarget`).
5. The zero-to-one path criterion `PaperLib.contractibleSpace_iff_joined_zero_one` for contractibility of topological spaces with continuous multiplication and `0, 1`, non-nullhomotopy of `1 : C(X, R)` and nontriviality of `[X, R]` over nonempty `X` when `R` is a non-contractible topological ring, and concrete discrete witnesses `ℤ` and `ZMod 2`.

**Main declarations**

- `PaperLib.ContinuousMap.Homotopy.add`, `PaperLib.ContinuousMap.Homotopy.neg`, `PaperLib.ContinuousMap.Homotopy.sub`, `PaperLib.ContinuousMap.Homotopy.nsmul`, `PaperLib.ContinuousMap.Homotopy.zsmul`, `PaperLib.ContinuousMap.Homotopic.add`, `PaperLib.ContinuousMap.Homotopic.neg`, `PaperLib.ContinuousMap.Homotopic.sub`, `PaperLib.ContinuousMap.Homotopic.nsmul`, `PaperLib.ContinuousMap.Homotopic.zsmul`
- `PaperLib.ContinuousMap.Homotopic.prodMk_iff`
- `PaperLib.ContinuousMap.Homotopic.Quotient.instAddGroup`, `PaperLib.ContinuousMap.Homotopic.Quotient.instAddCommGroup`, `PaperLib.ContinuousMap.Homotopic.Quotient.instRing`, `PaperLib.ContinuousMap.Homotopic.Quotient.instCommRing`
- `PaperLib.ContinuousMap.Homotopic.Quotient.mkAddHom`, `PaperLib.ContinuousMap.Homotopic.Quotient.mkRingHom`, `PaperLib.ContinuousMap.Homotopic.Quotient.mem_ker_mkMulHom_iff`, `PaperLib.ContinuousMap.Homotopic.Quotient.quotientKerMulEquiv`, `PaperLib.ContinuousMap.Homotopic.Quotient.mem_ker_mkAddHom_iff`, `PaperLib.ContinuousMap.Homotopic.Quotient.quotientKerAddEquiv`, `PaperLib.ContinuousMap.Homotopic.Quotient.mem_ker_mkRingHom_iff`, `PaperLib.ContinuousMap.Homotopic.Quotient.quotientKerRingEquiv`
- `PaperLib.ContinuousMap.Homotopic.Quotient.precompAddHom`, `PaperLib.ContinuousMap.Homotopic.Quotient.precompRingHom`, `PaperLib.ContinuousMap.HomotopyEquiv.homotopicQuotientAddEquivLeft`, `PaperLib.ContinuousMap.HomotopyEquiv.homotopicQuotientRingEquivLeft`
- `PaperLib.ContinuousMap.Homotopic.Quotient.prodEquiv`, `PaperLib.ContinuousMap.Homotopic.Quotient.prodMulEquiv`, `PaperLib.ContinuousMap.Homotopic.Quotient.prodAddEquiv`, `PaperLib.ContinuousMap.Homotopic.Quotient.prodRingEquiv`
- `PaperLib.ContinuousMap.homotopic_of_contractibleSpace_target`, `PaperLib.ContinuousMap.Homotopic.Quotient.instSubsingletonOfContractibleTarget`
- `PaperLib.contractibleSpace_iff_joined_zero_one`, `PaperLib.ContinuousMap.not_homotopic_one_zero_of_not_contractibleSpace`, `PaperLib.ContinuousMap.Homotopic.Quotient.nontrivial_of_not_contractibleSpace`, `PaperLib.not_contractibleSpace_int`, `PaperLib.not_contractibleSpace_zmod_two`, `PaperLib.ContinuousMap.Homotopic.Quotient.instNontrivialInt`, `PaperLib.ContinuousMap.Homotopic.Quotient.instNontrivialZModTwo`

**Literature-linked results**

- *theorem, exact match* — Induced AddGroup, AddCommGroup, Ring, and CommRing structures on ContinuousMap.Homotopic.Quotient X Y, First Isomorphism identification of [X, Y] modulo nullhomotopic maps, contravariant homotopy-equivalence invariance, and product decompositions. (87 declarations; Spanier 1949; Whitehead 1978; Spanier 1981; Hatcher 2002)

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1949](https://doi.org/10.2307/1969362), *Borsuk's Cohomotopy Groups*


### Weak Homotopy Invariance of Homotopy Fibers and Eventual Deformation Retractions

`PaperLib.Topology.CompactOpen.MappingSpace.HomotopyFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactOpen/MappingSpace/HomotopyFiber.lean) · 23 public theorems · 12 definitions · 869 lines

This module establishes point-set-assumption-free weak homotopy invariance theorems for native compact-open path spaces, loop spaces, and mapping-path homotopy fibers, together with a general weak homotopy equivalence criterion for subspace inclusions admitting an eventual local deformation retraction parameterized by the half-open interval `(0, 1]`:

1. **Path-space and loop-space weak homotopy invariance**: bundled continuous path postcomposition `PaperLib.Path.mapContinuousMap` and `PaperLib.Path.isWeakHomotopyEquivalence_mapContinuousMap`, proving that if `b : C(Y, Y')` is a weak homotopy equivalence, then `PaperLib.Path.mapContinuousMap b y₀ y₁` is a weak homotopy equivalence for all endpoints `y₀, y₁ : Y` (including when `Path y₀ y₁` is empty).
2. **Mapping-path homotopy fibers and Cartesian projection splittings**: functorial weak homotopy invariance `PaperLib.MappingPathFiber.isWeakHomotopyEquivalence_map` across arbitrary universe levels via Serre-fibration fiber comparison, explicit Cartesian second-projection splitting `PaperLib.MappingPathFiber.prodSndHomeomorph` and homotopy equivalence `PaperLib.MappingPathFiber.prodSndHomotopyEquiv`, and weak homotopy equivalence `PaperLib.MappingPathFiber.isWeakHomotopyEquivalence_fst_comp_proj` for split evaluation squares.
3. **Eventual deformation retractions on `(0, 1]`**: the property `PaperLib.ContinuousMap.IsEventualRetractOnIoc`, uniform compact absorption `PaperLib.ContinuousMap.IsEventualRetractOnIoc.exists_forall_mem_of_compact`, weak homotopy equivalence `PaperLib.ContinuousMap.IsEventualRetractOnIoc.isWeakHomotopyEquivalence_subtypeVal` of `(s : Set X) ↪ X`, and concrete positive and negative benchmark witnesses on `ℝ` under linear scaling `PaperLib.ContinuousMap.realScaleIoc`.

**Main definitions**

- `PaperLib.Path.mapContinuousMap`.
- `PaperLib.MappingPathFiber.prodSndHomeomorph`, `PaperLib.MappingPathFiber.prodSndHomotopyEquiv`.
- `PaperLib.ContinuousMap.IsEventualRetractOnIoc`, `PaperLib.ContinuousMap.realScaleIoc`.

**Main results**

- `PaperLib.Path.mapContinuousMap_comp_prepend`, `PaperLib.Path.isWeakHomotopyEquivalence_mapContinuousMap`.
- `PaperLib.MappingPathFiber.isWeakHomotopyEquivalence_map`, `PaperLib.MappingPathFiber.isWeakHomotopyEquivalence_fst_comp_proj`.
- `PaperLib.ContinuousMap.isEventualRetractOnIoc_iff`, `PaperLib.ContinuousMap.IsEventualRetractOnIoc.exists_forall_mem_of_compact`, `PaperLib.ContinuousMap.IsEventualRetractOnIoc.isWeakHomotopyEquivalence_subtypeVal`, `PaperLib.ContinuousMap.isEventualRetractOnIoc_Ioo_realScaleIoc`, `PaperLib.ContinuousMap.isWeakHomotopyEquivalence_subtypeVal_Ioo_neg_one_one`, `PaperLib.ContinuousMap.not_isEventualRetractOnIoc_singleton_zero_realScaleIoc`, `PaperLib.ContinuousMap.not_isEventualRetractOnIoc_Ioo_one_two_realScaleIoc`.

**Literature-linked results**

- *theorem, close match* — Preservation of weak homotopy equivalences under Path.mapContinuousMap and MappingPathFiber.map via Serre-fibration long exact sequences, and weak homotopy equivalence of subspace inclusions admitting an eventual deformation retraction on (0, 1]. (23 declarations; Whitehead 1978; Hatcher 2002; Spanier 1981; Dold 1963)

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Dold 1963](https://doi.org/10.2307/1970341), *Partitions of Unity in the Theory of Fibrations*


### Splitting and Conjoining Function-Space Topologies

`PaperLib.Topology.CompactOpen.SplittingConjoining` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactOpen/SplittingConjoining.lean) · 55 public theorems · 5 definitions · 794 lines

This module develops Arens--Dugundji's theory of splitting (proper) and conjoining (admissible, jointly continuous) topologies on the space `C(X, Y)` of continuous maps between topological spaces `X` and `Y`, compares the compact-open topology `ContinuousMap.compactOpen` with the pointwise topology `PaperLib.ContinuousMap.pointwiseTopology`, establishes the Arens--Dugundji comparison and uniqueness theorem, and proves the Fox--Arens irrational-endpoint clopen-indicator obstruction showing that `C(ℚ, ℝ)` admits no topology that is simultaneously splitting and conjoining.

**Main declarations**

- `PaperLib.ContinuousMap.pointwiseTopology`: the topology of pointwise convergence on `C(X, Y)`, induced from `Pi.topologicalSpace` on `X → Y`.
- `PaperLib.ContinuousMap.compactOpen_le_pointwiseTopology`, `PaperLib.ContinuousMap.compactOpen_eq_pointwiseTopology_of_forall_isCompact_finite`, `PaperLib.ContinuousMap.compactOpen_eq_pointwiseTopology_real_iff`: comparison between the compact-open and pointwise topologies, and the Tychonoff characterization of equality via finiteness of compact subsets.
- `PaperLib.ContinuousMap.ConvergesContinuously`, `PaperLib.ContinuousMap.splittingTopology`: continuous convergence of filters on `C(X, Y)` and the finest splitting topology `τ_split` on `C(X, Y)`.
- `PaperLib.ContinuousMap.IsSplittingTopology`, `PaperLib.ContinuousMap.IsConjoiningTopology`: splitting and conjoining function-space topologies on `C(X, Y)`, together with filter, neighborhood, currying, and lattice closure characterizations, and `PaperLib.ContinuousMap.isConjoiningTopology_pointwiseTopology_real_iff`.
- `PaperLib.ContinuousMap.IsConjoiningTopology.le_of_isSplittingTopology`, `PaperLib.ContinuousMap.eq_of_isSplittingTopology_of_isConjoiningTopology`, `PaperLib.ContinuousMap.IsConjoiningTopology.le_compactOpen`, `PaperLib.ContinuousMap.isConjoiningTopology_compactOpen`, `PaperLib.ContinuousMap.compactOpen_eq_splittingTopology`: Arens--Dugundji comparison, uniqueness, minimality of `compactOpen` among conjoining topologies, and agreement with `splittingTopology` for locally compact pairs.
- `PaperLib.ContinuousMap.not_isConjoiningTopology_pointwiseTopology_real_real`, `PaperLib.ContinuousMap.not_isSplittingTopology_bot_real_real`, `PaperLib.ContinuousMap.not_exists_isSplittingTopology_and_isConjoiningTopology_rat_real`, `PaperLib.ContinuousMap.not_isConjoiningTopology_compactOpen_rat_real`: separation witnesses on `C(ℝ, ℝ)` and the Fox--Arens obstruction on `C(ℚ, ℝ)`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for splitting (proper) and conjoining (admissible) function-space topologies, continuous convergence, and non-existence on C(ℚ, ℝ). (9 declarations; Arens & Dugundji 1951)
- *theorem, close match* — Main theorems and characterizations for splitting (proper) and conjoining (admissible) function-space topologies, continuous convergence, and non-existence on C(ℚ, ℝ). (9 declarations; Arens 1946)
- *theorem, close match* — Main theorems and characterizations for splitting (proper) and conjoining (admissible) function-space topologies, continuous convergence, and non-existence on C(ℚ, ℝ). (10 declarations; Day & Kelly 1970)

**Sources**: Engelking 1989, *General Topology*; [McCoy & Ntantu 1988](https://doi.org/10.1007/bfb0098389), *Topological Properties of Spaces of Continuous Functions*; [Fox 1945](https://doi.org/10.1090/s0002-9904-1945-08370-0), *On topologies for function spaces*; [Arens & Dugundji 1951](https://doi.org/10.2140/pjm.1951.1.5), *Topologies for function spaces*; [Arens 1946](https://doi.org/10.2307/1969087), *A Topology for Spaces of Transformations*; [Day & Kelly 1970](https://doi.org/10.1017/s0305004100045850), *On topological quotient maps preserved by pullbacks or products*


