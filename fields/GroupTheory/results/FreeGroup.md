# Free Group

Area `PaperLib.GroupTheory.FreeGroup` of DeepMind's PaperLib: 39 modules, 1,733 public theorems, 384 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianSplitting` | 11 | Subgroups of Free Abelian Groups and Splitting via Free-Group Abelianizations |
| `AlgebraicClosure` | 24 | Normal Subgroups of Free Groups and Algebraic Closure |
| `AlgebraicLamination` | 74 | Algebraic Laminations on Free Groups, Symbolic Coding, and Cooper Factor Transfer |
| `BoundedCancellation` | 16 | Cooper's Bounded Cancellation Lemma and Word-Length Quasi-Isometry in Free Groups |
| `CayleyAxis` | 48 | Hyperbolic Axes in the Cayley Tree of a Free Group |
| `CentralTree` | 89 | The Central Tree Property, Free Bases, and Word-Metric Counting in Free Groups |
| `Cogrowth` | 44 | Subgroup Cogrowth, Critical Exponent, and Good-Conjugate Growth Bounds in Free Groups |
| `CogrowthFormula` | 21 | The Cohen–Grigorchuk Cogrowth Formula and Schreier Co-Spectral Radius in Free Groups |
| `Cohomology` | 28 | Free Group Cohomology Vanishing, Cocycle Trivialization, and Kernel Rank |
| `ConjugationQuotient` | 26 | Free-Group Conjugation Quotients, Subgroup Conjugacy Fibers, and Boundary Coset Loci |
| `CriticalExponentIRS` | 13 | Critical Exponents of Invariant Random Subgroups in Free Groups |
| `CyclicallyReducedCount` | 61 | Cyclically Reduced Word Counting, Cyclic Closures, and Power-Free Words |
| `FoxCalculus` | 63 | Fox Free Differential Calculus |
| `FreeFactor` | 105 | Retracts, Free Factors, Simple Words, Test Elements, and Basis Length Minimization |
| `FreeFactorSplitting` | 35 | Internal Free Products, Free Factors, and Equal-Rank Transitivity |
| `FreeGroupBoundary` | 10 | Basis-Free Gromov Boundary of Finitely Generated Free Groups |
| `GroundedSet` | 79 | Grounded Subsets, Cayley Enlargements, and Dévissage in Free Groups |
| `GroupAlgGeom/Morphism` | 129 | Coefficient Isomorphisms, Polynomial Morphisms, Products, and Graphs |
| `GroupAlgGeom/NoetherianExtension` | 28 | Product and Finite-Index Permanence of Equational Noetherianity |
| `GroupAlgGeom/Quasivariety` | 56 | Cartesian-Power Separation and Logical Quasivarieties over Groups |
| `GroupAlgGeom/RadicalIdeal` | 72 | Radical Ideals, Prime Ideals, and Radical Decomposition over Groups |
| `HallSeparability` | 34 | Marshall Hall's Subgroup Separability Theorem for Free Groups |
| `KuroshFreeFactor` | 11 | Kurosh Free-Factor Intersection in Free Groups |
| `LyndonEquation` | 6 | Lyndon's Equation Theorem in Free Groups |
| `MagnusWitt` | 83 | Magnus–Witt Theorem for Free Groups and Lazard's Quotient Ideals |
| `OneRelator/RationalHomology` | 14 | Rational Homology Euler Characteristic of Finite Graphs of Groups and One-Relator Betti Bounds |
| `PrefixCompletionCount` | 51 | Start-End Reduced Word Counting, Prefix Completions, and Cyclic Rotations |
| `ReducedRay` | 59 | Signed Letter Inversion, Reduced Rays, and the Double Boundary of a Free Group |
| `SchottkyGrowth` | 37 | Schottky Ping-Pong Families, Free Semigroups, and Exponential Orbital Growth |
| `SchreierRank` | 42 | Free Group Rank, Free Groupoid Spanning Trees, and Schreier's Rank Formula |
| `SphericalMap` | 72 | Oriented Spherical Cellular Maps, Corner Alternation, and Melon Maps |
| `SubgroupDevissage` | 66 | Generator Centralizers, Semidirect Presentations, and Subgroup Dévissage |
| `TakahasiTurner` | 26 | Takahasi's Theorem, Imrich–Turner Stable Images, and Turner Groups |
| `TransvectionPingPong` | 28 | Rank-One Transvections, Ping-Pong Dynamics, and Word Growth |
| `UnitaryGeneric` | 20 | Haar-Generic Free Subgroups of Unitary and Special Unitary Matrix Groups |
| `UnitaryWitness` | 35 | Explicit Free and Projectively Free Subgroups of Orthogonal and Unitary Matrix Groups |
| `WhiteheadGraph` | 40 | Cyclic Whitehead Graphs, Vertex-Deletion Disconnection, and Cut-Vertex Criteria |
| `WittFormula` | 47 | Witt's Necklace Formula and Aperiodic Word Counting |
| `ZieschangTestWord` | 30 | Zieschang Test Words, Characteristic Square-Commutator Subgroups, and Length Minimization |

### Subgroups of Free Abelian Groups and Splitting via Free-Group Abelianizations

`PaperLib.GroupTheory.FreeGroup.AbelianSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/AbelianSplitting.lean) · 11 public theorems · 1 definitions · 261 lines

This module packages arbitrary-rank Dedekind freeness for additive subgroups of `I →₀ ℤ`, the canonical multiplicative equivalence `FreeGroup.abelianizationEquivFinsupp` identifying `Abelianization (FreeGroup I)` with `Multiplicative (I →₀ ℤ)`, and the resulting section and complement splitting theorems for abelian groups whose quotients embed into `Abelianization (FreeGroup I)`.

**Main Results**

- `AddSubgroup.exists_basis_finsupp_int` and `AddSubgroup.exists_addEquiv_finsupp_int`: every additive subgroup of `I →₀ ℤ` admits a `ℤ`-basis indexed by a subset `J : Set I` and is additively equivalent to `J →₀ ℤ`.
- `AddSubgroup.exists_section_of_injective_finsupp_int`: every surjection `A →+ B` of additive abelian groups splits whenever `B` embeds into `I →₀ ℤ`.
- `FreeGroup.abelianizationEquivFinsupp`: the canonical multiplicative equivalence `Abelianization (FreeGroup I) ≃* Multiplicative (I →₀ ℤ)`.
- `FreeGroup.exists_section_of_injective_abelianization`: every surjection `A →* B` from a commutative group splits whenever `B` embeds into `Abelianization (FreeGroup I)`.
- `FreeGroup.exists_complement_of_quotient_injective_abelianization`, `FreeGroup.exists_complement_of_ker_eq`, and `FreeGroup.exists_complement_in_comm_subgroup`: splitting of kernels and commutator intersections inside abelian subgroups via maps into `Abelianization (FreeGroup I)`.
- `FreeGroup.surjective_lift_id`: every group is a quotient of the free group on its underlying type via `FreeGroup.lift id`.

**Literature-linked results**

- *theorem, exact match* — Subgroups of arbitrary-rank free abelian groups are free abelian, surjections onto subgroups of free abelianizations split, and every group is a quotient of a free group. (6 declarations; Robinson 1996)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Normal Subgroups of Free Groups and Algebraic Closure

`PaperLib.GroupTheory.FreeGroup.AlgebraicClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/AlgebraicClosure.lean) · 24 public theorems · 4 definitions · 687 lines

This module proves that nontrivial finitely generated normal subgroups of free groups have finite index, and develops the algebraic closure of subgroups in finitely generated free groups following Miasnikov--Ventura--Weil: idempotence, free-factor characterization, transitivity inside free factors, intermediate-subgroup invariance, compatibility with internal free products, and algebraicity of finite-index subgroups.

**Main definitions**

- `Subgroup.IsAlgebraicIn K`: `K ≤ G` is algebraic in `G`, i.e., the only free factor of `G` containing `K` is `⊤`.
- `Subgroup.algebraicClosure K`: the intersection of all free factors of `G` containing `K`.

**Main results**

- `IsFreeGroup.finiteIndex_of_fg_of_normal`: every nontrivial finitely generated normal subgroup of a free group has finite index.
- `IsFreeGroup.eq_top_of_isFreeFactor_of_finiteIndex`: finite-index free factors of finitely generated free groups equal `⊤`.
- `IsFreeGroup.algebraicClosure_isFreeFactor`, `IsFreeGroup.isAlgebraicIn_algebraicClosure`, `IsFreeGroup.algebraicClosure_subgroupOf_eq`, `IsFreeGroup.algebraicClosure_eq_of_intermediate`, `IsFreeGroup.algebraicClosure_iSup_of_coprodI_bijective`, `IsFreeGroup.bijective_coprodI_algebraicClosure_iSup`, `IsFreeGroup.isAlgebraicIn_of_finiteIndex`: fundamental properties of the algebraic closure.

**Literature-linked results**

- *theorem, exact match* — Every nontrivial finitely generated normal subgroup of a free group has finite index, and no proper free factor has finite index. (2 declarations; Karrass & Solitar 1957)
- *theorem, exact match* — Free-factor closure, idempotence, transitivity, intermediate invariance, and internal free-product compatibility of algebraic closure in free groups. (7 declarations; Miasnikov, Ventura & Weil 2007)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Karrass & Solitar 1957](https://doi.org/10.1090/s0002-9939-1957-0086813-1), *Note on a Theorem of Schreier*; [Miasnikov, Ventura & Weil 2007](https://doi.org/10.1007/978-3-7643-8412-8_12), *Algebraic Extensions in Free Groups*


### Algebraic Laminations on Free Groups, Symbolic Coding, and Cooper Factor Transfer

`PaperLib.GroupTheory.FreeGroup.AlgebraicLamination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/AlgebraicLamination.lean) · 74 public theorems · 19 definitions · 1,446 lines

Flags: states conjecture(s)

Formalizes basis-free algebraic laminations on finitely generated free groups, their canonical symbolic realizations across free bases, Cooper's bounded-cancellation factor transfer, and Lustig's intrinsic equivalence conjectures, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.SymbolicDynamics.FullShift.reducedSubshift`, `PaperLib.SymbolicDynamics.FullShift.IsReducedSubshift`, `PaperLib.SymbolicDynamics.FullShift.IsFlipInvariantSubshift`, `PaperLib.SymbolicDynamics.FullShift.doubleSubshift`: reduced, flip-invariant, and oriented double two-sided subshifts.
- `PaperLib.FreeGroup.ReducedLamination`, `PaperLib.FreeGroup.reducedLaminationEquivSubshift`: basis-dependent reduced algebraic laminations and their equivalence with reduced flip-invariant subshifts.
- `PaperLib.FreeGroup.DoubleBoundaryGroup`, `PaperLib.FreeGroup.DoubleBoundaryGroup.flip`, `PaperLib.FreeGroup.doubleBoundaryHomeomorph`: basis-free double boundary of a free group and its basis-induced equivariant homeomorphisms.
- `PaperLib.FreeGroup.AlgebraicLamination`, `PaperLib.FreeGroup.AlgebraicLamination.equivReducedLamination`, `PaperLib.FreeGroup.AlgebraicLamination.equivReducedSubshift`, `PaperLib.FreeGroup.AlgebraicLamination.subshift`: basis-free algebraic laminations and their symbolic subshift realizations.
- `PaperLib.FreeGroup.orientedFullLaminationFinTwo`, `PaperLib.FreeGroup.imageLaminationSubshift`, `PaperLib.FreeGroup.IsHomomorphismRecognizableIn`, `PaperLib.FreeGroup.BasisChangeIntrinsicEquivConjecture`, `PaperLib.FreeGroup.HomomorphismLaminationIntrinsicEquivConjecture`: rank-`2` oriented full lamination, homomorphism image subshifts, recognizability, and intrinsic equivalence conjectures.

**Main results**

- `PaperLib.SymbolicDynamics.FullShift.isReduced_of_mem_biLanguage_of_isReducedSubshift`, `PaperLib.SymbolicDynamics.FullShift.isFlipInvariantSubshift_iff_invRev_mem_biLanguage`, `PaperLib.SymbolicDynamics.FullShift.biComplexity_doubleSubshift`: language characterizations and factor complexity `2 * X.biComplexity n` of oriented double subshifts.
- `PaperLib.FreeGroup.continuous_rayPairOfBiWord`, `PaperLib.FreeGroup.reducedLaminationEquivSubshift_le_iff`: continuity and order isomorphism of the reduced lamination correspondence.
- `PaperLib.FreeGroup.doubleBoundaryHomeomorph_smul`, `PaperLib.FreeGroup.doubleBoundaryHomeomorph_flip`, `PaperLib.FreeGroup.AlgebraicLamination.isReducedSubshift_subshift`, `PaperLib.FreeGroup.AlgebraicLamination.isFlipInvariantSubshift_subshift`: equivariance and invariance of symbolic lamination realizations.
- `PaperLib.FreeGroup.cooper_factor_mem_biLanguage`, `PaperLib.FreeGroup.bot_lt_orientedFullLaminationFinTwo`, `PaperLib.FreeGroup.orientedFullLaminationFinTwo_lt_top`, `PaperLib.FreeGroup.cooper_witness_finTwo`: Cooper factor inclusion and rank-`2` separation.

**Literature-linked results**

- *theorem, exact match* — Equivariant basis homeomorphisms of the double boundary and correspondence between algebraic laminations and reduced flip-invariant subshifts. (5 declarations; Coulbois, Hilion & Lustig 2008)
- *theorem, close match* — Bounded-cancellation factor-inclusion transfer across free-basis changes for symbolic languages of algebraic laminations. (1 declaration; Cooper 1987)
- *conjecture, close match* — Lustig's intrinsic equivalence conjectures for symbolic subshifts of algebraic laminations under change of free basis and lamination-recognizable homomorphisms. (2 declarations; Coulbois, Hilion & Lustig 2008)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Coulbois, Hilion & Lustig 2008](https://doi.org/10.1112/jlms/jdn052), *R-trees and laminations for free groups I: algebraic laminations*; [Cooper 1987](https://doi.org/10.1016/0021-8693(87)90229-8), *Automorphisms of free groups have finitely generated fixed point sets*


### Cooper's Bounded Cancellation Lemma and Word-Length Quasi-Isometry in Free Groups

`PaperLib.GroupTheory.FreeGroup.BoundedCancellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/BoundedCancellation.lean) · 16 public theorems · 3 definitions · 587 lines

Formalizes Cooper's bounded cancellation lemma and the bilateral word-metric quasi-isometry bounds for homomorphisms and isomorphisms of finitely generated free groups:

- Maximum generator image norm `FreeGroup.morphMaxNorm` for `φ : FreeGroup A →* FreeGroup B` and upper Lipschitz bound `FreeGroup.norm_map_le_mul : norm (φ x) ≤ morphMaxNorm φ * norm x`, together with `FreeGroup.one_le_morphMaxNorm_of_injective`.
- Two-sided quasi-isometry lower bound `FreeGroup.norm_le_mul_norm_map` for free-group isomorphisms `φ : FreeGroup A ≃* FreeGroup B`.
- Cooper's bounded cancellation constant `FreeGroup.cooperBound φ = 2 * morphMaxNorm φ ^ 2 * morphMaxNorm φ.symm`, the disjoint-pair cancellation bound `FreeGroup.lcp_inv_map_le_cooperBound`, and the common-prefix preservation inequality `FreeGroup.norm_map_prefix_sub_cooperBound_le_lcp`.
- Bilateral word-chopping preservation `FreeGroup.chop_toWord_infix_toWord_map_chop` and `FreeGroup.length_toWord_map_chop_le`, linked to `SymbolicDynamics.FullShift.chop`.
- Explicit non-vacuity witness `FreeGroup.nielsenFinTwoEquiv` on `FreeGroup (Fin 2)` with exact evaluations `morphMaxNorm = 2` and `cooperBound = 16`.

**Main declarations**

- `FreeGroup.morphMaxNorm`, `FreeGroup.morphMaxNorm_def`, `FreeGroup.norm_map_of_le_morphMaxNorm`, `FreeGroup.norm_map_mk_singleton_le`, `FreeGroup.norm_map_mk_le_mul`, `FreeGroup.norm_map_le_mul`, `FreeGroup.one_le_morphMaxNorm_of_injective`.
- `FreeGroup.norm_le_mul_norm_map`, `FreeGroup.cooperBound`, `FreeGroup.cooperBound_def`, `FreeGroup.lcp_inv_map_le_cooperBound`, `FreeGroup.norm_map_prefix_sub_cooperBound_le_lcp`.
- `FreeGroup.chop_toWord_infix_toWord_map_chop`, `FreeGroup.length_toWord_map_chop_le`.
- `FreeGroup.nielsenFinTwoEquiv`, `FreeGroup.morphMaxNorm_nielsenFinTwoEquiv`, `FreeGroup.morphMaxNorm_nielsenFinTwoEquiv_symm`, `FreeGroup.cooperBound_nielsenFinTwoEquiv`, `FreeGroup.exists_lcp_inv_map_pos_and_le_cooperBound`.

**Literature-linked results**

- *theorem, exact match* — Cooper's bounded cancellation lemma and bilateral word-length quasi-isometry bounds for automorphisms of finitely generated free groups. (5 declarations; Cooper 1987)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Cooper 1987](https://doi.org/10.1016/0021-8693(87)90229-8), *Automorphisms of free groups have finitely generated fixed point sets*


### Hyperbolic Axes in the Cayley Tree of a Free Group

`PaperLib.GroupTheory.FreeGroup.CayleyAxis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/CayleyAxis.lean) · 48 public theorems · 11 definitions · 1,395 lines

Flags: 2 formalization caveats

This module defines the bi-infinite hyperbolic axis `FreeGroup.axisEdges` (and its basis-relative version `FreeGroupBasis.axisEdges`) of a nontrivial element in the Cayley tree of a free group, together with the axis intersection length `FreeGroupBasis.axisInterLength`, conjugation, inversion, and integer-power invariance of axes, integer parameterization of cyclically reduced axes, and order-convexity of axis intersections.

**Main declarations**

