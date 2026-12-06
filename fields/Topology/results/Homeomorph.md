# Homeomorph

Area `PaperLib.Topology.Homeomorph` of DeepMind's PaperLib: 15 modules, 884 public theorems, 161 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompactOpen` | 75 | Bilateral and Forward Compact-Open Topologies on Homeomorphism Spaces |
| `CompactSupportTopology` | 47 | Topologies on Compactly Supported Homeomorphism Groups and CSHP |
| `Conjugacy` | 100 | Topological Semiconjugacy, Conjugacy, and Dynamical Invariants |
| `DoubleArrow/Basic` | 36 | Alexandroff's Double Arrow Space and Countable Dense Homogeneity |
| `Effros` | 23 | Polish Homeomorphism Groups, Complete-Metric Open Maps, and the Effros Open Mapping Theorem |
| `Gluing` | 61 | Global Gluing and Piecewise Assembly of Homeomorphisms |
| `HilbertCubeHomogeneous` | 43 | Inductive Convergence and Keller--Fort Homogeneity of Infinite Cubes |
| `Homogeneous` | 75 | Topological Homogeneity, Multi-Transitivity, and Normed Affine Pushes |
| `KnasterReichbach` | 20 | Zero-Dimensional Compact Retractions and the Knaster–Reichbach Theorem |
| `OpenPartialHomeomorph/Equivariant` | 38 | Equivariant Open Partial Homeomorphisms, Box Extensions, and Coordinate Zero-Slices |
| `OpenPartialHomeomorph/Gluing` | 65 | Transition Cocycles, Atlas Image Decompositions, and Open-Cover Chart Gluing |
| `OpenPartialHomeomorph/Invariants` | 23 | Local Topological Invariants, Compact Cutoffs, Meagreness, and Simple Connectivity |
| `OpenPartialHomeomorph/PartialBijection` | 79 | Local Homeomorphism Sobriety, Partial Bijections, and Open Partial Homeomorphism Graphs |
| `OpenPartialHomeomorph/Pseudogroup` | 102 | Topological Pseudogroups, Structure Groupoids, and Resende's Quantales |
| `Support` | 97 | Topological Supports, Pointwise Fixing Subgroups, and Compactly Supported Homeomorphisms |

### Bilateral and Forward Compact-Open Topologies on Homeomorphism Spaces

`PaperLib.Topology.Homeomorph.CompactOpen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/CompactOpen.lean) · 75 public theorems · 15 definitions · 1,088 lines

Equipping `X ≃ₜ Y` with the subspace topology induced from `C(X, Y)` makes forward evaluation and composition continuous on locally compact pairs, yet inversion `h ↦ h.symm` can fail to be continuous even on locally compact metric spaces unless `X` is compact or locally connected. Pulling back `C(X, Y) × C(Y, X)` along `h ↦ (h, h.symm)` yields Arens's bilateral compact-open topology, for which inversion is unconditionally an involutive homeomorphism and `X ≃ₜ X` is a topological group whenever `(X, X)` is a locally compact pair. We develop both topologies, prove Arens's coincidence theorems, and construct Dijkstra's locally compact metric counterexample.

**Main declarations**

- `Homeomorph.toContinuousMap`, `Homeomorph.forwardCompactOpen`, `Homeomorph.WithForwardCompactOpen`, `Homeomorph.bilateralEmbedding`, `Homeomorph.bilateralCompactOpen`, `Homeomorph.symmHomeomorph`, `Homeomorph.mutualInverseSet`, `Homeomorph.isClosedEmbedding_bilateralEmbedding`, `Homeomorph.continuous_trans`, `Homeomorph.instIsTopologicalGroup`, `Homeomorph.instContinuousEval`, `Homeomorph.homeoCongrContinuousMulEquiv`
- `MulAction.toHomeomorphMonoidHom`, `MulAction.continuous_toHomeomorphMonoidHom`, `MulAction.toHomeomorphContinuousMonoidHom`
- `Homeomorph.bilateralCompactOpen_eq_forwardCompactOpen_of_compact_t2`, `Homeomorph.bilateralCompactOpen_eq_forwardCompactOpen_of_locallyConnected`
- `Homeomorph.dijkstraSet`, `Homeomorph.dijkstraHomeomorph`, `Homeomorph.tendsto_dijkstraHomeomorph_forwardCompactOpen`, `Homeomorph.not_tendsto_dijkstraHomeomorph_symm_forwardCompactOpen`, `Homeomorph.bilateralCompactOpen_lt_forwardCompactOpen_dijkstraSet`, `Homeomorph.not_isTopologicalGroup_dijkstraSet_forwardCompactOpen`

**Literature-linked results**

- *theorem, exact match* — Forward and Arens bilateral compact-open topologies on X ≃ₜ Y and topological group instance for Homeo(X). (6 declarations; Arens 1946; Engelking 1989)
- *theorem, exact match* — Dijkstra's locally compact closed subset of ℝ and sequence of self-homeomorphisms witnessing discontinuity of inversion in the forward compact-open topology. (2 declarations; Dijkstra 2005)
- *theorem, exact match* — Closedness of the mutual-inverse locus, Arens's coincidence theorems for compact Hausdorff and locally connected locally compact spaces, and Dijkstra's counterexample. (5 declarations; Arens 1946; Dijkstra 2005; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Munkres 2000, *Topology*; [Arens 1946](https://doi.org/10.2307/2371787), *Topologies for Homeomorphism Groups*; [Dijkstra 2005](https://doi.org/10.1080/00029890.2005.11920266), *On Homeomorphism Groups and the Compact-Open Topology*


### Topologies on Compactly Supported Homeomorphism Groups and CSHP

`PaperLib.Topology.Homeomorph.CompactSupportTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/CompactSupportTopology.lean) · 47 public theorems · 12 definitions · 1,394 lines

This module develops the canonical topologies and directed colimit theory for the group `Homeomorph.compactSupportSubgroup X` of compactly supported self-homeomorphisms of a topological space `X`:

1. **Sigma-domain exponential law**: the natural compact-open homeomorphism `Homeomorph.continuousMapSigma : C(Σ i, X i, Y) ≃ₜ (∀ i, C(X i, Y))` for arbitrary topological disjoint unions.
2. **Stone--Čech action and induced topology**: the action homomorphism `Homeomorph.stoneCechCongrHom : (X ≃ₜ X) →* (StoneCech X ≃ₜ StoneCech X)`, its restriction `Homeomorph.stoneCechCompactSupportHom :` `compactSupportSubgroup X →* (StoneCech X ≃ₜ StoneCech X)` (both injective when `X` is Tychonoff), the induced Stone--Čech topology `Homeomorph.compactSupportStoneCechTopology`, and the bundled topological group `Homeomorph.WithCompactSupportStoneCech`.
3. **Support rigidity and rigid-stabilizer embeddings**: exterior Stone--Čech rigidity `Homeomorph.stoneCechCongr_eq_self_of_mem_rigidStabilizer`, coincidence of the forward and bilateral compact-open subspace topologies on `Homeomorph.rigidStabilizer K` for compact `K` in a Hausdorff space (`Homeomorph.forwardCompactOpen_eq_bilateralCompactOpen_on_rigidStabilizer`), and the topological embedding `Homeomorph.isEmbedding_rigidStabilizer_to_compactSupportStoneCech` into `Homeomorph.WithCompactSupportStoneCech X` when `X` is Tychonoff.
4. **Colimit topology and CSHP**: `Homeomorph.compactSupportColimitTopology`, the comparison inequality `Homeomorph.compactSupportColimitTopology_le_stoneCech`, the predicate `TopologicalSpace.HasCSHP`, topological invariance `Homeomorph.hasCSHP_iff`, and compact Hausdorff collapse `CompactSpace.hasCSHP`.
5. **Directed colimit coincidence and concrete witnesses**: the Dahmen--Lukács directed colimit coincidence lemma `TopologicalSpace.iSup_coinduced_eq_of_isEmbedding_of_tightness`, the CSHP criterion `TopologicalSpace.hasCSHP_of_compacts_long_of_tightness`, positive witnesses on `Bool` and `Set.Icc (0 : ℝ) 1`, and sharpness counterexamples on `ℝ` without tightness, embedding, longness, or monotonicity.

**Main declarations**

