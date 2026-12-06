# Infinite Dimensional Manifolds

Area `PaperLib.Topology.InfiniteDimensionalManifolds` of DeepMind's PaperLib: 13 modules, 489 public theorems, 79 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbsoluteRetract` | 72 | Absolute Retracts, Absolute Extensors, and Dugundji's Extension Theorem |
| `AbsoluteRetractGluing` | 33 | Borsuk Gluing, Joins, Mapping Cylinders, and Geometric Polyhedra as Absolute Retracts |
| `CurtisDobrowolskiMogilski` | 30 | The Curtis–Dobrowolski–Mogilski Theorem on $\sigma$-Compact Convex Sets |
| `CurtisDobrowolskiMogilski/Models` | 31 | Model $\sigma$-Compact Convex Sets for the Curtis–Dobrowolski–Mogilski Theorem |
| `DeformationNegligible` | 50 | Deformation-Negligible Closed Subsets and Melikhov's AR Complement Theorem |
| `DiscreteCells` | 34 | Toruńczyk's Discrete-Cells Property and Hilbert-Space Witnesses |
| `DisjointMaps` | 18 | Toruńczyk's Disjoint-Maps Property |
| `GroupDiscreteCells` | 6 | Dobrowolski–Toruńczyk Discrete-Cells Theorem for Topological Groups |
| `HilbertFactorStabilization` | 29 | Hilbert-Space Factor Stabilization, Klee's Closed-Ball Theorem, and Rigidity Corollaries |
| `KellerTheorem` | 16 | Keller's Theorem, Countable Products of Absolute Retracts, and Convex General Position |
| `ModelSpace` | 61 | Model Spaces of Infinite-Dimensional Manifold Topology |
| `NeighborhoodRetract` | 77 | Bounded-Lipschitz Normed Embeddings, Metrizable ANRs, and Hanner's Theorem |
| `SigmaCompactConvex` | 32 | The $\Sigma$-Model Space and Locally Convex Curtis–Dobrowolski–Mogilski Corollaries |

### Absolute Retracts, Absolute Extensors, and Dugundji's Extension Theorem

`PaperLib.Topology.InfiniteDimensionalManifolds.AbsoluteRetract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/AbsoluteRetract.lean) · 72 public theorems · 4 definitions · 938 lines

This module develops topological retracts, subset retracts, absolute extensors for metrizable spaces ($\mathrm{AE}(\mathcal{M})$), and absolute retracts for metrizable spaces ($\mathrm{AR}(\mathcal{M})$) in infinite-dimensional topology:

1. **Topological and subset retracts** (`TopologicalSpace.IsRetract`, `TopologicalSpace.IsSubsetRetract`): inclusion-retraction pairs, subset retractions, section embeddings, product closure, hereditary topological invariants, and witnesses.
2. **Absolute extensors and Borsuk's absolute retracts**: $\mathrm{AE}(\mathcal{M})$ and $\mathrm{AR}(\mathcal{M})$ predicates, retract/homeomorphism/product stability, subset-retract characterization, and `TietzeExtension` bridge.
3. **Dugundji's extension theorem**: cross-universe continuous extension with convex-hull image containment from closed subsets of metrizable spaces into nonempty convex subsets of locally convex real vector spaces.
4. **Wojdysławski's closed-in-convex-hull isometric embedding**: closed embedding of any metric space $Y$ into the convex hull of its `TauCeti.kuratowskiEmbedding` image in $Y \to_b \mathbb{R}$.
5. **Borsuk–Dugundji characterization and Hilbert-cube equivalences**: equivalence of $\mathrm{AR}(\mathcal{M})$ with metrizable $\mathrm{AE}(\mathcal{M})$, cross-universe retract and product closure, metrizable convex-subset realizations, and compact characterizations via `TopologicalSpace.HilbertCube` and `TietzeExtension`.

**Main declarations**

- `TopologicalSpace.IsRetract`, `TopologicalSpace.isRetract_iff`, `TopologicalSpace.IsSubsetRetract`, `TopologicalSpace.isSubsetRetract_iff`: space-level and subset retract predicates.
- `TopologicalSpace.IsAbsoluteExtensorForMetrizable`, `TopologicalSpace.isAbsoluteExtensorForMetrizable_iff`: absolute extensor property for metrizable spaces.
- `TopologicalSpace.IsAbsoluteRetractForMetrizable`, `TopologicalSpace.isAbsoluteRetractForMetrizable_iff`, `TopologicalSpace.isAbsoluteRetractForMetrizable_iff_isSubsetRetract_range`: Borsuk's absolute retract property and its closed-image subset-retract characterization.
- `TopologicalSpace.dugundji_extension_of_convex`, `TopologicalSpace.dugundji_extension_space`: Dugundji's extension theorem with convex-hull range containment for locally convex real topological vector spaces.
- `TopologicalSpace.isClosed_preimage_range_kuratowskiEmbedding_convexHull`, `TopologicalSpace.isClosedEmbedding_kuratowskiEmbedding_convexHull`: Wojdysławski's closed-in-convex-hull embedding theorem for `TauCeti.kuratowskiEmbedding`.
- `TopologicalSpace.IsAbsoluteRetractForMetrizable.exists_extension`, `TopologicalSpace.isAbsoluteRetractForMetrizable_iff_isAbsoluteExtensorForMetrizable`: the Borsuk–Dugundji theorem identifying $\mathrm{AR}(\mathcal{M})$ with metrizable $\mathrm{AE}(\mathcal{M})$ and establishing cross-universe extension.
- `TopologicalSpace.isAbsoluteRetractForMetrizable_iff_isRetract_hilbertCube`, `TopologicalSpace.isAbsoluteRetractForMetrizable_iff_tietzeExtension`: characterizations of compact metrizable absolute retracts via `TopologicalSpace.HilbertCube` and `TietzeExtension`.

**Sources**: [Borsuk 1967](https://openalex.org/W615884439), *Theory of Retracts*; [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Dugundji 1951](https://doi.org/10.2140/pjm.1951.1.353), *An extension of Tietze's theorem*


### Borsuk Gluing, Joins, Mapping Cylinders, and Geometric Polyhedra as Absolute Retracts

`PaperLib.Topology.InfiniteDimensionalManifolds.AbsoluteRetractGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/AbsoluteRetractGluing.lean) · 33 public theorems · 8 definitions · 919 lines

This module develops gluing and permanence theorems for metrizable absolute retracts ($\mathrm{AR}(\mathfrak{M})$) and metrizable absolute neighborhood retracts ($\mathrm{ANR}(\mathfrak{M})$) under standard Lean axioms: Borsuk's closed-union and `ClosedGluing` theorems, $\mathrm{AR}(\mathfrak{M})$ permanence of `MetrizableJoin`, bounded-Lipschitz join retractions onto `MetrizableCylinder` and `PartialMetrizableCylinder`, $\mathrm{ANR}(\mathfrak{M})$ and $\mathrm{AR}(\mathfrak{M})$ theorems for locally finite `Geometry.SimplicialComplex` polyhedra, and concrete interval, cylinder, segment, and `Circle` sharpness witnesses.

**Main declarations**