- `FreeGroup.cayleyLetterEdge`, `FreeGroup.rawAxis`, `FreeGroup.axisEdges`, `FreeGroupBasis.axisEdges`, `FreeGroupBasis.axisInterLength`, `FreeGroup.cayleyLetterEdge_leftMul`, `FreeGroup.cayleyLetterEdge_eq_iff`, `FreeGroup.geodesicEdges_mk_singleton`, `FreeGroup.geodesicEdges_mul_mk_singleton_of_norm`, `FreeGroup.leftMul_prodMap_injective`, `FreeGroup.set_image_prodMap_leftMul_comp`, `FreeGroup.axisEdges_eq_of_decidableEq`: Cayley tree edge encodings, raw bi-infinite periodic edge sets of cyclically reduced words, hyperbolic axis edge sets, and their intersection cardinalities in `ℕ∞`.
- `FreeGroup.zpow_ne_one_of_isCyclicallyReduced`, `FreeGroup.geodesicEdges_pow_of_isCyclicallyReduced`, `FreeGroup.rawAxis_one`, `FreeGroup.geodesicEdges_subset_rawAxis`, `FreeGroup.rawAxis_inv`, `FreeGroup.rawAxis_zpow`, `FreeGroup.rawAxis_conj_of_isCyclicallyReduced`, `FreeGroup.axisEdges_eq_image_rawAxis_reduceCyclically`, `FreeGroup.axisEdges_one`, `FreeGroup.axisEdges_of_isCyclicallyReduced`, `FreeGroup.axisEdges_conj`, `FreeGroup.axisEdges_inv`, `FreeGroup.axisEdges_zpow`, `FreeGroupBasis.axisEdges_one`, `FreeGroupBasis.axisEdges_of_isCyclicallyReduced`, `FreeGroupBasis.axisEdges_conj`, `FreeGroupBasis.axisEdges_inv`, `FreeGroupBasis.axisEdges_zpow`, `FreeGroupBasis.axisInterLength_comm`, `FreeGroupBasis.axisInterLength_self_of_ne_one`: invariance of axes under conjugation, inversion, and nonzero integer powers, and basic intersection properties.
- `FreeGroup.mem_geodesicEdges_iff_exists_idx`, `FreeGroup.axisVertex`, `FreeGroup.axisLetter`, `FreeGroup.axisEdge`, `FreeGroup.axisSeg`, `FreeGroup.axisVertex_add_one`, `FreeGroup.axisVertex_add_nat`, `FreeGroup.not_bar_axisLetter_add_one`, `FreeGroup.isReduced_axisSeg`, `FreeGroup.axisVertex_injective`, `FreeGroup.range_axisEdge_eq_rawAxis`, `FreeGroup.axisEdge_injective`, `FreeGroup.leftMul_rawAxis_order_convex`, `FreeGroup.rawAxis_order_convex`, `FreeGroup.exists_leftMul_interval_of_le_encard_inter`, `FreeGroup.exists_interval_of_le_encard_inter`: integer parameterization of cyclically reduced axes, order-convexity of intersections in the Cayley tree, and extraction of contiguous intervals of axis edges.

**Literature-linked results**

- *theorem, close match* — Invariance of hyperbolic axes under conjugation, inversion, and nonzero powers, bijectivity along cyclically reduced axes, and interval convexity of axis intersections. (6 declarations; Serre 1980)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Culler & Morgan 1987](https://doi.org/10.1112/plms/s3-55.3.571), *Group Actions On R-Trees*


### The Central Tree Property, Free Bases, and Word-Metric Counting in Free Groups

`PaperLib.GroupTheory.FreeGroup.CentralTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/CentralTree.lean) · 89 public theorems · 10 definitions · 1,393 lines

Flags: 1 formalization caveat

This module develops the central tree property for tuples in a free group `FreeGroup α`, proves that every tuple satisfying the central tree property freely generates a free subgroup of rank equal to the tuple size, and establishes exact and asymptotic counting formulas for word-metric spheres, balls, and prefix-sharing subsets in finitely generated free groups.

**Main declarations**

- `FreeGroup.signedElem`: maps a signed index `(i, b) : ι × Bool` to `u i` or `(u i)⁻¹`.
- `FreeGroup.lcp`: longest common prefix length of the reduced words of two elements of `FreeGroup α`, together with the exact product formula `FreeGroup.toWord_mul_eq_take_append_drop` and the self-overlap bound `FreeGroup.two_mul_lcp_self_inv_lt`.
- `FreeGroup.HasCentralTreeProperty`: pairwise cancellation bound `2 * lcp (signedElem u p) (signedElem u q) < min (u p.1).toWord.length (u q.1).toWord.length` for all distinct signed indices `p ≠ q`.
- `FreeGroup.tupleMinLength`, `FreeGroup.tupleMaxLcp`, `FreeGroup.hasCentralTreeProperty_of_two_mul_tupleMaxLcp_lt`: uniform finite-tuple extrema and implication into `FreeGroup.HasCentralTreeProperty`.
- `FreeGroup.lift_injective_of_hasCentralTreeProperty`, `FreeGroup.centralTreeBasis`, `FreeGroup.rank_closure_eq_nat_card_of_hasCentralTreeProperty`, `FreeGroup.rank_closure_eq_of_hasCentralTreeProperty`: injectivity of `FreeGroup.lift u`, explicit `FreeGroupBasis` of `Subgroup.closure (Set.range u)`, and exact rank formula.
- `FreeGroup.wordSphere`, `FreeGroup.wordBall`, `FreeGroup.wordSphereFinset`, `FreeGroup.wordBallFinset`: word-metric spheres and balls as sets and finite sets.
- `FreeGroup.card_wordSphereFinset_zero`, `FreeGroup.card_wordSphereFinset_succ`, `FreeGroup.card_wordBallFinset`, `FreeGroup.card_wordBallFinset_mul_sub_one_add_one`, `FreeGroup.card_wordBallFinset_ge_pow`, `FreeGroup.card_wordBallFinset_le_two_mul_pow`, `FreeGroup.card_wordBallFinset_le_mul_pow`, `FreeGroup.card_wordBallFinset_mul_pow_le`: exact and two-sided exponential cardinality formulas for spheres and balls.
- `FreeGroup.card_wordSphereFinset_lcp_ge_eq`, `FreeGroup.card_wordSphereFinset_lcp_ge`, `FreeGroup.card_wordSphereFinset_lcp_inv_ge`, `FreeGroup.card_wordBallFinset_lcp_ge_sum`, `FreeGroup.card_wordBallFinset_lcp_ge`, `FreeGroup.card_wordBallFinset_lcp_inv_ge_sum`, `FreeGroup.card_wordBallFinset_lcp_inv_ge`, `FreeGroup.card_wordSphereFinset_lcp_self_inv_ge`: exact and upper-bound prefix-sharing counts on spheres and balls.

**Literature-linked results**

- *theorem, close match* — Nielsen small-cancellation freeness of central-tree tuples and exact sphere, ball, and prefix-sharing counts (2r)(2r - 1)^(n - 1) in finitely generated free groups. (6 declarations; Lyndon & Schupp 2001)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Kapovich, Myasnikov, Schupp & Shpilrain 2003](https://doi.org/10.1016/s0021-8693(03)00167-4), *Generic-case complexity, decision problems in group theory, and random walks*


### Subgroup Cogrowth, Critical Exponent, and Good-Conjugate Growth Bounds in Free Groups

`PaperLib.GroupTheory.FreeGroup.Cogrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/Cogrowth.lean) · 44 public theorems · 7 definitions · 1,473 lines

Flags: 1 formalization caveat

This module develops subgroup word-metric growth counts, critical exponents, cogrowth Poincaré series, and deterministic critical-exponent lower bounds in finitely generated free groups `FreeGroup α` (`2 ≤ Fintype.card α`).

**Main declarations**

- `FreeGroup.stdSymmGenSet`, `FreeGroup.stdSymmGenSet_nonempty`, `FreeGroup.goodConjWords`, `FreeGroup.toWord_conj_of_mem_goodConjWords`, `FreeGroup.length_toWord_conj_of_mem_goodConjWords`, `FreeGroup.card_goodConjWords_succ_ge`: standard symmetric generating set and cancellation-free conjugators with exponential sphere lower bounds.
- `Subgroup.ballCard`, `Subgroup.sphereCard`, `Subgroup.ballCard_eq_card_filter`, `Subgroup.sphereCard_eq_card_filter`, `Subgroup.criticalExponent`, `Subgroup.cogrowthSeries`, `Subgroup.criticalExponent_nonneg`, `Subgroup.criticalExponent_le_log_two_mul_card_sub_one`, `Subgroup.criticalExponent_bot`, `Subgroup.criticalExponent_top`, `Subgroup.criticalExponent_mono`, `Subgroup.criticalExponent_conj`, `Subgroup.cogrowthSeries_lt_top`, `Subgroup.cogrowthSeries_eq_top`: subgroup word-metric counts, critical exponent, and cogrowth Poincaré series convergence and divergence dichotomy.
- `Subgroup.lt_criticalExponent_of_prefixFree`, `Subgroup.half_log_lt_criticalExponent_of_prefixFree`, `Subgroup.exists_half_log_lt_criticalExponent_of_goodConj_density`: prefix-free free-subsemigroup and deterministic conjugate-density critical-exponent lower bounds.
- `Subgroup.criticalExponent_bot_fin_two`, `Subgroup.criticalExponent_top_fin_two`, `Subgroup.criticalExponent_freeGroupParitySubgroup`, `Subgroup.exists_nontrivial_criticalExponent_dichotomy`: `[Nontrivial]` witnesses on `FreeGroup (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Abscissa of convergence of the cogrowth series and strict (1/2) log(2r - 1) critical-exponent lower bounds from prefix-free and good-conjugate density. (5 declarations; Gekhtman & Levit 2019)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Cohen 1982](https://doi.org/10.1016/0022-1236(82)90090-8), *Cogrowth and amenability of discrete groups*; [Gekhtman & Levit 2019](https://doi.org/10.1007/s00039-019-00485-5), *Critical exponents of invariant random subgroups in negative curvature*


### The Cohen–Grigorchuk Cogrowth Formula and Schreier Co-Spectral Radius in Free Groups

`PaperLib.GroupTheory.FreeGroup.CogrowthFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/CogrowthFormula.lean) · 21 public theorems · 6 definitions · 1,245 lines

Flags: 1 formalization caveat

This module establishes the tree-walk generating function identity, the Cohen–Grigorchuk cogrowth formula for both standard random-walk return probabilities `Subgroup.stdReturnProb` and the operator-norm Schreier co-spectral radius `Subgroup.coSpectralRadius`, and strict-regime injectivity of the cogrowth formula in finitely generated free groups `FreeGroup α` (`2 ≤ Fintype.card α`).

**Main declarations**

- `Subgroup.stdReturnCount`, `Subgroup.stdReturnProb`, `Subgroup.stdReturnProb_eq_schreierReturnProb`, `Subgroup.tendsto_stdReturnProb_two_mul_rpow`: standard random-walk return counts and probabilities, identification with `Subgroup.schreierReturnProb`, and convergence of $2n$-th roots to `Subgroup.coSpectralRadius`.
- `Subgroup.tsum_stdReturnCount_mul_pow`, `Subgroup.cohen_grigorchuk_returnProb_of_le`, `Subgroup.cohen_grigorchuk_returnProb_of_lt`, `Subgroup.cohen_grigorchuk_returnProb`, `Subgroup.criticalExponent_eq_of_returnProb_eq`: tree-walk generating function identity, Cohen–Grigorchuk return-probability formula, and strict-regime critical-exponent equality.
- `Subgroup.cohen_grigorchuk_coSpectralRadius_of_le`, `Subgroup.cohen_grigorchuk_coSpectralRadius_of_lt`, `Subgroup.cohen_grigorchuk_coSpectralRadius`, `Subgroup.criticalExponent_eq_of_coSpectralRadius_eq`: Cohen–Grigorchuk formula directly on `H.coSpectralRadius (FreeGroup.stdSymmGenSet α)` and strict-regime critical-exponent equality from equal co-spectral radii.
- `Subgroup.coSpectralRadius_bot_stdSymmGenSet`, `Subgroup.coSpectralRadius_bot_stdSymmGenSet_fin_two`, `Subgroup.exists_nontrivial_coSpectralRadius_cogrowth_dichotomy`: Kesten–Grigorchuk trivial subgroup value and `[Nontrivial]` witnesses on `FreeGroup (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Tree-walk generating function identity and the Cohen-Grigorchuk formula relating the Schreier co-spectral radius to the subgroup cogrowth critical exponent. (4 declarations; Cohen 1982)
- *theorem, exact match* — Kesten's spectral radius sqrt(2r - 1) / r for the simple random walk on the free group of rank r. (2 declarations; Kesten 1959)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Cohen 1982](https://doi.org/10.1016/0022-1236(82)90090-8), *Cogrowth and amenability of discrete groups*; [Kesten 1959](https://doi.org/10.1090/s0002-9947-1959-0109367-6), *Symmetric random walks on groups*


### Free Group Cohomology Vanishing, Cocycle Trivialization, and Kernel Rank

`PaperLib.GroupTheory.FreeGroup.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/Cohomology.lean) · 28 public theorems · 10 definitions · 1,093 lines

Using the integral Fox differential calculus from `PaperLib.GroupTheory.FreeGroup.FoxCalculus` (transferred to an arbitrary commutative coefficient ring $k$ via the integer-cast algebra map), this module constructs the canonical length-$1$ projective resolution of the trivial $\mathrm{FreeGroup}\,\alpha$-representation $k$: \[ 0 \longrightarrow \bigoplus_{a \in \alpha} k[\mathrm{FreeGroup}\,\alpha] \xrightarrow{\;d_1\;} k[\mathrm{FreeGroup}\,\alpha] \xrightarrow{\;\varepsilon\;} k \longrightarrow 0, \] where $\varepsilon$ is the coefficient-sum augmentation and $d_1$ maps the $a$-th free basis generator to $\mathrm{of}(a) - 1$. Exactness at $k[\mathrm{FreeGroup}\,\alpha]$ follows from Fox's fundamental augmentation identity on finite subsets, while injectivity of $d_1$ follows from the $k$-linear Fox partial derivatives $\partial / \partial x_a$.

**Main definitions**

- `FreeGroup.resolutionAugmentation`: augmentation morphism $k[\mathrm{FreeGroup}\,\alpha] \to k$.
- `FreeGroup.resolutionDiff`: Fox-differential boundary morphism $\bigoplus_{a \in \alpha} k[\mathrm{FreeGroup}\,\alpha] \to k[\mathrm{FreeGroup}\,\alpha]$.
- `FreeGroup.resolutionComplex`, `FreeGroup.resolution`: explicit length-$1$ projective resolution of the trivial representation `Rep.trivial k (FreeGroup α) k`.

**Main results**

- `FreeGroup.resolutionDiff_injective`, `FreeGroup.resolutionDiff_comp_resolutionAugmentation`, `FreeGroup.exists_resolutionDiff_eq_sub_augmentation`: injectivity of `FreeGroup.resolutionDiff` and exactness with `FreeGroup.resolutionAugmentation`.
- `FreeGroup.isZero_groupCohomology_add_two`, `FreeGroup.isZero_groupCohomology_of_two_le`, `IsFreeGroup.isZero_groupCohomology_add_two`, `IsFreeGroup.isZero_groupCohomology_of_two_le`: vanishing of `groupCohomology A d` in all degrees $d \ge 2$ for free groups.
- `IsFreeGroup.exists_normalized_coboundary_ker_eq_one`, `FreeGroup.exists_normalized_coboundary_ker_eq_one`: normalized $3$-cochain trivialization of a pulled-back normalized $4$-cocycle with trivial restriction to $\ker(\rho)$.
- `FreeGroup.rank_ker_of_surjective_finite`, `FreeGroup.card_generators_ker_of_surjective_finite`, `FreeGroup.kerMulEquivFreeGroupFin`: Schreier rank and free-group isomorphism $\ker(\rho) \simeq^* \mathrm{FreeGroup}(\mathrm{Fin}(|Q|(n - 1) + 1))$ for finite-quotient epimorphisms $\rho : \mathrm{FreeGroup}(\mathrm{Fin}\,n) \to Q$ ($n \ge 1$).
- `FreeGroup.not_isZero_groupCohomology_one_finTwo`, `FreeGroup.exists_nontrivial_normalized_fourCocycle_trivialization_finTwo`: sharpness and `[Nontrivial]` evaluations on `FreeGroup (Fin 2)` and `Multiplicative (ZMod 2)`.

**Literature-linked results**

- *theorem, close match* — Exactness of the Fox augmentation resolution, vanishing of H^n(F, A) for all n >= 2, coboundary trivialization of pulled-back cocycles, and finite-quotient kernel rank. (5 declarations; Swan 1969)

