# Universal Cover

Area `PaperLib.AlgebraicTopology.UniversalCover` of DeepMind's PaperLib: 8 modules, 411 public theorems, 118 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ComponentStabilizer` | 36 | Deck Actions on Preimage Components, Component Stabilizers, and Cyclic Index Uniqueness |
| `Functoriality` | 92 | Covariant Functoriality, Homotopy Lifting, and Simply Connected Trivialization |
| `GaloisCover` | 101 | Galois Covers and Their Galois Groups |
| `Homotopy` | 89 | Higher Homotopy Groups, Deck Equivariance, and Projective and Lens Spaces |
| `Pathologies` | 9 | Covering-Space Pathology: Non-Composition of Covering Maps |
| `PuncturedSphere` | 42 | Finitely Punctured Riemann Spheres and Contractibility of Their Universal Covers |
| `ShrinkingWedgeCover` | 25 | The Shrinking Wedge of Circles and Its Unwrapped Covering Space |
| `WarsawCircle` | 17 | The Warsaw Circle and Failure of Covering-Space Lifting |

### Deck Actions on Preimage Components, Component Stabilizers, and Cyclic Index Uniqueness

`PaperLib.AlgebraicTopology.UniversalCover.ComponentStabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/UniversalCover/ComponentStabilizer.lean) · 36 public theorems · 4 definitions · 697 lines

This module develops reusable covering-space infrastructure connecting the deck transformation group `deck p` of a covering map `p : E → B` to the path components `ZerothHomotopy (p ⁻¹' A)` and connected components `ConnectedComponents (p ⁻¹' A)` of the preimage of a subspace `A : Set B`, together with cyclic subgroup index uniqueness for `ZMod`:

1. **Deck action on preimages and components (`\label{def:uc-preimage-deck-action}`, `\label{prop:uc-preimage-deck-transitivity}`)**: every deck transformation `φ : deck p` restricts to a homeomorphism `TauCeti.Deck.preimageHomeomorph A φ : (p ⁻¹' A) ≃ₜ (p ⁻¹' A)` and induces compatible continuous actions on `p ⁻¹' A`, `ZerothHomotopy (p ⁻¹' A)`, and `ConnectedComponents (p ⁻¹' A)`. When `p` is a regular covering map and `A` is path-connected, `deck p` acts transitively on both `ZerothHomotopy (p ⁻¹' A)` and `ConnectedComponents (p ⁻¹' A)`. When `A` is locally path-connected, the covering restriction `A.restrictPreimage p : p ⁻¹' A → A` forces `p ⁻¹' A` to be locally path-connected, yielding a canonical `deck p`-equivariant bijection `ConnectedComponents (p ⁻¹' A) ≃ ZerothHomotopy (p ⁻¹' A)`.
2. **Path-lifting component stabilizer and index formulas (`\label{thm:uc-component-stabilizer}`, `\label{cor:uc-component-card-index}`)**: for a regular covering map `p : E → B` with simply connected total space `E`, `a₀ : A`, and `e₀ : p ⁻¹' {a₀.1}`, the stabilizer in `deck p` of the path component `ZerothHomotopy.mk ⟨e₀.1, ...⟩` consists precisely of the deck transformations corresponding under `hreg.fundamentalGroupEquiv hp e₀` to the image of `π₁(A, a₀) → π₁(B, a₀.1)` (and in the commutative case equals the mapped range subgroup under `hreg.fundamentalGroupDeckEquiv hp e₀ hcomm`). By orbit-stabilizer and transitivity, `Nat.card (ZerothHomotopy (p ⁻¹' A))` equals both the stabilizer index in `deck p` and the subgroup index of `range (π₁(A, a₀) → π₁(B, a₀.1))` in `π₁(B, a₀.1)`; under `[LocallyPathConnectedSpace A]` the same holds for `ConnectedComponents (p ⁻¹' A)`.
3. **Abelian Hurewicz specialization (`\label{cor:uc-component-card-hurewicz}`)**: when `deck p` is commutative and both `A` and `B` are path-connected (`E B : Type`), the component count equals the index of the image of `H₁(A; ℤ) → H₁(B; ℤ)` inside `H₁(B; ℤ)` via the degree-one Hurewicz isomorphism `TauCeti.HurewiczOne.hurewiczHomologyAddEquiv`.
4. **Cyclic subgroup index uniqueness and witnesses (`\label{prop:uc-zmod-index-uniqueness}`)**: re-uses Mathlib's `IsCyclic.subgroup_eq_iff_index_eq` / `IsAddCyclic.addSubgroup_eq_iff_index_eq` and records the `ZMod` specialization `ZMod.addSubgroup_eq_iff_index_eq`, together with nontrivial covering, finite cyclic (`ZMod 6`), and non-cyclic sharpness (`ZMod 2 × ZMod 2`) witnesses.

**Main declarations**

- `TauCeti.Deck.preimageHomeomorph`, `TauCeti.Deck.preimageHomeomorphHom`, `TauCeti.Deck.preimageSubMulAction`, `TauCeti.Deck.instPreimageMulAction`, `TauCeti.Deck.instPreimageContinuousConstSMul`
- `ZerothHomotopy.instMulActionOfContinuousConstSMul`, `TauCeti.Deck.instZerothHomotopyPreimageMulAction`, `TauCeti.Deck.instConnectedComponentsPreimageMulAction`
- `TauCeti.Deck.IsRegular.zerothHomotopy_preimage_isPretransitive`, `TauCeti.Deck.IsRegular.connectedComponents_preimage_isPretransitive`, `TauCeti.Deck.locallyPathConnectedSpace_preimage`, `TauCeti.Deck.connectedComponentsPreimageEquivZerothHomotopy`, `TauCeti.Deck.connectedComponentsPreimageEquivZerothHomotopy_smul`
- `TauCeti.Deck.IsRegular.mem_stabilizer_zerothHomotopy_iff`, `TauCeti.Deck.IsRegular.stabilizer_zerothHomotopy_eq_image_fundamentalGroup`, `TauCeti.Deck.IsRegular.stabilizer_zerothHomotopy_eq_map_range`, `TauCeti.Deck.IsRegular.stabilizer_connectedComponents_eq_stabilizer_zerothHomotopy`, `TauCeti.Deck.IsRegular.natCard_zerothHomotopy_eq_index_stabilizer`, `TauCeti.Deck.IsRegular.natCard_zerothHomotopy_eq_index`, `TauCeti.Deck.IsRegular.natCard_connectedComponents_eq_index_stabilizer`, `TauCeti.Deck.IsRegular.natCard_connectedComponents_eq_index`
- `TauCeti.Deck.IsRegular.natCard_zerothHomotopy_eq_index_singularHomologyMap`, `TauCeti.Deck.IsRegular.natCard_connectedComponents_eq_index_singularHomologyMap`
- `ZMod.addSubgroup_eq_iff_index_eq`
- `TauCeti.Deck.addCircle_preimage_univ_natCard_eq_one`, `ZMod.addSubgroup_zmultiples_two_eq_of_index_two_mod_six`, `ZMod.exists_ne_addSubgroup_index_eq_prod_zmod_two`

**Literature-linked results**

- *theorem, exact match* — Deck group action by homeomorphisms on preimages p^{-1}(A) and equivariant identification of path and connected components. (4 declarations; Hatcher 2002; Bredon 1993)
- *theorem, exact match* — Pretransitivity of deck actions on preimage components of regular covers and index formula relating component counts to pi_1 / H_1 images. (5 declarations; Hatcher 2002; Bredon 1993)

**Sources**: Hatcher 2002, *Algebraic topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Covariant Functoriality, Homotopy Lifting, and Simply Connected Trivialization

`PaperLib.AlgebraicTopology.UniversalCover.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/UniversalCover/Functoriality.lean) · 92 public theorems · 17 definitions · 935 lines

This module develops covariant functoriality, equivariance, homotopy lifting, homotopy equivalence functoriality, and simply connected trivialization for the compact-open based-path space `BasedPath x₀` and the based-path universal cover `TauCeti.UniversalCover x₀`:

1. **Unconditional covariant functoriality (`\label{def:uc-induced-map}`, `\label{thm:uc-functoriality-equivariance}`)**: any continuous map `f : C(X, Y)` with `hf : f x₀ = y₀` induces continuous maps `BasedPath.mapOfEq f hf` and `UniversalCover.mapOfEq f hf` (plus reflexive specializations `BasedPath.map f` and `UniversalCover.map f`) without local connectivity assumptions. They commute with `ofBasedPath` and `proj`, preserve `basepointLift`, intertwine `fiberEquivFundamentalGroup` with `FundamentalGroup.mapOfEq` and `FundamentalGroup.map`, respect identities, composition, and homeomorphisms (`UniversalCover.homeomorphOfEq`, `UniversalCover.homeomorph`), are equivariant for left `FundamentalGroup` actions (`UniversalCover.mapOfEq_smul`, `UniversalCover.map_smul`), commute with `basepointChangeHomeomorph`, and are uniquely determined over locally path-connected, semilocally simply connected targets.
2. **Homotopy lifting, homotopy equivalences, and simply connected trivialization (`\label{thm:uc-homotopy-and-simply-connected}`)**: over locally path-connected, semilocally simply connected targets, homotopies `H : f₀.Homotopy f₁` lift uniquely to `UniversalCover.liftHomotopy H x₀` ending at `basepointChangeHomeomorph (H.evalAt x₀) ∘ map f₁`, pointed homotopies `f₀.HomotopicRel f₁ {x₀}` lift relative to `{basepointLift x₀}` (`UniversalCover.homotopicRel_mapOfEq`), and homotopy equivalences `e : X ≃ₕ Y` lift to `UniversalCover.homotopyEquiv e x₀` (and `UniversalCover.homotopyEquivOfPathConnected e x y` over path-connected spaces). Over simply connected spaces, `proj : UniversalCover x₀ → X` is bijective with inverse `UniversalCover.simplyConnectedSection x₀`, upgrading under `[LocallyPathConnectedSpace X]` to `UniversalCover.projHomeomorph x₀` and yielding `UniversalCover.simplyConnectedSpace_tfae`, witnessed on `ℝ` and `AddCircle (1 : ℝ)`.

**Main declarations**

- `BasedPath.mapOfEq`, `BasedPath.map`
- `TauCeti.UniversalCover.mapOfEq`, `TauCeti.UniversalCover.map`, `TauCeti.UniversalCover.mapOfEqFiber`, `TauCeti.UniversalCover.mapFiber`, `TauCeti.UniversalCover.homeomorphOfEq`, `TauCeti.UniversalCover.homeomorph`, `TauCeti.UniversalCover.eq_mapOfEq`, `TauCeti.UniversalCover.eq_map`, `TauCeti.UniversalCover.existsUnique_continuousMap_basepointLift_comp_proj`
- `TauCeti.UniversalCover.liftHomotopy`, `TauCeti.UniversalCover.existsUnique_continuousMap_zero_map_comp_proj`, `TauCeti.UniversalCover.homotopicRel_mapOfEq`, `TauCeti.UniversalCover.homotopicRel_map`
- `TauCeti.UniversalCover.homotopyEquiv`, `TauCeti.UniversalCover.homotopyEquivOfPathConnected`, `TauCeti.UniversalCover.nonempty_homotopyEquiv`
- `TauCeti.UniversalCover.simplyConnectedSection`, `TauCeti.UniversalCover.proj_bijective`, `TauCeti.UniversalCover.projHomeomorph`, `TauCeti.UniversalCover.simplyConnectedSpace_tfae`, `TauCeti.UniversalCover.proj_bijective_real_zero`, `TauCeti.UniversalCover.not_injective_proj_addCircle_zero`

**Literature-linked results**

- *theorem, exact match* — Functorial induced maps, homotopy lifts, homotopy equivalences of universal covers, and section homeomorphism when pi_1 = 1. (6 declarations; Hatcher 2002; May 1999)
- *theorem, exact match* — Uniqueness of homotopy lifts and TFAE characterization of simple connectivity via universal cover projection bijectivity/homeomorphism. (4 declarations; Hatcher 2002; May 1999)

**Sources**: Hatcher 2002, *Algebraic topology*; [May 1999](https://openalex.org/W2129539457), *A Concise Course in Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Galois Covers and Their Galois Groups

`PaperLib.AlgebraicTopology.UniversalCover.GaloisCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/UniversalCover/GaloisCover.lean) · 101 public theorems · 36 definitions · 1,404 lines

