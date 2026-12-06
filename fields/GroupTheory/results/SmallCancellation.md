# Small Cancellation

Area `PaperLib.GroupTheory.SmallCancellation` of DeepMind's PaperLib: 10 modules, 243 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DualContract` | 17 | Combinatorial Dual Edge Contraction and Orbit-Filter Primitives |
| `FreeGroupMetric` | 37 | Metric Small Cancellation in Finitely Generated Free Groups |
| `FreeProduct` | 49 | Small Cancellation over Free Products of Groups |
| `FreeProductBubble` | 3 | Subdivision Pieces and Free-Product `C'(1/6)` Arc Bounds |
| `FreeProductContract` | 2 | Degree-2 Contraction and Cancelling-Relator Elimination |
| `FreeProductDiagram` | 3 | Exterior Boundary Reduction and Exact Free-Product Diagrams |
| `FreeProductMinimal` | 14 | Minimal Short Free-Product Diagrams and Elimination of Factor Faces |
| `FreeProductPeel` | 33 | Free-Product Van Kampen Diagrams and Dual Peeling |
| `FreeProductReduce` | 79 | Free-Product Letter Words, Subdivisions, and Map Surgery Primitives |
| `LyndonSchupp` | 6 | Elimination of Interior Self-Gluings and the Lyndon–Schupp Theorem |

### Combinatorial Dual Edge Contraction and Orbit-Filter Primitives

`PaperLib.GroupTheory.SmallCancellation.DualContract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SmallCancellation/DualContract.lean) · 17 public theorems · 2 definitions · 736 lines

Develops combinatorial dual-map edge contraction (`dualMap`, `contractEdge`) on planar combinatorial maps (`Group.CombMap`) together with general permutation-orbit filtering lemmas (`orbit_filter_eq`, `first_surviving_orbit_filter`) and duplicate-free list deletion/merge primitives used to eliminate degree-`2` same-factor vertices in minimal free-product van Kampen diagrams.

**Main declarations**

- `Monoid.CoprodI.orbit_filter_eq`: equates a contracted-map face cycle with the filtered parent face cycle when each contracted step jumps over a set `bad` of removed darts.
- `Monoid.CoprodI.first_surviving_orbit_filter`: shifts an orbit start dart to the first surviving dart without changing the filtered orbit list.
- `Monoid.CoprodI.dualMap`, `Monoid.CoprodI.contractEdge`: combinatorial dual map and dual edge contraction preserving planarity (`eulerChar = 2`) on each connected component.
- `Monoid.CoprodI.contractEdge_restrictComp`, `Monoid.CoprodI.contractEdge_restrictComp_step`, `Monoid.CoprodI.double_contract_step`: planarity and jump-step characterizations for single and double edge contractions.

**Literature-linked results**

- *theorem, close match* — Proves orbit-filtering and dual edge-contraction invariants on planar combinatorial maps. (17 declarations; Lyndon 1966; Schupp 1971)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon 1966](https://doi.org/10.1007/bf01361168), *On Dehn's algorithm*; [Schupp 1971](https://doi.org/10.1007/bf02052566), *Small cancellation theory over free products with amalgamation*


### Metric Small Cancellation in Finitely Generated Free Groups

`PaperLib.GroupTheory.SmallCancellation.FreeGroupMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SmallCancellation/FreeGroupMetric.lean) · 37 public theorems · 6 definitions · 1,438 lines

This module develops the classical combinatorial metric small-cancellation condition $C'(\lambda)$ on finite relator lists in `FreeGroup α` (following Lyndon–Schupp Ch. V and Bishop–Ferov):

