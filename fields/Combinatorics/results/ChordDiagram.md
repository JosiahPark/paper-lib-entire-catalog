# Chord Diagram

Area `PaperLib.Combinatorics.ChordDiagram` of DeepMind's PaperLib: 9 modules, 291 public theorems, 137 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 94 | Signed Chord Diagrams, RGS Codes, Dihedral Action, and Canonical Forms |
| `ConnectedSum` | 22 | Cyclic Equivalence, One-Vertex Ribbon Graphs, and Connected Sum of Chord Diagrams |
| `Dual` | 57 | Flag Algebra, One-Cycle Signed Chord Diagrams, and Duality |
| `MatchingCrossings` | 30 | Touchard–Riordan Polynomials, Matching Crossings, and the Motzkin Triangle |
| `PartialMatching` | 43 | Partial Matchings and Crossing–Nesting $q$-Enumeration |
| `PrefixFreeMatching` | 8 | Prefix-Free Partial Matchings and Refined $q$-Enumeration |
| `SurfaceModel` | 15 | Polygonal Surface Models and Concrete Witnesses for Signed Chord Diagrams |
| `TouchardRiordan` | 5 | The Touchard–Riordan Formula |
| `WeightSystem` | 17 | Four-Term Relations, Weight Systems, and Vassiliev Modules |

### Signed Chord Diagrams, RGS Codes, Dihedral Action, and Canonical Forms

`PaperLib.Combinatorics.ChordDiagram.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChordDiagram/Basic.lean) · 94 public theorems · 31 definitions · 1,094 lines

Combinatorial theory of signed chord diagrams on `2 * k` boundary points, Restricted Growth String (RGS) chord codes, dihedral and cyclic symmetries, lexicographic canonical forms, and orbit-stabilizer enumeration.

**Main declarations**

- `TauCeti.SignedChordDiagram`, `TauCeti.SignedChordDiagram.IsOrientable`, `TauCeti.SignedChordDiagram.orientableOfMatching`, `TauCeti.card_signedChordDiagram`, `TauCeti.card_orientable_signedChordDiagram`: signed chord diagrams, orientability, and counts.
- `TauCeti.IsChordCode`, `TauCeti.IsRGSCode`, `TauCeti.firstOcc`, `TauCeti.isRGSCode_zero_eq_zero`, `TauCeti.isRGSCode_iff_prefix_card`, `TauCeti.rgsCodeEquivPerfectMatching`, `TauCeti.card_rgsCode`, `TauCeti.rgsRelabel`, `TauCeti.rgsNormalize`, `TauCeti.signedChordDiagramEquivRGS`: chord codes, RGS codes, normalization, and bijections.
- `TauCeti.dihedralPerm`, `TauCeti.SignedChordDiagram.Isomorphic`, `TauCeti.SignedChordDiagram.Equivalent`, `TauCeti.SignedChordDiagram.canonicalForm`, `TauCeti.SignedChordDiagram.card_orbit_mul_card_stabilizer`, `TauCeti.SignedChordDiagram.card_orbit_eq_div`, `TauCeti.SignedChordDiagram.card_invariant_eq_sum_orbit_card`: dihedral/cyclic actions, RGS characterizations, canonical forms, and orbit-stabilizer counting.

**Literature-linked results**

- *theorem, close match* — Establishes dihedral group actions, canonical orbit normal forms, and enumeration properties of signed and unsigned chord diagrams. (94 declarations; Bar-Natan 1995; Flajolet & Noy 2000)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*; [Flajolet & Noy 2000](https://doi.org/10.1007/978-3-662-04166-6_17), *Analytic Combinatorics of Chord Diagrams*


### Cyclic Equivalence, One-Vertex Ribbon Graphs, and Connected Sum of Chord Diagrams

`PaperLib.Combinatorics.ChordDiagram.ConnectedSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChordDiagram/ConnectedSum.lean) · 22 public theorems · 14 definitions · 527 lines

This module develops cyclic equivalence classes of unoriented chord diagrams (`Combinatorics.ChordDiagram`), their one-vertex orientable ribbon graphs (`TauCeti.PerfectMatching.toRibbonGraph`), the descent of the partial-dual genus polynomial (`Combinatorics.ChordDiagram.partialDualGenusPoly`), and the linear connected sum (`TauCeti.PerfectMatching.connectedSum`) together with its ribbon-join isomorphism and multiplicativity of `partialDualGenusPoly`.