This module develops the theory of **Galois covers** (regular connected covering spaces) and their Galois (deck transformation) groups over a topological space `X`, built directly on top of the universal cover and deck transformation API in `TauCeti.AlgebraicTopology.UniversalCover`.

**Main definitions**

- `AlgebraicTopology.IsGaloisCover`: predicate asserting that a map `p : E → X` is a Galois cover, meaning `E` is connected, `p` is a covering map, and `p` is regular (surjective with deck transformations acting transitively on every fiber).
- `AlgebraicTopology.GaloisCover`: a bundled Galois cover over a base space `X`, together with its carrier `AlgebraicTopology.GaloisCover.Carrier` and Galois group `AlgebraicTopology.GaloisCover.galoisGroup`.
- `AlgebraicTopology.GaloisCover.Equiv`, `AlgebraicTopology.GaloisCover.setoid`, `AlgebraicTopology.GaloisCover.IsoClass`: equivalences of Galois covers over `X`, the induced equivalence relation, and isomorphism classes of Galois covers.
- `AlgebraicTopology.GaloisCover.trivial`, `AlgebraicTopology.GaloisCover.universal`: the trivial and universal Galois covers.
- `AlgebraicTopology.GaloisCover.ofNormalSubgroup`, `AlgebraicTopology.GaloisCover.ofHom`: the Galois cover associated to a normal subgroup `K ◁ π₁(X, x₀)` and to the kernel of a group homomorphism `φ : π₁(X, x₀) →* G`.

