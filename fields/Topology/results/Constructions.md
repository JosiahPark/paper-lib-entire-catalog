# Constructions

Area `PaperLib.Topology.Constructions` of DeepMind's PaperLib: 22 modules, 1,187 public theorems, 155 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdjunctionSpace` | 103 | Binary Topological Adjunction Spaces |
| `DoubleAlong` | 39 | Functoriality, Separation Hierarchy, and Connectedness of Topological Doubles |
| `FiberProduct` | 75 | Topological Fiber Products and Separation-Free Base Change |
| `PermutationDescent` | 23 | Coordinate-Permutation Setoids and Universal Descent on Symmetric Powers |
| `Quotient/GeometricQuotient` | 87 | Invariant Subsets, Set-Theoretic Categorical Quotients, and Geometric Quotients |
| `Quotient/GoodQuotient` | 54 | Good Quotients, Universal Continuous Descent, and Euclidean Reflection Quotients |
| `Quotient/OrbitSeparation` | 51 | Closed-Orbit Upgrade, Orbit-Closure Separation, and Target Restriction of Good Quotients |
| `Quotient/Saturated` | 37 | Saturated Subsets and Topological Quotient Maps |
| `Quotient/SaturatedSeparation` | 29 | Topological Quotient Descent and Separation in Saturated Quotients |
| `Quotient/Saturation` | 41 | Saturated Subsets of Equivalence Relations and Map Kernels |
| `Quotient/ScalingQuotient` | 41 | First-Coordinate Scaling Good Quotient Separating Good and Geometric Quotients |
| `SubspaceCollapse` | 78 | Properness of Finite-Set Gluings and Unpointed Subspace Collapses |
| `Sym/Basic` | 55 | Fibres, Properness, Diagonal Embeddings, Functoriality, and Homeomorphisms of Symmetric Powers |
| `Sym/Configuration` | 48 | Collision Strata, Distinct-Point Count, and Configuration Space Coverings |
| `Sym/EffectiveCycle` | 97 | Effective Zero-Cycles, Counting Measures, and Local Stability on Symmetric Powers |
| `Sym/Incidence` | 43 | Incidence Loci, Hit Multiplicity, and Subspace Products on Symmetric Powers |
| `Sym/Invariants` | 31 | Separation, Compactness, Countability, Connectedness, and Metrizability of Symmetric Powers |
| `Sym/Sym2` | 63 | Topology of the Symmetric Square and Its Bridge Homeomorphism |
| `SymmetricQuotient` | 70 | Borsuk–Ulam Coordinate-Set Quotients, Factorization Thresholds, and Properness |
| `TruncatedSym/Basic` | 83 | Mod-2 Truncated Symmetric Powers (`PaperLib.Topology.Constructions.TruncatedSym.Basic`) |
| `TruncatedSym/Circle` | 17 | Mostovoy's Circle Theorem and Projective Wedge Cohomology Vanishing |
| `TruncatedSym/MomentMap` | 22 | Signed-Step Polynomial Moment Map (`PaperLib.Topology.Constructions.TruncatedSym.MomentMap`) |

### Binary Topological Adjunction Spaces

`PaperLib.Topology.Constructions.AdjunctionSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/AdjunctionSpace.lean) · 103 public theorems · 12 definitions · 1,310 lines

This module develops the general-topological theory of binary adjunction spaces `PaperLib.TopologicalSpace.AdjunctionSpace A f` ($X \cup_f Y$), obtained by gluing a space $X$ to a space $Y$ along an arbitrary subset $A \subseteq X$ and an attaching function $f \colon A \to Y$ without requiring $A$ to be closed or imposing separation axioms on $X$ or $Y$:

1. **Set-theoretic adjunction setoid, fibers, saturation, and injectivity**: we define the generating step relation `PaperLib.TopologicalSpace.AdjunctionStep A f` on `X ⊕ Y`, its equivalence closure `PaperLib.TopologicalSpace.Setoid.adjunction A f`, the quotient carrier `PaperLib.TopologicalSpace.AdjunctionSpace A f`, and the canonical maps `PaperLib.TopologicalSpace.AdjunctionSpace.mk`, `PaperLib.TopologicalSpace.AdjunctionSpace.inl`, and `PaperLib.TopologicalSpace.AdjunctionSpace.inr`, together with explicit equivalence characterizations, the four point-fiber formulas, cross-preimage saturation identities, unconditional injectivity of `inr`, and the sharp injectivity equivalence `PaperLib.TopologicalSpace.AdjunctionSpace.injective_inl_iff` (`Injective (inl A f) ↔ Injective f`).
2. **Adjunction topology, universal pushout descent, and structural homeomorphisms**: we equip `PaperLib.TopologicalSpace.AdjunctionSpace A f` with the quotient topology of `X ⊕ Y`, establish the open-set and closed-set preimage criteria (`PaperLib.TopologicalSpace.AdjunctionSpace.isOpen_iff`, `PaperLib.TopologicalSpace.AdjunctionSpace.isClosed_iff`), prove universal pushout descent (`PaperLib.TopologicalSpace.AdjunctionSpace.desc`, `PaperLib.TopologicalSpace.AdjunctionSpace.descContinuousMap`, `PaperLib.TopologicalSpace.AdjunctionSpace.existsUnique_continuousMap`, `PaperLib.TopologicalSpace.AdjunctionSpace.existsUnique_continuous`), and construct canonical homeomorphisms `AdjunctionSpace (∅ : Set X) f ≃ₜ X ⊕ Y` (`PaperLib.TopologicalSpace.AdjunctionSpace.emptyHomeomorph`, `PaperLib.TopologicalSpace.AdjunctionSpace.emptyHomeomorphOfEqEmpty`) and `AdjunctionSpace A Subtype.val ≃ₜ TauCeti.DoubleAlong A` (`PaperLib.TopologicalSpace.AdjunctionSpace.doubleAlongHomeomorph`).
3. **Openness and topological embedding theorems for canonical maps**: we prove openness of `inr` when `f` is continuous and `A` is open (`PaperLib.TopologicalSpace.AdjunctionSpace.isOpenMap_inr`), openness of `inl` both under `Continuous f`, `IsOpen A`, `IsOpenMap f` (`PaperLib.TopologicalSpace.AdjunctionSpace.isOpenMap_inl_of_isOpen`) and unconditionally on `A` under `Injective f` and `IsOpenMap f` (`PaperLib.TopologicalSpace.AdjunctionSpace.isOpenMap_inl`), unconditional topological embedding of `inr` whenever `f` is continuous (`PaperLib.TopologicalSpace.AdjunctionSpace.isEmbedding_inr`) with sharp open/closed upgrades (`PaperLib.TopologicalSpace.AdjunctionSpace.isOpenEmbedding_inr`, `PaperLib.TopologicalSpace.AdjunctionSpace.isClosedEmbedding_inr`), open-complement embedding of `inl` for closed `A` (`PaperLib.TopologicalSpace.AdjunctionSpace.isOpenEmbedding_domRestrict_inl_compl`), and open/topological embedding of `inl` under `Injective f` and `IsOpenMap f` (`PaperLib.TopologicalSpace.AdjunctionSpace.isOpenEmbedding_inl`, `PaperLib.TopologicalSpace.AdjunctionSpace.isEmbedding_inl`, `PaperLib.TopologicalSpace.AdjunctionSpace.isOpenEmbedding_inl_and_inr`).
4. **Preservation of bases, connectedness, compactness, `T₁` separation, and real-line witnesses**: we prove union-of-images basis preservation under open canonical maps (`PaperLib.TopologicalSpace.AdjunctionSpace.isTopologicalBasis_union_image`) and second-countability transfer (`PaperLib.TopologicalSpace.AdjunctionSpace.secondCountableTopology`), sharp connectedness and path-connectedness preservation (`PaperLib.TopologicalSpace.AdjunctionSpace.connectedSpace`, `PaperLib.TopologicalSpace.AdjunctionSpace.pathConnectedSpace`, `PaperLib.TopologicalSpace.AdjunctionSpace.connectedSpace_iff`, `PaperLib.TopologicalSpace.AdjunctionSpace.pathConnectedSpace_iff`), compactness inheritance (`PaperLib.TopologicalSpace.AdjunctionSpace.instCompactSpace`, `PaperLib.TopologicalSpace.AdjunctionSpace.compactSpace`), `T₁` preservation for finite-fiber and injective attaching maps (`PaperLib.TopologicalSpace.AdjunctionSpace.t1Space_of_injective`), and concrete nontrivial witnesses on `ℝ` (the line with two origins glued along `Set.Iio (0 : ℝ)` and non-injectivity of `inl` when collapsing `Set.Ioo (0 : ℝ) 1` to `0`).

**Main declarations**

- `PaperLib.TopologicalSpace.AdjunctionStep`, `PaperLib.TopologicalSpace.Setoid.adjunction`, `PaperLib.TopologicalSpace.Setoid.adjunction_r_iff`, `PaperLib.TopologicalSpace.AdjunctionSpace`, `PaperLib.TopologicalSpace.AdjunctionSpace.mk`, `PaperLib.TopologicalSpace.AdjunctionSpace.inl`, `PaperLib.TopologicalSpace.AdjunctionSpace.inr`: set-theoretic adjunction relation, setoid, quotient carrier, and canonical maps.
- `PaperLib.TopologicalSpace.AdjunctionSpace.inl_eq_inl_iff`, `PaperLib.TopologicalSpace.AdjunctionSpace.inl_eq_inr_iff`, `PaperLib.TopologicalSpace.AdjunctionSpace.inr_eq_inl_iff`, `PaperLib.TopologicalSpace.AdjunctionSpace.inr_eq_inr_iff`, `PaperLib.TopologicalSpace.AdjunctionSpace.inl_coe_eq_inr`, `PaperLib.TopologicalSpace.AdjunctionSpace.preimage_mk_inl_of_notMem`, `PaperLib.TopologicalSpace.AdjunctionSpace.preimage_mk_inr_of_notMem_range`, `PaperLib.TopologicalSpace.AdjunctionSpace.preimage_mk_inl_of_mem`, `PaperLib.TopologicalSpace.AdjunctionSpace.preimage_mk_inr_of_mem_range`, `PaperLib.TopologicalSpace.AdjunctionSpace.preimage_inl_image_inr`, `PaperLib.TopologicalSpace.AdjunctionSpace.preimage_inr_image_inl`, `PaperLib.TopologicalSpace.AdjunctionSpace.preimage_inl_image_inl`, `PaperLib.TopologicalSpace.AdjunctionSpace.preimage_inr_image_inr`, `PaperLib.TopologicalSpace.AdjunctionSpace.injective_inr`, `PaperLib.TopologicalSpace.AdjunctionSpace.injective_inl_iff`: equivalence classes, fibers, saturation, and injectivity.
- `PaperLib.TopologicalSpace.AdjunctionSpace.instTopologicalSpace`, `PaperLib.TopologicalSpace.AdjunctionSpace.isQuotientMap_mk`, `PaperLib.TopologicalSpace.AdjunctionSpace.isOpen_iff`, `PaperLib.TopologicalSpace.AdjunctionSpace.isClosed_iff`, `PaperLib.TopologicalSpace.AdjunctionSpace.desc`, `PaperLib.TopologicalSpace.AdjunctionSpace.descContinuousMap`, `PaperLib.TopologicalSpace.AdjunctionSpace.hom_ext`, `PaperLib.TopologicalSpace.AdjunctionSpace.existsUnique_continuousMap`, `PaperLib.TopologicalSpace.AdjunctionSpace.existsUnique_continuous`, `PaperLib.TopologicalSpace.AdjunctionSpace.emptyHomeomorph`, `PaperLib.TopologicalSpace.AdjunctionSpace.emptyHomeomorphOfEqEmpty`, `PaperLib.TopologicalSpace.AdjunctionSpace.doubleAlongHomeomorph`: quotient topology, universal pushout property, and empty-locus / topological-double homeomorphisms.
- `PaperLib.TopologicalSpace.AdjunctionSpace.isOpenMap_inr`, `PaperLib.TopologicalSpace.AdjunctionSpace.isOpenMap_inl_of_isOpen`, `PaperLib.TopologicalSpace.AdjunctionSpace.isOpenMap_inl`, `PaperLib.TopologicalSpace.AdjunctionSpace.isEmbedding_inr`, `PaperLib.TopologicalSpace.AdjunctionSpace.isOpenEmbedding_inr`, `PaperLib.TopologicalSpace.AdjunctionSpace.isClosedEmbedding_inr`, `PaperLib.TopologicalSpace.AdjunctionSpace.isOpenEmbedding_domRestrict_inl_compl`, `PaperLib.TopologicalSpace.AdjunctionSpace.isOpenEmbedding_inl`, `PaperLib.TopologicalSpace.AdjunctionSpace.isEmbedding_inl`, `PaperLib.TopologicalSpace.AdjunctionSpace.isOpenEmbedding_inl_and_inr`: openness and topological embeddings of the canonical maps.
- `PaperLib.TopologicalSpace.AdjunctionSpace.isTopologicalBasis_union_image`, `PaperLib.TopologicalSpace.AdjunctionSpace.secondCountableTopology`, `PaperLib.TopologicalSpace.AdjunctionSpace.connectedSpace`, `PaperLib.TopologicalSpace.AdjunctionSpace.connectedSpace_iff`, `PaperLib.TopologicalSpace.AdjunctionSpace.pathConnectedSpace`, `PaperLib.TopologicalSpace.AdjunctionSpace.pathConnectedSpace_iff`, `PaperLib.TopologicalSpace.AdjunctionSpace.instCompactSpace`, `PaperLib.TopologicalSpace.AdjunctionSpace.compactSpace`, `PaperLib.TopologicalSpace.AdjunctionSpace.t1Space_of_finite_fibers`, `PaperLib.TopologicalSpace.AdjunctionSpace.t1Space_of_injective`: preservation of topological bases, second countability, connectedness, path-connectedness, compactness, and `T₁` separation.
- `PaperLib.TopologicalSpace.AdjunctionSpace.not_t2Space_Iio_zero`, `PaperLib.TopologicalSpace.AdjunctionSpace.not_injective_inl_const_Ioo_zero_one`: domain-authentic nontrivial witnesses over `ℝ`.

**Sources**: Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Whitehead 1949](https://doi.org/10.1090/s0002-9904-1949-09175-9), *Combinatorial homotopy. I*


### Functoriality, Separation Hierarchy, and Connectedness of Topological Doubles

`PaperLib.Topology.Constructions.DoubleAlong` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/DoubleAlong.lean) · 39 public theorems · 3 definitions · 620 lines

This module extends `TauCeti.Topology.Constructions.DoubleAlong.*` with pair functoriality, gluing-locus coarsening quotients, sharp separation and connectedness equivalences, local compactness and metrizability inheritance, and a cofinite-topology separation witness on `TauCeti.DoubleAlong A`:

1. **Pair functoriality and coarsening**: continuous pair pushforwards `PaperLib.DoubleAlong.map` satisfying identity, composition, `fold`, and `swap` intertwining laws, pair homeomorphisms `PaperLib.DoubleAlong.mapHomeomorph`, and nested gluing-locus coarsening maps `PaperLib.DoubleAlong.coarsen` (surjective quotient maps with finite fibers, upgrading to closed proper maps when the coarser locus is closed).
2. **Separation, local compactness, and metrizability hierarchy**: unconditional `T₁` equivalence (`PaperLib.DoubleAlong.t1Space_iff`), sharp closed-locus `T₃` and `T₄` equivalences (`PaperLib.DoubleAlong.t3Space_iff`, `PaperLib.DoubleAlong.t4Space_iff`), and inheritance of `NormalSpace`, `WeaklyLocallyCompactSpace`, `LocallyCompactSpace`, and `MetrizableSpace` along closed gluing loci.
3. **Connectedness and path-connectedness equivalences**: without any closedness assumption on `A`, `TauCeti.DoubleAlong A` over a connected (respectively, path-connected) space `X` is connected (respectively, path-connected) if and only if `A.Nonempty`.
4. **Strictness between `T₁` and `T₂`**: on `WithTopology ℕ .cofinite` along the non-closed subset `{n | Even (WithTopology.ofTopology n)}`, `TauCeti.DoubleAlong A` is both `T₁` and connected, yet not Hausdorff.

**Main declarations**

- `PaperLib.DoubleAlong.map`, `PaperLib.DoubleAlong.map_def`, `PaperLib.DoubleAlong.map_inl`, `PaperLib.DoubleAlong.map_inr`, `PaperLib.DoubleAlong.map_unique`, `PaperLib.DoubleAlong.map_id`, `PaperLib.DoubleAlong.map_comp`, `PaperLib.DoubleAlong.fold_map`, `PaperLib.DoubleAlong.swap_map`: pair functoriality and equivariance of topological doubles.
- `PaperLib.DoubleAlong.mapHomeomorph`, `PaperLib.DoubleAlong.mapHomeomorph_def`, `PaperLib.DoubleAlong.mapHomeomorph_apply`, `PaperLib.DoubleAlong.mapHomeomorph_inl`, `PaperLib.DoubleAlong.mapHomeomorph_inr`, `PaperLib.DoubleAlong.mapHomeomorph_symm`, `PaperLib.DoubleAlong.swap_mapHomeomorph`, `PaperLib.DoubleAlong.fold_mapHomeomorph`: pair homeomorphisms on topological doubles.
- `PaperLib.DoubleAlong.coarsen`, `PaperLib.DoubleAlong.coarsen_def`, `PaperLib.DoubleAlong.coarsen_inl`, `PaperLib.DoubleAlong.coarsen_inr`, `PaperLib.DoubleAlong.coarsen_comp_quotientMap`, `PaperLib.DoubleAlong.surjective_coarsen`, `PaperLib.DoubleAlong.isQuotientMap_coarsen`, `PaperLib.DoubleAlong.finite_fiber_coarsen`, `PaperLib.DoubleAlong.isClosedMap_coarsen`, `PaperLib.DoubleAlong.isProperMap_coarsen`, `PaperLib.DoubleAlong.isClosedQuotientMap_coarsen`: gluing-locus coarsening quotients and properness.
- `PaperLib.DoubleAlong.t1Space`, `PaperLib.DoubleAlong.t1Space_iff`, `PaperLib.DoubleAlong.normalSpace`, `PaperLib.DoubleAlong.t3Space`, `PaperLib.DoubleAlong.t3Space_iff`, `PaperLib.DoubleAlong.t4Space`, `PaperLib.DoubleAlong.t4Space_iff`, `PaperLib.DoubleAlong.weaklyLocallyCompactSpace`, `PaperLib.DoubleAlong.locallyCompactSpace`, `PaperLib.DoubleAlong.metrizableSpace`, `PaperLib.DoubleAlong.metrizableSpace_of_separableSpace`: separation, local compactness, and metrizability hierarchy.
- `PaperLib.DoubleAlong.connectedSpace_iff`, `PaperLib.DoubleAlong.pathConnectedSpace_iff`: sharp connectedness and path-connectedness characterizations.
- `PaperLib.DoubleAlong.t1Space_connectedSpace_not_t2Space_cofinite_even`, `PaperLib.DoubleAlong.exists_t1Space_connectedSpace_not_t2Space_nontrivial`: cofinite-topology `ℕ` witness separating `T₁` and connectedness from Hausdorffness.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Topological Fiber Products and Separation-Free Base Change

`PaperLib.Topology.Constructions.FiberProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/FiberProduct.lean) · 75 public theorems · 7 definitions · 1,099 lines