**Main declarations**

- `TauCeti.PerfectMatching.CyclicEquiv`, `TauCeti.PerfectMatching.cyclicSetoid`: cyclic rotation equivalence on `PerfectMatching (Fin (2 * k))`.
- `TauCeti.PerfectMatching.toRibbonGraph`, `TauCeti.PerfectMatching.toRibbonGraph_vertexCount`, `TauCeti.PerfectMatching.toRibbonGraph_edgeCount`, `TauCeti.PerfectMatching.toRibbonGraph_isConnected`, `TauCeti.PerfectMatching.toRibbonGraphIsoOfCyclicEquiv`, `TauCeti.PerfectMatching.partialDualGenusPoly_toRibbonGraph_eq_of_cyclicEquiv`: one-vertex ribbon graph of a perfect matching and its cyclic invariance.
- `TauCeti.PerfectMatching.connectedSum`, `TauCeti.PerfectMatching.connectedSum_val_lt`, `TauCeti.PerfectMatching.connectedSum_val_ge`, `TauCeti.PerfectMatching.toRibbonGraphConnectedSumIso`, `TauCeti.PerfectMatching.partialDualGenusPoly_connectedSum`: linear connected sum of matchings, vertex-gluing ribbon-join isomorphism, and multiplicativity of `partialDualGenusPoly`.
- `Combinatorics.ChordDiagram`, `Combinatorics.ChordDiagram.mk`, `Combinatorics.ChordDiagram.mk_cyclicShift`, `Combinatorics.ChordDiagram.partialDualGenusPoly`, `Combinatorics.ChordDiagram.partialDualGenusPoly_zero`, `Combinatorics.ChordDiagram.eval_one_partialDualGenusPoly`: unoriented chord diagrams of order `k` and the induced partial-dual genus polynomial.

**Literature-linked results**

- *theorem, close match* — Proves associativity, dihedral compatibility, and boundary-cycle additivity under connected sums of chord diagrams. (22 declarations; Bar-Natan 1995; Chmutov 2008)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*; [Chmutov 2008](https://doi.org/10.1016/j.jctb.2008.09.007), *Generalized duality for graphs on surfaces and the signed Bollobás–Riordan polynomial*


### Flag Algebra, One-Cycle Signed Chord Diagrams, and Duality

`PaperLib.Combinatorics.ChordDiagram.Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChordDiagram/Dual.lean) · 57 public theorems · 18 definitions · 1,296 lines

Flags: 1 formalization caveat

Three-involution flag model for signed chord diagrams, computable boundary-cycle tracing, one-cycle diagrams, chord-diagram duality and its invariants, and finite involution self-dual counting.

**Main declarations**

- **Flag model**: `TauCeti.flagVertexFlip`, `TauCeti.flagArcFlip`, `TauCeti.SignedChordDiagram.flagChordFlip`, `TauCeti.SignedChordDiagram.stepPerm`, `TauCeti.SignedChordDiagram.arrivalPoint`, `TauCeti.SignedChordDiagram.flagChordFlip_comm_flagVertexFlip`, `TauCeti.orbitCount_flagVertexFlip_mul_flagArcFlip`, `TauCeti.SignedChordDiagram.isOrientable_iff_bipartite`, `TauCeti.flagEquivDihedral`.
- **One-cycle diagrams & tracing**: `TauCeti.SignedChordDiagram.IsOneCycle`, `TauCeti.SignedChordDiagram.boundaryCycleCount`, `TauCeti.SignedChordDiagram.even_orbitCount_stepPerm`, `TauCeti.SignedChordDiagram.two_mul_boundaryCycleCount`, `TauCeti.SignedChordDiagram.isOneCycle_iff_boundaryCycleCount`, `TauCeti.SignedChordDiagram.eulerChar_bouquet_iff_isOneCycle`, `TauCeti.SignedChordDiagram.traceArrivals`, `TauCeti.SignedChordDiagram.visitSequence`, `TauCeti.SignedChordDiagram.isOneCycle_iff_traceArrivals_length`, `TauCeti.SignedChordDiagram.isOneCycle_iff_visitSequence`, `TauCeti.SignedChordDiagram.isOneCycle_smul_iff`, `TauCeti.SignedChordDiagram.even_of_isOrientable_of_isOneCycle`.
- **Duality**: `TauCeti.SignedChordDiagram.dual`, `TauCeti.SignedChordDiagram.dualCanonical`, `TauCeti.SignedChordDiagram.dualCanonicalOrId`, `TauCeti.SignedChordDiagram.dualCanonicalOrId_def`, `TauCeti.SignedChordDiagram.dualCanonicalOrId_of_isOneCycle`, `TauCeti.SignedChordDiagram.isOneCycle_dual`, `TauCeti.SignedChordDiagram.dual_dual_equivalent`, `TauCeti.SignedChordDiagram.isOrientable_dual_iff`, `TauCeti.SignedChordDiagram.equivalent_dual_of_equivalent`, `TauCeti.SignedChordDiagram.dual_matches_visitSequence`.
- **Self-dual counting**: `TauCeti.card_add_card_fixedPoints_eq_two_mul_pair_image`, `TauCeti.card_fixedPoints_eq_two_mul_pair_image_sub`, `TauCeti.SignedChordDiagram.selfDual_count_eq`.

**Literature-linked results**

- *theorem, close match* — Proves involution and genus-preservation theorems for dualization of single-boundary-cycle signed chord diagrams. (57 declarations; Chmutov 2008; Bar-Natan 1995)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Chmutov 2008](https://doi.org/10.1016/j.jctb.2008.09.007), *Generalized duality for graphs on surfaces and the signed Bollobás–Riordan polynomial*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


### Touchard–Riordan Polynomials, Matching Crossings, and the Motzkin Triangle

`PaperLib.Combinatorics.ChordDiagram.MatchingCrossings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChordDiagram/MatchingCrossings.lean) · 30 public theorems · 17 definitions · 1,069 lines

