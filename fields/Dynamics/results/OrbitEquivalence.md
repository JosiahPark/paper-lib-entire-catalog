# Orbit Equivalence

Area `PaperLib.Dynamics.OrbitEquivalence` of DeepMind's PaperLib: 18 modules, 631 public theorems, 251 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Allostery` | 60 | Profinite Inverse Limits and Allosteric Actions |
| `AperiodicBorelBratteli` | 5 | Borel Bratteli–Vershik Realization of Aperiodic Borel Automorphisms |
| `BorelEquivalence` | 76 | Countable Borel Equivalence Relations and Full Pseudogroups |
| `BowenFranks` | 19 | Parry–Sullivan Determinant and Bowen–Franks Group |
| `BratteliMeasure` | 12 | Tail-Invariant Measures on Stationary Generalized Bratteli Diagrams |
| `ClopenCastle` | 26 | Clopen Castles, Almost Finiteness, and Kakutani–Rokhlin Partitions |
| `DimensionGroup` | 24 | Dynamical Comparison and Coinvariant Dimension Groups |
| `ErgodicMatching` | 12 | Finite Borel Transversals and Ergodic Partial Matching |
| `EssentiallyFree` | 42 | Free and Essentially Free Countable Borel Equivalence Relations |
| `FiniteSubset` | 49 | Nonempty Finite-Subset Relations, Kaya's Reduction, and Wreath-Product Actions |
| `FlowEquivalence` | 21 | Suspension Flows, Flow Equivalence, and Discrete Kakutani Tower Expansions |
| `FullGroup` | 67 | Topological Full Groups and Continuous Orbit Equivalence |
| `GeneralizedBratteli` | 30 | Generalized Bratteli Diagrams and Path Spaces |
| `MassTransport` | 51 | Mass Transport Principle and Turbo-Rokhlin Coloring |
| `Profinite` | 56 | Essential Freeness, Profinite Actions, and Dynamical Comparison |
| `ShiftEquivalence` | 34 | Categorical, Module, and Matrix Shift Equivalence |
| `VershikInvariance` | 2 | Measure Preservation for Vershik Transformations under Cylinder Tail Invariance |
| `VershikSystem` | 45 | Ordered Generalized Bratteli Diagrams and Vershik Transformations |

### Profinite Inverse Limits and Allosteric Actions

`PaperLib.Dynamics.OrbitEquivalence.Allostery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/Allostery.lean) · 60 public theorems · 19 definitions · 1,464 lines

We develop inverse diagrams of finite group actions (`MulAction.InverseDiagram`), their profinite inverse limits (`Limit`) and Kolmogorov projective limit probability measures (`limitMeasure`), equivalences between levelwise transitivity with uniform marginals, minimality, unique ergodicity, and (under full support) ergodicity (plus a sharpness counterexample), allosteric actions (`MulAction.IsAllosteric`) and groups (`Group.IsAllosteric`, `Group.IsAllostericProfinite`), non-allostery obstructions, and Joseph's profinite allosteric criterion (`MulAction.cosetInverseDiagram_isAllosteric`, `Group.isAllostericProfinite_of_criterion`) with Brouwer Cantor homeomorphisms.

**Main declarations**

- `MulAction.InverseDiagram`, `MulAction.InverseDiagram.Limit`, `MulAction.InverseDiagram.proj`, `MulAction.InverseDiagram.isProfiniteAction`, `MulAction.InverseDiagram.limitMeasure`.
- `MulAction.InverseDiagram.profinite_minimality_unique_ergodicity_iff`, `MulAction.InverseDiagram.tfae_profinite_of_forall_measure_singleton_pos`, `MulAction.InverseDiagram.exists_ergodic_not_isMinimal_of_measure_singleton_eq_zero`.
- `MulAction.IsAllosteric`, `MulAction.IsAllosteric.not_isAlmostFinite`, `MulAction.not_isAllosteric_of_commGroup`, `MulAction.not_isAllosteric_of_finite`, `Group.IsAllosteric`, `Group.IsAllostericProfinite`.
- `MulAction.cosetInverseDiagram`, `MulAction.cosetLimitMeasure`, `MulAction.index_cosetSubgroup_eq_prod_of_pairwise_coprime`, `MulAction.cosetQuotientEquivPiOfPairwiseCoprime`, `MulAction.multipliable_and_tprod_le_prod_one_sub`, `MulAction.cosetInverseDiagram_isAllosteric_of_prod_ge`, `MulAction.cosetInverseDiagram_isAllosteric`, `MulAction.cosetInverseDiagram_homeomorph_cantor_of_infinite`, `Group.isAllostericProfinite_of_criterion`.

**Literature-linked results**

- *theorem, close match* — Establishes equivalence of levelwise transitivity, minimality, unique ergodicity, and ergodicity (under full support) for profinite actions, absence of allostery for abelian and finite groups, and profinite coset-action criteria. (9 declarations; Kerr & Li 2016; Ribes & Zalesskii 2000; Abért, Glasner & Virág 2014)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Ribes & Zalesskii 2000](https://doi.org/10.1007/978-3-662-04097-3), *Profinite Groups*; [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Abért, Glasner & Virág 2014](https://doi.org/10.1215/00127094-2410064), *Kesten's theorem for invariant random subgroups*


### Borel Bratteli–Vershik Realization of Aperiodic Borel Automorphisms

`PaperLib.Dynamics.OrbitEquivalence.AperiodicBorelBratteli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/AperiodicBorelBratteli.lean) · 5 public theorems · 33 definitions · 1,476 lines

Proves the Borel Bratteli–Vershik realization theorem for aperiodic Borel automorphisms of standard Borel spaces (Dougherty, Jackson, and Kechris 1994; Bezuglyi, Dooley, and Kwiatkowski 2006) via finite Borel graph colorings, nested vanishing marker sections, and zero-dimensional Polish Kakutani–Rokhlin towers.

**Main declarations**

- `Dynamics.exists_borel_complete_section_of_aperiodic`: `N`-separated, `(2 * N)`-syndetic Borel complete sections for aperiodic Borel automorphisms.
- `Dynamics.exists_nested_vanishing_complete_sections`: antitone bi-recurrent Borel complete sections starting at `Set.univ` with empty intersection.
- `Dynamics.borel_bratteli_vershik_model_vanishing`: Borel conjugacy of any nonempty aperiodic standard Borel automorphism to a Vershik map with empty maximal and minimal path sets.
- `Dynamics.borel_bratteli_vershik_model`: Borel Bratteli–Vershik realization of any nonempty aperiodic standard Borel automorphism.
- `Dynamics.not_exists_borel_bratteli_vershik_model_id_int`: sharpness showing `MeasurableEquiv.refl ℤ` admits no Bratteli–Vershik realization with `B.maxPaths ≠ Set.univ`.

**Literature-linked results**

- *theorem, close match* — Proves the Dougherty–Jackson–Kechris bounded-return and vanishing Borel marker lemma and deduces the Borel generalized Bratteli–Vershik realization theorem for arbitrary nonempty aperiodic Borel automorphisms. (5 declarations; Dougherty, Jackson & Kechris 1994; Bezuglyi, Kwiatkowski, Medynets & Solomyak 2009; Herman, Putnam & Skau 1992)

