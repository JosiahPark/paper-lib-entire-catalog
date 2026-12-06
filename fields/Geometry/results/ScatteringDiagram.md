# Scattering Diagram

Area `PaperLib.Geometry.ScatteringDiagram` of DeepMind's PaperLib: 13 modules, 561 public theorems, 161 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BakerCampbellHausdorff` | 6 | Universal Lie Closure and Enveloping Baker--Campbell--Hausdorff Multiplication |
| `BrokenLine` | 80 | Piecewise-Linear Broken Lines, Scattering Bends, and Theta Functions |
| `Consistency` | 9 | Chamber Potentials and Commuting Hyperplane Scattering Diagrams |
| `DerivationAction` | 40 | Pronilpotent Derivation Automorphism Actions on Completed Graded Algebras |
| `Equivalence` | 30 | Scattering Diagram Equivalence, Generic Path Avoidance, and Elementary Wall Moves |
| `LogDerivation` | 93 | Logarithmic Monoid-Algebra Derivations, Tropical Vertex Lie Algebras, and Directed Wall Spaces |
| `NilpotentBCH` | 51 | Nilpotent Baker--Campbell--Hausdorff Groups, Low-Class Formulas, and Realizations |
| `PathProduct` | 27 | Local Wall-Crossing Elements and Transverse Path-Ordered Products |
| `Pentagon` | 4 | Planar Five-Chamber Pentagon Completion and Second-Order Global Consistency |
| `PlanarIncoming` | 31 | Planar Coordinate-Line Diagrams, Outgoing Diagonal Rays, and Loop Monodromy |
| `PronilpotentGroup` | 58 | Pronilpotent Lie Groups, Completed Lie Algebras, and Sign-Chamber Factorization |
| `TruncatedEnveloping` | 29 | Truncated Universal Enveloping Algebras and Basis-Free Faithfulness |
| `Wall` | 103 | Polyhedral Walls, Scattering Diagrams, and Admissible Paths |

### Universal Lie Closure and Enveloping Baker--Campbell--Hausdorff Multiplication

`PaperLib.Geometry.ScatteringDiagram.BakerCampbellHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/BakerCampbellHausdorff.lean) · 6 public theorems · 14 definitions · 914 lines

Flags: 1 formalization caveat

Working in the $\mathbb{N}$-graded universal enveloping algebra of the free Lie algebra $\mathfrak{f}_2 = \mathfrak{L}_{\mathbb{Q}}(\{X, Y\})$ on two generators, this module proves that every homogeneous component in degree $< N$ of the truncated Baker--Campbell--Hausdorff logarithm series is primitive, hence lies in the canonical Lie image $\iota(\mathfrak{f}_2)$ by Dynkin's primitive eigenvector theorem applied to the Euler derivation. Pushing forward along generator specialization establishes universal Lie closure of $\log(\exp(\pi_N(\iota(x)))\, \exp(\pi_N(\iota(y))))$ in $A_N(L)$ over any commutative $\mathbb{Q}$-algebra $R$, defines the cutoff-independent Baker--Campbell--Hausdorff product `TauCeti.bchMul`, and proves naturality under Lie homomorphisms.

**Main declarations**

- `TauCeti.log_exp_mul_exp_mem_range_truncatedEnvelopingLieHom`: universal Lie closure of $\log(\exp(\pi_N(\iota(x)))\, \exp(\pi_N(\iota(y))))$ in `TruncatedEnveloping R L N`.
- `TauCeti.lieAlgebraRatOfModule`, `TauCeti.exists_nilpotency_cutoff_rat`, `TauCeti.bchMul`, `TauCeti.truncatedEnvelopingLieHom_rat_bchMul`, `TauCeti.truncatedEnvelopingLieHom_bchMul`, `TauCeti.eq_bchMul_iff_truncatedEnvelopingLieHom_eq`: the Baker--Campbell--Hausdorff product on a nilpotent `ℚ`-Lie ring and its cutoff-independent characterization across enveloping truncations.
- `TauCeti.map_bchMul`: naturality $f(x \ast_{\mathrm{BCH}} y) = f(x) \ast_{\mathrm{BCH}} f(y)$ along any Lie homomorphism.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.BakerCampbellHausdorff (Universal Lie Closure and Enveloping Baker--Campbell--Hausdorff Multiplication). (6 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Serre 1992](https://doi.org/10.1007/978-3-540-70634-2), *Lie Algebras and Lie Groups*; [Gilmore 1974](https://doi.org/10.1063/1.1666587), *Baker-Campbell-Hausdorff formulas*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


### Piecewise-Linear Broken Lines, Scattering Bends, and Theta Functions

`PaperLib.Geometry.ScatteringDiagram.BrokenLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/BrokenLine.lean) · 80 public theorems · 25 definitions · 1,132 lines