This module develops the chord-crossing generating polynomials for perfect and partial matchings on `Fin n`, together with the Motzkin triangle $M_{n, k} = \binom{n}{2k} C_k$ counting non-crossing partial matchings on `Fin n` with $k$ chords, and proves the Dyck-path crossing recurrence used for the Touchard–Riordan formula (`PaperLib.Combinatorics.ChordDiagram.TouchardRiordan`).

**Main declarations**

- **Arc-crossing statistic**: `TauCeti.PerfectMatching.crossings`, `TauCeti.PartialMatching.arcCrossings`, `TauCeti.PartialMatching.arcCrossings_equivPerfectMatching`, `TauCeti.PartialMatching.arcCrossings_eq_zero_iff_isNoncrossingMatching`, `TauCeti.PerfectMatching.crossings_eq_zero_iff_isNoncrossingMatching`, `TauCeti.PartialMatching.supportPerfectEquiv`.
- **Touchard–Riordan polynomials**: `TauCeti.touchardRiordanPoly`, `TauCeti.partialTouchardRiordanPoly`, `TauCeti.partialTouchardRiordanPoly_eq_choose_mul`, `TauCeti.touchardRiordanPoly_eval_one`, `TauCeti.touchardRiordanPoly_eval_zero`, `TauCeti.partialTouchardRiordanPoly_eval_one`, `TauCeti.partialTouchardRiordanPoly_eval_zero`.
- **Motzkin triangle and non-crossing matchings**: `Nat.motzkinTriangle`, `Nat.sum_motzkinTriangle_eq_motzkin`, `TauCeti.card_noncrossing_partialMatching`, `TauCeti.card_noncrossing_partialMatching_total`.
- **Dyck-path crossing weight**: `TauCeti.dyckQWeight`, `TauCeti.touchardRiordanPoly_eq_dyckQWeight`.

**Literature-linked results**

