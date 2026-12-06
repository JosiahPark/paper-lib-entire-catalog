# Compactification

Area `PaperLib.Topology.Compactification` of DeepMind's PaperLib: 27 modules, 1,528 public theorems, 303 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexandroffDuplicate` | 16 | The Alexandroff Duplicate of a Topological Space |
| `Banaschewski` | 24 | Banaschewski Zero-Dimensional Compactification |
| `Basic` | 142 | Hausdorff Compactifications, Remainders, Proper Dominance, and Local Compactness |
| `CechComplete` | 24 | Čech-Complete Spaces |
| `CozeroCompletion` | 32 | Cozero Opens and Dedekind–MacNeille Completion of Open Sets |
| `DieudonneCompletion` | 55 | Dieudonné Completion, $\mu$-Completion, and Weight-Preserving Compactifications |
| `EndSpace` | 32 | The Space of Ends of a Topological Space |
| `EndSpaceCantor` | 13 | Metrizability, Separability, and Cantor-Subspace Embeddings of Freudenthal End Spaces |
| `Equivariant` | 105 | Equivariant Uniformities, Maximal G-Compactifications, and the Roelcke Compactification |
| `FilterClosure` | 63 | Stone--Čech Filter Closures and Coideal Extension |
| `Freudenthal` | 49 | The Freudenthal End Compactification |
| `Gelfand` | 94 | Gelfand Compactifications, Corona Quotients, and Metrizability |
| `GleasonCover/BaireModMeager` | 82 | The Baire-Modulo-Meager Banach Lattice and Gleason Representation |
| `GleasonCover/Basic` | 52 | Dense Complete Boolean Subalgebras, Extremally Disconnected Stone Spectra, and the Gleason Cover |
| `GleasonCover/RieszSpectrum` | 75 | Yosida Spectrum, Closed Unital Sublattice Duality, and Gleason Witnesses |
| `NonstandardInterval` | 94 | Stone--Čech Compactifications of Topological Sums and Non-standard Intervals |
| `Parovichenko` | 22 | Parovichenko's Remainder Theorem and Continuous Images of $\beta\mathbb{N} \setminus \mathbb{N}$ |
| `Poset` | 87 | The Poset, Extremal Reflections, and Complete Semilattice of Hausdorff Compactifications |
| `RayEnds` | 25 | Proper Rays and the Equivalence Between Ray Ends and Freudenthal Ends |
| `Realcompact` | 62 | Stone--Čech Open Extensions, Skljarenko's Boundary Formula, and Hewitt Realcompactification |
| `RemotePoint` | 42 | Remote Points, $R$-Ultrafilters, and Dow's Existence Theorem |
| `Samuel` | 75 | Precompact Replicas and the Samuel Compactification of Uniform Spaces |
| `StoneCechChar` | 61 | Stone--Čech Characterization, Weakly Locally Compact Subspaces, and Ultrafilter Fibre Limits |
| `StoneCechQuotient` | 64 | Stone--Čech Compactifications of Quotients along Closed Discrete Subsets |
| `StoneCechSemigroup` | 32 | Semigroup Structure and Right Ideals on the Stone–Čech Compactification of a Discrete Group |
| `UltrafilterRemainder` | 23 | Free Ultrafilter Remainders, Quotients by Finite Subsets, and Separable Compact Images |
| `Wallman` | 83 | Closed Ultrafilters, the Wallman Space, and Wallman's Normality Theorem |

### The Alexandroff Duplicate of a Topological Space

`PaperLib.Topology.Compactification.AlexandroffDuplicate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/AlexandroffDuplicate.lean) · 16 public theorems · 6 definitions · 377 lines

This module constructs the Alexandroff duplicate $A(X)$ (`TopologicalSpace.AlexandroffDuplicate`) of an arbitrary topological space $X$ (Engelking, *General Topology*, Example 3.1.26). As a set, $A(X) = X \oplus X$, consisting of a primary copy $\mathrm{inl}(X)$ and a duplicate copy $\mathrm{inr}(X)$ of isolated points, where basic open neighborhoods of $\mathrm{inl}(x)$ have the form $\mathrm{inl}(U) \cup \mathrm{inr}(U \setminus \{x\})$ for open neighborhoods $U$ of $x$ in $X$.

**Main definitions**

- `TopologicalSpace.AlexandroffDuplicate`, `TopologicalSpace.AlexandroffDuplicate.inl`, `TopologicalSpace.AlexandroffDuplicate.inr`, `TopologicalSpace.AlexandroffDuplicate.equivSum`: carrier type and canonical maps.
- `TopologicalSpace.AlexandroffDuplicate.instTopologicalSpace`, `TopologicalSpace.AlexandroffDuplicate.isOpen_iff`: Alexandroff duplicate topology and its open-set characterization.

**Main results**

- `TopologicalSpace.AlexandroffDuplicate.isOpen_singleton_inr`, `TopologicalSpace.AlexandroffDuplicate.isOpen_image_inr`, `TopologicalSpace.AlexandroffDuplicate.isClosedEmbedding_inl`, `TopologicalSpace.AlexandroffDuplicate.isOpenMap_inr`: openness of the duplicate copy and closed embedding of the primary copy.
- `TopologicalSpace.AlexandroffDuplicate.instT1Space`, `TopologicalSpace.AlexandroffDuplicate.instT2Space`, `TopologicalSpace.AlexandroffDuplicate.instCompactSpace`: preservation of $T_1$, $T_2$, and compactness.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Engelking's Alexandroff duplicate compactification doubling a Hausdorff space with an open discrete copy. (16 declarations; Engelking 1968)

**Sources**: Engelking 1989, *General Topology*; [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; [Engelking 1968](https://zbmath.org/?q=an%3A0167.21001), *On the double circumference of Alexandroff*


### Banaschewski Zero-Dimensional Compactification

`PaperLib.Topology.Compactification.Banaschewski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/Banaschewski.lean) · 24 public theorems · 8 definitions · 566 lines

This module constructs the Banaschewski compactification $\beta_0 X$ (`TopologicalSpace.Banaschewski`) of an arbitrary topological space $X$ as the closure of the image of $X$ under the evaluation map into the Cantor cube $\{0, 1\}^{\mathcal{B}(X)}$ indexed by the clopen subsets $\mathcal{B}(X)$ of $X$.

**Main declarations**

- `TopologicalSpace.clopenEval`: evaluation of a point of $X$ on all clopen subsets of $X$.
- `TopologicalSpace.Banaschewski`: the Banaschewski compactification $\beta_0 X$.
- `TopologicalSpace.banaschewskiUnit`, `TopologicalSpace.banaschewskiUnit_def`, `TopologicalSpace.continuous_banaschewskiUnit`, `TopologicalSpace.denseRange_banaschewskiUnit`, `TopologicalSpace.isInducing_banaschewskiUnit`, `TopologicalSpace.injective_banaschewskiUnit`, `TopologicalSpace.isDenseEmbedding_banaschewskiUnit`, `TopologicalSpace.isHausdorffCompactification_banaschewskiUnit`: canonical embedding and compactification properties.
- `TopologicalSpace.banaschewskiExtend`, `TopologicalSpace.continuous_banaschewskiExtend`, `TopologicalSpace.banaschewskiExtend_banaschewskiUnit`, `TopologicalSpace.banaschewski_hom_ext`, `TopologicalSpace.banaschewskiExtendMap`: universal continuous extension into compact Hausdorff zero-dimensional spaces.
- `TopologicalSpace.closure_banaschewskiUnit_eq_preimage_true`, `TopologicalSpace.isClopen_closure_banaschewskiUnit_of_isClopen`, `TopologicalSpace.compl_closure_banaschewskiUnit_of_isClopen`, `TopologicalSpace.disjoint_closure_banaschewskiUnit_of_isClopen`, `TopologicalSpace.closure_banaschewskiUnit_inter_of_isClopen`: clopen closure algebra in $\beta_0 X$.
- `TopologicalSpace.zeroDimensionalSpace_onePoint_of_discrete`, `TopologicalSpace.banaschewskiOnePointExtend`, `TopologicalSpace.banaschewskiOnePointExtend_banaschewskiUnit`, `TopologicalSpace.banaschewskiOnePointExtend_unique`: one-point compactification extension for discrete codomains.
- `TopologicalSpace.isEmpty_banaschewski_empty`, `TopologicalSpace.nonempty_banaschewski_nat`, `TopologicalSpace.banaschewskiBoolHomeomorph`: non-degenerate domain witnesses.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Banaschewski's universal zero-dimensional Hausdorff compactification β₀ X via clopen-indicator evaluation. (11 declarations; Banaschewski 1955)
- *theorem, close match* — Main theorems and characterizations for Banaschewski's universal zero-dimensional Hausdorff compactification β₀ X via clopen-indicator evaluation. (12 declarations; Stone 1937)