- `FreeGroup.IsMinimalRelatorList`: minimality of a finite relator list $W$ under proper sublists preserving the cyclic symmetrized closure $W^S$, characterized via pairwise disjointness of singleton cyclic closures, exact size $|W^S| = 2 \sum_{w \in W} |w|$, and quotient presentation invariance `FreeGroup.cyclicSymmPresentedGroupEquiv`.
- `FreeGroup.IsMetricSmallCancellation`: the metric $C'(\lambda)$ property (minimal relator list, cyclically reduced power-free relators, and bounded common-prefix overlap $|p| < \lambda \min(|u|, |w|)$ between distinct elements $u \neq w \in W^S$), equivalent to a uniform bound on `FreeGroup.lcp`, implying the central tree property for $\lambda \le 1/2$, and yielding injectivity of length-$c$ prefixes on $W^S$.
- `FreeGroup.HasSelfOverlap`, `FreeGroup.HasPairOverlap`: single-relator and pair-relator failure predicates ($\mathrm{NC}^1_\lambda$ and $\mathrm{NC}^2_\lambda$) and their exact equivalence with the negation of `IsMetricSmallCancellation` when all relators are nontrivial cyclically reduced and $0 < \lambda \le 1$.
- Concrete positive, non-minimal, and overlap benchmark witnesses on `FreeGroup (Fin 2)`.

**Main declarations**

- `FreeGroup.IsMinimalRelatorList`, `FreeGroup.isMinimalRelatorList_iff_disjoint`, `FreeGroup.relatorSymmMap`, `FreeGroup.relatorSymmMap_injective`, `FreeGroup.card_cyclicSymmFinset_of_minimal`, `FreeGroup.normalClosure_cyclicSymmFinset`, `FreeGroup.cyclicSymmPresentedGroupEquiv`: minimality, cyclic symmetrized closure counting, and presentation invariance.
- `FreeGroup.IsMetricSmallCancellation`, `FreeGroup.isMetricSmallCancellation_iff_lcp`, `FreeGroup.IsMetricSmallCancellation.mono`, `FreeGroup.IsMetricSmallCancellation.sublist`, `FreeGroup.IsMetricSmallCancellation.hasCentralTreeProperty`, `FreeGroup.IsMetricSmallCancellation.take_injOn`: the metric $C'(\lambda)$ predicate, `lcp` characterization, monotonicity, central-tree bridge, and prefix injectivity.
- `FreeGroup.HasSelfOverlap`, `FreeGroup.HasPairOverlap`, `FreeGroup.hasSelfOverlap_iff_lcp`, `FreeGroup.hasPairOverlap_iff_lcp`, `FreeGroup.not_isMetricSmallCancellation_iff`: overlap failure predicates and exact dichotomy.

**Literature-linked results**