Flags: 1 formalization caveat

Combinatorial and piecewise-affine broken lines, tangential wall-crossing operators on monoid algebras, perpendicular momentum conservation, positive-degree bend bounds, empty-diagram rigidity, and exact single-wall transport of theta functions in an integral-lattice vector space.

**Main declarations**

- `TauCeti.activeWallSupport`, `TauCeti.activeSingularSupport`, `TauCeti.IsTangentialWallOperator`.
- `TauCeti.BrokenLine` (`initialExponent`, `terminalExponent`, `initialCoeff`, `terminalCoeff`, `endpoint`, `terminalMonomial`, `extendedTime`, `IsGenuineBend`, `genuineBendCount`, `SatisfiesContinuity`, `trajectory`, `IsScatteringBrokenLine`) and `TauCeti.thetaSum`.
- `TauCeti.BrokenLine` properties: `existsUnique_exponent_jump_of_isScatteringBrokenLine`, `realCharacter_neg_velocity_succ_eq`, `realCharacter_neg_velocity_succ_ne_zero`, `degree_exponent_castSucc_le_succ`, `degree_exponent_castSucc_add_one_le_of_isGenuineBend`, `degree_initialExponent_add_genuineBendCount_le`, `straight`, `singleWallCross`, `genuineBendCount_le_sub_degree_initialExponent`, `isScatteringBrokenLine_empty_iff_eq_straight`, `setOf_isScatteringBrokenLine_singleWall_pos`, `setOf_isScatteringBrokenLine_singleWall_neg`.
- `TauCeti.thetaSum_singleton_straight`, `TauCeti.singleWallBreakTime`, `TauCeti.singleWallBrokenLines`, `TauCeti.thetaSum_singleWallBrokenLines_eq`, `TauCeti.thetaSum_singleWallBrokenLines_eq_map_straight`, `TauCeti.exists_planar_singleWall_unbent_and_genuineBend`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.BrokenLine (Piecewise-Linear Broken Lines, Scattering Bends, and Theta Functions). (15 declarations; Gross, Hacking, Keel & Kontsevich 2017; Gross, Pandharipande & Siebert 2010; Kontsevich & Soibelman 2007)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.BrokenLine (Piecewise-Linear Broken Lines, Scattering Bends, and Theta Functions). (15 declarations; Gross, Hacking, Keel & Kontsevich 2017; Gross, Pandharipande & Siebert 2010; Kontsevich & Soibelman 2007)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.BrokenLine (Piecewise-Linear Broken Lines, Scattering Bends, and Theta Functions). (15 declarations; Gross, Hacking, Keel & Kontsevich 2017; Gross, Pandharipande & Siebert 2010; Kontsevich & Soibelman 2007)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.BrokenLine (Piecewise-Linear Broken Lines, Scattering Bends, and Theta Functions). (15 declarations; Gross, Hacking, Keel & Kontsevich 2017; Gross, Pandharipande & Siebert 2010; Kontsevich & Soibelman 2007)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.BrokenLine (Piecewise-Linear Broken Lines, Scattering Bends, and Theta Functions). (15 declarations; Gross, Hacking, Keel & Kontsevich 2017; Gross, Pandharipande & Siebert 2010; Kontsevich & Soibelman 2007)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.BrokenLine (Piecewise-Linear Broken Lines, Scattering Bends, and Theta Functions). (5 declarations; Gross, Hacking, Keel & Kontsevich 2017; Gross, Pandharipande & Siebert 2010; Kontsevich & Soibelman 2007)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Gross, Hacking, Keel & Kontsevich 2017](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*


### Chamber Potentials and Commuting Hyperplane Scattering Diagrams

`PaperLib.Geometry.ScatteringDiagram.Consistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/Consistency.lean) · 9 public theorems · 2 definitions · 542 lines

Chamber-potential telescoping criterion for transverse ordered segment and polygonal path products in `NilpotentBCHGroup`, unconditional Kontsevich--Soibelman consistency across all truncation orders for commuting hyperplane scattering diagrams, closed-form endpoint exponential formula via half-sign differences, and domain-authentic planar commuting-hyperplane witnesses.

**Main declarations**

- `TauCeti.ScatteringDiagram.orderSegmentProduct_eq_inv_mul_of_potential`, `TauCeti.ScatteringDiagram.orderPathProduct_eq_inv_mul_of_potential`, `TauCeti.ScatteringDiagram.isConsistentAtOrder_of_potential`
- `TauCeti.ScatteringDiagram.isConsistentAtOrder_of_proj_commuting_hyperplanes`, `TauCeti.ScatteringDiagram.orderPathProduct_eq_exp_of_commuting_hyperplanes`, `TauCeti.ScatteringDiagram.isConsistentAtOrder_of_commuting_hyperplanes`, `TauCeti.ScatteringDiagram.isConsistent_of_commuting_hyperplanes`
- `TauCeti.ScatteringDiagram.same_sign_of_lineMap_ne_zero`, `TauCeti.exists_planar_commuting_hyperplane_consistent_scatteringDiagram`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.Consistency (Chamber Potentials and Commuting Hyperplane Scattering Diagrams). (9 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Kirillov 2008](https://doi.org/10.1017/cbo9780511755156), *An Introduction to Lie Groups and Lie Algebras*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Gross, Hacking, Keel & Kontsevich 2017](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


### Pronilpotent Derivation Automorphism Actions on Completed Graded Algebras

`PaperLib.Geometry.ScatteringDiagram.DerivationAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/DerivationAction.lean) · 40 public theorems · 17 definitions · 897 lines