This module develops the general-topological theory of set-theoretic and topological fiber products (`Function.Pullback f g = {p : X × Z // f p.1 = g p.2}`), building on `TauCeti.Topology.Constructions.Basic` and `TauCeti.Data.Set.Prod`:

1. **Subspace universal property**: inducing and embedding properties of the canonical inclusion into `X × Z`, the coordinatewise continuity characterization without any topology on the target set `Y`, and the bundled universal continuous lift `PaperLib.ContinuousMap.pullbackLift`.
2. **Diagonal closedness and compactness**: closedness of `{p : X × Z | f p.1 = g p.2}`, closed subspace embedding, and compactness of `f.Pullback g` for continuous maps into a Hausdorff space `Y`.
3. **Structural homeomorphisms**: coordinate swap (`PaperLib.Function.Pullback.swapHomeomorph`), cospan congruence across factor homeomorphisms and an injective target map (`PaperLib.Function.Pullback.congrHomeomorph`), unconditional point-fiber homeomorphisms (`PaperLib.Function.Pullback.fiberHomeomorph` upgrading `Function.Pullback.fstPreimageEquiv`), and projection homeomorphisms along `IsHomeomorph` legs (`PaperLib.Function.Pullback.fstHomeomorphOfIsHomeomorph`, `PaperLib.Function.Pullback.sndHomeomorphOfIsHomeomorph`).
4. **Separation-free base change**: preservation of range preimages, surjectivity, injectivity, `IsInducing`, `IsEmbedding`, `IsOpenEmbedding`, `IsClosedEmbedding`, `IsOpenMap`, and `IsOpenQuotientMap` along `Pullback.fst` and `Pullback.snd` with zero separation assumptions.
5. **Functoriality for cospan morphisms (`Function.mapPullback`)**: preservation of injectivity, continuity, `IsInducing`, `IsEmbedding`, `IsClosedEmbedding`, and `IsOpenEmbedding` under a commutative morphism `(mapX, mapY, mapZ)` of cospans, with `Injective mapY` for closed/open embeddings.
6. **Domain-authentic nontrivial witnesses**: positive Hausdorff closedness for `x ↦ x ^ 2` on `ℝ` contrasted with non-closedness of the fiber product over indiscrete `WithTopology Bool ⊤`, plus positive and sharpness witnesses for `Function.Pullback.isClosedEmbedding_mapPullback`.

**Main declarations**

- `PaperLib.Function.Pullback.isInducing_subtypeVal`, `PaperLib.Function.Pullback.isEmbedding_subtypeVal`, `PaperLib.Function.Pullback.continuous_iff`: subspace embedding and universal continuity criterion.
- `PaperLib.ContinuousMap.pullbackLift`, `PaperLib.ContinuousMap.pullbackLift_def`, `PaperLib.ContinuousMap.fst_pullbackLift_apply`, `PaperLib.ContinuousMap.snd_pullbackLift_apply`, `PaperLib.ContinuousMap.pullbackFst_comp_pullbackLift`, `PaperLib.ContinuousMap.pullbackSnd_comp_pullbackLift`, `PaperLib.ContinuousMap.pullbackLift_unique`: universal continuous lift into `f.Pullback g`.
- `PaperLib.Function.Pullback.isClosed_setOf_eq`, `PaperLib.Function.Pullback.isClosedEmbedding_subtypeVal`, `PaperLib.Function.Pullback.compactSpace`: Hausdorff diagonal closedness and compactness.
- `PaperLib.Function.Pullback.swapHomeomorph`, `PaperLib.Function.Pullback.congrHomeomorph`, `PaperLib.Function.Pullback.fiberHomeomorph`, `PaperLib.Function.Pullback.fstHomeomorphOfIsHomeomorph`, `PaperLib.Function.Pullback.sndHomeomorphOfIsHomeomorph`: structural and fiber homeomorphisms.
- `PaperLib.Function.Pullback.range_fst`, `PaperLib.Function.Pullback.range_snd`, `PaperLib.Function.Pullback.surjective_fst`, `PaperLib.Function.Pullback.surjective_snd`, `PaperLib.Function.Pullback.injective_fst`, `PaperLib.Function.Pullback.injective_snd`, `PaperLib.Function.Pullback.isInducing_fst`, `PaperLib.Function.Pullback.isInducing_snd`, `PaperLib.Function.Pullback.isEmbedding_fst`, `PaperLib.Function.Pullback.isEmbedding_snd`, `PaperLib.Function.Pullback.isOpenEmbedding_fst`, `PaperLib.Function.Pullback.isOpenEmbedding_snd`, `PaperLib.Function.Pullback.isClosedEmbedding_fst`, `PaperLib.Function.Pullback.isClosedEmbedding_snd`, `PaperLib.Function.Pullback.isOpenMap_fst`, `PaperLib.Function.Pullback.isOpenMap_snd`, `PaperLib.Function.Pullback.isOpenQuotientMap_fst`, `PaperLib.Function.Pullback.isOpenQuotientMap_snd`: separation-free base change along `Pullback.fst` and `Pullback.snd`.
- `PaperLib.Function.Pullback.fst_mapPullback`, `PaperLib.Function.Pullback.snd_mapPullback`, `PaperLib.Function.Pullback.coe_mapPullback`, `PaperLib.Function.Pullback.injective_mapPullback`, `PaperLib.Function.Pullback.range_mapPullback_of_injective`, `PaperLib.Function.Pullback.continuous_mapPullback`, `PaperLib.Function.Pullback.isInducing_mapPullback`, `PaperLib.Function.Pullback.isEmbedding_mapPullback`, `PaperLib.Function.Pullback.isClosedEmbedding_mapPullback`, `PaperLib.Function.Pullback.isOpenEmbedding_mapPullback`: cospan-morphism functoriality and three-corner closed/open embedding theorems for `_root_.Function.mapPullback`.
- `PaperLib.Function.Pullback.isClosed_setOf_sq_eq_sq_real`, `PaperLib.Function.Pullback.isClosedEmbedding_subtypeVal_sq_real`, `PaperLib.Function.Pullback.indiscretePosIndicator`, `PaperLib.Function.Pullback.continuous_indiscretePosIndicator`, `PaperLib.Function.Pullback.not_isClosed_setOf_indiscretePosIndicator_eq_true`, `PaperLib.Function.Pullback.exists_isClosedEmbedding_subtypeVal_nontrivial`, `PaperLib.Function.Pullback.exists_continuous_not_isClosed_setOf_eq_nontrivial`, `PaperLib.Function.Pullback.exists_isClosedEmbedding_mapPullback_nontrivial`, `PaperLib.Function.Pullback.exists_not_isClosedEmbedding_mapPullback_of_not_injective`: concrete and existential nontrivial witnesses.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*


### Coordinate-Permutation Setoids and Universal Descent on Symmetric Powers

`PaperLib.Topology.Constructions.PermutationDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/PermutationDescent.lean) · 23 public theorems · 6 definitions · 430 lines

This module develops universal permutation descent on the canonical `n`-th symmetric power `Sym X n` (equipped with the quotient topology coinduced along `Sym.ofFn : (Fin n → X) → Sym X n` from `TauCeti.Topology.Sym.Basic` and `PaperLib.Topology.Constructions.Sym.Basic`).

**Main definitions**

- `PaperLib.Sym.permSetoid`: coordinate-permutation setoid on `Fin n → X`.
- `PaperLib.Sym.liftOfFn`, `PaperLib.Sym.liftOfFn₂`: computable unary and binary universal descent across `Sym.ofFn`.
- `PaperLib.Sym.quotientPermEquiv`, `PaperLib.Sym.quotientPermHomeomorph`, `PaperLib.Sym.compPermHomeomorph`: set-theoretic and topological identifications `Quotient (PaperLib.Sym.permSetoid n X) ≃ₜ Sym X n` and coordinate precomposition homeomorphisms.

**Main results**

- `PaperLib.Sym.permSetoid_r_iff`, `PaperLib.Sym.permSetoid_eq_orbitRel`: characterization of the coordinate-permutation setoid and identification with the `(Equiv.Perm (Fin n))ᵈᵐᵃ` orbit relation.
- `PaperLib.Sym.liftOfFn_def`, `PaperLib.Sym.liftOfFn_ofFn`, `PaperLib.Sym.liftOfFn_unique`, `PaperLib.Sym.liftOfFn₂_def`, `PaperLib.Sym.liftOfFn₂_ofFn`, `PaperLib.Sym.liftOfFn₂_unique`: evaluation and uniqueness laws for unary and binary universal descent.
- `PaperLib.Sym.continuous_liftOfFn`, `PaperLib.Sym.continuous_liftOfFn₂`, `PaperLib.Sym.isCompact_iff_isCompact_preimage_ofFn`, `PaperLib.Sym.continuous_liftOfFn_rat_sum_two`, `PaperLib.Sym.not_exists_descent_fst_rat_two`: continuous permutation descent, compact-preimage criterion, and positive/negative nontrivial rational witnesses.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Invariant Subsets, Set-Theoretic Categorical Quotients, and Geometric Quotients

`PaperLib.Topology.Constructions.Quotient.GeometricQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Quotient/GeometricQuotient.lean) · 87 public theorems · 10 definitions · 906 lines