**Sources**: [Hilton & Stammbach 1971](https://doi.org/10.1007/978-1-4684-9936-0), *A Course in Homological Algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Swan 1969](https://doi.org/10.1016/0021-8693(69)90030-1), *Groups of cohomological dimension one*


### Free-Group Conjugation Quotients, Subgroup Conjugacy Fibers, and Boundary Coset Loci

`PaperLib.GroupTheory.FreeGroup.ConjugationQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/ConjugationQuotient.lean) · 26 public theorems · 6 definitions · 411 lines

This module establishes:

1. the target-conjugation `MulAction` of `ConjAct G` on monoid homomorphisms `H →* G`, the `ConjAct G`-equivariance of `FreeGroup.lift` and `FreeGroup.lift.symm`, and the resulting canonical bijection `PaperLib.FreeGroup.homConjOrbitEquiv` between conjugation orbit quotients of `FreeGroup ι →* G` and diagonal conjugation orbit quotients of `ι → G`;
2. the triviality characterization `PaperLib.ConjClasses.map_subtype_eq_one_iff` and `Unique` instance on `{ c : ConjClasses H // ConjClasses.map H.subtype c = 1 }`;
3. the dichotomy for boundary-constrained coset sections `{ σ : C → G ⧸ H // ∀ c, B c → σ c = QuotientGroup.mk 1 }` between uniqueness when every component has nonempty boundary (`PaperLib.Subgroup.uniqueBoundaryCosetSection`, `PaperLib.Subgroup.eq_mk_one_of_locallyConstant_of_nonempty_boundary`) and the `G ⧸ H` fiber when a closed component is adjoined (`PaperLib.Subgroup.mixedBoundaryCosetSectionEquiv`).

**Main definitions**

- `PaperLib.MonoidHom.instSMulConjAct`, `PaperLib.MonoidHom.instMulActionConjAct`: scoped target-conjugation action of `ConjAct G` on `H →* G` via `(g • φ) x = ConjAct.ofConjAct g * φ x * (ConjAct.ofConjAct g)⁻¹` (activated by `open PaperLib`).
- `PaperLib.FreeGroup.homConjOrbitEquiv`: canonical bijection between conjugation orbit quotients of `FreeGroup ι →* G` and diagonal conjugation orbit quotients of `ι → G`.
- `PaperLib.ConjClasses.instUniqueMapSubtypeEqOne`: scoped `Unique` instance on the fiber of `ConjClasses.map H.subtype` over `1` (with `PaperLib.ConjClasses.coe_default_mapSubtypeEqOne`).
- `PaperLib.Subgroup.uniqueBoundaryCosetSection`, `PaperLib.Subgroup.mixedBoundaryCosetSectionEquiv`: uniqueness for everywhere-bounded coset sections and canonical identification with `G ⧸ H` when one closed component is adjoined.

**Main results**

- `PaperLib.MonoidHom.conjAct_smul_def`, `PaperLib.MonoidHom.conjAct_smul_apply`, `PaperLib.MonoidHom.toConjAct_smul_apply`, `PaperLib.MonoidHom.conjAct_smul_one`, `PaperLib.MonoidHom.conjAct_smul_comp`, `PaperLib.MonoidHom.comp_conjAct_smul`, `PaperLib.MonoidHom.toConjAct_smul_eq_self_iff`: algebraic laws for target conjugation.
- `PaperLib.FreeGroup.lift_smul`, `PaperLib.FreeGroup.lift_symm_smul`, `PaperLib.FreeGroup.orbitRel_conjAct_iff`, `PaperLib.FreeGroup.nontrivial_homConjOrbit_of_nonempty`, `PaperLib.FreeGroup.nontrivial_homConjOrbit_iff`: equivariance of generator evaluation and nontriviality of the homomorphism conjugation orbit quotient.
- `PaperLib.ConjClasses.map_eq_one_iff_of_injective`, `PaperLib.ConjClasses.map_subtype_eq_one_iff`: characterization of the identity fiber under injective monoid homomorphisms and subgroup inclusions.
- `PaperLib.Subgroup.eq_mk_one_of_boundaryCosetSection`, `PaperLib.Subgroup.eq_mk_one_of_locallyConstant_of_nonempty_boundary`, `PaperLib.Subgroup.nontrivial_mixedBoundaryCosetSection_iff`, `PaperLib.Subgroup.nontrivial_mixedBoundaryCosetSection_of_ne_top`, `PaperLib.Subgroup.card_mixedBoundaryCosetSection`: uniqueness under nonempty boundaries and nontriviality / index cardinality for mixed closed-and-bounded coset sections.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*


### Critical Exponents of Invariant Random Subgroups in Free Groups

`PaperLib.GroupTheory.FreeGroup.CriticalExponentIRS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/CriticalExponentIRS.lean) · 13 public theorems · 1 definitions · 651 lines

For a finitely generated free group `FreeGroup α` (`2 ≤ Fintype.card α`), this module establishes Chabauty continuity, Borel measurability, and conjugation invariance of subgroup word-metric counts and critical exponents, and proves the Gekhtman–Levit critical-exponent gap theorem for invariant random subgroups (IRSs) of free groups: for every IRS `μ` on `Subgroup (FreeGroup α)`, `μ`-almost every subgroup `H` satisfies either `H = ⊥` or `(1 / 2) * Real.log (2 * Fintype.card α - 1) < H.criticalExponent`.

**Main results**

- `Subgroup.continuous_ballCard`, `Subgroup.continuous_sphereCard`, `Subgroup.measurable_ballCard`, `Subgroup.measurable_sphereCard`: Chabauty continuity and measurability of `Subgroup.ballCard` and `Subgroup.sphereCard`.
- `Subgroup.measurable_criticalExponent`, `Subgroup.criticalExponent_conjAct_smul`: Borel measurability and `ConjAct (FreeGroup α)`-invariance of `Subgroup.criticalExponent`.
- `Subgroup.ae_eq_bot_or_half_log_lt_criticalExponent_of_isInvariantRandomSubgroup`: the Gekhtman–Levit critical-exponent gap theorem for IRSs of finitely generated non-abelian free groups.
- `Subgroup.ae_half_log_lt_criticalExponent_of_isInvariantRandomSubgroup_of_bot_null`, `Subgroup.exists_ae_eq_const_criticalExponent_of_isErgodicIRS`, `Subgroup.eq_dirac_bot_or_ae_half_log_lt_criticalExponent_of_isErgodicIRS`: corollaries for atomless-at-`⊥` IRSs and ergodic IRSs.
- `Subgroup.isErgodicIRS_dirac_freeGroupParitySubgroup_criticalExponent`, `Subgroup.criticalExponent_zpowers_of_fin_two`, `Subgroup.not_isInvariantRandomSubgroup_dirac_zpowers_fin_two`: nontrivial positive and conjugation-invariance sharpness examples on `FreeGroup (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Chabauty continuity of finite ball counts, Borel measurability and conjugation invariance of critical exponents, and a.e. constancy on ergodic invariant random subgroups. (4 declarations; Abért, Glasner & Virág 2014)
- *theorem, exact match* — Gekhtman-Levit critical-exponent gap theorem: every nontrivial subgroup in the support of an IRS of F_r almost surely has critical exponent strictly greater than (1/2) log(2r - 1). (3 declarations; Gekhtman & Levit 2019)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Abért, Glasner & Virág 2014](https://doi.org/10.1215/00127094-2410064), *Kesten's theorem for invariant random subgroups*; [Gekhtman & Levit 2019](https://doi.org/10.1007/s00039-019-00485-5), *Critical exponents of invariant random subgroups in negative curvature*


### Cyclically Reduced Word Counting, Cyclic Closures, and Power-Free Words

`PaperLib.GroupTheory.FreeGroup.CyclicallyReducedCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/CyclicallyReducedCount.lean) · 61 public theorems · 6 definitions · 1,419 lines

This module develops counting formulas for cyclically reduced spheres and balls in finitely generated free groups `FreeGroup α`, cyclic rotations and symmetric closures of relator lists, and the combinatorial characterization of power-free cyclically reduced words.

**Main declarations**

- `FreeGroup.cycWordSphere`, `FreeGroup.cycWordSphereFinset`, `FreeGroup.cycWordBallFinset`: spheres and length-interval balls of cyclically reduced elements in `FreeGroup α`.
- `FreeGroup.card_cycWordSphereFinset_zero`, `FreeGroup.card_cycWordSphereFinset_one`, `FreeGroup.card_cycWordSphereFinset_two`, `FreeGroup.card_cycWordSphereFinset_succ_succ`, `FreeGroup.card_cycWordSphereFinset_int`, `FreeGroup.card_cycWordSphereFinset`, `FreeGroup.card_cycWordSphereFinset_nat`: Rivin's exact formula $(2r - 1)^\ell + 1 + (r - 1)(1 + (-1)^\ell)$ ($\ell \ge 1$, $r \ge 1$) for cyclically reduced sphere cardinalities and its mismatch at $\ell = 0$.
- `FreeGroup.pow_le_card_cycWordSphereFinset`, `FreeGroup.card_cycWordSphereFinset_le_pow_add`, `FreeGroup.card_cycWordSphereFinset_le_two_mul_pow`, `FreeGroup.pow_le_card_cycWordBallFinset`, `FreeGroup.card_cycWordSphereFinset_filter_prefix_ge`, `FreeGroup.card_cycWordSphereFinset_filter_prefix_eq_one`, `FreeGroup.card_cycWordSphereFinset_filter_prefix_ge_real`: upper and lower bounds on cyclically reduced spheres, balls, and prefix-sharing subsets.
- `FreeGroup.cyclicRotate`, `FreeGroup.cyclicSymmFinset`: left cyclic rotation and the finite symmetrized cyclic closure $W^S$ of a list of words in `FreeGroup α`.
- `FreeGroup.IsCyclicallyReduced.cyclicRotate_ne_inv_cyclicRotate`, `FreeGroup.IsCyclicallyReduced.card_cyclicSymmFinset_singleton_eq_iff`, `FreeGroup.IsCyclicallyReduced.card_cyclicSymmFinset_singleton_lt_iff`: characterization of non-identity power-free cyclically reduced words via $|(w)^S| = 2|w|$, together with the empty-word counterexample and witnesses on `FreeGroup (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Rivin's exact counting formula (2r - 1)^l + 1 + (r - 1)(1 + (-1)^l) for cyclically reduced words of length l >= 1 in a free group of rank r. (4 declarations; Rivin 2010)
- *theorem, close match* — Combinatorial characterization of non-proper-power cyclically reduced words via distinctness of all 2|w| cyclic rotations and inverses. (3 declarations; Lyndon & Schupp 2001)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Rivin 2010](https://doi.org/10.1215/ijm/1299679752), *Growth in free groups (and other stories)—twelve years later*


### Fox Free Differential Calculus

`PaperLib.GroupTheory.FreeGroup.FoxCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/FoxCalculus.lean) · 63 public theorems · 5 definitions · 771 lines

This module formalizes Ralph H. Fox's free differential calculus on integral free group rings $\mathbb{Z}[\mathrm{FreeGroup}\,\alpha]$. We bridge `TauCeti.MonoidAlgebra.augmentation` on $\mathbb{Z}[\mathrm{FreeGroup}\,\alpha]$ to the bialgebra counit `Bialgebra.counitAlgHom`, construct the Fox semidirect product $\mathbb{Z}[F_\alpha] \rtimes F_\alpha$ and universal lift `FreeGroup.foxSemidirectLift`, define the word and $\mathbb{Z}$-linear Fox partial derivatives `FreeGroup.foxGroupDeriv` and `FreeGroup.foxDeriv` without decidability assumptions on $\alpha$, prove the 1-cocycle, inverse, twisted Leibniz, uniqueness, conjugation, natural and integer power, generator-injection functoriality, subgroup-closure support, isolated-occurrence, and substitution chain rules, and establish Fox's fundamental augmentation identity together with its evaluation on relators and concrete `[Nontrivial]` witnesses on `FreeGroup (Fin 2)`.

**Main declarations**

- `FreeGroup.augmentation_eq_counitAlgHom`, `FreeGroup.augmentation_apply_eq_counit`, `FreeGroup.augmentation_of`: identification of `TauCeti.MonoidAlgebra.augmentation` on `MonoidAlgebra ℤ (FreeGroup α)` with `Bialgebra.counitAlgHom` and `Coalgebra.counit`.
- `FreeGroup.FoxSemidirect`, `FreeGroup.FoxSemidirect.wordHom`, `FreeGroup.foxSemidirectLift`, `FreeGroup.foxGroupDeriv`, `FreeGroup.foxDeriv`: Fox semidirect product group and word and $\mathbb{Z}$-linear Fox partial derivatives.
- `FreeGroup.foxGroupDeriv_mul`, `FreeGroup.foxGroupDeriv_inv`, `FreeGroup.foxGroupDeriv_of_inv`, `FreeGroup.foxDeriv_mul`, `FreeGroup.foxGroupDeriv_unique`, `FreeGroup.foxDeriv_unique`: 1-cocycle rule, inverse rule, twisted Leibniz rule, and uniqueness of Fox derivations.
- `FreeGroup.foxGroupDeriv_conj`, `FreeGroup.foxGroupDeriv_conj_inv`, `FreeGroup.map_foxGroupDeriv_conj_of_map_eq_one`, `FreeGroup.foxGroupDeriv_pow`, `FreeGroup.foxGroupDeriv_inv_pow`, `FreeGroup.foxGroupDeriv_zpow_pos`, `FreeGroup.foxGroupDeriv_zpow_neg`, `FreeGroup.mul_foxGroupDeriv_zpow_neg`, `FreeGroup.foxGroupDeriv_map_of_injective`, `FreeGroup.foxGroupDeriv_map_eq_zero_of_notMem_range`, `FreeGroup.foxGroupDeriv_lift`, `FreeGroup.foxGroupDeriv_eq_zero_of_mem_closure`, `FreeGroup.foxGroupDeriv_mul_of_mul`, `FreeGroup.foxGroupDeriv_mul_of_inv_mul`, `FreeGroup.foxGroupDeriv_mul_of_mul_of_inv_mul`: conjugation, power, functoriality, chain rule, subgroup support, and isolated-occurrence formulas.
- `FreeGroup.exists_finset_foxGroupDeriv_eq_zero`, `FreeGroup.sum_foxGroupDeriv_mul_sub_one_of_subset`, `FreeGroup.sum_foxGroupDeriv_mul_sub_one`, `FreeGroup.sum_foxDeriv_mul_sub_one`, `FreeGroup.sum_map_foxGroupDeriv_mul_sub_one`, `FreeGroup.sum_map_foxGroupDeriv_mul_sub_one_eq_zero`, `FreeGroup.foxGroupDeriv_commutator_finTwo_zero`, `FreeGroup.foxGroupDeriv_commutator_finTwo_zero_ne_zero`: finite generator support, Fox's fundamental identity, vanishing on relators, and rank-$2$ non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Twisted Leibniz, inverse, power, conjugation, and substitution chain rules, uniqueness of Fox derivations, and Fox's fundamental augmentation identity. (9 declarations; Fox 1953)

**Sources**: [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*


### Retracts, Free Factors, Simple Words, Test Elements, and Basis Length Minimization

`PaperLib.GroupTheory.FreeGroup.FreeFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/FreeFactor.lean) · 105 public theorems · 15 definitions · 1,066 lines

This module develops group retracts, free factors, simple elements, Shpilrain test elements, test elements for monomorphisms, Turner groups, cyclic adjacent letter pairs, and basis-relative reduced and cyclically reduced word lengths and length minimization across free bases.

**Main declarations**

- `IsFreeGroup.isHopfian`, `FreeGroupBasis.closure_range`, `Subgroup.isRetract_iff_exists_end`, `Subgroup.IsProperRetract`, `Subgroup.IsRetract.eq_top_of_mulEquiv`: Hopfian free groups, basis generation, retracts, and retract rigidity.
- `Subgroup.IsFreeFactor`, `Subgroup.IsProperFreeFactor`, `FreeGroupBasis.isFreeFactor_closure_image`, `Subgroup.IsFreeFactor.isRetract`, `Group.IsSimpleElement`, `FreeGroupBasis.isSimpleElement_of_isPrimitive`, `FreeGroup.IsPrimitive.isSimpleElement`, `FreeGroup.isPrimitive_and_not_isSimpleElement_fin_one`, `FreeGroupBasis.isSimpleElement_of_not_mem_toWord`, `FreeGroupBasis.exists_mem_reduceCyclically_of_not_isSimpleElement`: free factors, simple elements, primitive vs simple dichotomy, and omitted-generator criteria.
- `Group.IsTestElement`, `Group.IsMonoTestElement`, `Group.IsTurnerGroup`, `Group.not_isTestElement_of_mem_isProperRetract`, `Group.not_isMonoTestElement_of_isSimpleElement`, `FreeGroup.isTestElement_zpow_of_fin_one`, `FreeGroup.isSimpleElement_and_not_isMonoTestElement_of_fin_two`: test elements, monomorphism test elements, Turner groups, obstructions, and rank-`1`/`2` cases.
- `FreeGroup.isCyclicallyReduced_invRev`, `FreeGroup.reduceCyclically_eq_self_of_isCyclicallyReduced`, `FreeGroup.isCyclicallyReduced_mk_reduceCyclically`, `FreeGroup.mk_reduceCyclically_ne_one_iff`, `FreeGroup.cyclicAdjPairs`, `FreeGroup.cyclicTurns_eq_map_cyclicAdjPairs`, `FreeGroup.mem_cyclicAdjPairs_of_isRotated`, `FreeGroup.mem_cyclicAdjPairs_invRev_iff`, `FreeGroup.mem_cyclicAdjPairs_of_infix`: cyclic reduction helpers and cyclic adjacent letter pairs of words.
- `FreeGroupBasis.wordLength`, `FreeGroupBasis.cyclicLength`, `FreeGroupBasis.IsWordPrefix`, `FreeGroupBasis.HasSubword`, `FreeGroupBasis.IsCyclicallyReduced`, `FreeGroupBasis.MinimizesLength`, `FreeGroupBasis.minimizesLength_iff_forall_mulAut`, `FreeGroupBasis.IsCyclicallyReduced.of_minimizesLength`: basis word lengths and minimization.

**Literature-linked results**

- *theorem, close match* — Hopficity of finitely generated free groups and proper-retract/free-factor obstructions for test elements and monomorphism test elements. (5 declarations; Turner 1996)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Shpilrain 1995](https://doi.org/10.1007/bf02762085), *Test elements for endomorphisms of free groups and algebras*; [Turner 1996](https://doi.org/10.1112/blms/28.3.255), *Test Words for Automorphisms of Free Groups*; [Whitehead 1936](https://doi.org/10.2307/1968618), *On Equivalent Sets of Elements in a Free Group*


### Internal Free Products, Free Factors, and Equal-Rank Transitivity

`PaperLib.GroupTheory.FreeGroup.FreeFactorSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/FreeFactorSplitting.lean) · 35 public theorems · 6 definitions · 720 lines

This module provides structural API for binary and indexed internal free products (`Monoid.Coprod` and `Monoid.CoprodI`), group-theoretic properties of `Group.IsFreeFactor`, rank additivity and monotonicity for free factors of finitely generated free groups, and transitivity of automorphisms on equal-rank free factors.

**Main results**

- `Monoid.Coprod.bijective_*`, `Monoid.CoprodI.bijective_*`: transport, splitting, sigma-grouping, and subgroup-restriction equivalences for internal free products.
- `Group.IsFreeFactor.fg`, `Group.IsFreeFactor.map_subtype`, `Group.IsFreeFactor.trans`, `Group.IsFreeFactor.of_coprodI_bijective`, `Group.IsFreeFactor.exists_mulAut_restrict_eq`: finiteness, transitivity, indexed factor extraction, and automorphism extension for free factors.
- `IsFreeGroup.rank_coprod_eq`, `IsFreeGroup.rank_le_of_isFreeFactor`, `IsFreeGroup.eq_top_of_isFreeFactor_of_rank_eq`, `IsFreeGroup.exists_mulAut_map_eq_of_isFreeFactor`: rank additivity, monotonicity, and equal-rank automorphism transitivity in finitely generated free groups.

**Literature-linked results**

- *theorem, close match* — Rank additivity for free products and rank monotonicity and rigidity for free factors of finitely generated free groups. (3 declarations; Stallings 1965)
- *theorem, close match* — Transitivity of free factors, automorphism extension from a free factor, and Aut(F_n)-transitivity on equal-rank free factors. (4 declarations; Hatcher & Vogtmann 1998)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Stallings 1965](https://doi.org/10.1007/bf01112046), *A topological proof of Grushko's theorem on free products*; [Hatcher & Vogtmann 1998](https://doi.org/10.1093/qmathj/49.4.459), *The Complex of Free Factors of a Free Group*


### Basis-Free Gromov Boundary of Finitely Generated Free Groups

`PaperLib.GroupTheory.FreeGroup.FreeGroupBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/FreeGroupBoundary.lean) · 10 public theorems · 7 definitions · 565 lines

Constructs the basis-free boundary `FreeGroup.FreeGroupBoundary F` of a finitely generated free group `F` as the quotient of intrinsic boundary-convergent sequences `FreeGroup.IsBoundarySeq F` modulo `FreeGroup.BoundaryEquivRel F`, independent of any choice of basis:

- Basis-local characterizations `FreeGroup.isBoundarySeq_iff_of_basis` and `FreeGroup.boundaryEquivRel_iff_of_basis` via Cooper's bounded cancellation lemma.
- Canonical basis-induced bijection `FreeGroup.boundaryEquiv` and homeomorphism `FreeGroup.boundaryHomeomorph` onto `FreeGroup.ReducedRay A`, yielding compact Hausdorff instances `instT2SpaceFreeGroupBoundary` and `instCompactSpaceFreeGroupBoundary`.
- Continuous left `F`-action `instMulActionFreeGroupBoundary` and `instContinuousConstSMulFreeGroupBoundary`, intertwined with `FreeGroup.boundaryEquiv` via `FreeGroup.boundaryEquiv_smul`.

**Main declarations**

- `FreeGroup.IsBoundarySeq`, `FreeGroup.BoundaryEquivRel`, `FreeGroup.FreeGroupBoundary`, `FreeGroup.isBoundarySeq_iff_of_basis`, `FreeGroup.boundaryEquivRel_iff_of_basis`, `FreeGroup.equivalence_boundaryEquivRel`.
- `FreeGroup.rayOfBoundarySeq`, `FreeGroup.boundarySeqOfRay`, `FreeGroup.boundaryEquiv`, `FreeGroup.boundaryEquiv_transition_prefix`, `FreeGroup.boundaryHomeomorph`, `FreeGroup.instTopologicalSpaceFreeGroupBoundary`, `FreeGroup.instT2SpaceFreeGroupBoundary`, `FreeGroup.instCompactSpaceFreeGroupBoundary`.
- `FreeGroup.isBoundarySeq_mul_left`, `FreeGroup.instSMulFreeGroupBoundary`, `FreeGroup.instMulActionFreeGroupBoundary`, `FreeGroup.boundaryEquiv_smul`, `FreeGroup.instContinuousConstSMulFreeGroupBoundary`.

**Literature-linked results**

- *theorem, close match* — Basis-invariance of boundary convergence via bounded cancellation and equivariance of the canonical homeomorphism onto infinite reduced rays. (4 declarations; Kapovich & Benakli 2002)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Kapovich & Benakli 2002](https://doi.org/10.1090/conm/296/05068), *Boundaries of hyperbolic groups*


### Grounded Subsets, Cayley Enlargements, and Dévissage in Free Groups

`PaperLib.GroupTheory.FreeGroup.GroundedSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/GroundedSet.lean) · 79 public theorems · 12 definitions · 1,283 lines

This module develops the geometry of grounded finite subsets in the left Cayley tree of a free group `FreeGroup α`: signed generators and left-Cayley adjacency, word-suffix order and subtree cutsets, the characterization of grounded subsets via word-suffix closure, unique enlargement directions along the exterior boundary, dévissage induction from `{1}` by single-vertex enlargements, length-first and grounded enumerations, shift-intersection formulas and the tree edge-counting identity under enlargements, and the Toeplitz difference containment lemma.

**Main definitions**

- `PaperLib.FreeGroup.IsSignedGen`, `PaperLib.FreeGroup.LeftCayleyAdj`, `PaperLib.FreeGroup.IsWordSuffix`, `PaperLib.FreeGroup.LeftCayleyConnected`, `PaperLib.FreeGroup.extBoundary`, `PaperLib.FreeGroup.intBoundary`, `PaperLib.FreeGroup.leftMulFinset`: signed generators, left-Cayley adjacency and connectedness, word suffixes, exterior/interior boundaries, and finite left-translation sets.
- `PaperLib.FreeGroup.IsGrounded`, `PaperLib.FreeGroup.IsEnlargement`, `PaperLib.FreeGroup.enumPrefixFinset`, `PaperLib.FreeGroup.IsGroundedEnumeration`, `PaperLib.FreeGroup.IsLengthFirstEnumeration`: grounded finite subsets, exterior-boundary enlargements in a signed-generator direction, and grounded/length-first enumerations.

**Main results**

- `PaperLib.FreeGroup.isGrounded_iff_suffix_closed`, `PaperLib.FreeGroup.isGrounded_singleton_one`, `PaperLib.FreeGroup.isGrounded_wordBallFinset`, `PaperLib.FreeGroup.IsGrounded.union`: suffix-closure characterization of grounded subsets, balls, and unions.
- `PaperLib.FreeGroup.IsGrounded.existsUnique_enlargement_dir`, `PaperLib.FreeGroup.IsGrounded.insert_of_isEnlargement`, `PaperLib.FreeGroup.IsGrounded.induction_on`, `PaperLib.FreeGroup.IsLengthFirstEnumeration.isGroundedEnumeration`: unique enlargement direction, dévissage induction from `{1}`, and groundedness of length-first enumerations.
- `PaperLib.FreeGroup.IsEnlargement.inter_leftMul_self`, `PaperLib.FreeGroup.IsEnlargement.inter_leftMul_inv`, `PaperLib.FreeGroup.IsEnlargement.inter_leftMul_other`, `PaperLib.FreeGroup.IsGrounded.sum_card_inter_leftMul_of`, `PaperLib.FreeGroup.IsGrounded.mem_inter_leftMul_of_inv_mul_eq`: shift-intersection formulas, tree edge-counting identity `∑ a, #(F ∩ a • F) = #F - 1`, and Toeplitz difference containment.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*


### Coefficient Isomorphisms, Polynomial Morphisms, Products, and Graphs

`PaperLib.GroupTheory.FreeGroup.GroupAlgGeom.Morphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/GroupAlgGeom/Morphism.lean) · 129 public theorems · 42 definitions · 1,043 lines

Flags: 1 formalization caveat

This module develops the category of algebraic sets over a group receiving coefficients through an arbitrary homomorphism `ι : G →* H`, building on `TauCeti.GroupTheory.GroupAlgGeom`:

1. **Coefficient-preserving group isomorphisms (`GEquiv`)**: bundled `G`-isomorphisms with `EquivLike`/`MulEquivClass` instances, computable symmetry, upgrade of bijective `GHom`s, evaluation naturality, solution-set bijections (`GEquiv.vEquiv`), radical equality (`Rad_eq_of_gEquiv`), coordinate-group `G`-isomorphisms (`GEquiv.coordGroupGEquiv`), Zariski homeomorphisms (`GEquiv.zariskiHomeomorph`), invariance of domains, equational Noetherianity, separation, and discrimination, and `CoordGroup.gEquivOfCoordinateChange`.
2. **Algebraic sets (`IsAlgebraicSet`)**: fixed-point criterion `V ι (I ι A) = A`, closure under `Set.univ` and intersections, Zariski closedness and domain characterization, and the sharp empty-set criterion `IsAlgebraicSet ι (∅ : Set (X → H)) ↔ ∃ g : G, ι g ≠ 1`.
3. **Polynomial morphisms and coordinate-group equivalence (`PolyHom`, `PolyEquiv`)**: Zariski subspace continuity, the Baumslag–Myasnikov–Remeslennikov contravariant equivalence with coordinate-group `G`-homomorphisms (`PolyHom.coordHomEquiv`) with contravariant functoriality, and the induced equivalence on polynomial isomorphisms (`PolyEquiv.coordGEquiv`).
4. **Cartesian products and graphs (`prodSystem`, `graphSystem`)**: categorical products (`PolyHom.prodEquiv`) and graph varieties (`graphPolyEquiv`, `graphCoordGEquiv`).
5. **Non-vacuity witnesses**: empty loci over `FreeGroup (Fin 2)` vs trivial coefficients, and a non-identity polynomial shear automorphism `(x, y) ↦ (x * y, y)` over any `[Nontrivial H]`.

**Main declarations**

- `PaperLib.GroupAlgGeom.GEquiv`, `PaperLib.GroupAlgGeom.GEquiv.vEquiv`, `PaperLib.GroupAlgGeom.Rad_eq_of_gEquiv`, `PaperLib.GroupAlgGeom.GEquiv.coordGroupGEquiv`, `PaperLib.GroupAlgGeom.GEquiv.zariskiHomeomorph`, `PaperLib.GroupAlgGeom.CoordGroup.gEquivOfCoordinateChange`
- `PaperLib.GroupAlgGeom.IsAlgebraicSet`, `PaperLib.GroupAlgGeom.isAlgebraicSet_iff_V_I_eq`, `PaperLib.GroupAlgGeom.isAlgebraicSet_empty_iff`
- `PaperLib.GroupAlgGeom.PolyHom`, `PaperLib.GroupAlgGeom.PolyHom.continuous`, `PaperLib.GroupAlgGeom.PolyHom.toCoordHom`, `PaperLib.GroupAlgGeom.PolyHom.ofCoordHom`, `PaperLib.GroupAlgGeom.PolyHom.coordHomEquiv`, `PaperLib.GroupAlgGeom.PolyHom.toCoordHom_comp`, `PaperLib.GroupAlgGeom.PolyEquiv`, `PaperLib.GroupAlgGeom.PolyEquiv.coordGEquiv`
- `PaperLib.GroupAlgGeom.inlGX`, `PaperLib.GroupAlgGeom.inrGX`, `PaperLib.GroupAlgGeom.prodSystem`, `PaperLib.GroupAlgGeom.prodVEquiv`, `PaperLib.GroupAlgGeom.fstPolyHom`, `PaperLib.GroupAlgGeom.sndPolyHom`, `PaperLib.GroupAlgGeom.PolyHom.prodMk`, `PaperLib.GroupAlgGeom.PolyHom.prodEquiv`, `PaperLib.GroupAlgGeom.graphSystem`, `PaperLib.GroupAlgGeom.graphPolyEquiv`, `PaperLib.GroupAlgGeom.graphCoordGEquiv`
- `PaperLib.GroupAlgGeom.isAlgebraicSet_empty_freeGroup_id`, `PaperLib.GroupAlgGeom.not_isAlgebraicSet_empty_trivial_coeff`, `PaperLib.GroupAlgGeom.shearPolyEquiv`, `PaperLib.GroupAlgGeom.shearPolyEquiv_ne_refl`

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Baumslag, Myasnikov & Remeslennikov 1999](https://doi.org/10.1006/jabr.1999.7881), *Algebraic Geometry over Groups I. Algebraic Sets and Ideal Theory*; [Myasnikov & Remeslennikov 2000](https://doi.org/10.1006/jabr.2000.8414), *Algebraic Geometry over Groups II. Logical Foundations*


### Product and Finite-Index Permanence of Equational Noetherianity

`PaperLib.GroupTheory.FreeGroup.GroupAlgGeom.NoetherianExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/GroupAlgGeom/NoetherianExtension.lean) · 28 public theorems · 8 definitions · 711 lines

This module establishes permanence properties of equationally Noetherian groups (`TauCeti.GroupAlgGeom.IsEquationallyNoetherian`) under direct products, subdirect embeddings, and finite-index group extensions:

1. **Direct and subdirect products**: Evaluation and solution loci `V` over binary direct products `ι₁.prod ι₂ : G →* H₁ × H₂` and indexed direct products `MonoidHom.pi ι : G →* ∀ i, H i` factor coordinatewise (`eval_prod_apply`, `mem_V_prod_iff`, `V_prod`, `eval_pi_apply`, `mem_V_pi_iff`, `V_pi`), yielding radical intersection identities (`Rad_prod_eq_inf`, `Rad_pi_eq_iInf`) and permanence of `IsEquationallyNoetherian` under binary products (`IsEquationallyNoetherian.prod`), finite indexed products (`IsEquationallyNoetherian.pi`), finite subdirect products (`IsEquationallyNoetherian.of_injective_pi`), and arbitrary Cartesian powers with diagonal coefficients (`IsEquationallyNoetherian.pi_const`).
2. **Baumslag–Myasnikov–Roman'kov finite-index ascent**: If a group `H` possesses a subgroup `K ≤ H` of finite index that is equationally Noetherian over itself (`IsEquationallyNoetherian (.id K)`), then `H` is equationally Noetherian over itself (`IsEquationallyNoetherian .of_finiteIndex_id`) and consequently over every coefficient homomorphism `ι : G →* H` (`IsEquationallyNoetherian.of_finiteIndex`, `isEquationallyNoetherian_of_injective_finiteIndex`). Passing to the normal core `M = K.normalCore`, the proof partitions `H^X` into the finitely many coset fibers of `H ⧸ M` and encodes evaluation on each fiber via a Schreier cocycle action `H →* MulAut (GX M (X × (H ⧸ M)))` and its semidirect product (`IsEquationallyNoetherian .of_normal_finiteIndex`).
3. **Virtually abelian, virtually linear, and virtually free groups**: Every group admitting a finite-index commutative subgroup (`isEquationallyNoetherian_of_finiteIndex_comm`), a finite-index subgroup linear over a commutative Noetherian ring (`isEquationallyNoetherian_of_finiteIndex_generalLinearGroup`), or a finite-index subgroup with a free basis (`isEquationallyNoetherian_of_finiteIndex_freeGroupBasis`, `isEquationallyNoetherian_of_finiteIndex_freeGroup`) is equationally Noetherian over arbitrary coefficients; in particular so is every dihedral group `DihedralGroup n` (`isEquationallyNoetherian_dihedralGroup`).
4. **Sharpness and `[Nontrivial]` witnesses**: The infinite dihedral group `DihedralGroup 0` is infinite, nonabelian, and equationally Noetherian over itself, whereas any infinite Cartesian power `κ → DihedralGroup 0` fails to be equationally Noetherian over itself (`not_isEquationallyNoetherian_pi_dihedralGroup_zero`), showing that `[Finite I]` cannot be omitted in `IsEquationallyNoetherian.pi`.

**Main declarations**

- `PaperLib.GroupAlgGeom.eval_prod_apply`, `PaperLib.GroupAlgGeom.mem_V_prod_iff`, `PaperLib.GroupAlgGeom.V_prod`, `PaperLib.GroupAlgGeom.nonempty_V_prod_iff`, `PaperLib.GroupAlgGeom.inf_Rad_le_Rad_prod`, `PaperLib.GroupAlgGeom.Rad_prod_eq_inf`: coordinatewise evaluation, algebraic sets, and radicals over `H₁ × H₂`.
- `PaperLib.GroupAlgGeom.eval_pi_apply`, `PaperLib.GroupAlgGeom.mem_V_pi_iff`, `PaperLib.GroupAlgGeom.V_pi`, `PaperLib.GroupAlgGeom.nonempty_V_pi_iff`, `PaperLib.GroupAlgGeom.iInf_Rad_le_Rad_pi`, `PaperLib.GroupAlgGeom.Rad_pi_eq_iInf`: coordinatewise evaluation, algebraic sets, and radicals over `∀ i, H i`.
- `PaperLib.GroupAlgGeom.IsEquationallyNoetherian.prod`, `PaperLib.GroupAlgGeom.IsEquationallyNoetherian.of_injective_prod`, `PaperLib.GroupAlgGeom.IsEquationallyNoetherian.pi`, `PaperLib.GroupAlgGeom.IsEquationallyNoetherian.of_injective_pi`, `PaperLib.GroupAlgGeom.IsEquationallyNoetherian.pi_const`, `PaperLib.GroupAlgGeom.IsEquationallyNoetherian.of_injective_pi_const`: product, subdirect-product, and diagonal Cartesian-power permanence of equational Noetherianity.
- `PaperLib.GroupAlgGeom.IsEquationallyNoetherian.of_normal_finiteIndex`, `PaperLib.GroupAlgGeom.IsEquationallyNoetherian.of_finiteIndex_id`, `PaperLib.GroupAlgGeom.IsEquationallyNoetherian.of_finiteIndex`, `PaperLib.GroupAlgGeom.isEquationallyNoetherian_of_injective_finiteIndex`: the Baumslag–Myasnikov–Roman'kov finite-index ascent theorem.
- `PaperLib.GroupAlgGeom.isEquationallyNoetherian_of_finiteIndex_comm`, `PaperLib.GroupAlgGeom.isEquationallyNoetherian_of_finiteIndex_generalLinearGroup`, `PaperLib.GroupAlgGeom.isEquationallyNoetherian_of_finiteIndex_freeGroupBasis`, `PaperLib.GroupAlgGeom.isEquationallyNoetherian_of_finiteIndex_freeGroup`, `PaperLib.GroupAlgGeom.isEquationallyNoetherian_dihedralGroup`: equational Noetherianity of virtually abelian, virtually linear, virtually free, and dihedral groups.
- `PaperLib.GroupAlgGeom.not_isEquationallyNoetherian_pi_dihedralGroup_zero`: infinite-product non-Noetherianity counterexample over `DihedralGroup 0`.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Baumslag, Myasnikov & Roman'kov 1997](https://doi.org/10.1006/jabr.1997.7025), *Two Theorems about Equationally Noetherian Groups*; [Baumslag, Myasnikov & Remeslennikov 1999](https://doi.org/10.1006/jabr.1999.7881), *Algebraic Geometry over Groups I. Algebraic Sets and Ideal Theory*


### Cartesian-Power Separation and Logical Quasivarieties over Groups

`PaperLib.GroupTheory.FreeGroup.GroupAlgGeom.Quasivariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/GroupAlgGeom/Quasivariety.lean) · 56 public theorems · 11 definitions · 791 lines

This module connects coefficient-preserving separation `TauCeti.GroupAlgGeom.IsSeparatedBy` in algebraic geometry over a group `G` to subdirect embeddings into Cartesian powers, product permanence of separation contrasted with the product obstruction to discrimination over `G`-domains, Myasnikov–Remeslennikov's infinitary (`qω`) quasi-identity characterization via positive diagrams, and the finitary quasi-identity characterization over equationally Noetherian groups.

**Main declarations**

- `PaperLib.GroupAlgGeom.GHom.pi`, `PaperLib.GroupAlgGeom.GHom.proj`, `PaperLib.GroupAlgGeom.GHom.piEquiv`: indexed product, coordinate projections, and the universal equivalence `(∀ i, GHom ιH (κ i)) ≃ GHom ιH (MonoidHom.pi κ)` for `G`-homomorphisms.
- `PaperLib.GroupAlgGeom.GHom.prod`, `PaperLib.GroupAlgGeom.GHom.fst`, `PaperLib.GroupAlgGeom.GHom.snd`, `PaperLib.GroupAlgGeom.GHom.prodEquiv`: binary product, coordinate projections, and the universal equivalence `(GHom ιH κ₁ × GHom ιH κ₂) ≃ GHom ιH (κ₁.prod κ₂)`.
- `PaperLib.GroupAlgGeom.evalPiGHom`, `PaperLib.GroupAlgGeom.ker_evalPiGHom`, `PaperLib.GroupAlgGeom.injective_evalPiGHom_iff`: the canonical diagonal evaluation `G`-homomorphism `K → H^{Hom_G(ιK, ιH)}`, its kernel formula, and its unconditional injectivity characterization of `IsSeparatedBy ιK ιH`.
- `PaperLib.GroupAlgGeom.isSeparatedBy_iff_exists_injective_pi`, `PaperLib.GroupAlgGeom.isSeparatedBy_iff_exists_injective_pi'`: Cartesian-power embedding characterizations of separation across arbitrary and shared universes.
- `PaperLib.GroupAlgGeom.IsSeparatedBy.self`, `PaperLib.GroupAlgGeom.IsSeparatedBy.pi`, `PaperLib.GroupAlgGeom.IsSeparatedBy.of_injective_pi`: reflexivity and product/subdirect-product permanence of separation.
- `PaperLib.GroupAlgGeom.not_isGDomain_pi`, `PaperLib.GroupAlgGeom.not_isDiscriminatedBy_prod_of_isGDomain`, `PaperLib.GroupAlgGeom.not_isDiscriminatedBy_pi_of_isGDomain`: nontrivial binary and indexed products fail to be `G`-domains and are never discriminated by a `G`-domain.
- `PaperLib.GroupAlgGeom.HoldsQuasiIdentity`, `PaperLib.GroupAlgGeom.holdsQuasiIdentity_iff_mem_Rad`, `PaperLib.GroupAlgGeom.IsSeparatedBy.rad_le`, `PaperLib.GroupAlgGeom.IsSeparatedBy.holdsQuasiIdentity`: satisfaction of universal Horn `G`-quasi-identities and transfer along separation.
- `PaperLib.GroupAlgGeom.diagramSystem`, `PaperLib.GroupAlgGeom.diagramHomEquiv`, `PaperLib.GroupAlgGeom.eval_diagramHomEquiv`: the positive diagram system `D(K, ιK) = ker(eval ιK id) ⊆ G[K]` and the canonical equivalence `GHom ιK ιH ≃ V ιH (diagramSystem ιK)`.
- `PaperLib.GroupAlgGeom.isSeparatedBy_iff_forall_Rad_le`, `PaperLib.GroupAlgGeom.isSeparatedBy_iff_forall_holdsQuasiIdentity`, `PaperLib.GroupAlgGeom.isSeparatedBy_iff_Rad_diagramSystem_le`, `PaperLib.GroupAlgGeom.isSeparatedBy_tfae`: Myasnikov–Remeslennikov `qω`-quasivariety theorem.
- `PaperLib.GroupAlgGeom.isSeparatedBy_iff_forall_finset_Rad_le`, `PaperLib.GroupAlgGeom.isSeparatedBy_iff_forall_finset_holdsQuasiIdentity`, `PaperLib.GroupAlgGeom.isSeparatedBy_iff_forall_nat_finset_Rad_le`: finitary `G`-quasivariety characterization of separation for finitely `G`-generated groups over equationally Noetherian targets.
- `PaperLib.GroupAlgGeom.freeGroup_fin_two_prod_separated_not_discriminated_one`, `PaperLib.GroupAlgGeom.freeGroup_fin_two_prod_separated_not_discriminated_id`, `PaperLib.GroupAlgGeom.zmod_two_not_isSeparatedBy_freeGroup_fin_two`: concrete witnesses over `FreeGroup (Fin 2)` separating `IsSeparatedBy` from `IsDiscriminatedBy` and witnessing failure of separation via the finitary quasi-identity `x ^ 2 = 1 → x = 1`.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*; [Baumslag, Myasnikov & Remeslennikov 1999](https://doi.org/10.1006/jabr.1999.7881), *Algebraic Geometry over Groups I. Algebraic Sets and Ideal Theory*; [Myasnikov & Remeslennikov 2000](https://doi.org/10.1006/jabr.2000.8414), *Algebraic Geometry over Groups II. Logical Foundations*


### Radical Ideals, Prime Ideals, and Radical Decomposition over Groups

`PaperLib.GroupTheory.FreeGroup.GroupAlgGeom.RadicalIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/GroupAlgGeom/RadicalIdeal.lean) · 72 public theorems · 6 definitions · 936 lines

Given a coefficient group homomorphism $\iota : G \to H$ and a variable type $X$, the $H$-radical $S \mapsto \mathrm{Rad}_H(S) = I_H(V_H(S))$ on subsets of $G[X] = G * F(X)$ restricts to a closure operator on `Subgroup (GX G X)`. Its closed elements are the *$H$-radical ideals* of $G[X]$: subgroups $N \le G[X]$ satisfying $\mathrm{Rad}_H(N) = N$ (automatically normal in $G[X]$, and characterized among normal subgroups by separation of $(G[X]/N, \kappa_N)$ by $(H, \iota)$).

**Main declarations**

- `PaperLib.GroupAlgGeom.IsRadicalIdeal`: predicate $\mathrm{Rad}_\iota(N) = N$ on subgroups of `GX G X`.
- `PaperLib.GroupAlgGeom.radClosureOperator`: bundled `ClosureOperator (Subgroup (GX G X))` sending $N$ to $\mathrm{Rad}_\iota(N)$.
- `PaperLib.GroupAlgGeom.RadicalIdeal`: closed elements `(radClosureOperator ι X).Closeds`, forming a `CompleteLattice`.
- `PaperLib.GroupAlgGeom.locusOrderIsoRadicalIdealDual`: order isomorphism `{A : Set (X → H) // V ι (I ι A) = A} ≃o (RadicalIdeal ι X)ᵒᵈ`.
- `PaperLib.GroupAlgGeom.V_inf_eq_union_of_normal`, `PaperLib.GroupAlgGeom.Rad_unionEquations`: normal-intersection union locus and commutator radical laws over a `G`-domain.
- `PaperLib.GroupAlgGeom.IsPrimeIdeal`, `PaperLib.GroupAlgGeom.isPrimeIdeal_tfae`: $H$-prime radical ideals and their four-way equivalence over $G$-domains with nontrivial coefficient image.
- `PaperLib.GroupAlgGeom.isEquationallyNoetherian_iff_wellFoundedGT_radicalIdeal`, `PaperLib.GroupAlgGeom.isEquationallyNoetherian_iff_forall_finite_wellFoundedGT`: ascending chain condition characterizations of equational Noetherianity.
- `PaperLib.GroupAlgGeom.IsEquationallyNoetherian.exists_discriminated_iInf_eq_Rad`, `PaperLib.GroupAlgGeom.IsEquationallyNoetherian.exists_primeIdeal_iInf_eq_Rad`: irredundant finite discriminated and prime radical decompositions.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Baumslag, Myasnikov & Remeslennikov 1999](https://doi.org/10.1006/jabr.1999.7881), *Algebraic Geometry over Groups I. Algebraic Sets and Ideal Theory*


### Marshall Hall's Subgroup Separability Theorem for Free Groups

`PaperLib.GroupTheory.FreeGroup.HallSeparability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/HallSeparability.lean) · 34 public theorems · 1 definitions · 512 lines

Building on the general theory of separable subgroups (`Subgroup.IsSeparable`), profinite group topology (`Group.profiniteTopology`), and subgroup-separable groups (`Group.IsLERF`) in `PaperLib.GroupTheory.Geometric.SubgroupSeparability`, this module proves **Marshall Hall's Subgroup Separability Theorem (1949)**: every finitely generated subgroup of a free group on an arbitrary generator alphabet is separable in finite quotients (equivalently, closed in the profinite topology).

**Main declarations**

- `Subgroup.IsSeparable.exists_perm_fin_hom_notMem_map`, `Subgroup.isSeparable_iff_exists_perm_fin_hom`, `Subgroup.isSeparable_iff_exists_finite_group_hom`: finite symmetric-group and small finite-group separation characterizations of `Subgroup.IsSeparable`.
- `Group.IsLERF.of_injective`: pullback of `Group.IsLERF` along injective group homomorphisms.
- `Equiv.Perm.exists_perm_subtype_extending`, `Equiv.Perm.inv_apply_eq_of_apply_eq`, `MulAction.exists_perm_subtype_smul_eq`, `MulAction.inv_perm_subtype_apply_eq_of_smul_eq`: completion of partial action bijections on finite subsets to full permutations.
- `FreeGroup.wordSuffixes`, `FreeGroup.coe_lift_mk_apply_eq_mk_coset`, `FreeGroup.lift_mk_apply_eq_of_mem`, `FreeGroup.lift_mk_apply_ne_of_notMem`: suffix lists of signed words in `FreeGroup α` and exact coset tracking under lifted permutations.
- `FreeGroup.isSeparable_of_fg`, `FreeGroup.instIsLERF`, `IsFreeGroup.instIsLERF`, `IsFreeGroup.isSeparable_of_fg`, `IsFreeGroup.isClosed_profiniteTopology_of_fg`, `IsFreeGroup.isLERF_of_injective`: Marshall Hall's theorem (1949) and subgroup separability of groups embedding into free groups.
- `FreeGroup.isSeparable_zpowers_of_zero`, `FreeGroup.isClosed_profiniteTopology_zpowers_of_zero`, `Subgroup.not_isSeparable_zpowers_multiplicative_rat_one`: concrete `[Nontrivial]` positive and negative witnesses comparing cyclic subgroups of `FreeGroup (Fin 2)` and `Multiplicative ℚ`.

**Literature-linked results**

- *theorem, exact match* — Marshall Hall's subgroup separability theorem (1949): every finitely generated subgroup of a free group is separable in finite quotients (closed in the profinite topology). (5 declarations; Hall 1949)
- *theorem, close match* — Hereditary pullback of subgroup separability (LERF) along injective homomorphisms into free groups. (3 declarations; Scott 1978)

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Hall 1949](https://doi.org/10.1090/s0002-9947-1949-0032642-4), *Coset Representations in Free Groups*; [Scott 1978](https://doi.org/10.1112/jlms/s2-17.3.555), *Subgroups of Surface Groups are Almost Geometric*


### Kurosh Free-Factor Intersection in Free Groups

`PaperLib.GroupTheory.FreeGroup.KuroshFreeFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/KuroshFreeFactor.lean) · 11 public theorems · 14 definitions · 932 lines

This module proves the Kurosh free-factor intersection property for free groups via a two-stage spanning arborescence in the action groupoid of cosets of a subgroup: if `A` is a free factor of a free group `G` and `B ≤ G` is any subgroup, then `(A ⊓ B).subgroupOf B` is a free factor of `B`.

**Main results**

- `IsFreeGroup.spanningTreeEndBasis`: explicit `FreeGroupBasis` of the vertex group at the root of a spanning arborescence in a free groupoid.
- `IsFreeGroup.isFreeFactor_inf_subgroupOf`: if `A` is a free factor of a free group `G` and `B ≤ G`, then `(A ⊓ B).subgroupOf B` is a free factor of `B`.
- `IsFreeGroup.isFreeFactor_of_le_isFreeFactor`: if `A` is a free factor of `G` and `A ≤ P`, then `A.subgroupOf P` is a free factor of `P`.
- `IsFreeGroup.isFreeFactor_inf`: the intersection of two free factors of a free group is a free factor.

**Literature-linked results**

- *theorem, close match* — Kurosh free-factor intersection theorem: if A is a free factor of a free group G and B &lt;= G, then A cap B is a free factor of B, and the intersection of two free factors is a free factor. (3 declarations; Howson 1954)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Higgins 1964](https://doi.org/10.1017/s0305004100037397), *Presentations of groupoids, with applications to groups*; [Howson 1954](https://doi.org/10.1112/jlms/s1-29.4.428), *On the Intersection of Finitely Generated Free Groups*


### Lyndon's Equation Theorem in Free Groups

`PaperLib.GroupTheory.FreeGroup.LyndonEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/LyndonEquation.lean) · 6 public theorems · 1 definitions · 992 lines

This module proves Lyndon's 1959 theorem for the equation $a^2 b^2 = c^2$ (equivalently $x^2 y^2 z^2 = 1$) in a free group `FreeGroup α`, together with uniqueness of square roots $g^2 = h^2 \iff g = h$ and corollaries for distinct free generators, via elementary combinatorics on reduced words.

**Main results**

- `PaperLib.FreeGroup.sq_eq_sq_iff`: in any free group, $g^2 = h^2 \iff g = h$.
- `PaperLib.FreeGroup.commute_of_sq_mul_sq_mul_sq_eq_one`: if $x^2 y^2 z^2 = 1$ in a free group, then $x$ and $y$ commute.
- `PaperLib.FreeGroup.commute_of_sq_mul_sq_eq_sq`: if $a^2 b^2 = c^2$ in a free group, then $a$ and $b$ commute (Lyndon's equation theorem).
- `PaperLib.FreeGroup.not_exists_sq_mul_sq_eq_sq_of_ne`: for distinct free generators $a \ne b$, `of a ^ 2 * of b ^ 2` is not a square in `FreeGroup α`.

**Literature-linked results**

- *theorem, exact match* — Lyndon's 1959 equation theorem: any solution to a^2 b^2 = c^2 (or x^2 y^2 z^2 = 1) in a free group lies in a cyclic subgroup, so a and b commute. (4 declarations; Lyndon 1959)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Lyndon 1959](https://doi.org/10.1307/mmj/1028998143), *The equation a^2 b^2 = c^2 in free groups*


### Magnus–Witt Theorem for Free Groups and Lazard's Quotient Ideals

`PaperLib.GroupTheory.FreeGroup.MagnusWitt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/MagnusWitt.lean) · 83 public theorems · 21 definitions · 1,480 lines

This module establishes the Magnus–Witt isomorphism identifying the lower central Lie ring of a free group with the integral free Lie algebra, and Lazard's normal ideal characterization of lower central graded pieces and Lie rings of group quotients under standard Lean axioms:

1. **Magma trees and canonical Lie homomorphism**: evaluates `FreeMagma X` via iterated commutators (`FreeMagma.evalFreeGroup`), lifts degree-`0` symbols to `FreeGroup.freeLieToLowerCentralLieRing`, and proves degree-wise and global surjectivity.
2. **Magnus leading polynomial and Magnus–Witt theorem**: proves `FreeGroup.VanishesBelow` for `magnusSeries ℤ g - 1`, constructs `FreeGroup.magnusHomogeneousCoeff`, proves bracket compatibility with `MonoidAlgebra`, deduces `FreeGroup.lowerCentralGradedPieceEquiv` and `FreeGroup.lowerCentralLieRingEquiv`, builds Lyndon–Shirshov bases, and derives `Module.Free ℤ` and `Module.Finite ℤ` instances.
3. **Lazard's normal ideal and quotient factors**: defines `Group.lowerCentralNormalIdealPiece` and `Group.lowerCentralNormalIdeal` for `N ⊴ G`, proving `Group.lowerCentralGradedPieceQuotientEquiv`, `Group.lowerCentralLieRingQuotientEquiv`, and `FreeGroup.lowerCentralLieRingQuotientEquiv`.
4. **Concrete witnesses**: verifies nontriviality and exact ranks `2`, `1` on `FreeGroup (Fin 2)`.

**Main declarations**

- `FreeMagma.evalFreeGroup`, `FreeMagma.ofLeftIterated`, `FreeGroup.freeLieToLowerCentralLieRing`, `FreeGroup.freeLiePieceToLowerCentralPiece`, `FreeGroup.freeLiePieceToLowerCentralPiece_surjective`, `FreeGroup.freeLieToLowerCentralLieRing_surjective`.
- `FreeGroup.magnusSeries`, `FreeGroup.VanishesBelow`, `FreeGroup.vanishesBelow_magnusSeries_sub_one_of_mem_lowerCentralSeries`, `FreeGroup.magnusHomogeneousCoeff`, `FreeGroup.magnusHomogeneousCoeff_gradedBracketBilin`, `FreeGroup.magnusHomogeneousCoeff_freeLiePieceToLowerCentralPiece`, `FreeGroup.lowerCentralGradedPieceEquiv`, `FreeGroup.lowerCentralLieRingEquiv`, `FreeLieAlgebra.homogeneousNLSWBasis`, `FreeGroup.lowerCentralGradedPieceBasis`, `FreeGroup.instModuleFreeLowerCentralGradedPiece`, `FreeGroup.instModuleFreeLowerCentralLieRing`, `FreeGroup.instModuleFiniteLowerCentralGradedPiece`.
- `Group.lowerCentralNormalIdealPiece`, `Group.lowerCentralNormalIdeal`, `Group.lowerCentralGradedPieceQuotientEquiv`, `Group.lowerCentralLieRingQuotientEquiv`, `FreeGroup.lowerCentralLieRingQuotientEquiv`, `FreeGroup.lowerCentralLieRing_fin_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Magnus-Witt theorem proving that the associated graded lower central Lie ring of FreeGroup X is freely generated as a Z-Lie ring by X, with free Z-module graded pieces. (5 declarations; Witt 1937)

**Sources**: Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Magnus 1937](https://doi.org/10.1515/crll.1937.177.105), *Über Beziehungen zwischen höheren Kommutatoren*; [Witt 1937](https://doi.org/10.1515/crll.1937.177.152), *Treue Darstellung Liescher Ringe*; [Lazard 1954](https://doi.org/10.24033/asens.1021), *Sur les groupes nilpotents et les anneaux de Lie*


### Rational Homology Euler Characteristic of Finite Graphs of Groups and One-Relator Betti Bounds

`PaperLib.GroupTheory.FreeGroup.OneRelator.RationalHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/OneRelator/RationalHomology.lean) · 14 public theorems · 8 definitions · 1,494 lines