**Sources**: [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Putnam 2018](https://doi.org/10.1090/ulect/070), *Cantor Minimal Systems*; [Dougherty, Jackson & Kechris 1994](https://doi.org/10.1090/s0002-9947-1994-1149121-0), *The Structure of Hyperfinite Borel Equivalence Relations*; [Bezuglyi, Kwiatkowski, Medynets & Solomyak 2009](https://doi.org/10.1017/s0143385709000443), *Invariant measures on stationary Bratteli diagrams*; [Herman, Putnam & Skau 1992](https://doi.org/10.1142/s0129167x92000382), *Ordered Bratteli diagrams, dimension groups and topological dynamics*


### Countable Borel Equivalence Relations and Full Pseudogroups

`PaperLib.Dynamics.OrbitEquivalence.BorelEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/BorelEquivalence.lean) · 76 public theorems · 21 definitions · 1,013 lines

This module develops countable Borel and countably measurably generated equivalence relations, the full pseudogroup `[[E]]` and Borel full group `[E]`, invariance and ergodicity of measures, bridges to countable group actions and the dyadic tail relation `E₀`, and functoriality under measurable orbit equivalence.

**Main declarations**

- `MeasurableEquiv.instGroup`: group structure under composition on `X ≃ᵐ X`.
- `Setoid.IsCountableBorel`: countable Borel equivalence relations.
- `Setoid.IsCountablyMeasurablyGenerated`: countably measurably generated equivalence relations, with `Setoid.IsCountablyMeasurablyGenerated.isCountableBorel`.
- `TauCeti.instIsCountablyMeasurablyGeneratedEZero`, `TauCeti.instIsCountableBorelEZero`: the dyadic tail relation `E₀` on `ℕ → Bool` is countably measurably generated and countable Borel.
- `Setoid.PartialBorelEquiv`, `Setoid.borelFullGroup`: the full pseudogroup `[[E]]` and Borel full group `[E]`.
- `Setoid.IsMeasurePreserving`, `Setoid.IsInvariantSet`, `Setoid.IsErgodic`: measure preservation, set invariance, and ergodicity for setoids, bridged to countable group actions.
- `Setoid.MeasurableOrbitEquiv`: measurable orbit equivalence and transfer of `[[E]]`, `[E]`, measure preservation, and ergodicity.

**Literature-linked results**

- *theorem, exact match* — Establishes full-pseudogroup closure properties, equivalence between setoid and group-action measure preservation and ergodicity, and invariance of Borelfull groups, measure preservation, and ergodicity under measurable orbit equivalence. (7 declarations; Kechris & Miller 2004; Jackson, Kechris & Louveau 2002; Feldman & Moore 1977)

**Sources**: [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Jackson, Kechris & Louveau 2002](https://doi.org/10.1142/s0219061302000138), *Countable Borel equivalence relations*; [Feldman & Moore 1977](https://doi.org/10.1090/s0002-9947-1977-0578656-4), *Ergodic Equivalence Relations, Cohomology, and Von Neumann Algebras. I*


### Parry–Sullivan Determinant and Bowen–Franks Group

`PaperLib.Dynamics.OrbitEquivalence.BowenFranks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/BowenFranks.lean) · 19 public theorems · 7 definitions · 427 lines

This file defines the Parry–Sullivan determinant $\mathrm{PS}(A) = \det(I - A)$ and the Bowen–Franks group $\mathrm{BF}(A) = \mathbb{Z}^I / (I - A)\mathbb{Z}^I$ of a finite integer matrix $A$, together with Parry–Sullivan edge subdivision $A \mapsto A'$, and proves their invariance under elementary strong shift equivalence ($RS \leftrightarrow SR$) and edge subdivision.

**Main declarations**