**Main results**

- `AlgebraicTopology.GaloisCover.Equiv.galoisGroupMulEquiv`: an equivalence of Galois covers induces an isomorphism of their Galois groups, functorially in `refl`, `symm`, and `trans`.
- `AlgebraicTopology.GaloisCover.universalGaloisGroupMulEquiv`: the Galois group of the universal cover is isomorphic to `π₁(X, x₀)`.
- `AlgebraicTopology.GaloisCover.ofNormalSubgroupGaloisGroupMulEquiv`: the Galois group of the cover attached to a normal subgroup `K ◁ π₁(X, x₀)` is isomorphic to `π₁(X, x₀) ⧸ K`.
- `AlgebraicTopology.GaloisCover.ofHomGaloisGroupMulEquiv`: the Galois group of the cover attached to `φ : π₁(X, x₀) →* G` is isomorphic to `φ.range`.
- `AlgebraicTopology.GaloisCover.isoClassEquivNormalSubgroup`: the Galois correspondence identifying isomorphism classes of Galois covers of `X` with normal subgroups of `π₁(X, x₀)`.
- `AlgebraicTopology.GaloisCover.nonempty_equiv_trivial_of_simplyConnectedSpace`: over a locally path-connected simply connected space, every Galois cover is equivalent to the trivial cover.
- Concrete witnesses over `ℝ` and `Circle` showing trivial, infinite nontrivial (`≃* ℤ`), and inequivalent Galois covers.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Bundled Galois covers over X, universal cover instance, quotient cover from normal subgroup N &lt;= pi_1, and classification bijection. (6 declarations; Hatcher 2002; Massey 1991)
- *theorem, exact match* — Normality criterion for regular covering spaces and Galois correspondence between isomorphism classes of Galois covers and normal subgroups of pi_1(X). (4 declarations; Hatcher 2002; Massey 1991)