This module develops $G$-invariant maps (`PaperLib.MulAction.IsInvariantMap`), $G$-invariant subsets (`PaperLib.MulAction.IsInvariantSet`) and their lattice, set-theoretic, and topological closure laws, set-theoretic categorical quotients (`PaperLib.MulAction.IsSetCategoricalQuotient`), and geometric quotients (`PaperLib.MulAction.IsGeometricQuotient`) for group actions. We prove canonical uniqueness of set-theoretic categorical quotients up to unique compatible bijection, the two-way equivalence between set-theoretic categorical quotients and geometric quotients, the orbit-space bijection $X/G \simeq Y$ (`PaperLib.MulAction.IsGeometricQuotient.orbitEquiv`) and homeomorphism $X/G \simeq_t Y$ when $\pi$ is a topological quotient map (`PaperLib.MulAction.IsGeometricQuotient.orbitHomeomorph`), and concrete positive and negative sign-action witnesses on $\mathbb{Z}$ under $\mathbb{Z}^\times = \{\pm 1\}$.

**Main declarations**

- `PaperLib.MulAction.IsInvariantMap`, `PaperLib.MulAction.IsInvariantMap.orbitRelQuotientLift`: $G$-invariant maps and their descent to `MulAction.orbitRel.Quotient` via `TauCeti.MulAction.orbitRelQuotientLift`.
- `PaperLib.MulAction.IsInvariantSet`, `PaperLib.MulAction.IsInvariantSet.toSubMulAction`: $G$-invariant subsets, their bridge to `SubMulAction`, and closure under set-theoretic and topological operations (`closure`, `interior`, `frontier`).
- `PaperLib.MulAction.IsSetCategoricalQuotient`, `PaperLib.MulAction.IsGeometricQuotient`, `PaperLib.MulAction.setCategoricalQuotientEquiv`, `PaperLib.MulAction.existsUnique_setCategoricalQuotientEquiv`, `PaperLib.MulAction.isSetCategoricalQuotient_iff_isGeometricQuotient`: set-theoretic categorical and geometric quotients, canonical uniqueness, and their exact two-way equivalence.
- `PaperLib.MulAction.IsGeometricQuotient.orbitEquiv`, `PaperLib.MulAction.IsGeometricQuotient.orbitHomeomorph`: canonical bijection $X/G \simeq Y$ and homeomorphism $X/G \simeq_t Y$ for a quotient-map geometric quotient.
- `PaperLib.MulAction.isGeometricQuotient_int_natAbs`, `PaperLib.MulAction.clampedIntNatAbs`, `PaperLib.MulAction.not_isGeometricQuotient_clampedIntNatAbs`: integer sign-action positive and negative quotient witnesses on $\mathbb{Z} \to \mathbb{N}$.

**Literature-linked results**

- *theorem, exact match* — Set-theoretic categorical quotients, geometric quotients, canonical uniqueness, two-way equivalence, orbit-space homeomorphism X/G ≃ₜ Y, and integer sign-action witnesses. (6 declarations; Mumford, Fogarty & Kirwan 1994; Białynicki-Birula 2002)
- *theorem, exact match* — Set-theoretic categorical quotients, geometric quotients, canonical uniqueness, two-way equivalence, orbit-space homeomorphism X/G ≃ₜ Y, and integer sign-action witnesses. (45 declarations; Mumford, Fogarty & Kirwan 1994; Białynicki-Birula 2002)
- *theorem, exact match* — G-invariant maps descending to X/G and Boolean/topological closure laws (closure, interior, frontier) for G-invariant subsets. (4 declarations; Bredon 1972; Bourbaki 1966; Mumford, Fogarty & Kirwan 1994)
- *theorem, exact match* — G-invariant maps descending to X/G and Boolean/topological closure laws (closure, interior, frontier) for G-invariant subsets. (42 declarations; Bredon 1972; Bourbaki 1966; Mumford, Fogarty & Kirwan 1994)

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Białynicki-Birula 2002](https://doi.org/10.1007/978-3-662-05071-2_1), *Quotients by Actions of Groups*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Good Quotients, Universal Continuous Descent, and Euclidean Reflection Quotients

`PaperLib.Topology.Constructions.Quotient.GoodQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Quotient/GoodQuotient.lean) · 54 public theorems · 6 definitions · 696 lines

This module defines *good quotients* (`PaperLib.MulAction.IsGoodQuotient`) for group actions on topological spaces: continuous, $G$-invariant, surjective maps $\pi : X \to Y$ that send $G$-invariant closed subsets to closed subsets and preserve disjointness of $G$-invariant closed subsets. We establish that every good quotient is a topological quotient map, that the canonical orbit projection `Quotient.mk (MulAction.orbitRel G X)` is unconditionally a good quotient, and we construct the Euclidean sign-reflection positive and negative witnesses on $\mathbb{R} \to \{y : \mathbb{R} // 0 \le y\}$ under $\mathbb{Z}^\times = \{\pm 1\}$.

**Main declarations**

- `PaperLib.MulAction.IsGoodQuotient`: good quotient predicate for a group action on a topological space, with `PaperLib.MulAction.isGoodQuotient_def`, `PaperLib.MulAction.isGoodQuotient_iff`, projections, and `PaperLib.MulAction.IsGoodQuotient.isInvariantSet_of_isSaturated`.
- `PaperLib.MulAction.IsGoodQuotient.isQuotientMap`, `PaperLib.MulAction.isGoodQuotient_quotientMk`: quotient-map property of good quotients and unconditional good-quotient property of the orbit projection (for closedness under compact continuous actions, see `PaperLib.Topology.Algebra.OrbitSpaceCompact.ProperProjection`).
- `PaperLib.MulAction.realAbsQuotientMap`, `PaperLib.MulAction.realAbsOrbitHomeomorph`, `PaperLib.MulAction.clampedAbsQuotientMap`, `PaperLib.MulAction.exists_nontrivial_isGoodQuotient`, `PaperLib.MulAction.exists_nontrivial_not_isGoodQuotient`: Euclidean $\mathbb{Z}^\times$-reflection quotients vs. orbit-collapsing projections on $\mathbb{R}$.
- `PaperLib.MulAction.IsGoodQuotient.factorsThrough_of_t1Space`, `PaperLib.MulAction.IsGoodQuotient.descend`, `PaperLib.MulAction.IsGoodQuotient.existsUnique_continuous_factor`, `PaperLib.MulAction.IsGoodQuotient.existsUnique_factor_of_t1Space`, `PaperLib.MulAction.IsGoodQuotient.existsUnique_map_factor_of_t1Space`: universal continuous factorization into $T_1$ target spaces (unique even among all maps $Y \to Z$).
- `PaperLib.MulAction.goodQuotientHomeomorph`, `PaperLib.MulAction.existsUnique_goodQuotientHomeomorph`: unique compatible homeomorphism $Y_1 \simeq_t Y_2$ between any two good quotients onto $T_1$ spaces.
- `PaperLib.MulAction.not_t1Space_sierpinski`, `PaperLib.MulAction.isGoodQuotient_sierpinski_punit`, `PaperLib.MulAction.isGoodQuotient_sierpinski_id`, `PaperLib.MulAction.not_exists_factor_sierpinski_id`, `PaperLib.MulAction.isEmpty_sierpinski_homeomorph_punit`: Sierpiński-space counterexamples on `Prop` (`sierpinskiSpace`) proving necessity of the $T_1$ target hypothesis for continuous descent and target uniqueness.

**Literature-linked results**

- *theorem, exact match* — Universal continuous descent of G-invariant maps into T₁ spaces along good quotients, uniqueness up to compatible homeomorphism, and Sierpiński T₁-necessity counterexamples. (2 declarations; Białynicki-Birula 2002; Mumford, Fogarty & Kirwan 1994)
- *theorem, exact match* — Universal continuous descent of G-invariant maps into T₁ spaces along good quotients, uniqueness up to compatible homeomorphism, and Sierpiński T₁-necessity counterexamples. (20 declarations; Białynicki-Birula 2002; Mumford, Fogarty & Kirwan 1994)
- *theorem, exact match* — Good quotients sending G-invariant closed sets to closed sets and preserving their disjointness, quotient-map property, and Euclidean reflection witnesses. (4 declarations; Białynicki-Birula 2002; Mumford, Fogarty & Kirwan 1994; Bredon 1972)
- *theorem, exact match* — Good quotients sending G-invariant closed sets to closed sets and preserving their disjointness, quotient-map property, and Euclidean reflection witnesses. (34 declarations; Białynicki-Birula 2002; Mumford, Fogarty & Kirwan 1994; Bredon 1972)

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Białynicki-Birula 2002](https://doi.org/10.1007/978-3-662-05071-2_1), *Quotients by Actions of Groups*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*


### Closed-Orbit Upgrade, Orbit-Closure Separation, and Target Restriction of Good Quotients

`PaperLib.Topology.Constructions.Quotient.OrbitSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Quotient/OrbitSeparation.lean) · 51 public theorems · 4 definitions · 756 lines

This module establishes the three structural properties of good quotients (`PaperLib.MulAction.IsGoodQuotient`) governing closed orbits, orbit closures, and restriction to target subsets:

1. **Closed-orbit separation and geometric upgrade**: along a good quotient $\pi : X \to Y$, any two closed $G$-orbits with the same image in $Y$ coincide. When every $G$-orbit in $X$ is closed (in particular, for proper actions of topological groups via `ProperSMul.isClosed_orbit`, and for continuous actions of compact topological groups on Hausdorff spaces via `TauCeti.properSMul_of_compactSpace`), $\pi$ upgrades to a geometric and set-theoretic categorical quotient, $Y$ is $T_1$ (and $T_2$ in the proper and compact settings), and the induced orbit map $X/G \to Y$ is a homeomorphism. More generally, $\pi$ is both a good quotient and a geometric quotient if and only if $\pi$ is both a topological quotient map and a geometric quotient.
2. **Orbit-closure separation**: when $G$ acts by homeomorphisms (`ContinuousConstSMul G X`), a good quotient separates points with disjoint orbit closures; when $Y$ is also $T_1$, two points of $X$ have the same image in $Y$ if and only if their orbit closures intersect.
3. **Target restriction**: for any $G$-invariant map $\pi : X \to Y$ and subset $V \subseteq Y$, restricting $\pi$ to the invariant preimage $\pi^{-1}(V)$ defines a $G$-invariant map `PaperLib.MulAction.IsInvariantMap.restrictPreimage`. When $\pi$ is a good quotient, this restriction is a good quotient unconditionally for closed $V \subseteq Y$, and for arbitrary subsets $V \subseteq Y$ (in particular, bundled open subsets `TopologicalSpace.Opens Y`) whenever $G$ acts by homeomorphisms and $Y$ is $T_1$.

**Main declarations**

- `PaperLib.MulAction.IsGoodQuotient.orbit_eq_of_isClosed`, `PaperLib.MulAction.IsGoodQuotient.isGeometricQuotient_of_isClosed_orbit`, `PaperLib.MulAction.IsGoodQuotient.isSetCategoricalQuotient_of_isClosed_orbit`, `PaperLib.MulAction.IsGoodQuotient.t1Space_of_isClosed_orbit`, `PaperLib.MulAction.IsGoodQuotient.orbitHomeomorphOfIsClosedOrbit`: closed-orbit separation, geometric and categorical upgrade, $T_1$ target separation, and canonical orbit homeomorphism $X/G \simeq_t Y$.
- `PaperLib.MulAction.IsGoodQuotient.isGeometricQuotient_of_properSMul`, `PaperLib.MulAction.IsGoodQuotient.t1Space_of_properSMul`, `PaperLib.MulAction.IsGoodQuotient.t2Space_of_properSMul`, `PaperLib.MulAction.IsGoodQuotient.orbitHomeomorphOfProperSMul`, `PaperLib.MulAction.IsGoodQuotient.isGeometricQuotient_of_compactSpace`, `PaperLib.MulAction.IsGoodQuotient.t1Space_of_compactSpace`, `PaperLib.MulAction.IsGoodQuotient.t2Space_of_compactSpace`, `PaperLib.MulAction.IsGoodQuotient.orbitHomeomorphOfCompactSpace`: specializations to proper group actions and compact group actions on Hausdorff spaces.
- `PaperLib.MulAction.IsGeometricQuotient.isGoodQuotient_of_isQuotientMap`, `PaperLib.MulAction.IsGeometricQuotient.isGoodQuotient_iff_isQuotientMap`, and `isGoodQuotient_and_isGeometricQuotient_iff_isQuotientMap_and_isGeometricQuotient` (in `PaperLib.MulAction`): equivalence between good geometric quotients and quotient-map geometric quotients.
- `PaperLib.MulAction.IsGoodQuotient.ne_of_disjoint_closure_orbit`, `PaperLib.MulAction.IsGoodQuotient.nonempty_inter_closure_orbit_of_eq`, `PaperLib.MulAction.IsGoodQuotient.eq_of_nonempty_inter_closure_orbit`, `PaperLib.MulAction.IsGoodQuotient.eq_iff_nonempty_inter_closure_orbit`, `PaperLib.MulAction.IsGoodQuotient.eq_iff_not_disjoint_closure_orbit`: orbit-closure separation and exact fiber characterization over $T_1$ targets.
- `PaperLib.MulAction.isInvariantSet_subMulAction_iff_image_val`, `PaperLib.MulAction.IsInvariantMap.restrictPreimage`, `PaperLib.MulAction.IsGoodQuotient.restrictPreimage_of_isClosed`, `PaperLib.MulAction.IsGoodQuotient.restrictPreimage_of_t1Space`, `PaperLib.MulAction.IsGoodQuotient.restrictPreimage_opens`: invariance on `SubMulAction`s and restriction of good quotients to closed, arbitrary, and open subsets of the target.

**Literature-linked results**