- `Matrix.parrySullivanDet`: the Parry–Sullivan determinant $\det(1 - A)$ of an integer matrix.
- `Matrix.BowenFranks`: the Bowen–Franks abelian cokernel $(I \to \mathbb{Z}) \mathbin{/} \mathrm{range}(1 - A)$.
- `Matrix.bowenFranksMk`: the canonical quotient homomorphism $(I \to \mathbb{Z}) \to+ \mathrm{BowenFranks}\,A$.
- `Matrix.edgeSubdivision`: the Parry–Sullivan edge subdivision of $A \in M_n(\mathbb{Z})$ at entry $(i_0, j_0)$.
- `Matrix.parrySullivanDet_mul_comm`: invariance $\mathrm{PS}(RS) = \mathrm{PS}(SR)$ under elementary strong shift equivalence.
- `Matrix.bowenFranksMulCommEquiv`: explicit group isomorphism $\mathrm{BF}(RS) \simeq+ \mathrm{BF}(SR)$ induced by $v \mapsto Sv$ and $w \mapsto Rw$.
- `Matrix.parrySullivanDet_edgeSubdivision`: invariance $\mathrm{PS}(A') = \mathrm{PS}(A)$ under Parry–Sullivan edge subdivision.
- `Matrix.bowenFranksEdgeSubdivisionEquiv`: explicit group isomorphism $\mathrm{BF}(A') \simeq+ \mathrm{BF}(A)$ under Parry–Sullivan edge subdivision.

**Literature-linked results**

- *theorem, exact match* — Proves invariance of both the Parry–Sullivan determinant det(I - AB) = det(I - BA) and the Bowen–Franks group under product commutation (elementary strong shift equivalence) and graph edge subdivision. (5 declarations; Bowen & Franks 1977; Parry & Sullivan 1975; Franks 1984)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Bowen & Franks 1977](https://doi.org/10.2307/1971159), *Homology for Zero-Dimensional Nonwandering Sets*; [Parry & Sullivan 1975](https://doi.org/10.1016/0040-9383(75)90012-9), *A topological invariant of flows on 1-dimensional spaces*; [Franks 1984](https://doi.org/10.1017/s0143385700002261), *Flow equivalence of subshifts of finite type*


### Tail-Invariant Measures on Stationary Generalized Bratteli Diagrams

`PaperLib.Dynamics.OrbitEquivalence.BratteliMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/BratteliMeasure.lean) · 12 public theorems · 22 definitions · 874 lines

This module defines stationary generalized Bratteli diagrams, tail-invariant Borel measures on generalized Bratteli path spaces, and the Kolmogorov projective-limit construction of the canonical `σ`-finite tail-invariant measure associated with a positive left Perron eigenvector of the stationary incidence matrix, together with total-mass, finiteness, atomlessness, and countable-Perron existence theorems.

**Main declarations**

- `Dynamics.StationaryGeneralizedBratteli`: stationary generalized Bratteli diagram with common countably infinite vertex type `V` and countable edge type `E` across all levels.
- `Dynamics.StationaryGeneralizedBratteli.toDiagram`: underlying `GeneralizedBratteliDiagram`.
- `Dynamics.StationaryGeneralizedBratteli.incidenceMat`: real incidence matrix `w v ↦ (B.toDiagram.incidenceMatrix 0 w v : ℝ)`.
- `Dynamics.IsTailInvariantMeasure`: cylinder tail-invariance of a Borel measure on `PathSpace B`.
- `Dynamics.StationaryGeneralizedBratteli.tailInvariantMeasure`: canonical `σ`-finite tail-invariant measure constructed from a positive left `lam`-eigenvector `l` via `MeasureTheory.projectiveLimitExtension` on each initial-vertex fiber `vertexCylinder w` and `Measure.sum`.
- `Dynamics.StationaryGeneralizedBratteli.tailInvariantMeasure_prefixCylinder`, `Dynamics.StationaryGeneralizedBratteli.tailInvariantMeasure_vertexCylinder`, `Dynamics.StationaryGeneralizedBratteli.isTailInvariantMeasure_tailInvariantMeasure`, `Dynamics.StationaryGeneralizedBratteli.instSigmaFiniteTailInvariantMeasure`, `Dynamics.StationaryGeneralizedBratteli.tailInvariantMeasure_univ`, `Dynamics.StationaryGeneralizedBratteli.isFiniteMeasure_tailInvariantMeasure_iff`.
- `Dynamics.StationaryGeneralizedBratteli.noAtoms_tailInvariantMeasure_of_bdd`, `Dynamics.StationaryGeneralizedBratteli.noAtoms_tailInvariantMeasure_of_summable`: atomlessness (`NullSingletonClass`) when `1 < lam` and `l` is bounded above or summable.
- `Dynamics.StationaryGeneralizedBratteli.exists_tailInvariantMeasure_of_isRecurrentMat`: existence of a positive left Perron eigenvector and associated `σ`-finite tail-invariant measure when `B.incidenceMat` has finite powers, is irreducible, has Perron value `lam`, and is `lam`-recurrent.

**Literature-linked results**

- *theorem, close match* — Proves prefix- and vertex-cylinder formulas, σ-finiteness, tail invariance, finiteness and non-atomicity criteria, and existence of tail-invariant measures from countable Perron–Frobenius eigenvectors. (6 declarations; Bezuglyi, Kwiatkowski, Medynets & Solomyak 2009; Bezuglyi, Kwiatkowski, Medynets & Solomyak 2012)

**Sources**: [Putnam 2018](https://doi.org/10.1090/ulect/070), *Cantor Minimal Systems*; [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Bezuglyi, Kwiatkowski, Medynets & Solomyak 2009](https://doi.org/10.1017/s0143385709000443), *Invariant measures on stationary Bratteli diagrams*; [Bezuglyi, Kwiatkowski, Medynets & Solomyak 2012](https://doi.org/10.1090/s0002-9947-2012-05744-8), *Finite rank Bratteli diagrams: Structure of invariant measures*


### Clopen Castles, Almost Finiteness, and Kakutani–Rokhlin Partitions

`PaperLib.Dynamics.OrbitEquivalence.ClopenCastle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/ClopenCastle.lean) · 26 public theorems · 7 definitions · 1,006 lines

This module formalizes clopen towers and clopen castle partitions for continuous group actions by homeomorphisms on topological spaces, Kerr's exact clopen almost finiteness via `(K, ε)`-invariant finite tower shapes, dynamical subequivalence of clopen subsets, and the Kakutani–Rokhlin clopen castle decomposition theorem for minimal `ℤ`-actions on infinite compact Hausdorff zero-dimensional spaces.

**Main declarations**

- `MulAction.ClopenTower`: a clopen base set and finite group shape whose translated levels are pairwise disjoint.
- `MulAction.ClopenCastle`: a finite family of nonempty clopen towers whose disjoint supports partition the ambient space.
- `MulAction.IsFoelnerShape`: `(K, ε)`-invariance of a finite shape inside a group `G`.
- `MulAction.IsAlmostFinite`: exact clopen almost finiteness of a continuous group action.
- `MulAction.DynamicallySubequiv`: dynamical subequivalence of clopen subsets by piecewise group translations.
- `MulAction.isCancelSMul_multiplicative_int_of_isMinimal`: freeness of any minimal continuous `ℤ`-action on an infinite `T₁` space.
- `MulAction.exists_interval_clopenCastle_of_isMinimal`: Kakutani–Rokhlin interval clopen castle partition of height at least `N` for a minimal `ℤ`-action on an infinite compact Hausdorff zero-dimensional space.
- `MulAction.isAlmostFinite_multiplicative_int_of_isMinimal`: exact clopen almost finiteness for minimal `ℤ`-actions on infinite compact Hausdorff zero-dimensional spaces.

**Literature-linked results**

- *theorem, exact match* — Proves the Kakutani–Rokhlin clopen castle decomposition theorem for minimal ℤ-actions on infinite compact Hausdorff zero-dimensional spaces and deduces exact clopen almost finiteness. (6 declarations; Kerr 2020; Putnam 2018; Giordano, Putnam & Skau 1995)

**Sources**: [Putnam 2018](https://doi.org/10.1090/ulect/070), *Cantor Minimal Systems*; [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Kerr 2020](https://doi.org/10.4171/jems/995), *Dimension, comparison, and almost finiteness*; [Giordano, Matui, Putnam & Skau 2009](https://doi.org/10.1007/s00222-009-0213-7), *Orbit equivalence for Cantor minimal Z^d-systems*; [Giordano, Putnam & Skau 1995](https://doi.org/10.1515/crll.1995.469.51), *Topological orbit equivalence and C*-crossed products*


### Dynamical Comparison and Coinvariant Dimension Groups

`PaperLib.Dynamics.OrbitEquivalence.DimensionGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/DimensionGroup.lean) · 24 public theorems · 11 definitions · 966 lines

We formalize the bridge from topological full groups to dynamical subequivalence, Kerr's dynamical comparison theorem for continuous actions satisfying exact clopen almost finiteness (establishing both existence of invariant Borel probability measures and full-group involutions witnessing dynamical subequivalence from strict measure inequalities), the coinvariant dimension group `K⁰(X, φ) = LocallyConstant X ℤ ⧸ coboundarySubgroup X` of a continuous `ℤ`-action, and the Giordano–Putnam–Skau characterization of strict positivity on invariant Borel probability measures in `K⁰(X, φ)` for minimal `ℤ`-actions on infinite compact metrizable zero-dimensional Borel spaces.

**Main declarations**

- `MulAction.DynamicallySubequiv.of_mem_topologicalFullGroup`: if `g ∈ topologicalFullGroup G X` maps a clopen set `A` into a clopen set `B` on a compact space, then `DynamicallySubequiv G A B`.
- `MulAction.exists_isProbabilityMeasure_smulInvariantMeasure`: every continuous action of a group `G` satisfying exact clopen almost finiteness on a nonempty compact metrizable Borel space admits a `G`-invariant Borel probability measure.
- `MulAction.exists_involution_mem_topologicalFullGroup_of_measure_lt`: Kerr's dynamical comparison via involutions in `topologicalFullGroup G X` whenever `μ A < μ B` for all `G`-invariant Borel probability measures `μ`.
- `MulAction.dynamicallySubequiv_of_measure_lt`: Kerr's dynamical comparison `DynamicallySubequiv` conclusion under strict inequality on all `G`-invariant Borel probability measures.
- `MulAction.coboundaryHom`: integer coboundary homomorphism `h ↦ h - h ∘ φ⁻¹` on `LocallyConstant X ℤ`.
- `MulAction.coboundarySubgroup`: range of `MulAction.coboundaryHom` in `LocallyConstant X ℤ`.
- `MulAction.CoinvariantGroup`: quotient abelian group `LocallyConstant X ℤ ⧸ coboundarySubgroup X`.
- `MulAction.coinvariantMk`: canonical quotient homomorphism `LocallyConstant X ℤ →+ CoinvariantGroup X`.
- `MulAction.clopenClass`: class `[1_A] ∈ CoinvariantGroup X` of a clopen subset `A : Clopens X`.
- `MulAction.measure_lt_forall_iff_exists_clopenClass_sub_eq`: Giordano–Putnam–Skau strict positivity characterization in `CoinvariantGroup X` for minimal `ℤ`-actions on infinite compact metrizable zero-dimensional Borel spaces.

**Literature-linked results**

- *theorem, exact match* — Proves Kerr's dynamical comparison theorem (strict inequality across all invariant Borel probability measures implies dynamical subequivalence via an involution in the topological full group) and invariance of coinvariant classes under the topological full group. (5 declarations; Kerr 2020; Giordano, Putnam & Skau 1995; Giordano, Matui, Putnam & Skau 2009)

**Sources**: [Putnam 2018](https://doi.org/10.1090/ulect/070), *Cantor Minimal Systems*; [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Giordano, Putnam & Skau 1995](https://doi.org/10.1515/crll.1995.469.51), *Topological orbit equivalence and C*-crossed products*; [Giordano, Matui, Putnam & Skau 2009](https://doi.org/10.1007/s00222-009-0213-7), *Orbit equivalence for Cantor minimal Z^d-systems*; [Kerr 2020](https://doi.org/10.4171/jems/995), *Dimension, comparison, and almost finiteness*


### Finite Borel Transversals and Ergodic Partial Matching

`PaperLib.Dynamics.OrbitEquivalence.ErgodicMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/ErgodicMatching.lean) · 12 public theorems · 4 definitions · 545 lines

This module constructs canonical Borel transversals and measurable minimum selectors for finite countably measurably generated equivalence relations, proves the constant-cardinality counting disintegration identity for measure-preserving finite equivalence relations, and establishes the ergodic partial matching theorem on finite measure spaces.

**Main declarations**

- `Setoid.minTransversal`, `Setoid.minProj`: canonical Borel transversal and measurable selector for finite equivalence relations.
- `Setoid.measure_preimage_minProj_eq`, `Setoid.measure_univ_eq_mul_minTransversal`: constant-cardinality disintegration along `Setoid.minProj`.
- `Setoid.IsErgodic.exists_partialBorelEquiv_ae_eq`: ergodic partial matching theorem on finite measure spaces.

**Literature-linked results**

- *theorem, exact match* — Proves Borel measurability and uniform class-size measure identities for finite transversals, together with the ergodic partial matching theorem producing a partial Borel equivalence in [[E]] transporting A onto B up to null sets whenever μ(A) = μ(B). (5 declarations; Kechris & Miller 2004; Dye 1959; Connes, Feldman & Weiss 1981)

**Sources**: [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Feldman & Moore 1977](https://doi.org/10.1090/s0002-9947-1977-0578656-4), *Ergodic Equivalence Relations, Cohomology, and Von Neumann Algebras. I*; [Dye 1959](https://doi.org/10.2307/2372852), *On Groups of Measure Preserving Transformations. I*; [Connes, Feldman & Weiss 1981](https://doi.org/10.1017/s014338570000136x), *An amenable equivalence relation is generated by a single transformation*


### Free and Essentially Free Countable Borel Equivalence Relations

`PaperLib.Dynamics.OrbitEquivalence.EssentiallyFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/EssentiallyFree.lean) · 42 public theorems · 10 definitions · 1,127 lines

This module develops free countable Borel equivalence relations (`Setoid.IsFreeBorel`), essentially free equivalence relations (`Setoid.IsEssentiallyFree`), finite-index and countable-index subrelations (`Setoid.HasFiniteIndex`, `Setoid.HasCountableIndex`), countable disjoint sums (`Setoid.disjointSum`), and structural criteria for essential freeness:

1. **Standard Borel permanence and Borel generators**: `MeasureTheory.standardBorelSpace_sigma` establishes `StandardBorelSpace (Σ i, X i)` for countable families of standard Borel spaces; `Setoid.IsCountableBorel.exists_measurable_generators_id` (and `Setoid.IsCountableBorel.isCountablyMeasurablyGenerated`) shows every countable Borel equivalence relation on a standard Borel space is generated by countably many Borel maps starting with `id`.
2. **Freeness and essential freeness**: characterization of `Setoid.IsFreeBorel` across arbitrary group universes (`Setoid.isFreeBorel_of_action`), transfer along measurable orbit equivalences (`Setoid.MeasurableOrbitEquiv.isFreeBorel_iff`), Kechris's equivalence between essential freeness and Borel reducibility to a free CBER on a standard Borel space (`Setoid.isEssentiallyFree_of_borelReducible`, `Setoid.isEssentiallyFree_iff_exists_free_borelReducible`), and closure under Borel reducibility (`Setoid.BorelReducible.isEssentiallyFree`).
3. **Countable disjoint sums and index notions**: closure of `Setoid.IsCountableBorel` and `Setoid.IsEssentiallyFree` under countable disjoint sums via the weak direct product of the acting groups (`Setoid.isCountableBorel_disjointSum`, `Setoid.isEssentiallyFree_disjointSum`), plus `Setoid.HasFiniteIndex`, `Setoid.HasCountableIndex`, and `Setoid.forall_hasCountableIndex_isEssentiallyFree_iff`.
4. **Domain-authentic benchmarks**: `TauCeti.eZero` is a free non-smooth CBER (`TauCeti.isFreeBorel_eZero`, `TauCeti.isEssentiallyFree_eZero`), a `Fin 3` relation with unequal class sizes separates `Setoid.IsEssentiallyFree` from `Setoid.IsFreeBorel`, and `(⊥ : Setoid ℕ)` vs `(⊤ : Setoid ℕ)` separates `Setoid.HasCountableIndex` from `Setoid.HasFiniteIndex`.

**Main declarations**

- `MeasureTheory.standardBorelSpace_sigma`: standard Borel permanence for countable unions.
- `Setoid.IsCountableBorel.exists_measurable_generators_id`, `Setoid.IsCountableBorel.isCountablyMeasurablyGenerated`: Borel generator sequences (`g 0 = id`).
- `Setoid.IsFreeBorel`, `Setoid.isFreeBorel_of_action`, `Setoid.IsFreeBorel.isCountableBorel`, `Setoid.isFreeBorel_bot`, `Setoid.MeasurableOrbitEquiv.isFreeBorel_iff`: free CBERs.
- `Setoid.IsEssentiallyFree`, `Setoid.isEssentiallyFree_of_borelBireducible`, `Setoid.IsFreeBorel.isEssentiallyFree`, `Setoid.isEssentiallyFree_of_borelReducible`, `Setoid.isEssentiallyFree_iff_exists_free_borelReducible`, `Setoid.BorelReducible.isEssentiallyFree`, `Setoid.BorelBireducible.isEssentiallyFree_iff`: essential freeness and reducibility equivalences.
- `Setoid.HasFiniteIndex`, `Setoid.hasFiniteIndex_iff_finite_quotient`, `Setoid.HasCountableIndex`, `Setoid.hasCountableIndex_bot_of_isCountableBorel`, `Setoid.forall_hasCountableIndex_isEssentiallyFree_iff`: finite- and countable-index extensions.
- `Setoid.disjointSum`, `Setoid.isCountableBorel_disjointSum`, `Setoid.isEssentiallyFree_disjointSum`: countable disjoint sums and essential-freeness closure.
- `TauCeti.isFreeBorel_eZero`, `TauCeti.isEssentiallyFree_eZero`: non-smooth free CBER witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves closure of essential freeness under downward Borel reducibility and disjoint sums, freeness of E₀, and strict separation between free Borel and essentially free equivalence relations. (8 declarations; Jackson, Kechris & Louveau 2002; Dougherty, Jackson & Kechris 1994; Feldman & Moore 1977)

**Sources**: [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Jackson, Kechris & Louveau 2002](https://doi.org/10.1142/s0219061302000138), *Countable Borel equivalence relations*; [Dougherty, Jackson & Kechris 1994](https://doi.org/10.1090/s0002-9947-1994-1149121-0), *The Structure of Hyperfinite Borel Equivalence Relations*; [Feldman & Moore 1977](https://doi.org/10.1090/s0002-9947-1977-0578656-4), *Ergodic Equivalence Relations, Cohomology, and Von Neumann Algebras. I*


### Nonempty Finite-Subset Relations, Kaya's Reduction, and Wreath-Product Actions

`PaperLib.Dynamics.OrbitEquivalence.FiniteSubset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/FiniteSubset.lean) · 49 public theorems · 7 definitions · 1,303 lines

This module develops the standard Borel space of nonempty finite subsets and its finite-subset equivalence relation `R^{\mathrm{fin}}`, Kaya's reduction from finite-index extensions, and the wreath-product free-action argument showing that finite-index extensions of essentially free countable Borel equivalence relations are essentially free:

1. **Nonempty Borel finite subsets and image/filter measurability**: `Descriptive.NonemptyBorelFinset` carries the standard Borel subspace σ-algebra of nonempty elements of `Descriptive.BorelFinset X` (`Descriptive.standardBorelSpace_nonemptyBorelFinset`). We prove general measurability criteria for filtered subsets (`Descriptive.measurable_borelFinset_filter`), image maps (`Descriptive.measurable_borelFinset_image`, `Descriptive.NonemptyBorelFinset.measurable_image`), and piecewise maps on countable measurable partitions (`Descriptive.measurable_of_countable_partition`).
2. **Finite-subset relation `R^{\mathrm{fin}}` and Kaya's reduction**: `Setoid.finRel R` equates two nonempty finite subsets `a, b : Descriptive.NonemptyBorelFinset X` when they intersect the same `R`-equivalence classes. We establish functoriality under Borel reducibility (`Setoid.BorelReducible.finRel`) and Kaya's finite-subset reduction `F ≤_B E^{\mathrm{fin}}` when `E` is Borel, `F` is countable Borel, and `E` has finite index in `F` (`Setoid.HasFiniteIndex.borelReducible_finRel`).
3. **Distinct-class tuple spaces and permutation wreath products**: For an equivalence relation `Q` on `Y` and `n : ℕ`, `Setoid.distinctClassTupleSet Q n` is the standard Borel subspace `D_n ⊆ Fin n → Y` of tuples whose coordinates lie in distinct `Q`-classes. When `Q = MulAction.orbitRel Γ Y` for a free measurable countable group action, the wreath product `TauCeti.WreathProduct Γ (Fin n)` acts freely and Borel-measurably on `D_n` (`Setoid.isFreeBorel_orbitRel_distinctClassTupleSet`), two tuples are orbit-equivalent iff they represent the same `Q`-classes (`Setoid.orbitRel_distinctClassTupleSet_iff`), and choosing the `BorelLE`-least element of each `Q`-class met by `a ∈ NonemptyBorelFinset Y` reduces `Q.finRel` to `⨁ k : ℕ, R_{k + 1}` (`Setoid.finRel_borelReducible_disjointSum_wreath`).
4. **Finite-index preservation of essential freeness**: `Setoid.IsEssentiallyFree.of_hasFiniteIndex` combines Kaya's reduction, functoriality, the wreath-product reduction, and closure under countable disjoint sums and Borel reducibility.
5. **Domain-authentic witnesses**: Benchmarks on `TauCeti.eZero` verify `Setoid.finRel` behavior on singletons/pairs (`Setoid.finRel_eZero_singleton_flip_pos`, `Setoid.not_finRel_eZero_const_false_true`), nonemptiness of `distinctClassTupleSet TauCeti.eZero 2` (`Setoid.mem_distinctClassTupleSet_eZero_two`), essential freeness and non-smoothness of the index-2 extension of `TauCeti.eZero × ⊥` on `(ℕ → Bool) × Bool` (`Setoid.isEssentiallyFree_eZero_prod_fst`, `Setoid.not_isSmooth_eZero_prod_fst`).

**Main declarations**

- `Descriptive.NonemptyBorelFinset`, `Descriptive.NonemptyBorelFinset.pair`, `Descriptive.NonemptyBorelFinset.measurableEmbedding_toBorelFinset`, `Descriptive.NonemptyBorelFinset.measurable_toBorelFinset`, `Descriptive.NonemptyBorelFinset.standardBorelSpace_nonemptyBorelFinset`, `Descriptive.NonemptyBorelFinset.image`, `Descriptive.NonemptyBorelFinset.measurable_image`: standard Borel space of nonempty finite subsets and Borel functoriality.
- `Setoid.finRel`, `Setoid.finRel_iff_forall_exists`, `Setoid.finRel_image_iff`, `Setoid.BorelReducible.finRel`, `Setoid.HasFiniteIndex.borelReducible_finRel`: the finite-subset equivalence relation `R^{\mathrm{fin}}`, functoriality, and Kaya's reduction.
- `Setoid.distinctClassTupleSet`, `Setoid.standardBorelSpace_distinctClassTupleSet`, `Setoid.isFreeBorel_orbitRel_distinctClassTupleSet`, `Setoid.orbitRel_distinctClassTupleSet_iff`, `Setoid.finRel_borelReducible_disjointSum_wreath`: wreath-product free actions on `D_n` and Borel linear-order reduction of `Q^{\mathrm{fin}}`.
- `Setoid.IsEssentiallyFree.of_hasFiniteIndex`: preservation of essential freeness under finite-index extensions.
- `Setoid.isCountableBorel_eZero_prod_bot`, `Setoid.isCountableBorel_eZero_prod_fst`, `Setoid.isEssentiallyFree_eZero_prod_bot`, `Setoid.hasFiniteIndex_eZero_pair`, `Setoid.eZero_pair_classes_ncard_eq_two`, `Setoid.isEssentiallyFree_eZero_prod_fst`, `Setoid.not_isSmooth_eZero_prod_bot`, `Setoid.not_isSmooth_eZero_prod_fst`: index-2 non-smooth Cantor product witness API.

**Literature-linked results**

- *theorem, exact match* — Proves Jackson–Kechris–Louveau closure of essential freeness under finite-index extensions by reducing finite-index superrelations to E^[&lt;∞] and decomposing E^[&lt;∞] into free wreath-product actions. (7 declarations; Jackson, Kechris & Louveau 2002; Harrington, Kechris & Louveau 1990; Dougherty, Jackson & Kechris 1994)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Jackson, Kechris & Louveau 2002](https://doi.org/10.1142/s0219061302000138), *Countable Borel equivalence relations*; [Harrington, Kechris & Louveau 1990](https://doi.org/10.1090/s0894-0347-1990-1057041-5), *A Glimm-Effros dichotomy for Borel equivalence relations*; [Dougherty, Jackson & Kechris 1994](https://doi.org/10.1090/s0002-9947-1994-1149121-0), *The Structure of Hyperfinite Borel Equivalence Relations*


### Suspension Flows, Flow Equivalence, and Discrete Kakutani Tower Expansions

`PaperLib.Dynamics.OrbitEquivalence.FlowEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/FlowEquivalence.lean) · 21 public theorems · 13 definitions · 988 lines

This file develops the topological suspension space $\Sigma_T = (X \times \mathbb{R}) / {\sim_T}$ and unit-speed suspension flow $\Phi^T$ of a homeomorphism $T : X \simeq_t X$, defines flow equivalence of homeomorphisms via orbit-preserving homeomorphisms of their suspension spaces with strictly increasing orientation-preserving time reparametrizations, and proves that every discrete Kakutani tower expansion $(\widehat{X}_\tau, \widehat{T}_\tau)$ over a locally constant roof function $\tau \ge 1$ on a compact Hausdorff space $X$ is flow equivalent to $(X, T)$.

**Main declarations**

- `Homeomorph.suspensionSetoid`: the equivalence relation $(x_1, t_1) \sim_T (x_2, t_2) \iff \exists k \in \mathbb{Z},\; x_2 = T^{-k}(x_1) \land t_2 = t_1 + k$ on $X \times \mathbb{R}$.
- `Homeomorph.SuspensionSpace`: the quotient suspension space $\Sigma_T = (X \times \mathbb{R}) / {\sim_T}$.
- `Homeomorph.suspensionMk`: the canonical quotient map $X \to \mathbb{R} \to \Sigma_T$.
- `Homeomorph.existsUnique_rep_Ico`: unique fundamental-domain representative in $X \times [0, 1)$.
- `Homeomorph.isOpenMap_quotientMk_suspension`: openness of the suspension quotient projection.
- `Homeomorph.suspensionFlow`: the continuous unit-speed suspension $\mathbb{R}$-flow on $\Sigma_T$.
- `Homeomorph.IsFlowEquivalent`: flow equivalence between two homeomorphisms.
- `Homeomorph.suspensionCongr`: suspension homeomorphism induced by a topological conjugacy.
- `Homeomorph.TowerSpace`: the discrete Kakutani tower space $\{(x, j) \in X \times \mathbb{N} : j < \tau(x)\}$.
- `Homeomorph.towerHomeomorph`: the discrete Kakutani tower homeomorphism $\widehat{T}_\tau$.
- `Homeomorph.isFlowEquivalent_towerHomeomorph`: flow equivalence $(\widehat{X}_\tau, \widehat{T}_\tau) \sim_{\mathrm{FE}} (X, T)$ for compact Hausdorff $X$.

**Literature-linked results**

- *theorem, exact match* — Proves compact Hausdorff topology of suspension spaces, equivalence-relation and conjugacy-invariance properties of flow equivalence, and Parry–Sullivan flow equivalence between a homeomorphism and its discrete tower expansion. (8 declarations; Parry & Sullivan 1975; Bowen & Franks 1977; Franks 1984)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Putnam 2018](https://doi.org/10.1090/ulect/070), *Cantor Minimal Systems*; [Parry & Sullivan 1975](https://doi.org/10.1016/0040-9383(75)90012-9), *A topological invariant of flows on 1-dimensional spaces*; [Bowen & Franks 1977](https://doi.org/10.2307/1971159), *Homology for Zero-Dimensional Nonwandering Sets*; [Franks 1984](https://doi.org/10.1017/s0143385700002261), *Flow equivalence of subshifts of finite type*


### Topological Full Groups and Continuous Orbit Equivalence

`PaperLib.Dynamics.OrbitEquivalence.FullGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/FullGroup.lean) · 67 public theorems · 11 definitions · 971 lines