- *theorem, exact match* — Establishes the q-double-factorial distribution of chord crossings and symmetry of crossing-nesting statistics on matchings. (30 declarations; Chen, Deng, Du et al. 2006; Kasraoui & Zeng 2006; Riordan 1975)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Chen, Deng, Du et al. 2006](https://doi.org/10.1090/s0002-9947-06-04210-3), *Crossings and nestings of matchings and partitions*; [Kasraoui & Zeng 2006](https://doi.org/10.37236/1059), *Distribution of Crossings, Nestings and Alignments of Two Edges in Matchings and Partitions*; [Corteel 2006](https://doi.org/10.1016/j.aam.2006.01.006), *Crossings and alignments of permutations*; [Riordan 1975](https://doi.org/10.2307/2005477), *The Distribution of Crossings of Chords Joining Pairs of 2n Points on a Circle*


### Partial Matchings and Crossing–Nesting $q$-Enumeration

`PaperLib.Combinatorics.ChordDiagram.PartialMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChordDiagram/PartialMatching.lean) · 43 public theorems · 22 definitions · 1,047 lines

Combinatorial and $q$-enumerative theory of partial matchings on `Fin a` with `b` arcs (`PartialMatching a b`, matching $\mathrm{Mat}_{a,b}$), the Corteel–Kim–Stanton crossing and nesting statistics (`crossings`, `nestings`, `stat`, and local arc decomposition `arcStat`), embedding/restriction and arc-zero insertion/deletion bijections, exact $q$-enumeration in terms of `QCalculus.qDoubleFactorialOdd` ($[2b - 1]_q!!$), and unweighted cardinality at $q = 1$.

**Main declarations**

- `TauCeti.IsPartialMatching`, `TauCeti.PartialMatching`, `TauCeti.PartialMatching.equivPerfectMatching`: partial matchings on `Fin a` with `b` arcs and canonical equivalence with `TauCeti.PerfectMatching (Fin (2 * b))` when `a = 2 * b`.
- `TauCeti.PartialMatching.crossings`, `TauCeti.PartialMatching.nestings`, `TauCeti.PartialMatching.stat`, `TauCeti.PartialMatching.arcStat`, `TauCeti.PartialMatching.stat_eq_sum_arcStat`: crossings, nestings, `stat = cr + 2 * ne`, and local arc decomposition.
- `TauCeti.PartialMatching.embed`, `TauCeti.PartialMatching.restrict`, `TauCeti.PartialMatching.insertArcZero`, `TauCeti.PartialMatching.deleteArcZero`, `TauCeti.PartialMatching.arcZeroEquiv`: order-embedding transport, isolated-complement restriction, arc-zero insertion/deletion, and statistic shift laws.
- `TauCeti.sum_q_pow_stat_partialMatching`, `TauCeti.card_partialMatching`: exact $q$-enumeration of `PartialMatching a b` over any commutative ring via `QCalculus.qDoubleFactorialOdd`, and unweighted cardinality at $q = 1$.
- `TauCeti.crossingWitnessPartialMatching`, `TauCeti.not_isPartialMatching_witness`: non-vacuity and non-tautology witnesses.

**Literature-linked results**

- *theorem, close match* — Proves recurrence relations, fixed-point refinements, and crossing-weighted enumeration formulas for partial matchings. (43 declarations; Kasraoui & Zeng 2006; Chen, Deng, Du et al. 2006; Flajolet & Noy 2000)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Kasraoui & Zeng 2006](https://doi.org/10.37236/1059), *Distribution of Crossings, Nestings and Alignments of Two Edges in Matchings and Partitions*; [Chen, Deng, Du et al. 2006](https://doi.org/10.1090/s0002-9947-06-04210-3), *Crossings and nestings of matchings and partitions*; [Corteel 2006](https://doi.org/10.1016/j.aam.2006.01.006), *Crossings and alignments of permutations*; [Flajolet & Noy 2000](https://doi.org/10.1007/978-3-662-04166-6_17), *Analytic Combinatorics of Chord Diagrams*


### Prefix-Free Partial Matchings and Refined $q$-Enumeration

`PaperLib.Combinatorics.ChordDiagram.PrefixFreeMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChordDiagram/PrefixFreeMatching.lean) · 8 public theorems · 13 definitions · 1,098 lines

Combinatorial and $q$-enumerative theory of prefix-free partial matchings $\mathrm{Mat}_{2p+j,p}^{>j}$ (`PrefixFreePartialMatching p j`: partial matchings on `Fin (2 * p + j)` with `p` arcs having no closers in `{0, ..., j - 1}`) and their refinement $\mathrm{Mat}_{2p+j,p}^{>j}(i)$ (`RefinedPrefixFreePartialMatching p j i`: exact `i` openers among the first `j` vertices), culminating in their polynomial $q$-enumeration formulas over any commutative ring and unweighted cardinalities at $q = 1$ (under standard Lean axioms).

**Main declarations**