- *theorem, exact match* — Proves cyclic-closure cardinality, longest-common-prefix characterizations, and monotonicity of metric small cancellation in free groups. (37 declarations; Greendlinger 1960; Lyndon 1966; Gersten & Short 1990)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Greendlinger 1960](https://doi.org/10.1002/cpa.3160130108), *Dehn's algorithm for the word problem*; [Lyndon 1966](https://doi.org/10.1007/bf01361168), *On Dehn's algorithm*; [Gersten & Short 1990](https://doi.org/10.1007/bf01233430), *Small cancellation theory and automatic groups*


### Small Cancellation over Free Products of Groups

`PaperLib.GroupTheory.SmallCancellation.FreeProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SmallCancellation/FreeProduct.lean) · 49 public theorems · 10 definitions · 797 lines

Defines reduced-word length, semi-reduced products, (weakly) cyclically reduced words, symmetrized relator sets and their symmetrized closure, pieces, and the metric small-cancellation condition $C'(1/n)$ over arbitrary indexed free products `Monoid.CoprodI H` of groups, following Lyndon–Schupp Chapter V, Section 9.

**Main declarations**

- `Monoid.CoprodI.toWord`, `Monoid.CoprodI.wordLen`: canonical reduced word and word length in `Monoid.CoprodI H` without requiring decidable equality hypotheses.
- `Monoid.CoprodI.IsSemiReduced`, `Monoid.CoprodI.isSemiReduced_iff_wordLen`: semi-reduced products (zero full-letter cancellations) and their word-length characterization `wordLen u + wordLen v ≤ wordLen (u * v) + 1`.
- `Monoid.CoprodI.IsCyclicallyReduced`, `Monoid.CoprodI.IsWeaklyCyclicallyReduced`: cyclically and weakly cyclically reduced elements of `Monoid.CoprodI H`, cyclic-rotation invariance, and existence of cyclically reduced conjugates (`Monoid.CoprodI.exists_isCyclicallyReduced_conj`).
- `Monoid.CoprodI.IsSymmetrized`, `Monoid.CoprodI.symmetrizedClosure`, `Monoid.CoprodI.isSymmetrized_symmetrizedClosure`, `Monoid.CoprodI.normalClosure_symmetrizedClosure`: symmetrized relator sets and normal closure invariance under symmetrization.
- `Monoid.CoprodI.IsPiece`, `Monoid.CoprodI.SatisfiesSmallCanc`: pieces and the $C'(1/n)$ small-cancellation condition over `Monoid.CoprodI H`, with positive and negative witnesses on `Monoid.CoprodI (fun _ : Bool ↦ Multiplicative ℤ)`.

**Literature-linked results**

- *theorem, exact match* — Proves algebraic and combinatorial properties of reduced words, pieces, and C'(1/n) small cancellation over indexed free products. (49 declarations; Schupp 1971; Lyndon 1966)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Schupp 1971](https://doi.org/10.1007/bf02052566), *Small cancellation theory over free products with amalgamation*; [Lyndon 1966](https://doi.org/10.1007/bf01361168), *On Dehn's algorithm*


### Subdivision Pieces and Free-Product `C'(1/6)` Arc Bounds

`PaperLib.GroupTheory.SmallCancellation.FreeProductBubble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SmallCancellation/FreeProductBubble.lean) · 3 public theorems · 0 definitions · 920 lines

Establishes the metric small-cancellation piece bound for block subdivisions of free-product relators, used in the elimination of interior self-gluings and the free-product Lyndon–Schupp theorem (`LyndonSchupp.lean`).

**Main declarations**

- `Monoid.CoprodI.IsSubdivisionOf.invLetters`: formal inversion of a block subdivision of `r` is a block subdivision of `r⁻¹`.
- `Monoid.CoprodI.subdivision_rot_piece_data`: cyclic rotations of `R`-subdivisions evaluate to elements of `R` of word length `≤ min (wordLen r + 1) W.length` and decompose semi-reducedly at any reduced prefix of length `2..wordLen r`.
- `Monoid.CoprodI.subdivision_arc_lt_length`: under `SatisfiesSmallCanc 6 R`, any non-empty reduced arc `A` occurring as a prefix of cyclic rotations of two non-cancelling `R`-subdivisions `W₁, W₂` satisfies `6 * A.length < W₁.length`.

**Literature-linked results**

- *theorem, close match* — Proves subdivision inversion, cyclic rotation piece extraction, and C'(1/6) arc length bounds in free-product diagrams. (3 declarations; Schupp 1971; Lyndon 1966)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Schupp 1971](https://doi.org/10.1007/bf02052566), *Small cancellation theory over free products with amalgamation*; [Lyndon 1966](https://doi.org/10.1007/bf01361168), *On Dehn's algorithm*


### Degree-2 Contraction and Cancelling-Relator Elimination

`PaperLib.GroupTheory.SmallCancellation.FreeProductContract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SmallCancellation/FreeProductContract.lean) · 2 public theorems · 0 definitions · 1,081 lines

Establishes the two remaining structural reductions for minimal short free-product van Kampen diagrams (`Monoid.CoprodI.FreeProdDiagram.IsMinimalShort`):

1. **No cancelling pair of distinct `R`-faces** (`no_cancelling_rfaces`): if an edge `d` separates two distinct interior `R`-faces, their aligned face evaluations are not mutual inverses.
2. **No degree-2 same-factor vertex** (`no_degTwo_same_factor`): along any interior face `f`, if the vertex `vertOf D.M (D.M.φ d)` has degree `2`, then `(D.lbl d).1 ≠ (D.lbl (D.M.φ d)).1`. The proof applies dual-map edge contraction (`DualContract.lean`) to smooth degree-`2` vertices and contract cancelling pairs `[a, invLetter a]` cleanly in both distinct-face and self-glued cases.

**Main declarations**