- `Homeomorph.continuousMapSigma`, `Homeomorph.continuousMapSigma_apply`, `Homeomorph.continuousMapSigma_symm_apply`.
- `Homeomorph.stoneCechCongrHom`, `Homeomorph.stoneCechCongrHom_injective`, `Homeomorph.stoneCechCompactSupportHom`, `Homeomorph.stoneCechCompactSupportHom_injective`, `Homeomorph.compactSupportStoneCechTopology`, `Homeomorph.WithCompactSupportStoneCech`.
- `Homeomorph.stoneCechCongr_eq_self_of_mem_rigidStabilizer`, `Homeomorph.forwardCompactOpen_eq_bilateralCompactOpen_on_rigidStabilizer`, `Homeomorph.isEmbedding_rigidStabilizer_to_compactSupportStoneCech`.
- `Homeomorph.compactSupportColimitTopology`, `Homeomorph.compactSupportColimitTopology_le_stoneCech`, `TopologicalSpace.HasCSHP`, `TopologicalSpace.hasCSHP_def`, `TopologicalSpace.hasCSHP_iff`, `Homeomorph.hasCSHP_iff`, `CompactSpace.hasCSHP`.
- `TopologicalSpace.iSup_coinduced_eq_of_isEmbedding_of_tightness`, `TopologicalSpace.hasCSHP_of_compacts_long_of_tightness`.
- `TopologicalSpace.hasCSHP_bool`, `TopologicalSpace.hasCSHP_Icc_zero_one`, and sharpness counterexamples on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Disjoint-union exponential law, Stone-Čech embedding topology and inductive-limit topology on Homeo_c(X), and Dahmen-Lukács CSHP predicate. (5 declarations; Dahmen & Lukács 2019; Engelking 1989)
- *theorem, exact match* — Topological group structure under the Stone-Čech topology, CSHP for compact spaces, and tightness criterion equating the colimit and Stone-Čech topologies. (5 declarations; Dahmen & Lukács 2019; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Dahmen & Lukács 2019](https://doi.org/10.1016/j.topol.2019.106938), *Long colimits of topological groups I: Continuous maps and homeomorphisms*


### Topological Semiconjugacy, Conjugacy, and Dynamical Invariants

`PaperLib.Topology.Homeomorph.Conjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/Conjugacy.lean) · 100 public theorems · 14 definitions · 928 lines

This module develops topological semiconjugacies, topological conjugacies by homeomorphisms, discrete $\omega$-limit sets, and the topological fixed-point property, culminating in factor descent laws, complete dynamical invariance under topological conjugacy, and pairwise non-conjugate self-homeomorphism witnesses on $\mathbb{R}$.

**Main declarations**

- `Dynamics.IsTopologicalSemiconj`, `Dynamics.IsTopologicalFactor`, `Homeomorph.IsTopologicalConjugacy`, `Dynamics.IsTopologicallyConjugate`: topological semiconjugacies, factor relations, and topological conjugacies.
- `Dynamics.discreteOmegaLimit`, `Dynamics.mem_discreteOmegaLimit_iff_mapClusterPt`, `Dynamics.discreteOmegaLimit_eq_iInter_closure`: discrete $\omega$-limit set $\omega_f(x)$ and its cluster-point and tail-closure intersection characterizations.
- `TopologicalSpace.HasFixedPointProperty`, `Homeomorph.hasFixedPointProperty_iff`, `TopologicalSpace.HasFixedPointProperty.of_retract`: topological fixed-point property, homeomorphism invariance, and retract permanence.
- `Dynamics.IsTopologicalSemiconj.homeomorph_zpow`, `Dynamics.IsTopologicalSemiconj.homeomorphOfInjective`, `Dynamics.IsTopologicalSemiconj.minimalPeriod_dvd`, `Dynamics.IsTopologicalSemiconj.image_discreteOmegaLimit_eq`: integer-power semiconjugacy, compact-Hausdorff upgrade to conjugacy, minimal-period divisibility, and compact-Hausdorff $\omega$-limit preservation.
- `Homeomorph.IsTopologicalConjugacy.minimalPeriod_eq`, `Homeomorph.IsTopologicalConjugacy.fixedPointsHomeomorph`, `Homeomorph.IsTopologicalConjugacy.ptsOfPeriodHomeomorph`, `Homeomorph.IsTopologicalConjugacy.image_discreteOmegaLimit`: unconditional minimal-period invariance, restricted subspace homeomorphisms, and unconditional $\omega$-limit invariance.
- `Dynamics.isTopologicallyConjugate_addRight_real`, `Homeomorph.not_isTopologicalConjugacy_refl_add_one_add_two`, `Homeomorph.realTranslationOne`, `Homeomorph.realMulTwo`, `Homeomorph.realNegation`, `Homeomorph.realPiecewiseAffine`, `Homeomorph.realConjugacyClassWitness`, `Dynamics.pairwise_not_isTopologicallyConjugate_realConjugacyClassWitness`: conjugacy of nonzero real translations, a direct non-conjugacy witness, and four pairwise non-conjugate self-homeomorphisms of $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Topological semiconjugacy, factor maps, discrete ω-limit sets, conjugacy, and the fixed-point property (including [0, 1]). (7 declarations; Katok & Hasselblatt 1995; Granas & Dugundji 2003)
- *theorem, exact match* — Tail-closure formula for ω-limit sets, conjugacy invariance of fixed points, periodic orbits, and the fixed-point property, plus pairwise non-conjugate homeomorphisms of ℝ. (6 declarations; Katok & Hasselblatt 1995; Granas & Dugundji 2003)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*


### Alexandroff's Double Arrow Space and Countable Dense Homogeneity

`PaperLib.Topology.Homeomorph.DoubleArrow.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/DoubleArrow/Basic.lean) · 36 public theorems · 13 definitions · 932 lines

Under standard Lean axioms, this module introduces countable dense homogeneity (`PaperLib.TopologicalSpace.IsCountableDenseHomogeneous`), proves topological homogeneity of paratopological groups (`PaperLib.TopologicalSpace.isTopologicallyHomogeneous_of_continuousAdd`), constructs Alexandroff's double arrow space $\mathbb{A} = ((0, 1] \times \{0\}) \cup ([0, 1) \times \{1\})$ (`PaperLib.TopologicalSpace.DoubleArrow`) as the closed order-convex interval $[\langle 0, 1\rangle, \langle 1, 0\rangle]$ inside `_root_.TopologicalSpace.SplitInterval`, establishes its compact Hausdorff, order-topological, first-countable, and separable properties, and constructs explicit order isomorphisms and homeomorphisms from basic clopen intervals onto $\mathbb{A}$.

**Main definitions**

- `PaperLib.TopologicalSpace.IsCountableDenseHomogeneous`: countable dense homogeneity of a topological space.
- `PaperLib.TopologicalSpace.doubleArrowBottom`, `PaperLib.TopologicalSpace.doubleArrowTop`: endpoints $\langle 0, 1\rangle < \langle 1, 0\rangle$ of $\mathbb{A}$ inside `SplitInterval`.
- `PaperLib.TopologicalSpace.DoubleArrow`, `PaperLib.TopologicalSpace.DoubleArrow.mkLeft`, `PaperLib.TopologicalSpace.DoubleArrow.mkRight`, `PaperLib.TopologicalSpace.DoubleArrow.pi`, `PaperLib.TopologicalSpace.DoubleArrow.side`: Alexandroff's double arrow space $\mathbb{A}$ and its sheet constructors and coordinate projections.
- `PaperLib.TopologicalSpace.DoubleArrow.clopenInterval`, `PaperLib.TopologicalSpace.DoubleArrow.orderIsoClopenInterval`, `PaperLib.TopologicalSpace.DoubleArrow.homeomorphClopenInterval`: basic clopen intervals $[\langle a, 1\rangle, \langle b, 0\rangle]$ ($0 \le a < b \le 1$) and affine order-isomorphisms and homeomorphisms onto $\mathbb{A}$.

**Main results**