**Sources**: Hatcher 2002, *Algebraic topology*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Higher Homotopy Groups, Deck Equivariance, and Projective and Lens Spaces

`PaperLib.AlgebraicTopology.UniversalCover.Homotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/UniversalCover/Homotopy.lean) · 89 public theorems · 23 definitions · 1,237 lines

Higher homotopy group isomorphisms induced by $p_{x_0} \colon \widetilde{X}_{x_0} \to X$ over locally path-connected, semilocally simply connected spaces, the left action of $\pi_1(X, x_0)$ on $\pi_N(\widetilde{X}_{x_0}, \tilde{x}_0)$ via deck homeomorphisms and path transport along the unique homotopy class joining $g \bullet \tilde{x}_0$ to $\tilde{x}_0$, $\pi_1(X, x_0)$-equivariance of $(p_{x_0})_*$, weak homotopy equivalence and Whitehead contractibility criteria for $\widetilde{X}_{x_0}$, the canonical pointed homeomorphism identifying any simply connected, locally path-connected covering space with $\widetilde{X}_{p(e_0)}$, and the universal covers and higher homotopy groups of real projective spaces $\mathbb{RP}^n$ and lens spaces $L(m; \ell_0, \dots, \ell_k)$.

**Main declarations**

- Universal-cover higher homotopy (`TauCeti.UniversalCover`): `homotopyGroupMulEquiv`, `homotopyGroupPiMulEquiv`, `homotopyGroupBasepointMulEquiv`, `homotopyGroupPiBasepointMulEquiv`, `subsingleton_piOne`, `piOne_eq_one`.
- Deck homeomorphisms, basepoint transport, and equivariance (`TauCeti.UniversalCover`): `deckHomeomorph`, `deckBasepointPathClass`, `subsingleton_pathHomotopicQuotient_deckBasepoint`, `pathHomotopicQuotient_eq_deckBasepointPathClass`, `fromPath_map_proj_eq`, `map_proj_homotopyGroupTransport`, `map_proj_homotopyGroupTransport_eq_smul`, `deckHomotopyAct`, `deckHomotopyMulAut`, `map_proj_deckHomotopyAct`, `homotopyGroupBasepointMulEquiv_deckHomotopyAct`, `homotopyGroupPiBasepointMulEquiv_deckHomotopyAct`.
- Weak homotopy equivalence and CW contractibility (`TauCeti.UniversalCover`): `isWeakHomotopyEquivalence_proj_iff`, `projHomotopyEquiv`, `isAspherical_iff_contractibleSpace`, `exists_nontrivial_cwComplex_contractible_universalCover`, `exists_nontrivial_cwComplex_not_contractible_universalCover`.
- Simply connected cover identification (`TauCeti.UniversalCover`): `homeomorphOfSimplyConnected`, `eq_homeomorphOfSimplyConnected`.
- Real projective spaces (`TauCeti.RealProjectiveSpace`): `instStronglyLocallyContractibleSpace`, `instLocallyPathConnectedSpace`, `instSemilocallySimplyConnectedSpace`, `sphereHomeomorphUniversalCover`, `eq_sphereHomeomorphUniversalCover`, `mkHomotopyGroupMulEquiv`, `mkPiMulEquiv`, `isAspherical_zero`, `isAspherical_one`, `subsingleton_pi_of_le_one`, `subsingleton_pi_of_lt`, `piSuccAddEquiv`, `nontrivial_piSucc`, `not_isAspherical_succ`, `not_isAspherical_of_two_le`, `isAspherical_iff`, `piThreeTwoAddEquiv`, `piFourThreeMulEquiv`.
- Lens spaces (`TauCeti.LensSpace`): `instStronglyLocallyContractibleSpace`, `instLocallyPathConnectedSpace`, `instSemilocallySimplyConnectedSpace`, `sphereHomeomorphUniversalCover`, `eq_sphereHomeomorphUniversalCover`, `mkHomotopyGroupMulEquiv`, `mkPiMulEquiv`, `isAspherical_zero`, `subsingleton_pi_zero`, `subsingleton_pi_of_lt`, `piSuccTopAddEquiv`, `piTopAddEquiv`, `nontrivial_piTop`, `not_isAspherical_of_one_le`, `isAspherical_iff`, `subsingleton_piTwo_dimThree`, `piThreeDimThreeAddEquiv`.

**Literature-linked results**

- *theorem, exact match* — Higher homotopy isomorphisms pi_n(tilde{X}) ≃ pi_n(X) for n >= 2, deck-transformation pi_1-action on pi_n(tilde{X}), and S^n universal cover identifications for RP^n and lens spaces. (5 declarations; Hatcher 2002; Whitehead 1978)
- *theorem, exact match* — Simple connectivity of universal covers, pi_1-equivariance of covering projection on pi_n, asphericity-iff-contractible-universal-cover, and non-asphericity of RP^n / lens spaces. (5 declarations; Hatcher 2002; Davis & Kirk 2001)

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*


### Covering-Space Pathology: Non-Composition of Covering Maps

`PaperLib.AlgebraicTopology.UniversalCover.Pathologies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/UniversalCover/Pathologies.lean) · 9 public theorems · 9 definitions · 887 lines