**Sources**: [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; Johnstone 1982, *Stone spaces*; [Banaschewski 1955](https://doi.org/10.1002/mana.19550130302), *Über nulldimensionale Räume*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### Hausdorff Compactifications, Remainders, Proper Dominance, and Local Compactness

`PaperLib.Topology.Compactification.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/Basic.lean) · 142 public theorems · 26 definitions · 1,097 lines

This module develops Hausdorff compactifications of arbitrary topological spaces on canonical `Mathlib` and `TauCeti` carriers: the universe-polymorphic predicate `TopologicalSpace.IsHausdorffCompactification`, the remainder `TopologicalSpace.compactificationRemainder`, same-universe bundled compactifications `TopologicalSpace.HausdorffCompactification` with unique identity-extending morphisms (`HausdorffCompactification.Hom`), equivalences (`HausdorffCompactification.Equiv`), and the dominance preorder, Tychonoff embeddability and rigidity of already-compact Hausdorff spaces, morphism quotient properness, singleton interior fibers, and proper remainder restrictions, the four-way `List.TFAE` characterizing local compactness via closed remainders, domain-authentic `[Nontrivial]` witnesses on $\mathbb{R}$, $\mathbb{Q} \cap [0, 1]$, and indiscrete `Fin 2`, and trace neighborhood injectivity with the $2^{2^{|X|}}$ cardinal bound and Stone--Čech quotient universe reduction.

**Main declarations**

- `TopologicalSpace.IsHausdorffCompactification`, `TopologicalSpace.compactificationRemainder`, `TopologicalSpace.HausdorffCompactification`, `TopologicalSpace.HausdorffCompactification.Hom`, `TopologicalSpace.HausdorffCompactification.Equiv`: unbundled and bundled Hausdorff compactifications, remainders, unique morphisms, equivalences, and dominance preorder.
- `TopologicalSpace.exists_isHausdorffCompactification_iff_t35Space`, `TopologicalSpace.nonempty_hausdorffCompactification_iff_t35Space`, `TopologicalSpace.IsHausdorffCompactification.homeomorphOfCompactSpace`, `TopologicalSpace.HausdorffCompactification.equivId`: Tychonoff characterization and compact rigidity.
- `TopologicalSpace.IsHausdorffCompactification.eq_of_continuous_comp_eq`, `TopologicalSpace.IsHausdorffCompactification.surjective_of_continuous_comp_eq`, `TopologicalSpace.IsHausdorffCompactification.isProperMap_of_continuous_comp_eq`, `TopologicalSpace.IsHausdorffCompactification.isQuotientMap_of_continuous_comp_eq`, `TopologicalSpace.IsHausdorffCompactification.preimage_singleton_apply_eq`, `TopologicalSpace.IsHausdorffCompactification.remainderRestrict`, `TopologicalSpace.IsHausdorffCompactification.isProperMap_remainderRestrict`: morphism uniqueness, quotient properness, singleton interior fibers, and proper remainder restriction.
- `TopologicalSpace.IsHausdorffCompactification.locallyCompactSpace_tfae`, `TopologicalSpace.IsHausdorffCompactification.locallyCompactSpace_iff_isClosed_remainder`, `TopologicalSpace.RatUnitInterval`, `TopologicalSpace.not_isClosed_remainder_ratUnitInterval`, `TopologicalSpace.not_t35Space_indiscrete_fin_two`: local compactness `List.TFAE` and nontrivial witnesses.
- `TopologicalSpace.traceNhdsSets`, `TopologicalSpace.IsHausdorffCompactification.injective_traceNhdsSets`, `TopologicalSpace.IsHausdorffCompactification.lift_cardinalMk_le`, `TopologicalSpace.IsHausdorffCompactification.toHausdorffCompactification`: trace neighborhood injectivity, $2^{2^{|X|}}$ cardinal bound, and Stone--Čech quotient universe reduction.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Hausdorff compactifications, remainders, dominance morphisms, local compactness criteria, and Stone-Čech universality. (9 declarations; Čech 1937)
- *theorem, close match* — Main theorems and characterizations for Hausdorff compactifications, remainders, dominance morphisms, local compactness criteria, and Stone-Čech universality. (9 declarations; Stone 1937)
- *theorem, close match* — Main theorems and characterizations for Hausdorff compactifications, remainders, dominance morphisms, local compactness criteria, and Stone-Čech universality. (10 declarations; Rayburn 1973)

**Sources**: Engelking 1989, *General Topology*; [Chandler 1976](https://openalex.org/W3086218534), *Hausdorff compactifications*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Tychonoff 1930](https://doi.org/10.1007/bf01782364), *Über die topologische Erweiterung von Räumen*; [Čech 1937](https://doi.org/10.2307/1968839), *On Bicompact Spaces*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*; [Rayburn 1973](https://doi.org/10.2140/pjm.1973.44.707), *On Hausdorff compactifications*


### Čech-Complete Spaces

`PaperLib.Topology.Compactification.CechComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/CechComplete.lean) · 24 public theorems · 1 definitions · 532 lines

This module develops Čech-complete topological spaces (`TopologicalSpace.IsCechCompleteSpace`) on canonical `Mathlib` and `PaperLib` carriers:

1. **Definition and basic invariance**: Čech-completeness as $T_{3\frac{1}{2}}$ spaces whose canonical Stone--Čech image `Set.range (stoneCechUnit : X → StoneCech X)` is a $G_\delta$ subset of `StoneCech X`, together with `@[simp, grind =] isCechCompleteSpace_iff`, `IsCechCompleteSpace.t35Space`, `instIsCechCompleteSpaceOfIsEmpty`, and homeomorphism invariance via `stoneCechCongr`.
2. **Characterization in arbitrary Hausdorff compactifications (Engelking, Thm. 3.9.2)**: a space is Čech-complete if and only if its image is $G_\delta$ in some (equivalently, every) Hausdorff compactification, established across universes using the Stone--Čech comparison quotient map `IsHausdorffCompactification.stoneCechExtensionMap`.
3. **Pseudocompleteness and the Baire property (Aarts--Lutzer 1973; Engelking, Thm. 3.9.3)**: every Čech-complete space is pseudocomplete (`IsCechCompleteSpace.toIsPseudocompleteSpace`) and hence a Baire space (`IsCechCompleteSpace.toBaireSpace`).
4. **Fundamental classes and subspace permanence**: compact Hausdorff, weakly locally compact Hausdorff, locally compact Hausdorff, and completely metrizable spaces are Čech-complete; closed, open, and $G_\delta$ subspaces, finite products, and countable products of Čech-complete spaces remain Čech-complete.
5. **Positive and negative witnesses**: $\mathbb{R}$, $[0, 1]$, and $(0, 1)$ are Čech-complete, whereas $\mathbb{Q}$ and indiscrete `Fin 2` are not Čech-complete.

**Main declarations**

- `TopologicalSpace.IsCechCompleteSpace`, `TopologicalSpace.isCechCompleteSpace_iff`, `TopologicalSpace.IsCechCompleteSpace.t35Space`, `TopologicalSpace.instIsCechCompleteSpaceOfIsEmpty`, `Homeomorph.isCechCompleteSpace`, `Homeomorph.isCechCompleteSpace_iff`: Čech-complete spaces, empty-space instance, and homeomorphism invariance.
- `TopologicalSpace.IsCechCompleteSpace.isGδ_range_of_isHausdorffCompactification`, `TopologicalSpace.IsCechCompleteSpace.of_isHausdorffCompactification_isGδ`, `TopologicalSpace.isCechCompleteSpace_tfae`, `TopologicalSpace.isCechCompleteSpace_iff_forall_isHausdorffCompactification_isGδ`, `TopologicalSpace.isCechCompleteSpace_iff_exists_isHausdorffCompactification_isGδ`: characterization in arbitrary Hausdorff compactifications.
- `TopologicalSpace.IsCechCompleteSpace.toIsPseudocompleteSpace`, `TopologicalSpace.IsCechCompleteSpace.toBaireSpace`: Aarts--Lutzer pseudocompleteness and Baire category theorems.
- `TopologicalSpace.IsCechCompleteSpace.of_t2Space_weaklyLocallyCompactSpace`, `TopologicalSpace.IsCechCompleteSpace.of_t2Space_locallyCompactSpace`, `TopologicalSpace.IsCechCompleteSpace.of_compactSpace`, `TopologicalSpace.IsCechCompleteSpace.of_completelyMetrizableSpace`: fundamental Čech-complete classes.
- `IsClosed.isCechCompleteSpace`, `IsGδ.isCechCompleteSpace`, `IsOpen.isCechCompleteSpace`, `TopologicalSpace.IsCechCompleteSpace.prod`, `TopologicalSpace.IsCechCompleteSpace.pi_countable`: subspace and product permanence.
- `TopologicalSpace.isCechCompleteSpace_real`, `TopologicalSpace.isCechCompleteSpace_unitInterval`, `TopologicalSpace.isCechCompleteSpace_Ioo_zero_one_real`, `TopologicalSpace.not_isCechCompleteSpace_rat`, `TopologicalSpace.not_isCechCompleteSpace_indiscrete_fin_two`: positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Čech-complete spaces, G_δ-in-compactification equivalence, pseudocompleteness and the Baire property, and product/subspace permanence. (8 declarations; Čech 1937)
- *theorem, close match* — Main theorems and characterizations for Čech-complete spaces, G_δ-in-compactification equivalence, pseudocompleteness and the Baire property, and product/subspace permanence. (8 declarations; Aarts & Lutzer 1973)
- *theorem, close match* — Main theorems and characterizations for Čech-complete spaces, G_δ-in-compactification equivalence, pseudocompleteness and the Baire property, and product/subspace permanence. (8 declarations; Oxtoby 1961)

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Čech 1937](https://doi.org/10.2307/1968839), *On Bicompact Spaces*; [Aarts & Lutzer 1973](https://doi.org/10.2140/pjm.1973.48.1), *Pseudo-completeness and the product of Baire spaces*; [Oxtoby 1961](https://doi.org/10.4064/fm-49-2-157-166), *Cartesian products of Baire spaces*


### Cozero Opens and Dedekind–MacNeille Completion of Open Sets

`PaperLib.Topology.Compactification.CozeroCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/CozeroCompletion.lean) · 32 public theorems · 3 definitions · 713 lines

This file develops the distributive lattice `TopologicalSpace.CozeroOpens X` of cozero open subsets of a topological space `X` and proves Bezhanishvili's characterization of when the frame `TopologicalSpace.Opens X` is canonically isomorphic to the Dedekind–MacNeille completion `DedekindCut (CozeroOpens X)`.

**Main definitions**

- `TopologicalSpace.CozeroOpens X`: the subtype of `TopologicalSpace.Opens X` consisting of open subsets that belong to `TopologicalSpace.cozeroSets X`.
- `TopologicalSpace.cozeroOpensToOpens`: the canonical order embedding `CozeroOpens X ↪o Opens X`.
- `TopologicalSpace.IsCanonicalDMCompletionOfCozero X`: the property that `CozeroOpens X` is both join-dense and meet-dense in `Opens X`.

**Main results**

- `TopologicalSpace.isCanonicalDMCompletionOfCozero_iff_exists_orderIso`: `Opens X` is canonically order-isomorphic to `DedekindCut (CozeroOpens X)` via an isomorphism extending `DedekindCut.principal C ↦ (C : Opens X)` if and only if `IsCanonicalDMCompletionOfCozero X`.
- `TopologicalSpace.cozeroOpens_supDense_iff_completelyRegularSpace`: join-density of `CozeroOpens X` in `Opens X` is equivalent to `CompletelyRegularSpace X`.
- `TopologicalSpace.cozeroOpens_infDense_iff_forall_singleton_mem_zeroSets`: for a $T_1$ space `X`, meet-density of `CozeroOpens X` in `Opens X` is equivalent to every singleton being a zero set.
- `TopologicalSpace.isCanonicalDMCompletionOfCozero_iff_closure_singleton_zeroSets`: for an arbitrary topological space `X`, `IsCanonicalDMCompletionOfCozero X` holds if and only if `X` is completely regular and the closure of every singleton is a zero set.
- `TopologicalSpace.isCanonicalDMCompletionOfCozero_iff` and `TopologicalSpace.isCanonicalDMCompletionOfCozero_iff_t35Space`: for a $T_0$ space `X`, `IsCanonicalDMCompletionOfCozero X` holds if and only if `X` is $T_{3\frac{1}{2}}$ (equivalently, completely regular) and every singleton is a zero set.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for lattice of cozero open sets and Bezhanishvili's characterization of when Opens X is its Dedekind-MacNeille completion. (14 declarations; Bezhanishvili, Dashiell, Moshier & Walters-Wayland 2025)
- *theorem, close match* — Main theorems and characterizations for lattice of cozero open sets and Bezhanishvili's characterization of when Opens X is its Dedekind-MacNeille completion. (14 declarations; MacNeille 1937)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Johnstone 1982, *Stone spaces*; [Bezhanishvili, Dashiell, Moshier & Walters-Wayland 2025](https://doi.org/10.1007/s11083-024-09691-9), *Dedekind-MacNeille and Related Completions: Subfitness, Regularity, and Booleanness*; [MacNeille 1937](https://doi.org/10.1090/s0002-9947-1937-1501929-x), *Partially Ordered Sets*


### Dieudonné Completion, $\mu$-Completion, and Weight-Preserving Compactifications

`PaperLib.Topology.Compactification.DieudonneCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/DieudonneCompletion.lean) · 55 public theorems · 6 definitions · 1,121 lines

This module develops the theory of $\mu$-spaces (`TopologicalSpace.IsMuSpace`), the compatible universal (fine) uniformity `TopologicalSpace.universalUniformSpace` on Tychonoff spaces, the canonical topological embedding of the universal-uniformity completion into `StoneCech X` defining the Dieudonné completion $\gamma X$ (`TopologicalSpace.dieudonneCompletion`) and $\mu$-completion $\mu X$ (`TopologicalSpace.muCompletion`), the containment hierarchy $\eta_X(X) \subseteq \mu X \subseteq \gamma X \subseteq \upsilon X$, universal extension properties for $\gamma X$ and $\upsilon X$, realcompactness of $C(K, \mathbb{R})$ for compact metrizable $K$, local compactness of functionally bounded neighborhoods in $\gamma X$, and weight-preserving Tychonoff embeddings into $[0, 1]^\kappa$ (Engelking, *General Topology*, Thms. 3.2.5 and 3.5.2).

**Main declarations**

- `TopologicalSpace.IsMuSpace`: Tychonoff spaces in which every functionally bounded subset has compact closure, with closed-embedding and homeomorphism invariance, compact and complete uniform examples, and non-vacuity witnesses (`TopologicalSpace.isMuSpace_real`, `TopologicalSpace.not_isMuSpace_indiscrete_fin_two`, `TopologicalSpace.not_isMuSpace_firstUncountableOrdinal`).
- `TopologicalSpace.universalUniformSpace`: the compatible `UniformSpace X` generated by `QuasiUniformity.universalSymmetricUniformity X` on any `[T35Space X]`, together with its universal property `TopologicalSpace.uniformContinuous_universalUniformSpace`.
- `TopologicalSpace.dieudonneCompletionMap`, `TopologicalSpace.isEmbedding_dieudonneCompletionMap`, `TopologicalSpace.dieudonneCompletion`, `TopologicalSpace.dieudonneCompletionHomeomorph`: canonical topological embedding of the completion of `(X, universalUniformSpace X)` into `StoneCech X` and its universal extension property `TopologicalSpace.existsUnique_continuous_extension_dieudonneCompletion`.
- `TopologicalSpace.muCompletion`, `TopologicalSpace.isMuSpace_muCompletion`, `TopologicalSpace.muCompletion_subset_dieudonneCompletion`, `TopologicalSpace.dieudonneCompletion_subset_hewittRealcompactification`: the $\mu$-completion $\mu X \subseteq \gamma X \subseteq \upsilon X$ and local compactness of functionally bounded neighborhoods in $\gamma X$.
- `TopologicalSpace.existsUnique_continuous_extension_hewittRealcompactification`, `TopologicalSpace.isRealcompactSpace_continuousMap_real`: universal extension property of $\upsilon X$ and realcompactness of $C(K, \mathbb{R})$ for compact metrizable $K$.
- `TopologicalSpace.exists_isEmbedding_pi_unitInterval_card_le`, `TopologicalSpace.exists_isHausdorffCompactification_topologicalWeight_le`: weight-preserving Tychonoff cube embedding and Hausdorff compactification of weight at most $\max(\aleph_0, w(X))$.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for universal fine uniformity, Dieudonné μ-completion, μ-spaces, and weight-preserving Hausdorff compactifications. (14 declarations; Morita 1970)
- *theorem, close match* — Main theorems and characterizations for universal fine uniformity, Dieudonné μ-completion, μ-spaces, and weight-preserving Hausdorff compactifications. (14 declarations; Dieudonné 1939)

**Sources**: Engelking 1989, *General Topology*; [Isbell 1964](https://doi.org/10.1090/surv/012), *Uniform Spaces*; [Dieudonné 1939](https://doi.org/10.24033/asens.879), *Sur les espaces uniformes complets*; [Morita 1970](https://openalex.org/W1550502132), *Topological completions and M-spaces*


### The Space of Ends of a Topological Space

`PaperLib.Topology.Compactification.EndSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/EndSpace.lean) · 32 public theorems · 7 definitions · 527 lines

This module endows `TauCeti.EndComponents X` with its zero-dimensional cylinder topology and establishes its inverse-limit presentation, Stone-space compactness, proper functoriality, and end-component subset calculus:

1. **The end-space topology on `TauCeti.EndComponents X`**: generated by basic end cylinders `TauCeti.EndComponents.cylinder hK C = {e | e.component hK = C}`. For every topological space `X`, the basic cylinders form a clopen basis and `TauCeti.EndComponents X` is Hausdorff, zero-dimensional, and totally disconnected.
2. **Sequential inverse-limit homeomorphism, compactness, and proper functoriality**: along any cofinal monotone compact sequence `K : ℕ → Set X`, `TauCeti.EndComponents X` is homeomorphic to `TauCeti.DiscreteComponentComplSections K hK` (and to `(TauCeti.componentComplFunctor K hK).sections` when `X` is locally connected and Hausdorff). On preconnected, locally connected, σ-compact, weakly locally compact Hausdorff spaces, `TauCeti.EndComponents X` is compact; Bourbaki-proper maps induce continuous maps on ends and proper homotopy equivalences induce homeomorphisms.
3. **End component subsets**: `TauCeti.EndComponents.componentSet` realizes `e(K) ⊆ X` with nonemptiness, preconnectedness, antitonicity, clopenness in `↥Kᶜ` under local connectedness, and compatibility under proper maps.

**Main declarations**

- `TauCeti.EndComponents.cylinder`, `TauCeti.EndComponents.isTopologicalBasis_cylinders`, `TauCeti.EndComponents.isClopen_cylinder`, `TauCeti.EndComponents.instTopologicalSpace`, `TauCeti.EndComponents.instT2Space`, `TauCeti.EndComponents.instZeroDimensionalSpace`, `TauCeti.EndComponents.instTotallyDisconnectedSpace`.
- `TauCeti.DiscreteComponentComplSections`, `TauCeti.endComponentsHomeomorphDiscreteSections`, `TauCeti.endComponentsHomeomorphSections`, `TauCeti.EndComponents.instCompactSpace`, `TauCeti.EndComponents.continuous_map`, `ContinuousMap.HasProperHomotopyInverse.endComponentsHomeomorph`.
- `TauCeti.EndComponents.componentSet`, `TauCeti.EndComponents.componentSet_nonempty`, `TauCeti.EndComponents.isPreconnected_componentSet`, `TauCeti.EndComponents.componentSet_anti`, `TauCeti.EndComponents.isOpen_componentSet`, `TauCeti.EndComponents.isClopen_preimage_componentSet`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for stone-type zero-dimensional compact topology on Freudenthal end spaces, inverse-limit section homeomorphism, and proper-homotopy invariance. (28 declarations; Freudenthal 1942)

**Sources**: Engelking 1989, *General Topology*; [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; [Freudenthal 1931](https://zbmath.org/?q=an%3A0002.05603), *Über die Enden topologischer Räume und Gruppen*; [Freudenthal 1942](https://doi.org/10.2307/1968869), *Neuaufbau Der Endentheorie*


### Metrizability, Separability, and Cantor-Subspace Embeddings of Freudenthal End Spaces

`PaperLib.Topology.Compactification.EndSpaceCantor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/EndSpaceCantor.lean) · 13 public theorems · 1 definitions · 279 lines