- `TopologicalSpace.isAbsoluteRetractForMetrizable_of_isClosed_union`, `TopologicalSpace.ClosedGluing.isAbsoluteRetractForMetrizable`, `TopologicalSpace.ClosedGluing.isAbsoluteNeighborhoodRetractForMetrizable`
- `TopologicalSpace.MetrizableJoin.isAbsoluteRetractForMetrizable`, `TopologicalSpace.MetrizableCylinder.exists_retraction_join`, `TopologicalSpace.MetrizableCylinder.isAbsoluteRetractForMetrizable`, `TopologicalSpace.PartialMetrizableCylinder.isAbsoluteRetractForMetrizable`
- `Geometry.SimplicialComplex.isAbsoluteNeighborhoodRetractForMetrizable_space`, `Geometry.SimplicialComplex.isAbsoluteRetractForMetrizable_space`, `TopologicalSpace.not_isAbsoluteRetractForMetrizable_circle`

**Sources**: [Borsuk 1967](https://openalex.org/W615884439), *Theory of Retracts*; [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Hanner 1951](https://doi.org/10.1007/bf02591376), *Some theorems on absolute neighborhood retracts*


### The Curtis–Dobrowolski–Mogilski Theorem on $\sigma$-Compact Convex Sets

`PaperLib.Topology.InfiniteDimensionalManifolds.CurtisDobrowolskiMogilski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/CurtisDobrowolskiMogilski.lean) · 30 public theorems · 6 definitions · 881 lines

Flags: 7 results depend on megatheorems

This module proves the **Curtis–Dobrowolski–Mogilski theorem** `TopologicalSpace.curtis_dobrowolski_mogilski` (Curtis, Dobrowolski, and Mogilski, 1984) as a `@[megatheorem_corollary]` of Toruńczyk's $\ell_2$-characterization (`PaperLib.TopologicalSpace.torunczyk_ell2_characterization`), classifying pairs $(\overline{C}, C)$ for $\sigma$-compact convex subsets $C$ of completely metrizable locally convex real topological vector spaces (Fréchet spaces) $E$. It builds on (and publicly re-exports) the convex model sets proved under standard Lean axioms in `PaperLib.Topology.InfiniteDimensionalManifolds.CurtisDobrowolskiMogilski.Models`, together with the pure standard-Lean-axioms infrastructure in `CapSetUniqueness`, `ConvexDiscreteCells`, and `ConvexCapSet`:

1. **Per-pair implication, hypothesis sharpness (under standard Lean axioms), and main theorem**: `SatisfiesCurtisDobrowolskiMogilskiFor`, Baire-category incompleteness of $\ell_2^f$ (`not_isCompletelyMetrizableSpace_finiteSupportL2`), completeness sharpness on `incompleteModelConvexSet` in $\ell_2^f \times \mathbb{R}^{\mathbb{N}}$, non-local-compactness sharpness on `unitCubeSeq` in $\mathbb{R}^{\mathbb{N}}$, $\sigma$-compactness sharpness on $\overline{M} \subseteq \ell_2 \times \mathbb{R}^{\mathbb{N}}$ via `not_isSigmaCompact_univ_ell2Space`, and the main theorem `curtis_dobrowolski_mogilski`;
2. **Separable closed-subspace reduction (under standard Lean axioms) and unconditional `@[megatheorem_corollary]` corollaries**: closed $\mathbb{R}$-linear topological embedding from a `Type 0` separable completely metrizable real topological vector space (`exists_small_closedLinearEmbedding_of_isSigmaCompact`, preserving local convexity via `Topology.IsInducing.locallyConvexSpace`), cross-universe pair, subspace, dense-ambient, and infinite-dimensional corollaries, and concrete Fréchet-space corollaries on `eventuallyUnitIntervalSeq`.

**Main declarations**

- `TopologicalSpace.SatisfiesCurtisDobrowolskiMogilskiFor`, `TopologicalSpace.not_isCompletelyMetrizableSpace_finiteSupportL2`, `TopologicalSpace.incompleteModelConvexSet`, `TopologicalSpace.not_isPairHomeomorphic_closure_incompleteModelConvexSet`, `TopologicalSpace.not_satisfiesCurtisDobrowolskiMogilskiFor_incompleteModelConvexSet`, `TopologicalSpace.unitCubeSeq_locallyCompact_sharpness`, `TopologicalSpace.not_isSigmaCompact_univ_ell2Space`, `TopologicalSpace.closureModelConvexSet_not_isSigmaCompact_sharpness`: per-pair implication and sharpness counterexamples (under standard Lean axioms) for completeness, non-local-compactness, and $\sigma$-compactness.
- `TopologicalSpace.curtis_dobrowolski_mogilski`: universe-polymorphic theorem classifying $(\overline{C}, C) \cong (\ell_2 \times Q, \ell_2^f \times Q)$ in Fréchet spaces, proved from `PaperLib.TopologicalSpace.torunczyk_ell2_characterization` via `CapSetUniqueness`, `ConvexDiscreteCells`, and `ConvexCapSet`.
- `TopologicalSpace.exists_small_closedLinearEmbedding_of_isSigmaCompact`: separable closed-subspace reduction from arbitrary universes to `Type 0` (under standard Lean axioms).
- `TopologicalSpace.isPairHomeomorphic_closure_of_isSigmaCompact_convex`, `TopologicalSpace.nonempty_subspace_homeomorph_finiteSupportL2_prod_hilbertCube`, `TopologicalSpace.isPairHomeomorphic_of_dense_isSigmaCompact_convex`, `TopologicalSpace.isPairHomeomorphic_of_not_finiteDimensional_dense_isSigmaCompact_convex`, `TopologicalSpace.isPairHomeomorphic_pi_nat_real_eventuallyUnitIntervalSeq`, `TopologicalSpace.nonempty_eventuallyUnitIntervalSeq_homeomorph`: unconditional `@[megatheorem_corollary]` consequences of `TopologicalSpace.curtis_dobrowolski_mogilski`.

**Literature-linked results**

- *theorem, exact match* — Curtis–Dobrowolski–Mogilski (1984) pair-homeomorphism classification (cl(C), C) ≃ (ℓ_2 × Q, ℓ_2^f × Q) for σ-compact convex subsets of Fréchet spaces, proved from Toruńczyk's ℓ_2-characterization via discrete cells and compact-absorbing sets. (1 declaration; Curtis, Dobrowolski & Mogilski 1984)
- *theorem, exact match* — Derived corollaries of the Curtis–Dobrowolski–Mogilski theorem for dense σ-compact convex subsets and eventually-[0,1] sequences in ℝ^ℕ. (4 declarations; Curtis, Dobrowolski & Mogilski 1984; Bestvina & Mogilski 1986)

**Sources**: [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; [Curtis, Dobrowolski & Mogilski 1984](https://doi.org/10.1090/s0002-9947-1984-0743748-7), *Some applications of the topological characterizations of the sigma-compact spaces l_2^f and Σ*; [Bestvina & Mogilski 1986](https://doi.org/10.1307/mmj/1029003410), *Characterizing certain incomplete infinite-dimensional absolute retracts*


### Model $\sigma$-Compact Convex Sets for the Curtis–Dobrowolski–Mogilski Theorem

`PaperLib.Topology.InfiniteDimensionalManifolds.CurtisDobrowolskiMogilski.Models` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/CurtisDobrowolskiMogilski/Models.lean) · 31 public theorems · 7 definitions · 478 lines

This module provides the (under standard Lean axioms) absolute-retract and convex model-set infrastructure underlying `PaperLib.Topology.InfiniteDimensionalManifolds.CurtisDobrowolskiMogilski`:

1. **Unconditional absolute-retract property of $\ell_2$**: $\ell_2 \in \mathrm{AR}(\mathcal{M})$ (`TopologicalSpace.isAbsoluteRetractForMetrizable_ell2Space`);
2. **Coordinate-cube and eventually-$[0, 1]$ models in $\mathbb{R}^{\mathbb{N}}$**: `unitCubeSeq` ($Q_{\mathbb{R}} = [0, 1]^{\mathbb{N}}$) with its canonical homeomorphism `unitCubeSeqHomeomorphHilbertCube` ($Q_{\mathbb{R}} \simeq_t Q$), `eventuallyUnitIntervalSeq` ($C_{\infty} \subseteq \mathbb{R}^{\mathbb{N}}$), convexity, compactness, $\sigma$-compactness, density, non-local-compactness of $\mathbb{R}^{\mathbb{N}}$, and infinite-dimensional affine vector span of $Q_{\mathbb{R}}$;
3. **Canonical pair-homeomorphism models**: `modelConvexSet` ($M = \ell_2^f \times Q_{\mathbb{R}} \subseteq \ell_2 \times \mathbb{R}^{\mathbb{N}}$) and `modelConvexSetProdUnitInterval` ($M \times [0, 1] \subseteq (\ell_2 \times \mathbb{R}^{\mathbb{N}}) \times \mathbb{R}$), both unconditionally verified under standard Lean axioms to satisfy all Curtis–Dobrowolski–Mogilski hypotheses and the pair-homeomorphism conclusion $(\overline{C}, C) \cong (\ell_2 \times Q, \ell_2^f \times Q)$.

**Main declarations**

- `TopologicalSpace.isAbsoluteRetractForMetrizable_ell2Space`: unconditional proof of $\ell_2 \in \mathrm{AR}(\mathcal{M})$.
- `TopologicalSpace.unitCubeSeq`, `TopologicalSpace.unitCubeSeqHomeomorphHilbertCube`, `TopologicalSpace.eventuallyUnitIntervalSeq`, `TopologicalSpace.modelConvexSet`, `TopologicalSpace.modelConvexSetProdUnitInterval`: convex model sets in $\mathbb{R}^{\mathbb{N}}$, $\ell_2 \times \mathbb{R}^{\mathbb{N}}$, and $(\ell_2 \times \mathbb{R}^{\mathbb{N}}) \times \mathbb{R}$.
- `TopologicalSpace.isPairHomeomorphic_closure_modelConvexSet`, `TopologicalSpace.isAbsoluteRetractForMetrizable_closure_modelConvexSet`, `TopologicalSpace.isPairHomeomorphic_closure_modelConvexSetProdUnitInterval`, `TopologicalSpace.modelConvexSetProdUnitInterval_hypotheses`: unconditional (Lean with standard axioms) base-case verifications of $(\overline{C}, C) \cong (\ell_2 \times Q, \ell_2^f \times Q)$ and all hypotheses.

**Sources**: [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Curtis, Dobrowolski & Mogilski 1984](https://doi.org/10.1090/s0002-9947-1984-0743748-7), *Some applications of the topological characterizations of the sigma-compact spaces l_2^f and Σ*


### Deformation-Negligible Closed Subsets and Melikhov's AR Complement Theorem

`PaperLib.Topology.InfiniteDimensionalManifolds.DeformationNegligible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/DeformationNegligible.lean) · 50 public theorems · 4 definitions · 1,106 lines