- `PaperLib.TopologicalSpace.isTopologicallyHomogeneous_of_continuousAdd`: every paratopological group is topologically homogeneous via right translations.
- `PaperLib.Homeomorph.isCountableDenseHomogeneous`, `PaperLib.Homeomorph.isCountableDenseHomogeneous_iff`, `PaperLib.TopologicalSpace.IsCountableDenseHomogeneous.of_subsingleton`, `PaperLib.TopologicalSpace.not_isCountableDenseHomogeneous_Icc_zero_one`: topological invariance, subsingleton case, and failure on $[0, 1]$ for countable dense homogeneity.
- `PaperLib.TopologicalSpace.DoubleArrow.isClosedEmbedding_toSplitInterval`, `PaperLib.TopologicalSpace.DoubleArrow.instCompactSpace`, `PaperLib.TopologicalSpace.DoubleArrow.instT2Space`, `PaperLib.TopologicalSpace.DoubleArrow.instOrderTopology`, `PaperLib.TopologicalSpace.DoubleArrow.instFirstCountableTopology`, `PaperLib.TopologicalSpace.DoubleArrow.instSeparableSpace`, `PaperLib.TopologicalSpace.DoubleArrow.continuous_pi`: order and topological structure of $\mathbb{A}$.
- `PaperLib.TopologicalSpace.DoubleArrow.isClopen_clopenInterval`, `PaperLib.TopologicalSpace.DoubleArrow.nonempty_clopenInterval`, `PaperLib.TopologicalSpace.DoubleArrow.exists_rat_clopenInterval_subset`: basic clopen intervals form a clopen basis of $\mathbb{A}$ with rational witnesses.

**Literature-linked results**

- *theorem, exact match* — Bennett's countable dense homogeneity predicate and Alexandroff's double arrow space with self-similar clopen subintervals. (5 declarations; Bennett 1972; Engelking 1989)
- *theorem, exact match* — Homogeneity of commutative paratopological groups, topological invariance of CDH, failure of CDH on [0, 1], and closed order-embedding and clopen interval structure of the double arrow space. (5 declarations; Bennett 1972; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Bennett 1972](https://doi.org/10.4064/fm-74-3-189-194), *Countable dense homogeneous spaces*


### Polish Homeomorphism Groups, Complete-Metric Open Maps, and the Effros Open Mapping Theorem

`PaperLib.Topology.Homeomorph.Effros` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/Effros.lean) · 23 public theorems · 2 definitions · 912 lines

This module proves three foundational results linking Polish topology, compact-covering maps, and transitive actions on Baire and compact homogeneous spaces:

1. **Polishness of homeomorphism spaces (`Homeomorph.instPolishSpace`, `Homeomorph.polishSpace_of_compact_t2_secondCountable`)**: when `X` and `Y` are compact Polish spaces (or compact Hausdorff second-countable spaces), `X ≃ₜ Y` equipped with the bilateral (equivalently forward) compact-open topology is Polish.
2. **Engelking's complete-metric compact-covering theorem (`IsOpenMap.isCompactCoveringMap_of_isCompletelyMetrizableSpace`)**: every surjective continuous open map from a completely metrizable space `X` onto a Hausdorff space `Y` is compact-covering.
3. **Effros's open mapping theorem (`Homeomorph.isOpenMap_smul_of_polish_of_isPretransitive`, `Homeomorph.isCompactCoveringMap_smul_of_polish_of_isPretransitive`, `Homeomorph.isOpenMap_eval_of_isTopologicallyHomogeneous`, `Homeomorph.isCompactCoveringMap_eval_of_isTopologicallyHomogeneous`, `Homeomorph.exists_isCompact_image_eval_eq_of_isClosed`)**: if a Polish topological group `G` acts continuously and pretransitively on a Hausdorff Baire space `X`, then every orbit map `g ↦ g • x` is open (and compact-covering); in particular, for any compact Polish (equivalently, compact Hausdorff second-countable) topologically homogeneous space `X` and `x : X`, the evaluation map `h ↦ h x` on `X ≃ₜ X` is open and compact-covering, so every closed subset of `X` lifts to a compact subset of `X ≃ₜ X`.
4. **Positive and hypothesis-sharpness witnesses**: `Circle` illustrates the compact Polish homogeneous theorem; discrete `Multiplicative ℝ` on `ℝ` witnesses sharpness of second countability in Effros's theorem; discrete `Multiplicative ℚ` on `ℚ` witnesses sharpness of the Baire property in Effros's theorem; `Set.Icc (0 : ℝ) 1` witnesses sharpness of homogeneity; and the Arens-Fort space projection `Topology.arensFanMap : Topology.ArensFan → OnePoint ℕ` witnesses sharpness of complete metrizability in Engelking's compact-covering theorem.

**Main declarations**

- `Homeomorph.instPolishSpace`
- `Homeomorph.polishSpace_of_compact_t2_secondCountable`
- `IsOpenMap.isCompactCoveringMap_of_isCompletelyMetrizableSpace`
- `Homeomorph.isOpenMap_smul_of_polish_of_isPretransitive`
- `Homeomorph.isCompactCoveringMap_smul_of_polish_of_isPretransitive`
- `Homeomorph.isOpenMap_eval_of_isTopologicallyHomogeneous`
- `Homeomorph.isOpenMap_eval_of_compact_t2_secondCountable`
- `Homeomorph.isCompactCoveringMap_eval_of_isTopologicallyHomogeneous`
- `Homeomorph.isCompactCoveringMap_eval_of_compact_t2_secondCountable`
- `Homeomorph.exists_isCompact_image_eval_eq_of_isClosed`
- `Topology.ArensFan`
- `Topology.arensFanMap`
- `Topology.continuous_arensFanMap`
- `Topology.isOpenMap_arensFanMap`
- `Topology.surjective_arensFanMap`
- `Topology.not_isCompactCoveringMap_arensFanMap`
- `Topology.not_isCompletelyMetrizableSpace_ArensFan`
- `Homeomorph.isOpenMap_eval_circle`
- `Homeomorph.isCompactCoveringMap_eval_circle`
- `Homeomorph.not_isOpenMap_eval_Icc_zero_one`
- `Homeomorph.not_isOpenMap_smul_discrete_real`
- `Homeomorph.not_isOpenMap_smul_discrete_rat`
- `Homeomorph.not_isCompactCoveringMap_discreteToReal`

**Literature-linked results**

- *theorem, exact match* — Polish space structure on compact-space homeomorphism groups and the Arens fan with its canonical quotient map. (3 declarations; Kechris 1995; Engelking 1989)
- *theorem, exact match* — Polishness of Homeo(X, Y), compact-covering theorem for open maps on completely metrizable domains, Effros open mapping theorem for transitive Polish actions and homogeneous compacta, and failure of complete metrizability for the Arens fan. (8 declarations; Effros 1965; Kechris 1995)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Effros 1965](https://doi.org/10.2307/1970381), *Transformation Groups and C*-Algebras*


### Global Gluing and Piecewise Assembly of Homeomorphisms

`PaperLib.Topology.Homeomorph.Gluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/Gluing.lean) · 61 public theorems · 19 definitions · 973 lines

This module develops global gluing and piecewise assembly constructions for homeomorphisms across open covers, finite closed covers, pairs of closed embeddings, open embeddings outside closed supports, and compact closed cores paired with exterior maps that tend to the cocompact filter at infinity, bridging and extending `TauCeti.Topology.Homeomorph.Extend`, `TauCeti.Topology.Homeomorph.Piecewise`, and `TauCeti.Topology.ContinuousMap.GlueClosedEmbeddings`.

**Main declarations**

- `Homeomorph.IsCompatibleCoverFamily`, `Homeomorph.isCompatibleCoverFamily_of_forward_of_mem_iff`: pairwise forward-and-backward cover compatibility and its exact-preimage criterion.
- `Homeomorph.IsSeamCompatible`, `Homeomorph.IsSeamCompatible.refl`, `Homeomorph.IsSeamCompatible.symm`, `Homeomorph.IsSeamCompatible.trans`: seam compatibility along covering closed embeddings.
- `Homeomorph.IsCompatibleCoverFamily.glueOpen`, `Homeomorph.IsCompatibleCoverFamily.eq_glueOpen_of_forall_apply_eq`, `Homeomorph.IsCompatibleCoverFamily.existsUnique_glueOpen`: open-cover gluing and uniqueness.
- `Homeomorph.IsCompatibleCoverFamily.glueClosed`, `Homeomorph.IsCompatibleCoverFamily.eq_glueClosed_of_forall_apply_eq`, `Homeomorph.IsCompatibleCoverFamily.existsUnique_glueClosed`, `Homeomorph.glueClosedUnion`: finite and binary closed-cover gluing and uniqueness.
- `Homeomorph.IsSeamCompatible.glue`, `Homeomorph.IsSeamCompatible.eq_glue_of_comp_eq`, `Homeomorph.IsSeamCompatible.existsUnique_glue`, `Homeomorph.IsSeamCompatible.glue_refl`, `Homeomorph.IsSeamCompatible.glue_symm`, `Homeomorph.IsSeamCompatible.glue_trans`: paired closed-embedding gluing, uniqueness, and functoriality.
- `Topology.IsOpenEmbedding.extendHomeomorph`, `Topology.IsOpenEmbedding.eq_extendHomeomorph_of_forall`, `Topology.IsOpenEmbedding.existsUnique_extendHomeomorph`, `Topology.IsOpenEmbedding.extendHomeomorph_refl`, `Topology.IsOpenEmbedding.extendHomeomorph_trans`, `Topology.IsOpenEmbedding.extendHomeomorph_symm`: canonical bundled open-embedding extension.
- `Homeomorph.ofBijOnCompactCompl`, `Homeomorph.exists_homeomorph_of_bijOn_isCompact_isClosed_compl`: cocompact proper piecewise homeomorphism gluing into compactly coherent Hausdorff targets.
- `Homeomorph.harmonicToNatSingletonHomeomorph`, `Homeomorph.isEmpty_harmonicToNatSingleton_homeomorph`, `Homeomorph.exists_not_isCompatibleCoverFamily_real`, `Homeomorph.doubleRealClosedGluingWitness`: countable closed-cover finiteness sharpness counterexample and nontrivial positive witness on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Open-cover and finite-closed-cover homeomorphism pasting operators, seam-compatible gluing, open-embedding identity extension, and compact-complement gluing. (8 declarations; Munkres 2000; Engelking 1989)
- *theorem, exact match* — Existence and uniqueness of glued homeomorphisms along open covers, finite closed covers, seams, open-embedding supports, and compact cores. (5 declarations; Munkres 2000; Engelking 1989)

**Sources**: Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Inductive Convergence and Keller--Fort Homogeneity of Infinite Cubes

`PaperLib.Topology.Homeomorph.HilbertCubeHomogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/HilbertCubeHomogeneous.lean) · 43 public theorems · 23 definitions · 1,335 lines