This module proves, solely under standard Lean axioms, low-degree rational group homology dimension bounds for virtually cyclic groups, finite graphs of groups with vertex groups of rational homological dimension at most `1`, generalized Baumslag–Solitar groups, ascending HNN extensions of finitely generated free groups, and finitely generated one-relator groups, and derives homological obstructions showing that no one-relator group on `n ≥ 3` generators is virtually cyclic, generalized Baumslag–Solitar, or an ascending HNN extension of a finitely generated free group.

**Main results**

- `PaperLib.Module.finrank_alternating_exact_seven`: alternating dimension identity for a seven-term exact sequence of finite-dimensional vector spaces over a field.
- `PaperLib.Group.moduleFinite_ratHomology_one_of_isCyclic`, `PaperLib.Group.finrank_ratHomology_one_le_one_of_isCyclic`: for any cyclic group `C`, `H₁(C, ℚ)` is finite-dimensional of dimension at most `1`.
- `PaperLib.Group.moduleFinite_ratHomology_one_of_isVirtuallyCyclic`, `PaperLib.Group.finrank_ratHomology_one_le_one_of_isVirtuallyCyclic`: for any virtually cyclic group `G`, `H₁(G, ℚ)` is finite-dimensional of dimension at most `1`.
- `PaperLib.Group.finrank_ratHomology_one_of_isFreeGroup`, `PaperLib.Group.isZero_ratHomology_two_of_isFreeGroup`: for any finitely generated free group `F`, `H₁(F, ℚ)` has dimension `Nat.card (IsFreeGroup.Generators F)` and `H₂(F, ℚ) = 0`.
- `PaperLib.Group.finrank_ratHomology_presentedGroup_singleton`: for every `n : ℕ` and `r : FreeGroup (Fin n)`, `H₁(⟨Fin n | r⟩, ℚ)` and `H₂(⟨Fin n | r⟩, ℚ)` are finite-dimensional with `b₂ + n ≤ b₁ + 1`.
- `PaperLib.GraphOfGroups.finrank_ratHomology_euler_piOne`: rational homology Euler characteristic identity for a finite connected graph of groups whose vertex groups satisfy `H₂(A_v, ℚ) = 0` and whose vertex and edge groups have finite-dimensional `H₁(-, ℚ)`, proved via the cellular short exact sequence of the Bass–Serre tree and Shapiro's lemma.
- `PaperLib.Group.finrank_ratHomology_one_eq_two_add_one_of_isGeneralizedBaumslagSolitar`, `PaperLib.Group.finrank_ratHomology_one_eq_two_add_one_of_ascendingHNN_freeGroup`: every generalized Baumslag–Solitar group and every ascending HNN extension of a finitely generated free group satisfies `b₁(G) = b₂(G) + 1`.
- `PaperLib.Group.not_isVirtuallyCyclic_presentedGroup_fin_singleton`, `PaperLib.Group.not_isGeneralizedBaumslagSolitar_presentedGroup_fin_singleton`, `PaperLib.Group.not_ascendingHNN_freeGroup_presentedGroup_fin_singleton`: no one-relator group on `n ≥ 3` generators is virtually cyclic, generalized Baumslag–Solitar, or an ascending HNN extension of a finitely generated free group.