This module constructs the classical counterexample showing that the composition of two covering maps need not be a covering map when the lower covering map has infinite fibers (compare Hatcher, *Algebraic Topology*, §1.3, Exercise 1.3.16, and Munkres, *Topology*, §53).

**Main declarations**

- `Pathologies.shrinkingWedgeDoubleCoverSet`, `Pathologies.shrinkingWedgeDoubleCoverSet_def`, `Pathologies.ShrinkingWedgeDoubleCover`, `Pathologies.instNontrivialShrinkingWedgeDoubleCover`, `Pathologies.shrinkingWedgeDoubleProj`, `Pathologies.shrinkingWedgeDoubleProj_def`, `Pathologies.shrinkingWedgeDoubleProj_apply`, `Pathologies.continuous_shrinkingWedgeDoubleProj`: the nontrivial $2$-sheeted cover $q \colon Y \to E$ over `ShrinkingWedgeCover`.
- `Pathologies.ncard_preimage_shrinkingWedgeDoubleProj`: every fiber of `shrinkingWedgeDoubleProj` has cardinality `2`.
- `Pathologies.isCoveringMap_shrinkingWedgeDoubleProj`: `shrinkingWedgeDoubleProj` is a covering map.
- `Pathologies.not_isCoveringMap_shrinkingWedgeProj_comp_doubleProj`: the composite `shrinkingWedgeProj ∘ shrinkingWedgeDoubleProj` fails to be a covering map.
- `Pathologies.exists_double_cover_comp_not_coveringMap`: existential summary theorem exhibiting a covering map $p \colon E \to B$ and a $2$-sheeted covering map $q \colon Y \to E$ with $\neg \mathrm{IsCoveringMap}(p \circ q)$.
- `Pathologies.isCoveringMap_fst_comp_prodMap_exp`: positive contrast witness with $2$-sheeted lower cover and $\mathbb{Z}$-sheeted upper cover whose composite is a covering map.