- *theorem, exact match* — Upgrade of good quotients to Hausdorff geometric quotients and canonical orbit-space homeomorphisms X/G ≃ₜ Y for proper and compact group actions. (2 declarations; Bredon 1972; Bourbaki 1966; Lee 2012)
- *theorem, exact match* — Upgrade of good quotients to Hausdorff geometric quotients and canonical orbit-space homeomorphisms X/G ≃ₜ Y for proper and compact group actions. (18 declarations; Bredon 1972; Bourbaki 1966; Lee 2012)
- *theorem, exact match* — Orbit-closure intersection criterion for fiber equality over T₁ targets and preservation of good quotients under restriction to closed, open, and arbitrary target subsets. (1 declaration; Mumford, Fogarty & Kirwan 1994; Bourbaki 1966)
- *theorem, exact match* — Orbit-closure intersection criterion for fiber equality over T₁ targets and preservation of good quotients under restriction to closed, open, and arbitrary target subsets. (17 declarations; Mumford, Fogarty & Kirwan 1994; Bourbaki 1966)
- *theorem, exact match* — Separation of closed orbits along good quotients, geometric/categorical quotient upgrade when all orbits are closed, and equivalence with quotient-map geometric quotients. (1 declaration; Mumford, Fogarty & Kirwan 1994; Bredon 1972; Bourbaki 1966)
- *theorem, exact match* — Separation of closed orbits along good quotients, geometric/categorical quotient upgrade when all orbits are closed, and equivalence with quotient-map geometric quotients. (16 declarations; Mumford, Fogarty & Kirwan 1994; Bredon 1972; Bourbaki 1966)

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Saturated Subsets and Topological Quotient Maps

`PaperLib.Topology.Constructions.Quotient.Saturated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Quotient/Saturated.lean) · 37 public theorems · 2 definitions · 373 lines

A subset `S` of the domain `X` of a map `π : X → Y` is *`π`-saturated* (`PaperLib.Set.IsSaturated π S`) when `S` is saturated with respect to the kernel equivalence relation `Setoid.ker π` (unified with `PaperLib.Setoid.IsSaturated` from `PaperLib.Topology.Constructions.Quotient.Saturation`), equivalently when `π ⁻¹' (π '' S) = S` or when `S = π ⁻¹' T` for some subset `T ⊆ Y`. Saturated subsets form a complete Boolean subalgebra of `Set X` under set operations, reflect membership and disjointness across direct images, commute with binary intersections and set differences along `π`, and commute with complements when `π` is surjective.

**Main definitions**

- `PaperLib.Set.IsSaturated`: abbreviation `PaperLib.Setoid.IsSaturated (Setoid.ker π) S` asserting that `S : Set X` is closed under fibres of `π : X → Y`, with `PaperLib.Set.isSaturated_def` and `PaperLib.Set.isSaturated_iff`.
- `PaperLib.Set.realSqMap`: the real squaring map `x ↦ x ^ 2` used to construct concrete non-vacuity and non-tautology witnesses for `PaperLib.Set.IsSaturated`.

**Main results**

- `PaperLib.Set.isSaturated_iff_preimage_image_eq`, `PaperLib.Set.IsSaturated.preimage_image_eq`, `PaperLib.Set.isSaturated_iff_exists_preimage`: preimage-image and fibre-pullback characterizations of saturated subsets (delegating to `PaperLib.Setoid.IsSaturated`).
- `PaperLib.Set.isSaturated_empty`, `PaperLib.Set.isSaturated_univ`, `PaperLib.Set.isSaturated_preimage`, `PaperLib.Set.IsSaturated.union`, `PaperLib.Set.IsSaturated.inter`, `PaperLib.Set.IsSaturated.compl`, `PaperLib.Set.IsSaturated.diff`, `PaperLib.Set.isSaturated_iUnion`, `PaperLib.Set.isSaturated_iInter`, `PaperLib.Set.isSaturated_biUnion`, `PaperLib.Set.isSaturated_biInter`, `PaperLib.Set.isSaturated_sUnion`, `PaperLib.Set.isSaturated_sInter`: closure of saturated subsets under Boolean and complete-lattice set operations.
- `PaperLib.Set.isSaturated_of_injective`, `PaperLib.Set.IsSaturated.of_comp`, `PaperLib.Set.isSaturated_comp_iff_of_injective`: saturation under injective maps and post-composition.
- `PaperLib.Set.IsSaturated.mem_image_iff`, `PaperLib.Set.IsSaturated.disjoint_image_iff`, `PaperLib.Set.IsSaturated.image_inter`, `PaperLib.Set.IsSaturated.image_diff`, `PaperLib.Set.IsSaturated.image_compl`: direct-image laws for saturated subsets.
- `PaperLib.Topology.isQuotientMap_iff_isOpen_image_isSaturated`, `PaperLib.Topology.isQuotientMap_iff_isClosed_image_isSaturated`, `PaperLib.Topology.IsQuotientMap.isOpen_image_iff_of_isSaturated`, `PaperLib.Topology.IsQuotientMap.isClosed_image_iff_of_isSaturated`: characterizations of topological quotient maps via open and closed saturated subsets.
- `PaperLib.Topology.IsQuotientMap.restrictPreimage_of_isClosed`: closed-target restriction (complementing Mathlib's `Topology.IsQuotientMap.restrictPreimage_isOpen`; see `PaperLib.Topology.Maps.LocalAtTarget` for open-cover target locality).
- `PaperLib.Set.realSqMap_def`, `PaperLib.Set.realSqMap_apply`, `PaperLib.Set.isSaturated_Icc_neg_one_one_realSqMap`, `PaperLib.Set.not_isSaturated_Icc_zero_one_realSqMap`, `PaperLib.Set.exists_nontrivial_isSaturated`, `PaperLib.Set.exists_nontrivial_not_isSaturated`: concrete witnesses on `ℝ` via `x ↦ x ^ 2` establishing non-vacuity and non-tautology of `PaperLib.Set.IsSaturated`.

**Literature-linked results**

- *theorem, exact match* — Characterizations of topological quotient maps via open and closed saturated subsets and preservation of quotient maps over closed target subsets. (5 declarations; Munkres 2000; Bourbaki 1966; Day & Kelly 1970)
- *theorem, exact match* — π-saturated subsets, complete-lattice and Boolean closure, direct-image intersection/complement laws, and real squaring witnesses. (2 declarations; Bourbaki 1966; Munkres 2000; Engelking 1989)
- *theorem, exact match* — π-saturated subsets, complete-lattice and Boolean closure, direct-image intersection/complement laws, and real squaring witnesses. (32 declarations; Bourbaki 1966; Munkres 2000; Engelking 1989)

**Sources**: Munkres 2000, *Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; [Day & Kelly 1970](https://doi.org/10.1017/s0305004100045850), *On topological quotient maps preserved by pullbacks or products*


### Topological Quotient Descent and Separation in Saturated Quotients

`PaperLib.Topology.Constructions.Quotient.SaturatedSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Quotient/SaturatedSeparation.lean) · 29 public theorems · 3 definitions · 466 lines

This module develops the topological descent of saturated subsets along quotient maps and canonical quotient projections, together with separation characterizations for quotient spaces.

**Main definitions**

- `PaperLib.Setoid.HasSaturatedOpenSeparation`: separation of `s`-inequivalent points by disjoint `s`-saturated open sets.
- `PaperLib.Topology.finThreeLogicTopology`: three-point topology on `Fin 3` whose closed sets are the `PaperLib.Setoid.finThreePartitionSetoid`-saturated subsets.
- `PaperLib.Topology.finThreeQuotientLogicTopology`: coinduced discrete quotient topology on `Quotient PaperLib.Setoid.finThreePartitionSetoid`.

**Main results**

- `PaperLib.Setoid.IsSaturated.isOpen_image_iff`, `PaperLib.Setoid.IsSaturated.isClosed_image_iff`, `PaperLib.Setoid.IsSaturated.isClopen_image_iff`, `PaperLib.Setoid.IsSaturated.frontier_image`: topological descent of open, closed, clopen, and frontier operations along quotient and open quotient maps.
- `PaperLib.Setoid.IsSaturated.isOpen_image_quotientMk_iff`, `PaperLib.Setoid.IsSaturated.isClosed_image_quotientMk_iff`, `PaperLib.Setoid.IsSaturated.isClopen_image_quotientMk_iff`: canonical descent equivalences along `Quotient.mk s`.
- `PaperLib.Quotient.t1Space_iff_forall_isClosed_equivClass`: `T₁` characterization of `Quotient s` by closed equivalence classes.
- `PaperLib.Quotient.t2Space_iff_hasSaturatedOpenSeparation`, `PaperLib.Setoid.hasSaturatedOpenSeparation_top`, `PaperLib.Setoid.hasSaturatedOpenSeparation_bot_iff`, `PaperLib.Setoid.HasSaturatedOpenSeparation.t2Setoid_le`, `PaperLib.Setoid.hasSaturatedOpenSeparation_t2Setoid`, `PaperLib.Setoid.HasSaturatedOpenSeparation.t4Space_quotient`: Hausdorff, extremal, minimal Hausdorff quotient, and compact `T₄` theorems for saturated quotients.
- `PaperLib.Setoid.exists_nontrivial_hasSaturatedOpenSeparation`, `PaperLib.Setoid.exists_nontrivial_not_hasSaturatedOpenSeparation`: nontrivial positive and negative separation witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Topological descent of saturated open, closed, and clopen sets along quotient projections and T1/T2/T4 criteria. (10 declarations; Engelking 1989; Bourbaki 1966; Munkres 2000)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Munkres 2000, *Topology*


### Saturated Subsets of Equivalence Relations and Map Kernels

`PaperLib.Topology.Constructions.Quotient.Saturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Quotient/Saturation.lean) · 41 public theorems · 3 definitions · 434 lines

This module develops the set-theoretic and order-theoretic calculus of saturated subsets with respect to equivalence relations (`Setoid`) and map kernels (`Setoid.ker`).

**Main definitions**

- `PaperLib.Setoid.IsSaturated`: predicate asserting that `U : Set G` is union-of-classes saturated under `s : Setoid G`.
- `PaperLib.Setoid.saturatedSetOrderIso`: canonical order isomorphism `{U : Set G // PaperLib.Setoid.IsSaturated s U} ≃o Set (Quotient s)`.
- `PaperLib.Setoid.finThreePartitionSetoid`: concrete equivalence relation partitioning `Fin 3` into `{0, 1}` and `{2}`.

**Main results**

- `PaperLib.Setoid.isSaturated_ker_iff_preimage_image_eq`, `PaperLib.Setoid.isSaturated_ker_iff_exists_preimage`, `PaperLib.Setoid.isSaturated_ker_iff_existsUnique_preimage_of_surjective`: preimage-image and preimage-realizability characterizations for `Setoid.ker f`.
- `PaperLib.Setoid.isSaturated_iff_preimage_image_eq`, `PaperLib.Setoid.isSaturated_iff_exists_preimage_quotientMk`, `PaperLib.Setoid.isSaturated_iff_existsUnique_preimage_quotientMk`: preimage-image and preimage-realizability characterizations for `Quotient.mk s`.
- `PaperLib.Setoid.IsSaturated.disjoint_image_iff_of_ker`, `PaperLib.Setoid.IsSaturated.disjoint_image_quotientMk_iff`, `PaperLib.Setoid.IsSaturated.image_quotientMk_compl`, `PaperLib.Setoid.IsSaturated.image_quotientMk_inter`: preservation of disjointness, complements, and binary intersections under images of saturated subsets.
- `PaperLib.Setoid.IsSaturated.anti`, `PaperLib.Setoid.isSaturated_bot`, `PaperLib.Setoid.isSaturated_top_iff`: antitonicity in the equivalence relation, extremal characterizations, and complete Boolean closure under lattice operations.
- `PaperLib.Setoid.exists_nontrivial_isSaturated`, `PaperLib.Setoid.exists_nontrivial_not_isSaturated`: nontrivial positive and negative saturation witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Preimage-image criteria, Boolean algebra closure of saturated subsets, and quotient bijection properties. (8 declarations; Bourbaki 1966; Engelking 1989; Munkres 2000)

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*


### First-Coordinate Scaling Good Quotient Separating Good and Geometric Quotients

`PaperLib.Topology.Constructions.Quotient.ScalingQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Quotient/ScalingQuotient.lean) · 41 public theorems · 5 definitions · 452 lines

For the coordinatewise multiplicative action of the subgroup $H = \{u \in (\mathbb{R}^\times)^{\{0, 1\}} \mid u(1) = 1\}$ (`PaperLib.MulAction.firstCoordScaleSubgroup`) on $\mathbb{R}^{\{0, 1\}}$ (`Fin 2 → ℝ`) equipped with the product Euclidean topology, we study the second-coordinate projection $\pi : \mathbb{R}^{\{0, 1\}} \to \mathbb{R}$ given by $\pi(x) = x(1)$ (`PaperLib.MulAction.firstCoordScaleProj`) and its continuous zero-first-coordinate section $\sigma : \mathbb{R} \to \mathbb{R}^{\{0, 1\}}$ given by $\sigma(t) = (0, t)$ (`PaperLib.MulAction.firstCoordZeroSection`).

**Main declarations**

- `PaperLib.MulAction.firstCoordScaleSubgroup`, `PaperLib.MulAction.firstCoordScaleElem`: the subgroup $H = \{u \in (\mathbb{R}^\times)^{\{0, 1\}} \mid u(1) = 1\}$ and its canonical embedding $\mathbb{R}^\times \to H$ scaling coordinate $0$ and fixing coordinate $1$.
- `PaperLib.MulAction.firstCoordScaleProj`, `PaperLib.MulAction.firstCoordZeroSection`: the second-coordinate projection $\pi(x) = x(1)$ and continuous axis section $\sigma(t) = (0, t)$.
- `PaperLib.MulAction.firstCoordZeroSection_mem_closure_orbit`, `PaperLib.MulAction.firstCoordZeroSection_mem_of_isClosed_isInvariantSet`, `PaperLib.MulAction.image_firstCoordScaleProj_eq_preimage_firstCoordZeroSection`: orbit accumulation at $(0, x(1))$ and the identity $\pi(W) = \sigma^{-1}(W)$ for $H$-invariant closed subsets $W$.
- `PaperLib.MulAction.isGoodQuotient_firstCoordScaleProj`, `PaperLib.MulAction.not_isGeometricQuotient_firstCoordScaleProj`, `PaperLib.MulAction.not_isSetCategoricalQuotient_firstCoordScaleProj`, `PaperLib.MulAction.exists_nontrivial_t2Space_isGoodQuotient_not_isGeometricQuotient`: separation of good quotients from geometric and set-theoretic categorical quotients on nontrivial Hausdorff spaces.

**Literature-linked results**

- *theorem, exact match* — First-coordinate multiplicative ℝˣ scaling action on ℝ², orbit-closure accumulation along the axis section, and separation of good quotients from geometric quotients. (5 declarations; Mumford, Fogarty & Kirwan 1994; Białynicki-Birula 2002)
- *theorem, exact match* — First-coordinate multiplicative ℝˣ scaling action on ℝ², orbit-closure accumulation along the axis section, and separation of good quotients from geometric quotients. (41 declarations; Mumford, Fogarty & Kirwan 1994; Białynicki-Birula 2002)

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Białynicki-Birula 2002](https://doi.org/10.1007/978-3-662-05071-2_1), *Quotients by Actions of Groups*


### Properness of Finite-Set Gluings and Unpointed Subspace Collapses

`PaperLib.Topology.Constructions.SubspaceCollapse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/SubspaceCollapse.lean) · 78 public theorems · 11 definitions · 929 lines