For a commutative $R$-algebra $B = \bigoplus_{m \in \Gamma} B_m$ nonnegatively graded over `d : PositiveDegrees Γ` (`PaperLib.IsNonnegGrading d ℬ`), `PaperLib.Algebra.Group.PositiveDegrees` provides the homogeneous degree ideals `PaperLib.PositiveDegrees.gradedIdeal d ℬ k` ($B_{> k}$) and the inverse-limit completed algebra `↥(PaperLib.PositiveDegrees.truncationLimitSubalgebra d ℬ)` ($\widehat{B}_d = \varprojlim_k B / B_{> k}$). Over commutative $\mathbb{Q}$-algebras, any homogeneous derivation Lie homomorphism $\alpha \colon L \to \mathrm{Der}_R(B)$ from a positively $d$-graded Lie $R$-algebra $L$ descends to nilpotent derivations on $B / B_{> k}$, exponentiates via `TauCeti.NilpotentBCHGroup.liftAssocUnits` and `Derivation.taylorExp` to compatible BCH actions $\rho_k \colon \mathrm{Exp}(L_{\le k}) \to \mathrm{Aut}_{R\text{-}\mathrm{Alg}}(B / B_{> k})$, lifts uniquely along any compatible projection family out of $G$, and specializes to the canonical pronilpotent action $\widehat{\rho}_\alpha \colon \widehat{G}_d(L) \to \mathrm{Aut}_{R\text{-}\mathrm{Alg}}(\widehat{B}_d)$ of `TauCeti.PronilpotentGroup d ℒ`.

**Main declarations**