**Literature-linked results**

- *theorem, exact match* — Explicit double-cover tower over the shrinking wedge of circles. (2 declarations; Hatcher 2002)
- *theorem, exact match* — Proof that a composition of two covering maps can fail to be a covering map, alongside positive product covering-map criterion. (4 declarations; Hatcher 2002; Munkres 2000)

**Sources**: Hatcher 2002, *Algebraic topology*; Munkres 2000, *Topology*


### Finitely Punctured Riemann Spheres and Contractibility of Their Universal Covers

`PaperLib.AlgebraicTopology.UniversalCover.PuncturedSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/UniversalCover/PuncturedSphere.lean) · 42 public theorems · 9 definitions · 619 lines

For any topological space $X$ and subset $S \subseteq X \cup \{\infty\}$ of the one-point compactification `OnePoint X` with $\infty \in S$, removing $S$ from `OnePoint X` is canonically homeomorphic to removing $\{z \in X \mid z \in S\}$ from $X$ (`OnePoint.onePointComplHomeomorph`). On the Riemann sphere $\widehat{\mathbb{C}} = \mathrm{OnePoint}\,\mathbb{C}$, combining this affine identification with the explicit Möbius puncture-shift homeomorphism $z \mapsto (z - z_0)^{-1}$ sending any finite puncture $z_0 \in \mathbb{C}$ to $\infty$ (`OnePoint.moebiusInvSubHomeomorph`, `OnePoint.onePointPunctureToInftyHomeomorph`) reduces every nonempty finitely punctured Riemann sphere $\widehat{\mathbb{C}} \setminus S$ to a finitely punctured complex plane $\mathbb{C} \setminus S'$.

**Main declarations**

- Affine complement and Möbius normalization (`OnePoint`): `onePointComplHomeomorph`, `onePointPreimageEquivDiffInfty`, `moebiusInvSubHomeomorph`, `onePointPunctureToInftyHomeomorph`, `onePointComplHomeomorphComplexCompl`.
- Circle-wedge homotopy equivalence, $K(F, 1)$ structure, and asphericity dichotomy (`OnePoint`): `nonempty_onePoint_compl_homotopyEquiv_wedgeSum_circle`, `isEilenbergMacLaneSpaceOne_onePoint_compl_of_mem`, `nonempty_fundamentalGroup_onePoint_compl_mulEquiv_freeGroup`, `subsingleton_homotopyGroup_compl_of_finite`, `isAspherical_onePoint_compl_of_mem_infty`, `isAspherical_onePoint_compl_of_finite`, `subsingleton_homotopyGroup_onePoint_compl_of_finite`, `onePointComplexHomeomorphSphere2`, `nontrivial_homotopyGroup_two_onePoint_complex`, `not_isAspherical_onePoint_complex`, `isAspherical_onePoint_compl_iff_nonempty`.
- Strong local contractibility, universal-cover contractibility, and concrete four-punctured sphere witnesses (`OnePoint`): `instStronglyLocallyContractibleSpaceOnePointComplex`, `instLocallyPathConnectedSpaceOnePointComplex`, `instSemilocallySimplyConnectedSpaceOnePointComplex`, `contractibleSpace_universalCover_wedgeSum_circle`, `contractibleSpace_universalCover_compl_of_finite`, `contractibleSpace_of_isCoveringMap_compl_of_finite`, `contractibleSpace_universalCover_onePoint_compl_of_finite`, `contractibleSpace_of_isCoveringMap_onePoint_compl`, `not_contractibleSpace_universalCover_onePoint_complex`, `contractibleSpace_universalCover_onePoint_compl_iff_nonempty`, `isAspherical_fourPuncturedSphere`, `contractibleSpace_universalCover_fourPuncturedSphere`, `isAspherical_fourPuncturedSphere_finite`.

**Literature-linked results**

- *theorem, exact match* — Stereographic / Möbius homeomorphisms identifying S^2\S with C\S' for finite puncture sets containing infinity. (3 declarations; Forster 1981)
- *theorem, exact match* — Homotopy equivalence with wedge of circles, free fundamental group, asphericity, and contractible universal cover of any finitely punctured sphere (k >= 1). (5 declarations; Hatcher 2002; Forster 1981)

**Sources**: Hatcher 2002, *Algebraic topology*; [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### The Shrinking Wedge of Circles and Its Unwrapped Covering Space

`PaperLib.AlgebraicTopology.UniversalCover.ShrinkingWedgeCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/UniversalCover/ShrinkingWedgeCover.lean) · 25 public theorems · 8 definitions · 897 lines