This module develops two general-topological quotient constructions extending `TauCeti.Topology.Constructions.Basic`, `TauCeti.Topology.Constructions.FiniteGluing`, `TauCeti.Topology.Homotopy.Extension.Collapse`, `PaperLib.Topology.Maps.Proper`, and `PaperLib.Topology.Maps.OpenQuotient`:

1. **Properness, separation, and metrizability of finite-set gluings (`PaperLib.Setoid.*`)**: for an equivalence relation `s` on `X` identifying only points of a finite set `t`, every point-fiber `Quotient.mk s ⁻¹' {q}` is finite (`PaperLib.Setoid.finite_preimage_quotient_mk_singleton`), without any topology on `X`. When `X` is a `T₁` topological space, `Quotient.mk s` is Bourbaki-proper (`PaperLib.Setoid.isProperMap_quotient_mk`), and proper-surjection descent transfers `T₁`, regularity, `T₃`, normality, `T₄`, weak local compactness, local compactness, second countability, and metrizability (`PaperLib.Setoid.t1Space_quotient`, `PaperLib.Setoid.regularSpace_quotient`, `PaperLib.Setoid.t3Space_quotient`, `PaperLib.Setoid.normalSpace_quotient`, `PaperLib.Setoid.t4Space_quotient`, `PaperLib.Setoid.weaklyLocallyCompactSpace_quotient`, `PaperLib.Setoid.locallyCompactSpace_quotient`, `PaperLib.Setoid.secondCountableTopology_quotient`, `PaperLib.Setoid.metrizableSpace_quotient`, `PaperLib.Setoid.metrizableSpace_quotient_of_separableSpace`).
2. **Unpointed subspace collapse `PaperLib.SubspaceCollapse A` (`X /_{\mathrm{col}} A`)**: quotient of a type or topological space `X` by the equivalence relation `PaperLib.Setoid.collapse A` identifying all points of `A` with one another and leaving `X \ A` unglued:
- Universal descent (`PaperLib.SubspaceCollapse.lift`), functorial pair pushforwards (`PaperLib.SubspaceCollapse.map`, `PaperLib.SubspaceCollapse.mapEquiv`, `PaperLib.SubspaceCollapse.mapHomeomorph`), subsingleton/empty homeomorphisms (`PaperLib.SubspaceCollapse.subsingletonHomeomorph`, `PaperLib.SubspaceCollapse.emptyHomeomorph`), and open-complement embeddings for closed `A` (`PaperLib.SubspaceCollapse.image_mk_compl`, `PaperLib.SubspaceCollapse.isOpenEmbedding_domRestrict_mk`).
- Explicit saturation formulas (`PaperLib.SubspaceCollapse.preimage_mk_image_mk_of_nonempty`, `PaperLib.SubspaceCollapse.preimage_mk_image_mk_of_disjoint`), separation-free closedness for closed `A` (`PaperLib.SubspaceCollapse.isClosedMap_mk`, `PaperLib.SubspaceCollapse.isClosedQuotientMap_mk`), normal and `T₄` descent (`PaperLib.SubspaceCollapse.normalSpace`, `PaperLib.SubspaceCollapse.t4Space`), and the sharp `T₁` characterization (`PaperLib.SubspaceCollapse.t1Space_iff`).
- Properness for closed compact `A` and compact `A` in Hausdorff spaces (`PaperLib.SubspaceCollapse.isProperMap_mk_of_isClosed_of_isCompact`, `PaperLib.SubspaceCollapse.isProperMap_mk`), with `T₂`, `T₃`, weak/strong local compactness, second countability, and metrizability inheritance (`PaperLib.SubspaceCollapse.t2Space`, `PaperLib.SubspaceCollapse.t3Space`, `PaperLib.SubspaceCollapse.weaklyLocallyCompactSpace`, `PaperLib.SubspaceCollapse.locallyCompactSpace`, `PaperLib.SubspaceCollapse.secondCountableTopology`, `PaperLib.SubspaceCollapse.metrizableSpace`).
- Contractible collapse homotopy equivalence (`PaperLib.SubspaceCollapse.homotopyEquiv`) for contractible subspaces satisfying `TauCeti.HasHomotopyExtensionProperty`, and concrete nontrivial real-line witnesses contrasting `Set.Icc (0 : ℝ) 1` with `PaperLib.SubspaceCollapse.intRange`.

**Main declarations**

- `PaperLib.Setoid.finite_preimage_quotient_mk_singleton`, `PaperLib.Setoid.isProperMap_quotient_mk`, `PaperLib.Setoid.t1Space_quotient`, `PaperLib.Setoid.regularSpace_quotient`, `PaperLib.Setoid.t3Space_quotient`, `PaperLib.Setoid.normalSpace_quotient`, `PaperLib.Setoid.t4Space_quotient`, `PaperLib.Setoid.weaklyLocallyCompactSpace_quotient`, `PaperLib.Setoid.locallyCompactSpace_quotient`, `PaperLib.Setoid.secondCountableTopology_quotient`, `PaperLib.Setoid.metrizableSpace_quotient`, `PaperLib.Setoid.metrizableSpace_quotient_of_separableSpace`: finite fibers, Bourbaki properness, and separation/local-compactness/metrizability transfer for finite-set gluings.
- `PaperLib.Setoid.collapse`, `PaperLib.SubspaceCollapse`, `PaperLib.SubspaceCollapse.mk`, `PaperLib.SubspaceCollapse.lift`, `PaperLib.SubspaceCollapse.map`, `PaperLib.SubspaceCollapse.mapEquiv`, `PaperLib.SubspaceCollapse.mapHomeomorph`: subspace-collapse setoid, quotient carrier, universal descent, and pair functoriality.
- `PaperLib.SubspaceCollapse.subsingletonHomeomorph`, `PaperLib.SubspaceCollapse.emptyHomeomorph`, `PaperLib.SubspaceCollapse.image_mk_compl`, `PaperLib.SubspaceCollapse.isOpenEmbedding_domRestrict_mk`: trivial-locus homeomorphisms and open-complement embedding for closed `A`.
- `PaperLib.SubspaceCollapse.preimage_mk_image_mk_of_nonempty`, `PaperLib.SubspaceCollapse.preimage_mk_image_mk_of_disjoint`, `PaperLib.SubspaceCollapse.isClosedMap_mk`, `PaperLib.SubspaceCollapse.isClosedQuotientMap_mk`, `PaperLib.SubspaceCollapse.normalSpace`, `PaperLib.SubspaceCollapse.t1Space_iff`, `PaperLib.SubspaceCollapse.t4Space`: saturation, closedness, normality, `T₁` characterization, and `T₄` preservation.
- `PaperLib.SubspaceCollapse.isProperMap_mk_of_isClosed_of_isCompact`, `PaperLib.SubspaceCollapse.isProperMap_mk`, `PaperLib.SubspaceCollapse.t2Space`, `PaperLib.SubspaceCollapse.t3Space`, `PaperLib.SubspaceCollapse.weaklyLocallyCompactSpace`, `PaperLib.SubspaceCollapse.locallyCompactSpace`, `PaperLib.SubspaceCollapse.secondCountableTopology`, `PaperLib.SubspaceCollapse.metrizableSpace`: compact properness and Hausdorff/local-compactness/metrizability inheritance.
- `PaperLib.SubspaceCollapse.homotopyEquiv`: homotopy equivalence `X ≃ₕ PaperLib.SubspaceCollapse A` for contractible `A` with the homotopy extension property.
- `PaperLib.SubspaceCollapse.isProperMap_mk_Icc_zero_one`, `PaperLib.SubspaceCollapse.t2Space_Icc_zero_one`, `PaperLib.SubspaceCollapse.intRange`, `PaperLib.SubspaceCollapse.isClosedMap_mk_intRange`, `PaperLib.SubspaceCollapse.t4Space_intRange`, `PaperLib.SubspaceCollapse.not_isProperMap_mk_intRange`, `PaperLib.SubspaceCollapse.isClosedMap_and_t4Space_and_not_isProperMap_mk_intRange`: concrete real-line witnesses separating closed `T₄` collapses from proper collapses.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Whitehead 1949](https://doi.org/10.1090/s0002-9904-1949-09175-9), *Combinatorial homotopy. I*


### Fibres, Properness, Diagonal Embeddings, Functoriality, and Homeomorphisms of Symmetric Powers

`PaperLib.Topology.Constructions.Sym.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Sym/Basic.lean) · 55 public theorems · 5 definitions · 704 lines

This module develops the topological API of the `n`-th symmetric power `Sym α n` equipped with the quotient topology coinduced along `Sym.ofFn : (Fin n → α) → Sym α n` from `TauCeti.Topology.Sym.Basic` and `TauCeti.Topology.Sym.Cons`.

**Main declarations**

- `PaperLib.Sym.preimage_ofFn_singleton`, `PaperLib.Sym.finite_preimage_ofFn_singleton`, `PaperLib.Sym.isCompact_preimage_ofFn_singleton`: permutation-orbit description, finiteness, and compactness of the point-fibres of `Sym.ofFn`.
- `PaperLib.Sym.isProperMap_ofFn`, `PaperLib.Sym.isProperMap_append`, `PaperLib.Sym.isClosedMap_append`, `PaperLib.Sym.isProperMap_cons`: properness of `Sym.ofFn`, properness and closedness of `Sym.append`, and properness of `Sym.cons` on `T₁` spaces.
- `PaperLib.Sym.replicate_eq_ofFn`, `PaperLib.Sym.map_replicate`, `PaperLib.Sym.continuous_replicate`, `PaperLib.Sym.isInducing_replicate`, `PaperLib.Sym.isEmbedding_replicate`, `PaperLib.Sym.isClosed_range_replicate`, `PaperLib.Sym.isClosedEmbedding_replicate`, `PaperLib.Sym.isProperMap_replicate`, `PaperLib.Sym.isClosed_range_replicate_succ_succ_iff`, `PaperLib.Sym.isClosedEmbedding_replicate_succ_succ_iff`: continuity, positive-degree topological embedding, Hausdorff closed-embedding/properness, and degree `≥ 2` Hausdorff characterization for the diagonal map `Sym.replicate`.
- `PaperLib.Sym.isInducing_map`, `PaperLib.Sym.isEmbedding_map`, `PaperLib.Sym.isClosedEmbedding_map`, `PaperLib.Sym.isOpenQuotientMap_map`, `PaperLib.Sym.isProperMap_map`, `PaperLib.Sym.continuous_map_succ_iff`, `PaperLib.Sym.isOpenMap_map_succ_iff`, `PaperLib.Sym.isInducing_map_succ_iff`, `PaperLib.Sym.isEmbedding_map_succ_iff`, `PaperLib.Sym.isOpenEmbedding_map_succ_iff`, `PaperLib.Sym.isClosedEmbedding_map_succ_iff`, `PaperLib.Sym.isProperMap_map_succ_iff`: functorial preservation of topological morphism classes under `Sym.map` in all degrees and sharp positive-degree equivalences without separation hypotheses.
- `PaperLib.Sym.homeomorphCongr`, `PaperLib.Sym.homeomorphAutHom`, `PaperLib.Sym.homeomorphAutHom_injective`, `PaperLib.Sym.castHomeomorph`, `PaperLib.Sym.zeroHomeomorph`, `PaperLib.Sym.oneHomeomorph`: functorial homeomorphisms, the homeomorphism-group action homomorphism `(α ≃ₜ α) →* (Sym α n ≃ₜ Sym α n)` and its positive-degree injectivity, degree-cast homeomorphisms, and low-degree identifications `Sym α 0 ≃ₜ PUnit` and `α ≃ₜ Sym α 1`.
- `PaperLib.Sym.exists_homeomorphAutHom_two_int_ne_one`, `PaperLib.Sym.not_isClosed_range_replicate_two_bool_top`: domain-authentic witnesses on `[Nontrivial]` carriers (`ℤ` with discrete topology and `Bool` with indiscrete topology `⊤`).

**Literature-linked results**

- *theorem, close match* — Natural homeomorphism functoriality `PaperLib.Sym.homeomorphCongr`, automorphism homomorphism `PaperLib.Sym.homeomorphAutHom`, degree-cast homeomorphism, and `Sym α 0` / `Sym α 1` canonical homeomorphisms. (5 declarations; Dold & Thom 1958; Bourbaki 1966; Engelking 1989)
- *theorem, close match* — Finite `S_n`-orbit fibres and unconditional Bourbaki properness of `Sym.ofFn` and `Sym.append`, Hausdorff characterization via closedness of the diagonal `Sym.replicate` (`n ≥ 2`), and preservation/reflection of embeddings, open/closed maps, and proper maps under `Sym.map`. (55 declarations; Dold & Thom 1958; Macdonald 1962; Bourbaki 1966; Engelking 1989)

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Dold & Thom 1958](https://doi.org/10.2307/1970005), *Quasifaserungen und Unendliche Symmetrische Produkte*; [Macdonald 1962](https://doi.org/10.1017/s0305004100040573), *The Poincare Polynomial of a Symmetric Product*


### Collision Strata, Distinct-Point Count, and Configuration Space Coverings

`PaperLib.Topology.Constructions.Sym.Configuration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Sym/Configuration.lean) · 48 public theorems · 6 definitions · 644 lines