This module develops deformation-negligible and additively deformation-negligible closed subsets of topological spaces, Melikhov's characterization of metrizable absolute retracts under passage to complements of deformation-negligible closed subsets, the canonical closed additive deformation-negligible embedding of any metrizable space into a metrizable absolute retract, and elementary positive and negative witnesses:

1. **Deformation-negligible closed subsets** (`TopologicalSpace.IsDeformationNegligible`): definitional characterization, empty and closed-subset stability, homeomorphism invariance, density and sequential approximation from the complement, and product/boundary closure laws.
2. **Additive homotopies and additively deformation-negligible closed subsets** (`TopologicalSpace.IsAdditiveHomotopy`, `TopologicalSpace.IsAdditiveDeformationNegligible`): semigroup-time homotopy condition, implication to `IsDeformationNegligible`, homeomorphism invariance, and product stability.
3. **Melikhov's AR complement theorem**: for any metrizable space $M$ and any deformation-negligible closed subset $X \subseteq M$, $M$ is an absolute retract for metrizable spaces ($\mathrm{AR}(\mathfrak{M})$) if and only if its open complement $M \setminus X$ is an absolute retract for metrizable spaces.
4. **Canonical closed additive deformation-negligible AR embedding**: every metrizable space $X$ in `Type u` admits a closed topological embedding $e : X \hookrightarrow M$ into an $\mathrm{AR}(\mathfrak{M})$ space $M$ in `Type u` whose image $e(X)$ is additively deformation-negligible in $M$ (via `X →ᵇ ℝ` when $X$ is empty, and Wojdysławski's convex hull of `TauCeti.kuratowskiEmbedding` stabilized with `unitInterval` when $X$ is nonempty).
5. **Positive and negative witnesses**: $\{0\}$ in $[0, 1]$ (additively deformation-negligible), $\{0, 1\}$ in $[0, 1]$ (deformation-negligible), $\{1 / 2\}$ in $[0, 1]$ (not deformation-negligible, despite dense complement), and $\{\mathrm{true}\}$ in `Bool` (not deformation-negligible), together with resulting complement AR witnesses and sharpness.

**Main declarations**

- `TopologicalSpace.IsDeformationNegligible`, `TopologicalSpace.isDeformationNegligible_iff`: deformation-negligible closed subsets.
- `TopologicalSpace.IsAdditiveHomotopy`, `TopologicalSpace.isAdditiveHomotopy_iff`, `TopologicalSpace.IsAdditiveDeformationNegligible`, `TopologicalSpace.isAdditiveDeformationNegligible_iff`: additive homotopies and additively deformation-negligible closed subsets.
- `TopologicalSpace.IsAbsoluteRetractForMetrizable.compl_of_isDeformationNegligible`, `TopologicalSpace.isAbsoluteRetractForMetrizable_of_compl_of_isDeformationNegligible`, `TopologicalSpace.isAbsoluteRetractForMetrizable_iff_compl_of_isDeformationNegligible`: Melikhov's complement equivalence for metrizable absolute retracts.
- `TopologicalSpace.exists_isClosedEmbedding_ar`, `TopologicalSpace.isAdditiveDeformationNegligible_prod_unitInterval_zero`, `TopologicalSpace.exists_closed_embedding_additive_deformation_negligible_ar`: universe-preserving canonical closed additive deformation-negligible AR embedding.
- `TopologicalSpace.isAdditiveDeformationNegligible_singleton_zero_unitInterval`, `TopologicalSpace.isDeformationNegligible_pair_zero_one_unitInterval`, `TopologicalSpace.not_isDeformationNegligible_singleton_half_unitInterval`, `TopologicalSpace.not_isDeformationNegligible_true_bool`: concrete positive and negative witnesses.

**Sources**: [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Toruńczyk 1978](https://doi.org/10.4064/fm-101-2-93-110), *Concerning locally homotopy negligible sets and characterization of l_2-manifolds*; [Wojdysławski 1939](https://doi.org/10.4064/fm-32-1-184-192), *Rétractes absolus et hyperespaces des continus*


### Toruńczyk's Discrete-Cells Property and Hilbert-Space Witnesses

`PaperLib.Topology.InfiniteDimensionalManifolds.DiscreteCells` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/DiscreteCells.lean) · 34 public theorems · 7 definitions · 913 lines

This module develops discrete families of subsets (`TopologicalSpace.IsDiscreteFamily`), Toruńczyk's discrete-cells property (`TopologicalSpace.HasTorunczykDiscreteCellsProperty`), an explicit coordinate-shift homeomorphism $\ell_2 \times \mathbb{R} \simeq_t \ell_2$, (Lean with standard axioms) Hilbert-space witnesses on $\ell_2$, $\ell_2^f$, $\ell_2 \times \mathbb{R}$, and non-separable $\ell^2(\mathbb{R})$, and the locally-compact obstruction ruling out the discrete-cells property and homeomorphism to $\ell_2$ on nonempty $T_1$ weakly locally compact spaces (including $\mathbb{R}$ and the Hilbert cube $Q$).

**Main declarations**

- `TopologicalSpace.IsDiscreteFamily`, `TopologicalSpace.isDiscreteFamily_iff`, `TopologicalSpace.IsDiscreteFamily.mono`, `TopologicalSpace.IsDiscreteFamily.of_homeomorph`, `TopologicalSpace.isDiscreteFamily_iff_of_homeomorph`, `TopologicalSpace.IsDiscreteFamily.pairwise_disjoint`, `TopologicalSpace.isDiscreteFamily_of_locallyFinite_pairwise_disjoint_isClosed`, `TopologicalSpace.not_isDiscreteFamily_nat_nonempty_of_isCompact`: discrete families of subsets.
- `TopologicalSpace.HasTorunczykDiscreteCellsProperty`, `TopologicalSpace.hasTorunczykDiscreteCellsProperty_iff`, `TopologicalSpace.HasTorunczykDiscreteCellsProperty.of_homeomorph`, `TopologicalSpace.hasTorunczykDiscreteCellsProperty_iff_of_homeomorph`, `TopologicalSpace.HasTorunczykDiscreteCellsProperty.prod_left_of_compactSpace`, `TopologicalSpace.HasTorunczykDiscreteCellsProperty.prod_right_of_compactSpace`, `TopologicalSpace.HasTorunczykDiscreteCellsProperty.forall_finCube`: Toruńczyk's discrete-cells property, topological invariance, compact-factor product absorption, and finite-cube specialization.
- `TopologicalSpace.ell2SpaceProdRealHomeomorph`: explicit coordinate-shift homeomorphism $\ell_2 \times \mathbb{R} \simeq_t \ell_2$ with coordinate evaluation lemmas.
- `TopologicalSpace.hasTorunczykDiscreteCellsProperty_ell2Space`, `TopologicalSpace.hasTorunczykDiscreteCellsProperty_finiteSupportL2`, `TopologicalSpace.hasTorunczykDiscreteCellsProperty_of_homeomorph_ell2Space`, `TopologicalSpace.hasTorunczykDiscreteCellsProperty_of_nonempty_homeomorph_ell2Space`, `TopologicalSpace.hasTorunczykDiscreteCellsProperty_ell2Space_prod_real`, `TopologicalSpace.hasTorunczykDiscreteCellsProperty_lp_real`, `TopologicalSpace.not_separableSpace_lp_real`: proved under standard Lean axioms, Hilbert-space witnesses.
- `TopologicalSpace.not_hasTorunczykDiscreteCellsProperty_of_weaklyLocallyCompactSpace`, `TopologicalSpace.not_hasTorunczykDiscreteCellsProperty_real`, `TopologicalSpace.not_hasTorunczykDiscreteCellsProperty_hilbertCube`, `TopologicalSpace.not_nonempty_homeomorph_ell2Space_of_weaklyLocallyCompactSpace`, `TopologicalSpace.not_nonempty_real_homeomorph_ell2Space`, `TopologicalSpace.not_nonempty_hilbertCube_homeomorph_ell2Space`: locally-compact obstruction.

**Sources**: [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Toruńczyk 1981](https://doi.org/10.4064/fm-111-3-247-262), *Characterizing Hilbert space topology*


### Toruńczyk's Disjoint-Maps Property

`PaperLib.Topology.InfiniteDimensionalManifolds.DisjointMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/DisjointMaps.lean) · 18 public theorems · 4 definitions · 465 lines

This module develops Toruńczyk's disjoint-maps property (`HasTorunczykDisjointMapsProperty`) on pseudo-metric spaces: every pair of continuous maps $f, g : Q \to X$ from the Hilbert cube $Q = [0, 1]^{\mathbb{N}}$ can be uniformly $\varepsilon$-approximated by continuous maps $f', g' : Q \to X$ with disjoint images. We establish equivalent characterizations via uniform suprema, pointwise strict and non-strict bounds, two-sheeted maps on $Q \times \mathrm{Bool}$, and finite cubes $[0, 1]^n$, prove compact-homeomorphism invariance and Cartesian product absorption, and exhibit nontrivial witnesses on $Q$ and $[0, 1]$ (deducing $[0, 1] \not\simeq_t Q$).

**Main declarations**

- `TopologicalSpace.HasTorunczykDisjointMapsProperty`, `TopologicalSpace.hasTorunczykDisjointMapsProperty_iff`: Toruńczyk's disjoint-maps property.
- `TopologicalSpace.csSup_range_dist_lt_iff`, `TopologicalSpace.hasTorunczykDisjointMapsProperty_iff_forall_dist_lt`, `TopologicalSpace.hasTorunczykDisjointMapsProperty_iff_prod_bool`, `TopologicalSpace.hasTorunczykDisjointMapsProperty_iff_forall_finCube`: equivalent formulations.
- `TopologicalSpace.HasTorunczykDisjointMapsProperty.of_homeomorph`, `TopologicalSpace.HasTorunczykDisjointMapsProperty.prod_left`, `TopologicalSpace.HasTorunczykDisjointMapsProperty.prod_right`: homeomorphism invariance and Cartesian product absorption.
- `TopologicalSpace.hasTorunczykDisjointMapsProperty_hilbertCube`, `TopologicalSpace.hasTorunczykDisjointMapsProperty_of_homeomorph_hilbertCube`, `TopologicalSpace.hasTorunczykDisjointMapsProperty_of_nonempty_homeomorph_hilbertCube`, `TopologicalSpace.not_hasTorunczykDisjointMapsProperty_unitInterval`, `TopologicalSpace.not_nonempty_unitInterval_homeomorph_hilbertCube`, `TopologicalSpace.exists_nontrivial_hasTorunczykDisjointMapsProperty`, `TopologicalSpace.exists_nontrivial_not_hasTorunczykDisjointMapsProperty`: positive and negative nontrivial compact metric witnesses and $[0, 1] \not\simeq_t Q$.

**Sources**: [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Chapman 1976](https://doi.org/10.1090/cbms/028), *Lectures on Hilbert Cube Manifolds*; [Toruńczyk 1980](https://doi.org/10.4064/fm-106-1-31-40), *On CE-images of the Hilbert cube and characterization of Q-manifolds*


### Dobrowolski–Toruńczyk Discrete-Cells Theorem for Topological Groups

`PaperLib.Topology.InfiniteDimensionalManifolds.GroupDiscreteCells` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/GroupDiscreteCells.lean) · 6 public theorems · 3 definitions · 1,025 lines

This module proves, under standard Lean axioms, the core topological-group theorem of Dobrowolski and Toruńczyk (1981): every non-locally-compact completely metrizable topological group $G \in \mathrm{AR}(\mathfrak{M})$ satisfies Toruńczyk's discrete-cells property `TopologicalSpace.HasTorunczykDiscreteCellsProperty`. Together with Toruńczyk's characterization of $\ell_2$, this immediately implies the Dobrowolski–Toruńczyk theorem $G \simeq_t \ell_2$ for non-locally-compact Polish topological groups in $\mathrm{AR}(\mathfrak{M})$.

**Main declarations**

- `TopologicalSpace.isRaikovComplete_of_isCompletelyMetrizableSpace`: every completely metrizable topological group is Raïkov-complete (`TopologicalGroup.IsRaikovComplete`).
- `TopologicalSpace.exists_separated_seq_in_nhds_one`: every neighborhood of $1$ in a non-locally-compact completely metrizable topological group equipped with a compatible metric inducing the left uniformity contains a uniformly separated sequence.
- `TopologicalSpace.exists_contraction_of_isAbsoluteRetractForMetrizable`: every pointed space in `TopologicalSpace.IsAbsoluteRetractForMetrizable` admits a continuous global contraction $H : [0, 1] \times X \to X$ from the basepoint $x_0$ to $\mathrm{id}_X$ fixing $x_0$.
- `TopologicalSpace.exists_curve_avoiding_isCompact`: dyadic curves $\gamma : (0, 1] \to G$ staying arbitrarily close to $1$ while avoiding any prescribed compact set $E \subseteq G$ at uniform scales $(\eta_j)_{j \in \mathbb{N}}$ depending only on $(G, d_L)$.
- `TopologicalSpace.hasTorunczykDiscreteCellsProperty_of_topologicalGroup`: every non-locally-compact completely metrizable topological group belonging to `TopologicalSpace.IsAbsoluteRetractForMetrizable` satisfies `TopologicalSpace.HasTorunczykDiscreteCellsProperty`.
- `TopologicalSpace.hasTorunczykDiscreteCellsProperty_of_topologicalAddGroup`: additive counterpart for non-locally-compact completely metrizable additive topological groups in `TopologicalSpace.IsAbsoluteRetractForMetrizable`.

**Sources**: [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Dobrowolski & Toruńczyk 1981](https://doi.org/10.1016/0166-8641(81)90001-8), *Separable complete ANR's admitting a group structure are Hilbert manifolds*


### Hilbert-Space Factor Stabilization, Klee's Closed-Ball Theorem, and Rigidity Corollaries

`PaperLib.Topology.InfiniteDimensionalManifolds.HilbertFactorStabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/HilbertFactorStabilization.lean) · 29 public theorems · 5 definitions · 1,026 lines

Flags: 16 results depend on megatheorems

This module develops explicit homeomorphisms, unconditional discrete-cells theorems, non-local-compactness criteria for products, and unconditional `@[megatheorem_corollary]` consequences of Toruńczyk's $\ell_2$-characterization and the Dobrowolski–Toruńczyk theorem:

1. **Explicit homeomorphisms on $\ell_2$**: the even-odd coordinate-interleaving homeomorphism `TopologicalSpace.ell2SpaceProdHomeomorph` ($\ell_2 \times \ell_2 \simeq_t \ell_2$) and the radial homeomorphism `TopologicalSpace.openUnitBallEll2Homeomorph` from the open unit ball $B(0, 1) \subset \ell_2$ onto $\ell_2$, with full `@[simp, grind =]` evaluation APIs.
2. **Discrete-cells theorems and non-local-compactness criteria**: `TopologicalSpace.hasTorunczykDiscreteCellsProperty_prod_ell2Space` and `TopologicalSpace.hasTorunczykDiscreteCellsProperty_ell2Space_prod` establishing `TopologicalSpace.HasTorunczykDiscreteCellsProperty` for $X \times \ell_2$ and $\ell_2 \times X$ for every metrizable space $X$ (without any compactness assumption), `TopologicalSpace.hasTorunczykDiscreteCellsProperty_closedBall_ell2Space` for every positive-radius closed ball $\overline{B}(x_0, r) \subseteq \ell_2$, and non-local-compactness criteria for countable and binary products (`TopologicalSpace.not_locallyCompactSpace_pi_nat_of_frequently_not_compactSpace`, `TopologicalSpace.not_locallyCompactSpace_prod_left`, `TopologicalSpace.not_locallyCompactSpace_prod_right`).
3. **Toruńczyk's unrestricted Polish-AR $\ell_2$-stabilization theorem and Klee's closed-ball theorem (`@[megatheorem_corollary]`)**: $X \times \ell_2 \simeq_t \ell_2$, $\ell_2 \times X \simeq_t \ell_2$, $X \times Y \simeq_t \ell_2$, $Y \times X \simeq_t \ell_2$, $X \times \mathbb{R}^{\mathbb{N}} \simeq_t \ell_2$, and $C \times \ell_2 \simeq_t \ell_2$ for arbitrary Polish absolute retracts and nonempty Polish convex subsets of locally convex real topological vector spaces, together with Klee's closed-ball theorem $\overline{B}(x_0, r) \simeq_t \ell_2$ for every $x_0 \in \ell_2$ and $r > 0$.
4. **Dobrowolski–Toruńczyk and Kadec–Anderson product and rigidity corollaries (`@[megatheorem_corollary]`)**: countable and binary products of Polish absolute-retract topological groups (multiplicative and additive), countable powers $G^{\mathbb{N}} \simeq_t \ell_2$ and $\ell_2^{\mathbb{N}} \simeq_t \ell_2$, countable products of Polish locally convex real vector spaces with infinitely many nontrivial factors, and Kadec–Anderson mutual homeomorphism rigidity $E_1 \simeq_t E_2$ across arbitrary universes for infinite-dimensional separable Fréchet and real Banach spaces.

**Main declarations**

- `TopologicalSpace.ell2SpaceProdHomeomorph`, `TopologicalSpace.openUnitBallEll2Homeomorph`: explicit homeomorphisms $\ell_2 \times \ell_2 \simeq_t \ell_2$ and $B_{\ell_2}(0, 1) \simeq_t \ell_2$.
- `TopologicalSpace.hasTorunczykDiscreteCellsProperty_prod_ell2Space`, `TopologicalSpace.hasTorunczykDiscreteCellsProperty_ell2Space_prod`, `TopologicalSpace.hasTorunczykDiscreteCellsProperty_closedBall_ell2Space`: discrete-cells theorems for arbitrary metrizable products with $\ell_2$ and closed balls in $\ell_2$.
- `TopologicalSpace.not_locallyCompactSpace_pi_nat_of_frequently_not_compactSpace`, `TopologicalSpace.not_locallyCompactSpace_prod_left`, `TopologicalSpace.not_locallyCompactSpace_prod_right`: non-local-compactness criteria for countable and binary products.
- `TopologicalSpace.nonempty_prod_ell2Space_homeomorph_ell2Space`, `TopologicalSpace.nonempty_ell2Space_prod_homeomorph_ell2Space`, `TopologicalSpace.nonempty_prod_homeomorph_ell2Space_of_polishSpace`, `TopologicalSpace.nonempty_polishSpace_prod_homeomorph_ell2Space`, `TopologicalSpace.nonempty_prod_pi_nat_real_homeomorph_ell2Space`, `TopologicalSpace.nonempty_convex_prod_ell2Space_homeomorph_ell2Space`: Toruńczyk's unrestricted Polish-AR $\ell_2$-stabilization theorems.
- `TopologicalSpace.nonempty_closedBall_homeomorph_ell2Space`: Klee's closed-ball theorem for $\ell_2$.
- `TopologicalSpace.nonempty_pi_nat_homeomorph_ell2Space_of_topologicalGroup`, `TopologicalSpace.nonempty_pi_nat_homeomorph_ell2Space_of_topologicalAddGroup`, `TopologicalSpace.nonempty_nat_pow_homeomorph_ell2Space_of_topologicalGroup`, `TopologicalSpace.nonempty_prod_homeomorph_ell2Space_of_topologicalGroup_left`, `TopologicalSpace.nonempty_prod_homeomorph_ell2Space_of_topologicalGroup_right`, `TopologicalSpace.nonempty_nat_pi_ell2Space_homeomorph_ell2Space`, `TopologicalSpace.nonempty_pi_nat_homeomorph_ell2Space_of_locallyConvexSpace`, `TopologicalSpace.nonempty_homeomorph_of_locallyConvexSpace`, `TopologicalSpace.nonempty_homeomorph_of_banachSpace`: Dobrowolski–Toruńczyk product and Kadec–Anderson mutual homeomorphism rigidity corollaries.

**Sources**: [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Klee 1953](https://doi.org/10.1090/s0002-9947-1953-0054850-x), *Convex Bodies and Periodic Homeomorphisms in Hilbert Space*; [Toruńczyk 1981](https://doi.org/10.4064/fm-111-3-247-262), *Characterizing Hilbert space topology*; [Dobrowolski & Toruńczyk 1981](https://doi.org/10.1016/0166-8641(81)90001-8), *Separable complete ANR's admitting a group structure are Hilbert manifolds*


### Keller's Theorem, Countable Products of Absolute Retracts, and Convex General Position

`PaperLib.Topology.InfiniteDimensionalManifolds.KellerTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/KellerTheorem.lean) · 16 public theorems · 1 definitions · 696 lines

Flags: 10 results depend on megatheorems

This module develops (under standard Lean axioms) general-position theorems for Toruńczyk's disjoint-maps property on countable products and infinite-dimensional compact convex sets, sharpness in Lean with standard axioms and base-case witnesses, and the resulting `@[megatheorem_corollary]` consequences of `PaperLib.TopologicalSpace.torunczyk_hilbertCube_characterization`:

1. **Under standard Lean axioms, general-position theorems and sharpness witnesses**:
- `TopologicalSpace.hasTorunczykDisjointMapsProperty_pi_nat_of_frequently_nontrivial`: every countable product $\prod_{n \in \mathbb{N}} X_n$ of pseudo-metric spaces with infinitely many nontrivial factors satisfies Toruńczyk's disjoint-maps property.
- `TopologicalSpace.hasTorunczykDisjointMapsProperty_of_compact_convex_metrizable` and `TopologicalSpace.hasTorunczykDisjointMapsProperty_of_compact_convex`: every infinite-dimensional compact metrizable convex subset $K$ of a locally convex real topological vector space satisfies Toruńczyk's disjoint-maps property.
- `TopologicalSpace.unitIntervalTailPUnit`, `TopologicalSpace.not_nonempty_unitInterval_prod_punit_homeomorph_hilbertCube`, `TopologicalSpace.unitInterval_compact_convex_finiteDimensional_sharpness`, and `TopologicalSpace.unitCubeSeq_keller_base_case_witness`: sharpness under standard Lean axioms counterexamples and base-case witnesses for countable products and Keller's theorem.
2. **Factor stabilization, countable products, and the Keller–Klee–Toruńczyk theorem** (`@[megatheorem_corollary]`):
- Metric-free compact-AR factor stabilization $Q \times Y \simeq_t Q$, $Y \times Q \simeq_t Q$, $Y \times X \simeq_t Q$, and $X \times Y \simeq_t Q$;
- Countable products of compact absolute retracts with infinitely many nontrivial factors ($\prod_{n \in \mathbb{N}} X_n \simeq_t Q$, $X^{\mathbb{N}} \simeq_t Q$, and countable products of nontrivial compact metrizable convex sets);
- The Keller–Klee–Toruńczyk theorem: every infinite-dimensional compact metrizable convex subset $K$ of a locally convex real topological vector space (and in particular every infinite-dimensional compact convex subset of a real normed space) is homeomorphic to `TopologicalSpace.HilbertCube`.

**Main declarations**

- `TopologicalSpace.hasTorunczykDisjointMapsProperty_pi_nat_of_frequently_nontrivial`: proved in standard Lean axioms, disjoint-maps property for countable products with infinitely many nontrivial factors.
- `TopologicalSpace.hasTorunczykDisjointMapsProperty_of_compact_convex_metrizable`, `TopologicalSpace.hasTorunczykDisjointMapsProperty_of_compact_convex`: proved in Lean with standard axioms, disjoint-maps property for infinite-dimensional compact convex sets in locally convex real spaces.
- `TopologicalSpace.unitIntervalTailPUnit`, `TopologicalSpace.not_nonempty_unitInterval_prod_punit_homeomorph_hilbertCube`, `TopologicalSpace.unitInterval_compact_convex_finiteDimensional_sharpness`, `TopologicalSpace.unitCubeSeq_keller_base_case_witness`: sharpness under standard Lean axioms counterexamples and base-case witness.
- `TopologicalSpace.nonempty_hilbertCube_prod_homeomorph_of_compactSpace`, `TopologicalSpace.nonempty_prod_hilbertCube_homeomorph_of_compactSpace`, `TopologicalSpace.nonempty_prod_homeomorph_hilbertCube_left`, `TopologicalSpace.nonempty_prod_homeomorph_hilbertCube_right`: metric-free compact-AR factor stabilization for $Q$.
- `TopologicalSpace.nonempty_pi_nat_homeomorph_hilbertCube_of_frequently_nontrivial`, `TopologicalSpace.nonempty_pi_nat_homeomorph_hilbertCube`, `TopologicalSpace.nonempty_nat_pow_homeomorph_hilbertCube`, `TopologicalSpace.nonempty_pi_nat_convex_homeomorph_hilbertCube`: countable products of compact absolute retracts and compact convex sets are homeomorphic to $Q$.
- `TopologicalSpace.nonempty_homeomorph_hilbertCube_of_compact_convex`, `TopologicalSpace.nonempty_homeomorph_hilbertCube_of_compact_convex_normedSpace`: the Keller–Klee–Toruńczyk theorem for locally convex real topological vector spaces and normed spaces.

**Sources**: [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Chapman 1976](https://doi.org/10.1090/cbms/028), *Lectures on Hilbert Cube Manifolds*; [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Alfsen 1971](https://doi.org/10.1007/978-3-642-65009-3), *Compact Convex Sets and Boundary Integrals*; [Keller 1931](https://doi.org/10.1007/bf01455844), *Die Homoiomorphie der kompakten konvexen Mengen im Hilbertschen Raum*; [Toruńczyk 1980](https://doi.org/10.4064/fm-106-1-31-40), *On CE-images of the Hilbert cube and characterization of Q-manifolds*


### Model Spaces of Infinite-Dimensional Manifold Topology

`PaperLib.Topology.InfiniteDimensionalManifolds.ModelSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/ModelSpace.lean) · 61 public theorems · 13 definitions · 783 lines

This module develops the topological and linear model spaces and ambient-subspace pair equivalences underlying infinite-dimensional manifold topology:

1. Pair homeomorphisms `TopologicalSpace.IsPairHomeomorphic` ($(X, A) \cong (Y, B)$), their equivalence laws, ambient/subspace projections, complement and product functoriality, ambient homeomorphism transport, dense-closure invariance, and `[Nontrivial]` witnesses;
2. Explicit stability homeomorphisms on `TopologicalSpace.HilbertCube` ($Q \times [0, 1] \simeq_t Q$, $Q \times Q \simeq_t Q$, $Q^{\mathbb{N}} \simeq_t Q$), the pseudo-interior `TopologicalSpace.hilbertCubePseudoInterior` ($s = (0, 1)^{\mathbb{N}}$) and pseudo-boundary `TopologicalSpace.hilbertCubePseudoBoundary` ($B(Q) = Q \setminus s$), an explicit coordinatewise homeomorphism $s \simeq_t \mathbb{R}^{\mathbb{N}}$, Polishness of $s$, density of $s$ and $B(Q)$ in $Q$, $\sigma$-compactness of $B(Q)$, and Baire-category non-$\sigma$-compactness of $s$;
3. The real Hilbert sequence space `TopologicalSpace.ell2Space` ($\ell_2$) and its dense $\sigma$-compact infinite-dimensional subspace `TauCeti.finiteSupportL2` ($\ell_2^f$), building directly on the Layer 2 `TauCeti` foundations (`TauCeti.mem_finiteSupportL2_iff`, `TauCeti.dense_finiteSupportL2`, `lp.separableSpace`, `lp.linearIndependent_single_one`) with threshold-support equivalence, convexity, $\sigma$-compactness, full-closure identity, infinite algebraic dimension of $\ell_2^f$ and its affine vector span, and `[Nontrivial]` witnesses inside and outside $\ell_2^f$.

**Main declarations**

- `TopologicalSpace.IsPairHomeomorphic`, `TopologicalSpace.IsPairHomeomorphic.refl`, `TopologicalSpace.IsPairHomeomorphic.symm`, `TopologicalSpace.IsPairHomeomorphic.trans`, `TopologicalSpace.isPairHomeomorphic_closure_univ_iff`: pair homeomorphisms $(X, A) \cong (Y, B)$.
- `TopologicalSpace.hilbertCubeProdUnitIntervalHomeomorph`, `TopologicalSpace.hilbertCubeProdHomeomorph`, `TopologicalSpace.natPiHilbertCubeHomeomorph`: explicit homeomorphisms $Q \times [0, 1] \simeq_t Q$, $Q \times Q \simeq_t Q$, and $Q^{\mathbb{N}} \simeq_t Q$.
- `TopologicalSpace.hilbertCubePseudoInterior`, `TopologicalSpace.hilbertCubePseudoBoundary`, `TopologicalSpace.unitOpenIntervalHomeomorphReal`, `TopologicalSpace.hilbertCubePseudoInteriorHomeomorphPiNatReal`: the pseudo-interior $s$, pseudo-boundary $B(Q)$, and explicit homeomorphism $s \simeq_t \mathbb{R}^{\mathbb{N}}$.
- `TopologicalSpace.polishSpace_hilbertCubePseudoInterior`, `TopologicalSpace.dense_hilbertCubePseudoInterior`, `TopologicalSpace.dense_hilbertCubePseudoBoundary`, `TopologicalSpace.isSigmaCompact_hilbertCubePseudoBoundary`, `TopologicalSpace.not_isSigmaCompact_hilbertCubePseudoInterior`: Polishness, density, and $\sigma$-compactness dichotomy between $s$ and $B(Q)$.
- `TopologicalSpace.ell2Space`, `TopologicalSpace.mem_finiteSupportL2_iff_exists_forall_ge_eq_zero`, `TopologicalSpace.geometricHalfEll2`, `TopologicalSpace.isSigmaCompact_finiteSupportL2`, `TopologicalSpace.closure_finiteSupportL2`, `TopologicalSpace.instSeparableSpaceEll2Space`, `TopologicalSpace.separableSpace_ell2Space`, `TopologicalSpace.not_finiteDimensional_ell2Space`, `TopologicalSpace.not_module_finite_finiteSupportL2`, `TopologicalSpace.not_module_finite_vectorSpan_finiteSupportL2`: $\ell_2$ and $\ell_2^f$ (`TauCeti.finiteSupportL2 ℝ`).

**Sources**: [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Chapman 1976](https://doi.org/10.1090/cbms/028), *Lectures on Hilbert Cube Manifolds*


### Bounded-Lipschitz Normed Embeddings, Metrizable ANRs, and Hanner's Theorem

`PaperLib.Topology.InfiniteDimensionalManifolds.NeighborhoodRetract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/NeighborhoodRetract.lean) · 77 public theorems · 11 definitions · 1,402 lines

Theory (under standard Lean axioms) of bounded-Lipschitz free normed spaces, closed normed embeddings of metrizable spaces, metrizable absolute neighborhood retracts ($\mathrm{ANR}(\mathfrak{M})$) and extensors ($\mathrm{ANE}(\mathfrak{M})$), Borsuk's closed gluing and finite simplicial realizations, Hanner's local-ANR theorem, covering/pullback/finite-free quotient transfers, and witnesses.

**Main declarations**

- `TopologicalSpace.BoundedLipschitzFree`, `TopologicalSpace.boundedLipschitzEmbedding`, `TopologicalSpace.dist_boundedLipschitzEmbedding`, `TopologicalSpace.isClosedEmbedding_boundedLipschitzEmbedding`, `TopologicalSpace.exists_isClosedEmbedding_normedSpace`
- `TopologicalSpace.IsAbsoluteNeighborhoodExtensorForMetrizable`, `TopologicalSpace.IsAbsoluteNeighborhoodRetractForMetrizable`, `TopologicalSpace.IsAbsoluteNeighborhoodRetractForMetrizable.exists_extension`, `TopologicalSpace.isAbsoluteNeighborhoodRetractForMetrizable_iff_exists_normedSpace_retract`
- `TopologicalSpace.isAbsoluteNeighborhoodRetractForMetrizable_of_isClosed_union`, `AbstractSimplicialComplex.isAbsoluteNeighborhoodRetractForMetrizable_realization`, `AbstractSimplicialComplex.isAbsoluteRetractForMetrizable_realization`
- `TopologicalSpace.isAbsoluteNeighborhoodRetractForMetrizable_iff_forall_exists_isOpen`, `IsCoveringMap.isAbsoluteNeighborhoodRetractForMetrizable_pullback`, `TopologicalSpace.isAbsoluteNeighborhoodRetractForMetrizable_orbitRelQuotient_iff_of_free`, `TopologicalSpace.not_isAbsoluteNeighborhoodRetractForMetrizable_harmonicCompactum`

**Sources**: [Borsuk 1967](https://openalex.org/W615884439), *Theory of Retracts*; [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Hanner 1951](https://doi.org/10.1007/bf02591376), *Some theorems on absolute neighborhood retracts*


### The $\Sigma$-Model Space and Locally Convex Curtis–Dobrowolski–Mogilski Corollaries

`PaperLib.Topology.InfiniteDimensionalManifolds.SigmaCompactConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/InfiniteDimensionalManifolds/SigmaCompactConvex.lean) · 32 public theorems · 6 definitions · 990 lines

Flags: 9 results depend on megatheorems

This module develops the canonical $\Sigma$-model space inside `TopologicalSpace.ell2Space` ($\ell_2$), obstructions and sharpness counterexamples (proved under standard Lean axioms) for the Curtis–Dobrowolski–Mogilski (1984) theorem, and unconditional `@[megatheorem_corollary]` specializations for Banach spaces, closure spaces, complements, rigidity, and the $\Sigma$-space model:

1. **Weighted Hilbert cube and canonical $\Sigma$-model in $\ell_2$ (under standard Lean axioms)**: `TopologicalSpace.weightedHilbertCubeEll2` ($Q_{\ell_2} = \{x \in \ell_2 \mid \forall n,\; |x_n| \le (1/2)^n\}$) with its explicit coordinatewise homeomorphism `TopologicalSpace.weightedHilbertCubeEll2Homeomorph` ($Q_{\ell_2} \simeq_t Q$), convexity, compactness, and infinite-dimensional affine vector span; and the canonical $\Sigma$-space `TopologicalSpace.sigmaSpaceEll2` ($\Sigma = \bigcup_{m \in \mathbb{N}} m \cdot Q_{\ell_2}$) bundled as `TopologicalSpace.sigmaSpaceEll2Submodule`, proving $\ell_2^f \subseteq \Sigma$, convexity, $\sigma$-compactness, density, nontriviality, and properness ($\Sigma \subsetneq \ell_2$).
2. **Baire obstruction on $\ell_2^f$ and convexity sharpness (under standard Lean axioms)**: `TopologicalSpace.not_exists_locallyCompact_infiniteDimensional_convex_subset_finiteSupportL2` shows via the Baire category theorem that $\ell_2^f$ contains no locally compact convex subset with infinite-dimensional affine vector span; and `TopologicalSpace.puncturedEventuallyUnitIntervalSeq_not_convex_sharpness` establishes sharpness of the convexity hypothesis in `TopologicalSpace.curtis_dobrowolski_mogilski` via `TopologicalSpace.puncturedEventuallyUnitIntervalSeq`.
3. **Banach, ambient-closure, complement, rigidity, and $\Sigma$-space corollaries (`@[megatheorem_corollary]`)**: Banach-space specializations, ambient closure $\overline{C} \simeq_t \ell_2$, complement-pair equivalence $(\overline{C}, \overline{C} \setminus C) \cong (\ell_2 \times Q, (\ell_2 \setminus \ell_2^f) \times Q)$, cross-universe mutual pair rigidity, and the signature Curtis–Dobrowolski–Mogilski $\Sigma$-space theorem $(\ell_2, \Sigma) \cong (\ell_2 \times Q, \ell_2^f \times Q)$ and $(\overline{C}, C) \cong (\ell_2, \Sigma)$.

**Main declarations**

- `TopologicalSpace.weightedHilbertCubeEll2`, `TopologicalSpace.weightedHilbertCubeEll2Homeomorph`, `TopologicalSpace.isCompact_weightedHilbertCubeEll2`, `TopologicalSpace.not_module_finite_vectorSpan_weightedHilbertCubeEll2`: the weighted Hilbert cube $Q_{\ell_2} \subseteq \ell_2$ and its explicit homeomorphism $Q_{\ell_2} \simeq_t Q$.
- `TopologicalSpace.sigmaSpaceEll2`, `TopologicalSpace.sigmaSpaceEll2Submodule`, `TopologicalSpace.weightedHilbertCubeEll2_subset_sigmaSpaceEll2`, `TopologicalSpace.finiteSupportL2_subset_sigmaSpaceEll2`, `TopologicalSpace.isSigmaCompact_sigmaSpaceEll2`, `TopologicalSpace.dense_sigmaSpaceEll2`, `TopologicalSpace.nontrivial_sigmaSpaceEll2`, `TopologicalSpace.exists_notMem_sigmaSpaceEll2`: the canonical $\Sigma$-model subspace of $\ell_2$.
- `TopologicalSpace.not_exists_locallyCompact_infiniteDimensional_convex_subset_finiteSupportL2`: proved under standard Lean axioms, Baire obstruction showing $\ell_2^f$ contains no infinite-dimensional locally compact convex subset.
- `TopologicalSpace.puncturedEventuallyUnitIntervalSeq`, `TopologicalSpace.puncturedEventuallyUnitIntervalSeq_not_convex_sharpness`: proved under standard Lean axioms, convexity sharpness counterexample for `TopologicalSpace.curtis_dobrowolski_mogilski`.
- `TopologicalSpace.isPairHomeomorphic_closure_of_banachSpace`, `TopologicalSpace.isPairHomeomorphic_of_dense_banachSpace`: Banach-space specializations of the Fréchet-space Curtis–Dobrowolski–Mogilski corollaries.
- `TopologicalSpace.nonempty_closure_homeomorph_ell2Space_of_isSigmaCompact_convex`, `TopologicalSpace.isPairHomeomorphic_closure_compl_of_isSigmaCompact_convex`, `TopologicalSpace.isPairHomeomorphic_closure_of_isSigmaCompact_convex_eq`: ambient closure $\overline{C} \simeq_t \ell_2$, complement-pair transfer, and cross-universe mutual pair rigidity.
- `TopologicalSpace.isPairHomeomorphic_ell2Space_sigmaSpaceEll2`, `TopologicalSpace.nonempty_sigmaSpaceEll2_homeomorph`, `TopologicalSpace.isPairHomeomorphic_closure_sigmaSpaceEll2`, `TopologicalSpace.nonempty_subspace_homeomorph_sigmaSpaceEll2`: the Curtis–Dobrowolski–Mogilski $\Sigma$-space theorem.

**Sources**: [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Curtis, Dobrowolski & Mogilski 1984](https://doi.org/10.1090/s0002-9947-1984-0743748-7), *Some applications of the topological characterizations of the sigma-compact spaces l_2^f and Σ*; [Bestvina & Mogilski 1986](https://doi.org/10.1307/mmj/1029003410), *Characterizing certain incomplete infinite-dimensional absolute retracts*