We formalize topologically free group actions, locally constant orbit cocycles, topological full groups, clopen fiber decompositions and invariant-measure preservation on compact spaces, and functoriality of topological full groups under continuous orbit equivalence.

**Main declarations**

- `LocallyConstant.bind`: monadic dependent evaluation `x ↦ f (c x) x` of locally constant maps.
- `LocallyConstant.pairwiseDisjoint_fiberClopens`: clopen fibers of a locally constant map are pairwise disjoint.
- `LocallyConstant.sup_toFinset_range_fiberClopens`: on a compact space, the finitely many nonempty clopen fibers of a locally constant map form a partition of `⊤ : Clopens X`.
- `MulAction.IsTopologicallyFree`: topological freeness of a group action (`interior (fixedBy X g)` is empty for all `g ≠ 1`).
- `MulAction.IsOrbitCocycle`: predicate that `c : LocallyConstant X G` witnesses `φ x = c x • x`.
- `MulAction.topologicalFullGroup`: subgroup of `X ≃ₜ X` of homeomorphisms admitting a locally constant orbit cocycle.
- `MulAction.toTopologicalFullGroup`: canonical homomorphism `G →* topologicalFullGroup G X`.
- `MulAction.orbitCocycle`: unique locally constant orbit cocycle for `φ ∈ topologicalFullGroup G X` when the action is topologically free.
- `MulAction.measure_preimage_of_mem_topologicalFullGroup`: elements of `topologicalFullGroup G X` on a compact `[OpensMeasurableSpace X]` preserve preimage measures under any `G`-invariant measure.
- `MulAction.measurePreserving_of_mem_topologicalFullGroup`: elements of `topologicalFullGroup G X` on a compact Borel space preserve every `G`-invariant measure.
- `ContinuousOrbitEquiv`: continuous orbit equivalence between two group actions by homeomorphisms.
- `ContinuousOrbitEquiv.topologicalFullGroupMulEquiv`: group isomorphism between topological full groups induced by conjugation along a continuous orbit equivalence.