This module filters the `n`-th symmetric power `Sym α n` by the cardinality of the underlying support set of each unordered tuple, characterizes collision-free tuples and the ordered/unordered configuration loci, establishes Hausdorff lower semicontinuity and converse Hausdorff criteria, and constructs the regular `Equiv.Perm (Fin n)`-covering of the unordered configuration space.

**Main declarations**

- `PaperLib.Sym.orderedConfigSet`, `PaperLib.Sym.orderedConfigSet_def`, `PaperLib.Sym.mem_orderedConfigSet`: ordered configuration locus `{f : Fin n → α | Function.Injective f}`.
- `PaperLib.Sym.distinctCard`, `PaperLib.Sym.distinctCard_def`, `PaperLib.Sym.distinctCard_eq_card_toFinset`, `PaperLib.Sym.distinctCard_ofFn`, `PaperLib.Sym.distinctCard_nil`, `PaperLib.Sym.distinctCard_replicate_succ`, `PaperLib.Sym.distinctCard_le`, `PaperLib.Sym.one_le_distinctCard`: decidability-free distinct-point count and its combinatorial bounds.
- `PaperLib.Sym.IsCollisionFree`, `PaperLib.Sym.isCollisionFree_def`, `PaperLib.Sym.isCollisionFree_iff_distinctCard_eq`, `PaperLib.Sym.isCollisionFree_iff_nodup`, `PaperLib.Sym.isCollisionFree_ofFn`, `PaperLib.Sym.isCollisionFree_nil`, `PaperLib.Sym.isCollisionFree_one`, `PaperLib.Sym.not_isCollisionFree_replicate`: collision-free unordered tuples.
- `PaperLib.Sym.configSet`, `PaperLib.Sym.configSet_def`, `PaperLib.Sym.mem_configSet`, `PaperLib.Sym.distinctCard_eq_iff_mem_configSet`, `PaperLib.Sym.distinctCard_eq_one_iff`, `PaperLib.Sym.preimage_ofFn_configSet`, `PaperLib.Sym.image_ofFn_orderedConfigSet`, `PaperLib.Sym.configOfFn`, `PaperLib.Sym.configOfFn_def`, `PaperLib.Sym.coe_configOfFn`, `PaperLib.Sym.configOfFn_surjective`: unordered configuration locus, saturation under `Sym.ofFn`, and restricted projection.
- `PaperLib.Sym.isOpen_setOf_le_distinctCard`, `PaperLib.Sym.isClosed_setOf_distinctCard_le`, `PaperLib.Sym.isOpen_configSet`, `PaperLib.Sym.isOpen_orderedConfigSet`, `PaperLib.Sym.isClosed_compl_configSet`, `PaperLib.Sym.isOpen_setOf_two_le_distinctCard_succ_succ_iff`, `PaperLib.Sym.isOpen_configSet_two_iff`: lower semicontinuity of `PaperLib.Sym.distinctCard` and sharp Hausdorff equivalences.
- `PaperLib.Sym.continuous_configOfFn`, `PaperLib.Sym.isOpenMap_configOfFn`, `PaperLib.Sym.isOpenQuotientMap_configOfFn`, `PaperLib.Sym.isClosedMap_configOfFn`, `PaperLib.Sym.isProperMap_configOfFn`, `PaperLib.Sym.instMulActionPermOrderedConfigSet`, `PaperLib.Sym.coe_smul_orderedConfigSet`, `PaperLib.Sym.instContinuousConstSMulPermOrderedConfigSet`, `PaperLib.Sym.instIsCancelSMulPermOrderedConfigSet`, `PaperLib.Sym.configOfFn_eq_iff_mem_orbit`, `PaperLib.Sym.configOfFnFiberEquiv`, `PaperLib.Sym.configOfFnFiberEquiv_def`, `PaperLib.Sym.coe_configOfFnFiberEquiv_apply`, `PaperLib.Sym.natCard_configOfFn_fiber`: unconditional quotient, properness, free symmetric-group action, and `n!`-torsor fibres of `PaperLib.Sym.configOfFn`.
- `PaperLib.Sym.isQuotientCoveringMap_configOfFn`, `PaperLib.Sym.isCoveringMap_configOfFn`, `PaperLib.Sym.isLocalHomeomorph_configOfFn`, `PaperLib.Sym.isFiniteCover_configOfFn`, `PaperLib.Sym.isCoveringMapOn_ofFn_configSet`: Hausdorff regular covering properties.
- `PaperLib.Sym.exists_configSet_three_int`: domain-authentic positive and negative witness on `ℤ` in degree `3` with fibre cardinality `6`.

**Literature-linked results**

- *theorem, exact match* — Ordered configuration locus `PaperLib.Sym.orderedConfigSet`, support cardinality `PaperLib.Sym.distinctCard`, collision-free predicate `PaperLib.Sym.IsCollisionFree`, unordered configuration space `PaperLib.Sym.configSet`, projection `PaperLib.Sym.configOfFn`, and `S_n`-torsor fibre equivalence. (6 declarations; Fadell & Neuwirth 1962; Fox & Neuwirth 1962; Fadell & Husseini 2001)
- *theorem, exact match* — Lower semicontinuity of `distinctCard` on Hausdorff spaces (openness of `configSet` iff `T₂` for `n ≥ 2`), free proper `S_n`-action on `orderedConfigSet`, and finite `n!`-sheeted open/closed/proper covering-map structure of `PaperLib.Sym.configOfFn`. (48 declarations; Fadell & Neuwirth 1962; Fox & Neuwirth 1962; Fadell & Husseini 2001; Bourbaki 1966)