Flags: 1 formalization caveat

This module establishes the inductive convergence criterion for homeomorphisms of compact metric spaces, constructs explicit strip boundary-absorption homeomorphisms on the unit square, and proves the Keller--Fort theorem that the Hilbert cube $Q = [0, 1]^{\mathbb{N}}$ and every infinite Tychonoff cube $[0, 1]^I$ are topologically homogeneous, contrasted with the failure of homogeneity for the one-dimensional cube $[0, 1]^{\mathrm{Fin}\,1}$.

**Main declarations**

- `Homeomorph.sepModulus`, `Homeomorph.sepModulus_pos`, `Homeomorph.sepModulus_le_dist`: separation modulus $\delta_f(r) = \inf \{d(f(x), f(y)) \mid d(x, y) \ge r\}$ on a compact metric space.
- `Homeomorph.iteratedTrans`, `Homeomorph.exists_homeomorph_tendstoUniformly_of_iteratedTrans`, `Homeomorph.exists_homeomorph_tendstoUniformly_of_iteratedTrans_inf`, `Homeomorph.exists_homeomorph_tendstoUniformly_of_step`: inductive convergence criterion turning rapidly shrinking compositions $H_{n+1} = h_n \circ H_n$ into a limit homeomorphism $H$.
- `Homeomorph.iccPwlShift`, `Homeomorph.unitIntervalPwlShift`: two-piece piecewise-linear self-homeomorphism of $[a, b]$ (and $[0, 1]$) fixing the endpoints and sending $p \in (a, b)$ to $q \in (a, b)$.
- `Homeomorph.stripAbsorbZero`, `Homeomorph.stripAbsorbOne`, `Homeomorph.abs_fst_stripAbsorbZero_sub_le`, `Homeomorph.abs_fst_stripAbsorbOne_sub_le`, `Homeomorph.stripAbsorbZero_apply_zero`, `Homeomorph.stripAbsorbOne_apply_one`: $\delta$-localized strip boundary-absorption homeomorphisms on $[0, 1]^2$ moving $(0, v_0)$ to $(\delta / 2, 0)$ and $(1, v_0)$ to $(1 - \delta / 2, 0)$ while fixing the opposite side.
- `Homeomorph.twoCoordHomeomorph`, `TopologicalSpace.exists_homeomorph_hilbertCube_mem_pseudoInterior`, `TopologicalSpace.exists_homeomorph_hilbertCube_apply_eq_of_mem_pseudoInterior`: absorption of every point of `TopologicalSpace.HilbertCube` into `TopologicalSpace.hilbertCubePseudoInterior` and coordinatewise piecewise-linear transitivity on the pseudo-interior.
- `TopologicalSpace.instIsTopologicallyHomogeneousHilbertCube`, `TopologicalSpace.isTopologicallyHomogeneous_hilbertCube`, `TopologicalSpace.instIsTopologicallyHomogeneousPiUnitInterval`, `TopologicalSpace.isTopologicallyHomogeneous_pi_unitInterval`, `TopologicalSpace.not_isTopologicallyHomogeneous_fin_one_pi_unitInterval`: Keller--Fort homogeneity of $Q$ and $[0, 1]^I$ for every `[Infinite I]`, and sharpness on $\mathrm{Fin}\,1$.

**Literature-linked results**

- *theorem, exact match* — Separation modulus for inductive convergence, boundary-absorbing square homeomorphisms, and topological homogeneity instances for [0, 1]^ℕ and [0, 1]^I. (7 declarations; Keller 1931; Fort 1962)
- *theorem, exact match* — Inductive convergence criterion, moving any point of Q into its pseudo-interior (0, 1)^ℕ, Keller-Fort homogeneity of the Hilbert cube and infinite Tychonoff cubes, and non-homogeneity of [0, 1]. (5 declarations; Keller 1931; Fort 1962)

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Keller 1931](https://doi.org/10.1007/bf01455844), *Die Homoiomorphie der kompakten konvexen Mengen im Hilbertschen Raum*; [Fort 1962](https://doi.org/10.2140/pjm.1962.12.879), *Homogeneity of infinite products of manifolds with boundary*


### Topological Homogeneity, Multi-Transitivity, and Normed Affine Pushes

`PaperLib.Topology.Homeomorph.Homogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/Homogeneous.lean) · 75 public theorems · 7 definitions · 964 lines

This module develops topological homogeneity, ordered $n$-tuple transitivity of subgroups of $\mathrm{Homeo}(X)$, connected open-orbit homogeneity criteria, dimension-one obstructions on $[0, 1]$ and $\mathbb{R}$, ball-supported affine radial pushes in real normed spaces via `TauCeti.AmbientIsotopy.push`, and arbitrary finite-tuple transitivity on connected open domains of real normed spaces of dimension at least $2$.

**Main declarations**

- `TopologicalSpace.IsTopologicallyHomogeneous`: mixin asserting `X ≃ₜ X` acts transitively on `X`, with `TopologicalSpace.isTopologicallyHomogeneous_iff` and `MulAction.IsPretransitive` bridge `TopologicalSpace.isTopologicallyHomogeneous_iff_isPretransitive`.
- `Homeomorph.IsTupleTransitive`, `TopologicalSpace.IsNHomogeneous`: ordered $n$-tuple transitivity of `G ≤ Homeo(X)` and $n$-homogeneity of `X`, with `_iff` characterizations and `TopologicalSpace.isNHomogeneous_iff_isTupleTransitive_top`.
- Permanence and open orbits: `Homeomorph.isTopologicallyHomogeneous_iff`, `Homeomorph.isNHomogeneous_iff`, `Homeomorph.isTupleTransitive_map_homeoCongr_iff`, products, discrete spaces, topological groups, additive torsors, `TopologicalSpace.isNHomogeneous_zero`, `TopologicalSpace.isNHomogeneous_one_iff_isTopologicallyHomogeneous`, `Homeomorph.IsTupleTransitive.of_succ`, `TopologicalSpace.IsNHomogeneous.of_succ`, and `Homeomorph.exists_mem_apply_eq_of_isOpen_orbit`.
- Dimension-one obstructions: `TopologicalSpace.not_isTopologicallyHomogeneous_Icc_zero_one`, `TopologicalSpace.not_exists_homeomorph_Icc_zero_one_apply_zero_eq_half`, `TopologicalSpace.isNHomogeneous_real_two`, `TopologicalSpace.not_isNHomogeneous_real_three`, and `TopologicalSpace.not_exists_homeomorph_real_zero_one_two`.
- `Homeomorph.normedBallPush`, `Homeomorph.normedBallPushIsotopy`, `Homeomorph.normedBallPushSubgroup`: radial push via `TauCeti.AmbientIsotopy.push`, support bounds (`Homeomorph.normedBallPush_mem_compactSupportSubgroup`, `Homeomorph.normedBallPushSubgroup_le_rigidStabilizer`), `IsOpen.isConnected_sdiff_of_finite`, and rigid-stabilizer and compact-support $n$-transitivity on connected open domains (`Homeomorph.exists_mem_normedBallPushSubgroup_apply_eq_of_injective`, `Homeomorph.isTupleTransitive_rigidStabilizerRestrictMonoidHom_range`, `Homeomorph.isTupleTransitive_compactSupportSubgroup_subtype`, `TopologicalSpace.isNHomogeneous_subtype_of_isOpen_of_isConnected`).

**Literature-linked results**

- *theorem, exact match* — Topological homogeneity, n-tuple transitivity, n-homogeneity, and compactly supported radial ball-push isotopies in real normed spaces. (6 declarations; Engelking 1989; Lee 2012)
- *theorem, exact match* — Open-orbit homogeneity on connected spaces, failure of 3-homogeneity on ℝ, compactly supported finite-tuple transitivity via ball pushes, and n-homogeneity of connected open domains in dimension ≥ 2. (6 declarations; Engelking 1989; Lee 2012)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Zero-Dimensional Compact Retractions and the Knaster–Reichbach Theorem

`PaperLib.Topology.Homeomorph.KnasterReichbach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/KnasterReichbach.lean) · 20 public theorems · 6 definitions · 1,024 lines