This module constructs the planar shrinking wedge of circles $B = \bigcup_{n \in \mathbb{N}} C_n \subseteq \mathbb{R}^2$, where $C_n$ is the circle of center $(\frac{1}{n+1}, 0)$ and radius $\frac{1}{n+1}$, together with the covering space $p \colon E \to B$ obtained by unwrapping the outer circle $C_0$ to $\mathbb{R}$ and attaching a copy of the inner circles $\bigcup_{n \ge 1} C_n$ at every integer $k \in \mathbb{Z}$.

**Main declarations**

- `CoveringMap.shrinkingWedgeCircle`, `CoveringMap.shrinkingWedgeSet`, `CoveringMap.shrinkingWedgeInnerSet`, `CoveringMap.ShrinkingWedge`, `CoveringMap.instNontrivialShrinkingWedge`: the circles $C_n$, the nontrivial shrinking wedge $B = \bigcup_{n \in \mathbb{N}} C_n$, and the inner sub-wedge $\bigcup_{n \ge 1} C_n$.
- `CoveringMap.isClosed_iUnion_shrinkingWedgeCircle_of_subset`, `CoveringMap.isClosed_shrinkingWedgeInnerSet`: closedness of any sub-union $\bigcup_{n \in S} C_n$ and of the inner sub-wedge in $\mathbb{R}^2$.
- `CoveringMap.shrinkingWedgeCoverSet`, `CoveringMap.ShrinkingWedgeCover`, `CoveringMap.instNontrivialShrinkingWedgeCover`, `CoveringMap.shrinkingWedgeProj`: the nontrivial unwrapped covering space $E$ and its projection $p \colon E \to B$.
- `CoveringMap.isEvenlyCovered_of_sections`: helper constructing `IsEvenlyCovered` from a continuous sheet-index map and a family of continuous local sections.
- `CoveringMap.isCoveringMap_shrinkingWedgeProj`: proof that `shrinkingWedgeProj` is a covering map.
- `CoveringMap.shrinkingWedgeProj_fiber_equiv_int`, `CoveringMap.infinite_preimage_shrinkingWedgeProj`: every fiber of `shrinkingWedgeProj` is in bijection with $\mathbb{Z}$ and hence infinite.

