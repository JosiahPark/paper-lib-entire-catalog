# Semiheap

Area `PaperLib.Algebra.Semiheap` of DeepMind's PaperLib: 9 modules, 673 public theorems, 198 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 62 | Retract Semigroups, Canonical Semiheaps, and Wagner's Theorem |
| `ContractionDiagram` | 20 | Classification of Generalized-Associative Contraction Diagrams on Order-3 Hypermatrices |
| `Defs` | 185 | Ternars, Semiheaps, Biunits, and Heaps |
| `Embedding` | 75 | Wagner's Embedding Theorem for Semiheaps and Heaps |
| `Hypermatrix` | 105 | Order-3 Hypermatrices as Ternary Algebras |
| `HypermatrixBiunit` | 12 | Sharpness Counterexamples and Diagonal Biunits for Ternary Hypermatrix Products |
| `Pointed` | 66 | Weak Associativity, Cancellation, Pointed Heaps, and Equivalence with Groups |
| `Quotient` | 50 | Mal'cev Characterization of Heaps, Sub-Heap Relations, and Quotient Heaps |
| `TernaryAlgebra` | 98 | Ternary Algebras over Semirings and Commutative Semirings |

### Retract Semigroups, Canonical Semiheaps, and Wagner's Theorem

`PaperLib.Algebra.Semiheap.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semiheap/Basic.lean) · 62 public theorems · 21 definitions · 882 lines

This module develops the structural connection between semiheaps (resp. heaps) and involuted monoids (resp. groups):

- **Retract semigroups (`Semiheap.retractSemigroup`)**: fixing any element `a` of a semiheap `S` turns `Ternar.retract a` (`(x, y) ↦ ⁅x, a, y⁆`) into an associative binary operation, and `TernarHom`/`TernarEquiv` descend to `MulHom`/`MulEquiv`.
- **Canonical semiheap and heap constructions**:
- `Semiheap.ofStarMul`: every star semigroup `(S, *, star)` yields a semiheap via `⁅a, b, c⁆ = a * star b * c`, with `1` a biunit when `S` is a star monoid, and `StarMonoidHom.toTernarHom` / `StarMulEquiv.toTernarEquiv`.
- `Heap.ofGroup`: every group `G` yields a heap via `⁅a, b, c⁆ = a * b⁻¹ * c`, which is abelian iff `G` is commutative, with `MonoidHom.toTernarHom` / `MulEquiv.toTernarEquiv`.
- `Semiheap.ofAddCommGroupSum`: every additive commutative group `A` yields an abelian semiheap via `⁅a, b, c⁆ = a + b + c`, whose biunits are elements satisfying `e + e = 0`.
- `CategoryTheory.DaggerCategory.homSemiheap`: every hom-set `A ⟶ B` in a dagger category forms a semiheap via `⁅f, g, h⁆ = h ≫ g† ≫ f`, functorial under `CategoryTheory.Functor.IsDagger`.
- `SetRel.semiheap`: relations `SetRel α β` form a semiheap via `⁅R₁, R₂, R₃⁆ = R₃ ○ R₂.inv ○ R₁`.
- **Wagner's theorem (`Semiheap.biunitEquivStarMonoid`)**: choosing a biunit `e` in a semiheap `S` equips `S` with a monoid structure (`Semiheap.IsBiunit.monoid`, multiplication `Ternar.retract e`, identity `e`) and compatible `StarMul` involution (`Semiheap.IsBiunit.starMul`, `star = Ternar.middleShift e e`) recovering the bracket (`br_eq_retract_middleShift`). Different biunits `e, u` yield canonically isomorphic star monoids via `Ternar.rightShift e u` (`Semiheap.IsBiunit.starMulEquiv`). Together with `StarMul.ext`, this yields a canonical bijection `Semiheap.biunitEquivStarMonoid` between semiheaps with a chosen biunit and star monoids.
- **Specialization to heaps and groups (`Heap.toGroup`, `Heap.pointedEquivGroup`)**: every pointed heap `(H, e)` gives a group via `x * y = ⁅x, e, y⁆`, `1 = e`, `x⁻¹ = ⁅e, x, e⁆`, with basepoint-change isomorphisms `Heap.mulEquivOfPoint` and canonical bijection `Heap.pointedEquivGroup`.
- **Concrete witnesses**: evaluations of Wagner's construction on `SetRel.semiheap (Fin 2) (Fin 2)` at `SetRel.id`, on `Int.addSemiheap` at `0` (where `star x = x`), on `Int.subAddHeap` at `0` (where `star x = -x`), and of `Heap.toGroup` on `Int.subAddHeap` at `1` (`one = 1`, `mul x y = x - 1 + y`, `inv x = 2 - x`).

**Main declarations**

- `Semiheap.retractSemigroup`, `Semiheap.retractSemigroup_mul`, `TernarHom.retractMulHom`, `TernarEquiv.retractMulEquiv`.
- `Semiheap.ofStarMul`, `Semiheap.ofStarMul_br`, `Semiheap.ofStarMul_isBiunit_one`, `StarMonoidHom.toTernarHom`, `StarMulEquiv.toTernarEquiv`.
- `Heap.ofGroup`, `Heap.ofGroup_br`, `Heap.ofGroup_isAbelian_iff`, `MonoidHom.toTernarHom`, `MulEquiv.toTernarEquiv`.
- `Semiheap.ofAddCommGroupSum`, `Semiheap.ofAddCommGroupSum_br`, `Semiheap.isAbelian_ofAddCommGroupSum`, `Semiheap.isBiunit_ofAddCommGroupSum_iff`, `Semiheap.not_isHeap_ofAddCommGroupSum_of_exists`.
- `CategoryTheory.DaggerCategory.homSemiheap`, `CategoryTheory.DaggerCategory.homSemiheap_br`, `CategoryTheory.Functor.IsDagger.mapTernarHom`.
- `SetRel.semiheap`, `SetRel.semiheap_br`, `SetRel.isBiunit_id`.
- `Semiheap.IsBiunit.monoid`, `Semiheap.IsBiunit.starMul`, `Semiheap.IsBiunit.star`, `Semiheap.IsBiunit.br_eq_retract_middleShift`, `Semiheap.IsBiunit.retract_eq_sandwich`, `Semiheap.IsBiunit.starMulEquiv`, `StarMul.ext`, `Semiheap.biunitEquivStarMonoid`.
- `Heap.toGroup`, `Heap.toGroup_mul`, `Heap.toGroup_one`, `Heap.toGroup_inv`, `Heap.br_eq_retract_inv`, `Heap.mulEquivOfPoint`, `Heap.pointedEquivGroup`.

**Literature-linked results**

- *theorem, exact match* — Retract semigroups (x, y) ↦ ⁅x, a, y⁆, canonical semiheaps from involuted monoids/groups/additive groups, morphism/equivalence descent, and biunit identities. (62 declarations; Hollings & Lawson 2017; Brzeziński 2019; Prüfer 1924)

**Sources**: [Hollings & Lawson 2017](https://doi.org/10.1007/978-3-319-63621-4), *Wagner’s Theory of Generalised Heaps*; [Cohn 1981](https://doi.org/10.1007/978-94-009-8399-1), *Universal Algebra*; [Brzeziński 2019](https://doi.org/10.1016/j.jpaa.2019.106258), *Trusses: Paragons, ideals and modules*; [Prüfer 1924](https://doi.org/10.1007/bf01188079), *Theorie der Abelschen Gruppen*


### Classification of Generalized-Associative Contraction Diagrams on Order-3 Hypermatrices

`PaperLib.Algebra.Semiheap.ContractionDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semiheap/ContractionDiagram.lean) · 20 public theorems · 30 definitions · 1,412 lines