This module develops clopen complement decompositions, continuous retractions onto closed subsets of compact zero-dimensional spaces, back-and-forth matching of dense sequences, and the Knaster–Reichbach homeomorphism extension theorem (1953):

1. **Zero-dimensional compact retractions**: countable pairwise disjoint clopen covers of $Y \setminus P$ inside balls of radius $\frac{1}{3}\,\mathrm{infDist}(y_n, P)$ and continuous retractions $r : C(Y, P)$ onto nonempty closed subsets $P \subseteq Y$.
2. **Nowhere-dense clopen decompositions and back-and-forth matching**: shrinking clopen partitions $(U_n)_{n \in \mathbb{N}}$ of $X \setminus P$ for closed nonempty nowhere dense $P$, and greedy back-and-forth bijections $\sigma : \mathbb{N} \simeq \mathbb{N}$ satisfying $\mathrm{dist}(f(p_n), q_{\sigma(n)}) \to 0$.
3. **The Knaster–Reichbach homeomorphism extension theorem**: extension of any homeomorphism $f : P \simeq_t K$ between closed nowhere dense subsets of nonempty compact Hausdorff second-countable (or metrizable) totally disconnected spaces without isolated points to a homeomorphism $F : X \simeq_t Y$, with Cantor-space and clopen-subset specializations.
4. **Non-degenerate examples and sharpness**: nontrivial retraction, back-and-forth, and extension witnesses on $\mathbb{N} \to \mathrm{Bool}$ and the ternary Cantor set, plus sharpness of nowhere density.

**Main declarations**

- `TopologicalSpace.exists_disjoint_clopen_cover_compl`, `TopologicalSpace.exists_retraction_of_isClosed_totallyDisconnected`, `TopologicalSpace.isSubsetRetract_of_isClosed_totallyDisconnected`, `TopologicalSpace.exists_retraction_of_isClosed_metrizable_totallyDisconnected`, `TopologicalSpace.isSubsetRetract_of_isClosed_metrizable_totallyDisconnected`, `TopologicalSpace.exists_retraction_cantor_of_isClosed`, `TopologicalSpace.exists_retraction_cantorSet_of_isClosed`
- `TopologicalSpace.exists_clopen_compl_decomposition_of_isNowhereDense`, `TopologicalSpace.exists_back_and_forth_equiv`
- `TopologicalSpace.exists_homeomorph_extend_of_isNowhereDense`, `TopologicalSpace.exists_homeomorph_extend_of_metrizable_isNowhereDense`, `TopologicalSpace.exists_homeomorph_cantor_extend_of_isNowhereDense`, `TopologicalSpace.exists_homeomorph_cantorSet_extend_of_isNowhereDense`, `TopologicalSpace.exists_homeomorph_clopen_extend`, `TopologicalSpace.exists_homeomorph_clopen_cantor_extend_of_subtype`, `TopologicalSpace.exists_homeomorph_clopen_cantor_extend`
- `TopologicalSpace.exists_retraction_cantor_witness`, `TopologicalSpace.exists_back_and_forth_cantorSet_witness`, `TopologicalSpace.exists_homeomorph_cantor_extend_witness`, `TopologicalSpace.not_exists_homeomorph_cantor_extend_of_isClopen`

**Literature-linked results**

- *theorem, exact match* — Zero-dimensional compact retraction theorem, shrinking clopen partitions, back-and-forth equivalence, Knaster-Reichbach homeomorphism extension theorem on Cantor-type compacta, and failure for clopen subsets. (8 declarations; Knaster & Reichbach 1953; Kechris 1995)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Knaster & Reichbach 1953](https://doi.org/10.4064/fm-40-1-180-193), *Notion d'homogénéité et prolongements des homéomorphies*


### Equivariant Open Partial Homeomorphisms, Box Extensions, and Coordinate Zero-Slices

`PaperLib.Topology.Homeomorph.OpenPartialHomeomorph.Equivariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/OpenPartialHomeomorph/Equivariant.lean) · 38 public theorems · 3 definitions · 558 lines

This module develops the equivariance, invariant-restriction maximality, box-target extension, open-and-closed ball cover, and zero-slice subtype chart APIs for `OpenPartialHomeomorph` under standard Lean axioms, extending the topological chart foundations in `TauCeti.Topology.OpenPartialHomeomorph.MulAction`, `TauCeti.Topology.OpenPartialHomeomorph.Box`, `TauCeti.Topology.OpenPartialHomeomorph.ClosedBall`, and `TauCeti.Topology.OpenPartialHomeomorph.Constructions`.

**Main definitions**

- `PaperLib.OpenPartialHomeomorph.IsEquivariant`: source invariance and scalar intertwining on `source`.
- `PaperLib.OpenPartialHomeomorph.boxExtend`: radial extension of a chart into `F × G` onto the full-fiber cylinder `u ×ˢ univ` while fixing the zero slice.
- `PaperLib.OpenPartialHomeomorph.subtypeZeroSlice`: zero-slice subtype chart specialization of `OpenPartialHomeomorph.subtypeCoord`.

**Main results**

- `PaperLib.OpenPartialHomeomorph.isEquivariant_iff`, `PaperLib.OpenPartialHomeomorph.IsEquivariant.smul_mem_source`, `PaperLib.OpenPartialHomeomorph.IsEquivariant.map_smul`, `PaperLib.OpenPartialHomeomorph.IsEquivariant.smul_mem_target`, `PaperLib.OpenPartialHomeomorph.IsEquivariant.symm_map_smul`: characterizations and forward and inverse projections for `IsEquivariant`.
- `PaperLib.OpenPartialHomeomorph.isEquivariant_refl`, `PaperLib.OpenPartialHomeomorph.isEquivariant_ofSet_iff`, `PaperLib.OpenPartialHomeomorph.isEquivariant_toOpenPartialHomeomorph_iff`, `PaperLib.OpenPartialHomeomorph.IsEquivariant.restrOpen`, `PaperLib.OpenPartialHomeomorph.IsEquivariant.symm`, `PaperLib.OpenPartialHomeomorph.isEquivariant_symm_iff`, `PaperLib.OpenPartialHomeomorph.IsEquivariant.trans`, `PaperLib.OpenPartialHomeomorph.IsEquivariant.eqOnSource_iff`: closure and invariance properties of `IsEquivariant`.
- `PaperLib.OpenPartialHomeomorph.restrInvariant_source_eq_iInter`, `PaperLib.OpenPartialHomeomorph.subset_restrInvariant_source_iff`, `PaperLib.OpenPartialHomeomorph.subset_restrInvariant_source_iff_forall_mapsTo`, `PaperLib.OpenPartialHomeomorph.restrInvariant_eq_self_iff`, `PaperLib.OpenPartialHomeomorph.IsEquivariant.restrInvariant_eq_self`, `PaperLib.OpenPartialHomeomorph.restrInvariant_idem`, `PaperLib.OpenPartialHomeomorph.restrInvariant_mono_source`, `PaperLib.OpenPartialHomeomorph.isEquivariant_restrInvariant`: intersection formula, largest invariant subset characterization, fixed-point criteria, idempotence, source monotonicity, and equivariance of `OpenPartialHomeomorph.restrInvariant`.
- `PaperLib.OpenPartialHomeomorph.isOpen_of_target_eq_prod`, `PaperLib.OpenPartialHomeomorph.isOpen_of_target_eq_prod_ball`, `PaperLib.OpenPartialHomeomorph.boxExtend_source_subset`, `PaperLib.OpenPartialHomeomorph.boxExtend_source`, `PaperLib.OpenPartialHomeomorph.boxExtend_target`, `PaperLib.OpenPartialHomeomorph.boxExtend_apply`, `PaperLib.OpenPartialHomeomorph.boxExtend_symm_apply`, `PaperLib.OpenPartialHomeomorph.boxExtend_symm_apply_zero`, `PaperLib.OpenPartialHomeomorph.boxExtend_apply_of_snd_eq_zero`: tangential openness and whole-fiber radial extension API for `boxExtend`.
- `PaperLib.OpenPartialHomeomorph.exists_finset_ball_and_closedBall_cover`: finite chart ball cover of a compact set by open balls whose closed balls stay inside the target and pull back into a given neighbourhood.
- `PaperLib.OpenPartialHomeomorph.subtypeZeroSlice_source`, `PaperLib.OpenPartialHomeomorph.subtypeZeroSlice_target`, `PaperLib.OpenPartialHomeomorph.subtypeZeroSlice_apply`, `PaperLib.OpenPartialHomeomorph.subtypeZeroSlice_apply_pair`, `PaperLib.OpenPartialHomeomorph.coe_subtypeZeroSlice_symm_apply`: source, target, forward, and inverse API for `subtypeZeroSlice`.

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Transition Cocycles, Atlas Image Decompositions, and Open-Cover Chart Gluing

`PaperLib.Topology.Homeomorph.OpenPartialHomeomorph.Gluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/OpenPartialHomeomorph/Gluing.lean) · 65 public theorems · 6 definitions · 888 lines