**Literature-linked results**

- *theorem, exact match* — Proves uniqueness and 1-cocycle identities of continuous orbit cocycles under topological freeness, automatic preservation of invariant Borel measures by the topological full group, and isomorphism of topological full groups under continuous orbit equivalence. (6 declarations; Giordano, Putnam & Skau 1995; Giordano, Matui, Putnam & Skau 2009)

**Sources**: [Putnam 2018](https://doi.org/10.1090/ulect/070), *Cantor Minimal Systems*; [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Giordano, Putnam & Skau 1995](https://doi.org/10.1515/crll.1995.469.51), *Topological orbit equivalence and C*-crossed products*; [Giordano, Matui, Putnam & Skau 2009](https://doi.org/10.1007/s00222-009-0213-7), *Orbit equivalence for Cantor minimal Z^d-systems*


### Generalized Bratteli Diagrams and Path Spaces

`PaperLib.Dynamics.OrbitEquivalence.GeneralizedBratteli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/GeneralizedBratteli.lean) · 30 public theorems · 33 definitions · 1,437 lines

This module formalizes generalized (countable-level) Bratteli diagrams, their infinite path spaces with the standard cylinder metric, Polish / zero-dimensional / standard Borel structure, finite paths and clopen cylinders, the countable Borel tail equivalence relation `tailEquiv`, telescoping, and local compactness under finite out-degree.

**Main declarations**

- `Dynamics.GeneralizedBratteliDiagram`: countable graded graph `V = ⨆ i, V_i`, `E = ⨆ i, E_i` with countably infinite vertex levels, finite nonempty incoming edge sets for `i ≥ 1`, and nonempty outgoing edge sets.
- `Dynamics.GeneralizedBratteliDiagram.incidenceMatrix`: nonnegative integer incidence entries `f^{(i)}_{w,v} = |E(v, w)|` for `v ∈ V_i`, `w ∈ V_{i+1}`.
- `Dynamics.PathSpace`: infinite path space `Y_B` with metric, completeness, second-countability, Polish, zero-dimensional, and standard Borel instances.
- `Dynamics.PathSpace.PrefixPath`, `Dynamics.PathSpace.FinitePathSegment`, `Dynamics.PathSpace.prefixCylinder`, `Dynamics.PathSpace.vertexCylinder`: finite path segments, prefixes from level `0`, and clopen cylinder sets.
- `Dynamics.PathSpace.tailEquiv`: the tail equivalence relation `R`, proved countably measurably generated (`Setoid.IsCountablyMeasurablyGenerated`) and countable Borel (`Setoid.IsCountableBorel`).
- `Dynamics.GeneralizedBratteliDiagram.telescope`: telescoping along a strictly increasing sequence `k : ℕ → ℕ` with `k 0 = 0`, with path-space homeomorphism.

**Literature-linked results**

- *theorem, close match* — Establishes Polish zero-dimensional standard Borel structure on the infinite path space, clopenness and nonemptiness of cylinder sets, countable Borel generation of tail equivalence, and local compactness under finite outgoing degree. (5 declarations; Herman, Putnam & Skau 1992; Bezuglyi, Kwiatkowski, Medynets & Solomyak 2009; Bezuglyi, Kwiatkowski, Medynets & Solomyak 2012)

**Sources**: [Putnam 2018](https://doi.org/10.1090/ulect/070), *Cantor Minimal Systems*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Herman, Putnam & Skau 1992](https://doi.org/10.1142/s0129167x92000382), *Ordered Bratteli diagrams, dimension groups and topological dynamics*; [Bezuglyi, Kwiatkowski, Medynets & Solomyak 2009](https://doi.org/10.1017/s0143385709000443), *Invariant measures on stationary Bratteli diagrams*; [Bezuglyi, Kwiatkowski, Medynets & Solomyak 2012](https://doi.org/10.1090/s0002-9947-2012-05744-8), *Finite rank Bratteli diagrams: Structure of invariant measures*


### Mass Transport Principle and Turbo-Rokhlin Coloring

`PaperLib.Dynamics.OrbitEquivalence.MassTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/MassTransport.lean) · 51 public theorems · 8 definitions · 1,455 lines