**Literature-linked results**

- *theorem, exact match* — Low-degree rational group homology finiteness and dimension bounds for cyclic, virtually cyclic, finitely generated free, and one-relator groups via the Lyndon-Hochschild-Serre five-term exact sequence and transfer/coinvariants. (8 declarations; Brown 1982)
- *theorem, exact match* — Cellular Bass-Serre tree rational homology Euler characteristic for finite graphs of groups, Betti identity b_1 = b_2 + 1 for generalized Baumslag-Solitar groups and ascending HNN extensions of finitely generated free groups, and homological obstructions for n >= 3 one-relator groups. (6 declarations; Brown 1982; Serre 1980; Bass 1993)

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bass 1993](https://doi.org/10.1016/0022-4049(93)90085-8), *Covering theory for graphs of groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Start-End Reduced Word Counting, Prefix Completions, and Cyclic Rotations

`PaperLib.GroupTheory.FreeGroup.PrefixCompletionCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/PrefixCompletionCount.lean) · 51 public theorems · 4 definitions · 999 lines

This module develops exact counting formulas and uniform asymptotic error bounds for reduced words in finitely generated free groups `FreeGroup α` with prescribed first and last letters, translates prefix completion counts inside `FreeGroup.cycWordSphereFinset` into start-end counts, and packages cyclic word rotation as an explicit equivalence on `FreeGroup.cycWordSphereFinset`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.FreeGroup.wordSpherePrefixFirstFinset`: finite set of reduced words of length `k` starting with a fixed signed letter `s : α × Bool`.
- `PaperLib.FreeGroup.wordSphereStartEndFinset`: finite set of reduced words of length `m` starting with `t` and ending with `s`.
- `PaperLib.FreeGroup.cycWordSpherePrefixFinset`: finite set of cyclically reduced words of length `l` extending a reduced prefix `w₀`.
- `PaperLib.FreeGroup.cyclicRotateEquiv`: equivalence on `FreeGroup.cycWordSphereFinset α l` induced by `FreeGroup.cyclicRotate`.

**Main results**

- `PaperLib.FreeGroup.card_wordSpherePrefixFirstFinset`, `PaperLib.FreeGroup.card_wordSpherePrefixFirstFinset_eq_ite`: exact cardinality `(2 * |α| - 1) ^ (k - 1)` for `1 ≤ k`.
- `PaperLib.FreeGroup.card_wordSphereStartEndFinset_one`, `PaperLib.FreeGroup.card_wordSphereStartEndFinset_two`, `PaperLib.FreeGroup.card_wordSphereStartEndFinset_succ_add`, `PaperLib.FreeGroup.card_wordSphereStartEndFinset_succ`: base cases and exact recurrence for start-end reduced word counts.
- `PaperLib.FreeGroup.card_wordSphereStartEndFinset_sub_eq`, `PaperLib.FreeGroup.card_wordSphereStartEndFinset_sub_bound`, `PaperLib.FreeGroup.abs_card_wordSphereStartEndFinset_sub_lt_one`: exact alternating remainder formula and uniform `< 1` bound around `(2 * |α| - 1) ^ (m - 1) / (2 * |α|)`.
- `PaperLib.FreeGroup.card_cycWordSpherePrefixFinset_eq_startEnd`, `PaperLib.FreeGroup.card_cycWordSpherePrefixFinset_sub_bound`, `PaperLib.FreeGroup.abs_card_cycWordSpherePrefixFinset_sub_lt_one`: bijection between cyclically reduced prefix completions and start-end words, plus the uniform `< 1` bound.
- `PaperLib.FreeGroup.cyclicRotateEquiv_apply`, `PaperLib.FreeGroup.cyclicRotateEquiv_symm_apply`, `PaperLib.FreeGroup.cyclicRotateEquiv_trans`, `PaperLib.FreeGroup.cyclicRotateEquiv_mod`: algebraic laws for the cyclic-rotation equivalence on `FreeGroup.cycWordSphereFinset α l`, together with concrete counting and sharpness examples on `FreeGroup (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Exact alternating remainder formula and uniform &lt; 1 error bound around (2r - 1)^(m - 1) / (2r) for start-end reduced words and cyclically reduced prefix completions. (6 declarations; Rivin 2010)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Rivin 2010](https://doi.org/10.1215/ijm/1299679752), *Growth in free groups (and other stories)—twelve years later*


### Signed Letter Inversion, Reduced Rays, and the Double Boundary of a Free Group

`PaperLib.GroupTheory.FreeGroup.ReducedRay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/ReducedRay.lean) · 59 public theorems · 11 definitions · 762 lines