Flags: 1 formalization caveat

This module formalizes 9-slot contraction diagrams on three order-3 hypermatrices (`ContractionDiagram`), admissibility (`ContractionDiagram.IsAdmissible`: 9-slot partition, no self-contraction, connected contraction graph, and free-index order preservation), generalized associativity (`IsGenAssoc`), the four canonical admissible diagrams (`diagram₁`–`diagram₄`), and the classification theorem (`contractionDiagram_classification`) showing that every admissible generalized-associative contraction evaluates to one of `ternaryProd₁`–`ternaryProd₄`.

**Main declarations**

- `Hypermatrix.ContractionDiagram`, `Hypermatrix.ContractionDiagram.IsAdmissible`, `Hypermatrix.ContractionDiagram.eval`, `Hypermatrix.ContractionDiagram.IsGenAssoc`: 9-slot contraction diagram carrier, admissibility class, evaluation, and generalized associativity.
- `Hypermatrix.ContractionDiagram.diagram₁`, `Hypermatrix.ContractionDiagram.diagram₂`, `Hypermatrix.ContractionDiagram.diagram₃`, `Hypermatrix.ContractionDiagram.diagram₄`: the four canonical admissible diagrams realizing `ternaryProd₁`–`ternaryProd₄`.
- `Hypermatrix.contractionDiagram_classification`: classification of admissible generalized-associative 9-slot contraction diagrams.

**Literature-linked results**

- *theorem, exact match* — 9-slot contraction diagrams on three order-3 hypermatrices, admissibility (partition, no self-contraction, connectivity, free-index order), and classification of the four generalized-associative diagrams. (20 declarations; Mesner & Bhattacharya 1990; Hollings & Lawson 2017)