- `ScatteringDiagram.isNonnegGrading_of_monoid_eq_top`, `ScatteringDiagram.instIsNonnegGradingAddMonoidAlgebraGradeBySubtype`: standard `PaperLib.IsNonnegGrading` helpers for full-monoid and submonoid-algebra gradings.
- `ScatteringDiagram.truncatedAlg`, `ScatteringDiagram.algTruncationMap`, `ScatteringDiagram.truncationLimitProjAlgHom`, `ScatteringDiagram.liftTruncationLimitAlgHom`: finite-order `R`-algebra truncation maps, order-`k` projections, and universal algebra lifts on `PaperLib.PositiveDegrees.gradedIdeal` and `PaperLib.PositiveDegrees.truncationLimitSubalgebra`.
- `ScatteringDiagram.derivation_mem_gradedIdeal`, `ScatteringDiagram.derivation_mem_gradedIdeal_of_mem_degreeIdeal`, `ScatteringDiagram.descendDerivationLieHom`, `ScatteringDiagram.truncatedDerivationLieHom`, `ScatteringDiagram.iterate_truncatedDerivationLieHom_succ_eq_zero`: descended derivations and nilpotency.
- `ScatteringDiagram.truncatedDerivationAction`, `ScatteringDiagram.algTruncationMap_truncatedDerivationAction`, `ScatteringDiagram.completedDerivationActionLift`, `ScatteringDiagram.truncationLimitProjAlgHom_completedDerivationActionLift_apply`, `ScatteringDiagram.completedDerivationActionLift_unique`, `ScatteringDiagram.pronilpotentDerivationAction`, `ScatteringDiagram.truncationLimitProjAlgHom_pronilpotentDerivationAction_apply`, `ScatteringDiagram.pronilpotentDerivationAction_unique`: finite-order, inverse-limit, and direct pronilpotent BCH derivation actions.
- `ScatteringDiagram.tropicalVertexLie_toDerivationLieHom_mem_grade`, `ScatteringDiagram.natQuadrantDegrees`, `ScatteringDiagram.tropicalNatQuadrantTruncatedAction`, `ScatteringDiagram.tropicalNatQuadrantPronilpotentAction`, `ScatteringDiagram.tropicalNatQuadrantFirstOrderWallAut_ne_one`, `ScatteringDiagram.exists_pronilpotentDerivationAction_ne_one`: tropical specialization and witnesses.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.DerivationAction (Pronilpotent Derivation Automorphism Actions on Completed Graded Algebras). (15 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.DerivationAction (Pronilpotent Derivation Automorphism Actions on Completed Graded Algebras). (15 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.DerivationAction (Pronilpotent Derivation Automorphism Actions on Completed Graded Algebras). (10 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Serre 1992](https://doi.org/10.1007/978-3-540-70634-2), *Lie Algebras and Lie Groups*; [Gilmore 1974](https://doi.org/10.1063/1.1666587), *Baker-Campbell-Hausdorff formulas*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


### Scattering Diagram Equivalence, Generic Path Avoidance, and Elementary Wall Moves

`PaperLib.Geometry.ScatteringDiagram.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/Equivalence.lean) · 30 public theorems · 8 definitions · 902 lines

Generic endpoint density and two-segment singular-locus avoidance via codimension-two polyhedral covers and the Baire category theorem, equivalence of scattering diagrams, agreement of ordered segment and polygonal path products across equivalent diagrams, Kontsevich--Soibelman consistency predicates, and elementary wall moves (coorientation reversal, zero-wall deletion, and merging collinear walls).

**Main declarations**

- `TauCeti.ScatteringDiagram.Equivalent`, `TauCeti.ScatteringDiagram.IsConsistentAtOrder`, `TauCeti.ScatteringDiagram.IsConsistent`, `TauCeti.ScatteringDiagram.Equivalent.instEquivalence`
- `TauCeti.ScatteringDiagram.exists_finite_orderSingularLocus_cover_codim_two`, `TauCeti.ScatteringDiagram.isGδ_compl_iUnion_orderSupport`, `TauCeti.ScatteringDiagram.dense_compl_iUnion_orderSupport`, `TauCeti.ScatteringDiagram.exists_mem_open_isOrderAdmissiblePath_two_segment`
- `TauCeti.ScatteringDiagram.Equivalent.trans`, `TauCeti.ScatteringDiagram.Equivalent.orderSegmentProduct_eq`, `TauCeti.ScatteringDiagram.Equivalent.orderPathProduct_eq`, `TauCeti.ScatteringDiagram.Equivalent.pathProduct_eq`
- `TauCeti.ScatteringDiagram.reverseCoorientation_equivalent`, `TauCeti.ScatteringDiagram.deleteZeroWalls_equivalent`, `TauCeti.ScatteringDiagram.mergePair_equivalent`, `TauCeti.ScatteringDiagram.mergeAt_equivalent`, `TauCeti.exists_planar_equivalent_and_inequivalent_scatteringDiagram`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.Equivalence (Scattering Diagram Equivalence, Generic Path Avoidance, and Elementary Wall Moves). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.Equivalence (Scattering Diagram Equivalence, Generic Path Avoidance, and Elementary Wall Moves). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Kirillov 2008](https://doi.org/10.1017/cbo9780511755156), *An Introduction to Lie Groups and Lie Algebras*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Gross, Hacking, Keel & Kontsevich 2017](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


### Logarithmic Monoid-Algebra Derivations, Tropical Vertex Lie Algebras, and Directed Wall Spaces

`PaperLib.Geometry.ScatteringDiagram.LogDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/LogDerivation.lean) · 93 public theorems · 25 definitions · 1,153 lines

Homogeneous logarithmic derivations on commutative monoid algebras `AddMonoidAlgebra R Γ`, their Kontsevich--Soibelman commutator calculus, external logarithmic derivation and tropical vertex Lie algebras, faithful derivation representations over cancellative monoids, and canonical homogeneous directed wall spaces over commutative `ℚ`-algebras.

**Main declarations**

- `TauCeti.logDerivationFunctional`, `TauCeti.pullbackNormalFunctional`, `TauCeti.logDerivation`, `TauCeti.directedLogDerivation`, `TauCeti.lie_logDerivation`, `TauCeti.lie_directedLogDerivation`
- `TauCeti.LogDerivationLie`, `TauCeti.LogDerivationLie.ofHomogeneous`, `TauCeti.logDerivationLieGrade`, `TauCeti.LogDerivationLie.toDerivationLieHom`
- `TauCeti.divFreeLogLie`, `TauCeti.tropicalVertexSubalgebra`, `TauCeti.TropicalVertexLie`, `TauCeti.tropicalVertexGrade`, `TauCeti.TropicalVertexLie.toDerivationLieHom`
- `TauCeti.tropicalWallSubmodule`, `TauCeti.tropicalDirectedWallSpaces`, `TauCeti.lie_rankTwoFstWallGen_rankTwoSndWallGen`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.LogDerivation (Logarithmic Monoid-Algebra Derivations, Tropical Vertex Lie Algebras, and Directed Wall Spaces). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.LogDerivation (Logarithmic Monoid-Algebra Derivations, Tropical Vertex Lie Algebras, and Directed Wall Spaces). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.LogDerivation (Logarithmic Monoid-Algebra Derivations, Tropical Vertex Lie Algebras, and Directed Wall Spaces). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.LogDerivation (Logarithmic Monoid-Algebra Derivations, Tropical Vertex Lie Algebras, and Directed Wall Spaces). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.LogDerivation (Logarithmic Monoid-Algebra Derivations, Tropical Vertex Lie Algebras, and Directed Wall Spaces). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.LogDerivation (Logarithmic Monoid-Algebra Derivations, Tropical Vertex Lie Algebras, and Directed Wall Spaces). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.LogDerivation (Logarithmic Monoid-Algebra Derivations, Tropical Vertex Lie Algebras, and Directed Wall Spaces). (3 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Kirillov 2008](https://doi.org/10.1017/cbo9780511755156), *An Introduction to Lie Groups and Lie Algebras*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Gross, Hacking, Keel & Kontsevich 2017](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


### Nilpotent Baker--Campbell--Hausdorff Groups, Low-Class Formulas, and Realizations

`PaperLib.Geometry.ScatteringDiagram.NilpotentBCH` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/NilpotentBCH.lean) · 51 public theorems · 7 definitions · 723 lines

Given a nilpotent Lie ring $L$ equipped with a $\mathbb{Q}$-module structure, this module equips the formal exponential carrier `TauCeti.NilpotentBCHGroup` ($\mathrm{Exp}(L)$) with its BCH group multiplication `TauCeti.bchMul`, proves functoriality across Lie homomorphisms, characterizes commutation and the group center, derives the commuting, abelian, class-two, and five-factor pentagon identities, constructs the associative unit group realization into any unital associative $\mathbb{Q}$-algebra with a two-sided nilpotent ideal, and records `[Nontrivial]` non-abelian witnesses on the three-dimensional rational Heisenberg Lie algebra.

**Main declarations**

- `TauCeti.NilpotentBCHGroup`, `TauCeti.NilpotentBCHGroup.exp`, `TauCeti.NilpotentBCHGroup.log`, `TauCeti.NilpotentBCHGroup.expEquiv`, `TauCeti.NilpotentBCHGroup.instGroup`: the nilpotent BCH group $\mathrm{Exp}(L)$ and its exponential/logarithm bijection.
- `TauCeti.NilpotentBCHGroup.map`, `TauCeti.NilpotentBCHGroup.mapEquiv`, `TauCeti.NilpotentBCHGroup.commute_exp_iff`, `TauCeti.NilpotentBCHGroup.mem_center_iff`: functorial group homomorphisms, commutation equivalence, and center characterization.
- `TauCeti.bchMul_of_commute`, `TauCeti.NilpotentBCHGroup.expMulEquiv`, `TauCeti.bchMul_of_classTwo`, `TauCeti.bchMul_of_lowerCentralSeries_two_eq_bot`, `TauCeti.NilpotentBCHGroup.commutatorElement_exp_of_classTwo`, `TauCeti.NilpotentBCHGroup.exp_mul_exp_of_classTwo`, `TauCeti.NilpotentBCHGroup.pentagon_of_classTwo`, `TauCeti.NilpotentBCHGroup.pentagon_conjugate_of_classTwo`: commuting, abelian, class-two, and five-factor pentagon laws.
- `TauCeti.NilpotentBCHGroup.liftAssocUnits`, `TauCeti.NilpotentBCHGroup.exp_apply_bchMul_of_mapsTo_ideal`: associative nilpotent unit realizations, together with `TauCeti.heisenberg` witnesses.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.NilpotentBCH (Nilpotent Baker--Campbell--Hausdorff Groups, Low-Class Formulas, and Realizations). (15 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.NilpotentBCH (Nilpotent Baker--Campbell--Hausdorff Groups, Low-Class Formulas, and Realizations). (15 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.NilpotentBCH (Nilpotent Baker--Campbell--Hausdorff Groups, Low-Class Formulas, and Realizations). (15 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.NilpotentBCH (Nilpotent Baker--Campbell--Hausdorff Groups, Low-Class Formulas, and Realizations). (6 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Serre 1992](https://doi.org/10.1007/978-3-540-70634-2), *Lie Algebras and Lie Groups*; [Gilmore 1974](https://doi.org/10.1063/1.1666587), *Baker-Campbell-Hausdorff formulas*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


### Local Wall-Crossing Elements and Transverse Path-Ordered Products

`PaperLib.Geometry.ScatteringDiagram.PathProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/PathProduct.lean) · 27 public theorems · 5 definitions · 483 lines

Local order-`k` wall-crossing elements in `NilpotentBCHGroup`, ordered segment and polygonal path products in `NilpotentBCHGroup` and `PronilpotentGroup`, segment subdivision, cutoff transition compatibility, and path-reversal inversion.

**Main declarations**

- `TauCeti.ScatteringDiagram.localWallCrossing`, `TauCeti.ScatteringDiagram.map_truncationMap_localWallCrossing`
- `TauCeti.ScatteringDiagram.orderSegmentProduct`, `TauCeti.ScatteringDiagram.map_truncationMap_orderSegmentProduct`, `TauCeti.ScatteringDiagram.orderSegmentProduct_symm`, `TauCeti.ScatteringDiagram.orderSegmentProduct_subdivide`
- `TauCeti.ScatteringDiagram.orderPathProduct`, `TauCeti.ScatteringDiagram.map_truncationMap_orderPathProduct`, `TauCeti.ScatteringDiagram.orderPathProduct_reverse`
- `TauCeti.ScatteringDiagram.pathProduct`, `TauCeti.ScatteringDiagram.pathProduct_reverse`, `TauCeti.exists_nontrivial_planar_scatteringDiagram_orderPathProduct`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.PathProduct (Local Wall-Crossing Elements and Transverse Path-Ordered Products). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.PathProduct (Local Wall-Crossing Elements and Transverse Path-Ordered Products). (12 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Kirillov 2008](https://doi.org/10.1017/cbo9780511755156), *An Introduction to Lie Groups and Lie Algebras*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Gross, Hacking, Keel & Kontsevich 2017](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


### Planar Five-Chamber Pentagon Completion and Second-Order Global Consistency

`PaperLib.Geometry.ScatteringDiagram.Pentagon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/Pentagon.lean) · 4 public theorems · 1 definitions · 812 lines

Five-chamber BCH potential on `ℝ² \ (L₁ ∪ L₂ ∪ R_out)`, global second-order consistency of the completed planar pentagon diagram `planarPentagonDiagram` across all order-`2` admissible polygonal paths in `ℝ × ℝ`, vanishing loop monodromy `θ^{(2)}_{γ_loop, 𝔇_pent} = 1`, and rank-two tropical vertex completion witnesses.

**Main declarations**

- `TauCeti.isConsistentAtOrder_two_planarPentagonDiagram`, `TauCeti.orderPathProduct_two_planarPentagonDiagram_loop`
- `TauCeti.isConsistentAtOrder_two_tropicalPentagonDiagram`, `TauCeti.exists_planar_inconsistent_and_completed_consistent_at_order_two`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.Pentagon (Planar Five-Chamber Pentagon Completion and Second-Order Global Consistency). (4 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Kirillov 2008](https://doi.org/10.1017/cbo9780511755156), *An Introduction to Lie Groups and Lie Algebras*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Gross, Hacking, Keel & Kontsevich 2017](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


### Planar Coordinate-Line Diagrams, Outgoing Diagonal Rays, and Loop Monodromy

`PaperLib.Geometry.ScatteringDiagram.PlanarIncoming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/PlanarIncoming.lean) · 31 public theorems · 7 definitions · 734 lines

Standard planar lattice `(ℤ × ℤ, ℝ × ℝ)` (`planarStdLatticeCast`), horizontal and vertical coordinate-line walls (`planarFstLineWall`, `planarSndLineWall`), outgoing third-quadrant diagonal ray wall (`planarOutgoingDiagRayWall`), uncompleted two-line diagram (`planarIncomingTwoLineDiagram`) and five-chamber pentagon diagram (`planarPentagonDiagram`), singular-locus and support bounds, admissibility of `planarPentagonLoop`, non-trivial second-order commutator loop monodromy `θ^{(2)}_{γ_loop, 𝔇_in} = exp([X₂, Y₂])`, and resulting second-order inconsistency of `𝔇_in` when `[X₂, Y₂] ≠ 0` (including the rank-two tropical vertex witness).

**Main declarations**

- `TauCeti.planarStdLatticeCast`, `TauCeti.isIntegralLattice_planarStdLatticeCast`, `TauCeti.planarPentagonLoop`
- `TauCeti.planarFstLineWall`, `TauCeti.planarSndLineWall`, `TauCeti.planarOutgoingDiagRayWall`, `TauCeti.planarIncomingTwoLineDiagram`, `TauCeti.planarPentagonDiagram`
- `TauCeti.isOrderAdmissiblePath_planarIncomingTwoLineDiagram_loop`, `TauCeti.isOrderAdmissiblePath_planarPentagonDiagram_loop`
- `TauCeti.orderPathProduct_two_planarIncomingTwoLineDiagram_loop`, `TauCeti.not_isConsistentAtOrder_two_planarIncomingTwoLineDiagram`, `TauCeti.not_isConsistentAtOrder_two_tropicalIncomingTwoLineDiagram`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.PlanarIncoming (Planar Coordinate-Line Diagrams, Outgoing Diagonal Rays, and Loop Monodromy). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.PlanarIncoming (Planar Coordinate-Line Diagrams, Outgoing Diagonal Rays, and Loop Monodromy). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.PlanarIncoming (Planar Coordinate-Line Diagrams, Outgoing Diagonal Rays, and Loop Monodromy). (1 declaration; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Kirillov 2008](https://doi.org/10.1017/cbo9780511755156), *An Introduction to Lie Groups and Lie Algebras*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Gross, Hacking, Keel & Kontsevich 2017](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


### Pronilpotent Lie Groups, Completed Lie Algebras, and Sign-Chamber Factorization

`PaperLib.Geometry.ScatteringDiagram.PronilpotentGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/PronilpotentGroup.lean) · 58 public theorems · 18 definitions · 1,023 lines

Applying `TauCeti.NilpotentBCHGroup` across the nilpotent truncation tower `d.truncatedLie ℒ k` of a positively $d$-graded Lie $R$-algebra $L$ over a commutative $\mathbb{Q}$-algebra $R$ yields the pronilpotent group tower `TauCeti.pronilpotentGroupTower` and its inverse-limit completed group `TauCeti.PronilpotentGroup`. This module also constructs the completed Lie algebra `TauCeti.CompletedLie`, its levelwise exponential/logarithm bijection with `PronilpotentGroup` and faithful embedding of $L$, finite-order and pronilpotent sign subgroups attached to an additive functional $\theta \colon \Gamma \to A$, unique sign-chamber triangular factorization $\widehat{G}_d^{\theta, -} \times \widehat{G}_d^{\theta, 0} \times \widehat{G}_d^{\theta, +} \xrightarrow{\sim} \widehat{G}_d$, and rank-two tropical vertex `[Nontrivial]` witnesses.

**Main declarations**

- `TauCeti.pronilpotentGroupTower`, `TauCeti.PronilpotentGroup`, `TauCeti.PronilpotentGroup.projection_surjective`, `TauCeti.PronilpotentGroup.quotientDegreeFiltrationEquiv`, `TauCeti.ker_map_truncationMap_succ_le_center`
- `TauCeti.CompletedLie`, `TauCeti.CompletedLie.proj`, `TauCeti.CompletedLie.ofLie`, `TauCeti.CompletedLie.exp`, `TauCeti.PronilpotentGroup.log`, `TauCeti.CompletedLie.expEquiv`
- `TauCeti.truncatedSignSubgroup`, `TauCeti.pronilpotentSignSubgroup`, `TauCeti.truncatedSignMul`, `TauCeti.pronilpotentSignMul_bijective`, `TauCeti.pronilpotentSignFactorEquiv`
- `TauCeti.nonnegQuadrantPositiveDegrees`, `TauCeti.RankTwoPronilpotentGroup`, `TauCeti.RankTwoCompletedLie`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.PronilpotentGroup (Pronilpotent Lie Groups, Completed Lie Algebras, and Sign-Chamber Factorization). (15 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.PronilpotentGroup (Pronilpotent Lie Groups, Completed Lie Algebras, and Sign-Chamber Factorization). (15 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.PronilpotentGroup (Pronilpotent Lie Groups, Completed Lie Algebras, and Sign-Chamber Factorization). (15 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.PronilpotentGroup (Pronilpotent Lie Groups, Completed Lie Algebras, and Sign-Chamber Factorization). (13 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Serre 1992](https://doi.org/10.1007/978-3-540-70634-2), *Lie Algebras and Lie Groups*; [Gilmore 1974](https://doi.org/10.1063/1.1666587), *Baker-Campbell-Hausdorff formulas*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


### Truncated Universal Enveloping Algebras and Basis-Free Faithfulness

`PaperLib.Geometry.ScatteringDiagram.TruncatedEnveloping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/TruncatedEnveloping.lean) · 29 public theorems · 9 definitions · 640 lines

For a Lie algebra $L$ over a commutative ring $R$, this module defines the augmentation ideal $I_L = \ker(\varepsilon \colon U_R(L) \to R)$, the order-$N$ truncated universal enveloping algebra $A_N(L) = U_R(L) / I_L^N$, the quotient homomorphism $\pi_N \colon U_R(L) \to A_N(L)$, and the canonical Lie homomorphism $\pi_N \circ \iota \colon L \to A_N(L)$. It establishes the iterated-bracket Dynkin operator formula on nonempty generator products fixed by a Lie derivation, and over any commutative $\mathbb{Q}$-algebra $R$ (with no module-freeness assumption on $L$) proves injectivity of $\iota \colon L \to U_R(L)$, basis-free faithfulness $\iota(L) \cap I_L^N = 0$, and injectivity of $\pi_N \circ \iota$ whenever $N \ge 1$ and $\gamma_{N - 1}(L) = 0$ via the PBW symmetrization degree-$1$ retraction and symmetric-group commutator contraction.

**Main declarations**

- `TauCeti.envelopingAugIdeal`, `TauCeti.TruncatedEnveloping`, `TauCeti.truncatedEnvelopingMk`, `TauCeti.truncatedEnvelopingFactor`, `TauCeti.truncatedEnvelopingLieHom`, `TauCeti.truncatedEnvelopingLift`, `TauCeti.truncatedAugIdeal`: augmentation powers, truncated enveloping quotients, transition maps, universal quotient lifts, and nilpotent augmentation images.
- `TauCeti.foldLeftLie`, `TauCeti.dynkinOperator_envelopingDerivation_prod_cons`: left-nested Lie brackets and evaluation of the Dynkin operator of a lifted Lie derivation on generator products.
- `TauCeti.enveloping_ι_injective`, `TauCeti.range_ι_inf_envelopingAugIdeal_pow_eq_bot`, `TauCeti.truncatedEnvelopingLieHom_injective`: basis-free injectivity of $\iota$ and of $\pi_N \circ \iota$ when $\gamma_{N - 1}(L) = 0$.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.TruncatedEnveloping (Truncated Universal Enveloping Algebras and Basis-Free Faithfulness). (15 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.TruncatedEnveloping (Truncated Universal Enveloping Algebras and Basis-Free Faithfulness). (14 declarations; Gilmore 1974; Kontsevich & Soibelman 2007; Bridgeland 2017)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Serre 1992](https://doi.org/10.1007/978-3-540-70634-2), *Lie Algebras and Lie Groups*; [Gilmore 1974](https://doi.org/10.1063/1.1666587), *Baker-Campbell-Hausdorff formulas*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


### Polyhedral Walls, Scattering Diagrams, and Admissible Paths

`PaperLib.Geometry.ScatteringDiagram.Wall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ScatteringDiagram/Wall.lean) · 103 public theorems · 23 definitions · 1,035 lines

Rational-normal codimension-one polyhedral walls in a real normed vector space carrying an integral lattice, scattering diagrams over positively graded Lie algebras equipped with directed wall spaces, order-`k` support and singular locus, admissible segments and polygonal paths, and wall-crossing signs.

**Main declarations**

- `TauCeti.DirectedWallSpaces.truncated`, `TauCeti.truncatedTotalWallSubmodule`, `TauCeti.lie_eq_zero_of_mem_truncatedTotalWallSubmodule_of_ker_eq`
- `TauCeti.ScatteringWall`, `TauCeti.ScatteringWall.ofHyperplane`, `TauCeti.ScatteringWall.ofHalfHyperplane`, `TauCeti.ScatteringWall.reverseCoorientation`, `TauCeti.ScatteringWall.merge`
- `TauCeti.ScatteringDiagram`, `TauCeti.ScatteringDiagram.activeIndices`, `TauCeti.ScatteringDiagram.activeIndicesAt`, `TauCeti.ScatteringDiagram.orderSupport`, `TauCeti.ScatteringDiagram.orderSingularLocus`, `TauCeti.ScatteringDiagram.IsOrderAdmissibleSegment`, `TauCeti.ScatteringDiagram.crossingParams`, `TauCeti.ScatteringDiagram.IsOrderAdmissiblePath`, `TauCeti.ScatteringDiagram.IsAdmissiblePath`
- `TauCeti.wallCrossingSign`, `TauCeti.exists_nontrivial_planar_scatteringDiagram_admissiblePath`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.Wall (Polyhedral Walls, Scattering Diagrams, and Admissible Paths). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.Wall (Polyhedral Walls, Scattering Diagrams, and Admissible Paths). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.Wall (Polyhedral Walls, Scattering Diagrams, and Admissible Paths). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.Wall (Polyhedral Walls, Scattering Diagrams, and Admissible Paths). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.Wall (Polyhedral Walls, Scattering Diagrams, and Admissible Paths). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.Wall (Polyhedral Walls, Scattering Diagrams, and Admissible Paths). (15 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in ScatteringDiagram.Wall (Polyhedral Walls, Scattering Diagrams, and Admissible Paths). (13 declarations; Kontsevich & Soibelman 2007; Gross, Pandharipande & Siebert 2010; Gross, Hacking, Keel & Kontsevich 2017; Bridgeland 2017)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Kirillov 2008](https://doi.org/10.1017/cbo9780511755156), *An Introduction to Lie Groups and Lie Algebras*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Gross, Hacking, Keel & Kontsevich 2017](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Bridgeland 2017](https://doi.org/10.14231/ag-2017-027), *Scattering diagrams, Hall algebras and stability conditions*