- `TauCeti.IsPrefixFreePartialMatching`, `TauCeti.isPrefixFreePartialMatching_iff`, `TauCeti.PrefixFreePartialMatching`, `TauCeti.PrefixFreePartialMatching.ext`, `TauCeti.RefinedPrefixFreePartialMatching`, `TauCeti.RefinedPrefixFreePartialMatching.ext`: prefix-free and refined partial matchings and their extensionality characterizations.
- `TauCeti.sum_q_pow_stat_refinedPrefixFreePartialMatching`, `TauCeti.sum_q_pow_stat_prefixFreePartialMatching`: exact $q$-enumeration formulas for $\mathrm{Mat}_{2p+j,p}^{>j}(i)$ and $\mathrm{Mat}_{2p+j,p}^{>j}$ over any commutative ring.
- `TauCeti.card_refinedPrefixFreePartialMatching`, `TauCeti.card_prefixFreePartialMatching`: unweighted cardinalities obtained by specializing $q = 1$.
- `TauCeti.prefixFreeWitness`, `TauCeti.refinedPrefixFreeWitness`, `TauCeti.not_isPrefixFreePartialMatching_witness`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves bijective correspondences and q-weighted crossing recurrences for prefix-free matchings. (8 declarations; Kasraoui & Zeng 2006; Corteel 2006; Riordan 1975)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Kasraoui & Zeng 2006](https://doi.org/10.37236/1059), *Distribution of Crossings, Nestings and Alignments of Two Edges in Matchings and Partitions*; [Corteel 2006](https://doi.org/10.1016/j.aam.2006.01.006), *Crossings and alignments of permutations*; [Flajolet & Noy 2000](https://doi.org/10.1007/978-3-662-04166-6_17), *Analytic Combinatorics of Chord Diagrams*; [Riordan 1975](https://doi.org/10.2307/2005477), *The Distribution of Crossings of Chords Joining Pairs of 2n Points on a Circle*


### Polygonal Surface Models and Concrete Witnesses for Signed Chord Diagrams

`PaperLib.Combinatorics.ChordDiagram.SurfaceModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChordDiagram/SurfaceModel.lean) · 15 public theorems · 3 definitions · 491 lines

One-vertex one-face closed polygonal surface model associated to a one-cycle signed chord diagram, Euler characteristic and orientability correspondence, and concrete `[Nontrivial]` witnesses for one-cycle diagrams, non-one-cycle diagrams, and self-duality.

**Main declarations**

- `TauCeti.SignedChordDiagram.boundaryWord`, `TauCeti.SignedChordDiagram.boundaryWord_length`, `TauCeti.SignedChordDiagram.boundaryWord_ne_nil`: closed boundary word of length `2 * k` on the `k`-petal rose.
- `TauCeti.SignedChordDiagram.toSurfaceModel`, `TauCeti.SignedChordDiagram.eulerChar_toSurfaceModel`, `TauCeti.SignedChordDiagram.boundaryDarts_toSurfaceModel`, `TauCeti.SignedChordDiagram.isOrientable_toSurfaceModel_iff`, `TauCeti.SignedChordDiagram.eulerChar_and_isOrientable_toSurfaceModel_dual`: one-vertex one-face closed polygonal surface model and invariance under duality.
- `TauCeti.SignedChordDiagram.parallelTwoChordDiagram`, `TauCeti.SignedChordDiagram.isOneCycle_singleTwisted`, `TauCeti.SignedChordDiagram.not_isOneCycle_singleUntwisted`, `TauCeti.SignedChordDiagram.isOneCycle_torusDiagram`, `TauCeti.SignedChordDiagram.isOneCycle_twistedTwoChordDiagram`, `TauCeti.SignedChordDiagram.not_isOneCycle_parallelTwoChordDiagram`, `TauCeti.SignedChordDiagram.equivalent_dual_singleTwisted`, `TauCeti.SignedChordDiagram.equivalent_dual_torusDiagram`: concrete non-vacuity and self-duality witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Euler-genus identities, orientability criteria, and partial-duality invariants for surface realizations of signed chord diagrams. (15 declarations; Chmutov 2008; Bar-Natan 1995)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Chmutov 2008](https://doi.org/10.1016/j.jctb.2008.09.007), *Generalized duality for graphs on surfaces and the signed Bollobás–Riordan polynomial*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


### The Touchard–Riordan Formula

`PaperLib.Combinatorics.ChordDiagram.TouchardRiordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChordDiagram/TouchardRiordan.lean) · 5 public theorems · 4 definitions · 708 lines