**Sources**: [Hollings & Lawson 2017](https://doi.org/10.1007/978-3-319-63621-4), *Wagner’s Theory of Generalised Heaps*; [Cohn 1981](https://doi.org/10.1007/978-94-009-8399-1), *Universal Algebra*; [Mesner & Bhattacharya 1990](https://doi.org/10.1016/0097-3165(90)90068-8), *Association schemes on triples and a ternary algebra*


### Ternars, Semiheaps, Biunits, and Heaps

`PaperLib.Algebra.Semiheap.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semiheap/Defs.lean) · 185 public theorems · 39 definitions · 1,159 lines

Foundational algebraic hierarchy for ternary brackets, semiheaps, biunits, and heaps:

- **Ternars (`Ternar`)**: triple bracket `⁅a, b, c⁆`, curried binary ops (`leftCurrying`, `retract`, `rightCurrying`), unary shifts (`leftShift`, `middleShift`, `rightShift`), reversal (`Ternar.Rev`, `Ternar.rev`), products (`Prod.instTernar`, `Pi.instTernar`), and bundled morphisms/isomorphisms (`TernarHom`, `TernarEquiv`).
- **Semiheaps (`Semiheap`)**: skew-associativity, abelian semiheaps (`Semiheap.IsAbelian`), reversal, products, injective pullbacks (`Function.Injective.semiheap`), and the complete lattice of subsemiheaps (`Subsemiheap`, `closure`, `gi`, `map`, `comap`, `TernarHom.range`).
- **Biunits and heaps (`IsLeftBiunit`, `IsRightBiunit`, `IsBiunit`, `Heap`)**: biunits with morphism/equivalence transfer, heaps, abelian heap characterizations (`Heap.isAbelian_iff`, `isAbelian_iff_swap_mid`, `isAbelian_iff_retract_comm`), reversal, products, injective pullbacks, and heap structure on subsemiheaps (`Subsemiheap.instHeap`).
- **Concrete witnesses on `ℤ` and `ℤ × Bool`**: abelian heap (`Int.subAddHeap`), dihedral non-abelian heap (`Int.dihedralHeap`), abelian semiheap with unique biunit `0` (`Int.addSemiheap`), biunit-free abelian semiheap (`Int.addOneSemiheap`), and right-biunit-only non-abelian semiheap (`Int.leftZeroSemiheap`).

**Main declarations**

- `Ternar`, `Ternar.br`, `Ternar.leftCurrying`, `Ternar.retract`, `Ternar.rightCurrying`, `Ternar.leftShift`, `Ternar.middleShift`, `Ternar.rightShift`, `Ternar.Rev`, `Ternar.rev`, `Prod.instTernar`, `Pi.instTernar`, `TernarHom`, `TernarEquiv`.
- `Semiheap`, `Semiheap.br_assoc_mid_right`, `Semiheap.ext`, `Semiheap.IsAbelian`, `Semiheap.rev`, `Ternar.Rev.instSemiheap`, `Prod.instSemiheap`, `Pi.instSemiheap`, `Function.Injective.semiheap`, `Subsemiheap`, `Subsemiheap.instCompleteLattice`, `Subsemiheap.closure`, `Subsemiheap.gi`, `Subsemiheap.map`, `Subsemiheap.comap`, `TernarHom.range`.
- `Semiheap.IsLeftBiunit`, `Semiheap.IsRightBiunit`, `Semiheap.IsBiunit`, `Heap`, `Heap.ext`, `Heap.isBiunit`, `Heap.isAbelian_iff`, `Heap.isAbelian_iff_swap_mid`, `Heap.isAbelian_iff_retract_comm`, `Heap.rev`, `Ternar.Rev.instHeap`, `Prod.instHeap`, `Pi.instHeap`, `Function.Injective.heap`, `Subsemiheap.instHeap`.
- `Int.subAddHeap`, `Int.dihedralHeap`, `Int.addSemiheap`, `Int.addOneSemiheap`, `Int.leftZeroSemiheap`.

**Literature-linked results**

- *theorem, exact match* — Foundational hierarchy of ternars, curried operations, reversal, products, morphisms/equivalences, semiheaps, abelianness, biunits, subsemiheap closure, and heaps. (185 declarations; Hollings & Lawson 2017; Prüfer 1924; Baer 1929; Brzeziński 2019)

**Sources**: [Hollings & Lawson 2017](https://doi.org/10.1007/978-3-319-63621-4), *Wagner’s Theory of Generalised Heaps*; [Cohn 1981](https://doi.org/10.1007/978-94-009-8399-1), *Universal Algebra*; [Prüfer 1924](https://doi.org/10.1007/bf01188079), *Theorie der Abelschen Gruppen*; [Baer 1929](https://doi.org/10.1515/crll.1929.160.199), *Zur Einführung des Scharbegriffs.*; [Brzeziński 2019](https://doi.org/10.1016/j.jpaa.2019.106258), *Trusses: Paragons, ideals and modules*


### Wagner's Embedding Theorem for Semiheaps and Heaps

`PaperLib.Algebra.Semiheap.Embedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semiheap/Embedding.lean) · 75 public theorems · 23 definitions · 986 lines