Foundational boundary symbolic-dynamics infrastructure for free groups:

1. **Signed letter inversion and reduced rays**: `FreeGroup.invLetter`, `FreeGroup.ReducedRay` with its compact Hausdorff product topology, longest common prefix `FreeGroup.lcpRay`, and the continuous left action `MulAction (FreeGroup A) (FreeGroup.ReducedRay A)` via `Quot.lift`.
2. **Double boundary and bi-infinite reduced words**: `FreeGroup.DoubleBoundary A`, `FreeGroup.DoubleBoundary.flip`, continuous coding `FreeGroup.biWord`, and ray-pair extraction `FreeGroup.rayPairOfBiWord`.

**Main declarations**

- `FreeGroup.invLetter`, `FreeGroup.invRev_eq_reverse_map_invLetter`: signed letter inversion on `A × Bool`.
- `FreeGroup.ReducedRay`, `FreeGroup.ReducedRay.prefixWord`, `FreeGroup.ReducedRay.drop`, `FreeGroup.lcpRay`: infinite reduced rays, finite prefix words, suffix drops, and longest common prefix lengths.
- `FreeGroup.instTopologicalSpaceReducedRay`, `FreeGroup.instT2SpaceReducedRay`, `FreeGroup.instCompactSpaceReducedRay`, `FreeGroup.instMulActionFreeGroupReducedRay`, `FreeGroup.prefixWord_smul_prefix_toWord_mul`: compact Hausdorff topology and continuous left action of `FreeGroup A` on `ReducedRay A`.
- `FreeGroup.DoubleBoundary`, `FreeGroup.DoubleBoundary.flip`, `FreeGroup.biWord`, `FreeGroup.rayPairOfBiWord`, `FreeGroup.DoubleBoundary.exists_shift_biWord_eq_biWord_smul`: pairs of distinct reduced rays and their centered bi-infinite reduced word coding.

**Literature-linked results**

- *theorem, close match* — Closed-subshift compactness of ReducedRay, continuity of left translation and bi-infinite coding, and shift-orbit correspondence under the FreeGroup action on the double boundary. (5 declarations; Bridson & Haefliger 1999)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Coulbois, Hilion & Lustig 2008](https://doi.org/10.1112/jlms/jdn052), *R-trees and laminations for free groups I: algebraic laminations*


### Schottky Ping-Pong Families, Free Semigroups, and Exponential Orbital Growth

`PaperLib.GroupTheory.FreeGroup.SchottkyGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/SchottkyGrowth.lean) · 37 public theorems · 2 definitions · 441 lines

This module develops Schottky ping-pong families and exponential metric growth bounds on top of `Dynamics.IsPingPongFamily`:

1. `Dynamics.IsSchottkyFamily` with ambient source domain $V \subseteq X$ and its reduction `Dynamics.IsSchottkyFamily.isPingPongFamily` to `Dynamics.IsPingPongFamily`;
2. group-action Schottky generator families `MulAction.IsSchottkyGeneratorFamily`, automatic injectivity constructors (`MulAction.IsSchottkyGeneratorFamily.of_mapsTo`), and injectivity of free-monoid homomorphisms `FreeMonoid.lift g`, list word products, and fixed-length tuple products;
3. metric word-ball displacement bounds under `[IsIsometricSMul G G]` and exponential / logarithmic growth bounds for finite subsets containing $n$-letter Schottky products;
4. positive-prefix Schottky generator witnesses on `FreeGroup I` and `FreeGroup (Fin 2)` via `FreeGroup.startsWith`, paired with non-tautology witnesses.

**Main declarations**

- `Dynamics.IsSchottkyFamily`, `Dynamics.IsSchottkyFamily.isPingPongFamily`: Schottky families of self-maps with source neighborhood $V$ and reduction to `Dynamics.IsPingPongFamily`.
- `MulAction.IsSchottkyGeneratorFamily`, `MulAction.IsSchottkyGeneratorFamily.of_mapsTo`, `MulAction.IsSchottkyGeneratorFamily.lift_injective`, `MulAction.IsSchottkyGeneratorFamily.prod_map_injective`, `MulAction.IsSchottkyGeneratorFamily.prod_ofFn_injective`: group-action Schottky generator families and free-monoid / word / tuple product injectivity.
- `FreeMonoid.dist_one_lift_le`, `FreeMonoid.lift_mem_closedBall`, `MulAction.IsSchottkyGeneratorFamily.card_pow_le_card_of_mapsTo`, `MulAction.IsSchottkyGeneratorFamily.mul_log_card_le_log_card`, `MulAction.IsSchottkyGeneratorFamily.div_log_card_le_div_log_card`, `MulAction.IsSchottkyGeneratorFamily.div_log_card_pos_of_two_le`: metric word-ball displacement and exponential orbital growth rate lower bounds.
- `FreeGroup.isSchottkyGeneratorFamily_of`, `FreeGroup.isSchottkyGeneratorFamily_fin_two`, `MulAction.exists_isSchottkyGeneratorFamily`, `MulAction.not_isSchottkyGeneratorFamily_univ`: positive-prefix `FreeGroup.startsWith` Schottky witnesses and non-tautology witnesses.

**Literature-linked results**

- *theorem, close match* — Ping-pong injectivity of free-monoid evaluations and positive logarithmic orbital growth rate on word-metric balls. (6 declarations; Tits 1972)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Tits 1972](https://doi.org/10.1016/0021-8693(72)90058-0), *Free subgroups in linear groups*


### Free Group Rank, Free Groupoid Spanning Trees, and Schreier's Rank Formula

`PaperLib.GroupTheory.FreeGroup.SchreierRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/SchreierRank.lean) · 42 public theorems · 28 definitions · 843 lines

Flags: 1 formalization caveat

Building on `TauCeti`'s `FreeGroupBasis.fg_iff_finite` and `FreeGroupBasis.rank_eq_nat_card`, this module identifies `Group.rank G` with `Nat.card (IsFreeGroup.Generators G)` for any finitely generated free group $G$, defines the natural-number and integer reduced ranks `Group.reducedRank` and `Group.reducedRankInt`, develops spanning-arborescence edge bijections and explicit non-tree loop `FreeGroupBasis` constructions for connected free groupoids (`IsFreeGroupoid.SpanningTree.endBasis`, `IsFreeGroupoid.endBasisOfConnected`, and the Euler characteristic identity `IsFreeGroupoid.rank_end_add_card_eq`), and proves **Schreier's Exact Rank Formula** for finite-index subgroups $H \le G$ of finitely generated free groups: \[ \mathrm{rank}(H) + [G : H] = [G : H]\,\mathrm{rank}(G) + 1, \qquad \mathrm{reducedRankInt}(H) = [G : H]\,\mathrm{reducedRankInt}(G), \] together with $\mathrm{rank}(H) = [G : H]\,\mathrm{reducedRank}(G) + 1$ when $1 \le \mathrm{rank}(G)$ and a concrete index-$2$, rank-$3$ subgroup witness in `FreeGroup (Fin 2)`.

**Main declarations**

- `FreeGroupBasis.equivGenerators`, `IsFreeGroup.finite_generators`, `IsFreeGroup.rank_eq_card_generators`, `Group.reducedRank`, `Group.reducedRankInt`, `FreeGroup.rank_eq_card`: generator cardinality and reduced rank invariants on `Group.rank`.
- `Quiver.Arborescence.totalEquivNeRoot`, `Quiver.Arborescence.wideSubquiverSymmetrifyTotalEquiv`, `Quiver.Arborescence.wideSubquiverSymmetrifyEquivNeRoot`, `Quiver.Arborescence.card_wideSubquiverSymmetrify_add_one`: bijections between arborescence edges and non-root vertices, and the spanning-arborescence edge count $|E(T)| + 1 = |W|$.
- `IsFreeGroupoid.SpanningTree.endBasis`, `IsFreeGroupoid.endBasisOfConnected`, `IsFreeGroupoid.instFGEndOfConnected`, `IsFreeGroupoid.rank_end_add_card_eq`: explicit `FreeGroupBasis` of vertex automorphism groups from non-tree generating arrows and the free groupoid Euler characteristic formula.
- `ActionCategory.totalGeneratorsEquivProd`, `IsFreeGroup.rank_subgroup_add_index_eq`, `IsFreeGroup.reducedRankInt_subgroup_eq`, `IsFreeGroup.rank_subgroup_eq_of_pos`, `FreeGroup.evenLengthSubgroup`, `FreeGroup.rank_evenLengthSubgroup_finTwo`: Schreier's rank formulas for finite-index subgroups of finitely generated free groups and a concrete index-$2$, rank-$3$ witness on `FreeGroup (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Schreier's exact index-rank formula rank(H) - 1 = [G : H] (rank(G) - 1) for finite-index subgroups of finitely generated free groups. (5 declarations; Schreier 1927)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Higgins 1964](https://doi.org/10.1017/s0305004100037397), *Presentations of groupoids, with applications to groups*; [Schreier 1927](https://doi.org/10.1007/bf02952517), *Die Untergruppen der freien Gruppen*


### Oriented Spherical Cellular Maps, Corner Alternation, and Melon Maps

`PaperLib.GroupTheory.FreeGroup.SphericalMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/SphericalMap.lean) · 72 public theorems · 20 definitions · 983 lines

This module formalizes oriented spherical cellular maps ($2$-sphere maps) satisfying Euler's formula $|V| - |E| + |F| = 2$, the four corner sign types $(++), (--), (+-), (-+)$ around vertices together with stop-corner alternation and the sink/source dichotomy, and $(h + 1)$-sector spherical melon cellular maps.

**Main definitions**

- `PaperLib.GroupTheory.SphericalCellularMap`, `PaperLib.GroupTheory.SphericalCellularMap.IsSphericalMap`: oriented cellular maps and the combinatorial $2$-sphere cellular map axioms.
- `PaperLib.GroupTheory.SphericalCellularMap.interiorFaces`, `PaperLib.GroupTheory.SphericalCellularMap.vertCorners`, `PaperLib.GroupTheory.SphericalCellularMap.faceCorners`, `PaperLib.GroupTheory.SphericalCellularMap.AreAdjacentInteriorFaces`: interior faces, vertex and face corner fibers, and interior face adjacency.
- `PaperLib.GroupTheory.dipoleSphericalMap`, `PaperLib.GroupTheory.switchedDipoleSphericalMap`, `PaperLib.GroupTheory.melonSphericalMap`: dipole digon maps and $(h + 1)$-sector spherical melon cellular maps.
- `PaperLib.GroupTheory.CornerSignType`, `PaperLib.GroupTheory.CornerSignType.IsStopSign`, `PaperLib.GroupTheory.SphericalCellularMap.cornerSignType`, `PaperLib.GroupTheory.SphericalCellularMap.IsStopCorner`, `PaperLib.GroupTheory.SphericalCellularMap.ppCorners`, `PaperLib.GroupTheory.SphericalCellularMap.mmCorners`, `PaperLib.GroupTheory.SphericalCellularMap.IsSinkVertex`, `PaperLib.GroupTheory.SphericalCellularMap.IsSourceVertex`: corner sign types, stop corners, sinks, and sources.

**Main results**

- `PaperLib.GroupTheory.SphericalCellularMap.cornerVert_pow_nextVertCorner`, `PaperLib.GroupTheory.SphericalCellularMap.cornerFace_pow_nextFaceCorner`, `PaperLib.GroupTheory.SphericalCellularMap.card_interiorFaces_add_one`, `PaperLib.GroupTheory.SphericalCellularMap.AreAdjacentInteriorFaces.symm`: orbit invariance, interior face counts, and adjacency symmetry.
- `PaperLib.GroupTheory.SphericalCellularMap` alternation around vertices: `PaperLib.GroupTheory.SphericalCellularMap.cornerSignType_iter_nextVertCorner_eq_mm_of_pp`, `PaperLib.GroupTheory.SphericalCellularMap.cornerSignType_iter_nextVertCorner_eq_pp_of_mm`.
- `PaperLib.GroupTheory.SphericalCellularMap.card_ppCorners_eq_card_mmCorners`, `PaperLib.GroupTheory.SphericalCellularMap.isSinkVertex_or_isSourceVertex_of_no_ppCorners`, `PaperLib.GroupTheory.SphericalCellularMap.exists_next_isStopCorner_of_pp`, `PaperLib.GroupTheory.SphericalCellularMap.exists_next_isStopCorner_of_mm`: equality of $(++)$ and $(--)$ corner counts, sink/source dichotomy, and next stop corners.
- `PaperLib.GroupTheory.areAdjacentInteriorFaces_melonSphericalMap`: adjacency of consecutive interior faces in `PaperLib.GroupTheory.melonSphericalMap`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Hatcher 2002](https://mathlib-bib.local/hatcher02), *Algebraic topology*


### Generator Centralizers, Semidirect Presentations, and Subgroup Dévissage

`PaperLib.GroupTheory.FreeGroup.SubgroupDevissage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/SubgroupDevissage.lean) · 66 public theorems · 13 definitions · 938 lines