**Literature-linked results**

- *theorem, exact match* — Planar Hawaiian earring (shrinking wedge of circles) and explicit unwrapped covering space. (3 declarations; Hatcher 2002)
- *theorem, exact match* — Verification that shrinkingWedgeProj is a covering map with countably infinite fibers. (3 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; Munkres 2000, *Topology*


### The Warsaw Circle and Failure of Covering-Space Lifting

`PaperLib.AlgebraicTopology.UniversalCover.WarsawCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/UniversalCover/WarsawCircle.lean) · 17 public theorems · 12 definitions · 777 lines

This module constructs the planar Warsaw circle $W \subseteq \mathbb{R}^2$, establishes that $W$ is compact and that collapsing the closed topologist's sine curve $S \subseteq W$ yields a space homeomorphic to $S^1$ (`TauCeti.warsawQuotientHomeomorphCircle`), and proves that the quotient map $W \to W / S \simeq S^1$ admits no continuous lift along the exponential covering map $\mathbb{R} \to S^1$, $t \mapsto e^{2\pi i t}$ (compare Hatcher, *Algebraic Topology*, §1.3, Exercise 1.3.7, and Munkres, *Topology*, §79).

**Main declarations**

- `TauCeti.warsawSineCurve`, `TauCeti.warsawLimitSegment`, `TauCeti.warsawArc`, `TauCeti.warsawCircleSet`, `TauCeti.WarsawCircle`, `TauCeti.instNontrivialWarsawCircle`: the open topologist's sine curve, its vertical limit segment, the closing polygonal arc, and the nontrivial Warsaw circle subspace of $\mathbb{R}^2$.
- `TauCeti.warsawClosedPart`, `TauCeti.warsawCollapseSetoid`: the closed topologist's sine curve inside `WarsawCircle` and the equivalence relation collapsing it to a single point.
- `TauCeti.isConnected_warsawClosedPart`: connectedness of the closed topologist's sine curve.
- `TauCeti.isCompact_warsawCircleSet`, `TauCeti.instCompactSpaceWarsawCircle`: compactness of the Warsaw circle.
- `TauCeti.warsawQuotientHomeomorphCircle`: explicit homeomorphism `Quotient warsawCollapseSetoid ≃ₜ Circle`.
- `TauCeti.warsawCircle_quotient_no_lift`, `TauCeti.warsawCircle_exists_no_lift`: non-existence of a continuous lift of the quotient map $W \to W / S \simeq S^1$ to $\mathbb{R}$ (for any homeomorphism $W / S \simeq_t S^1$, and unconditionally via `warsawQuotientHomeomorphCircle`).
- `TauCeti.unitInterval_lift_circle_exp`: positive contrast witness showing that every continuous map $I \to S^1$ on the unit interval lifts continuously to $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Planar Warsaw circle construction and quotient homeomorphism collapsing the topologist's sine closure to S^1. (3 declarations; Munkres 2000; Bredon 1993)
- *theorem, exact match* — Compactness of the Warsaw circle and counterexample showing a continuous map W -> S^1 that cannot lift across exp : R -> S^1. (4 declarations; Munkres 2000; Bredon 1993)

**Sources**: Munkres 2000, *Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