- `Monoid.CoprodI.FreeProdDiagram.IsMinimalShort.no_cancelling_rfaces`: distinct adjacent interior faces do not have mutually inverse aligned boundary evaluations.
- `Monoid.CoprodI.FreeProdDiagram.IsMinimalShort.no_degTwo_same_factor`: consecutive darts along an interior face meeting at a degree-`2` vertex lie in distinct free-product factors.

**Literature-linked results**

- *theorem, close match* — Eliminates cancelling pairs of distinct relator faces and degree-2 same-factor vertices in minimal short free-product diagrams. (2 declarations; Schupp 1971; Lyndon 1966)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Schupp 1971](https://doi.org/10.1007/bf02052566), *Small cancellation theory over free products with amalgamation*; [Lyndon 1966](https://doi.org/10.1007/bf01361168), *On Dehn's algorithm*


### Exterior Boundary Reduction and Exact Free-Product Diagrams

`PaperLib.GroupTheory.SmallCancellation.FreeProductDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SmallCancellation/FreeProductDiagram.lean) · 3 public theorems · 0 definitions · 748 lines

Implements exterior backtrack folding and single-factor consolidation on `Monoid.CoprodI.FreeProdDiagram`, yielding exact reduced boundary diagrams for every non-identity element of `Subgroup.normalClosure R`.

**Main declarations**

- `Monoid.CoprodI.exists_fold_exterior_backtrack_fp`: deletes a consecutive cancelling pair from the exterior boundary of a `FreeProdDiagram R`.
- `Monoid.CoprodI.exists_step_reduce_exterior_exact`: strictly shortens any non-reduced exterior boundary while preserving `evalLetters` and `numRFaces`.
- `Monoid.CoprodI.exists_exact_freeProdDiagram_of_isProdConj`: produces a `FreeProdDiagram R` with exact boundary word `wordToLetters (toWord w)` and `numRFaces ≤ m`.

**Literature-linked results**

- *theorem, close match* — Proves exterior backtrack folding and existence of exact reduced-boundary free-product diagrams for normal-closure elements. (3 declarations; Schupp 1971; Schupp 1968)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Schupp 1971](https://doi.org/10.1007/bf02052566), *Small cancellation theory over free products with amalgamation*; [Schupp 1968](https://doi.org/10.1007/bf01350654), *On Dehn's algorithm and the conjugacy problem*


### Minimal Short Free-Product Diagrams and Elimination of Factor Faces

`PaperLib.GroupTheory.SmallCancellation.FreeProductMinimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SmallCancellation/FreeProductMinimal.lean) · 14 public theorems · 2 definitions · 1,348 lines

Establishes the existence of minimal short free-product van Kampen diagrams (`Monoid.CoprodI.FreeProdDiagram.IsMinimalShort`) minimizing `(D.numRFaces, Fintype.card D.M.Dart)` among all diagrams with cyclically reduced boundary word of length `1..2` and non-identity evaluation. Proves that minimal short diagrams have no exterior or interior spurs, no adjacent factor-factor or factor-relator edges, no self-glued edges on factor faces, and therefore **zero** factor faces (every interior face is an `R`-face).

**Main declarations**

- `Monoid.CoprodI.FreeProdDiagram.IsShortBoundary`, `Monoid.CoprodI.FreeProdDiagram.IsMinimalShort`: short-boundary and lexicographically minimal short diagrams.
- `Monoid.CoprodI.exists_minimalShort_freeProdDiagram`: existence of a minimal short diagram from any non-identity cyclically reduced `w ∈ Subgroup.normalClosure R` with `wordLen w ≤ 2`.
- `Monoid.CoprodI.FreeProdDiagram.IsMinimalShort.σ_ne_self`, `Monoid.CoprodI.FreeProdDiagram.IsMinimalShort.two_le_vertDeg`: absence of spurs and vertex degree `≥ 2`.
- `Monoid.CoprodI.FreeProdDiagram.IsMinimalShort.isRFace_of_ne_fExt`: every interior face of a minimal short diagram is an `R`-face.
- `Monoid.CoprodI.deleteEdge_sameFace_split_fp`: splitting a planar map along a self-glued edge.

**Literature-linked results**