This module develops generator centralizer characterizations on free groups, single-generator `Option` Tietze elimination, inner-automorphism semidirect product untwisting, relative semidirect product presentation splittings, and single-step and iterated subgroup dévissage with centralizer reduction along injective homomorphisms out of free groups.

**Main declarations**

- `FreeGroup.mem_zpowers_of_subsingleton`, `FreeGroup.commute_of_iff_mem_zpowers`, `FreeGroup.commute_of_iff_exists_zpow`, `FreeGroup.centralizer_singleton_of_subgroup_devissage`: characterizations of elements commuting with `FreeGroup.of a` and identification of its centralizer with `Subgroup.zpowers (FreeGroup.of a)`.
- `PresentedGroup.elimSubst`, `PresentedGroup.tietzeElimOptionEquiv`, `SemidirectProduct.untwistConjEquiv`: single-generator `Option` Tietze elimination and inner-automorphism semidirect product untwisting.
- `PresentedGroup.semidirectInclusion`, `PresentedGroup.semidirectRetraction`, `PresentedGroup.semidirectKernelSubgroup`, `PresentedGroup.semidirectConjAct`, `PresentedGroup.semidirectPresentationMulEquiv`: relative semidirect product presentation splitting.
- `Subgroup.IsDevissageStep`, `Subgroup.IsDevissageStep.of_ambient`, `Subgroup.IsDevissageStep.existsUnique_factor`, `Subgroup.devissageConjAct`, `Subgroup.IsDevissageStep.semidirectProductMulEquiv`, `Subgroup.IsDevissageChain`, `Subgroup.devissageProd`, `Subgroup.IsDevissageChain.existsUnique_devissageProd`, `Subgroup.IsDevissageChain.existsUnique_devissageProd_of_le`: single-step semidirect splitting and unique ordered factorization along iterated subgroup dévissage chains.
- `MulAut.zpow_apply_of_apply_eq_conj`, `FreeGroup.centralizer_step_eq_one_of_commute_of_disjoint`, `FreeGroup.mem_zpowers_of_conj_mem_range_of_commute`, `FreeGroup.eq_one_of_conj_mem_range_of_commute`, `Subgroup.IsDevissageStep.mem_prev_of_commute_of_conj_mem`: iterated conjugation powers and centralizer dévissage reduction along injective homomorphisms out of free groups.

**Literature-linked results**

- *theorem, close match* — Cyclic centralizer C_F(x_a) = &lt;x_a> of a free generator, semidirect presentation complementation, unique factorization along dévissage chains, and centralizer descent. (6 declarations; Magnus, Karrass & Solitar 1966)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Johnson 1997](https://doi.org/10.1017/cbo9781139168410), *Presentations of Groups*


### Takahasi's Theorem, Imrich–Turner Stable Images, and Turner Groups

`PaperLib.GroupTheory.FreeGroup.TakahasiTurner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/TakahasiTurner.lean) · 26 public theorems · 5 definitions · 1,470 lines

This module proves the free-factor restriction property `Subgroup.IsFreeFactor.of_le` via Stallings graphs, **Takahasi's Theorem (1951)** (`IsFreeGroup.takahasi`, `FreeGroup.takahasi`) on bounded-rank descending chains of subgroups of a free group, the **Imrich–Turner Stable Image Theorem (1989)** (`MonoidHom.stableImage`, `IsFreeGroup.exists_isFreeFactor_stableImage_subgroupOf_range_pow`, `IsFreeGroup.map_stableImage_eq`, `IsFreeGroup.stableImageMulEquiv`, `IsFreeGroup.isRetract_stableImage`, `IsFreeGroup.isFreeFactor_stableImage_of_injective`), **Turner's Retract and Free-Factor Theorem (1996)** (`IsFreeGroup.isTestElement_iff_forall_not_mem_isProperRetract`, `IsFreeGroup.isMonoTestElement_iff_not_isSimpleElement`, `IsFreeGroup.isTurnerGroup`), and **O'Neill's counterexample (2019)** (`BaumslagSolitar.not_isTurnerGroup_one_two`) showing that the Baumslag–Solitar group $\mathrm{BS}(1, 2)$ is not a Turner group.

**Main declarations**

- `Subgroup.IsFreeFactor.of_le`, `IsFreeGroup.takahasi`, `FreeGroup.takahasi`: free-factor restriction and Takahasi's theorem for bounded-rank antitone subgroup chains.
- `MonoidHom.endPow`, `MonoidHom.stableImage`, `IsFreeGroup.exists_isFreeFactor_stableImage_subgroupOf_range_pow`, `IsFreeGroup.map_stableImage_eq`, `IsFreeGroup.stableImageMulEquiv`, `IsFreeGroup.isRetract_stableImage`, `IsFreeGroup.isFreeFactor_stableImage_of_injective`, `IsFreeGroup.isProperFreeFactor_stableImage_of_injective_of_not_bijective`: endomorphism iterates and Imrich–Turner stable image theorems.
- `IsFreeGroup.isTestElement_iff_forall_not_mem_isProperRetract`, `IsFreeGroup.isMonoTestElement_iff_not_isSimpleElement`, `IsFreeGroup.isTurnerGroup`, `BaumslagSolitar.not_isTurnerGroup_one_two`: Turner's retract/free-factor theorems and O'Neill's non-Turner witness on `BaumslagSolitar 1 2`.

**Literature-linked results**

- *theorem, exact match* — Takahasi's theorem (1951): in any descending chain of subgroups of bounded finite rank in a free group, all tail terms are free factors of a fixed term. (3 declarations; Takahasi 1951)
- *theorem, exact match* — Imrich-Turner theorem (1989): for any endomorphism phi of a finitely generated free group, phi restricts to an automorphism of its stable image, which is a retract (and a free factor when phi is injective). (4 declarations; Imrich & Turner 1989)
- *theorem, exact match* — Turner's theorem (1996): an element of a finitely generated free group is a test element iff it lies in no proper retract, and a monomorphism test element iff it lies in no proper free factor. (4 declarations; Turner 1996)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Takahasi 1951](https://doi.org/10.18910/5052), *Note on chain conditions in free groups*; [Imrich & Turner 1989](https://doi.org/10.1017/s0305004100077781), *Endomorphisms of free groups and their fixed points*; [Turner 1996](https://doi.org/10.1112/blms/28.3.255), *Test Words for Automorphisms of Free Groups*


### Rank-One Transvections, Ping-Pong Dynamics, and Word Growth

`PaperLib.GroupTheory.FreeGroup.TransvectionPingPong` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/TransvectionPingPong.lean) · 28 public theorems · 4 definitions · 463 lines

Given a column vector `u : α → R` and a row functional `v : α → R` with vanishing pairing `v ⬝ᵥ u = 0`, the rank-one perturbation `1 - vecMulVec u v` defines a unipotent linear automorphism `PaperLib.Matrix.transvectionByVec u v h : GL α R`. Over an arbitrary ring `R`, its nilpotent rank-one part `vecMulVec u v` squares to zero, so natural and integer powers rescale the rank-one term linearly: `(transvectionByVec u v h ^ m : Matrix α α R) = 1 - m • vecMulVec u v`. Over a commutative ring, `transvectionByVec u v h` has determinant `1`, acts on vectors by subtracting `(v ⬝ᵥ x) • u`, preserves the hyperplane functional `v ⬝ᵥ ·`, and transforms equivariantly under conjugation in `GL α R`.

**Main declarations**

- `PaperLib.Matrix.transvectionByVec`, `PaperLib.Matrix.transvectionByVec_def`, `PaperLib.Matrix.coe_transvectionByVec`, `PaperLib.Matrix.coe_transvectionByVec_inv`: rank-one vector transvection `1 - vecMulVec u v` in `GL α R` for `v ⬝ᵥ u = 0`, together with its matrix and inverse matrix coercions.
- `PaperLib.Matrix.vecMulVec_sq_eq_zero_of_dotProduct_eq_zero`, `PaperLib.Matrix.coe_transvectionByVec_sub_one_sq`, `PaperLib.Matrix.coe_transvectionByVec_pow`, `PaperLib.Matrix.coe_transvectionByVec_zpow`, `PaperLib.Matrix.transvectionByVec_comm`: unipotency, linear power formulas, and commutation under vanishing cross-pairings.
- `PaperLib.Matrix.det_transvectionByVec`, `PaperLib.Matrix.transvectionByVec_smul`, `PaperLib.Matrix.transvectionByVec_zpow_smul`, `PaperLib.Matrix.dotProduct_transvectionByVec_zpow_smul_self`, `PaperLib.Matrix.dotProduct_transpose_inv_mulVec_mulVec`, `PaperLib.Matrix.conj_transvectionByVec`: determinant, vector action, functional invariance, and `GL α R`-conjugation equivariance.
- `PaperLib.Matrix.transvectionByVec_zpow_smul_cone_subset`, `PaperLib.Matrix.injective_freeGroup_lift_transvectionByVec_pair`, `PaperLib.Matrix.injective_freeGroup_lift_conj_transvectionByVec`, `PaperLib.Matrix.injective_freeGroup_lift_transvectionByVec_conj`, `PaperLib.Matrix.injective_freeGroup_lift_conj_transvectionByVec_conj`: higher-dimensional cone ping-pong dynamics and free-subgroup criteria for transvection pairs and conjugates.
- `PaperLib.Subgroup.boolWord`, `PaperLib.Subgroup.injective_boolWord_of_injective_freeGroup_lift`, `PaperLib.Subgroup.boolWordEmbedding`, `PaperLib.Subgroup.natCard_range_boolWord`, `PaperLib.Matrix.injective_freeGroup_lift_transvectionByVec_fin_two_two`, `PaperLib.Matrix.not_injective_freeGroup_lift_orthogonal_transvectionByVec`: positive-word embeddings, `2 ^ L` word growth in subgroups, the Sanov free-subgroup example in `GL (Fin 2) ℤ`, and a commuting counterexample in `GL (Fin 4) ℤ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Tits 1972](https://doi.org/10.1016/0021-8693(72)90058-0), *Free subgroups in linear groups*; [Brav & Thomas 2014](https://doi.org/10.1112/s0010437x13007550), *Thin monodromy in Sp(4)*; [Fuchs, Meiri & Sarnak 2014](https://doi.org/10.4171/jems/471), *Hyperbolic monodromy groups for the hypergeometric equation and Cartan involutions*


### Haar-Generic Free Subgroups of Unitary and Special Unitary Matrix Groups

`PaperLib.GroupTheory.FreeGroup.UnitaryGeneric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/UnitaryGeneric.lean) · 20 public theorems · 14 definitions · 1,451 lines

This module proves that almost all finitely generated subgroups of the unitary group $\mathrm{U}(d)$ and special unitary group $\mathrm{SU}(d)$ ($d \ge 2$) with respect to normalized Haar probability measure are free and projectively free modulo scalar matrices, following D. B. A. Epstein (*J. Algebra* 19 (1971), 261--262) and E. Hewitt and K. A. Ross (*Abstract Harmonic Analysis*), under standard Lean axioms.

**Main declarations**

- `MeasureTheory.volume_eq_zero_of_coordAnalytic_ne_zero`, `MeasureTheory.measure_eq_zero_of_surjective_coordAnalytic`: Lebesgue and right-invariant group nullity for nonzero functions with coordinatewise real-analytic pullbacks.
- `Matrix.SpecialUnitaryGroup.suDiagPhase`, `Matrix.SpecialUnitaryGroup.givensRot`, `Matrix.SpecialUnitaryGroup.exists_surjective_coordAnalytic`: elementary factors and surjective coordinatewise real-analytic parameterizations of $\mathrm{SU}(d)$ for $d \ge 1$.
- `Matrix.UnitaryGroup.circleDiag`, `Matrix.UnitaryGroup.diagPhase`, `Matrix.UnitaryGroup.exists_surjective_coordAnalytic`: phase factors and surjective coordinatewise real-analytic parameterizations of $\mathrm{U}(d)$.
- `Matrix.SpecialUnitaryGroup.ae_forall_lift_ne_smul_one`, `Matrix.SpecialUnitaryGroup.ae_injective_freeGroup_lift`, `Matrix.SpecialUnitaryGroup.ae_isFreeGroup_range`: Haar-generic projective freeness and freeness in $\mathrm{SU}(d)$ for $d \ge 2$.
- `Matrix.UnitaryGroup.ae_forall_lift_ne_smul_one`, `Matrix.UnitaryGroup.ae_injective_freeGroup_lift`, `Matrix.UnitaryGroup.ae_isFreeGroup_range`, `Matrix.UnitaryGroup.ae_forall_entry_ne_zero`, `Matrix.UnitaryGroup.ae_circle_diag_mul_lift_ne_smul_one`: Haar-generic projective freeness, freeness, entrywise nonvanishing, and twisted rank-two projective freeness in $\mathrm{U}(d)$.
- `Matrix.SpecialUnitaryGroup.not_ae_injective_freeGroup_fin_one`, `Matrix.UnitaryGroup.not_ae_forall_lift_ne_smul_one_fin_one`, `Matrix.UnitaryGroup.not_ae_injective_freeGroup_fin_two_fin_one`: dimension-one obstructions.

**Literature-linked results**

- *theorem, close match* — Haar-generic freeness and projective freeness of finitely generated subgroups in SU(d) and U(d) for d >= 2 via analytic identity-locus nullity. (7 declarations; Epstein 1971)

**Sources**: [Tomkowicz & Wagon 2016](https://doi.org/10.1017/cbo9781107337145), *The Banach–Tarski Paradox*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Epstein 1971](https://doi.org/10.1016/0021-8693(71)90107-4), *Almost all subgroups of a Lie group are free*


### Explicit Free and Projectively Free Subgroups of Orthogonal and Unitary Matrix Groups

`PaperLib.GroupTheory.FreeGroup.UnitaryWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/UnitaryWitness.lean) · 35 public theorems · 14 definitions · 819 lines

This module constructs explicit free subgroups of arbitrary finite rank inside $\mathrm{SO}(3)$, $\mathrm{SU}(d)$, and $\mathrm{U}(d)$ for every dimension $d \ge 2$, together with projective freeness modulo scalar matrices and sharpness witnesses at $d = 1$.

**Main declarations**