This module establishes closed topological embeddings of compact, Hausdorff, zero-dimensional, second-countable spaces into the dyadic Cantor cube `ℕ → Bool` and the ternary Cantor set `cantorSet ⊆ ℝ`, and specializes them to Freudenthal end spaces `TauCeti.EndComponents X`:

1. **Cantor closed-embedding theorem**: for every compact, Hausdorff, zero-dimensional, second-countable space `Y`, the clopen indicator map `PaperLib.clopenIndicatorMap` along a countable enumeration of `TopologicalSpace.Clopens Y` gives a closed embedding into `ℕ → Bool` and into `↥cantorSet`, showing `Y` is separable, metrizable, and homeomorphic to a closed subset of `cantorSet`.
2. **Countability of open-set components**: in any locally connected, second-countable space `X`, every family of pairwise disjoint nonempty open sets is countable, and every open subset `U ⊆ X` has countably many connected components.
3. **Freudenthal end space `TauCeti.EndComponents X`**: when `X` is Hausdorff, weakly locally compact, locally connected, preconnected, and second-countable, `TauCeti.EndComponents X` is second-countable, separable, metrizable, and admits a closed embedding into `↥cantorSet`.

**Main declarations**

- `PaperLib.clopenIndicatorMap`
- `PaperLib.isClosedEmbedding_nat_bool_of_zeroDimensional`
- `PaperLib.isClosedEmbedding_cantorSet_of_zeroDimensional`
- `PaperLib.exists_isClosed_subset_cantorSet_homeomorph`
- `PaperLib.countable_connectedComponents_compl_of_secondCountable_locallyConnected`
- `PaperLib.secondCountableTopology_endComponents`
- `PaperLib.separableSpace_endComponents`
- `PaperLib.metrizableSpace_endComponents`
- `PaperLib.exists_isClosedEmbedding_endComponents_cantorSet`
- `PaperLib.exists_isClosed_cantorSet_homeomorph_endComponents`

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Freudenthal 1942](https://doi.org/10.2307/1968869), *Neuaufbau Der Endentheorie*; [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*


### Equivariant Uniformities, Maximal G-Compactifications, and the Roelcke Compactification

`PaperLib.Topology.Compactification.Equivariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/Equivariant.lean) · 105 public theorems · 30 definitions · 1,415 lines

Flags: 4 formalization caveats

This module develops Megrelishvili's theory of equiuniformities and `G`-Tychonoff spaces, Samuel-type equivariant extensions of continuous group actions, the universal maximal `G`-compactification `MaximalGCompactification G X`, involutive conjugate actions (`invAction`), and the Roelcke compactification `RoelckeCompactification G` under standard Lean axioms:

1. **Equiuniformities, `G`-Tychonoff spaces, and precompact replicas**: `IsEquiuniformity G u` combines uniform continuity of translations `g • ·` with identity-neighborhood uniform displacement; we prove one-sided and bilateral entourage-translation criteria, automatic joint continuity `IsEquiuniformity.continuousSMul`, compactness automaticity `isEquiuniformity_of_compactSpace`, stability under `comap`, `inf`, `sInf`, and `precompactReplica`, and construct `maximalEquiuniformity G X` on `IsGTychonoffSpace G X`.
2. **Continuous extension of group actions and `MaximalGCompactification`**: `mulActionOfDenseRange` and `continuousMulAction_of_denseRange` extend monoid actions along dense maps into Hausdorff spaces; every equiuniformity induces a continuous `G`-action on `UniformSpace.SamuelCompactification u`; and `MaximalGCompactification G X` is the universal compact Hausdorff `G`-space receiving continuous `G`-equivariant maps from `G`-Tychonoff `X`.
3. **Involutive conjugate actions and inverse equiuniformities**: for an involution `s : X → X`, `invAction s g x = s (g • s x)` defines a dual `G`-action with `(invAction s)* = (· • ·)`, equivariance transfer, pullback `IsEquiuniformity.comap_involutive`, and `u ⊓ u.comap s`.
4. **Topological group self-actions and `RoelckeCompactification`**: for left multiplication on a topological group `G`, `rightUniformSpace G = maximalEquiuniformity G G`, while `twoSidedUniformSpace G` is an equiuniformity iff `IsSINGroup G`. Meanwhile, `roelckeUniformSpace G` is an equiuniformity for `(g, h) ↦ g * h` and `(g, h) ↦ h * g⁻¹`, bi-equivariant maps are Roelcke-uniformly continuous, and `RoelckeCompactification G` dominates all `IsInvolutiveGCompactification` and `IsBiEquivariantCompactification` compactifications of `G`, coinciding with `MaximalGCompactification G G` when `IsSINGroup G`.
5. **Nontrivial witnesses**: `Circle`, `Multiplicative ℝ`, `Multiplicative ℤ`, and `GL(2, ℝ)`.

**Main declarations**

- `TopologicalSpace.IsEquiuniformity`, `TopologicalSpace.IsEquiuniformity.continuousSMul`, `TopologicalSpace.isEquiuniformity_of_compactSpace`, `TopologicalSpace.IsEquiuniformity.comap`, `TopologicalSpace.IsEquiuniformity.inf`, `TopologicalSpace.IsEquiuniformity.sInf`, `TopologicalSpace.IsEquiuniformity.precompactReplica`, `TopologicalSpace.IsGTychonoffSpace`, `TopologicalSpace.maximalEquiuniformity`
- `TopologicalSpace.mulActionOfDenseRange`, `TopologicalSpace.continuousMulAction_of_denseRange`, `TopologicalSpace.isEquiuniformity_samuelCompactification`, `TopologicalSpace.MaximalGCompactification`, `TopologicalSpace.maximalGCompactificationUnit`, `TopologicalSpace.MaximalGCompactification.extend`
- `TopologicalSpace.invAction`, `TopologicalSpace.invActionSMul`, `TopologicalSpace.invActionMulAction`, `TopologicalSpace.continuousSMul_invAction`, `TopologicalSpace.map_invAction`, `TopologicalSpace.IsEquiuniformity.comap_involutive`, `TopologicalSpace.IsEquiuniformity.inf_comap_involutive`
- `TopologicalSpace.isEquiuniformity_rightUniformSpace`, `TopologicalSpace.maximalEquiuniformity_self_eq_rightUniformSpace`, `TopologicalSpace.isEquiuniformity_twoSidedUniformSpace_iff_isSINGroup`, `TopologicalSpace.isEquiuniformity_roelckeUniformSpace`, `TopologicalSpace.isEquiuniformity_roelckeUniformSpace_invAction`, `TopologicalSpace.uniformContinuous_roelcke_of_biEquivariant`, `TopologicalSpace.RoelckeCompactification`, `TopologicalSpace.roelckeUnit`, `TopologicalSpace.roelckeInv`, `TopologicalSpace.IsGCompactification`, `TopologicalSpace.IsBiEquivariantCompactification`, `TopologicalSpace.IsInvolutiveGCompactification`, `TopologicalSpace.le_roelckeCompactification_of_isBiEquivariantCompactification`, `TopologicalSpace.maximalGCompactificationEquivRoelckeOfSIN`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for equiuniformities, G-Tychonoff spaces, Brook's maximal G-compactification (greatest ambit), and the Roelcke bi-equivariant compactification. (9 declarations; Brook 1970)
- *theorem, close match* — Main theorems and characterizations for equiuniformities, G-Tychonoff spaces, Brook's maximal G-compactification (greatest ambit), and the Roelcke bi-equivariant compactification. (9 declarations; Ellis 1958)
- *theorem, close match* — Main theorems and characterizations for equiuniformities, G-Tychonoff spaces, Brook's maximal G-compactification (greatest ambit), and the Roelcke bi-equivariant compactification. (10 declarations; Samuel 1948)

**Sources**: [Roelcke & Dierolf 1982](https://openalex.org/W1560400777), *Uniform Structures on Topological Groups and Their Quotients*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Brook 1970](https://doi.org/10.1007/bf01691107), *A construction of the greatest ambit*; [Ellis 1958](https://doi.org/10.2140/pjm.1958.8.401), *Distal transformation groups*; [Samuel 1948](https://doi.org/10.1090/s0002-9947-1948-0025717-6), *Ultrafilters and Compactification of Uniform Spaces*


### Stone--Čech Filter Closures and Coideal Extension

`PaperLib.Topology.Compactification.FilterClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/FilterClosure.lean) · 63 public theorems · 5 definitions · 520 lines

This module develops the Stone--Čech filter-closure correspondence and coideal ultrafilter extension machinery on `Ultrafilter S` (the Stone--Čech compactification $\beta S$ of a discrete type `S`):

1. **Filter closures (`Ultrafilter.filterClosed`)**: for `K : Filter S`, the closed compact subset $\overline{K} = \{ p \in \beta S : p \le K \}$ (in Mathlib's reverse-inclusion order on filters, i.e. $\{ p \in \beta S : K \subseteq p \}$ as set collections), with intersection characterizations, closedness, compactness, nonemptiness iff `K.NeBot`, monotonicity, and values at `⊥`, `⊤`, `𝓟 s`, `pure a`, `⊓`, `⊔`, `⨅`, and `sInf`.
2. **Coideals (`Ultrafilter.coideal`)**: the dual family $\mathcal{L}(K) = \{ A \subseteq S : A^c \notin K \}$ of `K`-frequently-hit sets, equivalences with `(K ⊓ 𝓟 A).NeBot` and intersecting every member of `K`, upward closure, partition regularity, and specialization to `⊥`, `⊤`, `𝓟 s`, and single ultrafilters.
3. **Coideal ultrafilter extension**: the characterization of `filterClosed K` as the ultrafilters contained in `coideal K`, and the extension theorem producing `p ∈ filterClosed K` extending any intersection-closed family `ℬ ⊆ coideal K` when `K.NeBot`.
4. **Inverse map and closed/compact bijections**: `Ultrafilter.ofClosed C = ⨆ p ∈ C, (p : Filter S)` (set-theoretic intersection of ultrafilters in `C`), `filterClosed (ofClosed C) = closure C`, `ofClosed (filterClosed K) = K`, and the equivalences `Ultrafilter.filterClosedClosedEquiv` and `Ultrafilter.filterClosedCompactEquiv`.
5. **Concrete witnesses on `ℕ`**: `Filter.cofinite` witnesses nonemptiness via `Filter.hyperfilter ℕ`, exclusion of `pure 0`, membership of `{ n : ℕ | Even n }` in `coideal Filter.cofinite`, exclusion of `{0}`, and sharpness of binary-intersection closure.

**Main declarations**

- `Ultrafilter.filterClosed`, `Ultrafilter.filterClosed_def`, `Ultrafilter.mem_filterClosed_iff`, `Ultrafilter.filterClosed_eq_iInter`, `Ultrafilter.isClosed_filterClosed`, `Ultrafilter.isCompact_filterClosed`, `Ultrafilter.nonempty_filterClosed_iff`, `Ultrafilter.filterClosed_mono`, `Ultrafilter.filterClosed_bot`, `Ultrafilter.filterClosed_top`, `Ultrafilter.filterClosed_principal`, `Ultrafilter.filterClosed_principal_eq_closure`.
- `Ultrafilter.coideal`, `Ultrafilter.coideal_def`, `Ultrafilter.mem_coideal_iff`, `Ultrafilter.mem_coideal_iff_forall_inter_nonempty`, `Ultrafilter.univ_mem_coideal`, `Ultrafilter.empty_notMem_coideal`, `Ultrafilter.coideal_mono`.
- `Ultrafilter.filterClosed_eq_subset_coideal`, `Ultrafilter.mem_filterClosed_iff_subset_coideal`, `Ultrafilter.exists_mem_filterClosed_of_inter_closed`.
- `Ultrafilter.ofClosed`, `Ultrafilter.ofClosed_def`, `Ultrafilter.mem_ofClosed_iff`, `Ultrafilter.ofClosed_mono`, `Ultrafilter.ofClosed_filterClosed`, `Ultrafilter.filterClosed_ofClosed`, `Ultrafilter.filterClosed_ofClosed_of_isClosed`, `Ultrafilter.neBot_ofClosed_iff`, `Ultrafilter.filterClosedClosedEquiv`, `Ultrafilter.filterClosedCompactEquiv`.
- `Ultrafilter.hyperfilter_mem_filterClosed_cofinite`, `Ultrafilter.nonempty_filterClosed_cofinite`, `Ultrafilter.pure_zero_notMem_filterClosed_cofinite`, `Ultrafilter.even_mem_coideal_cofinite`, `Ultrafilter.odd_mem_coideal_cofinite`, `Ultrafilter.singleton_zero_notMem_coideal_cofinite`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for order-reversing bijection between filters on S and closed subsets of Ultrafilter S together with coideal ultrafilter extensions. (14 declarations; Hindman 1979)
- *theorem, close match* — Main theorems and characterizations for order-reversing bijection between filters on S and closed subsets of Ultrafilter S together with coideal ultrafilter extensions. (14 declarations; Stone 1937)

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Čech Compactification*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Hindman 1979](https://doi.org/10.1007/bfb0062706), *Ultrafilters and combinatorial number theory*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### The Freudenthal End Compactification

`PaperLib.Topology.Compactification.Freudenthal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/Freudenthal.lean) · 49 public theorems · 12 definitions · 725 lines

Building on the zero-dimensional end-space topology on `TauCeti.EndComponents X` (`PaperLib.Topology.Compactification.EndSpace`), this module constructs Freudenthal's 1931 end compactification `FreudenthalEndSpace X` (`X ⊕ TauCeti.EndComponents X`):

1. **Topological well-definedness and dense open embedding**: `FreudenthalEndSpace X` is equipped with the Freudenthal topology via `FreudenthalEndSpace.basicNhds`. For every topological space `X`, `FreudenthalEndSpace.inl : X → FreudenthalEndSpace X` is a dense open embedding.
2. **Subspace topology on the remainder**: `FreudenthalEndSpace.inr` is continuous onto the closed remainder `(range inl)ᶜ` unconditionally, and on locally connected Hausdorff spaces it is a closed topological embedding inducing `FreudenthalEndSpace.endComponentsHomeomorphRemainder`.
3. **Compactness, Hausdorffness, and `ℝ` specialization**: on locally connected weakly locally compact Hausdorff spaces `FreudenthalEndSpace X` is Hausdorff, and when `X` is also preconnected and σ-compact it is compact; for `X = ℝ`, `freudenthalRealHomeomorphEReal` identifies `FreudenthalEndSpace ℝ ≃ₜ EReal` with a two-point remainder.
4. **Proper functoriality**: every Bourbaki-proper map `f : C(X, Y)` into a weakly locally compact σ-compact space `Y` extends continuously to `FreudenthalEndSpace.map f hf`.

**Main declarations**

- `FreudenthalEndSpace`, `FreudenthalEndSpace.inl`, `FreudenthalEndSpace.inr`, `FreudenthalEndSpace.elim`, `FreudenthalEndSpace.basicNhds`, `FreudenthalEndSpace.instTopologicalSpace`.
- `FreudenthalEndSpace.isOpen_basicNhds`, `FreudenthalEndSpace.isOpenEmbedding_inl`, `FreudenthalEndSpace.denseRange_inl`, `FreudenthalEndSpace.isDenseEmbedding_inl`, `FreudenthalEndSpace.continuous_inr`, `FreudenthalEndSpace.isClosedEmbedding_inr`, `FreudenthalEndSpace.endComponentsHomeomorphRemainder`.
- `FreudenthalEndSpace.instT2Space`, `FreudenthalEndSpace.instCompactSpace`, `FreudenthalEndSpace.map`, `freudenthalRealHomeomorphEReal`, `FreudenthalEndSpace.natCard_compl_range_inl_real`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Freudenthal end compactification X ⊔ EndComponents X, Hausdorffness and compactness criteria, and identification γℝ ≃ₜ EReal. (28 declarations; Freudenthal 1942)

**Sources**: [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; Engelking 1989, *General Topology*; [Freudenthal 1931](https://zbmath.org/?q=an%3A0002.05603), *Über die Enden topologischer Räume und Gruppen*; [Freudenthal 1942](https://doi.org/10.2307/1968869), *Neuaufbau Der Endentheorie*


### Gelfand Compactifications, Corona Quotients, and Metrizability

`PaperLib.Topology.Compactification.Gelfand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/Gelfand.lean) · 94 public theorems · 15 definitions · 1,441 lines