This module proves **Wagner's Embedding Theorem** constructively under standard Lean axioms: every semiheap embeds homomorphically into a semiheap possessing a biunit element (and hence into an involuted monoid), and every heap embeds into a group.

**Main declarations**

- `Semiheap.Word`, `Semiheap.Word.ofList`, `Semiheap.Word.toList`, `Semiheap.Word.of`, `Semiheap.Word.starLift`.
- `Semiheap.RedexRel`, `Semiheap.embedCon`, `Semiheap.UniversalInvMonoid`, `Semiheap.UniversalInvMonoid.mk`, `Semiheap.UniversalInvMonoid.lift`, `Semiheap.UniversalInvMonoid.isBiunit_one`, `Semiheap.toUniversalInvMonoid`, `Semiheap.toUniversalInvMonoidHom`.
- `Semiheap.evalAlt`, `Semiheap.altRuns`, `Semiheap.evalBlock`, `Semiheap.blockEval`, `Semiheap.blockEval_star`, `Semiheap.blockEval_eq_of_embedCon`, `Semiheap.toUniversalInvMonoid_injective`, `Semiheap.toUniversalInvMonoidHom_injective`.
- `Semiheap.exists_embedding_biunit`, `Semiheap.exists_embedding_starMonoid`, `Heap.exists_embedding_group`.

**Literature-linked results**

- *theorem, exact match* — Constructive proof of Wagner's embedding theorem via free involuted monoids, rewriting/redex congruence, biunit adjunction, and group embedding of heaps. (75 declarations; Hollings & Lawson 2017; Brzeziński 2019; Prüfer 1924)

**Sources**: [Hollings & Lawson 2017](https://doi.org/10.1007/978-3-319-63621-4), *Wagner’s Theory of Generalised Heaps*; [Cohn 1981](https://doi.org/10.1007/978-94-009-8399-1), *Universal Algebra*; [Brzeziński 2019](https://doi.org/10.1016/j.jpaa.2019.106258), *Trusses: Paragons, ideals and modules*; [Prüfer 1924](https://doi.org/10.1007/bf01188079), *Theorie der Abelschen Gruppen*


### Order-3 Hypermatrices as Ternary Algebras

`PaperLib.Algebra.Semiheap.Hypermatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semiheap/Hypermatrix.lean) · 105 public theorems · 19 definitions · 1,281 lines

This module develops order-3 hypermatrices `Hypermatrix 3 V R` as ternary algebras over a commutative semiring `R`. We establish multi-index bridges (`tripleIdx`, `tripleIdxEquiv`, `tripleEntry`), construct the four associative ternary hypermatrix products (`ternaryProd₁` through `ternaryProd₄`), lift them to bundled `TernaryAlgebra` wrappers (`HypermatrixLeftProd`, `HypermatrixLeftSwapProd`, `HypermatrixRightSwapProd`, `HypermatrixRightProd`) together with explicit `TernaryAlgEquiv` bridges to rectangular transpose matrices, and prove equivariance under the orthogonal group representation `orthogonalRep`.

**Main declarations**

- `Hypermatrix.tripleIdx`, `Hypermatrix.tripleIdxEquiv`, `Hypermatrix.sum_tripleIdx`, `Hypermatrix.tripleEntry`, `Hypermatrix.tripleExt`: 3-index constructors, summation bridge, and extensionality on `Hypermatrix 3 V R`.
- `Hypermatrix.ternaryProd₁`, `Hypermatrix.ternaryProd₂`, `Hypermatrix.ternaryProd₃`, `Hypermatrix.ternaryProd₄`: the four generalized-associative ternary contractions on order-3 hypermatrices, with generalized associativity and `R`-trilinearity lemmas.
- `Hypermatrix.HypermatrixLeftProd`, `Hypermatrix.HypermatrixLeftSwapProd`, `Hypermatrix.HypermatrixRightSwapProd`, `Hypermatrix.HypermatrixRightProd`: bundled `TernaryAlgebra` carriers and `TernaryAlgEquiv` isomorphisms onto `TransposeTernaryMatrix`.
- `Hypermatrix.orthogonalRep`, `Hypermatrix.orthogonalRep_ternaryProd₁`, `Hypermatrix.orthogonalRep_ternaryProd₂`, `Hypermatrix.orthogonalRep_ternaryProd₃`, `Hypermatrix.orthogonalRep_ternaryProd₄`: orthogonal group representation on `Hypermatrix 3 V R`, product equivariance, and induced `TernaryAlgEquiv` automorphisms with biunit transport.

**Literature-linked results**

- *theorem, exact match* — Order-3 hypermatrices Hypermatrix 3 V R, multi-index bridges, and the four canonical associative ternary hypermatrix products ternaryProd₁–ternaryProd₄ as bundled TernaryAlgebra wrappers. (105 declarations; Mesner & Bhattacharya 1990; Hollings & Lawson 2017)

**Sources**: [Hollings & Lawson 2017](https://doi.org/10.1007/978-3-319-63621-4), *Wagner’s Theory of Generalised Heaps*; [Cohn 1981](https://doi.org/10.1007/978-94-009-8399-1), *Universal Algebra*; [Mesner & Bhattacharya 1990](https://doi.org/10.1016/0097-3165(90)90068-8), *Association schemes on triples and a ternary algebra*


### Sharpness Counterexamples and Diagonal Biunits for Ternary Hypermatrix Products

`PaperLib.Algebra.Semiheap.HypermatrixBiunit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semiheap/HypermatrixBiunit.lean) · 12 public theorems · 4 definitions · 276 lines