This module develops, under standard Lean axioms, two core tools of measured countable Borel equivalence relations and measured graphings:

1. **Mass Transport Principle**: expected outgoing equals incoming transport in `ℝ≥0∞`, `ℝ`, and `Finset.sum` (finite-class) forms for covered measure-preserving equivalence relations, partial-bijection graphings (`Setoid.ofPartialBorelFamily`), restricted group-action graphings (`Setoid.graphingRel`), and countable measure-preserving group actions (`MulAction.orbitRel`).
2. **Turbo-Rokhlin Coloring**: for any finite family of measure-preserving partial Borel bijections on a countably separated finite measure space `(X, ν)` and any `δ > 0`, a finite measurable partition `X = B ⊔ ⨆ j : Fin N, A j` with `ν B < δ` and `A j ∩ φ_i '' (A j ∩ (φ_i).source) = {x ∈ A j ∩ (φ_i).source | φ_i x = x}`, plus the group-action specialization to finite `S' : Finset G` on a finite-measure subset `X₀ ⊆ X`.

**Main declarations**

- `Setoid.PartialBorelEquiv.IsMeasurePreserving`, `Setoid.isMeasurePreserving_of_countable_cover`, `Setoid.isCountableBorel_of_countable_cover`, `Setoid.lintegral_tsum_massTransport`, `Setoid.integral_tsum_massTransport`, `Setoid.integral_sum_massTransport_of_finite`.
- `Setoid.ofPartialBorelFamily`, `Setoid.exists_countable_cover_ofPartialBorelFamily`, `Setoid.lintegral_tsum_massTransport_ofPartialBorelFamily`, `Setoid.integral_tsum_massTransport_ofPartialBorelFamily`.
- `Setoid.PartialBorelEquiv.ofSMulRestrict`, `Setoid.graphingRel`, `Setoid.lintegral_tsum_massTransport_graphingRel`, `Setoid.integral_tsum_massTransport_graphingRel`, `Setoid.integral_sum_massTransport_graphingRel`, `Setoid.lintegral_tsum_massTransport_orbitRel`, `Setoid.integral_tsum_massTransport_orbitRel`.
- `Setoid.PartialBorelEquiv.inter_image_eq_fixed_iff`, `Setoid.exists_partition_turboRokhlin_single`, `Setoid.exists_partition_turboRokhlin`, `Setoid.exists_partition_smul_turboRokhlin`.