**Sources**: [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Fadell & Neuwirth 1962](https://doi.org/10.7146/math.scand.a-10517), *Configuration Spaces.*; [Fox & Neuwirth 1962](https://doi.org/10.7146/math.scand.a-10518), *The Braid Groups.*


### Effective Zero-Cycles, Counting Measures, and Local Stability on Symmetric Powers

`PaperLib.Topology.Constructions.Sym.EffectiveCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Sym/EffectiveCycle.lean) · 97 public theorems · 6 definitions · 1,012 lines

This module bridges the quotient-topological symmetric power `Sym α d` with the additive monoid `α →₀ ℕ` of effective zero-cycles and finite integer-weighted Dirac counting measures on `α`.

**Main declarations**

- **Effective zero-cycle degree & restriction**: `PaperLib.ZeroCycle.degree`, `PaperLib.ZeroCycle.degree_def`, `PaperLib.ZeroCycle.degree_zero`, `PaperLib.ZeroCycle.degree_single`, `PaperLib.ZeroCycle.degree_add`, `PaperLib.ZeroCycle.degree_finset_sum`, `PaperLib.ZeroCycle.degree_eq_zero_iff`, `PaperLib.ZeroCycle.card_toMultiset`, `PaperLib.ZeroCycle.restrict`, `PaperLib.ZeroCycle.restrict_def`, `PaperLib.ZeroCycle.restrict_apply`, `PaperLib.ZeroCycle.support_restrict`, `PaperLib.ZeroCycle.restrict_add`, `PaperLib.ZeroCycle.restrict_empty`, `PaperLib.ZeroCycle.restrict_univ`, `PaperLib.ZeroCycle.degree_restrict_add_compl`, `PaperLib.ZeroCycle.restrict_eq_zero_iff`, `PaperLib.ZeroCycle.restrict_eq_self_iff`.
- **Counting measures of effective zero-cycles**: `PaperLib.ZeroCycle.countingMeasure`, `PaperLib.ZeroCycle.countingMeasure_def`, `PaperLib.ZeroCycle.instIsFiniteMeasureCountingMeasure`, `PaperLib.ZeroCycle.countingMeasure_zero`, `PaperLib.ZeroCycle.countingMeasure_single`, `PaperLib.ZeroCycle.countingMeasure_add`, `PaperLib.ZeroCycle.countingMeasure_apply`, `PaperLib.ZeroCycle.countingMeasure_univ`, `PaperLib.ZeroCycle.lintegral_countingMeasure'`, `PaperLib.ZeroCycle.lintegral_countingMeasure`, `PaperLib.ZeroCycle.integral_countingMeasure'`, `PaperLib.ZeroCycle.integral_countingMeasure`, `PaperLib.ZeroCycle.map_countingMeasure`.
- **Equivalence with symmetric powers**: `PaperLib.Sym.toZeroCycle`, `PaperLib.Sym.toZeroCycle_def`, `PaperLib.Sym.toZeroCycle_apply`, `PaperLib.Sym.mem_support_toZeroCycle`, `PaperLib.Sym.degree_toZeroCycle`, `PaperLib.Sym.toZeroCycle_injective`, `PaperLib.Sym.toZeroCycle_ofFn`, `PaperLib.Sym.toZeroCycle_map`, `PaperLib.Sym.hitCount_eq_degree_restrict`, `PaperLib.Sym.symEquivZeroCycle`, `PaperLib.Sym.symEquivZeroCycle_def`, `PaperLib.Sym.coe_symEquivZeroCycle_apply`, `PaperLib.Sym.coe_symEquivZeroCycle_symm_apply`, `PaperLib.Sym.toZeroCycle_symEquivZeroCycle_symm`, `PaperLib.Sym.symEquivZeroCycle_symm_toZeroCycle`.
- **Counting measures & weak continuity on `Sym α d`**: `PaperLib.Sym.countingMeasure`, `PaperLib.Sym.countingMeasure_def`, `PaperLib.Sym.countingMeasure_ofFn`, `PaperLib.Sym.countingMeasure_apply`, `PaperLib.Sym.integral_countingMeasure_ofFn'`, `PaperLib.Sym.integral_countingMeasure_ofFn`, `PaperLib.Sym.continuous_integral_countingMeasure`, `PaperLib.Sym.continuous_integral_countingMeasure_of_measurableSingleton`, `PaperLib.Sym.continuous_integral_countingMeasure_continuousMap`, `PaperLib.Sym.continuous_integral_countingMeasure_boundedContinuousFunction`, `PaperLib.Sym.tendsto_integral_countingMeasure`, `PaperLib.Sym.tendsto_integral_countingMeasure_continuousMap`, `PaperLib.Sym.tendsto_integral_countingMeasure_boundedContinuousFunction`.
- **Local stability, closedness, and witnesses**: `PaperLib.Sym.disjoint_frontier_support_toZeroCycle_iff`, `PaperLib.Sym.exists_isOpen_mem_forall_hitCount_eq`, `PaperLib.Sym.eventually_hitCount_eq_nhds`, `PaperLib.Sym.eventually_degree_restrict_eq_nhds`, `PaperLib.Sym.isClosed_setOf_restrict_toZeroCycle_eq`, `PaperLib.Sym.toZeroCycle_ofFn_int_zero_zero_one`, `PaperLib.Sym.tendsto_integral_countingMeasure_inv_succ_real`, `PaperLib.Sym.not_isClosed_setOf_restrict_singleton_zero_real`, `PaperLib.Sym.not_eventually_hitCount_Ici_zero_real`.

**Literature-linked results**

- *theorem, close match* — Effective zero-cycle degree `PaperLib.ZeroCycle.degree`, subset restriction `PaperLib.ZeroCycle.restrict`, Dirac sum `PaperLib.ZeroCycle.countingMeasure`, degree-`d` bijection `PaperLib.Sym.symEquivZeroCycle`, and `PaperLib.Sym.countingMeasure`. (6 declarations; Dold & Thom 1958; Macdonald 1962; Bogachev 2007)
- *theorem, close match* — Additivity, Lebesgue/Bochner integration formulas, continuity of `s ↦ ∫ f d(countingMeasure s)` for continuous functions `f`, local constancy of hit multiplicity away from `frontier S`, and closedness/counterexample characterizations. (97 declarations; Dold & Thom 1958; Macdonald 1962; Bogachev 2007; Bourbaki 1966)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; [Dold & Thom 1958](https://doi.org/10.2307/1970005), *Quasifaserungen und Unendliche Symmetrische Produkte*; [Macdonald 1962](https://doi.org/10.1016/0040-9383(62)90019-8), *Symmetric products of an algebraic curve*


### Incidence Loci, Hit Multiplicity, and Subspace Products on Symmetric Powers

`PaperLib.Topology.Constructions.Sym.Incidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Sym/Incidence.lean) · 43 public theorems · 4 definitions · 632 lines

For a topological space `α` and degree `n : ℕ`, this module develops the topological calculus of incidence loci, subset hit multiplicities, closed-family concatenations, and open or closed subspace products on the `n`-th symmetric power `Sym α n` (building on `TauCeti.Topology.Sym.{Basic,Disjoint,Family,Pi}`).

**Main declarations**

- `PaperLib.Sym.isClosed_setOf_forall_mem`, `PaperLib.Sym.isCompact_setOf_forall_mem`, `PaperLib.Sym.isClopen_setOf_forall_mem`, `PaperLib.Sym.isOpen_setOf_exists_mem`, `PaperLib.Sym.isClosed_setOf_exists_mem`: universal and existential incidence loci on `Sym α n`.
- `PaperLib.Sym.hitCount`, `PaperLib.Sym.hitCount_def`, `PaperLib.Sym.hitCount_eq_card_filter`, `PaperLib.Sym.hitCount_ofFn`, `PaperLib.Sym.hitCount_empty`, `PaperLib.Sym.hitCount_univ`, `PaperLib.Sym.hitCount_nil`, `PaperLib.Sym.hitCount_cons_of_mem`, `PaperLib.Sym.hitCount_cons_of_notMem`, `PaperLib.Sym.hitCount_replicate_of_mem`, `PaperLib.Sym.hitCount_replicate_of_notMem`, `PaperLib.Sym.hitCount_le`, `PaperLib.Sym.hitCount_add_hitCount_compl`, `PaperLib.Sym.hitCount_mono`, `PaperLib.Sym.hitCount_append`, `PaperLib.Sym.hitCount_map`, `PaperLib.Sym.hitCount_pos_iff`, `PaperLib.Sym.hitCount_eq_zero_iff`, `PaperLib.Sym.hitCount_eq_self_iff`: decidability-free subset hit multiplicity and its algebraic/combinatorial API.
- `PaperLib.Sym.isOpen_setOf_le_hitCount`, `PaperLib.Sym.isClosed_setOf_hitCount_le`, `PaperLib.Sym.isClosed_setOf_le_hitCount`, `PaperLib.Sym.isOpen_setOf_hitCount_le`, `PaperLib.Sym.isClopen_setOf_hitCount_eq`, `PaperLib.Sym.isLocallyConstant_hitCount`: topological semicontinuity and clopen local constancy of `PaperLib.Sym.hitCount`.
- `PaperLib.Sym.isProperMap_sumSubtype`, `PaperLib.Sym.isClosedMap_sumSubtype`, `PaperLib.Sym.isClosedEmbedding_sumSubtype`: properness, closed-map property, and closed embedding of concatenations along closed families.
- `PaperLib.Sym.isOpen_pi`, `PaperLib.Sym.piHomeomorphOfIsOpen`, `PaperLib.Sym.piHomeomorphOfIsOpen_def`, `PaperLib.Sym.coe_piHomeomorphOfIsOpen_apply`, `PaperLib.Sym.piHomeomorphOfIsOpen_symm_apply`: openness of `Sym.pi A` and homeomorphism `(∀ i, ↥(A i)) ≃ₜ ↥(Sym.pi A)` for pairwise disjoint open sets.
- `PaperLib.Sym.isProperMap_ofFn_subtypeVal`, `PaperLib.Sym.isClosedMap_ofFn_subtypeVal`, `PaperLib.Sym.isClosedEmbedding_ofFn_subtypeVal_of_isClosed`, `PaperLib.Sym.piHomeomorphOfIsClosed`, `PaperLib.Sym.piHomeomorphOfIsClosed_def`, `PaperLib.Sym.coe_piHomeomorphOfIsClosed_apply`, `PaperLib.Sym.piHomeomorphOfIsClosed_symm_apply`: properness, closed embedding, and product homeomorphism `(∀ i, ↥(A i)) ≃ₜ ↥(Sym.pi A)` for pairwise disjoint closed sets without compactness.
- `PaperLib.Sym.exists_disjoint_noncompact_closed_rays_int`: non-vacuity witness on `ℤ` exhibiting pairwise disjoint non-compact closed rays whose unordered product embeds closedly into `Sym ℤ 2` with locally constant hit multiplicity.

**Literature-linked results**

- *theorem, close match* — Decidability-free subset hit multiplicity `PaperLib.Sym.hitCount` and open/closed disjoint-family product homeomorphisms `PaperLib.Sym.piHomeomorphOfIsOpen` and `PaperLib.Sym.piHomeomorphOfIsClosed`. (3 declarations; Dold & Thom 1958; Bourbaki 1966; Engelking 1989)
- *theorem, close match* — Openness/closedness/compactness of universal and existential incidence loci, semicontinuity of `{s | k ≤ hitCount U s}` (open) and `{s | k ≤ hitCount K s}` (closed), local constancy on clopen sets, and open/closed subspace product decompositions. (43 declarations; Dold & Thom 1958; Bourbaki 1966; Engelking 1989)

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Dold & Thom 1958](https://doi.org/10.2307/1970005), *Quasifaserungen und Unendliche Symmetrische Produkte*


### Separation, Compactness, Countability, Connectedness, and Metrizability of Symmetric Powers

`PaperLib.Topology.Constructions.Sym.Invariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Sym/Invariants.lean) · 31 public theorems · 3 definitions · 788 lines

For a topological space `α` and degree `n : ℕ`, this module establishes the preservation and positive-degree reflection of classical point-set invariants on the `n`-th symmetric power `Sym α n`, together with the symmetric bottleneck pseudometric and metric structures on `Sym α n` when `α` carries a pseudometric or metric.

**Main declarations**

- `PaperLib.Sym.instDiscreteTopology`, `PaperLib.Sym.discreteTopology_succ_iff`, `PaperLib.Sym.instT0Space`, `PaperLib.Sym.t0Space_succ_iff`, `PaperLib.Sym.instT1Space`, `PaperLib.Sym.t1Space_succ_iff`, `PaperLib.Sym.t2Space_succ_iff`, `PaperLib.Sym.instRegularSpace`, `PaperLib.Sym.regularSpace_succ_iff`, `PaperLib.Sym.instT3Space`, `PaperLib.Sym.t3Space_succ_iff`: separation axioms on `Sym α n` and positive-degree equivalences.
- `PaperLib.Sym.compactSpace_succ_iff`, `PaperLib.Sym.instWeaklyLocallyCompactSpace`, `PaperLib.Sym.weaklyLocallyCompactSpace_succ_iff`, `PaperLib.Sym.instLocallyCompactSpace`, `PaperLib.Sym.locallyCompactSpace_succ_iff`: compactness and local compactness preservation and positive-degree reflection without separation hypotheses.
- `PaperLib.Sym.instFirstCountableTopology`, `PaperLib.Sym.firstCountableTopology_succ_iff`, `PaperLib.Sym.instSecondCountableTopology`, `PaperLib.Sym.secondCountableTopology_succ_iff`, `PaperLib.Sym.instSeparableSpace`, `PaperLib.Sym.separableSpace_succ_iff`: first/second countability and separability on `Sym α n`.
- `PaperLib.Sym.instPreconnectedSpace`, `PaperLib.Sym.preconnectedSpace_succ_iff`, `PaperLib.Sym.instConnectedSpaceZero`, `PaperLib.Sym.instConnectedSpace`, `PaperLib.Sym.connectedSpace_succ_iff`, `PaperLib.Sym.instPathConnectedSpaceZero`, `PaperLib.Sym.instPathConnectedSpace`, `PaperLib.Sym.instLocallyPathConnectedSpace`: connectedness and path-connectedness invariants on `Sym α n`.
- `PaperLib.Sym.bottleneckDist`, `PaperLib.Sym.bottleneckDist_def`, `PaperLib.Sym.bottleneckDist_ofFn`, `PaperLib.Sym.bottleneckDist_nonneg`, `PaperLib.Sym.bottleneckDist_ofFn_le_dist`, `PaperLib.Sym.bottleneckDist_self`, `PaperLib.Sym.bottleneckDist_comm`, `PaperLib.Sym.bottleneckDist_triangle`, `PaperLib.Sym.bottleneckDist_eq_zero_iff`, `PaperLib.Sym.ofFn_image_ball`, `PaperLib.Sym.pseudoMetricSpace`, `PaperLib.Sym.pseudoMetricSpace_dist`, `PaperLib.Sym.pseudoMetricSpace_toTopologicalSpace`, `PaperLib.Sym.metricSpace`, `PaperLib.Sym.metricSpace_dist`, `PaperLib.Sym.metricSpace_toPseudoMetricSpace`, `PaperLib.Sym.instPseudoMetrizableSpace`, `PaperLib.Sym.pseudoMetrizableSpace_succ_iff`, `PaperLib.Sym.instMetrizableSpace`, `PaperLib.Sym.metrizableSpace_succ_iff`: symmetric bottleneck distance, compatible pseudometric/metric structures, and metrizability equivalences.
- `PaperLib.Sym.t0Space_and_not_t1Space_sym_two_prop`, `PaperLib.Sym.bottleneckDist_two_int_zero_three_four_one`: domain-authentic separation and metric witnesses on `Prop` (Sierpiński space) and `ℤ`.

**Literature-linked results**

- *theorem, close match* — Symmetric `ℓ^∞` bottleneck distance `PaperLib.Sym.bottleneckDist` and induced `PaperLib.Sym.pseudoMetricSpace` / `PaperLib.Sym.metricSpace` structures on `Sym α n`. (3 declarations; Dold & Thom 1958; Engelking 1989; Bourbaki 1966)
- *theorem, close match* — Sharp positive-degree equivalences `Sym α (n + 1) ↔ α` for discreteness, `T₀`, `T₁`, `T₂`, regularity, `T₃`, compactness, local compactness, first/second countability, separability, connectedness, and metrizability via `bottleneckDist`. (31 declarations; Dold & Thom 1958; Macdonald 1962; Engelking 1989; Bourbaki 1966)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Munkres 2000, *Topology*; [Dold & Thom 1958](https://doi.org/10.2307/1970005), *Quasifaserungen und Unendliche Symmetrische Produkte*; [Macdonald 1962](https://doi.org/10.1017/s0305004100040573), *The Poincare Polynomial of a Symmetric Product*


### Topology of the Symmetric Square and Its Bridge Homeomorphism

`PaperLib.Topology.Constructions.Sym.Sym2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/Sym/Sym2.lean) · 63 public theorems · 2 definitions · 786 lines

For a topological space `α`, the symmetric square `Sym2 α = Quot (Sym2.Rel α)` carries the quotient topology (`instTopologicalSpaceQuot`) coinduced along the unordered-pair projection `fun p : α × α ↦ s(p.1, p.2)` from the product topology on `α × α`.

**Main declarations**

- `PaperLib.Sym2.preimage_image_mk`, `PaperLib.Sym2.preimage_image_mk_eq_union_image_swap`, `PaperLib.Sym2.preimage_mk_singleton`: swap-saturation and two-point fibre formulas for `fun p : α × α ↦ s(p.1, p.2)`.
- `PaperLib.Sym2.continuous_mk`, `PaperLib.Continuous.sym2Mk`, `PaperLib.Sym2.isQuotientMap_mk`, `PaperLib.Sym2.continuous_iff_comp_mk`, `PaperLib.Sym2.continuous_lift`, `PaperLib.Sym2.isOpenMap_mk`, `PaperLib.Sym2.isClosedMap_mk`, `PaperLib.Sym2.isOpenQuotientMap_mk`, `PaperLib.Sym2.isProperMap_mk`: quotient-map and properness API for the symmetric square projection.
- `PaperLib.Sym2.equivSymHomeomorph`, `PaperLib.Sym2.equivSymHomeomorph_mk`, `PaperLib.Sym2.equivSymHomeomorph_symm_ofFn`, `PaperLib.Sym2.mem_equivSymHomeomorph`, `PaperLib.Sym2.equivSymHomeomorph_map`, `PaperLib.Sym2.equivSymHomeomorph_diag`, `PaperLib.Sym2.homeomorphCongr`, `PaperLib.Sym2.equivSymHomeomorph_homeomorphCongr`: canonical homeomorphism `Sym2 α ≃ₜ Sym α 2`, functorial homeomorphism `Sym2 α ≃ₜ Sym2 β`, and naturality identities.
- `PaperLib.Sym2.continuous_map`, `PaperLib.Sym2.continuous_map_iff`, `PaperLib.Sym2.isOpenMap_map`, `PaperLib.Sym2.isOpenMap_map_iff`, `PaperLib.Sym2.isInducing_map`, `PaperLib.Sym2.isInducing_map_iff`, `PaperLib.Sym2.isEmbedding_map`, `PaperLib.Sym2.isEmbedding_map_iff`, `PaperLib.Sym2.isOpenEmbedding_map`, `PaperLib.Sym2.isOpenEmbedding_map_iff`, `PaperLib.Sym2.isClosedEmbedding_map`, `PaperLib.Sym2.isClosedEmbedding_map_iff`, `PaperLib.Sym2.isProperMap_map`, `PaperLib.Sym2.isProperMap_map_iff`: preservation and reflection of topological morphism classes by `Sym2.map`.
- `PaperLib.Sym2.continuous_diag`, `PaperLib.Sym2.isInducing_diag`, `PaperLib.Sym2.isEmbedding_diag`, `PaperLib.Sym2.isClosedEmbedding_diag`, `PaperLib.Sym2.isProperMap_diag`, `PaperLib.Sym2.isClosed_range_diag_iff`, `PaperLib.Sym2.isClosed_setOf_isDiag_iff`, `PaperLib.Sym2.isClosedEmbedding_diag_iff`: topological properties of `Sym2.diag` and Hausdorff characterizations of the diagonal locus.
- `PaperLib.Sym2.isOpen_setOf_exists_mem`, `PaperLib.Sym2.isClosed_setOf_exists_mem`, `PaperLib.Sym2.isOpen_setOf_mem_and_mem`, `PaperLib.Sym2.isClosed_setOf_mem_and_mem`, `PaperLib.Sym2.closure_setOf_crosses_subset`, `PaperLib.Sym2.isOpen_setOf_crosses`, `PaperLib.Sym2.isClosed_setOf_crosses`, `PaperLib.Sym2.isClopen_setOf_crosses`: unilateral/bilateral incidence loci and cut-crossing loci.
- `PaperLib.Sym2.instCompactSpace`, `PaperLib.Sym2.compactSpace_iff`, `PaperLib.Sym2.instDiscreteTopology`, `PaperLib.Sym2.discreteTopology_iff`, `PaperLib.Sym2.instT1Space`, `PaperLib.Sym2.t1Space_iff`, `PaperLib.Sym2.instT2Space`, `PaperLib.Sym2.t2Space_iff`, `PaperLib.Sym2.instConnectedSpace`, `PaperLib.Sym2.connectedSpace_iff`, `PaperLib.Sym2.instSeparableSpace`, `PaperLib.Sym2.separableSpace_iff`, `PaperLib.Sym2.instPathConnectedSpace`: topological invariants on `Sym2 α`.
- `PaperLib.Sym2.exists_crosses_iio_rat_closure_not_crosses`: domain-authentic witness on `ℚ` exhibiting crossing and non-crossing pairs for `Set.Iio (0 : ℚ)` and strict non-closedness of the cut-crossing locus when the cut is not clopen.

**Literature-linked results**

- *theorem, exact match* — Natural bridge homeomorphism `PaperLib.Sym2.equivSymHomeomorph : Sym2 α ≃ₜ Sym α 2` and functorial congruence `PaperLib.Sym2.homeomorphCongr`. (2 declarations; Dold & Thom 1958; Bourbaki 1966; Engelking 1989)
- *theorem, close match* — Open, closed, and Bourbaki-proper quotient properties of `α × α → Sym2 α`, Hausdorff characterization via closedness of the diagonal `Sym2.diag`, functoriality of `Sym2.map`, crossing-locus topology, and `Sym2 α ↔ α` point-set equivalences. (63 declarations; Dold & Thom 1958; Macdonald 1962; Bourbaki 1966; Engelking 1989)

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Dold & Thom 1958](https://doi.org/10.2307/1970005), *Quasifaserungen und Unendliche Symmetrische Produkte*; [Macdonald 1962](https://doi.org/10.1017/s0305004100040573), *The Poincare Polynomial of a Symmetric Product*


### Borsuk–Ulam Coordinate-Set Quotients, Factorization Thresholds, and Properness

`PaperLib.Topology.Constructions.SymmetricQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/SymmetricQuotient.lean) · 70 public theorems · 12 definitions · 1,147 lines

This module develops the `n`-th Borsuk–Ulam symmetric quotient (coordinate-set quotient) `PaperLib.SymmetricQuotient n X` ($F_n(X)$), which identifies `n`-tuples in `Fin n → X` sharing the same underlying coordinate set `Set.range y = Set.range x` (forgetting both order and multiplicity), building on `PaperLib.Topology.Constructions.PermutationDescent`, `PaperLib.Topology.Constructions.Sym.Basic`, and `PaperLib.Topology.Maps.Proper`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.SymmetricQuotient.setoid`, `PaperLib.SymmetricQuotient`, `PaperLib.SymmetricQuotient.mk`, `PaperLib.SymmetricQuotient.lift`, `PaperLib.SymmetricQuotient.map`, `PaperLib.SymmetricQuotient.mapEquiv`, `PaperLib.SymmetricQuotient.mapHomeomorph`, `PaperLib.SymmetricQuotient.zeroHomeomorph`, `PaperLib.SymmetricQuotient.oneHomeomorph`: the Borsuk–Ulam coordinate-set quotient $F_n(X)$, universal descent, functoriality, quotient topology, and low-degree homeomorphisms. Unlike `PaperLib.DoubleAlong.mapHomeomorph` (which acts on topological doubles `DoubleAlong A` glued along a distinguished subset `A ⊆ X` with `e '' A = B`), `PaperLib.SymmetricQuotient.mapHomeomorph` is the unconstrained degree-`n` coordinate-set quotient functoriality for any homeomorphism `e : X ≃ₜ Y`.
- `PaperLib.Sym.toSymmetricQuotient`, `PaperLib.Sym.equivSymmetricQuotientOfLeTwo`, `PaperLib.Sym.homeomorphSymmetricQuotientOfLeTwo`: canonical factorization through `Sym X n` and the `n ≤ 2` equivalence/homeomorphism identifications.

**Main results**

- `PaperLib.SymmetricQuotient.setoid_r_iff`, `PaperLib.SymmetricQuotient.mk_def`, `PaperLib.SymmetricQuotient.mk_surjective`, `PaperLib.SymmetricQuotient.ind`, `PaperLib.SymmetricQuotient.mk_eq_mk_iff`, `PaperLib.SymmetricQuotient.mk_comp_perm`, `PaperLib.SymmetricQuotient.lift_def`, `PaperLib.SymmetricQuotient.lift_mk`, `PaperLib.SymmetricQuotient.lift_unique`, `PaperLib.SymmetricQuotient.map_def`, `PaperLib.SymmetricQuotient.map_mk`, `PaperLib.SymmetricQuotient.map_unique`, `PaperLib.SymmetricQuotient.map_id`, `PaperLib.SymmetricQuotient.map_comp`, `PaperLib.SymmetricQuotient.mapEquiv_apply`, `PaperLib.SymmetricQuotient.mapHomeomorph_apply`: quotient-setoid, universal descent, and functoriality laws.
- `PaperLib.Sym.permSetoid_le_symmetricQuotient_setoid`, `PaperLib.Sym.ofFn_eq_ofFn_of_range_eq_of_le_two`, `PaperLib.Sym.bijective_toSymmetricQuotient_of_le_two`, `PaperLib.Sym.bijective_toSymmetricQuotient_iff`, `PaperLib.SymmetricQuotient.map_toSymmetricQuotient`, `PaperLib.SymmetricQuotient.mapHomeomorph_homeomorphSymmetricQuotientOfLeTwo`, `PaperLib.SymmetricQuotient.oneHomeomorph_mapHomeomorph`: sharp `n ≤ 2` bijectivity threshold and naturality laws.
- `PaperLib.SymmetricQuotient.continuous_mk`, `PaperLib.SymmetricQuotient.isQuotientMap_mk`, `PaperLib.SymmetricQuotient.continuous_lift`, `PaperLib.SymmetricQuotient.continuous_map`, `PaperLib.Sym.continuous_toSymmetricQuotient`, `PaperLib.Sym.isQuotientMap_toSymmetricQuotient`: quotient topology and continuity properties.
- `PaperLib.SymmetricQuotient.finite_preimage_mk_singleton`, `PaperLib.SymmetricQuotient.preimage_mk_image_mk`, `PaperLib.SymmetricQuotient.isClosedMap_mk`, `PaperLib.SymmetricQuotient.isProperMap_mk`, `PaperLib.Sym.isProperMap_toSymmetricQuotient`, `PaperLib.Sym.isClosedMap_toSymmetricQuotient`, `PaperLib.SymmetricQuotient.isCompact_iff_isCompact_preimage`, `PaperLib.SymmetricQuotient.metrizableSpace`: endomorphism saturation, Bourbaki properness, and separation/compactness/metrizability inheritance.
- `PaperLib.SymmetricQuotient.not_isOpenMap_mk_three_real`, `PaperLib.Sym.not_isOpenMap_toSymmetricQuotient_three_real`, `PaperLib.SymmetricQuotient.mk_rat_three_multiplicity_collapse`, `PaperLib.SymmetricQuotient.mk_rat_two_ne`: non-openness in degree `3` over `ℝ` and rational multiplicity-collapse and separation results.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*


### Mod-2 Truncated Symmetric Powers (`PaperLib.Topology.Constructions.TruncatedSym.Basic`)

`PaperLib.Topology.Constructions.TruncatedSym.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/TruncatedSym/Basic.lean) · 83 public theorems · 26 definitions · 972 lines