This module establishes the pairwise distinctness of the four canonical ternary hypermatrix products `ternaryProd₁`–`ternaryProd₄`, constructs sharpness counterexamples (`diagramRev₁` and `hadamardTernaryProd`) showing that free-index order preservation and diagram representability are essential in `contractionDiagram_classification`, proves that the diagonal indicator hypermatrix `diagBiunit V R` is a one-sided biunit for each of the four canonical products, and proves that `HypermatrixLeftProd (Fin 2) R` over any nontrivial commutative ring `R` admits no right biunit.

**Main declarations**

- `Hypermatrix.ternaryProd_pairwise_distinct`: pairwise separation of `ternaryProd₁`, `ternaryProd₂`, `ternaryProd₃`, and `ternaryProd₄` over `Fin 2` and `ℚ`.
- `Hypermatrix.diagramRev₁`, `Hypermatrix.diagramRev₁_counterexample`: opposite-order contraction diagram `A_{njk} B_{nlm} C_{ilm}` satisfying generalized associativity while violating `PreservesFreeOrder`.
- `Hypermatrix.hadamardTernaryProd`, `Hypermatrix.hadamardTernaryProd_counterexample`: entrywise Hadamard ternary product satisfying generalized associativity without being representable by any 9-slot contraction diagram.
- `Hypermatrix.diagBiunit`, `Hypermatrix.HypermatrixLeftProd.isLeftBiunit_diagBiunit`, `Hypermatrix.HypermatrixLeftSwapProd.isLeftBiunit_diagBiunit`, `Hypermatrix.HypermatrixRightSwapProd.isRightBiunit_diagBiunit`, `Hypermatrix.HypermatrixRightProd.isRightBiunit_diagBiunit`: diagonal indicator hypermatrix and its one-sided biunit properties.
- `Hypermatrix.HypermatrixLeftProd.not_isRightBiunit_fin_two`: non-existence of right biunits in `HypermatrixLeftProd (Fin 2) R` over a nontrivial commutative ring `R`.

**Literature-linked results**

- *theorem, exact match* — Pairwise distinctness of the four canonical ternary hypermatrix products, sharpness counterexamples (diagramRev₁, hadamardTernaryProd), and diagonal left/right biunits. (12 declarations; Mesner & Bhattacharya 1990; Hollings & Lawson 2017)