**Literature-linked results**

- *theorem, close match* — Proves the unsigned Tonelli/Lebesgue and signed Bochner Mass Transport Principles for p.m.p. countable Borel equivalence relations and graphings, together with finite Borel coloring partitions for partial bijections. (7 declarations; Aldous & Lyons 2007; Gaboriau 2000; Kechris & Miller 2004)

**Sources**: [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Gaboriau 2000](https://doi.org/10.1007/s002229900019), *Coût des relations d’équivalence et des groupes*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*


### Essential Freeness, Profinite Actions, and Dynamical Comparison

`PaperLib.Dynamics.OrbitEquivalence.Profinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/Profinite.lean) · 56 public theorems · 8 definitions · 1,461 lines

We formalize the union-symmetric-difference characterization of `(K, ε)`-invariance and exact clopen almost finiteness, essential freeness of group actions (`MulAction.IsEssentiallyFree`) together with the theorem that exact clopen almost finiteness implies essential freeness for every invariant finite measure, comeager characterization of topological freeness and the implication from essential freeness to topological freeness for minimal actions, profinite actions (`MulAction.IsProfiniteAction`) via finite clopen atom partitions, dynamical comparison (`MulAction.HasComparison`), unique ergodicity, and dynamical comparison for minimal profinite actions.

**Main declarations**

- `MulAction.isFoelnerShape_iff_union_symmDiff`: exact equivalence between singleton `(K, ε)`-invariance `IsFoelnerShape {g} ε S` and `|(⋃ x ∈ ({g} : Finset G), x • S) ∆ S| < ε |S|`.
- `MulAction.isAlmostFinite_iff_union_symmDiff`, `MulAction.not_isAlmostFinite_union_symmDiff`: equivalence between Kerr's exact clopen almost finiteness and the union-symmetric-difference Følner formulation over nonempty finite subsets `K ⊆ G`.
- `MulAction.IsEssentiallyFree`: class asserting that `{x | stabilizer G x = ⊥}ᶜ` has `μ`-measure zero.
- `MulAction.isEssentiallyFree_iff_forall_ne_one_measure_fixedBy_eq_zero`: characterization of essential freeness for countable groups by `μ (fixedBy X g) = 0` for all `g ≠ 1`.
- `MulAction.IsAlmostFinite.isEssentiallyFree`: every exact clopen almost finite continuous action of a countable group is essentially free with respect to any invariant finite measure.
- `MulAction.isTopologicallyFree_iff_trivialStabilizer_mem_residual`, `MulAction.isTopologicallyFree_iff_exists_gdelta_dense`: comeager and dense-`Gδ` characterizations of topological freeness for countable continuous actions on Hausdorff Baire spaces.
- `MulAction.isMinimal_smulInvariant_isOpenPosMeasure`: any nonzero invariant measure for a minimal continuous action on a compact space is strictly positive on nonempty open sets.
- `MulAction.IsEssentiallyFree.isTopologicallyFree_of_isMinimal`: every minimal continuous action on a compact space that is essentially free for a nonzero invariant measure is topologically free.
- `MulAction.smulClopen`, `MulAction.IsProfiniteAction`: continuous group action on `Clopens X` and profinite actions (every clopen has finite `G`-orbit).
- `MulAction.HasComparison`: dynamical comparison property for clopen sets against all `G`-invariant probability measures.
- `MulAction.clopenAtom`, `MulAction.clopenAtoms`, `MulAction.IsProfiniteAction.exists_transitive_atom_partition_of_isMinimal`: finite clopen atom partitions and transitive clopen atom refinement for minimal profinite actions.
- `MulAction.IsProfiniteAction.measure_clopen_eq_of_isMinimal`, `MulAction.IsProfiniteAction.measure_eq_of_isMinimal`, `MulAction.IsProfiniteAction.exists_isProbabilityMeasure_smulInvariantMeasure`: existence and uniqueness of invariant Borel probability measures for minimal profinite actions.
- `MulAction.IsProfiniteAction.hasComparison_of_isMinimal`: every minimal profinite action on a compact metrizable zero-dimensional Borel space has dynamical comparison.

**Literature-linked results**

- *theorem, exact match* — Proves that exact clopen almost finiteness implies essential freeness and dynamical comparison, characterizes topological freeness via comeagre trivial stabilizers, and establishes unique ergodicity and dynamical comparison for minimal profinite actions. (7 declarations; Kerr 2020; Kerr & Li 2016)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Putnam 2018](https://doi.org/10.1090/ulect/070), *Cantor Minimal Systems*; [Ribes & Zalesskii 2000](https://doi.org/10.1007/978-3-662-04097-3), *Profinite Groups*; [Kerr 2020](https://doi.org/10.4171/jems/995), *Dimension, comparison, and almost finiteness*


### Categorical, Module, and Matrix Shift Equivalence

`PaperLib.Dynamics.OrbitEquivalence.ShiftEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/ShiftEquivalence.lean) · 34 public theorems · 5 definitions · 893 lines

This file develops the theory of shift equivalence of endomorphisms at three levels of abstraction following Williams (1973), Lind–Marcus (§7.3), Szymczak (1995), and Franks–Richeson (2000):

1. **Categorical shift equivalence** (`CategoryTheory.ShiftEquiv`): two endomorphisms $\alpha : A \to A$ and $\beta : B \to B$ in an arbitrary category $\mathcal{C}$ are shift equivalent if there exist morphisms $r : A \to B$, $s : B \to A$, and a positive lag $m > 0$ such that $\alpha \gg r = r \gg \beta$, $\beta \gg s = s \gg \alpha$, $r \gg s = \alpha^m$, and $s \gg r = \beta^m$. We prove that this is an equivalence relation, is coarser than isomorphism conjugacy and elementary strong shift equivalence, is preserved by arbitrary functors, and is preserved by positive powers.
2. **Module endomorphism shift equivalence** (`Module.End.ShiftEquiv`): shift equivalence of semimodule endomorphisms over a semiring $R$, including invariance under linear equivalences, elementary strong shift equivalence, scalar restriction, positive powers, and exact identification with categorical shift equivalence in `SemimoduleCat R` and `ModuleCat R`.
3. **Matrix shift equivalence and Bowen–Franks invariance** (`Matrix.ShiftEquiv`): shift equivalence of finite square matrices over a semiring $R$, its identification with `Module.End.ShiftEquiv` on `Matrix.mulVecLin` over commutative semirings, invariance under conjugation, elementary strong shift equivalence ($PQ \leftrightarrow QP$), ring homomorphisms, and reindexing, eventual trace-of-powers equality, and the explicit Bowen–Franks group isomorphism `Matrix.bowenFranksEquivOfShift : BowenFranks A ≃+ BowenFranks B` for shift equivalent integer matrices.