This module develops the Gelfand compactification $\Delta(A) = \mathrm{characterSpace}\ \mathbb{C}\ A$ of a norm-closed unital $C^*$-subalgebra $A \subseteq C_b(X, \mathbb{C})$, separation criteria for Hausdorff compactifications, coarse corona quotient identifications, inclusion and pullback functoriality, and second-countability / metrizability transfer for compactifications and countable inverse limits.

**Main declarations**

- **Core & extension**: `TopologicalSpace.GelfandCompactification`, `TopologicalSpace.gelfandEvalMap`, `TopologicalSpace.gelfandUnit`, `TopologicalSpace.gelfandRemainder`, `TopologicalSpace.gelfandExtension`, `TopologicalSpace.denseRange_gelfandUnit`, `TopologicalSpace.eq_gelfandExtension_of_comp_gelfandUnit`, `TopologicalSpace.mem_iff_exists_continuous_extension`.
- **Separation & Hausdorff compactifications**: `TopologicalSpace.isInducing_gelfandUnit`, `TopologicalSpace.injective_gelfandUnit`, `TopologicalSpace.isHausdorffCompactification_gelfandUnit`, `TopologicalSpace.gelfandHausdorffCompactification`, `TopologicalSpace.isHausdorffCompactification_gelfandUnit_of_coarseVanishingIdeal`, `TopologicalSpace.isHausdorffCompactification_gelfandUnit_higson`.
- **Corona & quotient**: `TopologicalSpace.isOpen_range_gelfandUnit`, `TopologicalSpace.isClosed_gelfandRemainder`, `TopologicalSpace.isCompact_gelfandRemainder`, `TopologicalSpace.tendsto_cocompact_zero_iff_eq_zero_on_gelfandRemainder`, `TopologicalSpace.vanishesAtCoarseInfinity_iff_eq_zero_on_gelfandRemainder`, `TopologicalSpace.quotientCharacterSpaceHomeomorph`, `TopologicalSpace.gelfandRemainderHomeomorph`.
- **Functoriality**: `TopologicalSpace.gelfandInclusionMap`, `TopologicalSpace.surjective_gelfandInclusionMap`, `TopologicalSpace.gelfandInclusionHom`, `TopologicalSpace.gelfandInclusionRemainderMap`, `TopologicalSpace.gelfandPullbackStarAlgHom`, `TopologicalSpace.gelfandCompactificationMap`, `TopologicalSpace.range_gelfandCompactificationMap`, `TopologicalSpace.injective_gelfandCompactificationMap`, `TopologicalSpace.isClosedEmbedding_gelfandCompactificationMap`.
- **Metrizability**: `TopologicalSpace.secondCountableTopology_of_continuous_surjective`, `TopologicalSpace.metrizableSpace_of_continuous_surjective`, `TopologicalSpace.metrizableSpace_of_iUnion_secondCountable`, `TopologicalSpace.IsHausdorffCompactification.metrizableSpace_of_remainder`, `TopologicalSpace.IsHausdorffCompactification.secondCountableTopology_of_remainder`, `Topology.DirectedInverseLimit.instSecondCountableTopology_nat`, `Topology.DirectedInverseLimit.metrizableSpace_directedInverseLimit_nat`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Gelfand character-space compactifications of unital C*-subalgebras of C_b(X, ℂ), corona quotient spectra, and inverse-limit metrizability. (14 declarations; Gelfand & Neumark 1994)
- *theorem, close match* — Main theorems and characterizations for Gelfand character-space compactifications of unital C*-subalgebras of C_b(X, ℂ), corona quotient spectra, and inverse-limit metrizability. (14 declarations; Stone 1937)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Gelfand & Neumark 1994](https://doi.org/10.1090/conm/167/16), *On the imbedding of normed rings into the ring of operators in Hilbert space*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### The Baire-Modulo-Meager Banach Lattice and Gleason Representation

`PaperLib.Topology.Compactification.GleasonCover.BaireModMeager` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/GleasonCover/BaireModMeager.lean) · 82 public theorems · 19 definitions · 1,173 lines

This module constructs the Baire-modulo-meager Banach lattice on a topological measurable space and establishes its isometric lattice equivalence with continuous functions on the Gleason cover:

1. **Bounded Borel functions and residual quotient**: `BoundedBorelFun X`, the quotient `BaireModMeager X := Quotient (BoundedBorelFun.residualSetoid X)` under equality modulo meager sets (`=ᵇ`), its vector lattice structure, and completeness under the essential supremum norm modulo meager sets.
2. **Continuous embedding and Gleason representation**: the isometric embedding `BaireModMeager.ofContinuousMap`, the isometric unital lattice equivalence `BaireModMeager.equivContinuousMapGleason : BaireModMeager X ≃ₗᵢ[ℝ] C(GleasonCover X, ℝ)`, and its intertwining with `TopologicalSpace.gleasonCoverMap`.
3. **Category-preserving functoriality**: `TopologicalSpace.IsCategoryPreserving`, automatic category preservation for `IsIrreducibleMap` and homeomorphisms, contractive pullbacks `BaireModMeager.comap`, and homeomorphism transport `BaireModMeager.mapHomeomorph`.

**Main declarations**

- `BoundedBorelFun`, `BoundedBorelFun.residualSetoid`, `BaireModMeager`, `BaireModMeager.ofContinuousMap`, `BaireModMeager.toContinuousGleasonLI`, `BaireModMeager.equivContinuousMapGleason`, `BaireModMeager.equivContinuousMapGleason_ofContinuousMap`
- `TopologicalSpace.IsCategoryPreserving`, `TopologicalSpace.IsIrreducibleMap.isCategoryPreserving`, `BaireModMeager.comap`, `BaireModMeager.mapHomeomorph`, `BaireModMeager.equivContinuousMapGleason_mapHomeomorph`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Banach lattice of bounded Borel functions modulo meager sets on a Baire space and its isometric isomorphism onto C(GleasonCover X, ℝ). (14 declarations; Kakutani 1941)
- *theorem, close match* — Main theorems and characterizations for Banach lattice of bounded Borel functions modulo meager sets on a Baire space and its isometric isomorphism onto C(GleasonCover X, ℝ). (14 declarations; Oxtoby 1961)

**Sources**: [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Gleason 1958](https://doi.org/10.1215/ijm/1255454110), *Projective topological spaces*; [Kakutani 1941](https://doi.org/10.2307/1968778), *Concrete Representation of Abstract (M)-Spaces (A characterization of the space of continuous functions)*; [Oxtoby 1961](https://doi.org/10.4064/fm-49-2-157-166), *Cartesian products of Baire spaces*


### Dense Complete Boolean Subalgebras, Extremally Disconnected Stone Spectra, and the Gleason Cover

`PaperLib.Topology.Compactification.GleasonCover.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/GleasonCover/Basic.lean) · 52 public theorems · 12 definitions · 666 lines

This module develops the order-theoretic and topological foundations of Stonean spaces and the Gleason cover:

1. **Dense complete Boolean subalgebras and extremally disconnected Stone spectra**: Koppelberg's surjectivity theorem for order-dense complete Boolean embeddings/subalgebras and Stone duality for extremally disconnected spaces.
2. **Regular open duality and the Gleason cover**: order duality with `RegularCloseds`, the Gleason cover `GleasonCover X := StoneSpectrum (RegularOpen X)`, the irreducible covering map `gleasonCoverMap`, functoriality and universal lifting along `IsIrreducibleMap`, rigidity on extremally disconnected spaces, and homeomorphism actions.

**Main declarations**

- `OrderEmbedding.surjective_of_dense_of_isLUB`, `OrderEmbedding.orderIsoOfDenseComplete`, `BooleanAlgebra.surjective_of_injective_of_dense`, `BooleanSubalgebra.eq_top_of_dense_of_isLUB`, `BooleanSubalgebra.eq_top_of_dense_complete`, `BooleanAlgebra.eq_top_of_dense_complete`
- `StoneSpectrum.homeomorphOfOrderIso`, `StoneSpectrum.closure_eq_basicSet_sSup`, `StoneSpectrum.closure_iUnion_basicSet`, `StoneSpectrum.instExtremallyDisconnected`, `StoneSpectrum.extremallyDisconnected_iff_isLUB`
- `TopologicalSpace.RegularCloseds.orderIsoRegularOpen`, `TopologicalSpace.Clopens.toRegularOpen`, `TopologicalSpace.GleasonCover`, `TopologicalSpace.gleasonCoverMap`, `TopologicalSpace.isIrreducibleMap_gleasonCoverMap`, `TopologicalSpace.IsIrreducibleMap.regularOpenOrderIso`, `TopologicalSpace.IsIrreducibleMap.gleasonCoverHomeomorph`, `TopologicalSpace.IsIrreducibleMap.gleasonCoverLift`, `TopologicalSpace.gleasonCoverHomeomorphOfExtremallyDisconnected`, `TopologicalSpace.RegularOpen.mapHomeomorph`, `TopologicalSpace.GleasonCover.mapHomeomorph`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for regular-open Boolean algebra, extremally disconnected Stone spectrum, and Gleason's projective cover π_X : GleasonCover X → X. (9 declarations; Gleason 1958)
- *theorem, close match* — Main theorems and characterizations for regular-open Boolean algebra, extremally disconnected Stone spectrum, and Gleason's projective cover π_X : GleasonCover X → X. (9 declarations; Woods 1971)
- *theorem, close match* — Main theorems and characterizations for regular-open Boolean algebra, extremally disconnected Stone spectrum, and Gleason's projective cover π_X : GleasonCover X → X. (10 declarations; Stone 1937)

**Sources**: [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Gleason 1958](https://doi.org/10.1215/ijm/1255454110), *Projective topological spaces*; [Woods 1971](https://doi.org/10.2140/pjm.1971.37.545), *Co-absolutes of remainders of Stone-Čech compactifications*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### Yosida Spectrum, Closed Unital Sublattice Duality, and Gleason Witnesses

`PaperLib.Topology.Compactification.GleasonCover.RieszSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/GleasonCover/RieszSpectrum.lean) · 75 public theorems · 17 definitions · 871 lines

This module develops Yosida's representation and contravariant spectral duality for closed unital vector sublattices of `C(K, ℝ)` alongside nontriviality and sharpness witnesses for the Gleason cover, category-preserving maps, and closed unital sublattices:

1. **Closed unital sublattices and unital Riesz homomorphisms**: `ContinuousMap.ClosedUnitalSublattice`, its complete lattice structure, `ContinuousMap.UnitalRieszHom`, contractivity, and isometry of injective unital Riesz homomorphisms.
2. **Yosida spectrum and duality**: the weak$^*$-compact Hausdorff `ContinuousMap.RieszSpectrum L`, surjectivity of point evaluation `evalSpectrum`, Yosida's representation theorem `yosidaEquiv : L ≃ₗᵢ[ℝ] C(RieszSpectrum L, ℝ)`, contravariant spectral functoriality, and spatial recovery `K ≃ₜ RieszSpectrum (⊤ : ClosedUnitalSublattice K)` for compact Hausdorff `K`.
3. **Witnesses**: homeomorphic Gleason cover on `Bool`, non-extremal disconnectedness and non-injective Gleason covering map on $[0, 1]$, a continuous map on $[0, 1]$ failing `IsCategoryPreserving`, and nontriviality `⊥ < ⊤` of `ClosedUnitalSublattice` on $[0, 1]$.

**Main declarations**

- `ContinuousMap.ClosedUnitalSublattice`, `ContinuousMap.UnitalRieszHom`, `ContinuousMap.RieszSpectrum`, `ContinuousMap.RieszSpectrum.evalSpectrum`, `ContinuousMap.RieszSpectrum.evalSpectrum_surjective`, `ContinuousMap.RieszSpectrum.yosidaEquiv`, `ContinuousMap.RieszSpectrum.ofLE`, `ContinuousMap.RieszSpectrum.comap`, `ContinuousMap.RieszSpectrum.comapHomeomorph`, `ContinuousMap.RieszSpectrum.evalHomeomorph`
- `TopologicalSpace.gleasonCoverBoolHomeomorph`, `TopologicalSpace.extremallyDisconnected_gleasonCover_Icc_zero_one`, `TopologicalSpace.not_extremallyDisconnected_Icc_zero_one`, `TopologicalSpace.not_injective_gleasonCoverMap_Icc_zero_one`, `TopologicalSpace.not_isCategoryPreserving_const_Icc_zero_one`, `ContinuousMap.ClosedUnitalSublattice.bot_lt_top_Icc_zero_one`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Kakutani-Yosida Riesz-spectrum duality for closed unital vector sublattices of C(K, ℝ) and Gleason cover witnesses. (14 declarations; Kakutani 1941)
- *theorem, close match* — Main theorems and characterizations for Kakutani-Yosida Riesz-spectrum duality for closed unital vector sublattices of C(K, ℝ) and Gleason cover witnesses. (14 declarations; Gleason 1958)