**Sources**: [Hollings & Lawson 2017](https://doi.org/10.1007/978-3-319-63621-4), *Wagner’s Theory of Generalised Heaps*; [Cohn 1981](https://doi.org/10.1007/978-94-009-8399-1), *Universal Algebra*; [Mesner & Bhattacharya 1990](https://doi.org/10.1016/0097-3165(90)90068-8), *Association schemes on triples and a ternary algebra*


### Weak Associativity, Cancellation, Pointed Heaps, and Equivalence with Groups

`PaperLib.Algebra.Semiheap.Pointed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semiheap/Pointed.lean) · 66 public theorems · 28 definitions · 861 lines

Extends the foundational semiheap and heap hierarchy from `PaperLib.Algebra.Semiheap.Defs` and `PaperLib.Algebra.Semiheap.Basic` with:

- **Heap operation predicate and weak associativity (`Heap.IsHeapOp`)**: the three-axiom Prüfer–Baer characterization (`Heap.ofIsHeapOp`, `Heap.isHeapOp_iff_weakAssoc`), left and right cancellation laws (`Heap.br_cancel_left`, `Heap.br_cancel_right`), left and right translation bijections (`Heap.leftEquiv`, `Heap.rightEquiv`), the involutivity characterization of abelian heaps (`Heap.isAbelian_iff_involutive`), and the additive-group heap (`Heap.ofAddGroup`).
- **Pointed heaps and group bijection (`Heap.PointedHeap`)**: pointed heaps on groups and additive groups (`Heap.PointedHeap.ofGroup`, `Heap.PointedHeap.ofAddGroup`), the canonical bijection `Heap.groupEquivPointedHeap : Group H ≃ PointedHeap H` built via `Heap.pointedEquivGroup`, and its commutative restriction `Heap.commGroupEquivAbelianPointedHeap`.
- **Morphisms and concrete categories (`Heap.PointedHeapHom`, `Heap.HeapCat`, `Heap.PointedHeapCat`)**: basepoint-preserving ternar morphisms, identification with group homomorphisms (`Heap.isMonoidHom_iff_isPointedHeapHom`, `Heap.monoidHomEquivPointedHeapHom`), the concrete categories of heaps and pointed heaps, and the strict isomorphism of categories `Heap.PointedHeapCat.equivalenceGrpCat : PointedHeapCat.{u} ≌ GrpCat.{u}`.
- **Nontrivial separating witnesses**: `Heap.intSubAddHeap_involutive`, `Heap.permFin3_not_isAbelianHeap`, and `Heap.bool_not_isHeapOp`.

**Main declarations**

- All new declarations live in `namespace Heap`:
- `Heap.IsHeapOp`, `Heap.isHeapOp_def`, `Heap.isHeapOp_iff`, `Heap.isHeapOp`, `Heap.ofIsHeapOp`, `Heap.ofIsHeapOp_br`, `Heap.isHeapOp_iff_weakAssoc`.
- `Heap.br_cancel_left`, `Heap.br_cancel_right`, `Heap.leftEquiv`, `Heap.rightEquiv`, `Heap.isAbelian_iff_involutive`, `Heap.ofAddGroup`, `Heap.ofAddGroup_br`.
- `Heap.PointedHeap`, `Heap.PointedHeap.ext`, `Heap.PointedHeap.ofGroup`, `Heap.PointedHeap.ofAddGroup`, `Heap.groupEquivPointedHeap`, `Heap.isCommGroup_iff_isAbelianHeap`, `Heap.isCommGroup_iff_involutive_br`, `Heap.commGroupEquivAbelianPointedHeap`.
- `Heap.PointedHeapHom`, `Heap.isMonoidHom_iff_isPointedHeapHom`, `Heap.monoidHomEquivPointedHeapHom`, `Heap.HeapCat`, `Heap.PointedHeapCat`, `Heap.PointedHeapCat.forgetToHeapCat`, `Heap.PointedHeapCat.toGrpCat`, `Heap.PointedHeapCat.ofGrpCat`, `Heap.PointedHeapCat.toGrpCat_comp_ofGrpCat`, `Heap.PointedHeapCat.ofGrpCat_comp_toGrpCat`, `Heap.PointedHeapCat.equivalenceGrpCat`.
- `Heap.intSubAddHeap_involutive`, `Heap.permFin3_not_isAbelianHeap`, `Heap.bool_not_isHeapOp`.

**Literature-linked results**

- *theorem, exact match* — Three-axiom Prüfer–Baer characterization of heaps, weak associativity, cancellation laws, pointed heaps, and the categorical equivalence between PointedHeapCat and groups. (66 declarations; Prüfer 1924; Baer 1929; Hollings & Lawson 2017; Brzeziński 2019)

**Sources**: [Hollings & Lawson 2017](https://doi.org/10.1007/978-3-319-63621-4), *Wagner’s Theory of Generalised Heaps*; [Cohn 1981](https://doi.org/10.1007/978-94-009-8399-1), *Universal Algebra*; [Prüfer 1924](https://doi.org/10.1007/bf01188079), *Theorie der Abelschen Gruppen*; [Baer 1929](https://doi.org/10.1515/crll.1929.160.199), *Zur Einführung des Scharbegriffs.*; [Brzeziński 2019](https://doi.org/10.1016/j.jpaa.2019.106258), *Trusses: Paragons, ideals and modules*


### Mal'cev Characterization of Heaps, Sub-Heap Relations, and Quotient Heaps

`PaperLib.Algebra.Semiheap.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semiheap/Quotient.lean) · 50 public theorems · 14 definitions · 736 lines

This module develops the outer-associative Mal'cev characterization of heaps and the congruence and quotient theory of sub-heaps following Prüfer (1924) and Brzeziński, *J. Pure Appl. Algebra* 224 (2020), §2:

- **Mal'cev characterization of heaps (`Heap.ofAssocMalcev`, `Heap.exists_heap_iff_assoc_malcev`)**: any ternar `(H, ⁅-, -, -⁆)` satisfying outer ternary associativity `⁅v, w, ⁅x, y, z⁆⁆ = ⁅⁅v, w, x⁆, y, z⁆` together with the left and right Mal'cev identities `⁅x, x, y⁆ = y` and `⁅y, x, x⁆ = y` automatically satisfies Vagner's middle skew-associativity `⁅⁅a, b, c⁆, d, e⁆ = ⁅a, ⁅d, c, b⁆, e⁆` and hence forms a `Heap`.
- **Sub-heap equivalence relation (`Subsemiheap.rel`, `Subsemiheap.setoid`)**: for any sub-heap `B : Subsemiheap H` of a heap `H`, `B.rel a₁ a₂` (`∃ b ∈ B, ⁅a₁, a₂, b⁆ ∈ B`) is independent of the witness `b ∈ B` (`rel_iff_forall`), admits the coset factorization `a₂ = ⁅b', b, a₁⁆` (`rel_iff_exists_br_eq`), is symmetric and transitive on `H` and reflexive whenever `B` is nonempty (`setoid`), and recovers `B` as the equivalence class of every `b ∈ B` (`equivClass_eq_carrier`, `equivClass_right_eq_carrier`).
- **Normal sub-heaps (`Subsemiheap.IsNormal`)**: a sub-heap `B` is normal if `⁅x, b₁, ⁅b₂, x, b₁⁆⁆ ∈ B` for all `x : H` and `b₁, b₂ ∈ B`. Normality holds automatically in abelian heaps (`isNormal_of_isAbelian`, `instIsNormalOfIsAbelian`), pulls back along arbitrary ternar homomorphisms (`IsNormal.comap`), and is equivalent both to full ternary congruence of `B.rel` (`IsNormal.br_rel`, `isNormal_iff_br_rel`) and, for nonempty `B`, to right-coset factorization `a₂ = ⁅a₁, b', b⁆` (`IsNormal.rel_iff_exists_br_eq_right`, `isNormal_iff_rel_iff_exists_br_eq_right`).
- **Quotient heaps and universal property (`Subsemiheap.Quotient`)**: for any nonempty normal sub-heap `B`, `B.Quotient hB` inherits a canonical `Heap` structure (abelian when `H` is abelian) such that `Quotient.mkHom B hB : TernarHom H (B.Quotient hB)` is surjective and satisfies the universal property `Quotient.lift` / `Quotient.liftEquiv` for ternar homomorphisms constant on `B.rel` (equivalently, for heap codomains, constant on `B`; `Quotient.rel_imp_map_eq_iff`).
- **Concrete witnesses**: parity quotient of `Int.subAddHeap` by `Subsemiheap.intEvenSubheap`, normal translation sub-heap `Subsemiheap.dihedralTransSubheap` of the non-abelian dihedral heap `Int.dihedralHeap` with nontrivial quotient, and non-normal reflection sub-heap `Subsemiheap.dihedralReflSubheap` (`Subsemiheap.exists_not_isNormal`).

**Main declarations**

- `Heap.ofAssocMalcev`, `Heap.ofAssocMalcev_br`, `Heap.exists_heap_iff_assoc_malcev`.
- `Subsemiheap.rel`, `Subsemiheap.rel_def`, `Subsemiheap.rel_br_mem`, `Subsemiheap.rel_iff_forall`, `Subsemiheap.rel_iff_exists_br_eq`, `Subsemiheap.rel_refl`, `Subsemiheap.rel_symm`, `Subsemiheap.rel_trans`, `Subsemiheap.setoid`, `Subsemiheap.equivClass_eq_carrier`, `Subsemiheap.equivClass_right_eq_carrier`.
- `Subsemiheap.IsNormal`, `Subsemiheap.isNormal_of_isAbelian`, `Subsemiheap.instIsNormalOfIsAbelian`, `Subsemiheap.IsNormal.br_rel`, `Subsemiheap.isNormal_iff_br_rel`, `Subsemiheap.IsNormal.rel_iff_exists_br_eq_right`, `Subsemiheap.isNormal_iff_rel_iff_exists_br_eq_right`, `Subsemiheap.IsNormal.comap`.
- `Subsemiheap.Quotient`, `Subsemiheap.Quotient.mk`, `Subsemiheap.Quotient.instHeap`, `Subsemiheap.Quotient.instIsAbelian`, `Subsemiheap.Quotient.mk_br`, `Subsemiheap.Quotient.mkHom`, `Subsemiheap.Quotient.rel_imp_map_eq_iff`, `Subsemiheap.Quotient.lift`, `Subsemiheap.Quotient.liftEquiv`.
- `Subsemiheap.intEvenSubheap`, `Subsemiheap.dihedralTransSubheap`, `Subsemiheap.dihedralReflSubheap`, `Subsemiheap.exists_not_isNormal`.

**Literature-linked results**

- *theorem, exact match* — Outer-associative Mal'cev characterization of heaps, sub-heap equivalence relations, normal sub-heaps, and quotient heap constructions. (50 declarations; Brzeziński 2019; Brzeziński 2019; Prüfer 1924; Hollings & Lawson 2017)