- *theorem, close match* — Proves existence of minimal short diagrams and elimination of spurs, adjacent factor faces, and self-glued factor edges. (14 declarations; Schupp 1971; Lyndon 1966)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Schupp 1971](https://doi.org/10.1007/bf02052566), *Small cancellation theory over free products with amalgamation*; [Lyndon 1966](https://doi.org/10.1007/bf01361168), *On Dehn's algorithm*


### Free-Product Van Kampen Diagrams and Dual Peeling

`PaperLib.GroupTheory.SmallCancellation.FreeProductPeel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SmallCancellation/FreeProductPeel.lean) · 33 public theorems · 14 definitions · 1,159 lines

Establishes the dual peeling lemma (`Monoid.CoprodI.isProdConj_of_planar_map`) for planar combinatorial maps labeled by free-product letters, defines free-product van Kampen disc diagrams (`Monoid.CoprodI.FreeProdDiagram`) whose interior faces are subdivided relators or single-factor relation faces, and constructs bouquet diagrams (`Monoid.CoprodI.exists_freeProdDiagram_of_isProdConj`) for arbitrary products of conjugates of symmetrized relators.

**Main declarations**

- `Monoid.CoprodI.isProdConj_of_planar_map`: dual peeling lemma on planar combinatorial maps.
- `Monoid.CoprodI.FreeProdDiagram`, `Monoid.CoprodI.FreeProdDiagram.IsRFace`, `Monoid.CoprodI.FreeProdDiagram.IsFactorFace`, `Monoid.CoprodI.FreeProdDiagram.numRFaces`: free-product disc diagrams and interior face classification.
- `Monoid.CoprodI.FreeProdDiagram.isProdConj_boundaryWord`: boundary evaluation as a product of `numRFaces` conjugates of relators.
- `Monoid.CoprodI.FreeProdDiagram.ofPolygon`, `Monoid.CoprodI.FreeProdDiagram.wedge`, `Monoid.CoprodI.FreeProdDiagram.conjugate`, `Monoid.CoprodI.FreeProdDiagram.singleFactorTriangle`, `Monoid.CoprodI.exists_freeProdDiagram_of_isProdConj`: bouquet diagram constructions.

**Literature-linked results**

- *theorem, close match* — Proves the dual peeling lemma and constructs bouquet diagrams for products of conjugates of symmetrized relators. (33 declarations; Lyndon 1966; Schupp 1971)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Lyndon 1966](https://doi.org/10.1007/bf01361168), *On Dehn's algorithm*; [Schupp 1971](https://doi.org/10.1007/bf02052566), *Small cancellation theory over free products with amalgamation*


### Free-Product Letter Words, Subdivisions, and Map Surgery Primitives

`PaperLib.GroupTheory.SmallCancellation.FreeProductReduce` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SmallCancellation/FreeProductReduce.lean) · 79 public theorems · 14 definitions · 1,473 lines

Defines non-identity factor letters (`Monoid.CoprodI.Letter`) over an indexed free product `Monoid.CoprodI H`, reduced and cyclically reduced letter lists, single-factor relation words (`Monoid.CoprodI.IsFactorWord`), block subdivisions of cyclically reduced relators (`Monoid.CoprodI.IsSubdivisionOf`), products of relator conjugates (`Monoid.CoprodI.IsProdConj`), and face-word formulas under edge deletion and spur deletion on combinatorial maps.

**Main declarations**

- `Monoid.CoprodI.Letter`, `Monoid.CoprodI.invLetter`, `Monoid.CoprodI.evalLetter`, `Monoid.CoprodI.evalLetters`, `Monoid.CoprodI.invLetters`, `Monoid.CoprodI.wordToLetters`: non-identity factor letters and their evaluation in `Monoid.CoprodI H`.
- `Monoid.CoprodI.IsFactorWord`, `Monoid.CoprodI.IsSubdivisionOf`: single-factor relation words and block subdivisions of cyclically reduced relators.
- `Monoid.CoprodI.IsProdConj`, `Monoid.CoprodI.exists_isProdConj_of_mem_normalClosure`: products of conjugates of relators.
- `Monoid.CoprodI.rawArcWord`, `Monoid.CoprodI.rawFaceWord`, `Monoid.CoprodI.deleteEdge_merged_faceWord`, `Monoid.CoprodI.deleteSpur_core_fp`: arc/face word primitives and combinatorial map surgery formulas.

**Literature-linked results**

- *theorem, close match* — Proves evaluation, reduction, subdivision, and map-surgery face-word formulas over indexed free products. (79 declarations; Schupp 1971; Lyndon 1966)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Schupp 1971](https://doi.org/10.1007/bf02052566), *Small cancellation theory over free products with amalgamation*; [Lyndon 1966](https://doi.org/10.1007/bf01361168), *On Dehn's algorithm*


### Elimination of Interior Self-Gluings and the Lyndon–Schupp Theorem

`PaperLib.GroupTheory.SmallCancellation.LyndonSchupp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SmallCancellation/LyndonSchupp.lean) · 6 public theorems · 1 definitions · 1,149 lines