**Sources**: [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Yosida 1941](https://doi.org/10.3792/pia/1195578821), *On vector lattice with a unit*; [Kakutani 1941](https://doi.org/10.2307/1968778), *Concrete Representation of Abstract (M)-Spaces (A characterization of the space of continuous functions)*; [Gleason 1958](https://doi.org/10.1215/ijm/1255454110), *Projective topological spaces*


### Stone--Čech Compactifications of Topological Sums and Non-standard Intervals

`PaperLib.Topology.Compactification.NonstandardInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/NonstandardInterval.lean) · 94 public theorems · 19 definitions · 1,490 lines

This module develops the theory of Stone--Čech compactifications of disjoint topological sums $\bigoplus_{i \in I} K_i$ (`Σ i : I, K i`) and non-standard unit intervals $\mathbb{I}_U$ ($U \in \mathrm{Ultrafilter}\ I$), on canonical `Mathlib` and `PaperLib` carriers:

1. **Topological sums and their Stone--Čech fibers (Hart Cor. 2.2)**:
- Separation and local compactness of `Σ i : I, K i` (`normalSpace_sigma`, `t4Space_sigma`, `locallyCompactSpace_sigma`), the canonical subsum `sigmaSubsum`, and the Stone--Čech projection `sigmaBetaProj : StoneCech (Σ i : I, K i) → Ultrafilter I` extending `sigmaPureFst : (Σ i : I, K i) → Ultrafilter I`.
- Exact description of fibers `sigmaFibre K U := sigmaBetaProj K ⁻¹' {U}` as ultrafilter set limits $\bigcap_{J \in U} \overline{\bigcup_{i \in J} K_i}$, ultralimit points `sigmaUltralimit x U` as the unique point of $K_U \cap \overline{\{x_i \mid i \in I\}}$, and remainder preservation for compact summands.
- Connectedness and continuum structure of fibers (`isContinuum_sigmaFibre`, `connectedComponent_eq_sigmaFibre`), ultralimit equality (`sigmaUltralimit_eq_iff`), unconditional cut-point sufficiency for continua (`isCutPoint_sigmaUltralimit_of_mem`), punctured connectedness via dense continuum-wise connected subsets (`isConnected_sigmaFibre_diff_of_dense_continuumConnected`), and the full cut-point characterization for locally connected continua (`isCutPoint_sigmaUltralimit_iff_of_locallyConnected`).
2. **Non-standard intervals $\mathbb{I}_U$, Hart Prop. 2.6, Hart Cor. 2.4, and Hart Lem. 2.3**:
- The disjoint sum `intervalSum I := Σ _ : I, unitInterval`, non-standard interval `intervalFibre U` ($\mathbb{I}_U$), endpoints `intervalZero U` ($0_U$), `intervalOne U` ($1_U$), midpoint `intervalHalf U` ($(1/2)_U$), punctured interval `openIntervalFibre U` ($\check{\mathbb{I}}_U$), standard points `standardPoints U` ($P_U$), and interior standard points `standardInteriorPoints U` ($P_U \setminus \{0_U, 1_U\}$).
- **Density of interior standard points (Hart Prop. 2.6)** (`closure_standardInteriorPoints_eq_intervalFibre`), **subband continua and punctured connectedness** (`subbandContinuum`, `isConnected_of_openIntervalFibre_subset`, `isConnected_openIntervalFibre`), and **cut-points of $\mathbb{I}_U$ (Hart Lem. 2.3)** (`isCutPoint_intervalUltralimit_iff`).

**Main declarations**

- `TopologicalSpace.sigmaPureFst`, `TopologicalSpace.sigmaSubsum`, `TopologicalSpace.normalSpace_sigma`, `TopologicalSpace.t4Space_sigma`, `TopologicalSpace.locallyCompactSpace_sigma`, `TopologicalSpace.sigmaBetaProj`, `TopologicalSpace.closure_image_sigmaSubsum_eq_preimage`, `TopologicalSpace.sigmaFibre`, `TopologicalSpace.sigmaFibre_eq_iInter_closure`, `TopologicalSpace.sigmaUltralimit`, `TopologicalSpace.sigmaFibre_inter_closure_range_eq_singleton`, `TopologicalSpace.sigmaFibre_pure_eq_image`, `TopologicalSpace.not_isPrincipal_sigmaBetaProj_of_notMem_range`, `TopologicalSpace.isContinuum_sigmaFibre`, `TopologicalSpace.connectedComponent_eq_sigmaFibre`, `TopologicalSpace.sigmaUltralimit_eq_iff`, `TopologicalSpace.isCutPoint_sigmaUltralimit_of_mem`, `TopologicalSpace.isConnected_sigmaFibre_diff_of_dense_continuumConnected`, `TopologicalSpace.not_isCutPoint_sigmaUltralimit_of_dense_continuumConnected`, `TopologicalSpace.isCutPoint_sigmaUltralimit_iff_of_locallyConnected`: topological sums, Stone--Čech fibers, ultralimits, connected components, and general cut-points.
- `TopologicalSpace.intervalSum`, `TopologicalSpace.intervalBetaProj`, `TopologicalSpace.intervalFibre`, `TopologicalSpace.isContinuum_intervalFibre`, `TopologicalSpace.intervalUltralimit`, `TopologicalSpace.intervalZero`, `TopologicalSpace.intervalOne`, `TopologicalSpace.intervalHalf`, `TopologicalSpace.openIntervalFibre`, `TopologicalSpace.standardPoints`, `TopologicalSpace.standardInteriorPoints`, `TopologicalSpace.closure_standardInteriorPoints_eq_intervalFibre`, `TopologicalSpace.subbandContinuum`, `TopologicalSpace.isConnected_of_openIntervalFibre_subset`, `TopologicalSpace.isConnected_openIntervalFibre`, `TopologicalSpace.isConnected_intervalFibre_diff_zero`, `TopologicalSpace.isConnected_intervalFibre_diff_one`, `TopologicalSpace.not_isCutPoint_intervalZero`, `TopologicalSpace.not_isCutPoint_intervalOne`, `TopologicalSpace.isCutPoint_intervalUltralimit_of_forall_mem_Ioo`, `TopologicalSpace.isCutPoint_intervalUltralimit_iff_mem_Ioo`, `TopologicalSpace.isCutPoint_intervalUltralimit_iff`: non-standard intervals, density, punctured connectedness, and cut-point characterization.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Stone-Čech compactifications of disjoint topological sums over ultrafilters and cut-point/continuum structure of non-standard unit intervals. (9 declarations; Bellamy 1971)
- *theorem, close match* — Main theorems and characterizations for Stone-Čech compactifications of disjoint topological sums over ultrafilters and cut-point/continuum structure of non-standard unit intervals. (9 declarations; Woods 1971)
- *theorem, close match* — Main theorems and characterizations for Stone-Čech compactifications of disjoint topological sums over ultrafilters and cut-point/continuum structure of non-standard unit intervals. (10 declarations; Čech 1937)

**Sources**: [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Kunen & Vaughan 1984](https://doi.org/10.1016/c2009-0-12309-7), *Handbook of Set-Theoretic Topology*; [Bellamy 1971](https://doi.org/10.1215/s0012-7094-71-03803-8), *A non-metric indecomposable continuum*; [Woods 1971](https://doi.org/10.2140/pjm.1971.37.545), *Co-absolutes of remainders of Stone-Čech compactifications*; [Čech 1937](https://doi.org/10.2307/1968839), *On Bicompact Spaces*


### Parovichenko's Remainder Theorem and Continuous Images of $\beta\mathbb{N} \setminus \mathbb{N}$

`PaperLib.Topology.Compactification.Parovichenko` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/Parovichenko.lean) · 22 public theorems · 10 definitions · 1,372 lines

This module formalizes **Parovichenko's 1963 theorem** under standard Lean axioms (without the Continuum Hypothesis): every nonempty compact Hausdorff space of topological weight at most $\aleph_1$ is a continuous image of the Stone--Čech remainder $\beta\mathbb{N} \setminus \mathbb{N}$ and is homeomorphic to the remainder of a Hausdorff compactification of the discrete natural numbers $\mathbb{N}$.

**Main declarations**

- `TopologicalSpace.NatStoneCechRemainder`, `TopologicalSpace.isClopen_singleton_stoneCechUnit_nat`, `TopologicalSpace.isOpen_range_stoneCechUnit_nat`, `TopologicalSpace.isClosed_compactificationRemainder_stoneCechUnit_nat`, `TopologicalSpace.isCompact_compactificationRemainder_stoneCechUnit_nat`, `TopologicalSpace.instCompactSpaceNatStoneCechRemainder`, `TopologicalSpace.nonempty_inter_closure_stoneCechUnit_remainder_of_infinite`, `TopologicalSpace.instNonemptyNatStoneCechRemainder`, `TopologicalSpace.cardinalMk_stoneCech_nat_le`, `TopologicalSpace.cardinalMk_natStoneCechRemainder_le`: compactness, Hausdorffness, nonemptiness, infinite-closure accumulation, and cardinality bound for $\beta\mathbb{N} \setminus \mathbb{N}$.
- `TopologicalSpace.exists_continuous_map_range_eq_of_isClosed_pi_bool`, `TopologicalSpace.exists_continuous_surjective_natStoneCechRemainder_of_isClosed_pi_bool`: continuous surjections from $\beta\mathbb{N} \setminus \mathbb{N}$ onto nonempty closed subsets of Cantor cubes $I \to \mathrm{Bool}$ with $|I| \le \aleph_1$.
- `TopologicalSpace.exists_continuous_surjective_natStoneCechRemainder`: continuous surjection from $\beta\mathbb{N} \setminus \mathbb{N}$ onto every nonempty compact Hausdorff space of weight $\le \aleph_1$.
- `TopologicalSpace.exists_nat_compactification_remainder_homeomorph`, `TopologicalSpace.parovichenko_remainder_nat`, `TopologicalSpace.exists_separable_compact_t2_cardinalMk_eq_of_weight_le_aleph1`: quotient compactification of $\mathbb{N}$ realizing any continuous compact Hausdorff image of $\beta\mathbb{N} \setminus \mathbb{N}$, Parovichenko's remainder theorem, and the separable compact Hausdorff cardinality theorem.
- `TopologicalSpace.parovichenko_remainder_nat_unitInterval`, `TopologicalSpace.parovichenko_remainder_nat_cantorSpace`, `TopologicalSpace.parovichenko_remainder_nat_cantorCube`, `TopologicalSpace.cardinalMk_le_two_power_continuum_of_surjective_natStoneCechRemainder`, `TopologicalSpace.cardinalMk_remainder_nat_le`, `TopologicalSpace.not_exists_surjective_natStoneCechRemainder_set_cantor`, `TopologicalSpace.not_exists_nat_compactification_remainder_set_cantor`, `TopologicalSpace.aleph_one_lt_topologicalWeight_set_cantor`, `TopologicalSpace.not_exists_nat_compactification_remainder_powerset_cantor`: positive and cardinal-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Parovičenko's remainder theorem presenting separable compact Hausdorff spaces as continuous images of βℕ \ ℕ and compactification remainders of ℕ. (11 declarations; Parovičenko 1993)
- *theorem, close match* — Main theorems and characterizations for Parovičenko's remainder theorem presenting separable compact Hausdorff spaces as continuous images of βℕ \ ℕ and compactification remainders of ℕ. (11 declarations; Čech 1937)

**Sources**: [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Kunen & Vaughan 1984](https://doi.org/10.1016/c2009-0-12309-7), *Handbook of Set-Theoretic Topology*; [Parovičenko 1993](https://doi.org/10.1007/978-3-0348-7524-0_8), *On A Universal Bicompactum of Weight N*; [Čech 1937](https://doi.org/10.2307/1968839), *On Bicompact Spaces*


### The Poset, Extremal Reflections, and Complete Semilattice of Hausdorff Compactifications

`PaperLib.Topology.Compactification.Poset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/Poset.lean) · 87 public theorems · 22 definitions · 963 lines

Flags: 1 formalization caveat

This module constructs the equivalence-quotient poset `TopologicalSpace.CompactificationClass` of bundled Hausdorff compactifications of a topological space $X$, proves its `Small.{u}` reduction to the universe of $X$, characterizes its greatest and least elements via the Stone--Čech and Alexandroff one-point compactifications, builds nonempty diagonal Tychonoff suprema and bounded-below infima, proves the complete-lattice criterion and locally compact `CompleteLattice` instance, establishes strict separation on every infinite discrete space, and bridges the Wallman and Freudenthal compactifications into `CompactificationClass` (culminating in the strict chain $\mathbb{R}^+ < \widehat{\mathbb{R}} < \beta\mathbb{R}$).

**Main declarations**

- `TopologicalSpace.CompactificationClass`, `TopologicalSpace.CompactificationClass.mk`, `TopologicalSpace.CompactificationClass.out`, `CompactificationClass.instPartialOrder`, `CompactificationClass.instSmall`: poset $\mathcal{K}(X)$ and universe-`u` smallness.
- `HausdorffCompactification.fromStoneCechHom`, `HausdorffCompactification.le_stoneCech`, `CompactificationClass.instOrderTop`: Stone--Čech maximality and $\top = [\beta X, \eta_X]$.
- `isHausdorffCompactification_onePointCoe`, `HausdorffCompactification.onePoint`, `HausdorffCompactification.onePointCollapse`, `HausdorffCompactification.toOnePointHom`, `HausdorffCompactification.onePoint_le`, `HausdorffCompactification.nonempty_equiv_onePoint_iff_singleton_remainder`, `CompactificationClass.instOrderBotOfWeaklyLocallyCompact`, `CompactificationClass.bot_eq_mk_onePoint`: Alexandroff minimality and singleton corona.
- `HausdorffCompactification.piDiagonal`, `HausdorffCompactification.piSup`, `HausdorffCompactification.le_piSup`, `HausdorffCompactification.piSup_le`, `CompactificationClass.exists_isLUB_of_nonempty`, `CompactificationClass.exists_isGLB_of_bddBelow`, `CompactificationClass.completeLatticeOfOrderBot`, `CompactificationClass.exists_completeLattice_iff_exists_bot`, `CompactificationClass.instCompleteLattice`, `CompactificationClass.onePoint_lt_stoneCech_of_infinite_discrete`: diagonal suprema, complete lattice criterion, locally compact `CompleteLattice`, and infinite discrete separation.
- `HausdorffCompactification.wallman`, `HausdorffCompactification.wallmanEquivStoneCech`, `CompactificationClass.mk_wallman_eq_top`, `HausdorffCompactification.freudenthal`, `HausdorffCompactification.freudenthalRealEquivEReal`, `CompactificationClass.onePoint_lt_freudenthal_real`, `CompactificationClass.freudenthal_lt_stoneCech_real`: Wallman and Freudenthal bridges and the strict chain on $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for complete upper semilattice of Hausdorff compactifications, local-compactness complete-lattice criterion, and strict chains on ℝ. (9 declarations; Rayburn 1973)
- *theorem, close match* — Main theorems and characterizations for complete upper semilattice of Hausdorff compactifications, local-compactness complete-lattice criterion, and strict chains on ℝ. (9 declarations; Hoffmann 1981)
- *theorem, close match* — Main theorems and characterizations for complete upper semilattice of Hausdorff compactifications, local-compactness complete-lattice criterion, and strict chains on ℝ. (10 declarations; Freudenthal 1942)

**Sources**: [Chandler 1976](https://openalex.org/W3086218534), *Hausdorff compactifications*; [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; [Magill 1968](https://doi.org/10.1112/plms/s3-18.2.231), *The Lattice of Compactifications of a Locally Compact Space*; [Rayburn 1973](https://doi.org/10.2140/pjm.1973.44.707), *On Hausdorff compactifications*; [Hoffmann 1981](https://doi.org/10.1007/bfb0089907), *Continuous posets, prime spectra of completely distributive complete lattices, and Hausdorff compactifications*; [Freudenthal 1942](https://doi.org/10.2307/1968869), *Neuaufbau Der Endentheorie*


### Proper Rays and the Equivalence Between Ray Ends and Freudenthal Ends

`PaperLib.Topology.Compactification.RayEnds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/RayEnds.lean) · 25 public theorems · 12 definitions · 718 lines

This module develops the ray formulation of topological ends (`TopologicalSpace.RayEnd X`) on proper continuous rays $r : \mathbb{R}_{\ge 0} \to X$, proves unconditionally under standard Lean axioms that it coincides naturally with `TauCeti.EndComponents X` on locally path-connected, $\sigma$-compact, weakly locally compact Hausdorff spaces (and in particular on proper geodesic metric spaces), and supplies the supporting geometric topology bridges for geodesic spaces and locally finite metric graphs.

**Main definitions**

- `TopologicalSpace.ProperRay`: bundled proper continuous rays $\mathbb{R}_{\ge 0} \to X$.
- `TopologicalSpace.ProperRay.SameEnd`, `TopologicalSpace.ProperRay.setoid`, `TopologicalSpace.RayEnd`: equivalence of proper rays at infinity and the quotient space of ray ends.
- `TopologicalSpace.ProperRay.component`: the eventual connected component of a proper ray outside a compact set.
- `TopologicalSpace.rayEndEquivEndComponents`, `TopologicalSpace.rayEndEquivEndComponentsOfGeodesic`: natural bijection `RayEnd X ≃ TauCeti.EndComponents X` and its specialization to proper geodesic metric spaces.

**Main results**

- `TauCeti.IsGeodesicSpace.locallyPathConnectedSpace`: every geodesic pseudometric space is locally path-connected.
- `SimpleGraph.properSpace_toUnitMetricGraph`: the unit-edge metric graph realization of a connected locally finite simple graph is a proper metric space.
- `TopologicalSpace.ProperRay.isProperMap`, `TopologicalSpace.ProperRay.ofIsProperMap`, `TopologicalSpace.ProperRay.comp`, `TopologicalSpace.ProperRay.exists_nat_image_Ici_subset_compl`: Bourbaki-properness, composition, and escape from compact sets for proper rays.
- `TopologicalSpace.ProperRay.sameEnd_iff_exists_joinedIn`, `TopologicalSpace.RayEnd.map`, `TopologicalSpace.RayEnd.map_id`, `TopologicalSpace.RayEnd.map_comp`, `Homeomorph.rayEndEquiv`: characterization of ray equivalence at infinity and proper functoriality of `RayEnd`.
- `TopologicalSpace.rayEndEquivEndComponents_map`: naturality of `rayEndEquivEndComponents` under Bourbaki-proper maps.
- `TopologicalSpace.natCard_rayEnd_real`, `TopologicalSpace.isEmpty_rayEnd_of_compactSpace`: witnesses showing `Nat.card (RayEnd ℝ) = 2` and `IsEmpty (RayEnd X)` for compact spaces.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for proper rays, equivalence at infinity, and canonical bijection between ray ends and Freudenthal end components on proper geodesic spaces and graphs. (11 declarations; Diestel & Kühn 2003)
- *theorem, close match* — Main theorems and characterizations for proper rays, equivalence at infinity, and canonical bijection between ray ends and Freudenthal end components on proper geodesic spaces and graphs. (12 declarations; Freudenthal 1931)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; Engelking 1989, *General Topology*; [Diestel & Kühn 2003](https://doi.org/10.1016/s0095-8956(02)00034-5), *Graph-theoretical versus topological ends of graphs*; [Freudenthal 1931](https://zbmath.org/?q=an%3A0002.05603), *Über die Enden topologischer Räume und Gruppen*


### Stone--Čech Open Extensions, Skljarenko's Boundary Formula, and Hewitt Realcompactification

`PaperLib.Topology.Compactification.Realcompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/Realcompact.lean) · 62 public theorems · 3 definitions · 958 lines

This module develops the zero-set and cozero-set $\sigma$-lattice algebra and closure identities in `StoneCech X`, the Stone--Čech open extension `TopologicalSpace.stoneCechOpenExt` ($\mathrm{Ex}_X U$) with Skljarenko--van Douwen's boundary formula and the compact-frontier lemma, and the Hewitt realcompactification `TopologicalSpace.hewittRealcompactification` ($\upsilon X$) with the Hewitt--Nachbin characterization of `TopologicalSpace.IsRealcompactSpace`.

**Main declarations**

- `TopologicalSpace.mem_zeroSets_iff_exists_unitInterval`, `TopologicalSpace.iInter_mem_zeroSets`, `TopologicalSpace.iUnion_mem_cozeroSets`, `TopologicalSpace.mem_zeroSets_of_isClopen`: zero-set and cozero-set $\sigma$-lattice algebra.
- `TopologicalSpace.disjoint_closure_stoneCechUnit_of_mem_zeroSets`, `TopologicalSpace.closure_stoneCechUnit_inter_of_mem_zeroSets`, `TopologicalSpace.compl_closure_stoneCechUnit_of_isClopen`: Stone--Čech zero-set/clopen algebra.
- `TopologicalSpace.stoneCechOpenExt`, `TopologicalSpace.preimage_stoneCechUnit_stoneCechOpenExt`, `TopologicalSpace.closure_stoneCechOpenExt`, `TopologicalSpace.stoneCechOpenExt_inter`, `TopologicalSpace.frontier_stoneCechOpenExt`, `TopologicalSpace.closure_stoneCechUnit_diff_range_of_isCompact_frontier`: $\mathrm{Ex}_X U$, Skljarenko's boundary formula, and compact-frontier theorem.
- `TopologicalSpace.hewittRealcompactification`, `TopologicalSpace.IsRealcompactSpace`, `TopologicalSpace.isRealcompactSpace_tfae`, `TopologicalSpace.IsRealcompactSpace.of_compactSpace`, `TopologicalSpace.IsRealcompactSpace.of_isClosedEmbedding`, `TopologicalSpace.IsRealcompactSpace.of_regularSpace_lindelofSpace`, `TopologicalSpace.IsRealcompactSpace.compactSpace_of_isPseudocompact`, `TopologicalSpace.isRealcompactSpace_real`, `TopologicalSpace.isRealcompactSpace_euclideanSpace`, `TopologicalSpace.not_isRealcompactSpace_indiscrete_fin_two`, `TopologicalSpace.not_isRealcompactSpace_firstUncountableOrdinal`: Hewitt--Nachbin theory and nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Stone-Čech open extensions, Skljarenko's boundary formula, Hewitt realcompactification υX, and realcompact spaces. (14 declarations; Hewitt 1948)
- *theorem, close match* — Main theorems and characterizations for Stone-Čech open extensions, Skljarenko's boundary formula, Hewitt realcompactification υX, and realcompact spaces. (14 declarations; Skljarenko 1966)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Engelking 1989, *General Topology*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Hewitt 1948](https://doi.org/10.1090/s0002-9947-1948-0026239-9), *Rings of Real-Valued Continuous Functions. I*; [Skljarenko 1966](https://doi.org/10.1090/trans2/058/11), *Some questions in the theory of bicompactifications*


### Remote Points, $R$-Ultrafilters, and Dow's Existence Theorem

`PaperLib.Topology.Compactification.RemotePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/RemotePoint.lean) · 42 public theorems · 13 definitions · 1,241 lines

This module develops remote points of Stone--Čech remainders on canonical `Mathlib` and `PaperLib` carriers under standard Lean axioms:

1. **Remote points and topological invariance**: `TopologicalSpace.IsRemotePoint` for points $p \in \beta X \setminus \eta_X(X)$ avoiding the closures $\overline{\eta_X(N)}$ of all nowhere dense subsets $N \subseteq X$, `TopologicalSpace.HasRemotePoint`, and homeomorphism invariance `Homeomorph.hasRemotePoint_iff` via `stoneCechCongr`.
2. **Family bases and $R$-ultrafilters**: `TopologicalSpace.HasSetBase`, `TopologicalSpace.IsFamilyUltrafilter`, and `TopologicalSpace.IsClosedOpenZeroCozeroUltrafilter`, characterizing filters that have bases of open, closed, zero, and cozero sets and decide every member of each family.
3. **Bardyla--Šupina characterization**: `exists_isRemotePoint_iff_exists_isClosedOpenZeroCozeroUltrafilter` and `hasRemotePoint_iff_exists_isClosedOpenZeroCozeroUltrafilter`, showing that for any Tychonoff space $X$, $\beta X$ contains a remote point iff $X$ admits a closed-open-zero-cozero ultrafilter without cluster points.
4. **Dow / van Douwen existence theorem**: `TopologicalSpace.hasRemotePoint_of_separableSpace_of_metrizableSpace`, establishing that every non-compact separable metrizable space has a remote point via a locally finite family of separated balls and a nested finite-intersection combinatorial family.
5. **Concrete positive and negative witnesses**: `TopologicalSpace.hasRemotePoint_nat`, `TopologicalSpace.hasRemotePoint_real`, and `TopologicalSpace.not_hasRemotePoint_of_compactSpace` (including `Unit` and `unitInterval`).

**Main declarations**

- `TopologicalSpace.IsRemotePoint`, `TopologicalSpace.HasRemotePoint`, `Homeomorph.isRemotePoint_stoneCechCongr_iff`, `Homeomorph.hasRemotePoint_iff`: remote points, existence predicate, and homeomorphism invariance.
- `TopologicalSpace.HasSetBase`, `TopologicalSpace.IsFamilyUltrafilter`, `TopologicalSpace.IsClosedOpenZeroCozeroUltrafilter`: set-base filters and closed-open-zero-cozero ultrafilters.
- `TopologicalSpace.exists_isRemotePoint_iff_exists_isClosedOpenZeroCozeroUltrafilter`, `TopologicalSpace.hasRemotePoint_iff_exists_isClosedOpenZeroCozeroUltrafilter`: the Bardyla--Šupina ultrafilter characterization of remote points.
- `TopologicalSpace.hasRemotePoint_of_separableSpace_of_metrizableSpace`: Dow / van Douwen existence theorem for non-compact separable metrizable spaces.
- `TopologicalSpace.hasRemotePoint_nat`, `TopologicalSpace.hasRemotePoint_real`, `TopologicalSpace.not_hasRemotePoint_of_compactSpace`, `TopologicalSpace.not_hasRemotePoint_unit`, `TopologicalSpace.not_hasRemotePoint_unitInterval`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for remote points of βX \ X, R-ultrafilter characterizations, and existence of remote points for noncompact separable metrizable spaces. (14 declarations; Dow 1983)
- *theorem, close match* — Main theorems and characterizations for remote points of βX \ X, R-ultrafilter characterizations, and existence of remote points for noncompact separable metrizable spaces. (14 declarations; Chae & Smith 1980)

**Sources**: [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; [Fine & Gillman 1962](https://doi.org/10.2307/2033766), *Remote Points in βR*; [Dow 1983](https://doi.org/10.1016/0166-8641(83)90003-2), *Remote points in large products*; [Chae & Smith 1980](https://doi.org/10.1016/0166-8641(80)90023-1), *Remote points and G-spaces*


### Precompact Replicas and the Samuel Compactification of Uniform Spaces

`PaperLib.Topology.Compactification.Samuel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/Samuel.lean) · 75 public theorems · 13 definitions · 1,079 lines

Flags: 1 formalization caveat

This module develops Samuel's 1948 theory of precompact replicas and universal uniform compactifications (`UniformSpace.SamuelCompactification`) on canonical `Mathlib` and `PaperLib` carriers under standard Lean axioms:

1. **Entourage continuity and dense relational neighborhoods**: characterizations of pointwise continuity via entourages and entourage balls (`UniformSpace.continuousAt_iff_entourage`, `UniformSpace.continuousAt_iff_ball`), and relational covering of closures and subsets by any entourage applied to a dense subset (`UniformSpace.subset_image_of_dense_subset`).
2. **The precompact (Samuel) replica**: for any uniform structure `u` on `X`, `UniformSpace.precompactReplica u` is the finest totally bounded uniformity on `X` coarser than `u`. We prove total boundedness via ultrafilter Cauchy convergence, universal minimality, idempotence, functoriality (`UniformContinuous.precompactReplica`), projective generation by `u`-uniformly continuous maps into `unitInterval` (`UniformSpace.precompactReplica_eq_sInf_unitInterval`), and topological compatibility `(precompactReplica u).toTopologicalSpace = u.toTopologicalSpace` (`UniformSpace.precompactReplica_toTopologicalSpace_eq`) via dyadic entourage chains and `PseudoMetricSpace.ofPreNNDist`.
3. **The Samuel compactification**: `UniformSpace.SamuelCompactification u` is the separated Cauchy completion of `(X, precompactReplica u)`, equipped with canonical `UniformSpace`, `CompleteSpace`, `T0Space`, and `CompactSpace` instances and the canonical map `UniformSpace.samuelUnit u : X → SamuelCompactification u`. On separated uniform spaces `[T0Space X]`, `samuelUnit u` is a `(precompactReplica u)`-uniform embedding and a topological dense embedding into a compact Hausdorff space (`isHausdorffCompactification_samuelUnit`), assembling into the bundled `SamuelCompactification.hausdorffCompactification`.
4. **Universal extension, dominance, functoriality, and completion comparison**: every `u`-uniformly continuous map into a compact Hausdorff space `K` extends uniquely to a continuous map on `SamuelCompactification u` (`SamuelCompactification.extend`), characterizing dominance in `TopologicalSpace.HausdorffCompactification X`; uniformly continuous maps induce morphisms `SamuelCompactification.map` and comparison surjections `SamuelCompactification.homOfLE` for `u₁ ≤ u₂`; and when `(X, u)` is already totally bounded, `SamuelCompactification.equivCompletion` identifies `SamuelCompactification u ≃ᵤ UniformSpace.Completion X`.
5. **Nontrivial witnesses on `unitInterval` and `ℝ`**: `precompactReplica` fixes the compact metric uniformity on `unitInterval` (`SamuelCompactification ≃ᵤ unitInterval`) while strictly coarsening the Euclidean metric uniformity on `ℝ` (`precompactReplica ≠ id` on `UniformSpace ℝ`), yielding a nonempty closed Samuel remainder on `ℝ`.

**Main declarations**

- `UniformSpace.continuousAt_iff_entourage`, `UniformSpace.continuousAt_iff_ball`, `UniformSpace.subset_image_of_dense_subset`, `UniformSpace.subset_preimage_of_dense_subset`
- `UniformSpace.precompactReplica`, `UniformSpace.le_precompactReplica`, `UniformSpace.totallyBounded_precompactReplica`, `UniformSpace.precompactReplica_le`, `UniformSpace.precompactReplica_mono`, `UniformSpace.precompactReplica_eq_self_iff_totallyBounded`, `UniformSpace.uniformContinuous_id_precompactReplica`, `UniformContinuous.precompactReplica`, `UniformSpace.precompactReplica_eq_sInf_unitInterval`, `UniformSpace.precompactReplica_toTopologicalSpace_eq`
- `UniformSpace.SamuelCompactification`, `UniformSpace.samuelUnit`, `UniformSpace.continuous_samuelUnit`, `UniformSpace.denseRange_samuelUnit`, `UniformSpace.isUniformEmbedding_samuelUnit`, `UniformSpace.isDenseEmbedding_samuelUnit`, `UniformSpace.isHausdorffCompactification_samuelUnit`, `UniformSpace.SamuelCompactification.hausdorffCompactification`
- `UniformSpace.SamuelCompactification.extend`, `UniformSpace.SamuelCompactification.ext`, `UniformSpace.SamuelCompactification.extend_samuelUnit`, `UniformSpace.SamuelCompactification.map`, `UniformSpace.SamuelCompactification.homOfLE`, `UniformSpace.SamuelCompactification.equivCompletion`, `UniformSpace.SamuelCompactification.equivSelf`
- `UniformSpace.precompactReplica_unitInterval`, `UniformSpace.samuelCompactificationEquivUnitInterval`, `UniformSpace.precompactReplica_real_ne_self`, `UniformSpace.precompactReplica_ne_id_real`, `UniformSpace.nonempty_compactificationRemainder_samuelUnit_real`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for precompact replica uniformities and Samuel's universal compactification of uniform spaces. (28 declarations; Samuel 1948)

**Sources**: [Isbell 1964](https://doi.org/10.1090/surv/012), *Uniform Spaces*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Samuel 1948](https://doi.org/10.1090/s0002-9947-1948-0025717-6), *Ultrafilters and Compactification of Uniform Spaces*


### Stone--Čech Characterization, Weakly Locally Compact Subspaces, and Ultrafilter Fibre Limits

`PaperLib.Topology.Compactification.StoneCechChar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/StoneCechChar.lean) · 61 public theorems · 11 definitions · 975 lines

Flags: 1 formalization caveat

This module develops five interconnected pieces of Stone--Čech and compactification theory on canonical `Mathlib` and `PaperLib` carriers:

1. **Universe-polymorphic compactification equivalences**: `TopologicalSpace.CompactificationEquiv` between arbitrary maps $\iota_1 : X \to Y_1$ and $\iota_2 : X \to Y_2$ (with `refl`, `symm`, `trans`, uniqueness for Hausdorff compactifications, and transport of `IsHausdorffCompactification`), together with nontrivial positive and negative witnesses.
2. **Stone--Čech comparison and functoriality**: fiber rigidity of `stoneCechExtensionMap` on embedded points and remainders, and the functorial homeomorphism `TopologicalSpace.stoneCechCongr : (X ≃ₜ Y) → (StoneCech X ≃ₜ StoneCech Y)`.
3. **Characterization of the Stone--Čech compactification and closed subspaces**: the three-way `List.TFAE` characterizing $\beta X$ among Hausdorff compactifications of any Tychonoff space (universal property for compact Hausdorff targets and for $[0, 1]$), the five-way `List.TFAE` adding disjointness of closures of disjoint closed sets and preservation of binary closed intersections for normal spaces, and Engelking's closed-subspace theorem `StoneCech Y ≃ₜ closure (stoneCechUnit '' Y)` for closed $Y \subseteq X$ in a $T_4$ space.
4. **Weakly locally compact subspaces (Engelking Thm. 3.3.9)**: every weakly locally compact subspace of a Hausdorff space is locally closed; every dense weakly locally compact subspace is open; dense embeddings map weakly locally compact open subsets to open subsets; in particular, weakly locally compact open subsets of a Tychonoff space are open in $\beta X$.
5. **Ultrafilter limits and the Fibre Lemma**: point limits `TopologicalSpace.ultrafilterPointLim` and set limits `TopologicalSpace.ultrafilterSetLim`, injectivity of `Ultrafilter.map` for injective maps, the general Fibre Lemma describing $(\beta f)^{-1}(U)$ as $\lim_U \eta_X(f^{-1}(d))$ for any continuous map $f : X \to D$ into a discrete space $D$ (without normality or surjectivity), and Engelking's remainder-preservation theorem for maps into discrete spaces with compact fibers.

**Main declarations**

- `TopologicalSpace.CompactificationEquiv`, `TopologicalSpace.CompactificationEquiv.refl`, `TopologicalSpace.CompactificationEquiv.symm`, `TopologicalSpace.CompactificationEquiv.trans`, `TopologicalSpace.IsHausdorffCompactification.of_compactificationEquiv`: universe-polymorphic compactification equivalences.
- `TopologicalSpace.IsHausdorffCompactification.stoneCechExtensionMap_eq_iff`, `TopologicalSpace.IsHausdorffCompactification.stoneCechExtensionMap_mem_range_iff`, `TopologicalSpace.IsHausdorffCompactification.stoneCechExtensionMap_mem_compl_range`, `TopologicalSpace.stoneCechCongr`: Stone--Čech comparison fiber rigidity and functoriality.
- `TopologicalSpace.injective_stoneCechExtensionMap_of_unitInterval_ext`, `TopologicalSpace.compactificationEquivStoneCechOfUnitIntervalExt`, `TopologicalSpace.isHausdorffCompactification_stoneCech_tfae`, `TopologicalSpace.disjoint_closure_image_of_unitInterval_ext`, `TopologicalSpace.closure_image_inter_eq_of_disjoint_closure`, `TopologicalSpace.injective_stoneCechExtensionMap_of_disjoint_closure`, `TopologicalSpace.isHausdorffCompactification_stoneCech_tfae_of_normalSpace`, `TopologicalSpace.disjoint_closure_stoneCechUnit_image_of_disjoint`, `TopologicalSpace.closure_stoneCechUnit_image_inter_eq`, `TopologicalSpace.stoneCechSubspaceInclusion`, `TopologicalSpace.stoneCechClosedSubspaceHomeomorph`: Stone--Čech characterization (`List.TFAE`) and closed-subspace homeomorphism.
- `TopologicalSpace.isLocallyClosed_of_weaklyLocallyCompactSpace`, `TopologicalSpace.isOpen_of_dense_of_weaklyLocallyCompactSpace`, `IsDenseEmbedding.isOpen_image_of_weaklyLocallyCompactSpace`, `TopologicalSpace.isOpen_stoneCechUnit_image_of_weaklyLocallyCompactSpace`: openness of weakly locally compact dense and open subspaces.
- `TopologicalSpace.ultrafilterPointLim`, `TopologicalSpace.singleton_ultrafilterPointLim_eq_biInter_closure`, `TopologicalSpace.ultrafilterPointLim_eq_stoneCechExtend`, `TopologicalSpace.ultrafilterSetLim`, `TopologicalSpace.ultrafilterSetLim_singleton`, `TopologicalSpace.ultrafilter_map_injective`, `TopologicalSpace.stoneCechExtend_pure_preimage_basic_eq_closure`, `TopologicalSpace.stoneCechExtend_pure_preimage_singleton_eq_ultrafilterSetLim`, `TopologicalSpace.stoneCechExtend_pure_notMem_range_pure_of_isCompact_fiber`: ultrafilter point and set limits, generalized Fibre Lemma, and compact-fiber remainder preservation.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for unit-interval C*-extension characterization of βX, closed-subspace normality equivalence, discrete ultrafilter identification, and ultrafilter limits. (28 declarations; Čech 1937)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Engelking 1989, *General Topology*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*; [Čech 1937](https://doi.org/10.2307/1968839), *On Bicompact Spaces*


### Stone--Čech Compactifications of Quotients along Closed Discrete Subsets

`PaperLib.Topology.Compactification.StoneCechQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/StoneCechQuotient.lean) · 64 public theorems · 13 definitions · 1,222 lines

This module develops quotients of topological spaces by equivalence relations supported on closed discrete subsets and describes their Stone--Čech compactifications via ultrafilter set limits:

1. **Equivalence relations supported on a subset (`Setoid.IsSupportedOn`)**: the predicate asserting that every nontrivial equivalence class of `s : Setoid X` lies inside `V : Set X`, together with monotonicity, saturation identities, and nontrivial witnesses on `ℕ` and `Bool`.
2. **Closed-map and normality preservation (Engelking Prop. 2.4.3)**: if `V ⊆ X` is closed and discrete and `s` is supported on `V`, then `Quotient.mk s` is a closed map, `Quotient.mk s '' V` is closed and discrete in `Quotient s`, and `T1Space`, `NormalSpace`, and `T4Space` descend to `Quotient s`.
3. **Induced Stone--Čech equivalence relation and quotient homeomorphism**: for a $T_4$ space $X$, closed discrete $V \subseteq X$, and `s` supported on `V`, the ultrafilter set limits `stoneCechQuotientClass s V U` ($V_U = \bigcap_{J \in U} \overline{\bigcup_{i \in J} V_i}$) form a pairwise disjoint family of closed subsets of $\overline{\eta_X(V)} \subseteq \beta X$, the induced relation `stoneCechQuotientRel s V` coincides with the kernel of `stoneCechQuotientMap s : StoneCech X → StoneCech (Quotient s)`, and `stoneCechQuotientHomeomorph` identifies `Quotient (stoneCechQuotientSetoid ...)` with `StoneCech (Quotient s)`.
4. **Single-class collapse**: `collapseSetoid V` preserves `T4Space`, and `stoneCechCollapseHomeomorph` gives `Quotient (collapseSetoid (closure (stoneCechUnit '' V))) ≃ₜ` `StoneCech (Quotient (collapseSetoid V))` for both empty and nonempty `V`.
5. **Binary sums and gluing along closed discrete families**: functoriality `stoneCechSumHomeomorph : StoneCech (X ⊕ Y) ≃ₜ StoneCech X ⊕ StoneCech Y`, injectivity of ultrafilter point limits along closed discrete embeddings, normality of `Quotient (sumGlueSetoid a b)`, and `stoneCechSumGlueHomeomorph : Quotient (betaSumGlueSetoid a b) ≃ₜ StoneCech (Quotient (sumGlueSetoid a b))` for arbitrary index types `I`.

**Main declarations**

- `Setoid.IsSupportedOn`, `Setoid.isSupportedOn_def`, `Setoid.isSupportedOn_iff`, `Setoid.IsSupportedOn.mono`, `Setoid.isSupportedOn_bot`, `Setoid.isSupportedOn_univ`, `Setoid.exists_isSupportedOn_nat`, `Setoid.exists_not_isSupportedOn_bool`.
- `TopologicalSpace.isClosedMap_quotientMk_of_isSupportedOn`, `TopologicalSpace.isClosed_quotientImage_of_isSupportedOn`, `TopologicalSpace.discreteTopology_quotientImage_of_isSupportedOn`, `TopologicalSpace.t1Space_quotient_of_isSupportedOn`, `TopologicalSpace.normalSpace_quotient_of_isSupportedOn`, `TopologicalSpace.t4Space_quotient_of_isSupportedOn`.
- `TopologicalSpace.quotientClassSet`, `TopologicalSpace.stoneCechQuotientClass`, `TopologicalSpace.pairwise_disjoint_stoneCechQuotientClass`, `TopologicalSpace.stoneCechQuotientRel`, `TopologicalSpace.equivalence_stoneCechQuotientRel`, `TopologicalSpace.stoneCechQuotientSetoid`, `TopologicalSpace.stoneCechQuotientMap`, `TopologicalSpace.stoneCechQuotientMap_eq_iff`, `TopologicalSpace.stoneCechQuotientHomeomorph`.
- `TopologicalSpace.collapseSetoid`, `TopologicalSpace.t4Space_collapse_of_isClosed_discrete`, `TopologicalSpace.stoneCechQuotientRel_collapseSetoid_iff`, `TopologicalSpace.stoneCechCollapseHomeomorph`.
- `TopologicalSpace.stoneCechSumHomeomorph`, `TopologicalSpace.injective_ultrafilterPointLim_stoneCechUnit_comp`, `TopologicalSpace.sumGlueSetoid`, `TopologicalSpace.betaSumGlueSetoid`, `TopologicalSpace.t4Space_sumGlue`, `TopologicalSpace.betaSumGlueSetoid_iff_stoneCechQuotientMap_eq`, `TopologicalSpace.stoneCechSumGlueHomeomorph`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Stone-Čech compactifications of quotients along closed discrete subsets, binary disjoint sums, and ultrafilter fiber gluings. (14 declarations; Čech 1937)
- *theorem, close match* — Main theorems and characterizations for Stone-Čech compactifications of quotients along closed discrete subsets, binary disjoint sums, and ultrafilter fiber gluings. (14 declarations; Woods 1971)

**Sources**: [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; Engelking 1989, *General Topology*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*; [Čech 1937](https://doi.org/10.2307/1968839), *On Bicompact Spaces*; [Woods 1971](https://doi.org/10.2140/pjm.1971.37.545), *Co-absolutes of remainders of Stone-Čech compactifications*


### Semigroup Structure and Right Ideals on the Stone–Čech Compactification of a Discrete Group

`PaperLib.Topology.Compactification.StoneCechSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/StoneCechSemigroup.lean) · 32 public theorems · 8 definitions · 842 lines

This module endows the Stone–Čech compactification `StoneCech G` ($\beta G$) of any discrete semigroup, monoid, additive semigroup, additive monoid, or group `G` with its canonical compact Hausdorff right topological semigroup structure (scoped under `StoneCechSemigroup` to avoid orphan global instances) via the homeomorphism `TopologicalSpace.compactificationEquivStoneCechOfDiscrete : Ultrafilter G ≃ₜ StoneCech G` and ultrafilter multiplication `Ultrafilter.mul` (`@[to_additive]`):

1. **Stone–Čech ultrafilter isomorphism and scoped algebraic operations** (`StoneCechSemigroup`): `TopologicalSpace.stoneCechEquivUltrafilter : StoneCech G ≃ₜ Ultrafilter G`, `StoneCech.instMul`/`StoneCech.instAdd`, `StoneCech.instSemigroup`/`StoneCech.instAddSemigroup`, `StoneCech.instOne`/`StoneCech.instZero`, `StoneCech.instMonoid`/`StoneCech.instAddMonoid`, `StoneCech.instIsRightTopologicalSemigroup`, `StoneCech.instIsRightTopologicalAdd`, `StoneCech.stoneCechUnitMulHom`, `StoneCech.stoneCechUnitAddHom`, and continuity of left translation by `stoneCechUnit g` (`stoneCechUnit_mem_topologicalCentre`).
2. **Clopen closures of subsets and ultrafilter membership**: `StoneCech.mem_closure_stoneCechUnit_image_iff_mem_ultrafilter`, `StoneCech.isOpen_closure_stoneCechUnit_image`, `StoneCech.isClopen_closure_stoneCechUnit_image`, `StoneCech.closure_stoneCechUnit_image_eq_univ_iff`, `StoneCech.disjoint_closure_stoneCechUnit_image_iff`, and the ultrafilter product formula `StoneCech.mem_toUltrafilter_mul_iff` (`@[to_additive]`).
3. **Subgroup Stone–Čech embeddings and finite-index coset partitions**: multiplicative preservation `StoneCech.coe_stoneCechClosedSubspaceHomeomorph_mul` identifying `StoneCech H` with the closed submonoid `StoneCech.subgroupSubmonoid H` on `closure (stoneCechUnit '' (H : Set G))`, together with left and right coset partitions of `StoneCech G`.
4. **Characterization of completely syndetic sets via right ideals of `StoneCech G`**: `Set.isCompleteSyndeticSet_iff_exists_isRightIdeal_subset_closure`, `Set.isCompleteSyndeticSet_iff_exists_isMinimalClosedRightIdeal_subset_closure`, and their additive counterparts (`Set.isAddCompleteSyndeticSet_iff_exists_isRightIdeal_subset_closure`, `Set.isAddCompleteSyndeticSet_iff_exists_isMinimalClosedRightIdeal_subset_closure`).
5. **`[Nontrivial]` separation witnesses** on `ℤ`.

**Main declarations**

- `TopologicalSpace.stoneCechEquivUltrafilter`, `StoneCech.instMul`, `StoneCech.instAdd`, `StoneCech.instSemigroup`, `StoneCech.instAddSemigroup`, `StoneCech.instOne`, `StoneCech.instZero`, `StoneCech.instMonoid`, `StoneCech.instAddMonoid`, `StoneCech.instIsRightTopologicalSemigroup`, `StoneCech.instIsRightTopologicalAdd`, `StoneCech.stoneCechUnit_mul`, `StoneCech.stoneCechUnit_add`, `StoneCech.stoneCechUnit_one`, `StoneCech.stoneCechUnit_zero`, `StoneCech.stoneCechUnitMulHom`, `StoneCech.stoneCechUnitAddHom`, `StoneCech.continuous_stoneCechUnit_mul`, `StoneCech.stoneCechUnit_mem_topologicalCentre`.
- `StoneCech.mem_closure_stoneCechUnit_image_iff_mem_ultrafilter`, `StoneCech.isOpen_closure_stoneCechUnit_image`, `StoneCech.isClopen_closure_stoneCechUnit_image`, `StoneCech.closure_stoneCechUnit_image_eq_univ_iff`, `StoneCech.disjoint_closure_stoneCechUnit_image_iff`, `StoneCech.mem_toUltrafilter_mul_iff`, `StoneCech.mem_toUltrafilter_add_iff`.
- `StoneCech.subgroupSubmonoid`, `StoneCech.subgroupClosedSubspaceMulEquiv`, `StoneCech.continuous_subgroupClosedSubspaceMulEquiv`, `StoneCech.continuous_subgroupClosedSubspaceMulEquiv_symm`, `StoneCech.coe_stoneCechClosedSubspaceHomeomorph_mul`, `StoneCech.biUnion_left_coset_closure`, `StoneCech.biUnion_right_coset_closure`.
- `Set.isCompleteSyndeticSet_iff_exists_isRightIdeal_subset_closure`, `Set.isCompleteSyndeticSet_iff_exists_isMinimalClosedRightIdeal_subset_closure`, `Set.isAddCompleteSyndeticSet_iff_exists_isRightIdeal_subset_closure`, `Set.isAddCompleteSyndeticSet_iff_exists_isMinimalClosedRightIdeal_subset_closure`.
- `StoneCech.exists_nontrivial_stoneCechSemigroup_witnesses`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for right-topological semigroup structure on βS, topological center inclusion, clopen coset partitions, and minimal right ideals vs syndetic sets. (14 declarations; Hindman 1979)
- *theorem, close match* — Main theorems and characterizations for right-topological semigroup structure on βS, topological center inclusion, clopen coset partitions, and minimal right ideals vs syndetic sets. (14 declarations; Ellis 1958)

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Čech Compactification*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Ellis 1958](https://doi.org/10.2140/pjm.1958.8.401), *Distal transformation groups*; [Hindman 1979](https://doi.org/10.1007/bfb0062706), *Ultrafilters and combinatorial number theory*


### Free Ultrafilter Remainders, Quotients by Finite Subsets, and Separable Compact Images

`PaperLib.Topology.Compactification.UltrafilterRemainder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/UltrafilterRemainder.lean) · 23 public theorems · 4 definitions · 567 lines

This module connects the remainder `{U : Ultrafilter α // U.IsFree}` ($\alpha^*$) of a discrete space $\alpha$ with the Boolean algebra quotient $\mathcal{P}(\alpha)/\mathit{fin}$ (`(Order.Ideal.finiteIdeal α).BooleanQuotient`) and Stone duality, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Free ultrafilters and compactification remainders**: characterization of `Ultrafilter.IsFree` as the complement of `Set.range pure`, closedness and compactness of `{U : Ultrafilter α | U.IsFree}`, and the canonical remainder homeomorphism `(Set.range stoneCechUnit)ᶜ ≃ₜ {U : Ultrafilter α // U.IsFree}` for any discrete space `α`.
2. **Clopen and Stone duality for $\mathcal{P}(\alpha)/\mathit{fin}$**: the canonical order isomorphism `Order.Ideal.finiteQuotientOrderIsoClopens : (Order.Ideal.finiteIdeal α).BooleanQuotient ≃o TopologicalSpace.Clopens {U : Ultrafilter α // U.IsFree}` and the Stone spectrum homeomorphism `TopologicalSpace.stoneSpectrumFiniteQuotientHomeomorph : StoneSpectrum (Order.Ideal.finiteIdeal α).BooleanQuotient ≃ₜ {U : Ultrafilter α // U.IsFree}`.
3. **Continuous surjections from $\mathbb{N}^*$ onto separable compact Hausdorff spaces**: every nonempty separable compact Hausdorff space $K$ is a continuous image of `{U : Ultrafilter ℕ // U.IsFree}`, giving an injective `BoundedLatticeHom` from `Clopens K` into $\mathcal{P}(\mathbb{N})/\mathit{fin}$; together with the contravariant Stone-duality bridge between continuous surjections `C(X, Y)` and injective `BoundedLatticeHom (Clopens Y) (Clopens X)` for compact Hausdorff totally disconnected spaces.
4. **Domain-authentic witnesses**: nontriviality on `ℕ` versus emptiness/subsingleton collapse on `Fin 2`, positive separable compact surjection onto `Bool`, and essentiality of `[Nonempty K]` witnessed on `Empty`.

**Main definitions**

- `TopologicalSpace.stoneCechRemainderHomeomorphFreeUltrafilter`: canonical homeomorphism between the Stone--Čech remainder `(Set.range stoneCechUnit)ᶜ` of a discrete space `α` and `{U : Ultrafilter α // U.IsFree}`.
- `Order.Ideal.finiteQuotientBasicClopen`: basic clopen realization sending `[s]` in $\mathcal{P}(\alpha)/\mathit{fin}$ to `{U : {U : Ultrafilter α // U.IsFree} | s ∈ U.1}`.
- `Order.Ideal.finiteQuotientOrderIsoClopens`: canonical order isomorphism between `(Order.Ideal.finiteIdeal α).BooleanQuotient` and `TopologicalSpace.Clopens {U : Ultrafilter α // U.IsFree}`.
- `TopologicalSpace.stoneSpectrumFiniteQuotientHomeomorph`: Stone duality homeomorphism `StoneSpectrum (Order.Ideal.finiteIdeal α).BooleanQuotient ≃ₜ {U : Ultrafilter α // U.IsFree}`.

**Main results**

- `Ultrafilter.setOf_isFree_eq_compactificationRemainder`, `Ultrafilter.isClosed_setOf_isFree`, `Ultrafilter.instCompactSpaceIsFreeSubtype`: remainder characterization, closedness, and compactness of `{U : Ultrafilter α // U.IsFree}`.
- `Order.Ideal.sdiff_mem_finiteIdeal_iff_forall_isFree`, `Order.Ideal.symmDiff_mem_finiteIdeal_iff_forall_isFree`, `Order.Ideal.finiteQuotientBasicClopen_bijective`, `Order.Ideal.mem_finiteQuotientOrderIsoClopens_symm_iff`, `Order.Ideal.nontrivial_finiteIdeal_booleanQuotient_iff_infinite`: duality between $\mathcal{P}(\alpha)/\mathit{fin}$ and `{U : Ultrafilter α // U.IsFree}`.
- `TopologicalSpace.exists_continuous_surjective_ultrafilterRemainder_nat`, `BooleanAlgebra.exists_injective_boundedLatticeHom_finiteQuotient`, `StoneSpectrum.exists_continuous_surjective_iff_exists_injective_boundedLatticeHom`: continuous images of $\mathbb{N}^*$, embeddings of clopen algebras into $\mathcal{P}(\mathbb{N})/\mathit{fin}$, and Stone duality for surjections and embeddings.
- `Ultrafilter.nonempty_isFree_nat`, `Order.Ideal.nontrivial_finiteIdeal_booleanQuotient_nat`, `Ultrafilter.isEmpty_isFree_fin_two`, `Order.Ideal.subsingleton_finiteIdeal_booleanQuotient_fin_two`, `TopologicalSpace.exists_continuous_surjective_ultrafilterRemainder_nat_bool`, `TopologicalSpace.not_exists_continuousMap_ultrafilterRemainder_nat_empty`: positive, negative, and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for free-ultrafilter remainder homeomorphism, Boolean isomorphism Clopens(βℕ \ ℕ) ≃o P(ℕ)/fin, and separable compact surjections. (11 declarations; Parovičenko 1993)
- *theorem, close match* — Main theorems and characterizations for free-ultrafilter remainder homeomorphism, Boolean isomorphism Clopens(βℕ \ ℕ) ≃o P(ℕ)/fin, and separable compact surjections. (11 declarations; Čech 1937)

**Sources**: [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*; [Parovičenko 1993](https://doi.org/10.1007/978-3-0348-7524-0_8), *On A Universal Bicompactum of Weight N*; [Čech 1937](https://doi.org/10.2307/1968839), *On Bicompact Spaces*


### Closed Ultrafilters, the Wallman Space, and Wallman's Normality Theorem

`PaperLib.Topology.Compactification.Wallman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Compactification/Wallman.lean) · 83 public theorems · 7 definitions · 932 lines

This module formalizes Henry Wallman's 1938 compactification $wX$ (`TopologicalSpace.WallmanSpace`) of an arbitrary topological space $X$ from the coframe `TopologicalSpace.Closeds X` of closed subsets of $X$, together with basic closed and basic open Wallman sets, the principal closed ultrafilter map $\omega_X : X \to wX$ (`TopologicalSpace.wallmanUnit`), unconditional quasi-compact $T_1$ structure, $R_0$ dense-inducing and $T_1$ dense-embedding criteria, Wallman's normality theorem characterizing Hausdorff separation of $wX$ via normality of $X$, universal continuous extension into compact Hausdorff spaces (`TopologicalSpace.wallmanExtend`), the canonical homeomorphism $wX \simeq_{\mathrm{t}} \beta X$ (`TopologicalSpace.wallmanHomeomorphStoneCech`), and nontrivial positive and negative separation witnesses on $\mathbb{N}$ and `CofiniteTopology ℕ`.

**Main declarations**

- `TopologicalSpace.WallmanSpace`: the Wallman space $wX$ of maximal proper closed filters on `TopologicalSpace.Closeds X`, equipped with `SetLike`, `@[ext]`, primality (`WallmanSpace.sup_mem_iff`), and the topology generated by `WallmanSpace.basicOpen`.
- `TopologicalSpace.WallmanSpace.basicClosed`, `TopologicalSpace.WallmanSpace.basicOpen`: basic closed sets $F^*$ and basic open sets $U^\#$ with exact complement duality.
- `TopologicalSpace.WallmanSpace.instCompactSpace`, `TopologicalSpace.WallmanSpace.instT1Space`: unconditional quasi-compactness and $T_1$ separation of `WallmanSpace X` for every space $X$.
- `TopologicalSpace.wallmanUnit`: principal closed ultrafilter map $\omega_X : X \to wX$ on $R_0$ spaces (`isDenseInducing_wallmanUnit`, `closure_image_wallmanUnit_coe`, `injective_wallmanUnit_iff_t1Space`, `isDenseEmbedding_wallmanUnit`).
- `TopologicalSpace.t2Space_wallmanSpace_iff_normalSpace`: Wallman's theorem ($wX$ is $T_2$ iff $X$ is normal, on $R_0$ spaces).
- `TopologicalSpace.wallmanExtend`, `TopologicalSpace.wallmanHomeomorphStoneCech`: universal continuous extension into compact Hausdorff spaces $K$ and canonical homeomorphism $wX \simeq_{\mathrm{t}} \beta X$ on normal $R_0$ spaces.
- `TopologicalSpace.WallmanSpace.instNontrivialNat`, `TopologicalSpace.not_normalSpace_cofiniteTopology_nat`, `TopologicalSpace.not_t2Space_wallmanSpace_cofiniteTopology_nat`: nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Wallman closed-ultrafilter space wX, Wallman's T₂-normality characterization, and canonical homeomorphism wX ≃ₜ βX on normal R₀ spaces. (14 declarations; Wallman 1938)
- *theorem, close match* — Main theorems and characterizations for Wallman closed-ultrafilter space wX, Wallman's T₂-normality characterization, and canonical homeomorphism wX ≃ₜ βX on normal R₀ spaces. (14 declarations; Čech 1937)

**Sources**: Engelking 1989, *General Topology*; [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; [Wallman 1938](https://doi.org/10.2307/1968717), *Lattices and Topological Spaces*; [Čech 1937](https://doi.org/10.2307/1968839), *On Bicompact Spaces*