Flags: 2 formalization caveats

This module extends `TauCeti.Topology.OpenPartialHomeomorph.Composition`, `PaperLib.Logic.Equiv.PartialEquiv`, and `PaperLib.Topology.Homeomorph.OpenPartialHomeomorph.PartialBijection` in three directions:

1. **Preimage and target-image transport**: equational formulas for inverse images of target-restricted sets under `(e.trans e').symm` and source-restricted preimages under compositions `e.trans e'` and open restrictions `e.restrOpen u hu` and `e.restr u`.
2. **Triple chart-transition cocycle and atlas image decomposition**: for charts `e₁`, `e₂`, `e₃` on a common domain `X`, exact formulas for the source of the composite coordinate transition `(e₁.symm.trans e₂).trans (e₂.symm.trans e₃)`, equality of restricting `e₁.symm.trans e₃` to the open image `e₁ '' (e₁.source ∩ e₂.source)` and to the preimage `e₁.symm ⁻¹' e₂.source`, source-equivalence cocycle laws, the overlap-inclusion criterion `e₁.source ∩ e₃.source ⊆ e₂.source`, a sharpness counterexample on `ℝ`, and indexed atlas image decompositions across open chart families.
3. **Open-cover gluing of pairwise compatible families**: the compatibility predicate `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily` requiring agreement of forward maps on source overlaps and of inverse maps on target overlaps, unconditional open-partial-homeomorphism-relation gluing of the relational graphs `⋃ i, graph (e i)` (`PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.isOpenPartialHomeomorphRel_iUnion_graph`), the glued bundled open partial homeomorphism `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glue` (under `IsEmpty X ↔ IsEmpty Y`) and `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glueOfNonempty` (unconditional for `[Nonempty ι]`) with source `⋃ i, (e i).source`, target `⋃ i, (e i).target`, relational graph `⋃ i, graph (e i)`, open-restriction source-equivalences, uniqueness up to `≈`, and nontrivial positive and negative witnesses on `ℝ` demonstrating both overlapping-interval gluing and the necessity of target-overlap inverse compatibility even when sources are pairwise disjoint.

**Main declarations**

- `PaperLib.OpenPartialHomeomorph.symm_image_trans_target_inter`, `PaperLib.OpenPartialHomeomorph.source_inter_trans_preimage`, `PaperLib.OpenPartialHomeomorph.source_inter_restrOpen_preimage`, `PaperLib.OpenPartialHomeomorph.source_inter_restr_preimage`: target-image and source-preimage transport for compositions and open restrictions.
- `PaperLib.OpenPartialHomeomorph.symm_trans_trans_symm_trans_source`, `PaperLib.OpenPartialHomeomorph.restr_symm_trans_image_source_inter_eq_restrOpen`, `PaperLib.OpenPartialHomeomorph.restr_symm_trans_image_source_inter_eq`, `PaperLib.OpenPartialHomeomorph.symm_trans_trans_symm_trans_eqOnSource_preimage`, `PaperLib.OpenPartialHomeomorph.symm_trans_trans_symm_trans_eqOnSource_restrOpen`, `PaperLib.OpenPartialHomeomorph.symm_trans_trans_symm_trans_eqOnSource_image`, `PaperLib.OpenPartialHomeomorph.symm_trans_trans_symm_trans_eqOnSource_of_inter_subset`, `PaperLib.OpenPartialHomeomorph.not_eqOnSource_triple_ofSet_real`: triple chart-transition cocycle identities, overlap criterion, and sharpness witness on `ℝ`.
- `PaperLib.OpenPartialHomeomorph.image_inter_iUnion_source_eq_iUnion_comp_symm_image`, `PaperLib.OpenPartialHomeomorph.image_eq_iUnion_comp_symm_image`: decomposition of `f '' s` across an indexed family of open partial homeomorphisms.
- `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily`, `PaperLib.OpenPartialHomeomorph.isCompatibleFamily_iff`, `PaperLib.OpenPartialHomeomorph.isCompatibleFamily_of_disjoint_sources_targets`, `PaperLib.OpenPartialHomeomorph.isEmpty_iff_isEmpty_of_nonempty`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.symm`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.comp_reindex`: pairwise chart-family compatibility and its symmetry, reindexing, and disjointness properties.
- `PaperLib.OpenPartialHomeomorph.iUnion_graph_dom`, `PaperLib.OpenPartialHomeomorph.iUnion_graph_cod`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.isOpenPartialHomeomorphRel_iUnion_graph`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glue`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glueOfNonempty`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glue_source`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glueOfNonempty_source`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glue_target`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glueOfNonempty_target`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glue_apply_of_mem`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glueOfNonempty_apply_of_mem`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glue_symm_apply_of_mem`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glueOfNonempty_symm_apply_of_mem`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.graph_glue`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.graph_glueOfNonempty`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glue_restrOpen_source_eqOnSource`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glueOfNonempty_restrOpen_source_eqOnSource`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.glue_symm_eqOnSource`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.eqOnSource_glue_iff`, `PaperLib.OpenPartialHomeomorph.IsCompatibleFamily.eqOnSource_glueOfNonempty_iff`: relational-graph union and open-cover gluing of compatible families of open partial homeomorphisms and uniqueness up to source equivalence.
- `PaperLib.OpenPartialHomeomorph.negOverlappingRealFamily`, `PaperLib.OpenPartialHomeomorph.isCompatibleFamily_negOverlappingRealFamily`, `PaperLib.OpenPartialHomeomorph.glueOfNonempty_negOverlappingRealFamily_source`, `PaperLib.OpenPartialHomeomorph.glueOfNonempty_negOverlappingRealFamily_target`, `PaperLib.OpenPartialHomeomorph.glueOfNonempty_negOverlappingRealFamily_apply`, `PaperLib.OpenPartialHomeomorph.shiftOverlapRealFamily`, `PaperLib.OpenPartialHomeomorph.pairwise_disjoint_source_shiftOverlapRealFamily`, `PaperLib.OpenPartialHomeomorph.eqOn_source_inter_shiftOverlapRealFamily`, `PaperLib.OpenPartialHomeomorph.mem_target_inter_neg_half_shiftOverlapRealFamily`, `PaperLib.OpenPartialHomeomorph.not_isCompatibleFamily_shiftOverlapRealFamily`, `PaperLib.OpenPartialHomeomorph.not_exists_openPartialHomeomorph_eqOn_shiftOverlapRealFamily`: positive overlapping-interval gluing witness and sharp negative witness on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Establishes the triple chart-transition cocycle law, atlas image decompositions, relational graph union gluing, and source-equivalence universal characterization of glued open partial homeomorphisms. (7 declarations; Lee 2012; Lawson 1998; Bourbaki 1995)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; [Bourbaki 1995](https://doi.org/10.1007/978-3-642-61701-0), *General Topology*; [Lawson 1998](https://openalex.org/W1594985246), *Inverse Semigroups, the Theory of Partial Symmetries*


### Local Topological Invariants, Compact Cutoffs, Meagreness, and Simple Connectivity

`PaperLib.Topology.Homeomorph.OpenPartialHomeomorph.Invariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/OpenPartialHomeomorph/Invariants.lean) · 23 public theorems · 1 definitions · 376 lines