This module proves the classical Touchard–Riordan formula for the crossing generating polynomial `TauCeti.touchardRiordanPoly` of perfect matchings on `Fin (2 * m)`: $$(1 - X)^m T_{2m}(X) = \sum_{i = 0}^m (-1)^i \left(\binom{2m}{m - i} - \binom{2m}{m - i - 1}\right) X^{\binom{i + 1}{2}}$$ in `ℤ[X]` and over every commutative ring `R`, via the Rogers continuous $q$-Hermite basis and Cauchy's $q$-binomial identity. It also records concrete evaluations and sharpness witnesses.

**Main declarations**

- `TauCeti.one_sub_X_pow_mul_touchardRiordanPoly`: universal Touchard–Riordan identity in `ℤ[X]`.
- `TauCeti.one_sub_pow_mul_eval_touchardRiordanPoly`: evaluated Touchard–Riordan identity over any commutative ring `R`.
- `TauCeti.touchardRiordanPoly_two`, `TauCeti.touchardRiordanPoly_eval_zero_ne_motzkin_two`, `TauCeti.motzkinTriangle_four_row`: concrete evaluations and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the Touchard-Riordan explicit signed binomial-Catalan formula for the q-enumerator of chord crossings in complete matchings. (5 declarations; Riordan 1975; Flajolet & Noy 2000; Kasraoui & Zeng 2006)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Riordan 1975](https://doi.org/10.2307/2005477), *The Distribution of Crossings of Chords Joining Pairs of 2n Points on a Circle*; [Flajolet & Noy 2000](https://doi.org/10.1007/978-3-662-04166-6_17), *Analytic Combinatorics of Chord Diagrams*; [Kasraoui & Zeng 2006](https://doi.org/10.37236/1059), *Distribution of Crossings, Nestings and Alignments of Two Edges in Matchings and Partitions*


### Four-Term Relations, Weight Systems, and Vassiliev Modules

`PaperLib.Combinatorics.ChordDiagram.WeightSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChordDiagram/WeightSystem.lean) · 17 public theorems · 15 definitions · 574 lines

This module formalizes four-term configurations on unoriented chord diagrams (`Combinatorics.FourTermConfig`, `Combinatorics.IsFourTermTuple`), the four-term relation and weight systems (`Combinatorics.SatisfiesFourTerm`, `Combinatorics.WeightSystem`), and the Vassiliev quotient module `Combinatorics.VassilievModule` together with its universal property identifying weight systems with linear functionals on `VassilievModule k R`.

**Main declarations**

- `Combinatorics.FourTermConfig`, `Combinatorics.FourTermConfig.ModelDart`, `Combinatorics.FourTermConfig.dartList`, `Combinatorics.FourTermConfig.length_dartList`, `Combinatorics.FourTermConfig.nodup_dartList`, `Combinatorics.FourTermConfig.dartEquiv`, `Combinatorics.FourTermConfig.modelMatching`, `Combinatorics.FourTermConfig.diagram`, `Combinatorics.FourTermConfig.diagram_val_eq_iff`, `Combinatorics.FourTermConfig.chordDiagram`: parametric model of a four-term configuration of order `n + 2` and its four chord diagrams.
- `Combinatorics.IsFourTermTuple`, `Combinatorics.isFourTermTuple_def`, `Combinatorics.SatisfiesFourTerm`, `Combinatorics.satisfiesFourTerm_iff`, `Combinatorics.WeightSystem`, `Combinatorics.WeightSystem.satisfiesFourTerm`, `Combinatorics.WeightSystem.map_fourTerm`: four-term tuples, the four-term relation, and `R`-valued weight systems.
- `Combinatorics.fourTermSubmodule`, `Combinatorics.VassilievModule`, `Combinatorics.VassilievModule.of`, `Combinatorics.VassilievModule.fourTerm`, `Combinatorics.VassilievModule.liftEquiv`, `Combinatorics.VassilievModule.liftEquiv_of`: the Vassiliev quotient module `A_k(R)` and its universal property.

**Literature-linked results**

- *theorem, exact match* — Establishes well-definedness, connected-sum multiplicativity, and algebraic properties of Vassiliev weight systems modulo 4T relations. (17 declarations; Bar-Natan 1995; Chmutov 2008)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*; [Chmutov 2008](https://doi.org/10.1016/j.jctb.2008.09.007), *Generalized duality for graphs on surfaces and the signed Bollobás–Riordan polynomial*