**Sources**: [Hollings & Lawson 2017](https://doi.org/10.1007/978-3-319-63621-4), *Wagner’s Theory of Generalised Heaps*; [Cohn 1981](https://doi.org/10.1007/978-94-009-8399-1), *Universal Algebra*; [Brzeziński 2019](https://doi.org/10.1016/j.jpaa.2019.106258), *Trusses: Paragons, ideals and modules*; [Brzeziński 2019](https://doi.org/10.1090/tran/7705), *Trusses: Between braces and rings*; [Prüfer 1924](https://doi.org/10.1007/bf01188079), *Theorie der Abelschen Gruppen*


### Ternary Algebras over Semirings and Commutative Semirings

`PaperLib.Algebra.Semiheap.TernaryAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Semiheap/TernaryAlgebra.lean) · 98 public theorems · 20 definitions · 1,190 lines

This module develops linear ternary multiplicative structures (`TernaryAlgebra`), their zero, negation, subtraction, finite-sum, and scalar calculus, left/middle/right multiplication linear maps, biunit scaling theorems over commutative semirings and fields, bundled morphisms and isomorphisms (`TernaryAlgHom`, `TernaryAlgEquiv`), bundled subobjects (`SubternaryAlgebra`), and canonical realizations via commutative associative algebras (`AssocTernaryAlg`), star algebras over trivial-star scalars (`StarTernaryAlg`), and rectangular transpose matrices (`TransposeTernaryMatrix`) together with orthogonal biunit and non-biunit witnesses.

**Main declarations**

- `TernaryAlgebra`: `Prop` mixin asserting `R`-trilinearity over `[Semiheap A]`.
- `TernaryAlgebra.add_left`, `TernaryAlgebra.add_mid`, `TernaryAlgebra.add_right`, `TernaryAlgebra.smul_left`, `TernaryAlgebra.smul_mid`, `TernaryAlgebra.smul_right`, `TernaryAlgebra.zero_left`, `TernaryAlgebra.zero_mid`, `TernaryAlgebra.zero_right`, `TernaryAlgebra.neg_left`, `TernaryAlgebra.neg_mid`, `TernaryAlgebra.neg_right`, `TernaryAlgebra.sub_left`, `TernaryAlgebra.sub_mid`, `TernaryAlgebra.sub_right`, `TernaryAlgebra.sum_left`, `TernaryAlgebra.sum_mid`, `TernaryAlgebra.sum_right`, `TernaryAlgebra.br_smul_triple`: linearity, zero, negation, subtraction, finite-sum, and triple scalar laws.
- `TernaryAlgebra.brLeftLinearMap`, `TernaryAlgebra.brMidLinearMap`, `TernaryAlgebra.brRightLinearMap`: induced `R`-linear endomorphisms in each slot.
- `TernaryAlgebra.isRightBiunit_smul_of_br_self_eq_smul`, `TernaryAlgebra.isRightBiunit_smul_of_br_self_eq_smul_pow`, `TernaryAlgebra.isRightBiunit_smul_of_br_self_eq_smul_field`, `TernaryAlgebra.isRightBiunit_smul_of_br_self_eq_smul_div`, `TernaryAlgebra.isLeftBiunit_smul_of_br_self_eq_smul`, `TernaryAlgebra.isLeftBiunit_smul_of_br_self_eq_smul_pow`, `TernaryAlgebra.isLeftBiunit_smul_of_br_self_eq_smul_field`, `TernaryAlgebra.isLeftBiunit_smul_of_br_self_eq_smul_div`: biunit scaling theorems.
- `TernaryAlgHom`, `TernaryAlgEquiv`, `TernarMemClass`, `SubternaryAlgebra`: bundled morphisms, isomorphisms preserving biunits, and closed subobjects carrying an induced `TernaryAlgebra` structure.
- `AssocTernaryAlg`, `StarTernaryAlg`, `TransposeTernaryMatrix`, `TransposeTernaryMatrix.isRightBiunit_of_transpose_mul_eq_one`, `TransposeTernaryMatrix.isLeftBiunit_of_mul_transpose_eq_one`, `TransposeTernaryMatrix.isBiunit_iff`, `TransposeTernaryMatrix.exists_biunit_and_not_biunit`, `SubternaryAlgebra.exists_nontrivial_proper_subternaryAlgebra`, `TernaryAlgebra.exists_assoc_and_star_ternaryAlg_hom_witness`: canonical ternary algebra constructions, orthogonal matrix biunit criteria, and concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Linear ternary multiplicative structures TernaryAlgebra over semirings, trilinear calculus, biunit scaling, morphisms/equivalences, subternary algebras, and involutive/transpose-matrix ternary algebras. (98 declarations; Mesner & Bhattacharya 1990; Brzeziński 2019; Hollings & Lawson 2017)

**Sources**: [Hollings & Lawson 2017](https://doi.org/10.1007/978-3-319-63621-4), *Wagner’s Theory of Generalised Heaps*; [Cohn 1981](https://doi.org/10.1007/978-94-009-8399-1), *Universal Algebra*; [Mesner & Bhattacharya 1990](https://doi.org/10.1016/0097-3165(90)90068-8), *Association schemes on triples and a ternary algebra*; [Brzeziński 2019](https://doi.org/10.1016/j.jpaa.2019.106258), *Trusses: Paragons, ideals and modules*