Unpointed and pointed mod-2 truncated symmetric powers `PaperLib.TruncatedSym α m` and `PaperLib.PointedTruncatedSym α a₀ m`.

**Main declarations**

- `PaperLib.modTwoTupleCycle`, `PaperLib.pointedModTwoTupleCycle`, support/sum bounds, permutation invariance, pair cancellation, pushforward, `PaperLib.modTwoTupleCycle_eq_iff_pointedModTwoTupleCycle_eq_of_even`.
- `PaperLib.TruncatedSym`, `PaperLib.PointedTruncatedSym`, `PaperLib.TruncatedSym.mk`, `PaperLib.PointedTruncatedSym.base`, `PaperLib.TruncatedSym.toFinsupp`, `PaperLib.TruncatedSym.support`, `PaperLib.TruncatedSym.isQuotientMap_mk`, `PaperLib.TruncatedSym.equivFinset`, `PaperLib.TruncatedSym.map`, `PaperLib.TruncatedSym.continuous_map`, `PaperLib.TruncatedSym.homeomorphCongr`, `PaperLib.TruncatedSym.instCompactSpace`, `PaperLib.TruncatedSym.isClosedMap_mk`, `PaperLib.isClosed_ker_modTwoTupleCycle`, `PaperLib.isClosed_ker_pointedModTwoTupleCycle`, `PaperLib.TruncatedSym.instT2Space`, `PaperLib.PointedTruncatedSym.instT2Space`.
- `PaperLib.TruncatedSym.evenHomeomorphPointed`, `PaperLib.TruncatedSym.zeroHomeomorph`, `PaperLib.TruncatedSym.oneHomeomorph`, `PaperLib.TruncatedSym.homotopyMap`, `PaperLib.TruncatedSym.instContractibleSpace`, `PaperLib.TruncatedSym.strongDeformationRetract_singleton`, `PaperLib.PointedTruncatedSym.strongDeformationRetract_base`, `PaperLib.PointedTruncatedSym.contractibleSpace_of_homotopyRel`, `PaperLib.TruncatedSym.unitInterval_strongDeformationRetract`, `PaperLib.PointedTruncatedSym.unitInterval_strongDeformationRetract`.

**Literature-linked results**

- *theorem, exact match* — Defines unpointed and pointed mod-2 truncated symmetric powers (symmetric products modulo double-point cancellation) and canonical homeomorphisms in degree 1 and even degrees. (11 declarations; Bödigheimer, Cohen & Milgram 1993; Borsuk & Ulam 1931)
- *theorem, exact match* — Proves compactness and contractibility (via strong deformation retraction) of mod-2 truncated symmetric powers of contractible spaces and the unit interval. (6 declarations; Bödigheimer, Cohen & Milgram 1993; Borsuk & Ulam 1931)

**Sources**: [Bödigheimer, Cohen & Milgram 1993](https://doi.org/10.1007/bf02572399), *Truncated symmetric products and configuration spaces*; [Borsuk & Ulam 1931](https://doi.org/10.1090/s0002-9904-1931-05290-3), *On symmetric products of topological spaces*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Mostovoy's Circle Theorem and Projective Wedge Cohomology Vanishing

`PaperLib.Topology.Constructions.TruncatedSym.Circle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/TruncatedSym/Circle.lean) · 17 public theorems · 14 definitions · 1,019 lines

Module `PaperLib.Topology.Constructions.TruncatedSym.Circle`: Mostovoy's homeomorphism identifying `PaperLib.PointedTruncatedSym Circle 1 m` with `TauCeti.RealProjectiveSpace m`, plus high-degree mod-2 singular cohomology vanishing for wedge sums of real projective spaces and contractible spaces.

**Main declarations**

- `PaperLib.signedStepUnitMoment`, `PaperLib.PointedTruncatedSym.addCircleHomeomorphRealProjectiveSpace`, `PaperLib.PointedTruncatedSym.circleHomeomorphRealProjectiveSpace`, `PaperLib.TruncatedSym.addCircleEvenHomeomorphRealProjectiveSpace`, `PaperLib.TruncatedSym.circleEvenHomeomorphRealProjectiveSpace`: Mostovoy's theorem for pointed circles and even-degree unpointed circles, with `@[simp]`/`_def` evaluation APIs.
- `PaperLib.RealProjectiveSpace.exists_open_homotopyRel_singleton`, `PaperLib.WedgeSum.isZero_singularCohomology_projective_or_contractible`, `PaperLib.WedgeSum.isZero_singularCohomology_projective_or_contractible_zmod2`: local strong deformation contractibility of $\mathbb{R}\mathrm{P}^n$ and mod-2 cohomology vanishing above the maximal projective dimension on wedge sums of projective and contractible spaces.
- `PaperLib.PointedTruncatedSym.nontrivial_circle_one`, `PaperLib.TruncatedSym.nontrivial_circle_two`, `PaperLib.WedgeSum.nontrivial_singularCohomology_zmod2_wedge_realProjectiveSpace`: non-vacuity and degree-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Constructs the homeomorphisms identifying pointed and even-degree mod-2 truncated symmetric powers of S¹ with real projective space ℝP^m via normalized signed-step moments. (5 declarations; Bödigheimer, Cohen & Milgram 1993; Tuffley 2002; Borsuk & Ulam 1931)
- *theorem, close match* — Proves high-degree mod-2 singular cohomology vanishing and low-degree nontriviality for wedges of real projective spaces and contractible spaces. (4 declarations; Hatcher 2002; Bödigheimer, Cohen & Milgram 1993; Tuffley 2002)

**Sources**: [Bödigheimer, Cohen & Milgram 1993](https://doi.org/10.1007/bf02572399), *Truncated symmetric products and configuration spaces*; [Tuffley 2002](https://doi.org/10.2140/agt.2002.2.1119), *Finite subset spaces of S¹*; [Borsuk & Ulam 1931](https://doi.org/10.1090/s0002-9904-1931-05290-3), *On symmetric products of topological spaces*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Signed-Step Polynomial Moment Map (`PaperLib.Topology.Constructions.TruncatedSym.MomentMap`)

`PaperLib.Topology.Constructions.TruncatedSym.MomentMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Constructions/TruncatedSym/MomentMap.lean) · 22 public theorems · 5 definitions · 930 lines

Signed-step polynomial moment map on `ℝ^m` and its exact mod-2 interior cycle injectivity characterization on `(-1, 1)`.

**Main declarations**

- `PaperLib.signedStep`, `PaperLib.signedStepProfile`, `PaperLib.signedStepMoment`: signed step function, product sign profile, and polynomial moment map `u ↦ (∫_{-1}^1 σᵤ(t) t^j dt)_{j=0}^m` into `EuclideanSpace ℝ (Fin (m + 1))`.
- `PaperLib.intervalIntegrable_signedStepProfile_mul`, `PaperLib.signedStepMoment_ne_zero`, `PaperLib.abs_signedStepMoment_sub_le`, `PaperLib.continuous_signedStepMoment`: integrability, nonvanishing, coordinatewise Lipschitz bound, and continuity of `PaperLib.signedStepMoment`.
- `PaperLib.signedStepMoment_collinear_iff_filter_modTwoTupleCycle_eq`, `PaperLib.signedStepMoment_eq_or_neg_iff_filter_modTwoTupleCycle_eq`, `PaperLib.signedStepMoment_unit_eq_or_neg_iff_filter_modTwoTupleCycle_eq`: collinearity, sign-ambiguity, and unit-sphere characterizations of interior mod-2 tuple cycles on `(-1, 1)`.

**Literature-linked results**

- *theorem, close match* — Defines the signed-step function, profile, and polynomial moment map on ℝ^m for parametrizing mod-2 cycles on the interval. (3 declarations; Bödigheimer, Cohen & Milgram 1993; Borsuk & Ulam 1931)
- *theorem, close match* — Proves nonvanishing, continuity, and exact collinearity/antipodal injectivity of the signed-step moment map modulo interior mod-2 cycle equality. (5 declarations; Bödigheimer, Cohen & Milgram 1993; Borsuk & Ulam 1931)

**Sources**: [Bödigheimer, Cohen & Milgram 1993](https://doi.org/10.1007/bf02572399), *Truncated symmetric products and configuration spaces*; [Borsuk & Ulam 1931](https://doi.org/10.1090/s0002-9904-1931-05290-3), *On symmetric products of topological spaces*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