This module extends the `TauCeti` open partial homeomorphism foundations under standard Lean axioms with bidirectional local topological invariants, a typeclass-free compact cutoff extension operator, local-homeomorphism transport of punctured neighbourhoods and the Baire property, and sharpness witnesses on `ℝ`.

**Main definitions**

- `PaperLib.OpenPartialHomeomorph.extendOffCompact`: extends `g ∘ e` from `e.source` to all of `X` by a constant fallback value `c` outside `e.source` without `[Decidable (x ∈ e.source)]` binders.

**Main results**

- `PaperLib.OpenPartialHomeomorph.isCompact_image_iff_of_subset_source` and `PaperLib.OpenPartialHomeomorph.isCompact_symm_image_iff_of_subset_target`: compactness equivalences for images and inverse images of subsets contained in the source or target.
- `PaperLib.OpenPartialHomeomorph.isClosed_image_of_isCompact` and `PaperLib.OpenPartialHomeomorph.isClosed_symm_image_of_closure_subset_source`: ambient closedness of forward images of compact subsets into Hausdorff spaces and of inverse images of closed subsets whose image closure stays inside `e.source`.
- `PaperLib.OpenPartialHomeomorph.not_isClosed_image_univ_univUnitBall_real`: sharpness witness on `ℝ` showing that `OpenPartialHomeomorph.univUnitBall` sends the closed set `Set.univ` to the open unit ball `Metric.ball (0 : ℝ) 1`, which is not closed in `ℝ`.
- `PaperLib.OpenPartialHomeomorph.map_nhdsNE_eq`, `PaperLib.OpenPartialHomeomorph.symm_map_nhdsNE_eq`, `PaperLib.OpenPartialHomeomorph.mem_nhdsNE_iff`, `PaperLib.OpenPartialHomeomorph.mem_nhdsNE_iff_preimage`, `PaperLib.OpenPartialHomeomorph.nhdsNE_neBot_iff`, `PaperLib.IsLocalHomeomorph.map_nhdsNE_eq`, and `PaperLib.IsLocalHomeomorph.nhdsNE_neBot_iff`: exact punctured neighbourhood filter equalities, membership equivalences, and non-isolation equivalences.
- `PaperLib.OpenPartialHomeomorph.eventuallyConst_comp_symm_iff`: unconditional equivalence between eventual constancy of `f` near `x` and eventual constancy of its coordinate representative `z ↦ e₂ (f (e₁.symm z))` near `e₁ x`, requiring zero continuity assumptions on `f`.
- `PaperLib.OpenPartialHomeomorph.extendOffCompact_def`, `PaperLib.OpenPartialHomeomorph.extendOffCompact_apply_of_mem`, `PaperLib.OpenPartialHomeomorph.extendOffCompact_apply_of_notMem`, `PaperLib.OpenPartialHomeomorph.extendOffCompact_eq_of_notMem_symm_image`, and `PaperLib.OpenPartialHomeomorph.continuous_extendOffCompact`: evaluation, support-complement, and continuity API for `extendOffCompact`.
- `PaperLib.OpenPartialHomeomorph.isMeagre_image_iff`, `PaperLib.OpenPartialHomeomorph.isMeagre_symm_image_iff`, `PaperLib.IsLocalHomeomorph.baireSpace`, and `PaperLib.PartialHomeomorph.isSimplyConnected_image_iff`: bidirectional preservation of meagreness and simple connectivity, and pullback of `BaireSpace` along any `IsLocalHomeomorph`.
- `PaperLib.OpenPartialHomeomorph.not_exists_mem_nhds_isPathConnected_sdiff_singleton_real`: one-dimensional sharpness witness showing that no neighbourhood `B` of `0` in `ℝ` has `B \ {0}` path-connected, confirming sharpness of `1 < Module.rank ℝ E` in `OpenPartialHomeomorph.exists_mem_nhds_isSimplyConnected_isPathConnected_sdiff_singleton`.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Local Homeomorphism Sobriety, Partial Bijections, and Open Partial Homeomorphism Graphs

`PaperLib.Topology.Homeomorph.OpenPartialHomeomorph.PartialBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/OpenPartialHomeomorph/PartialBijection.lean) · 79 public theorems · 8 definitions · 895 lines

Flags: 1 formalization caveat

This module establishes separation and sobriety transfer along local homeomorphisms, the direct image map and Frobenius reciprocity on open-set frames for open maps, the relational calculus of partial identities and partial bijections on `SetRel`, and the graph-quotient equivalence between bundled open partial homeomorphisms modulo `OpenPartialHomeomorph.EqOnSource` and open partial homeomorphism relations. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.IsLocalHomeomorph.t0Space`, `PaperLib.IsLocalHomeomorph.quasiSober`, `PaperLib.IsLocalHomeomorph.t0Space_and_quasiSober`: transfer of $T_0$, quasi-sober, and sober separation from target to domain along a local homeomorphism.
- `PaperLib.TopologicalSpace.Opens.directImage`, `PaperLib.TopologicalSpace.Opens.galoisConnection_directImage_comap`, `PaperLib.TopologicalSpace.Opens.directImage_inf_comap`: direct-image map $\varphi_!$ on open subsets for an open map, its left adjunction to `TopologicalSpace.Opens.comap`, and Frobenius reciprocity.
- `PaperLib.SetRel.partialId`, `PaperLib.SetRel.IsPartialBijection`: partial identity relations $\Delta_U$ and single-valued injective relations, together with subset, converse, composition, intersection, idempotence, and restriction characterizations.
- `PaperLib.SetRel.IsOpenPartialHomeomorphRel`, `PaperLib.OpenPartialHomeomorph.graph`, `PaperLib.OpenPartialHomeomorph.graph_eq_graph_iff_eqOnSource`: open partial homeomorphism relations and the relational graph $\Gamma(e)$ of a bundled `OpenPartialHomeomorph`, identifying two bundled open partial homeomorphisms precisely up to `EqOnSource`.
- `PaperLib.SetRel.IsOpenPartialHomeomorphRel.toOpenPartialHomeomorph`, `PaperLib.SetRel.IsOpenPartialHomeomorphRel.toOpenPartialHomeomorphSelf`, `PaperLib.OpenPartialHomeomorph.quotientEqOnSourceEquiv`: reconstruction of a bundled `OpenPartialHomeomorph` from an open partial homeomorphism relation when `IsEmpty X ↔ IsEmpty Y`, and the induced equivalence on the quotient modulo `eqOnSourceSetoid`.

**Literature-linked results**

- *theorem, exact match* — Proves T0 and sobriety pullback along local homeomorphisms, left-adjointness and Frobenius reciprocity of directImage on open-set frames, inverse-semigroup partial identity laws, and identification of bundled open partial homeomorphisms modulo EqOnSource with relational graphs. (9 declarations; Vickers 1989; Goubault-Larrecq 2013; Lawson 1998)