- `Matrix.SpecialOrthogonalGroup.wagonRotZ`, `Matrix.SpecialOrthogonalGroup.wagonRotX`, `Matrix.SpecialOrthogonalGroup.wagonRot_lift_injective`, `Matrix.SpecialOrthogonalGroup.isFreeGroup_wagonRot_range`: rank-$2$ free rotations in $\mathrm{SO}(3)$.
- `FreeGroup.rankTwoEmbed`, `FreeGroup.rankTwoEmbed_injective`, `FreeGroup.exists_injective_lift_fin_two`, `FreeGroup.nielsenRightMul`, `FreeGroup.nielsenLeftMul`: conjugate embeddings and rank-$2$ Nielsen automorphisms.
- `Matrix.SpecialUnitaryGroup.embedLe`, `Matrix.SpecialUnitaryGroup.exists_lift_ne_smul_one`, `Matrix.SpecialUnitaryGroup.exists_injective_freeGroup_lift`, `Matrix.SpecialUnitaryGroup.exists_diagonal_lift_ne_smul_one`, `Matrix.SpecialUnitaryGroup.subsingleton_fin_one`, `Matrix.SpecialUnitaryGroup.not_injective_freeGroup_fin_one`: block stabilization, projective freeness in $\mathrm{SU}(d)$ for $d \ge 2$, diagonal witness in $\mathrm{SU}(2)$, and $d = 1$ obstruction.
- `Matrix.UnitaryGroup.exists_lift_ne_smul_one`, `Matrix.UnitaryGroup.exists_injective_freeGroup_lift`, `Matrix.UnitaryGroup.exists_diagonal_exp_lift_ne_smul_one`, `Matrix.UnitaryGroup.exists_eq_smul_one_fin_one`, `Matrix.UnitaryGroup.not_injective_freeGroup_fin_two_fin_one`: projective freeness and diagonal phase witnesses in $\mathrm{U}(d)$ for $d \ge 2$, and $d = 1$ obstructions.
- after Stan Wagon, *The Banach--Tarski Paradox*, Cambridge University Press, and Wilhelm Magnus, Abraham Karrass, and Donald Solitar, *Combinatorial Group Theory*:
- `\label{sec:unitary_witness_overview}`: module scope.
- `\label{def:unitary_witness_wagon_rot}`: `Matrix.SpecialOrthogonalGroup.wagonRotZ`, `Matrix.SpecialOrthogonalGroup.coe_wagonRotZ`, `Matrix.SpecialOrthogonalGroup.wagonRotX`, `Matrix.SpecialOrthogonalGroup.coe_wagonRotX`.
- `\label{thm:unitary_witness_wagon_so3}`: `Matrix.SpecialOrthogonalGroup.wagonRot_lift_injective`, `Matrix.SpecialOrthogonalGroup.isFreeGroup_wagonRot_range`.
- `\label{thm:unitary_witness_rank_two_embed}`: `FreeGroup.isFreeGroup_range_of_injective`, `FreeGroup.rankTwoEmbed`, `FreeGroup.rankTwoEmbed_def`, `FreeGroup.rankTwoEmbed_of`, `FreeGroup.rankTwoEmbed_injective`, `FreeGroup.exists_injective_lift_fin_two`, `FreeGroup.nielsenRightMul`, `FreeGroup.nielsenRightMul_of_zero`, `FreeGroup.nielsenRightMul_of_one`, `FreeGroup.lift_fin_two_mul_right`, `FreeGroup.nielsenLeftMul`, `FreeGroup.nielsenLeftMul_of_zero`, `FreeGroup.nielsenLeftMul_of_one`, `FreeGroup.lift_fin_two_mul_left`.
- `\label{thm:unitary_witness_su_d}`: `Matrix.SpecialUnitaryGroup.embedLe`, `Matrix.SpecialUnitaryGroup.embedLe_def`, `Matrix.SpecialUnitaryGroup.embedLe_apply_castLE`, `Matrix.SpecialUnitaryGroup.embedLe_injective`, `Matrix.SpecialUnitaryGroup.eq_smul_one_of_embedLe_eq_smul_one`, `Matrix.SpecialUnitaryGroup.injective_of_lift_ne_smul_one`, `Matrix.SpecialUnitaryGroup.exists_fin_two_lift_ne_smul_one`, `Matrix.SpecialUnitaryGroup.exists_lift_ne_smul_one`, `Matrix.SpecialUnitaryGroup.exists_injective_freeGroup_lift`, `Matrix.SpecialUnitaryGroup.exists_isFreeGroup_subgroup`, `Matrix.SpecialUnitaryGroup.exists_diagonal_lift_ne_smul_one`.
- `\label{thm:unitary_witness_u_d}`: `Matrix.UnitaryGroup.injective_of_lift_ne_smul_one`, `Matrix.UnitaryGroup.exists_lift_ne_smul_one`, `Matrix.UnitaryGroup.exists_injective_freeGroup_lift`, `Matrix.UnitaryGroup.exists_isFreeGroup_subgroup`, `Matrix.UnitaryGroup.exists_diagonal_exp_lift_ne_smul_one`.
- `\label{prop:unitary_witness_dim_one}`: `Matrix.SpecialUnitaryGroup.eq_one_fin_one`, `Matrix.SpecialUnitaryGroup.subsingleton_fin_one`, `Matrix.SpecialUnitaryGroup.not_injective_freeGroup_fin_one`, `Matrix.UnitaryGroup.exists_eq_smul_one_fin_one`, `Matrix.UnitaryGroup.not_injective_freeGroup_fin_two_fin_one`.

**Literature-linked results**

- *theorem, close match* — Explicit rank-2 free rotation subgroup in SO(3) and explicit projectively free and free subgroups of arbitrary finite rank in SU(d) and U(d) for d >= 2. (7 declarations; Tomkowicz & Wagon 2016)

**Sources**: [Tomkowicz & Wagon 2016](https://doi.org/10.1017/cbo9781107337145), *The Banach–Tarski Paradox*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*


### Cyclic Whitehead Graphs, Vertex-Deletion Disconnection, and Cut-Vertex Criteria

`PaperLib.GroupTheory.FreeGroup.WhiteheadGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/WhiteheadGraph.lean) · 40 public theorems · 7 definitions · 1,285 lines

This module develops cyclic Whitehead graphs of words and free-group elements relative to a free basis, vertex-deletion disconnection of simple graphs, the omitted-generator cut-vertex criterion, and the Bestvina--Bridson--Wade cut-vertex-free theorem for minimal-length non-simple elements:

1. **Cyclic Whitehead graphs (`FreeGroup.wordWhiteheadGraph`, `FreeGroupBasis.whiteheadGraph`)**: the simple graph on signed basis generators $\iota \times \mathrm{Bool}$ recording cyclic adjacent letter transitions of the cyclic reduction of a word or free-group element, together with basis reindexing and group-isomorphism transport.
2. **Conjugacy, inversion, and subword monotonicity**: conjugacy and inversion invariance of `FreeGroupBasis.whiteheadGraph`, as well as subgraph inclusion from cyclic adjacent-pair inclusion and rotated contiguous subwords.
3. **Vertex-deletion disconnection and cut-vertex monotonicity**: `SimpleGraph.IsDisconnectingVertex` and `SimpleGraph.HasDisconnectingVertex`, equivalence with `TauCeti`'s `SimpleGraph.IsCutVertex` on connected graphs, graph-isomorphism invariance, and downward monotonicity under subgraph inclusion.
4. **Omitted-generator cut-vertex criterion**: in rank $\ge 2$, if the cyclic reduction (or reduced word) of $w$ relative to a free basis omits a generator index $i_0$, then the signed vertices $(i_0, \mathrm{true})$ and $(i_0, \mathrm{false})$ are isolated in the cyclic Whitehead graph and hence any remaining vertex is a disconnecting vertex (`FreeGroupBasis.hasDisconnectingVertex_whiteheadGraph_of_not_mem_reduceCyclically`, `FreeGroupBasis.hasDisconnectingVertex_whiteheadGraph_of_not_mem_toWord`).
5. **Bestvina--Bridson--Wade cut-vertex-free theorem**: for any finite free basis $\mathcal{S}$ of $G$, the cyclic Whitehead graph of every minimal-length non-simple element has no disconnecting vertex (`FreeGroupBasis.not_hasDisconnectingVertex_whiteheadGraph_of_forall_mulAut`, `FreeGroupBasis.not_hasDisconnectingVertex_whiteheadGraph_of_minimizesLength`).
6. **Rank-$2$ witnesses**: explicit evaluation on $F_2 = \mathrm{FreeGroup}(\mathrm{Fin}\,2)$ showing that $x_0 x_1$ has a disconnecting vertex whereas the commutator $[x_0, x_1]$ has no disconnecting vertex.

**Main declarations**

- `FreeGroup.wordWhiteheadGraph`, `FreeGroup.wordWhiteheadGraph_def`, `FreeGroup.wordWhiteheadGraph_adj_iff`, `FreeGroup.wordWhiteheadGraph_nil`, `FreeGroup.wordWhiteheadGraph_reduce`, `FreeGroup.wordWhiteheadGraph_reduceCyclically`, `FreeGroup.wordWhiteheadGraph_adj_iff_of_isReduced`, `FreeGroup.wordWhiteheadGraph_adj_iff_of_isCyclicallyReduced`, `FreeGroup.wordWhiteheadGraph_eq_of_isRotated`, `FreeGroup.wordWhiteheadGraph_invRev`: cyclic Whitehead graph of a word over $\iota \times \mathrm{Bool}$.
- `FreeGroupBasis.whiteheadGraph`, `FreeGroupBasis.whiteheadGraph_def`, `FreeGroupBasis.whiteheadGraph_eq_wordWhiteheadGraph`, `FreeGroupBasis.whiteheadGraph_adj_iff`, `FreeGroupBasis.whiteheadGraph_one`, `FreeGroupBasis.whiteheadGraph_reindex`, `FreeGroupBasis.whiteheadGraph_reindex_adj`, `FreeGroupBasis.whiteheadGraph_map`, `FreeGroupBasis.whiteheadGraph_conj`, `FreeGroupBasis.whiteheadGraph_inv`, `FreeGroupBasis.whiteheadGraph_le_of_cyclicAdjPairs_subset`, `FreeGroupBasis.whiteheadGraph_le_of_rotated_infix`: basis-relative cyclic Whitehead graph and invariance/monotonicity properties.
- `SimpleGraph.IsDisconnectingVertex`, `SimpleGraph.HasDisconnectingVertex`, `SimpleGraph.isDisconnectingVertex_def`, `SimpleGraph.isDisconnectingVertex_iff`, `SimpleGraph.hasDisconnectingVertex_def`, `SimpleGraph.hasDisconnectingVertex_iff`, `SimpleGraph.IsCutVertex.isDisconnectingVertex`, `SimpleGraph.Connected.isDisconnectingVertex_iff_isCutVertex`, `SimpleGraph.Iso.isDisconnectingVertex_iff`, `SimpleGraph.Iso.hasDisconnectingVertex_iff`, `SimpleGraph.IsDisconnectingVertex.of_le`, `SimpleGraph.HasDisconnectingVertex.of_le`, `FreeGroupBasis.isDisconnectingVertex_whiteheadGraph_of_le`, `FreeGroupBasis.hasDisconnectingVertex_whiteheadGraph_of_le`, `FreeGroupBasis.hasDisconnectingVertex_whiteheadGraph_of_rotated_infix`: vertex-deletion disconnection, cut-vertex bridge, and subgraph monotonicity.
- `FreeGroupBasis.hasDisconnectingVertex_whiteheadGraph_of_not_mem_reduceCyclically`, `FreeGroupBasis.hasDisconnectingVertex_whiteheadGraph_of_not_mem_toWord`: omitted-generator cut-vertex criterion in rank $\ge 2$.
- `FreeGroup.not_hasDisconnectingVertex_wordWhiteheadGraph_of_locallyMinimal`, `FreeGroupBasis.not_hasDisconnectingVertex_whiteheadGraph_of_forall_mulAut`, `FreeGroupBasis.not_hasDisconnectingVertex_whiteheadGraph_of_minimizesLength`: Bestvina--Bridson--Wade cut-vertex-free theorem for minimal-length non-simple elements.
- `FreeGroup.hasDisconnectingVertex_whiteheadGraph_mul_fin_two`, `FreeGroup.not_hasDisconnectingVertex_whiteheadGraph_commutator_fin_two`: rank-$2$ witnesses on `FreeGroup (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Conjugacy and inversion invariance of cyclic Whitehead graphs and the omitted-generator disconnecting-vertex criterion. (4 declarations; Stallings 2012)
- *theorem, exact match* — Cut-vertex-free theorem: for any finite basis of a free group, the cyclic Whitehead graph of a minimal-length non-simple element has no disconnecting vertex. (3 declarations; Bestvina, Bridson & Wade 2025)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Whitehead 1936](https://doi.org/10.1112/plms/s2-41.1.48), *On Certain Sets of Elements in a Free Group*; [Stallings 2012](https://doi.org/10.1515/9783110806861.317), *Whitehead graphs on handlebodies*; [Bestvina, Bridson & Wade 2025](https://doi.org/10.4171/ggd/882), *On the geometry of the free factor graph for Aut(F_N)*


### Witt's Necklace Formula and Aperiodic Word Counting

`PaperLib.GroupTheory.FreeGroup.WittFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/WittFormula.lean) · 47 public theorems · 7 definitions · 529 lines

Flags: 3 formalization caveats

This module develops Witt's combinatorial necklace formula on finite words of length $r$ over a $d$-letter alphabet under cyclic shift, governing the graded ranks of the lower central series and free Lie algebra of a free group of rank $d$. Using Möbius inversion on the divisor poset of $r$, we prove that the Witt integer sum $W_r(d) = \sum_{a \mid r} \mu(a) d^{r / a}$ counts the aperiodic words of length $r$, deduce nonnegativity $W_r(d) \ge 0$ and exact divisibility $r \mid W_r(d)$, relate the natural necklace count $M_r(d)$ to its rational form, establish monotonicity in $d$ and strict positivity for $d \ge 2$, $r \ge 1$, and evaluate low-degree and prime-degree closed forms including Fermat's divisibility $r \mid d^r - d$.

**Main declarations**

- `FreeGroup.wittSum`, `FreeGroup.wittNecklace`, `FreeGroup.wittRat`: Witt's integer aperiodic-word sum, natural necklace count, and rational necklace formula.
- `FreeGroup.shiftWord`, `FreeGroup.minPeriod`, `FreeGroup.periodicWords`, `FreeGroup.aperiodicWords`: cyclic word shifts, minimal positive periods, and finite sets of periodic and minimal-period words.
- `FreeGroup.wittSum_eq_card_aperiodicWords`, `FreeGroup.wittSum_nonneg`, `FreeGroup.dvd_wittSum`, `FreeGroup.wittSum_eq_mul_wittNecklace`, `FreeGroup.cast_wittNecklace_eq_wittRat`: Möbius-inversion combinatorial count, nonnegativity, exact divisibility, and rational agreement.
- `FreeGroup.wittSum_mono`, `FreeGroup.wittNecklace_mono`, `FreeGroup.one_le_wittNecklace`: alphabet monotonicity and positivity for $d \ge 2$ and $r \ge 1$.
- `FreeGroup.wittSum_prime`, `FreeGroup.wittNecklace_prime`, `FreeGroup.dvd_pow_sub_self_of_prime`: prime-degree specialization $W_p(d) = d^p - d$ and Fermat divisibility.

**Literature-linked results**

- *theorem, exact match* — Möbius-inversion proof that W_r(d) counts aperiodic words of length r over d letters, r divides W_r(d), and M_r(d) >= 1 for d >= 2, r >= 1. (7 declarations; Witt 1937)

**Sources**: Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Witt 1937](https://doi.org/10.1515/crll.1937.177.152), *Treue Darstellung Liescher Ringe*


### Zieschang Test Words, Characteristic Square-Commutator Subgroups, and Length Minimization

`PaperLib.GroupTheory.FreeGroup.ZieschangTestWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FreeGroup/ZieschangTestWord.lean) · 30 public theorems · 14 definitions · 1,481 lines

This module formalizes Zieschang's test words in finitely generated free groups (1966), the characteristic square-commutator subgroup $G^2 [G, G]$, proper-retract exclusion via the Magnus representation, test-element rigidity, and minimal reduced word length across all free bases:

1. **Characteristic square-commutator subgroup (`Group.squareCommutator`)**: $\{x^2 y : x \in G,\, y \in [G, G]\} \le G$, proved characteristic via $a^2 b^2 = (a b)^2 (b^{-1} [a^{-1}, b^{-1}] b)$, with even generator exponent sums in free groups (`FreeGroup.even_expSum_of_mem_squareCommutator`, `FreeGroupBasis.even_expSum_of_mem_squareCommutator`).
2. **Zieschang power and commutator products (`FreeGroup.powerProduct`, `FreeGroup.commutatorProduct`, `FreeGroupBasis.powerProduct`, `FreeGroupBasis.commutatorProduct`)**: $x_0^k \cdots x_{r-1}^k \in F_r$ and $[x_0, x_1] \cdots [x_{2n-2}, x_{2n-1}] \in F_{2n}$, with membership in `Group.squareCommutator` and `commutator`.
3. **Proper-retract exclusion and test-element rigidity**: for $k \ge 2$ and all $r, n \in \mathbb{N}$, neither product lies in a proper retract (`FreeGroup.not_mem_isProperRetract_powerProduct`, `FreeGroup.not_mem_isProperRetract_commutatorProduct`, and basis-relative versions), so both are test elements (`FreeGroup.isTestElement_powerProduct`, `FreeGroup.isTestElement_commutatorProduct`, and basis-relative versions).
4. **Basis word-length formulas and length minimization**: exact reduced lengths $r k$ and $4 n$ (`FreeGroupBasis.wordLength_powerProduct`, `FreeGroupBasis.wordLength_commutatorProduct`) and minimality across all free bases (`FreeGroupBasis.minimizesLength_powerProduct_two`, `FreeGroupBasis.minimizesLength_commutatorProduct`).

**Main declarations**

- `Group.squareCommutator`, `Group.squareCommutator_def`, `Group.mem_squareCommutator_iff`, `Group.pow_two_mem_squareCommutator`, `Group.commutator_le_squareCommutator`, `Group.map_squareCommutator_le`, `Group.squareCommutator_characteristic`, `Group.squareCommutator_normal`, `FreeGroup.expSum_eq_zero_of_mem_commutator`, `FreeGroup.even_expSum_of_mem_squareCommutator`, `FreeGroupBasis.even_expSum_of_mem_squareCommutator`: characteristic square-commutator subgroup and exponent-sum parity.
- `FreeGroup.powerProduct`, `FreeGroup.commutatorProduct`, `FreeGroupBasis.powerProduct`, `FreeGroupBasis.commutatorProduct` (with `*_def` and subgroup membership theorems): Zieschang power products and commutator products.
- `FreeGroup.not_mem_isProperRetract_powerProduct`, `FreeGroupBasis.not_mem_isProperRetract_powerProduct`, `FreeGroup.not_mem_isProperRetract_commutatorProduct`, `FreeGroupBasis.not_mem_isProperRetract_commutatorProduct`, `FreeGroup.isTestElement_powerProduct`, `FreeGroupBasis.isTestElement_powerProduct`, `FreeGroup.isTestElement_commutatorProduct`, `FreeGroupBasis.isTestElement_commutatorProduct`: proper-retract exclusion and test-element theorems.
- `FreeGroupBasis.wordLength_powerProduct`, `FreeGroupBasis.minimizesLength_powerProduct_two`, `FreeGroupBasis.wordLength_commutatorProduct`, `FreeGroupBasis.minimizesLength_commutatorProduct`: basis word lengths and length minimization.
- H. Zieschang, *Über Automorphismen ebener diskontinuierlicher Gruppen*, Math. Ann. **166** (1966), 148–167;

**Literature-linked results**

- *theorem, close match* — Exclusion of power products (k >= 2) and commutator products from proper retracts, their test-element property, and minimal basis word length. (6 declarations; Turner 1996)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Zieschang 1966](https://doi.org/10.1007/bf01361444), *Über Automorphismen ebener diskontinuierlicher Gruppen*; [Turner 1996](https://doi.org/10.1112/blms/28.3.255), *Test Words for Automorphisms of Free Groups*