Completes the van Kampen small-cancellation pipeline over arbitrary indexed free products `Monoid.CoprodI H` of groups:

1. **No interior self-gluing** (`Monoid.CoprodI.FreeProdDiagram.IsMinimalShort.no_interior_self_gluing`): in a minimal short free-product diagram over a $C'(1/6)$ relator set `R`, no interior face has a self-glued edge (`faceOf D.M (D.M.α d) ≠ faceOf D.M d`).
2. **Short-word exclusion and Lyndon–Schupp embedding** (`Monoid.CoprodI.three_le_wordLen_of_mem_normalClosure`, `Monoid.CoprodI.of_mem_normalClosure_iff_eq_one`, `Monoid.CoprodI.injective_quotient_comp_of`, `Monoid.CoprodI.disjoint_map_quotient_range_of`): under `SatisfiesSmallCanc 6 R`, every non-identity element of `Subgroup.normalClosure R` has reduced word length `≥ 3`, every factor `H i` embeds injectively into `CoprodI H ⧸ Subgroup.normalClosure R`, and distinct factor images intersect trivially in the quotient.
3. **Hypothesis-sharpness counterexample** (`Monoid.CoprodI.exists_not_injective_quotient_comp_of_without_smallCanc`): omitting `SatisfiesSmallCanc 6 R` allows a symmetrized relator set on `Bool → Multiplicative ℤ` for which factor injectivity fails.

**Main declarations**

- `Monoid.CoprodI.FreeProdDiagram.IsMinimalShort.no_interior_self_gluing`: absence of self-glued interior edges in minimal short $C'(1/6)$ diagrams.
- `Monoid.CoprodI.three_le_wordLen_of_mem_normalClosure`: every `w ∈ Subgroup.normalClosure R` with `w ≠ 1` satisfies `3 ≤ wordLen w` under `SatisfiesSmallCanc 6 R`.
- `Monoid.CoprodI.of_mem_normalClosure_iff_eq_one`: `of g ∈ Subgroup.normalClosure R ↔ g = 1`.
- `Monoid.CoprodI.injective_quotient_comp_of`: injectivity of every canonical factor homomorphism into `CoprodI H ⧸ Subgroup.normalClosure R`.
- `Monoid.CoprodI.disjoint_map_quotient_range_of`: pairwise trivial intersection of distinct factor images in `CoprodI H ⧸ Subgroup.normalClosure R`.
- `Monoid.CoprodI.exists_not_injective_quotient_comp_of_without_smallCanc`: sharpness witness when `SatisfiesSmallCanc 6 R` is dropped.

**Literature-linked results**

- *theorem, exact match* — Eliminates interior self-gluings and proves the C'(1/6) short-word exclusion and Lyndon–Schupp factor-embedding theorem. (6 declarations; Schupp 1971; Lyndon 1966; Schupp 1968)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Schupp 1971](https://doi.org/10.1007/bf02052566), *Small cancellation theory over free products with amalgamation*; [Lyndon 1966](https://doi.org/10.1007/bf01361168), *On Dehn's algorithm*; [Schupp 1968](https://doi.org/10.1007/bf01350654), *On Dehn's algorithm and the conjugacy problem*