**Sources**: [Lawson 1998](https://openalex.org/W1594985246), *Inverse Semigroups, the Theory of Partial Symmetries*; Vickers 1989, *Topology via Logic*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Bourbaki 1995](https://doi.org/10.1007/978-3-642-61701-0), *General Topology*


### Topological Pseudogroups, Structure Groupoids, and Resende's Quantales

`PaperLib.Topology.Homeomorph.OpenPartialHomeomorph.Pseudogroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/OpenPartialHomeomorph/Pseudogroup.lean) · 102 public theorems · 16 definitions · 1,225 lines

On a topological space $X$, open partial homeomorphism relations form an inverse semigroup and an abstract pseudogroup `PaperLib.OpenPartialHomeo X` ($\mathcal{I}_{\mathrm{open}}(X)$) under relational composition, converse, and compatible union, whose idempotent locale is order-isomorphic to `TopologicalSpace.Opens X` ($\Omega(X)$). Subfamilies closed under the pseudogroup operations and open restriction form *topological pseudogroups* (`PaperLib.IsTopologicalPseudogroup`, `PaperLib.TopologicalPseudogroup X`), which correspond via an order isomorphism to restriction-closed `StructureGroupoid X`s. Passing to the powerset and to the universal join-completion `CompatibleClosedDownset (PaperLib.OpenPartialHomeo X)` ($\mathcal{L}^\vee(\mathcal{I}_{\mathrm{open}}(X))$) yields Resende's unital involutive and stably Gelfand quantales. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.OpenPartialHomeo`, `PaperLib.OpenPartialHomeo.instInverseSemigroup`, `PaperLib.OpenPartialHomeo.instPseudogroup`, `PaperLib.OpenPartialHomeo.quotientEquivOpenPartialHomeo`, `PaperLib.OpenPartialHomeo.opensOrderIsoIdempotents`: the pseudogroup $\mathcal{I}_{\mathrm{open}}(X)$, its quotient equivalence, and $\Omega(X) \simeq_o E(\mathcal{I}_{\mathrm{open}}(X))$.
- `PaperLib.IsTopologicalPseudogroup`, `PaperLib.TopologicalPseudogroup`, `PaperLib.TopologicalPseudogroup.orderIsoClosedUnderRestriction`: complete lattice of topological pseudogroups on $X$ and its order isomorphism with restriction-closed `StructureGroupoid X`s.
- `PaperLib.one_set_openPartialHomeo`, `PaperLib.isInvolutiveQuantale_set_openPartialHomeo`, `PaperLib.CompatibleClosedDownset.principal_mem_partialUnits`, `PaperLib.OpenPartialHomeo.principal_mem_partialUnits`: Resende's powerset and join-completion quantales.
- `PaperLib.OpenPartialHomeo.negReal`, `PaperLib.signTopologicalPseudogroup`, `PaperLib.bot_lt_signTopologicalPseudogroup`, `PaperLib.signTopologicalPseudogroup_lt_top`, `PaperLib.principal_negReal_mem_partialUnits`: concrete witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Proves the bijection between topological pseudogroups and restriction-closed structure groupoids and establishes Resende's theorem that the join-completion of the pseudogroup of open partial homeomorphisms is a unital involutive stably Gelfand quantale. (6 declarations; Resende 2007; Lawson 1998)

**Sources**: [Lawson 1998](https://openalex.org/W1594985246), *Inverse Semigroups, the Theory of Partial Symmetries*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Resende 2007](https://doi.org/10.1016/j.aim.2006.02.004), *Étale groupoids and their quantales*


### Topological Supports, Pointwise Fixing Subgroups, and Compactly Supported Homeomorphisms

`PaperLib.Topology.Homeomorph.Support` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homeomorph/Support.lean) · 97 public theorems · 16 definitions · 880 lines

Algebraic and point-set topological theory of moved-point sets, closed topological supports, pointwise fixing subgroups, rigid stabilizers, restriction and identity-extension morphisms, and the normal subgroup of compactly supported self-homeomorphisms:

1. **Moved points, topological supports, fixing subgroups, and rigid stabilizers**: `Homeomorph.movedPts`, `Homeomorph.topologicalSupport`, `Homeomorph.HasCompactTopologicalSupport`, `Homeomorph.compactSupportSubgroup`, `Homeomorph.fixingSubgroup`, and `Homeomorph.rigidStabilizer`.
2. **Support and fixing-subgroup calculus**: identity, inversion, self-image, composition, and `Homeomorph.homeoCongr` conjugation laws; closed-set equivalence between topological support, moved points, and rigid-stabilizer membership without separation assumptions; Hausdorff openness of moved points, closure invariance `fixingSubgroup (closure A) = fixingSubgroup A`, and closedness of `fixingSubgroup A` under any point-evaluation-continuous topology on `X ≃ₜ X` (including the forward and bilateral compact-open topologies); disjoint-support commutativity and commutator support bounds.
3. **Normal subgroup structure, restriction-extension isomorphisms, and real-line witnesses**: normality of `Homeomorph.compactSupportSubgroup`, conjugation isomorphism `Homeomorph.compactSupportCongr`, compact-space collapse `compactSupportSubgroup_eq_top`, Hausdorff rigid-stabilizer decomposition `compactSupportSubgroup_eq_iSup_rigidStabilizer`, setwise-stabilizer restriction `Homeomorph.setwiseStabilizerRestrictMonoidHom`, injective rigid restriction `Homeomorph.rigidStabilizerRestrictMonoidHom`, the open-piece extension-by-identity isomorphism `Homeomorph.rigidStabilizerExtendMulEquiv`, and nontrivial properness on `ℝ` via `Homeomorph.addRight 1` and the explicit piecewise affine bump `Homeomorph.realBumpHomeomorph`.

**Main declarations**

- `Homeomorph.movedPts`, `Homeomorph.topologicalSupport`, `Homeomorph.HasCompactTopologicalSupport`, `Homeomorph.compactSupportSubgroup`, `Homeomorph.fixingSubgroup`, `Homeomorph.rigidStabilizer`.
- `Homeomorph.movedPts_homeoCongr`, `Homeomorph.topologicalSupport_homeoCongr`, `Homeomorph.fixingSubgroup_map_homeoCongr`, `Homeomorph.rigidStabilizer_map_homeoCongr`, `Homeomorph.topologicalSupport_subset_iff_mem_rigidStabilizer`, `Homeomorph.fixingSubgroup_closure_eq`, `Homeomorph.isClosed_fixingSubgroup`, `Homeomorph.isClosed_fixingSubgroup_compactOpen`, `Homeomorph.isClosed_fixingSubgroup_bilateral`, `Homeomorph.commute_of_disjoint_movedPts`, `Homeomorph.commute_of_disjoint_topologicalSupport`, `Homeomorph.movedPts_commutator_subset_left`, `Homeomorph.movedPts_commutator_subset_right`, `Homeomorph.topologicalSupport_commutator_subset_left`, `Homeomorph.topologicalSupport_commutator_subset_right`.
- `Homeomorph.instNormalCompactSupportSubgroup`, `Homeomorph.compactSupportCongr`, `Homeomorph.compactSupportSubgroup_eq_top`, `Homeomorph.mem_compactSupportSubgroup_iff_exists_isCompact_mem_rigidStabilizer`, `Homeomorph.compactSupportSubgroup_eq_iSup_rigidStabilizer`.
- `Homeomorph.restrictSetHomeomorph`, `Homeomorph.setwiseStabilizerRestrictMonoidHom`, `Homeomorph.rigidStabilizerRestrictMonoidHom`, `Homeomorph.rigidStabilizerRestrictMonoidHom_injective`, `Homeomorph.rigidStabilizerRestrictToSubspaceMonoidHom`, `Homeomorph.extendOpenRigidHomeomorph`, `Homeomorph.rigidStabilizerExtendMulEquiv`.
- `Homeomorph.realBumpHomeomorph`, `Homeomorph.addRight_one_notMem_compactSupportSubgroup`, `Homeomorph.compactSupportSubgroup_real_ne_top`, `Homeomorph.realBumpHomeomorph_mem_compactSupportSubgroup`, `Homeomorph.instNontrivialCompactSupportSubgroupReal`, `Homeomorph.exists_hasCompactTopologicalSupport_real`, `Homeomorph.exists_not_hasCompactTopologicalSupport_real`.

**Literature-linked results**

- *theorem, exact match* — Moved points, closed topological support, fixing subgroups, rigid stabilizers, normal subgroup of compactly supported homeomorphisms, and open-subset extension isomorphism. (10 declarations; Engelking 1989)
- *theorem, exact match* — Closure, product, and conjugation laws for topological supports and openness of moved-point sets in Hausdorff spaces. (5 declarations; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