**Main declarations**

- `CategoryTheory.ShiftEquiv`: categorical shift equivalence of endomorphisms.
- `CategoryTheory.shiftEquiv_refl`, `CategoryTheory.shiftEquiv_symm`, `CategoryTheory.shiftEquiv_trans`: equivalence relation properties.
- `CategoryTheory.ShiftEquiv.of_iso`, `CategoryTheory.ShiftEquiv.map`, `CategoryTheory.ShiftEquiv.of_strong`, `CategoryTheory.ShiftEquiv.pow`: structural closure and functoriality.
- `Module.End.ShiftEquiv`: shift equivalence of module endomorphisms over a semiring.
- `Module.End.shiftEquiv_iff_semimoduleCat`, `Module.End.shiftEquiv_iff_categoryTheory`: exact bridges between `Module.End.ShiftEquiv` and `CategoryTheory.ShiftEquiv`.
- `Matrix.ShiftEquiv`: shift equivalence of square matrices over a semiring.
- `Matrix.shiftEquiv_iff_mulVecLin`: equivalence with `Module.End.ShiftEquiv` on `mulVecLin`.
- `Matrix.bowenFranksEquivOfShift`: explicit additive group isomorphism $\mathrm{BF}(A) \simeq+ \mathrm{BF}(B)$ induced by shift-equivalence witnesses.
- `Matrix.ShiftEquiv.bowenFranks_nonempty_equiv`: Bowen–Franks invariance under matrix shift equivalence.

**Literature-linked results**

- *theorem, exact match* — Proves that categorical, endomorphism, and matrix shift equivalence form equivalence relations, coincide via linear-map functors, preserve eventual matrix power traces Tr(A^n) = Tr(B^n), and induce isomorphisms of Bowen–Franks groups. (8 declarations; Williams 1973; Szymczak 1995; Franks & Richeson 2000; Bowen & Franks 1977)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Williams 1973](https://doi.org/10.2307/1970908), *Classification of Subshifts of Finite Type*; [Szymczak 1995](https://doi.org/10.4064/fm-148-1-71-90), *The Conley index for decompositions of isolated invariant sets*; [Franks & Richeson 2000](https://doi.org/10.1090/s0002-9947-00-02488-0), *Shift equivalence and the Conley index*; [Bowen & Franks 1977](https://doi.org/10.2307/1971159), *Homology for Zero-Dimensional Nonwandering Sets*


### Measure Preservation for Vershik Transformations under Cylinder Tail Invariance

`PaperLib.Dynamics.OrbitEquivalence.VershikInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/VershikInvariance.lean) · 2 public theorems · 7 definitions · 868 lines

This file proves the fundamental measure-preservation theorem for ordered generalized Bratteli diagrams (Bezuglyi, Dooley, and Kwiatkowski 2006; Bezuglyi, Jorgensen, and Sanadhya 2024): if `μ` is a Borel measure on `PathSpace B.diagram` that is finite on level-`0` edge cylinders, gives zero measure to the extremal path sets `B.maxPaths` and `B.minPaths`, and is cylinder tail-invariant (`B.IsCylinderTailInvariant μ`), then every global Borel Vershik map `φ` on `B` preserves `μ` (`MeasurePreserving φ μ μ`).

**Main declarations**

- `Dynamics.OrderedGeneralizedBratteli.measurePreserving_vershik_of_isCylinderTailInvariant`: every global Borel Vershik transformation preserves any Borel measure that is finite on level-`0` edge cylinders, gives zero measure to `maxPaths` and `minPaths`, and is cylinder tail-invariant.
- `Dynamics.OrderedGeneralizedBratteli.not_measurePreserving_vershik_of_pos_extremal`: sharpness counterexample showing that zero extremal mass cannot be dropped.

**Literature-linked results**

- *theorem, close match* — Proves that every Borel Vershik automorphism on an ordered generalized Bratteli diagram preserves any cylinder tail-invariant measure assigning zero mass to minimal and maximal paths, together with sharpness when extremal paths have positive mass. (2 declarations; Bezuglyi, Kwiatkowski, Medynets & Solomyak 2009; Bezuglyi, Kwiatkowski, Medynets & Solomyak 2012; Herman, Putnam & Skau 1992)

**Sources**: [Putnam 2018](https://doi.org/10.1090/ulect/070), *Cantor Minimal Systems*; [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Bezuglyi, Kwiatkowski, Medynets & Solomyak 2009](https://doi.org/10.1017/s0143385709000443), *Invariant measures on stationary Bratteli diagrams*; [Bezuglyi, Kwiatkowski, Medynets & Solomyak 2012](https://doi.org/10.1090/s0002-9947-2012-05744-8), *Finite rank Bratteli diagrams: Structure of invariant measures*; [Herman, Putnam & Skau 1992](https://doi.org/10.1142/s0129167x92000382), *Ordered Bratteli diagrams, dimension groups and topological dynamics*


### Ordered Generalized Bratteli Diagrams and Vershik Transformations

`PaperLib.Dynamics.OrbitEquivalence.VershikSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrbitEquivalence/VershikSystem.lean) · 45 public theorems · 25 definitions · 1,102 lines

Flags: 2 formalization caveats

This file develops ordered generalized Bratteli diagrams, minimal and maximal incoming edges, minimal and maximal infinite paths (`minPaths`, `maxPaths`), the partial Vershik successor and predecessor maps (`vershikPartial`, `vershikPartialInv`), global Borel Vershik automorphisms (`IsVershikMap`), tower heights (`height`), and cylinder tail invariance (`IsCylinderTailInvariant`) (Bezuglyi, Dooley, and Kwiatkowski 2006; Bezuglyi, Jorgensen, and Sanadhya 2024).

**Main declarations**

- `Dynamics.OrderedGeneralizedBratteli`: generalized Bratteli diagram equipped with linear orders on incoming edges into every vertex `w : Vertex (i + 1)`.
- `Dynamics.OrderedGeneralizedBratteli.maxPaths` / `minPaths`: closed Borel sets `Y_max` and `Y_min` of maximal and minimal infinite paths.
- `Dynamics.OrderedGeneralizedBratteli.vershikPartial` / `vershikPartialInv`: canonical partial Vershik successor `Y_B \ Y_max → Y_B \ Y_min` and its inverse.
- `Dynamics.OrderedGeneralizedBratteli.IsVershikMap` / `exists_isVershikMap_iff`: global Borel Vershik automorphisms and their existence iff `Y_max` and `Y_min` are equipotent.
- `Dynamics.OrderedGeneralizedBratteli.height` / `IsCylinderTailInvariant`: recursive tower heights and cylinder tail invariance for Borel measures on `PathSpace B.diagram`.

**Literature-linked results**

- *theorem, close match* — Proves closedness/Borel measurability of extremal path sets, Borel bijectivity of the partial Vershik map between Y \ Y_max and Y \ Y_min, characterization of global Borel Vershik extensions by equal extremal cardinalities, and incidence recursion for tower heights. (7 declarations; Herman, Putnam & Skau 1992; Bezuglyi, Kwiatkowski, Medynets & Solomyak 2009; Bezuglyi, Kwiatkowski, Medynets & Solomyak 2012)

**Sources**: [Putnam 2018](https://doi.org/10.1090/ulect/070), *Cantor Minimal Systems*; [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Herman, Putnam & Skau 1992](https://doi.org/10.1142/s0129167x92000382), *Ordered Bratteli diagrams, dimension groups and topological dynamics*; [Bezuglyi, Kwiatkowski, Medynets & Solomyak 2009](https://doi.org/10.1017/s0143385709000443), *Invariant measures on stationary Bratteli diagrams*; [Bezuglyi, Kwiatkowski, Medynets & Solomyak 2012](https://doi.org/10.1090/s0002-9947-2012-05744-8), *Finite rank Bratteli diagrams: Structure of invariant measures*


