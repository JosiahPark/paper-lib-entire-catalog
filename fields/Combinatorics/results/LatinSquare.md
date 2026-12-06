# Latin Square

Area `PaperLib.Combinatorics.LatinSquare` of DeepMind's PaperLib: 45 modules, 1,947 public theorems, 499 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Asymptotics` | 28 | Asymptotics of Latin Square Enumeration |
| `Autotopy` | 86 | Autotopy Groups, Group-Based Latin Squares, Kotlar's Semidirect Product, and Complete Mappings |
| `Avoidance` | 110 | Avoidance, Principal Isotopes, Latin Cubes, and Sparse Restricted Completion |
| `Basic` | 127 | Latin Squares, Quasigroup Divisions, Isotopisms, and Parastrophy |
| `BitradeExistence` | 7 | Existence of Homogeneous Latin Bitrades |
| `ColumnLatin` | 134 | Column-Latin Squares, Columnwise Composition, and Transversal Representation Duality |
| `ColumnSwapTrade` | 47 | Column-Swap Row-Multiset Calculus and Group Row-Balancing Gadgets |
| `Completion` | 48 | Hall Latin-Rectangle Extension and Ryser's Completion Theorem |
| `CompletionGraph` | 95 | Residual Tripartite Graphs and the Triangle-Decomposition Correspondence |
| `Composition` | 49 | Row Composition, Mann's Orthogonality Criterion, Clause Equivalences, and Subsquare Uniqueness |
| `CriticalSet` | 77 | Defining Sets, Critical Sets, and Minimal Critical-Set Size for Latin Squares |
| `CriticalSetBounds` | 24 | Largest Critical-Set Sizes, Even-Order Defining-Set Bounds, and Nelder's Conjecture |
| `CriticalSetHierarchy` | 59 | Hierarchy of Strong, Semi-Strong, Near-Strong, Weak, and Totally Weak Critical Sets |
| `DefectElimination` | 1 | Iterative Defect Elimination on Prolonged Abelian Templates |
| `DoublyDiagonal` | 25 | Doubly Diagonalized Latin Squares and Gergely--Hilton's Existence Theorem |
| `Enumeration` | 38 | Exact Enumeration and Permanent Bounds for Latin Rectangles and Latin Squares |
| `EulerConjecture` | 6 | Tarry's Order-6 Theorem and the Bose--Shrikhande--Parker Disproof of Euler's Conjecture |
| `Hypercube/Basic` | 36 | Latin Hypercubes, $s$-ary Quasigroups, and Partial Hypercube Graph Codes |
| `Hypercube/EthierMullen` | 16 | The Ethier–Mullen MDS Equivalence for Mutually Orthogonal Latin Hypercubes |
| `Hypercube/Partial` | 15 | Partial Mutually Orthogonal Latin Hypercubes and Embedding-Distance Bridges |
| `IdempotentMols` | 44 | Idempotent MOLS and MacNeish Lower Bounds |
| `Interchange` | 66 | Latin Interchanges, Parastrophy of Partial Latin Squares, and Largest Critical Sets |
| `IsotopeBalance` | 25 | Extremal Isotopism Violation Balancing and Pullback Reduction |
| `LatinTrade` | 84 | Latin Trades, Intercalate Blocks, and Circulant Base Rows |
| `MolsCompletion` | 18 | MOLS Completion at Deficiency One and Deficiency Two (Shrikhande's Theorem) |
| `MolsExistence` | 14 | Cyclic Linear Starters and the Bose--Shrikhande--Parker Theorem |
| `Order4` | 53 | Reduced Squares, Transversal Separation, and Isotopy Classification of Order-4 Latin Squares |
| `Order5` | 23 | Isotopy Invariants and Complete Isotopy Classification of Order-5 Latin Squares |
| `Order6` | 9 | Isotopy Classification of Order-6 Latin Squares |
| `OrthogonalArray` | 99 | Orthogonal Arrays, Autotopy Groups, MOLS Equivalences, and the MacNeish–Mann Bound |
| `Orthogonality` | 54 | Transversals, the Additive Group Delta-Lemma, and Mutually Orthogonal Latin Squares |
| `Orthomorphism` | 16 | `3`-Orthomorphism Triples, Cyclic Lifting, and Odd-Order `(3, k, k + 1)` Trades |
| `ProlongedTemplate` | 24 | Additive Group Orthomorphisms, Multi-Transversal Prolongation, and Binary-Prime Templates |
| `ProtectedRowSwap` | 18 | Local Column Cycles and Protected Routed Two-Row Exchanges |
| `Quantum/Basic` | 61 | Quantum Latin Squares, Isotopism, Classicality, and Orthogonality |
| `Quantum/Sudoku` | 91 | Family Isotopisms, Quantum Sudoku Rules, and MOQLS Bounds |
| `RestrictedCompletion` | 8 | Andrén–Casselgren–Markström Sparse Restricted Completion Theorem and Consequences |
| `RoutedDiffSym` | 4 | Intra-Coset Cross-Symbol-Coset Prolonged Swap Routing |
| `RoutedRowBalance` | 2 | Cross-Row-Coset Prolonged Swap Routing and Unified Two-Row Router |
| `RoutedSameCoset` | 30 | Slice Load Invariants and Intra-Coset Same-Symbol Routing |
| `ShaoWei` | 41 | The Shao–Wei Permanent Formula and Row-Set Enumeration of Latin Squares |
| `SingleCellRepair` | 10 | Single-Cell Reassignment on Prolonged Abelian Templates |
| `Subsquare` | 45 | Subsquares, Intercalate Counts, Prolongation, and Paratopy of Latin Squares |
| `TriangleDecomposition` | 74 | Tripartite Graphs, Partite Minimum Degree, and Triangle Decompositions |
| `TruncatedTransversal` | 6 | Truncated Transversal Design Constructions for MOLS |

### Asymptotics of Latin Square Enumeration

`PaperLib.Combinatorics.LatinSquare.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Asymptotics.lean) · 28 public theorems · 6 definitions · 814 lines

This module develops the row-by-row enumeration theory and van Lint–Wilson asymptotic formula `L(n)^{1 / n^2} ~ e^{-2} * n` (`n → ∞`) for finite Latin squares inside `namespace LatinSquare`, combining the bipartite row-extension graph with the Egorychev–Falikman / van der Waerden permanent lower bound and the Brégman–Minc perfect-matching upper bound from `PaperLib.Combinatorics.MatchingEnumeration.RegularMatching`:

1. **Latin rectangle and square counts (`LatinSquare.rectangleCount`, `LatinSquare.count`)**: cardinalities of `r × n` Latin rectangles and bundled `LatinSquare (Fin n)`, exact equivalences `LatinSquare.equivSubtype` and `LatinSquare.count_eq_rectangleCount`, positivity for `r ≤ n`, and exact base cases (`r = 0`, `r = 1`, and `n = 0, 1, 2`).
2. **Bipartite row-extension graph (`LatinSquare.extensionGraph`)**: the `(n - r)`-regular balanced bipartite graph on `Fin n ⊕ Fin n` encoding valid symbols for row `r + 1`, bijection between single-row extension fibers and perfect matchings (`LatinSquare.card_extension_fiber_eq_perfectMatchingCount`), one-step recurrence bounds, and telescoping product bounds `LatinSquare.prod_minBipartitePerfectMatchings_le_count` and `LatinSquare.count_le_prod_maxBipartitePerfectMatchings`.
3. **Explicit finite bounds and main asymptotic (`LatinSquare.exp_neg_two_mul_pow_le_count`, `LatinSquare.count_le_rpow_harmonic_mul`, `LatinSquare.count_rpow_isEquivalent`)**: explicit bounds `(e^{-2} n)^{n^2} ≤ L(n) ≤ (e √n)^{n(1 + H_n)} (e^{-2} n)^{n^2}` for `n ≥ 1`, and the asymptotic equivalence `L(n)^{1 / n^2} ~ e^{-2} n` as `n → ∞`.

**Main declarations**

- `LatinSquare.rectangleCount`, `LatinSquare.rectangleCount_def`, `LatinSquare.rectangleCount_zero_left`, `LatinSquare.rectangleCount_one_left`, `LatinSquare.rectangleCount_pos`: enumeration of `r × n` Latin rectangles.
- `LatinSquare.equivSubtype`, `LatinSquare.instFinite`, `LatinSquare.count`, `LatinSquare.count_def`, `LatinSquare.count_eq_rectangleCount`, `LatinSquare.count_pos`, `LatinSquare.count_zero`, `LatinSquare.count_one`, `LatinSquare.count_two`: enumeration and base cases for `LatinSquare (Fin n)`.
- `LatinSquare.extensionGraph`, `LatinSquare.isBipartiteWith_extensionGraph`, `LatinSquare.isRegularOfDegree_extensionGraph`, `LatinSquare.card_extension_fiber_eq_perfectMatchingCount`, `LatinSquare.rectangleCount_mul_minBipartitePerfectMatchings_le`, `LatinSquare.rectangleCount_le_mul_maxBipartitePerfectMatchings`, `LatinSquare.prod_minBipartitePerfectMatchings_le_count`, `LatinSquare.count_le_prod_maxBipartitePerfectMatchings`: bipartite extension graph and matching product bounds.
- `LatinSquare.exp_neg_two_mul_pow_le_count`, `LatinSquare.count_le_rpow_harmonic_mul`, `LatinSquare.count_rpow_isEquivalent`: explicit finite exponential bounds and the asymptotic formula `L(n)^{1 / n^2} ~ e^{-2} n`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Row-extension graph enumeration, permanent bounds, and the van Lint-Wilson asymptotic formula for Latin squares. (28 declarations; Egorychev 1981; Falikman 1981; Minc 1963; McKay & Wanless 2005)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Egorychev 1981](https://doi.org/10.1016/0001-8708(81)90044-x), *The solution of van der Waerden's problem for permanents*; [Falikman 1981](https://doi.org/10.1007/bf01163285), *Proof of the van der Waerden conjecture regarding the permanent of a doubly stochastic matrix*; [Minc 1963](https://doi.org/10.1090/s0002-9904-1963-11031-9), *Upper bounds for permanents of (0, 1)-matrices*; [McKay & Wanless 2005](https://doi.org/10.1007/s00026-005-0261-7), *On the Number of Latin Squares*


### Autotopy Groups, Group-Based Latin Squares, Kotlar's Semidirect Product, and Complete Mappings

`PaperLib.Combinatorics.LatinSquare.Autotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Autotopy.lean) · 86 public theorems · 16 definitions · 921 lines

This module develops the symmetry, loop-isotopy, and group-orthogonality theory of bundled Latin squares on arbitrary (finite or infinite) carriers:

1. **Autotopy groups and reduced-square stabilizers (`LatinSquare.Autotopy`, `LatinSquare.Autotopy.rowColHom`, `LatinSquare.Isotopism.autotopyMulEquiv`, `LatinSquare.reducedAutSubgroup`, `LatinSquare.IsReducedAt.stabilizerMulEquiv`, `LatinSquare.IsReducedAt.stabilizerEquiv`)**: the group `Autotopy L` of self-isotopisms under function composition matching `Equiv.Perm α`, homomorphic projections to row/column/symbol permutations, injectivity of `(rowEquiv, colEquiv)` and finiteness on finite carriers, the left `MulAction` on `α × α`, conjugation transport along isotopisms, and the isomorphism between the `(e, e)`-stabilizer of a square reduced at `e` and the subgroup of `e`-fixing automorphisms of `(α, L)`.
2. **Group-based Latin squares and Albert's loop-isotopy theorem (`LatinSquare.IsGroupBased`, `LatinSquare.IsGroupBased.of_isotopic_mul`, `LatinSquare.isGroupBased_mul`, `LatinSquare.isGroupBased_add`, `LatinSquare.Isotopic.isGroupBased_iff`, `LatinSquare.IsGroupBased.prod`, `LatinSquare.isGroupBased_iff_assoc_of_isReducedAt`, `LatinSquare.not_isGroupBased_of_isReducedAt`)**: Latin squares isotopic to group Cayley tables, universe-polymorphic pullback along symbol bijections, closure under isotopy and direct products, and Albert's theorem that a Latin square reduced at `e` is group-based if and only if `L` is associative.
3. **Kotlar's semidirect-product theorem for group Cayley tables (`LatinSquare.mulAutDiagAction`, `LatinSquare.autotopyMulEquivSemidirectProduct`)**: explicit group isomorphism `((G × G) ⋊[mulAutDiagAction G] MulAut G) ≃* Autotopy (LatinSquare.mul G)` sending `⟨(a, b), φ⟩` to `(x ↦ a * φ x, y ↦ φ y * b⁻¹, z ↦ a * φ z * b⁻¹)` with inverse `τ ↦ ⟨(τ.rowEquiv 1, (τ.colEquiv 1)⁻¹), x ↦ (τ.rowEquiv 1)⁻¹ * τ.rowEquiv x⟩`.
4. **Complete mappings and Evans' orthogonal-mate equivalence (`LatinSquare.isTransversal_mul_iff`, `LatinSquare.hasTransversal_mul_iff`, `LatinSquare.completeMappingMate`, `LatinSquare.orthogonal_mul_completeMappingMate`, `LatinSquare.exists_orthogonal_mul_iff_hasCompleteMapping`, `LatinSquare.exists_orthogonal_iff_hasCompleteMapping_of_isotopic_mul`, `LatinSquare.not_exists_orthogonal_mul_perm_finThree`)**: exact equivalence between orthogonal mates of `LatinSquare.mul G` (or any square isotopic to it) and complete mappings on `G`, plus absence of orthogonal mates for the non-abelian Cayley square of `Equiv.Perm (Fin 3)`.
5. **Order-`5` separation and benchmark witnesses (`LatinSquare.isGroupBased_order5Rep_zero`, `LatinSquare.not_isGroupBased_order5Rep_one`, `LatinSquare.exists_orthogonal_order5Rep_zero`)**: separation of the two canonical order-`5` isotopy classes by `IsGroupBased`, and existence of an orthogonal mate for `order5Rep 0`.

**Main declarations**

- `LatinSquare.Autotopy`, `LatinSquare.Autotopy.ext_row_col`, `LatinSquare.Autotopy.rowEquivHom`, `LatinSquare.Autotopy.colEquivHom`, `LatinSquare.Autotopy.symEquivHom`, `LatinSquare.Autotopy.rowColHom`, `LatinSquare.Autotopy.rowColHom_injective`: autotopy group, permutation homomorphisms, and `(rowEquiv, colEquiv)` faithfulness.
- `LatinSquare.Isotopism.autotopyMulEquiv`, `LatinSquare.reducedAutSubgroup`, `LatinSquare.IsReducedAt.stabilizerMulEquiv`, `LatinSquare.IsReducedAt.stabilizerEquiv`: conjugation of autotopy groups along isotopisms and reduced-square `(e, e)`-stabilizer characterization.
- `LatinSquare.IsGroupBased`, `LatinSquare.IsGroupBased.of_isotopic_mul`, `LatinSquare.isGroupBased_mul`, `LatinSquare.isGroupBased_add`, `LatinSquare.Isotopic.isGroupBased_iff`, `LatinSquare.IsGroupBased.prod`, `LatinSquare.isGroupBased_iff_assoc_of_isReducedAt`, `LatinSquare.not_isGroupBased_of_isReducedAt`: group-based Latin squares and Albert's associative loop-isotopy theorem.
- `LatinSquare.mulAutDiagAction`, `LatinSquare.autotopyMulEquivSemidirectProduct`: Kotlar's semidirect-product description of `Autotopy (LatinSquare.mul G)`.
- `LatinSquare.isTransversal_mul_iff`, `LatinSquare.hasTransversal_mul_iff`, `LatinSquare.completeMappingMate`, `LatinSquare.orthogonal_mul_completeMappingMate`, `LatinSquare.exists_orthogonal_mul_iff_hasCompleteMapping`, `LatinSquare.exists_orthogonal_iff_hasCompleteMapping_of_isotopic_mul`, `LatinSquare.not_exists_orthogonal_mul_perm_finThree`: complete mappings and Evans' orthogonal mate equivalence.
- `LatinSquare.isGroupBased_order5Rep_zero`, `LatinSquare.not_isGroupBased_order5Rep_one`, `LatinSquare.exists_orthogonal_order5Rep_zero`: nontrivial order-`5` benchmark witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Autotopy groups, Albert loop-isotopy, group-based Latin squares, and complete mappings. (86 declarations; Albert 1943; Kotlar 2014; Kotlar 2012; Hall & Paige 1955)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Albert 1943](https://doi.org/10.1090/s0002-9947-1943-0009962-7), *Quasigroups. I*; [Kotlar 2014](https://doi.org/10.1016/j.disc.2014.05.004), *Computing the autotopy group of a Latin square by cycle structure*; [Kotlar 2012](https://doi.org/10.37236/2538), *Parity Types, Cycle Structures and Autotopisms of Latin Squares*; [Hall & Paige 1955](https://doi.org/10.2140/pjm.1955.5.541), *Complete mappings of finite groups*


### Avoidance, Principal Isotopes, Latin Cubes, and Sparse Restricted Completion

`PaperLib.Combinatorics.LatinSquare.Avoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Avoidance.lean) · 110 public theorems · 28 definitions · 1,364 lines

Flags: states conjecture(s)

This module develops avoidance and restricted completion infrastructure for partial Latin squares, bundled `LatinSquare`s, forbidden-symbol list arrays, principal isotopes, and bundled `LatinCube`s:

1. **Avoidance (`PartialAvoids`, `LatinSquare.AvoidsPartial`, `LatinSquare.Avoids`, `LatinSquare.AvoidsArray`)**: cellwise disagreement predicates and equivalences across partial arrays, Latin squares, and `Finset`-valued forbidden-symbol arrays.
2. **Principal isotopisms, coordinate swap, and small-order avoidance (`LatinSquare.Isotopism.IsPrincipal`, `LatinSquare.PrincipallyIsotopic`, `LatinSquare.principalIsotope`, `partialSwapColSym`, `LatinCube`)**: equivalence-relation properties of principal isotopy, parastrophic column--symbol coordinate-swap duality, cyclic derangement self-avoidance, single principal-isotopy class for orders `n ≤ 3`, and Latin cubes.
3. **Sparsity parameters and Cambie--Wanless conjectures (`arrayRowSymCount`, `arrayColSymCount`, `IsSparsePartialLatinSquare`, `IsSparseForbiddenArray`, `IsBoundedForbiddenArray`, `IsCompatiblePartialArray`, `CambieWanlessPrincipalIsotopeConjecture`, `CambieWanlessSparseListIsotopeConjecture`)**: sparsity and boundedness predicates together with the open isotope-avoidance conjectures of Cambie and Wanless (2026) and their `(t + 1)`-layer cuboid stacking consequence.
4. **Base cases and sharpness obstructions (`exists_completion_avoidsArray_of_lt_one`, `not_exists_restricted_completion_without_symFilledCount`, `not_exists_isotopic_elemAbelianTwo_extends_and_avoidsArray`)**: unconditional `< 1` threshold completion, necessity of symbol sparsity in restricted completion, and the `3`-cell / `1`-list isotopy-class obstruction on elementary abelian `2`-groups `(Fin k → ZMod 2)` and `Fin (2 ^ k)`.

**Main declarations**

- `PartialAvoids`, `LatinSquare.AvoidsPartial`, `LatinSquare.Avoids`, `LatinSquare.AvoidsArray`
- `LatinSquare.congr`, `LatinSquare.Isotopism.IsPrincipal`, `LatinSquare.PrincipallyIsotopic`, `LatinSquare.principalIsotope`
- `partialSwapColSym`, `IsPartialLatinSquare.partialSwapColSym`, `IsPartialLatinSquare.partialSwapColSym_partialSwapColSym`, `IsPartialLatinSquare.exists_principalIsotope_avoidsPartial_iff`
- `LatinSquare.avoids_principalIsotope_of_forall_ne`, `LatinSquare.exists_isCycle_avoids_principalIsotope`, `LatinSquare.principallyIsotopic_of_le_three`, `LatinSquare.exists_principalIsotope_avoids_of_le_three`
- `LatinCube`, `LatinCube.layer`, `LatinCube.avoids_layer_of_ne`, `LatinCube.ofLayers`, `LatinCube.add`
- `arrayRowSymCount`, `arrayColSymCount`, `IsSparsePartialLatinSquare`, `IsSparseForbiddenArray`, `IsBoundedForbiddenArray`, `IsCompatiblePartialArray`, `CambieWanlessPrincipalIsotopeConjecture`, `CambieWanlessSparseListIsotopeConjecture`, `CambieWanlessSparseListIsotopeConjecture.exists_layers_principallyIsotopic`
- `exists_completion_avoidsArray_of_lt_one`, `not_exists_restricted_completion_without_symFilledCount`, `elemAbelianTwoObstructionPartial`, `elemAbelianTwoObstructionArray`, `not_exists_isotopic_elemAbelianTwo_extends_and_avoidsArray`, `not_exists_isotopic_finTwoPow_extends_and_avoidsArray`

**Literature-linked results**

- *conjecture, close match* — Open conjecture on avoiding an arbitrary Latin square by a principal isotope of an arbitrary Latin square of the same order. (1 declaration; Andrén, Casselgren & Markström 2019; Cutler & Öhman 2006; Andrén, Casselgren & Öhman 2012)
- *conjecture, close match* — Open conjecture on avoiding sparse forbidden-symbol list arrays via a principal isotope. (1 declaration; Andrén, Casselgren & Markström 2019; Cutler & Öhman 2006; Andrén, Casselgren & Öhman 2012)
- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Latin-square avoidance, principal isotopes, Latin cubes, and sparse restricted completion parameters. (110 declarations; Cutler & Öhman 2006; Andrén, Casselgren & Öhman 2012; Andrén, Casselgren & Markström 2019; Bryant & Schneider 1966)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Cutler & Öhman 2006](https://doi.org/10.37236/1073), *Latin Squares with Forbidden Entries*; [Andrén, Casselgren & Öhman 2012](https://doi.org/10.1017/s0963548312000570), *Avoiding Arrays of Odd Order by Latin Squares*; [Andrén, Casselgren & Markström 2019](https://doi.org/10.1017/s096354831800055x), *Restricted completion of sparse partial Latin squares*; [Bryant & Schneider 1966](https://doi.org/10.4153/cjm-1966-016-8), *Principal Loop-Isotopes of Quasigroups*


### Latin Squares, Quasigroup Divisions, Isotopisms, and Parastrophy

`PaperLib.Combinatorics.LatinSquare.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Basic.lean) · 127 public theorems · 33 definitions · 1,021 lines

Foundational algebra and combinatorics of Latin rectangles, partial Latin squares, and bundled Latin squares on arbitrary and finite carriers: unbundled array predicates (`IsLatinRectangle`, `IsLatinSquare`, `IsPartialLatinSquare`, `PartialRefines`, `PartialExtends`), bundled `LatinSquare α` with quasigroup divisions (`ldiv`, `rdiv`) and normalization (`IsReducedAt`), finite criteria, group and product squares (`mul`, `add`, `sub`, `prod`), isotopisms and explicit reduction (`Isotopism`, `Isotopic`, `reduceAt`, `divReduceAt`), strength-`2` orthogonal arrays (`tripleSet`, `IsOrthogonalArray3`, `equivOrthogonalArray3`), and the `Equiv.Perm (Fin 3)` parastrophy action (`parastrophy`, `instMulActionPermFinThree`).

**Main declarations**

- `IsLatinRectangle`, `IsLatinSquare`, `IsPartialLatinSquare`, `PartialRefines`, `PartialExtends`, `isLatinSquare_iff_of_equiv`: unbundled Latin rectangles, squares, and partial extensions.
- `LatinSquare`, `LatinSquare.rowEquiv`, `LatinSquare.colEquiv`, `LatinSquare.ldiv`, `LatinSquare.rdiv`, `LatinSquare.IsReducedAt`, `LatinSquare.isLatinSquare_iff_isLatinRectangle`, `LatinSquare.isLatinSquare_iff_surjective`, `LatinSquare.ofIsLatinRectangle`.
- `LatinSquare.mul`, `LatinSquare.add`, `LatinSquare.sub`, `LatinSquare.prod`, `LatinSquare.ldiv_mul`, `LatinSquare.rdiv_mul`, `LatinSquare.isReducedAt_prod_iff`, `LatinSquare.transpose_add`: group and product constructions with division and reduction laws.
- `LatinSquare.Isotopism`, `LatinSquare.Isotopic`, `LatinSquare.isotopic_equivalence`, `LatinSquare.isotopicMap`, `LatinSquare.reduceAt`, `LatinSquare.divReduceAt`, `LatinSquare.exists_isotopic_isReducedAt`, `LatinSquare.transpose`.
- `LatinSquare.tripleSet`, `LatinSquare.IsOrthogonalArray3`, `LatinSquare.ofOrthogonalArray3`, `LatinSquare.equivOrthogonalArray3`, `LatinSquare.isLatinSquare_iff_isOrthogonalArray3`, `LatinSquare.parastrophy`, `LatinSquare.instMulActionPermFinThree`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Foundational Latin squares, quasigroup divisions, isotopisms, orthogonal triples, and parastrophy. (127 declarations; Hall 1945; Albert 1943; Bruck 1944)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Hall 1945](https://doi.org/10.1090/s0002-9904-1945-08361-x), *An existence theorem for latin squares*; [Albert 1943](https://doi.org/10.1090/s0002-9947-1943-0009962-7), *Quasigroups. I*; [Bruck 1944](https://doi.org/10.1090/s0002-9947-1944-0009963-x), *Some Results in the Theory of Quasigroups*


### Existence of Homogeneous Latin Bitrades

`PaperLib.Combinatorics.LatinSquare.BitradeExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/BitradeExistence.lean) · 7 public theorems · 2 definitions · 754 lines

Constructive existence classification for `(2, k, m)` homogeneous Latin bitrades inside `namespace LatinTrade` under standard Lean axioms:

1. **Permutation base-row and doubling (`LatinTrade.existsHomogeneousLatinTrade_two_of_perm`, `LatinTrade.existsHomogeneousLatinTrade_two_double`)**: circulant bitrades from a fixed-point-free permutation with injective `a l + a (π l)`, and `(2, k, q) → (2, 2k, 2q)` doubling.
2. **Classification (`LatinTrade.existsHomogeneousLatinTrade_two_of_le`, `LatinTrade.existsHomogeneousLatinTrade_two_two_of_even`)**: existence of `(2, k, m)` bitrades for all `3 ≤ k ≤ m` and of `(2, 2, m)` bitrades for all even `m ≥ 2`.
3. **Witnesses (`LatinTrade.existsHomogeneousLatinTrade_two_six_eight`, `LatinTrade.existsHomogeneousLatinTrade_two_two_four`, `LatinTrade.not_existsHomogeneousLatinTrade_two_two_three`)**: positive witnesses and the odd parity obstruction at `(2, 2, 3)`.

**Public declarations** (extracted from source; the module docstring lists none)

`existsHomogeneousLatinTrade_two_of_perm`, `existsHomogeneousLatinTrade_two_double`, `existsHomogeneousLatinTrade_two_of_le`, `existsHomogeneousLatinTrade_two_two_of_even`, `existsHomogeneousLatinTrade_two_six_eight`, `existsHomogeneousLatinTrade_two_two_four`, `not_existsHomogeneousLatinTrade_two_two_three`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Constructive existence classification for 2-way homogeneous Latin bitrades. (7 declarations; Cavenagh 2008; Cavenagh, Donovan & Yazıcı 2006; Cavenagh, Donovan & Drápal 2005)

**Sources**: [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Cavenagh 2008](https://doi.org/10.2478/s12175-008-0103-2), *The theory and application of latin bitrades: A survey*; [Cavenagh, Donovan & Yazıcı 2006](https://doi.org/10.1016/j.disc.2006.05.006), *Minimal homogeneous latin trades*; [Cavenagh, Donovan & Drápal 2005](https://doi.org/10.1016/j.disc.2005.04.021), *3-Homogeneous latin trades*


### Column-Latin Squares, Columnwise Composition, and Transversal Representation Duality

`PaperLib.Combinatorics.LatinSquare.ColumnLatin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/ColumnLatin.lean) · 134 public theorems · 20 definitions · 943 lines

Algebraic and combinatorial theory of column-Latin squares, row-Latin squares, columnwise composition, orthogonality, and transversal representation pairs (TRPs) over an arbitrary carrier `α : Type*`, with finite-carrier criteria under `[Finite α]` and sharpness counterexamples on `ℤ` and `Fin 3`:

1. Unbundled (`IsColLatinSquare`, `IsRowLatinSquare`) and bundled (`ColLatinSquare`) column-Latin squares, equivalence `equivColPerm : ColLatinSquare α ≃ (α → Equiv.Perm α)`, and the embedding `LatinSquare.toColLatinSquare` characterized by `ColLatinSquare.IsLatin`.
2. Group structure `ColLatinSquare.instGroup` under `(F * G) i j = F (G i j) j` with identity `1 i j = i` and column inverse `F⁻¹`, isomorphism `mulEquivColPerm`, identification of `(L.toColLatinSquare)⁻¹` with `L.rdiv` and `(0 2)`-parastrophy, and `C⁻¹.IsLatin ↔ C.IsLatin`.
3. Orthogonality (`Orthogonal`, `AreMutuallyOrthogonal`) and TRPs (`IsTransversalRepRow`, `IsTRP`, `AreMutualTRP`), four-quantifier column-equality (`orthogonal_iff_col_eq`), unique-column solvability (`isTRP_iff_existsUnique_col`), and the transpose-transversal bridge.
4. Right-multiplication invariance of orthogonality, Mann's criterion `C.Orthogonal F ↔ (F * C⁻¹).IsLatin`, left-multiplication invariance of `IsTRP`, dual factorization `C.IsTRP F ↔ (C⁻¹ * F).IsLatin` under `[Finite α]` (with `ℤ` counterexample), and rooted family transformations (`toMutualTRPFamily`, `toMutuallyOrthogonalFamily`) with exact `∀ t ≠ i₀, (C t).IsLatin` characterizations and `Fin 3` counterexamples.

**Main declarations**

- `LatinSquare.IsColLatinSquare`, `LatinSquare.IsRowLatinSquare`, `LatinSquare.ColLatinSquare`, `LatinSquare.ColLatinSquare.equivColPerm`, `LatinSquare.toColLatinSquare`, `LatinSquare.ColLatinSquare.IsLatin`, `LatinSquare.ColLatinSquare.instGroup`, `LatinSquare.ColLatinSquare.mulEquivColPerm`, `LatinSquare.ColLatinSquare.inv_toColLatinSquare`, `LatinSquare.ColLatinSquare.isLatin_inv_iff`.
- `LatinSquare.ColLatinSquare.IsTRP`, `LatinSquare.ColLatinSquare.AreMutualTRP`, `LatinSquare.ColLatinSquare.Orthogonal`, `LatinSquare.ColLatinSquare.AreMutuallyOrthogonal`, `LatinSquare.ColLatinSquare.orthogonal_iff_exists_isLatin_mul`, `LatinSquare.ColLatinSquare.isTRP_iff_exists_isLatin_mul`, `LatinSquare.ColLatinSquare.toMutualTRPFamily`, `LatinSquare.ColLatinSquare.toMutuallyOrthogonalFamily`, `LatinSquare.ColLatinSquare.finThreeSharpnessPair_counterexample`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Column-Latin squares, columnwise permutation composition, Mann orthogonality criterion, and transversal duality. (134 declarations; Mann 1942; Hall & Paige 1955)

**Sources**: [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Mann 1942](https://doi.org/10.1214/aoms/1177731539), *The Construction of Orthogonal Latin Squares*; [Hall & Paige 1955](https://doi.org/10.2140/pjm.1955.5.541), *Complete mappings of finite groups*


### Column-Swap Row-Multiset Calculus and Group Row-Balancing Gadgets

`PaperLib.Combinatorics.LatinSquare.ColumnSwapTrade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/ColumnSwapTrade.lean) · 47 public theorems · 11 definitions · 1,179 lines

This module develops the column-transposition calculus on finite arrays `M : α → α → α` and constructs four deterministic local row-balancing gadgets inside the clean `G × G` subgrid of a prolonged `(ZMod m × (Fin D → ZMod 2)) ⊕ Fin t` array:

1. **Column-swap calculus and row-multiset balance (`LatinSquare.colSwap`, `LatinSquare.rowMultiset`, `LatinSquare.applyColSwaps`, `LatinSquare.colSwapCells`, `LatinSquare.latinSquareOfRowMultisetEq`, `LatinSquare.ValidColSwapList`)**: exchanging two entries in a single column preserves column bijectivity identically and shifts row multisets by `rowMultiset (colSwap M c r₁ r₂) r₁ + {M r₁ c} = rowMultiset M r₁ + {M r₂ c}`; returning every row multiset to that of a reference `LatinSquare α` reconstructs a bundled `LatinSquare α`, and `ValidColSwapList` composes transitively across intermediate symbols (`trans_sym`) and intermediate rows (`trans_row`).
2. **Deterministic group row-balancing gadgets (`LatinSquare.IsCleanAddCell`, `LatinSquare.exists_singleStep_colSwap`, `LatinSquare.exists_xorFiveCell_colSwap`, `LatinSquare.exists_chainThreeByM_colSwap`, `LatinSquare.exists_cosetStepChain_colSwap`)**: inside clean `G × G` where `G = ZMod m × (Fin D → ZMod 2)`, explicit `1`-swap, `5`-cell XOR, `3 × m` alternating-chain, and cross-coset stepping gadgets realize `ValidColSwapList` under explicit cell-cleanliness and `A`-avoidance hypotheses.

**Main declarations**

- `LatinSquare.colSwap`, `LatinSquare.rowMultiset`, `LatinSquare.applyColSwaps`, `LatinSquare.colSwapCells`, `LatinSquare.latinSquareOfRowMultisetEq`: column swaps, row multisets, and bundled Latin square reconstruction.
- `LatinSquare.ValidColSwapList`, `LatinSquare.ValidColSwapList.nil`, `LatinSquare.ValidColSwapList.symm`, `LatinSquare.ValidColSwapList.mono`, `LatinSquare.ValidColSwapList.single`, `LatinSquare.ValidColSwapList.trans_sym`, `LatinSquare.ValidColSwapList.trans_sym_left`, `LatinSquare.ValidColSwapList.trans_row`, `LatinSquare.ValidColSwapList.trans_row_left`: two-row symbol-exchange specification and composition.
- `LatinSquare.IsCleanAddCell`, `LatinSquare.chainCol`, `LatinSquare.cosetStepCount`, `LatinSquare.cosetStepRow`, `LatinSquare.exists_singleStep_colSwap`, `LatinSquare.exists_xorFiveCell_colSwap`, `LatinSquare.exists_chainTail_colSwap`, `LatinSquare.exists_chainThreeByM_colSwap`, `LatinSquare.exists_cosetStepChain_colSwap`: deterministic group row-balancing gadgets.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Column-swap row-multiset calculus and local row-balancing gadgets for sparse restricted Latin completion. (47 declarations; Andrén, Casselgren & Markström 2019; Andrén, Casselgren & Öhman 2012; Chetwynd & Rhodes 1997)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Andrén, Casselgren & Markström 2019](https://doi.org/10.1017/s096354831800055x), *Restricted completion of sparse partial Latin squares*; [Andrén, Casselgren & Öhman 2012](https://doi.org/10.1017/s0963548312000570), *Avoiding Arrays of Odd Order by Latin Squares*; [Chetwynd & Rhodes 1997](https://doi.org/10.1016/s0012-365x(96)00354-8), *Avoiding partial Latin squares and intricacy*


### Hall Latin-Rectangle Extension and Ryser's Completion Theorem

`PaperLib.Combinatorics.LatinSquare.Completion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Completion.lean) · 48 public theorems · 10 definitions · 925 lines

This module formalizes the completion theory of Latin rectangles and subrectangle Latin arrays on finite carriers, bridging Philip Hall's marriage theorem and Kőnig's bipartite edge-coloring theorem (`Graph.IsBipartition.nonempty_edgeColoring_fin_iff`):

1. **Subrectangle Latin arrays and symbol counts (`IsSubrectLatin`, `subrectToPartial`, `subrectSymbolCount`)**: row/column injectivity on `R₀ ×ˢ C₀`, subtype `IsLatinRectangle` and `Option`-partial-square bridges, fiber bounds, sum identity, and `N_{M, R₀, univ}(x) = #R₀`.
2. **Hall's Latin-rectangle completion (`IsSubrectLatin.exists_insert_row_univ`, `IsSubrectLatin.exists_latinSquare_extending_univ`, `IsLatinRectangle.exists_latinSquare_comp_embedding`)**: single-row Hall extension, full completion to `LatinSquare α`, and completion along any row embedding `ι ↪ α`.
3. **Ryser's completion theorem (`LatinSquare.card_add_card_le_subrectSymbolCount_add_card`, `IsSubrectLatin.exists_subrectLatin_univ_of_ryser`, `exists_latinSquare_extending_subrect_iff`, `exists_latinSquare_extending_subrect_iff_int`)**: `#R₀ + #C₀ ≤ N_M(x) + Fintype.card α` via modular set-cardinality and Kőnig edge-coloring.
4. **Concrete `Fin 3` witnesses (`ryserBadSubrectFinThree`, `ryserGoodSubrectFinThree`, `evansSharpPartialFinThree`)**: `2 × 2` non-completable and completable subrectangles and a `3`-cell uncompletable partial Latin square witnessing sharpness of the `(n - 1)` Evans bound.

**Main declarations**

- `IsSubrectLatin`, `isSubrectLatin_iff_isLatinRectangle_restrict`, `subrectToPartial`, `isPartialLatinSquare_subrectToPartial_iff`, `partialExtends_subrectToPartial_iff`: subrectangle Latin arrays and their equivalences with `IsLatinRectangle` and `IsPartialLatinSquare`.
- `subrectSymbolCount`, `IsSubrectLatin.subrectSymbolCount_le_card_rows`, `IsSubrectLatin.subrectSymbolCount_le_card_cols`, `sum_subrectSymbolCount_eq_card_mul`, `IsSubrectLatin.subrectSymbolCount_univ_eq`: symbol occurrence counts and fiber identities.
- `IsSubrectLatin.exists_insert_row_univ`, `IsSubrectLatin.exists_latinSquare_extending_univ`, `IsLatinRectangle.exists_latinSquare_comp_embedding`: Hall's single-row and full Latin-rectangle completion theorems.
- `LatinSquare.card_add_card_le_subrectSymbolCount_add_card`, `IsSubrectLatin.exists_subrectLatin_univ_of_ryser`, `exists_latinSquare_extending_subrect_iff`, `exists_latinSquare_extending_subrect_iff_int`: Ryser's necessary and sufficient completion criterion in `ℕ` and `ℤ` forms.
- `ryserBadSubrectFinThree`, `ryserGoodSubrectFinThree`, `evansSharpPartialFinThree`: concrete `Fin 3` subrectangle and partial Latin square completion/obstruction witnesses.

**Literature-linked results**

- *theorem, exact match* — Formalized theorems, structural lemmas, and equivalences for Hall Latin-rectangle extension and Ryser subrectangle completion theorem. (48 declarations; Hall 1945; Ryser 1951)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Hall 1945](https://doi.org/10.1090/s0002-9904-1945-08361-x), *An existence theorem for latin squares*; [Ryser 1951](https://doi.org/10.1090/s0002-9939-1951-0042361-0), *A Combinatorial Theorem with an Application to Latin Rectangles*


### Residual Tripartite Graphs and the Triangle-Decomposition Correspondence

`PaperLib.Combinatorics.LatinSquare.CompletionGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/CompletionGraph.lean) · 95 public theorems · 19 definitions · 1,031 lines

This module connects partial Latin square completion (`PaperLib.Combinatorics.LatinSquare.Basic`, `PaperLib.Combinatorics.LatinSquare.Completion`) with tripartite $K_3$-decompositions (`PaperLib.Combinatorics.LatinSquare.TriangleDecomposition`) on the tagged disjoint union `Fin 3 × α` of row, column, and symbol copies of `α`:

1. **Residual graph (`partialLatinResidualGraph`)**: tagged parts `latinRowPart`, `latinColPart`, `latinSymPart` on `Fin 3 × α`, filled/used sets, and `partialLatinResidualGraph P`.
2. **Cross-degrees and triangle-divisibility**: exact cross-degrees via `rowFilledCount`, `colFilledCount`, `symFilledCount`, and `IsTriangleDivisible` iff `IsPartialLatinSquare`.
3. **Completion--decomposition bijection and separation**: `partialLatinCompletionEquiv`, `latinSquareEquivResidualTriangleDecompNone`, and separation of triangle-divisibility from fractional and integral $K_3$-decomposability on `evansSharpPartialFinThree`.

**Main declarations**

- `latinRowVertex`, `latinColVertex`, `latinSymVertex`, `latinRowPart`, `latinColPart`, `latinSymPart`, `filledColsInRow`, `filledRowsInCol`, `usedSymsInRow`, `usedSymsInCol`
- `partialLatinResidualGraph`, `LatinSquare.instDecidableRelPartialLatinResidualGraph`, `rowFilledCount`, `colFilledCount`, `symFilledCount`, `isTripartiteWith_partialLatinResidualGraph`, `IsPartialLatinSquare.isTriangleDivisible_partialLatinResidualGraph`
- `latinCellTriangle`, `partialLatinResidualTriangles`, `partialLatinCompletionTable`, `partialLatinCompletionEquiv`, `exists_latinSquare_extends_iff_hasTriangleDecomposition`, `latinSquareEquivResidualTriangleDecompNone`, `partiteMinDegree_evansSharpPartialFinThree`, `not_hasFractionalTriangleDecomposition_evansSharpPartialFinThree`, `not_hasTriangleDecomposition_evansSharpPartialFinThree`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Residual tripartite graphs and equivalence between partial Latin square completion and triangle decompositions. (95 declarations; Barber, Kühn, Lo & Osthus 2015; Dross 2016; Colbourn 1984)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Barber, Kühn, Lo & Osthus 2015](https://doi.org/10.1016/j.aim.2015.09.032), *Edge-decompositions of graphs with high minimum degree*; [Dross 2016](https://doi.org/10.1137/15m1014310), *Fractional Triangle Decompositions in Graphs with Large Minimum Degree*; [Colbourn 1984](https://doi.org/10.1016/0166-218x(84)90075-1), *The complexity of completing partial Latin squares*


### Row Composition, Mann's Orthogonality Criterion, Clause Equivalences, and Subsquare Uniqueness

`PaperLib.Combinatorics.LatinSquare.Composition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Composition.lean) · 49 public theorems · 3 definitions · 518 lines

This module develops the row-by-row composition calculus for Latin squares on arbitrary (finite or infinite) carriers, Henry B. Mann's composition characterization of orthogonality, functional clause equivalences for row composition, and single-border / upper-left subsquare uniqueness:

1. **Row composition and row inversion (`LatinSquare.rowComp`, `LatinSquare.rowInv`)**: right-to-left row-by-row composition `(i, j) ↦ L₁ i (L₂ i j)` of two Latin squares, automatic bijectivity of every row (`rowComp_row_bijective`), column criteria for `IsLatinSquare`, and the `(1 2)`-parastrophe `L.rowInv = parastrophy (Equiv.swap 1 2) L` evaluating pointwise to left quasigroup division `L.ldiv` (`rowInv_apply`, `rowInv_rowInv`, `rowComp_rowInv_apply`).
2. **Mann's theorem and bundled inverse composition (`orthogonal_iff_isLatinSquare_rowComp_rowInv`, `orthogonal_iff_isLatinSquare_rowComp_ldiv`, `LatinSquare.composeInv`)**: two Latin squares `L₁, L₂` on an arbitrary carrier `α` are orthogonal if and only if `rowComp L₁ L₂.rowInv` (equivalently `(i, j) ↦ L₁ i (L₂.ldiv i j)`) is a Latin square on `α`, yielding the bundled composition square `composeInv h : LatinSquare α` satisfying `composeInv h i (L₂ i j) = L₁ i j`, `(composeInv h).ldiv i (L₁ i j) = L₂ i j`, and `(composeInv h).rowInv = composeInv h.symm`.
3. **Functional and implication clause equivalences (`forall_rowComp_eq_iff_imp`, `imp_of_forall_rowComp_eq_left`, `imp_of_forall_rowComp_eq_right`, `forall_rowComp_eq_iff_imp_left`, `forall_rowComp_eq_iff_imp_right`)**: equivalence between the row-composition identity `∀ i j, Z i (L₂ i j) = L₁ i j` for three Latin squares `L₁, L₂, Z` and each of the three 3-literal implication families over `(i, j, k, l)`.
4. **Deleted-border and upper-left `(n - 1) × (n - 1)` uniqueness (`isLatinSquare_eq_of_eqOn_ne`, `eq_of_eqOn_ne`, `isLatinSquare_eq_of_eqOn_upperLeft`, `eq_of_eqOn_upperLeft`)**: two Latin squares agreeing outside a single row `r₀` and a single column `c₀` are identical; in particular, any Latin square on `Fin (n + 1)` is uniquely determined by its upper-left `n × n` subarray (`i.val < n`, `j.val < n`).
5. **Non-vacuity and sharpness witnesses (`isLatinSquare_rowComp_rowInv_linearField_zmodThree`, `not_isLatinSquare_rowComp_rowInv_add_zmodThree`, `exists_isLatinSquare_rowComp_rowInv_and_not_zmodThree`, `exists_ne_eqOn_upperLeft_erase_corner_finFour`)**: explicit positive and negative composition witnesses on `ZMod 3` and sharpness of the full `n × n` upper-left region on `Fin 4` when a single corner cell is omitted.

**Main declarations**

- `LatinSquare.rowComp`, `LatinSquare.rowComp_def`, `LatinSquare.rowComp_apply`, `LatinSquare.rowComp_row_bijective`, `LatinSquare.isLatinSquare_rowComp_iff_col_bijective`: right-to-left row composition of Latin squares and row/column criteria.
- `LatinSquare.rowInv`, `LatinSquare.rowInv_def`, `LatinSquare.rowInv_apply`, `LatinSquare.ldiv_rowInv`, `LatinSquare.rowInv_rowInv`, `LatinSquare.rowComp_rowInv_apply`, `LatinSquare.rowComp_rowInv_self`, `LatinSquare.rowInv_rowComp_self`: row-inverse `(1 2)` parastrophe, involution laws, and cancellation with `rowComp`.
- `LatinSquare.orthogonal_iff_isLatinSquare_rowComp_ldiv`, `LatinSquare.orthogonal_iff_isLatinSquare_rowComp_rowInv`, `LatinSquare.isLatinSquare_rowComp_iff_orthogonal_rowInv`, `LatinSquare.composeInv`, `LatinSquare.composeInv_apply`, `LatinSquare.composeInv_apply_right`, `LatinSquare.ldiv_composeInv_apply_left`, `LatinSquare.rowInv_composeInv`, `LatinSquare.orthogonal_iff_exists_latinSquare_rowComp_eq`: Mann's theorem on arbitrary carriers and the bundled composition square `composeInv`.
- `LatinSquare.forall_rowComp_eq_iff_imp`, `LatinSquare.imp_of_forall_rowComp_eq_left`, `LatinSquare.imp_of_forall_rowComp_eq_right`, `LatinSquare.forall_rowComp_eq_iff_imp_left`, `LatinSquare.forall_rowComp_eq_iff_imp_right`: implication-clause equivalences for row composition of Latin squares.
- `LatinSquare.isLatinSquare_eq_of_eqOn_ne`, `LatinSquare.eq_of_eqOn_ne`, `LatinSquare.isLatinSquare_eq_of_eqOn_upperLeft`, `LatinSquare.eq_of_eqOn_upperLeft`: uniqueness from complement of one row and one column and from the upper-left subsquare on `Fin (n + 1)`.
- `LatinSquare.not_isLatinSquare_rowComp_rowInv_self`, `LatinSquare.isLatinSquare_rowComp_rowInv_linearField_zmodThree`, `LatinSquare.not_isLatinSquare_rowComp_rowInv_add_zmodThree`, `LatinSquare.exists_isLatinSquare_rowComp_rowInv_and_not_zmodThree`, `LatinSquare.exists_ne_eqOn_upperLeft_erase_corner_finFour`: positive, negative, and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Row-by-row composition, row inversion, Mann orthogonality characterization, and subsquare uniqueness. (49 declarations; Mann 1942; Albert 1943)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Mann 1942](https://doi.org/10.1214/aoms/1177731539), *The Construction of Orthogonal Latin Squares*; [Albert 1943](https://doi.org/10.1090/s0002-9947-1943-0009962-7), *Quasigroups. I*


### Defining Sets, Critical Sets, and Minimal Critical-Set Size for Latin Squares

`PaperLib.Combinatorics.LatinSquare.CriticalSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/CriticalSet.lean) · 77 public theorems · 11 definitions · 919 lines

Defining sets, critical sets, and minimal critical-set sizes for Latin squares: finiteness of `LatinSquare α`, filled-cell counting and cell erasure, completion counts, characterizations of defining and critical sets, minimal critical-set sizes (`scs`, `scsOrder`), isotopism invariance, general lower bounds, and exact small-order evaluations (`n ≤ 3`).

**Main declarations**

- `LatinSquare.instFinite`, `LatinSquare.filledCells`, `LatinSquare.filledCellCount`, `LatinSquare.eraseCell`, `IsPartialLatinSquare.eraseCell`, `PartialExtends.eraseCell`, `PartialExtends.isPartialLatinSquare`, `LatinSquare.isPartialLatinSquare_of_partialExtends`.
- `LatinSquare.completionCount`, `LatinSquare.completionCount_congr_equiv`, `LatinSquare.completionCount_eq_zero_iff`, `LatinSquare.completionCount_pos_iff`, `LatinSquare.completionCount_eq_one_iff`, `LatinSquare.one_lt_completionCount_iff`, `LatinSquare.completionCount_le_completionCount_eraseCell`.
- `LatinSquare.IsDefiningSet`, `LatinSquare.isDefiningSet_iff_partialExtends`, `LatinSquare.isDefiningSet_iff_completionCount_eq_one`, `LatinSquare.isDefiningSet_some`, `LatinSquare.IsCriticalSet`, `LatinSquare.isCriticalSet_iff_completionCount`, `LatinSquare.isCriticalSet_of_min_isDefiningSet`, `LatinSquare.exists_isCriticalSet`.
- `LatinSquare.scs`, `LatinSquare.scsOrder`, `LatinSquare.exists_isCriticalSet_filledCellCount_eq_scs`, `LatinSquare.scs_eq_sInf_isDefiningSet`, `LatinSquare.exists_latinSquare_scs_eq_scsOrder`, `LatinSquare.le_scsOrder_iff`, `LatinSquare.Isotopism.mapPartial`, `LatinSquare.Isotopism.completionCount_eq`, `LatinSquare.Isotopism.isDefiningSet_iff`, `LatinSquare.Isotopism.isCriticalSet_iff`, `LatinSquare.Isotopism.scs_eq`, `LatinSquare.Isotopic.scs_eq`.
- `LatinSquare.one_le_scs_of_nontrivial`, `LatinSquare.two_le_scs_of_three_le_card`, `LatinSquare.isCriticalSet_none_fin_one`, `LatinSquare.scsOrder_zero`, `LatinSquare.scsOrder_one`, `LatinSquare.not_isDefiningSet_none_fin_two`, `LatinSquare.isCriticalSet_single_fin_two`, `LatinSquare.scsOrder_two`, `LatinSquare.criticalWitnessFinThree`, `LatinSquare.isCriticalSet_criticalWitnessFinThree`, `LatinSquare.scs_add_fin_three`, `LatinSquare.scsOrder_three`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Defining sets, critical sets, completion counts, and minimal critical-set sizes in Latin squares. (77 declarations; Cooper, Donovan & Seberry 1991; Bate & van Rees 1999; Colbourn 1984)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Cooper, Donovan & Seberry 1991](https://openalex.org/W1580101270), *Latin squares and critical sets of minimal size*; [Bate & van Rees 1999](https://openalex.org/W1688802102), *The Size of the Smallest Strong Critical Set in a Latin Square*; [Colbourn 1984](https://doi.org/10.1016/0166-218x(84)90075-1), *The complexity of completing partial Latin squares*


### Largest Critical-Set Sizes, Even-Order Defining-Set Bounds, and Nelder's Conjecture

`PaperLib.Combinatorics.LatinSquare.CriticalSetBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/CriticalSetBounds.lean) · 24 public theorems · 4 definitions · 531 lines

Flags: states conjecture(s)

Extends `PaperLib.Combinatorics.LatinSquare.CriticalSet` with largest critical-set sizes (`lcs` and `lcsOrder`), Curran and van Rees's (1979) explicit $m^2$-cell defining set for the back-circulant Latin square of even order $2m$ yielding $\mathrm{scs}(2m) \le m^2$, and Nelder's (1977) Critical Set Conjecture ($\mathrm{scs}(n) = \lfloor n^2 / 4 \rfloor$) together with its even-order reductions and unconditional verification for $n \le 3$.

**Main declarations**

- **Largest critical-set sizes**: `LatinSquare.lcs`, `LatinSquare.lcs_def`, `LatinSquare.bddAbove_criticalSetSizes`, `LatinSquare.exists_isCriticalSet_filledCellCount_eq_lcs`, `LatinSquare.filledCellCount_le_lcs_of_isCriticalSet`, `LatinSquare.lcs_le_card_mul`, `LatinSquare.scs_le_lcs`, `LatinSquare.lcsOrder`, `LatinSquare.lcsOrder_def`, `LatinSquare.exists_latinSquare_lcs_eq_lcsOrder`, `LatinSquare.lcs_le_lcsOrder`, `LatinSquare.lcsOrder_le_iff`, `LatinSquare.scsOrder_le_lcsOrder`, `LatinSquare.Isotopism.lcs_eq`, `LatinSquare.Isotopic.lcs_eq`, `LatinSquare.lcs_le_lcsOrder_card`, `LatinSquare.lcs_fin_one`, `LatinSquare.lcsOrder_zero`, `LatinSquare.lcsOrder_one`, `LatinSquare.filledCellCount_eq_one_of_isCriticalSet_fin_two`, `LatinSquare.lcs_fin_two`, `LatinSquare.lcsOrder_two`.
- **Back-circulant square and Curran–van Rees even-order bound**: `LatinSquare.backCirculant`, `LatinSquare.backCirculant_apply`, `LatinSquare.val_backCirculant_apply`, `LatinSquare.backCirculant_succ`, `LatinSquare.curranVanReesEvenPartial`, `LatinSquare.curranVanReesEvenPartial_def`, `LatinSquare.curranVanReesEvenPartial_apply`, `LatinSquare.filledCellCount_curranVanReesEvenPartial`, `LatinSquare.isDefiningSet_curranVanReesEvenPartial`, `LatinSquare.scs_backCirculant_two_mul_le`, `LatinSquare.scsOrder_two_mul_le`.
- **Nelder's Critical Set Conjecture**: `LatinSquare.NelderCriticalSetConjecture`, `LatinSquare.nelderCriticalSetConjecture_def`, `LatinSquare.nelderCriticalSetConjecture_iff`, `LatinSquare.EvenNelderCriticalSetConjecture`, `LatinSquare.evenNelderCriticalSetConjecture_def`, `LatinSquare.evenNelderCriticalSetConjecture_iff`, `LatinSquare.NelderCriticalSetConjecture.even`, `LatinSquare.evenNelderCriticalSetConjecture_iff_ge`, `LatinSquare.evenNelderCriticalSetConjecture_iff_pos_ge`, `LatinSquare.evenNelderCriticalSetConjecture_iff_forall_scs_ge`, `LatinSquare.scsOrder_eq_sq_div_four_of_le_three`.

**Literature-linked results**

- *conjecture, close match* — Open Nelder conjecture asserting that the minimal critical-set order scs(n) equals floor(n^2 / 4). (1 declaration; Curran & van Rees 1979; Cooper, Donovan & Seberry 1991; Bate & van Rees 1999)
- *conjecture, close match* — Open even-order Nelder conjecture asserting scs(2m) = m^2 via back-circulant lower bounds. (1 declaration; Curran & van Rees 1979; Cooper, Donovan & Seberry 1991; Bate & van Rees 1999)
- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Largest critical-set sizes and Curran-van Rees even-order defining-set upper bounds. (24 declarations; Curran & van Rees 1979; Cooper, Donovan & Seberry 1991; Bate & van Rees 1999; Fu, Fu & Rodger 1997)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Curran & van Rees 1979](https://zbmath.org/0432.05014), *Critical sets in latin squares*; [Cooper, Donovan & Seberry 1991](https://openalex.org/W1580101270), *Latin squares and critical sets of minimal size*; [Bate & van Rees 1999](https://openalex.org/W1688802102), *The Size of the Smallest Strong Critical Set in a Latin Square*; [Fu, Fu & Rodger 1997](https://doi.org/10.1016/s0378-3758(96)00187-5), *The minimum size of critical sets in latin squares*


### Hierarchy of Strong, Semi-Strong, Near-Strong, Weak, and Totally Weak Critical Sets

`PaperLib.Combinatorics.LatinSquare.CriticalSetHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/CriticalSetHierarchy.lean) · 59 public theorems · 17 definitions · 912 lines

Classification of critical sets and uniquely completable (defining) sets of Latin squares via sequential forcing rules: cell insertion, strongly forced and forced entries (Bate--van Rees and Keedwell), arrays of alternatives, `Equiv.Perm (Fin 3)` conjugate arrays, iterative forcing-out reduction with fixed-point and completion-soundness theorems, semi-forced entries, near-strong uniquely completable sets, Bedford--Whitehouse totally weak defining sets, and small-order witnesses. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`insertCell`, `insertCell_self`, `insertCell_ne`, `partialRefines_insertCell_of_none`, `partialExtends_insertCell`, `isPartialLatinSquare_insertCell_iff`, `filledCells_insertCell`, `filledCellCount_insertCell_of_none`, `IsStrongForced`, `isStrongForced_iff_of_isPartialLatinSquare`, `IsForcedEntry`, `IsStrongForced.isForcedEntry`, `IsStrongCriticalSet`, `IsSemiStrongCriticalSet`, `IsWeakCriticalSet`, `IsTotallyWeakCriticalSet`, `IsStrongCriticalSet.isSemiStrongCriticalSet`, `isWeakCriticalSet_iff_not_strong_and_not_semiStrong`, `IsCriticalSet.exists_none`, `IsTotallyWeakCriticalSet.isWeakCriticalSet`, `IsForcedOutCol`, `arrayOfAlternatives`, `mem_arrayOfAlternatives_of_partialExtends`, `conjugateAlternatives`, `conjugateAlternatives_one`, `IsForcedOut`, `reduceAlternativesStep`, `reduceAlternativesStep_subset`, `reducedArrayOfAlternatives`, `reducedArrayOfAlternatives_subset`, `reduceAlternativesStep_reducedArrayOfAlternatives`, `mem_reducedArrayOfAlternatives_of_partialExtends`, `IsSemiForcedEntry`, `IsForcedEntry.isSemiForcedEntry`, `IsNearStrongUC`, `IsBedfordWhitehouseTotallyWeak`, `IsSemiStrongCriticalSet.isNearStrongUC`, `IsStrongCriticalSet.isNearStrongUC`, `IsBedfordWhitehouseTotallyWeak.isTotallyWeak`, `IsBedfordWhitehouseTotallyWeak.not_isNearStrongUC` …

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Hierarchy of strong, semi-strong, near-strong, weak, and totally weak uniquely completable critical sets. (59 declarations; Bate & van Rees 1999; Cooper, Donovan & Seberry 1991; Bedford & Johnson 2000)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Bate & van Rees 1999](https://openalex.org/W1688802102), *The Size of the Smallest Strong Critical Set in a Latin Square*; [Cooper, Donovan & Seberry 1991](https://openalex.org/W1580101270), *Latin squares and critical sets of minimal size*; [Bedford & Johnson 2000](https://doi.org/10.1112/s0024609399006761), *Weak Uniquely Completable Sets for Finite Groups*


### Iterative Defect Elimination on Prolonged Abelian Templates

`PaperLib.Combinatorics.LatinSquare.DefectElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/DefectElimination.lean) · 1 public theorems · 2 definitions · 519 lines

This module executes the two-phase completion and conflict-elimination loop on a prolonged abelian carrier `(ZMod m × (Fin D → ZMod 2)) ⊕ Fin t`:

1. **Partial-square embedding loop**: starting from a reference square `L₀` that agrees with group addition `(r, c) ↦ r + c` outside `S_snd`, each filled cell `(r₀, c₀)` of a `k`-bounded partial Latin square `P` is repaired (if `L r₀ c₀ ≠ v₀`) via `PaperLib.LatinSquare.exists_fixCellTo_colSwaps` and adjoined to the locked set `locked`, never creating new `A`-violations and preserving row/column uniqueness of `P` so `(L.rdiv v₀ c₀, c₀)` and `(r₀, L.ldiv r₀ v₀)` remain unlocked.
2. **Residual violation-elimination loop (`LatinSquare.exists_latinSquare_extending_avoiding_prolonged`)**: locking the entire domain of `P`, each remaining `A`-violating cell `(r₀, c₀)` (which lies outside `filledDom P` by `IsCompatiblePartialArray P A`) is reassigned to an `A`-compatible group symbol `Sum.inl s₀` whose row and column divisions avoid `filledDom P`, strictly decreasing the `A`-violation count until a bundled `LatinSquare ((ZMod m × (Fin D → ZMod 2)) ⊕ Fin t)` extending `P` and avoiding `A` is obtained.

**Main declarations**

- `LatinSquare.exists_latinSquare_extending_avoiding_prolonged`: full two-phase defect elimination producing a completion `L'` of `P` avoiding `A` on `(ZMod m × (Fin D → ZMod 2)) ⊕ Fin t`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Iterative defect elimination and conflict repair on prolonged abelian Latin square templates. (1 declaration; Andrén, Casselgren & Markström 2019; Andrén, Casselgren & Öhman 2012; Cutler & Öhman 2006)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Andrén, Casselgren & Markström 2019](https://doi.org/10.1017/s096354831800055x), *Restricted completion of sparse partial Latin squares*; [Andrén, Casselgren & Öhman 2012](https://doi.org/10.1017/s0963548312000570), *Avoiding Arrays of Odd Order by Latin Squares*; [Cutler & Öhman 2006](https://doi.org/10.37236/1073), *Latin Squares with Forbidden Entries*


### Doubly Diagonalized Latin Squares and Gergely--Hilton's Existence Theorem

`PaperLib.Combinatorics.LatinSquare.DoublyDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/DoublyDiagonal.lean) · 25 public theorems · 10 definitions · 1,048 lines

A Latin square `L` of order `n` on `Fin n` is *doubly diagonalized* (`DDLS(n)`) when both its main diagonal `i ↦ L i i` and its anti-diagonal `i ↦ L i i.rev` are bijections on `Fin n`. This module formalizes the unbundled and bundled predicates, Kronecker product closure, algebraic and block constructions, sharpness obstructions at orders `2` and `3`, and Gergely's (1974) / Hilton's (1973) theorem that a doubly diagonalized Latin square of order `n` exists for every `n ≥ 4`.

**Main declarations**

- `LatinSquare.IsDoublyDiagonalLatinSquare`, `LatinSquare.isDoublyDiagonalLatinSquare_def`, `LatinSquare.isDoublyDiagonalLatinSquare_iff`, `LatinSquare.isDoublyDiagonalLatinSquare_iff_injective`, `LatinSquare.IsDoublyDiagonalLatinSquare.isLatinSquare`, `LatinSquare.IsDoublyDiagonalLatinSquare.diag_bijective`, `LatinSquare.IsDoublyDiagonalLatinSquare.antiDiag_bijective`, `LatinSquare.IsDoublyDiagonalLatinSquare.toLatinSquare`: unbundled doubly diagonalized Latin square predicate and API.
- `LatinSquare.IsDoublyDiagonal`, `LatinSquare.isDoublyDiagonal_def`, `LatinSquare.isDoublyDiagonal_iff`, `LatinSquare.IsDoublyDiagonalLatinSquare.isDoublyDiagonal_toLatinSquare`: bundled predicate on `LatinSquare (Fin n)`.
- `LatinSquare.IsDoublyDiagonalLatinSquare.kronecker`, `LatinSquare.exists_isDoublyDiagonalLatinSquare_mul`: Kronecker product closure of doubly diagonalized Latin squares via `finProdFinEquiv`.
- `LatinSquare.exists_isDoublyDiagonalLatinSquare_zero`, `LatinSquare.exists_isDoublyDiagonalLatinSquare_one`, `LatinSquare.not_exists_isDoublyDiagonalLatinSquare_two`, `LatinSquare.not_exists_isDoublyDiagonalLatinSquare_three`: trivial small orders and sharpness counterexamples at orders `2` and `3`.
- `LatinSquare.exists_isDoublyDiagonalLatinSquare_of_coprime_six`, `LatinSquare.exists_isDoublyDiagonalLatinSquare_two_mul`, `LatinSquare.exists_isDoublyDiagonalLatinSquare_three_mul`: explicit linear and block constructions for orders coprime to `6`, `2 * m`, and `3 * m`.
- `LatinSquare.exists_isDoublyDiagonalLatinSquare`, `LatinSquare.exists_isDoublyDiagonal`: Gergely--Hilton existence theorem for every order `n ≥ 4`.

**Literature-linked results**

- *theorem, exact match* — Formalized theorems, structural lemmas, and equivalences for Doubly diagonalized Latin squares and the Gergely-Hilton existence theorem. (25 declarations; Hilton 1973; Gergely 1974)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Hilton 1973](https://doi.org/10.1112/jlms/s2-6.4.679), *On Double Diagonal and Cross Latin Squares*; [Gergely 1974](https://doi.org/10.1016/0097-3165(74)90053-3), *A simple method for constructing doubly diagonalized Latin squares*


### Exact Enumeration and Permanent Bounds for Latin Rectangles and Latin Squares

`PaperLib.Combinatorics.LatinSquare.Enumeration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Enumeration.lean) · 38 public theorems · 13 definitions · 1,465 lines

Enumerative combinatorics and asymptotic permanent bounds for finite Latin rectangles and Latin squares:

1. **Rectangular Matrix Permanents (`Matrix.rectPermanent`)**: permanent $\mathrm{perm}(A) = \sum_{\sigma : \iota \hookrightarrow \kappa} \prod_i A_{i, \sigma(i)}$ for rectangular matrices, identification with `Matrix.permanent` on square matrices, vanishing under dimension overflow, and indicator-matrix embedding counts.
2. **Shao–Wei Inclusion–Exclusion Enumeration (`LatinSquare.shaoWei_rectCount`, `LatinSquare.shaoWei_squareCount`)**: exact inclusion–exclusion formulas for the number $L(k \times n)$ of $k \times n$ Latin rectangles ($1 \le k \le n$) and the number $L(n)$ of order-$n$ Latin squares in terms of $\{0, 1\}$-matrix zero counts and permanents.
3. **Reduced Latin Squares and Small-Order Exact Counts (`LatinSquare.equivPermProdReduced`, `LatinSquare.squareCount_fin_zero`, `LatinSquare.squareCount_fin_one`, `LatinSquare.squareCount_fin_two`, `LatinSquare.squareCount_fin_three`, `LatinSquare.squareCount_fin_four`)**: reduction factorization $L(n) = n! (n - 1)! R_n$ for $n \ge 1$ and exact values $L(0) = 1$, $L(1) = 1$, $L(2) = 2$, $L(3) = 12$, and $L(4) = 576$.
4. **Row-by-Row Recurrences and Dénes–Keedwell / Brégman–Minc Bounds (`LatinSquare.denesKeedwell_lower_bound`, `LatinSquare.bregman_upper_bound`, `LatinSquare.squareCount_le_factorial_succ_div_two_pow`)**: proof of \[ \frac{(n!)^{2n}}{n^{n^2}} \le L(n) \le \prod_{j=1}^n (j!)^{n/j} \le \left(\frac{(n+1)!}{2^n}\right)^n \] for all $n \ge 1$ via Egorychev–Falikman / van der Waerden and Brégman–Minc permanent bounds, together with monotonicity of the Dénes–Keedwell lower bound.

**Main declarations**

- `Matrix.rectPermanent`, `Matrix.rectPermanent_def`, `Matrix.rectPermanent_isEmpty`, `Matrix.rectPermanent_zero`, `Matrix.rectPermanent_eq_zero_of_card_lt`, `Matrix.rectPermanent_eq_permanent`, `Matrix.rectPermanent_indicator_eq_card`.
- `LatinSquare.rectCount`, `LatinSquare.rectCount_def`, `LatinSquare.squareCount`, `LatinSquare.squareCount_def`, `LatinSquare.congrEquiv`, `LatinSquare.squareCount_eq_of_equiv`, `LatinSquare.equivLatinRectangle`, `LatinSquare.rectCount_self`, `LatinSquare.rectCount_zero`.
- `Matrix.zeroEntryCount`, `Matrix.zeroEntryCount_def`, `LatinSquare.shaoWei_rectCount`, `LatinSquare.shaoWei_squareCount`.
- `LatinSquare.equivPermProdReduced`, `LatinSquare.squareCount_eq_factorial_mul_reduced`, `LatinSquare.squareCount_fin_zero`, `LatinSquare.squareCount_fin_one`, `LatinSquare.squareCount_fin_two`, `LatinSquare.squareCount_fin_three`, `LatinSquare.squareCount_fin_four`.
- `LatinSquare.availMatrix`, `LatinSquare.availMatrix_apply`, `LatinSquare.sum_col_availMatrix`, `LatinSquare.sum_row_availMatrix`, `LatinSquare.rectCount_succ_lower`, `LatinSquare.rectCount_succ_upper`, `LatinSquare.pow_two_mul_factorial_le_squareCount_mul_pow`, `LatinSquare.denesKeedwell_lower_bound`, `LatinSquare.denesKeedwellLower`, `LatinSquare.denesKeedwellLower_mono`, `LatinSquare.bregman_upper_bound`, `LatinSquare.squareCount_le_factorial_succ_div_two_pow`, `LatinSquare.squareCount_mul_two_pow_le_factorial_succ_pow`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Exact Latin square enumeration counts, rectangular matrix permanents, and lower/upper bounds. (38 declarations; Shao & Wei 1992; McKay & Wanless 2005; Egorychev 1981; Minc 1963)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Shao & Wei 1992](https://doi.org/10.1016/0012-365x(92)90722-r), *A formula for the number of Latin squares*; [McKay & Wanless 2005](https://doi.org/10.1007/s00026-005-0261-7), *On the Number of Latin Squares*; [Egorychev 1981](https://doi.org/10.1016/0001-8708(81)90044-x), *The solution of van der Waerden's problem for permanents*; [Minc 1963](https://doi.org/10.1090/s0002-9904-1963-11031-9), *Upper bounds for permanents of (0, 1)-matrices*


### Tarry's Order-6 Theorem and the Bose--Shrikhande--Parker Disproof of Euler's Conjecture

`PaperLib.Combinatorics.LatinSquare.EulerConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/EulerConjecture.lean) · 6 public theorems · 6 definitions · 326 lines

This module completes the classification of finite orders admitting a pair of orthogonal Latin squares (the Bose--Shrikhande--Parker theorem disproving Euler's 1782 conjecture on orders $n \equiv 2 \pmod{4}$):

1. **Gaston Tarry's order-`6` impossibility theorem (`LatinSquare.not_orthogonal_order6Rep`, `LatinSquare.not_exists_orthogonal_fin_six`, `LatinSquare.not_orthogonal_of_card_eq_six`)**: no Latin square of order `6` admits an orthogonal mate, proved by exhausting the transversal partitions of all `22` canonical order-`6` isotopy representatives `LatinSquare.order6Rep k`.
2. **Main existence characterization (`LatinSquare.exists_orthogonal_fin_iff`, `LatinSquare.exists_orthogonal_iff`, `LatinSquare.exists_orthogonal_fin_ten_and_not_fin_six`)**: combining Euler's order-`2` obstruction (`LatinSquare.not_orthogonal_of_card_eq_two`), Tarry's order-`6` impossibility theorem, and the constructive classification `LatinSquare.exists_orthogonal_latinSquare_of_ne_two_ne_six` from `PaperLib.Combinatorics.LatinSquare.MolsExistence` to show that on a finite carrier `α`, a pair of orthogonal Latin squares exists if and only if `Fintype.card α ≠ 2 ∧ Fintype.card α ≠ 6`.

**Main declarations**

- `LatinSquare.not_orthogonal_order6Rep`, `LatinSquare.not_exists_orthogonal_fin_six`, `LatinSquare.not_orthogonal_of_card_eq_six`: Tarry's order-`6` impossibility theorem.
- `LatinSquare.exists_orthogonal_fin_iff`, `LatinSquare.exists_orthogonal_iff`: full Bose--Shrikhande--Parker theorem on `Fin n` and arbitrary finite carriers.
- `LatinSquare.exists_orthogonal_fin_ten_and_not_fin_six`: separation witness contrasting order `10` with order `6`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Order-6 impossibility theorem and Bose-Shrikhande-Parker disproof of Euler's conjecture. (6 declarations; Bose, Shrikhande & Parker 1960; McKay, Meynert & Myrvold 2006)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Bose, Shrikhande & Parker 1960](https://doi.org/10.4153/cjm-1960-016-5), *Further Results on the Construction of Mutually Orthogonal Latin Squares and the Falsity of Euler's Conjecture*; [McKay, Meynert & Myrvold 2006](https://doi.org/10.1002/jcd.20105), *Small latin squares, quasigroups, and loops*


### Latin Hypercubes, $s$-ary Quasigroups, and Partial Hypercube Graph Codes

`PaperLib.Combinatorics.LatinSquare.Hypercube.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Hypercube/Basic.lean) · 36 public theorems · 13 definitions · 563 lines

This module develops $s$-dimensional Latin hypercubes (`LatinSquare.IsLatinHypercube`, `LatinSquare.LatinHypercube`), their $s$-ary quasigroup divisions (`LatinSquare.LatinHypercube.div`), partial Latin hypercubes (`LatinSquare.IsPartialLatinHypercube`), total and partial hypercube graph codes (`LatinSquare.hypercubeGraph`, `LatinSquare.partialHypercubeGraph`), the Hamming-distance characterization (`LatinSquare.isPartialLatinHypercube_iff_dist_ge_two`), and concrete positive and negative witnesses over `ZMod 3`.

**Main declarations**

- `LatinSquare.IsLatinHypercube`, `LatinSquare.isLatinHypercube_iff_existsUnique`, `LatinSquare.isLatinHypercube_iff_injective`, `LatinSquare.isLatinHypercube_iff_surjective`, `LatinSquare.isLatinHypercube_finTwo_iff`.
- `LatinSquare.LatinHypercube`, `LatinSquare.LatinHypercube.lineEquiv`, `LatinSquare.LatinHypercube.div`, `LatinSquare.LatinHypercube.ofExistsUnique`, `LatinSquare.LatinHypercube.equivLatinSquare`, `LatinSquare.LatinHypercube.finSum`, `LatinSquare.LatinHypercube.prod`.
- `LatinSquare.IsPartialLatinHypercube`, `LatinSquare.PartialHypercubeRefines`, `LatinSquare.PartialHypercubeExtends`, `LatinSquare.isPartialLatinHypercube_finTwo_iff`, `LatinSquare.hypercubeGraph`, `LatinSquare.partialHypercubeGraph`, `LatinSquare.partialHypercubeExtends_iff_graph_subset`, `LatinSquare.isPartialLatinHypercube_iff_dist_ge_two`.
- `LatinSquare.exists_isLatinHypercube_and_not_finThree`, `LatinSquare.exists_isPartialLatinHypercube_and_not_finThree`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Foundational s-dimensional Latin hypercubes, s-ary quasigroups, and hypercube graph codes. (36 declarations; Bush 1952; Bruck 1944)

**Sources**: [Hedayat, Sloane & Stufken 1999](https://doi.org/10.1007/978-1-4612-1478-6), *Orthogonal Arrays*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Bush 1952](https://doi.org/10.1214/aoms/1177729387), *Orthogonal Arrays of Index Unity*; [Bruck 1944](https://doi.org/10.1090/s0002-9947-1944-0009963-x), *Some Results in the Theory of Quasigroups*


### The Ethier–Mullen MDS Equivalence for Mutually Orthogonal Latin Hypercubes

`PaperLib.Combinatorics.LatinSquare.Hypercube.EthierMullen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Hypercube/EthierMullen.lean) · 16 public theorems · 9 definitions · 764 lines

This module defines joint graph codes (`LatinSquare.jointGraph`, `LatinSquare.finJointGraph`) and mutually orthogonal families of $s$-dimensional Latin hypercubes (`LatinSquare.AreMutuallyOrthogonalHypercubes`), proves the Ethier–Mullen theorem identifying mutually orthogonal families of $t$ $s$-dimensional Latin hypercubes with nonlinear $\mathrm{MDS}(t, s + t)$ codes (`LatinSquare.isMDSCode_jointGraph_iff`, `LatinSquare.isMDSCode_finJointGraph_iff`, `LatinSquare.equivMDSCodeJointGraph`), specializes to `t = 1` (single Latin hypercubes and $\mathrm{MDS}(1)$ codes) and `s = 2` (mutually orthogonal Latin squares), and provides concrete positive and negative witnesses over `ZMod 5`.

**Main declarations**

- `LatinSquare.jointGraph`, `LatinSquare.finJointGraph`, `LatinSquare.AreMutuallyOrthogonalHypercubes`, `LatinSquare.areMutuallyOrthogonalHypercubes_iff`.
- `LatinSquare.isMDSCode_jointGraph_iff`, `LatinSquare.isMDSCode_finJointGraph_iff`, `LatinSquare.equivMDSCodeJointGraph`, `LatinSquare.equivMDSCodeJointGraph_apply`.
- `LatinSquare.AreMutuallyOrthogonalHypercubes.isLatinHypercube`, `LatinSquare.areMutuallyOrthogonalHypercubes_finOne_iff`, `LatinSquare.isMDSCode_one_hypercubeGraph_iff`, `LatinSquare.LatinHypercube.equivMDSCodeOne`, `LatinSquare.LatinHypercube.equivMDSCodeOne_apply`.
- `LatinSquare.areMutuallyOrthogonalHypercubes_finTwo_iff`, `LatinSquare.AreMutuallyOrthogonalHypercubes.isLatinSquare_of_finTwo`.
- `LatinSquare.exists_areMutuallyOrthogonalHypercubes_and_not_zmodFive`.

**Literature-linked results**

- *theorem, exact match* — Formalized theorems, structural lemmas, and equivalences for Ethier-Mullen MDS equivalence between mutually orthogonal Latin hypercubes and joint graph codes. (16 declarations; Ethier & Mullen 2012; Bush 1952)

**Sources**: [Hedayat, Sloane & Stufken 1999](https://doi.org/10.1007/978-1-4612-1478-6), *Orthogonal Arrays*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Ethier & Mullen 2012](https://doi.org/10.1016/j.disc.2012.03.008), *Strong forms of orthogonality for sets of hypercubes*; [Bush 1952](https://doi.org/10.1214/aoms/1177729387), *Orthogonal Arrays of Index Unity*


### Partial Mutually Orthogonal Latin Hypercubes and Embedding-Distance Bridges

`PaperLib.Combinatorics.LatinSquare.Hypercube.Partial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Hypercube/Partial.lean) · 15 public theorems · 4 definitions · 548 lines

This module introduces partially mutually orthogonal families of $s$-dimensional hypercubes (`LatinSquare.IsPartialMutuallyOrthogonalHypercubes`), family-extension along alphabet maps (`LatinSquare.PartialFamilyExtends`), uniform and auxiliary-symbol-augmented joint graph codes (`LatinSquare.partialJointCodeUniform`, `LatinSquare.partialJointCode`), specializations to `t = 1` and `s = 2`, minimum Hamming-distance bounds `t + 1 ≤ hammingDist z₁ z₂` with no matching-domain assumption, MDS-code embedding transfer, and concrete witnesses over `ZMod 3` and `ZMod 5`.

**Main declarations**

- `LatinSquare.IsPartialMutuallyOrthogonalHypercubes`, `LatinSquare.isPartialMutuallyOrthogonalHypercubes_iff`, `LatinSquare.PartialFamilyExtends`, `LatinSquare.partialFamilyExtends_iff`.
- `LatinSquare.isPartialMutuallyOrthogonalHypercubes_finOne_iff`, `LatinSquare.isPartialMutuallyOrthogonalHypercubes_finTwo_iff`.
- `LatinSquare.partialJointCodeUniform`, `LatinSquare.mem_partialJointCodeUniform`, `LatinSquare.partialJointCode`, `LatinSquare.mem_partialJointCode`.
- `LatinSquare.IsPartialMutuallyOrthogonalHypercubes.dist_ge_partialJointCodeUniform`, `LatinSquare.IsPartialMutuallyOrthogonalHypercubes.dist_ge_partialJointCode`, `LatinSquare.partialFamilyExtends_of_subset_jointGraph`.
- `LatinSquare.exists_isPartialMutuallyOrthogonalHypercubes_and_not_zmodThree`, `LatinSquare.exists_partialJointCode_dist_ge_three_and_not_zmodFive`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Partially mutually orthogonal Latin hypercubes, alphabet embeddings, and distance bounds. (15 declarations; Ethier & Mullen 2012; Potapov 2018)

**Sources**: [Hedayat, Sloane & Stufken 1999](https://doi.org/10.1007/978-1-4612-1478-6), *Orthogonal Arrays*; [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Ethier & Mullen 2012](https://doi.org/10.1016/j.disc.2012.03.008), *Strong forms of orthogonality for sets of hypercubes*; [Potapov 2018](https://doi.org/10.1002/jcd.21603), *On the number of SQSs, latin hypercubes and MDS codes*


### Idempotent MOLS and MacNeish Lower Bounds

`PaperLib.Combinatorics.LatinSquare.IdempotentMols` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/IdempotentMols.lean) · 44 public theorems · 3 definitions · 512 lines

This module develops idempotent Latin squares, the existence predicates `LatinSquare.ExistsMols` and `LatinSquare.ExistsIdempotentMols`, Lindner--Rodger idempotent reduction, and MacNeish's prime-power product lower bound:

1. **Idempotent Latin squares and `LatinSquare.congr` transport (`LatinSquare.congr_refl`, `LatinSquare.orthogonal_congr_iff`, `LatinSquare.areMutuallyOrthogonal_congr_iff`, `LatinSquare.IsIdempotent`, `LatinSquare.IsIdempotent.prod`, `LatinSquare.isIdempotent_prod_iff`, `LatinSquare.isIdempotent_congr_iff`)**: diagonal fixation `L x x = x`, preservation under direct products and `LatinSquare.congr`, and two-way transport of `Orthogonal` and `AreMutuallyOrthogonal`.
2. **Existence predicates (`LatinSquare.ExistsMols`, `LatinSquare.ExistsIdempotentMols`)**: `Fin r`-indexed families of mutually orthogonal (idempotent) Latin squares on `Fin n`, `Equiv` and `Fintype.card` transport lemmas, monotonicity in `r`, and orders `0` and `1`.
3. **Idempotent reduction and MacNeish bounds (`LatinSquare.existsIdempotentMols_of_existsMols_succ`, `LatinSquare.existsMols_prime_pow`, `LatinSquare.existsMols_prod`, `LatinSquare.existsIdempotentMols_prod`, `LatinSquare.existsMols_of_forall_prime_pow_ge`, `LatinSquare.existsMols_two_of_not_two_mod_four`, `LatinSquare.existsMols_four_of_coprime_six`, `LatinSquare.existsIdempotentMols_two_of_prime_pow`)**: Lindner--Rodger idempotent extraction from `μ + 1` MOLS, Galois-field prime-power families, MacNeish's Kronecker-product bound across prime-power factors, and existence of two MOLS of order `n` whenever `n % 4 ≠ 2`.
4. **Non-vacuity and separation witnesses (`LatinSquare.exists_isIdempotent_and_not_finThree`, `LatinSquare.not_existsMols_two_two`, `LatinSquare.not_existsIdempotentMols_one_two`, `LatinSquare.existsIdempotentMols_two_four`)**: positive and negative witnesses on small finite orders.

**Main declarations**

- `LatinSquare.congr_refl`, `LatinSquare.congr_symm_congr`, `LatinSquare.congr_congr_symm`, `LatinSquare.orthogonal_congr_iff`, `LatinSquare.areMutuallyOrthogonal_congr_iff`: inverse and two-way equivalence transport laws extending `LatinSquare.congr` (`Configuration.MOLS`).
- `LatinSquare.IsIdempotent`, `LatinSquare.isIdempotent_def`, `LatinSquare.isIdempotent_iff`, `LatinSquare.IsIdempotent.prod`, `LatinSquare.isIdempotent_prod_iff`, `LatinSquare.IsIdempotent.congr`, `LatinSquare.isIdempotent_congr_iff`: idempotent Latin squares and their product and equivalence laws.
- `LatinSquare.ExistsMols`, `LatinSquare.ExistsIdempotentMols`, `LatinSquare.existsMols_iff_of_equiv`, `LatinSquare.existsIdempotentMols_iff_of_equiv`, `LatinSquare.existsMols_iff_of_card`, `LatinSquare.existsIdempotentMols_iff_of_card`: MOLS existence predicates and cardinality transport.
- `LatinSquare.exists_areMutuallyOrthogonal_isIdempotent_of_succ`, `LatinSquare.existsIdempotentMols_of_existsMols_succ`: Lindner--Rodger idempotent reduction.
- `LatinSquare.existsMols_prime_pow`, `LatinSquare.existsMols_prod`, `LatinSquare.existsIdempotentMols_prod`, `LatinSquare.existsMols_of_forall_prime_pow_ge`, `LatinSquare.existsMols_two_of_not_two_mod_four`, `LatinSquare.existsMols_four_of_coprime_six`, `LatinSquare.existsIdempotentMols_two_of_prime_pow`: MacNeish prime-power product bounds.
- `LatinSquare.exists_isIdempotent_and_not_finThree`, `LatinSquare.not_existsMols_two_two`, `LatinSquare.not_existsIdempotentMols_one_two`, `LatinSquare.existsIdempotentMols_two_four`: non-vacuity and obstruction witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Idempotent mutually orthogonal Latin squares, product constructions, and MacNeish lower bounds. (44 declarations; MacNeish 1922; Wilson 1974; Mann 1942)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [MacNeish 1922](https://doi.org/10.2307/1967920), *Euler Squares*; [Wilson 1974](https://doi.org/10.1016/0012-365x(74)90148-4), *Concerning the number of mutually orthogonal latin squares*; [Mann 1942](https://doi.org/10.1214/aoms/1177731539), *The Construction of Orthogonal Latin Squares*


### Latin Interchanges, Parastrophy of Partial Latin Squares, and Largest Critical Sets

`PaperLib.Combinatorics.LatinSquare.Interchange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Interchange.lean) · 66 public theorems · 14 definitions · 1,047 lines

Combinatorial infrastructure for symbol-position counting, partial-array parastrophy, symmetry and total symmetry, largest critical-set sizes (`lcs`, `lcsOrder`), Latin interchanges (disjoint mates), the interchange characterization of critical sets, and minimum degree/volume bounds. All results are proved under standard Lean axioms.

**Main declarations**

- `LatinSquare.symbolCells`, `LatinSquare.card_symbolCells_le`, `LatinSquare.sum_card_symbolCells_eq_filledCellCount`, `LatinSquare.rowColSymbolUnionCard`.
- `LatinSquare.partialTripleSet`, `LatinSquare.parastrophyPartial`, `LatinSquare.IsPartialLatinSquare.parastrophyPartial_eq_some_iff`, `LatinSquare.IsPartialLatinSquare.parastrophyPartial`, `LatinSquare.PartialExtends.parastrophyPartial`, `LatinSquare.parastrophyPartial_one`, `LatinSquare.parastrophyPartial_mul`, `LatinSquare.IsPartialLatinSquare.filledCellCount_parastrophyPartial`, `LatinSquare.parastrophy_isDefiningSet_iff`, `LatinSquare.parastrophy_isCriticalSet_iff`.
- `LatinSquare.IsSymmetric`, `LatinSquare.isSymmetric_iff_transpose_eq`, `LatinSquare.isSymmetric_add`, `LatinSquare.IsTotallySymmetric`, `LatinSquare.isTotallySymmetric_iff_forall`, `LatinSquare.IsTotallySymmetricPartial`.
- `LatinSquare.lcs`, `LatinSquare.lcsOrder`, `LatinSquare.lcs_le_card_sq`, `LatinSquare.filledCellCount_le_lcs_of_isCriticalSet`, `LatinSquare.exists_isCriticalSet_filledCellCount_eq_lcs`, `LatinSquare.scs_le_lcs`, `LatinSquare.Isotopism.lcs_eq`, `LatinSquare.Isotopic.lcs_eq`, `LatinSquare.parastrophy_lcs`, `LatinSquare.lcs_le_lcsOrder`, `LatinSquare.lcs_le_lcsOrder_card`, `LatinSquare.exists_latinSquare_lcs_eq_lcsOrder`, `LatinSquare.le_lcsOrder_of_isCriticalSet`, `LatinSquare.scsOrder_le_lcsOrder`, `LatinSquare.lcsOrder_zero`, `LatinSquare.lcsOrder_one`, `LatinSquare.lcsOrder_two`.
- `LatinSquare.IsDisjointMate`, `LatinSquare.IsDisjointMate.symm`, `LatinSquare.isDisjointMate_iff_isLatinTrade`, `LatinSquare.IsLatinInterchange`, `LatinSquare.diffPartial`, `LatinSquare.overridePartial`, `LatinSquare.IsLatinInterchangeIn`, `LatinSquare.isDisjointMate_diffPartial`, `LatinSquare.isLatinSquare_overridePartial`, `LatinSquare.overridePartial_ne_of_isSome`, `LatinSquare.diffPartial_overridePartial`, `LatinSquare.isLatinInterchangeIn_iff_exists_ne_diffPartial`, `LatinSquare.isCriticalSet_iff_interchange`, `LatinSquare.two_le_card_row_of_isDisjointMate`, `LatinSquare.two_le_card_col_of_isDisjointMate`, `LatinSquare.two_le_card_symbolCells_of_isDisjointMate`, `LatinSquare.four_le_filledCellCount_of_isLatinInterchange`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Latin interchanges, partial parastrophy, symmetry, and largest critical-set characterizations. (66 declarations; Cavenagh 2008; Bate & van Rees 1999; Cooper, Donovan & Seberry 1991)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Cavenagh 2008](https://doi.org/10.2478/s12175-008-0103-2), *The theory and application of latin bitrades: A survey*; [Bate & van Rees 1999](https://openalex.org/W1688802102), *The Size of the Smallest Strong Critical Set in a Latin Square*; [Cooper, Donovan & Seberry 1991](https://openalex.org/W1580101270), *Latin squares and critical sets of minimal size*


### Extremal Isotopism Violation Balancing and Pullback Reduction

`PaperLib.Combinatorics.LatinSquare.IsotopeBalance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/IsotopeBalance.lean) · 25 public theorems · 6 definitions · 624 lines

This module develops violation-count invariants for a bundled `LatinSquare α` against a forbidden-symbol list array `A : α → α → Finset α`, proves an extremal transposition-averaging bound showing that minimizing total violations over all isotopisms `(σR, σC, σS)` bounds every row, column, and symbol violation count by `2 * k` whenever `IsBoundedForbiddenArray k A`, and packages the isotopic pullback reduction for restricted partial Latin square completion:

1. **Total, row, column, and symbol violation counts (`LatinSquare.arrayViolationCount`, `LatinSquare.arrayRowViolations`, `LatinSquare.arrayColViolations`, `LatinSquare.arraySymViolations`)**: fiber decompositions of `arrayViolationCount` along rows, columns, and symbols, and vanishing characterization `arrayViolationCount = 0 ↔ AvoidsArray`.
2. **Extremal isotopism balancing (`LatinSquare.exists_isotopicMap_violations_le_two_mul`)**: choosing `(σR, σC, σS)` of minimum total violation count and averaging single-transposition perturbations in each coordinate yields `≤ 2 * k` violations in every row, column, and symbol.
3. **Isotopic pullback of partial squares and forbidden arrays (`LatinSquare.isotopicPullbackPartial`, `LatinSquare.isotopicPullbackArray`, `LatinSquare.exists_isotopicPullback_bounded_violations`)**: pulling `(P, A)` back to template coordinates preserves partial Latinity, row/column/symbol fill bounds, `k`-boundedness, and compatibility while reducing template violations per row, column, and symbol to at most `2 * k`.

**Main declarations**

- `LatinSquare.arrayViolationCount`, `LatinSquare.arrayRowViolations`, `LatinSquare.arrayColViolations`, `LatinSquare.arraySymViolations`: total and line/symbol forbidden-entry counts of a Latin square against a list array.
- `LatinSquare.arrayViolationCount_eq_zero_iff`, `LatinSquare.sum_arrayRowViolations`, `LatinSquare.sum_arrayColViolations`, `LatinSquare.sum_arraySymViolations`: zero-violation equivalence and row, column, and symbol partition identities.
- `LatinSquare.isotopicMap_comp_perm`, `LatinSquare.exists_isotopicMap_violations_le_two_mul`: composition law for `isotopicMap` and extremal `2 * k` line/symbol balancing theorem.
- `LatinSquare.isotopicPullbackPartial`, `LatinSquare.isotopicPullbackArray`, `LatinSquare.exists_isotopicPullback_bounded_violations`: coordinate pullback and template-aligned reduction for restricted completion.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Extremal isotopism violation balancing and pullback reduction against forbidden symbol arrays. (25 declarations; Andrén, Casselgren & Markström 2019; Cutler & Öhman 2006; Chetwynd & Rhodes 1997)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Andrén, Casselgren & Markström 2019](https://doi.org/10.1017/s096354831800055x), *Restricted completion of sparse partial Latin squares*; [Cutler & Öhman 2006](https://doi.org/10.37236/1073), *Latin Squares with Forbidden Entries*; [Chetwynd & Rhodes 1997](https://doi.org/10.1016/s0012-365x(96)00354-8), *Avoiding partial Latin squares and intricacy*


### Latin Trades, Intercalate Blocks, and Circulant Base Rows

`PaperLib.Combinatorics.LatinSquare.LatinTrade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/LatinTrade.lean) · 84 public theorems · 16 definitions · 838 lines

Foundational combinatorics of partial array shapes and volumes, `I`-way and `k`-homogeneous Latin trades, `|ι|`-intercalate blocks and partitions, and circulant base-row constructions under standard Lean axioms.

**Main declarations**

- `LatinTrade.partialShape`, `LatinTrade.partialShapeFinset`, `LatinTrade.partialVolume`, `LatinTrade.partialRowSymbols`, `LatinTrade.partialRowSymbolFinset`, `LatinTrade.partialColSymbols`, `LatinTrade.partialColSymbolFinset`: filled shape, volume, and row/column symbol sets.
- `LatinTrade.IsLatinTrade`, `LatinTrade.IsHomogeneousLatinTrade`, `LatinTrade.ExistsHomogeneousLatinTrade`, `LatinTrade.ExistsHomogeneousLatinTradeOn`: Latin trade predicates, transport, volume `k * |α|`, and degree bound `|ι| ≤ k`.
- `LatinTrade.restrictBlock`, `LatinTrade.IsIntercalateBlock`, `LatinTrade.IsLatinTrade.isIntercalateBlock_of_card`, `LatinTrade.HasIntercalatePartition`, `LatinTrade.HasIntercalatePartition.dvd_card`: `|ι|`-intercalate blocks and block partitions.
- `LatinTrade.circulantTrade`, `LatinTrade.isHomogeneousLatinTrade_circulantTrade`, `LatinTrade.not_isPartialLatinSquare_circulantTrade_of_missing_inj`, `LatinTrade.existsHomogeneousLatinTrade_two_of_consecSums`: circulant base-row criterion, sharpness counterexample, and consecutive-sums bitrades.
- `LatinTrade.intercalateFinThree`, `LatinTrade.hasIntercalatePartition_intercalateFinThree`, `LatinTrade.not_isIntercalateBlock_const_finThree`, `LatinTrade.not_existsHomogeneousLatinTrade_three_two_three`: finite witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Latin trades, intercalate blocks and partitions, homogeneous trades, and circulant base rows. (84 declarations; Cavenagh 2008; Cavenagh, Donovan & Drápal 2005; Cavenagh, Donovan & Yazıcı 2006)

**Sources**: [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Cavenagh 2008](https://doi.org/10.2478/s12175-008-0103-2), *The theory and application of latin bitrades: A survey*; [Cavenagh, Donovan & Drápal 2005](https://doi.org/10.1016/j.disc.2005.04.021), *3-Homogeneous latin trades*; [Cavenagh, Donovan & Yazıcı 2006](https://doi.org/10.1016/j.disc.2006.05.006), *Minimal homogeneous latin trades*


### MOLS Completion at Deficiency One and Deficiency Two (Shrikhande's Theorem)

`PaperLib.Combinatorics.LatinSquare.MolsCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/MolsCompletion.lean) · 18 public theorems · 3 definitions · 1,341 lines

Extension and completion theorems for finite families of mutually orthogonal Latin squares (MOLS) of deficiency `1` (`n - 2` MOLS of order `n` extend to `n - 1` MOLS for all `n`) and deficiency `2` (Shrikhande's 1961 theorem: `n - 3` MOLS of order `n` extend to `n - 1` MOLS whenever `n ≠ 4`), together with the sharpness witness `LatinSquare.add (ZMod 4)` showing the exclusion `n ≠ 4` is necessary:

1. **Deficiency-`1` completion (`exists_orthogonal_mate_reducedRow_of_card_sub_two`, `exists_orthogonal_mate_of_card_sub_two`, `exists_extend_mols_sub_two_to_sub_one`)**: elementary pigeonhole construction completing any `|α| - 2` MOLS on a finite carrier `α` to `|α| - 1` MOLS.
2. **Parallel classes and non-collinearity strongly regular graph (`molsLineVal`, `nonCollinearGraph`, `isRegularOfDegree_nonCollinearGraph`, `card_commonNeighbors_nonCollinearGraph_of_adj`, `card_commonNeighbors_nonCollinearGraph_of_not_adj`, `isSRGWith_nonCollinearGraph`)**: the `(n - 1)` parallel classes of `α × α` induced by `n - 3` MOLS and the strongly regular graph `nonCollinearGraph F` with parameters `(n^2, 2(n - 1), n - 2, 2)` for `n ≥ 3`.
3. **Shrikhande's clique theorem and deficiency-`2` completion (`isClique_commonNeighbors_nonCollinearGraph`, `exists_two_orthogonal_mates_of_card_sub_three`, `exists_extend_mols_sub_three_to_sub_one`)**: for `n ≥ 5`, every neighborhood `N(p)` in `nonCollinearGraph F` decomposes as `K_{n-1} ⊔ K_{n-1}`, yielding two orthogonal `n`-clique partitions and hence two mutually orthogonal extensions; small cases `n ≤ 3` are handled by vacuity and finite-field constructions.
4. **Sharpness at order `4` (`not_exists_extend_add_zmod_four`)**: `LatinSquare.add (ZMod 4)` gives a `Fin (4 - 3)` MOLS family on `ZMod 4` admitting no extension to `Fin (4 - 1)`.

**Main declarations**

- `LatinSquare.exists_orthogonal_mate_reducedRow_of_card_sub_two`, `LatinSquare.exists_orthogonal_mate_of_card_sub_two`, `LatinSquare.exists_extend_mols_sub_two_to_sub_one`: deficiency-`1` MOLS completion.
- `LatinSquare.molsLineVal`, `LatinSquare.bijective_molsLineVal_pair`, `LatinSquare.nonCollinearGraph`, `LatinSquare.isRegularOfDegree_nonCollinearGraph`, `LatinSquare.card_commonNeighbors_nonCollinearGraph_of_adj`, `LatinSquare.card_commonNeighbors_nonCollinearGraph_of_not_adj`, `LatinSquare.isSRGWith_nonCollinearGraph`: parallel classes and non-collinearity strongly regular graph of a deficiency-`2` MOLS family.
- `LatinSquare.isClique_commonNeighbors_nonCollinearGraph`, `LatinSquare.exists_two_orthogonal_mates_of_card_sub_three`, `LatinSquare.exists_extend_mols_sub_three_to_sub_one`: Shrikhande's 1961 completion theorem for deficiency-`2` MOLS (`n ≠ 4`).
- `LatinSquare.not_exists_extend_add_zmod_four`: sharpness counterexample at order `4`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for MOLS completion at deficiency one and Shrikhande's deficiency-two completion theorem. (18 declarations; Shrikhande 1961; Shrikhande 1959; Bose 1963)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Shrikhande 1961](https://openalex.org/W1499767261), *A note on mutually orthogonal latin squares*; [Shrikhande 1959](https://doi.org/10.1214/aoms/1177706207), *The Uniqueness of the L₂ Association Scheme*; [Bose 1963](https://doi.org/10.2140/pjm.1963.13.389), *Strongly regular graphs, partial geometries and partially balanced designs*


### Cyclic Linear Starters and the Bose--Shrikhande--Parker Theorem

`PaperLib.Combinatorics.LatinSquare.MolsExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/MolsExistence.lean) · 14 public theorems · 3 definitions · 710 lines

This module formalizes the cyclic linear-starter construction for pairs of orthogonal Latin squares inside `namespace LatinSquare`, instantiates the ten cyclic starters covering orders `10, 14, 18, 22, 26, 30, 34, 38, 42, 46`, and proves the full Bose--Shrikhande--Parker theorem (the disproof of Euler's conjecture): for every natural number `n ∉ {2, 6}`, there exist two orthogonal Latin squares of order `n`.

**Main declarations**

- `LatinSquare.existsMols_two_of_cyclicLinearStarter`: general cyclic linear-starter construction on `ZMod v ⊕ Fin u`.
- `LatinSquare.existsMols_two_10`, `LatinSquare.existsMols_two_14`, `LatinSquare.existsMols_two_18`, `LatinSquare.existsMols_two_22`, `LatinSquare.existsMols_two_26`, `LatinSquare.existsMols_two_30`, `LatinSquare.existsMols_two_34`, `LatinSquare.existsMols_two_38`, `LatinSquare.existsMols_two_42`, `LatinSquare.existsMols_two_46`: verified cyclic starters for the ten exceptional orders below `50`.
- `LatinSquare.exists_orthogonal_latinSquare_of_ne_two_ne_six`: the Bose--Shrikhande--Parker theorem under standard Lean axioms.
- `LatinSquare.existsMols_two_ten_and_not_two`, `LatinSquare.existsMols_two_sixty_two`: concrete non-vacuity and separation witnesses on orders congruent to `2` modulo `4`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Cyclic linear starters and the Bose-Shrikhande-Parker theorem on pairs of orthogonal Latin squares. (14 declarations; Bose, Shrikhande & Parker 1960; Wilson 1974; MacNeish 1922)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Bose, Shrikhande & Parker 1960](https://doi.org/10.4153/cjm-1960-016-5), *Further Results on the Construction of Mutually Orthogonal Latin Squares and the Falsity of Euler's Conjecture*; [Wilson 1974](https://doi.org/10.1016/0012-365x(74)90148-4), *Concerning the number of mutually orthogonal latin squares*; [MacNeish 1922](https://doi.org/10.2307/1967920), *Euler Squares*


### Reduced Squares, Transversal Separation, and Isotopy Classification of Order-4 Latin Squares

`PaperLib.Combinatorics.LatinSquare.Order4` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Order4.lean) · 53 public theorems · 6 definitions · 576 lines

Complete classification of reduced Latin squares of order `4` (`4` reduced squares on `Fin 4`) and isotopy classes of Latin squares of order `4` (`2` isotopy classes: the cyclic group $\mathbb{Z}/4\mathbb{Z}$ Cayley table and the Klein four-group $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ Cayley table), together with general isotopy invariance of transversals, transversal and orthogonal-mate separation of the two order-`4` classes, and anchored isotopisms fixing column `0` and symbol `0`.

**Main declarations**

- `LatinSquare.Isotopism.hasTransversal_iff`, `LatinSquare.Isotopic.hasTransversal_iff`, `LatinSquare.isotopicMap_refl`, `LatinSquare.isotopicMap_isotopicMap`, `LatinSquare.exists_isotopicMap_isReducedAt_fixing`: isotopy invariance of `HasTransversal`, composition laws for `isotopicMap`, and reduction at `e` via an `isotopicMap` with identity column permutation and symbol permutation fixing `e`.
- `LatinSquare.order4RepOneTable`, `LatinSquare.order4Rep`, `LatinSquare.order4Rep_zero_def`, `LatinSquare.order4Rep_one_def`, `LatinSquare.order4Rep_zero_apply`, `LatinSquare.order4Rep_one_apply`, `LatinSquare.isReducedAt_order4Rep`, `LatinSquare.transpose_order4Rep`, `LatinSquare.order4Rep_injective`: the two canonical reduced order-`4` isotopy representatives on `Fin 4`.
- `LatinSquare.order4ReducedTwoTable`, `LatinSquare.order4ReducedThreeTable`, `LatinSquare.order4Reduced`, `LatinSquare.isReducedAt_order4Reduced`, `LatinSquare.order4Reduced_injective`, `LatinSquare.isReducedAt_zero_iff_mem_range_order4Reduced`, `LatinSquare.existsUnique_eq_order4Reduced_of_isReducedAt`, `LatinSquare.conjIsotopism_order4Reduced_two`, `LatinSquare.conjIsotopism_order4Reduced_three`: the `4` reduced Latin squares on `Fin 4` and diagonal conjugations to `order4Rep 0`.
- `LatinSquare.not_hasTransversal_order4Rep_zero`, `LatinSquare.not_exists_orthogonal_order4Rep_zero`, `LatinSquare.not_hasTransversal_transpose_order4Rep_zero`, `LatinSquare.not_exists_row_transversal_order4Rep_zero`, `LatinSquare.isTransversal_order4Rep_one`, `LatinSquare.hasTransversal_order4Rep_one`, `LatinSquare.order4RepOneMate`, `LatinSquare.orthogonal_order4Rep_one_mate`, `LatinSquare.exists_orthogonal_order4Rep_one`, `LatinSquare.not_isotopic_order4Rep_zero_one`: transversal and orthogonal-mate separation of `order4Rep 0` and `order4Rep 1`.
- `LatinSquare.exists_isotopicMap_order4Rep_fixing_zero`, `LatinSquare.exists_isotopism_order4Rep_fixing_zero`, `LatinSquare.exists_isotopic_order4Rep`, `LatinSquare.existsUnique_isotopic_order4Rep`, `LatinSquare.existsUnique_isotopic_order4Rep_of_card_eq`: anchored normalization fixing column `0` and symbol `0` and complete order-`4` isotopy classification.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Reduced squares, transversal separation, and isotopy classification of order-4 Latin squares. (53 declarations; Norton 1939; McKay, Meynert & Myrvold 2006)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Norton 1939](https://doi.org/10.1111/j.1469-1809.1939.tb02214.x), *The 7 × 7 Squares*; [McKay, Meynert & Myrvold 2006](https://doi.org/10.1002/jcd.20105), *Small latin squares, quasigroups, and loops*


### Isotopy Invariants and Complete Isotopy Classification of Order-5 Latin Squares

`PaperLib.Combinatorics.LatinSquare.Order5` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Order5.lean) · 23 public theorems · 5 definitions · 834 lines

This module introduces diagonal conjugation and intercalates (`2 × 2` Latin subsquares) as general isotopy invariants on `LatinSquare α`, and proves the complete isotopy classification of Latin squares of order `5`: every Latin square on a `5`-element carrier is isotopic to a unique representative among `LatinSquare.order5Rep 0` (the cyclic group $\mathbb{Z}/5\mathbb{Z}$ addition table, which is intercalate-free) and `LatinSquare.order5Rep 1` (the non-cyclic reduced order-`5` Latin square, which contains an intercalate).

**Main declarations**

- `LatinSquare.conjIsotopism`, `LatinSquare.conjIsotopism_def`, `LatinSquare.conjIsotopism_apply`, `LatinSquare.isotopic_conjIsotopism`, `LatinSquare.IsReducedAt.conjIsotopism`: diagonal conjugation of a Latin square by a permutation `σ : Equiv.Perm α`, preserving isotopy and reduction at fixed points of `σ`.
- `LatinSquare.HasIntercalate`, `LatinSquare.hasIntercalate_def`, `LatinSquare.hasIntercalate_iff`, `LatinSquare.Isotopism.hasIntercalate_iff`, `LatinSquare.Isotopic.hasIntercalate_iff`, `LatinSquare.hasIntercalate_add_zmodTwo`, `LatinSquare.not_hasIntercalate_add_zmodThree`: existence of a `2 × 2` Latin subsquare (intercalate), its invariance under isotopy, and nontrivial positive and negative witnesses on `ZMod 2` and `ZMod 3`.
- `LatinSquare.order5Rep`, `LatinSquare.order5Rep_zero_def`, `LatinSquare.order5Rep_one_def`, `LatinSquare.order5Rep_zero_apply`, `LatinSquare.order5Rep_one_apply`, `LatinSquare.isReducedAt_order5Rep`, `LatinSquare.not_hasIntercalate_order5Rep_zero`, `LatinSquare.hasIntercalate_order5Rep_one`, `LatinSquare.not_isotopic_order5Rep_zero_one`: the two canonical reduced isotopy representatives on `Fin 5`, separated by `HasIntercalate`.
- `LatinSquare.exists_isotopic_order5Rep`, `LatinSquare.existsUnique_isotopic_order5Rep`, `LatinSquare.existsUnique_isotopic_order5Rep_of_card_eq`: complete isotopy classification of all Latin squares on `Fin 5` and on arbitrary finite carriers of cardinality `5`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Isotopy invariants, intercalate counts, and complete isotopy classification of order-5 Latin squares. (23 declarations; Norton 1939; McKay, Meynert & Myrvold 2006)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Norton 1939](https://doi.org/10.1111/j.1469-1809.1939.tb02214.x), *The 7 × 7 Squares*; [McKay, Meynert & Myrvold 2006](https://doi.org/10.1002/jcd.20105), *Small latin squares, quasigroups, and loops*


### Isotopy Classification of Order-6 Latin Squares

`PaperLib.Combinatorics.LatinSquare.Order6` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Order6.lean) · 9 public theorems · 39 definitions · 1,365 lines

Complete classification of Latin squares of order `6` up to isotopy into `22` pairwise non-isotopic classes on `LatinSquare (Fin 6)`, together with the transfer to arbitrary finite carriers of cardinality `6`.

**Main declarations**

- `LatinSquare.order6Rep`: the `22` canonical reduced order-`6` isotopy class representatives `Fin 22 → LatinSquare (Fin 6)`, indexed to match the McKay / Matolcsi–Weiner catalogue $S_1^{(6)}, \dots, S_{22}^{(6)}$ with `order6Rep 1 = LatinSquare.add (Fin 6)` ($\mathbb{Z}_6$) and `order6Rep 3` the Cayley table of $S_3$.
- `LatinSquare.order6RepTable`: explicit entry table `Fin 22 → Fin 6 → Fin 6 → Fin 6` of `order6Rep`.
- `LatinSquare.isReducedAt_order6Rep`: every `order6Rep k` is reduced at `0 : Fin 6`.
- `LatinSquare.order6Rep_one_eq_add`: `order6Rep 1 = LatinSquare.add (Fin 6)`.
- `LatinSquare.exists_isotopic_order6Rep`: every `L : LatinSquare (Fin 6)` is isotopic to `order6Rep k` for some `k : Fin 22`.
- `LatinSquare.exists_isotopic_order6Rep_of_card_eq`: every `L : LatinSquare α` on a finite carrier of cardinality `6` is isotopic to `order6Rep k` for some `k : Fin 22`.
- `LatinSquare.not_isotopic_order6Rep`: distinct indices `j ≠ k` in `Fin 22` yield non-isotopic representatives `¬ (order6Rep j).Isotopic (order6Rep k)`.
- `LatinSquare.existsUnique_isotopic_order6Rep`, `LatinSquare.existsUnique_isotopic_order6Rep_of_card_eq`: exact classification giving a unique `k : Fin 22` up to isotopy.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Complete classification of order-6 Latin squares into twenty-two isotopy classes. (9 declarations; Fisher & Yates 1934; Norton 1939; McKay, Meynert & Myrvold 2006)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Fisher & Yates 1934](https://doi.org/10.1017/s0305004100012731), *The 6 × 6 Latin squares*; [Norton 1939](https://doi.org/10.1111/j.1469-1809.1939.tb02214.x), *The 7 × 7 Squares*; [McKay, Meynert & Myrvold 2006](https://doi.org/10.1002/jcd.20105), *Small latin squares, quasigroups, and loops*


### Orthogonal Arrays, Autotopy Groups, MOLS Equivalences, and the MacNeish–Mann Bound

`PaperLib.Combinatorics.LatinSquare.OrthogonalArray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/OrthogonalArray.lean) · 99 public theorems · 37 definitions · 1,141 lines

Flags: 2 formalization caveats

General matrix orthogonal arrays (`LatinSquare.IsOrthogonalArray`), strength-`2` index-`1` projection-family orthogonal arrays (`LatinSquare.OrthogonalArray2`) with their isotopisms and autotopy groups, constructive bridges to homogeneous and heterogeneous mutually orthogonal Latin squares, and the Bose–Shrikhande and MacNeish–Mann lower bounds on `LatinSquare.maxMOLS`.

**Main declarations**

- `LatinSquare.IsOrthogonalArray`, `LatinSquare.isOrthogonalArray_iff_of_finite`, `LatinSquare.isOrthogonalArray_iff_card_filter`, `LatinSquare.IsOrthogonalArray.card_eq`, `LatinSquare.IsOrthogonalArray.nat_card_eq`, `LatinSquare.exists_isOrthogonalArray_and_not_zmodThree`.
- `LatinSquare.fin_zero_ne_one`, `LatinSquare.OrthogonalArray2`, `LatinSquare.OrthogonalArray2.pairEquiv`, `LatinSquare.OrthogonalArray2.nat_card_S`, `LatinSquare.OrthogonalArray2.nonempty_S`, `LatinSquare.OrthogonalArray2.π_surjective`, `LatinSquare.OrthogonalArray2.tupleEmbed`, `LatinSquare.OrthogonalArray2.tupleEmbed_injective`, `LatinSquare.OrthogonalArray2.isOrthogonalArray_of_equiv`, `LatinSquare.OrthogonalArray2.prod`, `LatinSquare.OrthogonalArray2.pi`.
- `LatinSquare.OrthogonalArray2.Isotopism`, `LatinSquare.OrthogonalArray2.Isotopism.ext_σ`, `LatinSquare.OrthogonalArray2.Isotopism.ext_pair`, `LatinSquare.OrthogonalArray2.Isotopic`, `LatinSquare.OrthogonalArray2.isotopic_equivalence`, `LatinSquare.OrthogonalArray2.isotopicSetoid`, `LatinSquare.OrthogonalArray2.Autotopy`, `LatinSquare.OrthogonalArray2.mem_autotopy_iff`, `LatinSquare.OrthogonalArray2.instMulActionAutotopyS`, `LatinSquare.OrthogonalArray2.π_smul`, `LatinSquare.OrthogonalArray2.autotopyEquivSelfIsotopism`, `LatinSquare.OrthogonalArray2.pair_restrict_injective`, `LatinSquare.OrthogonalArray2.Isotopism.autotopyMulEquiv`.
- `LatinSquare.HetMOLS`, `LatinSquare.HetMOLS.Isotopism`, `LatinSquare.HetMOLS.Isotopic`, `LatinSquare.HetMOLS.toOA`, `LatinSquare.OrthogonalArray2.toHetMOLS`, `LatinSquare.HetMOLS.isotopismEquiv`, `LatinSquare.HetMOLS.isotopic_iff_toOA_isotopic`, `LatinSquare.hetMOLSQuotientEquiv`, `LatinSquare.OrthogonalArray2.ofMOLS`, `LatinSquare.OrthogonalArray2.toMOLS`, `LatinSquare.OrthogonalArray2.areMutuallyOrthogonal_toMOLS`, `LatinSquare.OrthogonalArray2.isotopismOfMOLSToMOLS`, `LatinSquare.OrthogonalArray2.isotopismToMOLS`.
- `LatinSquare.molsSet`, `LatinSquare.maxMOLS`, `LatinSquare.bddAbove_molsSet`, `LatinSquare.maxMOLS_le_sub_one`, `LatinSquare.le_maxMOLS_of_areMutuallyOrthogonal`, `LatinSquare.exists_areMutuallyOrthogonal_maxMOLS`, `LatinSquare.maxMOLS_prime_pow`, `LatinSquare.maxMOLS_two`, `LatinSquare.min_maxMOLS_le_maxMOLS_mul`, `LatinSquare.le_maxMOLS_prod`, `LatinSquare.macneishBound`, `LatinSquare.primeFactors_nonempty_of_two_le`, `LatinSquare.macneishBound_le_pow_sub_one`, `LatinSquare.exists_primeFactor_macneishBound_eq`, `LatinSquare.macneishBound_le_maxMOLS`, `LatinSquare.macneishBound_105`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Matrix and projection orthogonal arrays, autotopy equivalences, and MacNeish-Mann bounds. (99 declarations; Bush 1952; MacNeish 1922; Mann 1942)

**Sources**: [Hedayat, Sloane & Stufken 1999](https://doi.org/10.1007/978-1-4612-1478-6), *Orthogonal Arrays*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Bush 1952](https://doi.org/10.1214/aoms/1177729387), *Orthogonal Arrays of Index Unity*; [MacNeish 1922](https://doi.org/10.2307/1967920), *Euler Squares*; [Mann 1942](https://doi.org/10.1214/aoms/1177731539), *The Construction of Orthogonal Latin Squares*


### Transversals, the Additive Group Delta-Lemma, and Mutually Orthogonal Latin Squares

`PaperLib.Combinatorics.LatinSquare.Orthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Orthogonality.lean) · 54 public theorems · 8 definitions · 748 lines

This module develops transversals, orthogonal pairs, and mutually orthogonal families of Latin squares on arbitrary (finite or infinite) carriers, together with algebraic obstructions and constructions:

1. **Transversals, orthogonality, and mutually orthogonal families (`IsLatinTransversal`, `AreOrthogonalArrays`, `LatinSquare.IsTransversal`, `LatinSquare.HasTransversal`, `LatinSquare.Orthogonal`, `LatinSquare.AreMutuallyOrthogonal`)**: column-selection transversals, bijectivity of the joint superposition map `(x, y) ↦ (L₁ x y, L₂ x y)`, finite injectivity and surjectivity criteria (`areOrthogonalArrays_iff_injective`, `areOrthogonalArrays_iff_surjective`), and pairwise orthogonal families.
2. **Additive group $\Delta$-lemma and Euler's even-cyclic obstruction (`sum_univ_eq_zero_of_isLatinTransversal_add`, `sum_univ_zmod_even_eq`, `sum_univ_zmod_even_ne_zero`, `LatinSquare.not_hasTransversal_add_zmod_even`, `LatinSquare.not_exists_orthogonal_add_zmod_even`, `LatinSquare.not_hasTransversal_of_card_eq_two`, `LatinSquare.not_orthogonal_of_card_eq_two`)**: vanishing of $\sum_{a \in A} a$ whenever the addition table of a finite abelian group `A` admits a transversal, non-vanishing sum $k + 1 \ne 0$ in `ZMod (2 * k + 2)`, absence of transversals and orthogonal mates for cyclic addition squares of positive even order, and impossibility of transversals or orthogonal Latin squares on any `2`-element carrier.
3. **Symmetry, irreflexivity, isotopic invariance, and transversal-partition equivalence (`AreOrthogonalArrays.symm`, `not_areOrthogonalArrays_self`, `AreOrthogonalArrays.comp_perm`, `LatinSquare.Orthogonal.isotopicMap`, `LatinSquare.Orthogonal.isTransversal_ldiv`, `LatinSquare.orthogonalMateOfTransversals`, `LatinSquare.exists_orthogonal_iff_exists_transversal_partition`)**: invariance of orthogonality under coordinate swaps, simultaneous coordinate permutations, and independent symbol permutations, irreflexivity on nontrivial carriers, and the exact equivalence between orthogonal mates of `L₁` and row-bijective families of transversals of `L₁`.
4. **Sharp MOLS upper bound, MacNeish's Kronecker product, and linear field families (`LatinSquare.card_add_one_le_of_areMutuallyOrthogonal`, `AreOrthogonalArrays.prod`, `LatinSquare.Orthogonal.prod`, `LatinSquare.AreMutuallyOrthogonal.prod`, `LatinSquare.linearField`, `LatinSquare.orthogonal_linearField`, `LatinSquare.areMutuallyOrthogonal_linearField`, `LatinSquare.areMutuallyOrthogonal_linearField_and_nat_card_eq`, `LatinSquare.exists_areMutuallyOrthogonal_card_add_one_eq`)**: the bound `Fintype.card ι + 1 ≤ Fintype.card α` for mutually orthogonal families on a finite nontrivial carrier, preservation of orthogonality under direct products, and the `Kˣ`-indexed linear family `x, y ↦ a * x + y` over any field `K` attaining `|Kˣ| + 1 = |K|` on finite fields.

**Main declarations**

- `IsLatinTransversal`, `AreOrthogonalArrays`, `areOrthogonalArrays_iff_injective`, `areOrthogonalArrays_iff_surjective`: unbundled transversal and orthogonality predicates and finite criteria.
- `LatinSquare.IsTransversal`, `LatinSquare.HasTransversal`, `LatinSquare.Orthogonal`, `LatinSquare.AreMutuallyOrthogonal`: bundled transversal, orthogonality, and MOLS predicates.
- `sum_univ_eq_zero_of_isLatinTransversal_add`, `LatinSquare.sum_univ_eq_zero_of_hasTransversal_add`, `sum_univ_zmod_even_eq`, `sum_univ_zmod_even_ne_zero`, `LatinSquare.not_hasTransversal_add_zmod_even`, `LatinSquare.not_exists_orthogonal_add_zmod_even`, `LatinSquare.not_hasTransversal_of_card_eq_two`, `LatinSquare.not_orthogonal_of_card_eq_two`: Hall--Paige additive $\Delta$-lemma, even cyclic obstruction, and order-`2` impossibility.
- `AreOrthogonalArrays.symm`, `areOrthogonalArrays_comm`, `not_areOrthogonalArrays_self`, `AreOrthogonalArrays.comp_perm`, `LatinSquare.Orthogonal.symm`, `LatinSquare.orthogonal_comm`, `LatinSquare.not_orthogonal_self`, `LatinSquare.Orthogonal.isotopicMap`: symmetry, irreflexivity, and isotopic invariance of orthogonality.
- `LatinSquare.Orthogonal.isTransversal_ldiv`, `LatinSquare.Orthogonal.hasTransversal`, `LatinSquare.orthogonalMateOfTransversals`, `LatinSquare.orthogonal_orthogonalMateOfTransversals`, `LatinSquare.exists_orthogonal_iff_exists_transversal_partition`: two-way correspondence between orthogonal mates and transversal partitions on arbitrary carriers.
- `LatinSquare.card_add_one_le_of_areMutuallyOrthogonal`, `AreOrthogonalArrays.prod`, `LatinSquare.Orthogonal.prod`, `LatinSquare.AreMutuallyOrthogonal.prod`, `LatinSquare.linearField`, `LatinSquare.orthogonal_linearField`, `LatinSquare.areMutuallyOrthogonal_linearField`, `LatinSquare.areMutuallyOrthogonal_linearField_and_nat_card_eq`, `LatinSquare.exists_areMutuallyOrthogonal_card_add_one_eq`: sharp MOLS bound, MacNeish product theorem, and complete linear field MOLS family attaining the upper bound.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Transversals, additive group delta obstructions, and mutually orthogonal Latin squares. (54 declarations; Hall & Paige 1955; McKay, McLeod & Wanless 2006; Stein 1975)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Hall & Paige 1955](https://doi.org/10.2140/pjm.1955.5.541), *Complete mappings of finite groups*; [McKay, McLeod & Wanless 2006](https://doi.org/10.1007/s10623-006-0012-8), *The number of transversals in a Latin square*; [Stein 1975](https://doi.org/10.2140/pjm.1975.59.567), *Transversals of Latin squares and their generalizations*


### `3`-Orthomorphism Triples, Cyclic Lifting, and Odd-Order `(3, k, k + 1)` Trades

`PaperLib.Combinatorics.LatinSquare.Orthomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Orthomorphism.lean) · 16 public theorems · 4 definitions · 745 lines

Algebraic construction of `(3, |G|, |G| + 1)` homogeneous Latin trades from `3`-orthomorphism triples `(g₀, g₁, g₂)` on finite abelian groups `G` with valid offset triples, together with the `G × ZMod 3` lifting construction, the linear family `[-1, 2, 3]` on `ZMod s` (`gcd(s, 6) = 1`), the base `3`-orthomorphism triple on `ZMod 9`, and the resulting construction of `(3, k, k + 1)` homogeneous Latin trades for every odd `k ≥ 9` under standard Lean axioms.

**Main declarations**

- `LatinTrade.IsThreeOrthomorphismTriple`, `LatinTrade.isThreeOrthomorphismTriple_def`, `LatinTrade.isThreeOrthomorphismTriple_iff`: predicate for a triple of zero-fixing bijections on an abelian group whose orthomorphism differences `x ↦ g r x - x` are bijective and which disagree at all nonzero elements.
- `LatinTrade.ValidOrthomorphismOffsets`, `LatinTrade.validOrthomorphismOffsets_def`, `LatinTrade.validOrthomorphismOffsets_iff`: valid nonzero offset triples `(u₀, u₁, u₂)` supporting border adjunction by an infinite point.
- `LatinTrade.nineOrthTable`, `LatinTrade.nineOrthTable_def`: explicit `3`-orthomorphism table on `ZMod 9`.
- `LatinTrade.existsHomogeneousLatinTrade_three_succ_of_orthomorphism`: construction of a `(3, |G|, |G| + 1)` homogeneous Latin trade from a `3`-orthomorphism triple and valid offsets.
- `LatinTrade.zmod_three_lift_orthomorphism`, `LatinTrade.exists_threeOrthomorphism_mul_three`: `G × ZMod 3` lifting of `3`-orthomorphism triples and valid offset triples.
- `LatinTrade.zmod_coprime_six_orthomorphism`: linear `3`-orthomorphism triple `x ↦ ![-1, 2, 3] r * x` on `ZMod s` for `Nat.Coprime s 6` and `5 ≤ s`, with valid offsets `![-1, 1, 2]` for `11 ≤ s`.
- `LatinTrade.zmod_nine_orthomorphism`: verification of `nineOrthTable` with offsets `![1, 2, 3]` on `ZMod 9`.
- `LatinTrade.existsHomogeneousLatinTrade_three_pred_odd`: existence of a `(3, k, k + 1)` homogeneous Latin trade for every odd `k ≥ 9`.
- `LatinTrade.existsHomogeneousLatinTrade_three_nine_ten`, `LatinTrade.existsHomogeneousLatinTrade_three_eleven_twelve`, `LatinTrade.existsHomogeneousLatinTrade_three_fifteen_sixteen`, `LatinTrade.not_isThreeOrthomorphismTriple_const_zmodThree`, `LatinTrade.not_validOrthomorphismOffsets_zmodFive`: positive and negative finite witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for 3-orthomorphism triples, cyclic lifting, and odd-order homogeneous Latin trades. (16 declarations; Johnson, Dulmage & Mendelsohn 1961; Bagheri Gh., Donovan & Mahmoodian 2012; Cavenagh, Donovan & Drápal 2005)

**Sources**: [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Johnson, Dulmage & Mendelsohn 1961](https://doi.org/10.4153/cjm-1961-031-7), *Orthomorphisms of Groups and Orthogonal Latin Squares. I*; [Bagheri Gh., Donovan & Mahmoodian 2012](https://doi.org/10.1016/j.disc.2012.08.020), *On the existence of 3-way k-homogeneous Latin trades*; [Cavenagh, Donovan & Drápal 2005](https://doi.org/10.1016/j.disc.2005.04.021), *3-Homogeneous latin trades*


### Additive Group Orthomorphisms, Multi-Transversal Prolongation, and Binary-Prime Templates

`PaperLib.Combinatorics.LatinSquare.ProlongedTemplate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/ProlongedTemplate.lean) · 24 public theorems · 10 definitions · 855 lines

This module constructs the prolonged abelian-group template Latin squares underlying sparse restricted completion on arbitrary large finite orders:

1. **Additive group orthomorphisms (`LatinSquare.IsAddOrthomorphism`)**: permutations `φ : G → G` of an additive group `G` for which `g ↦ g + φ g` is also bijective, closed under direct products and `AddEquiv` conjugation, instantiated by `id : ZMod m → ZMod m` for odd `m` and inductively on elementary abelian `2`-groups `Fin D → ZMod 2` for all `D ≥ 2`.
2. **Multi-transversal prolongation (`LatinSquare.prolongTransversalSet`, `LatinSquare.prolongAddLatinSquare`)**: given `hφ : IsAddOrthomorphism φ` on `G`, an injective shift family `b : Fin t → G`, and a corner square `K : LatinSquare (Fin t)`, replacing the `t` pairwise disjoint transversals `{(r, φ r + b l)}` of `LatinSquare.add G` with border symbols `Sum.inr l`, projecting displaced symbols to the right and bottom borders, and placing `K` on the `Fin t × Fin t` corner yields a bundled `LatinSquare (G ⊕ Fin t)`.
3. **Coset-balanced shifts, uniform second-coordinate projection, and binary-prime decomposition (`LatinSquare.cosetBalancedShift`, `LatinSquare.cosetShiftSndSet`, `LatinSquare.exists_binaryPrime_order_decomp`)**: cycling `t` shifts evenly across `ZMod m` confines all shift second coordinates to a subset `cosetShiftSndSet` of cardinality at most `t / m + 1` uniformly across all `ZMod m`-cosets, and decomposing every `n ≥ 262144` as `m * 2 ^ D + t` with `m = 1` or an odd prime `m ∈ [521, 1021]` guarantees `24 * (t / m + 1) ≤ 2 ^ D`.

**Main declarations**

- `LatinSquare.IsAddOrthomorphism`, `LatinSquare.IsAddOrthomorphism.prodMap`, `LatinSquare.IsAddOrthomorphism.conj_addEquiv`, `LatinSquare.isAddOrthomorphism_id_zmod`, `LatinSquare.exists_isAddOrthomorphism_elemAbelianTwo`, `LatinSquare.exists_isAddOrthomorphism_zmod_prod_elemAbelianTwo`.
- `LatinSquare.finCanonicalLatinSquare`, `LatinSquare.prolongTransversalSet`, `LatinSquare.prolongAddLatinSquare`, `LatinSquare.prolongAddLatinSquare_inl_inl_of_not_mem`, `LatinSquare.prolongAddLatinSquare_inl_inl_transversal`, `LatinSquare.prolongAddLatinSquare_inl_inr`, `LatinSquare.prolongAddLatinSquare_inr_inl_transversal`, `LatinSquare.prolongAddLatinSquare_inr_inr`.
- `LatinSquare.cosetBalancedShift`, `LatinSquare.cosetShiftSndSet`, `LatinSquare.injective_cosetBalancedShift`, `LatinSquare.card_cosetShiftSndSet_le`, `LatinSquare.not_mem_prolongTransversalSet_of_sub_notMem`, `LatinSquare.card_prolongTransversal_coset_row_le`, `LatinSquare.card_prolongTransversal_coset_col_le`, `LatinSquare.exists_binaryPrime_order_decomp`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Additive group orthomorphisms, multi-transversal prolongation, and binary-prime template Latin squares. (24 declarations; Johnson, Dulmage & Mendelsohn 1961; Andrén, Casselgren & Markström 2019; Andrén, Casselgren & Öhman 2012)

**Sources**: [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Johnson, Dulmage & Mendelsohn 1961](https://doi.org/10.4153/cjm-1961-031-7), *Orthomorphisms of Groups and Orthogonal Latin Squares. I*; [Andrén, Casselgren & Markström 2019](https://doi.org/10.1017/s096354831800055x), *Restricted completion of sparse partial Latin squares*; [Andrén, Casselgren & Öhman 2012](https://doi.org/10.1017/s0963548312000570), *Avoiding Arrays of Odd Order by Latin Squares*


### Local Column Cycles and Protected Routed Two-Row Exchanges

`PaperLib.Combinatorics.LatinSquare.ProtectedRowSwap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/ProtectedRowSwap.lean) · 18 public theorems · 5 definitions · 533 lines

This module provides the reusable column-cycle and router-chaining primitives for pointwise cell reassignment on a prolonged abelian carrier `(ZMod m × (Fin D → ZMod 2)) ⊕ Fin t`:

1. **Single-column `3`-cycles, `4`-cycles, and Kronecker row-multiset indicators (`LatinSquare.rowInd`, `LatinSquare.colCycle3`, `LatinSquare.colCycle4`)**: Kronecker indicators `rowInd r₀ r s` track row-multiset shifts across all rows uniformly without case-splitting on row coincidences, while `colCycle3` and `colCycle4` execute `3`-row and `4`-row cyclic shifts inside a single column and reconstruct row bijectivity once row multisets cancel.
2. **Locked-cell sparsity and protected router steps (`LatinSquare.IsLockedSparse`, `LatinSquare.IsRouterEndpointReady`, `LatinSquare.exists_protected_routed_twoRowSwap`)**: given a prefix swap list `sw_prev` and a set `P_fut` of at most `10` future router endpoint cells in `G × G`, `exists_protected_routed_twoRowSwap` appends an `A`-avoiding routed two-row exchange disjoint from `locked`, `colSwapCells sw_prev`, and `P_fut`.

**Main declarations**

- `LatinSquare.rowInd`, `LatinSquare.rowInd_self`, `LatinSquare.ValidColSwapList.rowMultiset_rowInd`: Kronecker row-multiset indicators and uniform row-multiset balance equations for valid column-swap lists.
- `LatinSquare.colCycle3`, `LatinSquare.colCycle4`, `LatinSquare.colCycle3_length`, `LatinSquare.colCycle4_length`, `LatinSquare.colCycle3_col`, `LatinSquare.colCycle4_col`, `LatinSquare.colSwapCells_col_eq`, `LatinSquare.colCycle3_cells`, `LatinSquare.colCycle4_cells`, `LatinSquare.applyColSwaps_colCycle3_eval`, `LatinSquare.applyColSwaps_colCycle4_eval`, `LatinSquare.rowMultiset_colCycle3_rowInd`, `LatinSquare.rowMultiset_colCycle4_rowInd`, `LatinSquare.applyColSwaps_congr_col`, `LatinSquare.row_bijective_of_rowMultiset_eq`: local `3`-cycle and `4`-cycle column trades and row-bijectivity recovery.
- `LatinSquare.IsLockedSparse`, `LatinSquare.IsRouterEndpointReady`, `LatinSquare.card_not_isRouterEndpointReady_fixedRow_le`, `LatinSquare.card_not_isRouterEndpointReady_fixedSym_le`, `LatinSquare.exists_protected_routed_twoRowSwap`: locked-cell slice sparsity, router-endpoint readiness bounds, and protected router chaining.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Local column cycles and protected two-row exchange primitives on prolonged abelian templates. (18 declarations; Andrén, Casselgren & Markström 2019; Andrén, Casselgren & Öhman 2012)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Andrén, Casselgren & Markström 2019](https://doi.org/10.1017/s096354831800055x), *Restricted completion of sparse partial Latin squares*; [Andrén, Casselgren & Öhman 2012](https://doi.org/10.1017/s0963548312000570), *Avoiding Arrays of Odd Order by Latin Squares*


### Quantum Latin Squares, Isotopism, Classicality, and Orthogonality

`PaperLib.Combinatorics.LatinSquare.Quantum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Quantum/Basic.lean) · 61 public theorems · 16 definitions · 758 lines

This module develops the foundational theory of quantum Latin squares (`QuantumLatinSquareOn α`) over arbitrary finite carriers `α`, including row and column orthonormal bases, canonical embedding of classical Latin squares, quantum isotopisms and single-square classicality characterizations, classicality for carriers of cardinality at most two, and pairwise and mutual orthogonality via tensor products of complex Euclidean spaces. All declarations rely only on standard Lean axioms.

**Main declarations**

- `QuantumLatinSquareOn`, `QuantumLatinSquareOn.rowBasis`, `QuantumLatinSquareOn.colBasis`, `QuantumLatinSquareOn.ofLatinSquare`: bundled quantum Latin squares, row and column orthonormal bases, and canonical classical Latin square embedding.
- `QuantumLatinSquareOn.Isotopism`, `QuantumLatinSquareOn.Isotopic`, `QuantumLatinSquareOn.isotopicMap`, `QuantumLatinSquareOn.IsClassical`, `QuantumLatinSquareOn.isClassical_iff_exists_unitary`, `QuantumLatinSquareOn.isClassical_iff_exists_latinSquare`, `QuantumLatinSquareOn.isClassical_iff_forall_mem_row`, `QuantumLatinSquareOn.isClassical_of_card_le_one`, `QuantumLatinSquareOn.isClassical_of_card_le_two`: isotopisms, isotopy equivalence, and single-square classicality characterizations and small-order automatic classicality.
- `QuantumLatinSquareOn.Orthogonal`, `QuantumLatinSquareOn.orthogonal_iff_inner`, `QuantumLatinSquareOn.orthogonal_iff_orthonormalBasis`, `QuantumLatinSquareOn.not_orthogonal_self`, `QuantumLatinSquareOn.orthogonal_ofLatinSquare_iff`, `QuantumLatinSquareOn.AreMutuallyOrthogonal`, `QuantumLatinSquareOn.areMutuallyOrthogonal_ofLatinSquare_iff`, `QuantumLatinSquareOn.AreMutuallyOrthogonal.isotopicMap`: orthogonality of quantum Latin squares and mutually orthogonal families.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Foundational quantum Latin squares, row/column orthonormal bases, classicality, and isotopisms. (61 declarations; Musto 2017; Paterek, Dakić & Brukner 2009)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Musto 2017](https://doi.org/10.4204/eptcs.236.8), *Constructing Mutually Unbiased Bases from Quantum Latin Squares*; [Paterek, Dakić & Brukner 2009](https://doi.org/10.1103/physreva.79.012109), *Mutually unbiased bases, orthogonal Latin squares, and hidden-variable models*


### Family Isotopisms, Quantum Sudoku Rules, and MOQLS Bounds

`PaperLib.Combinatorics.LatinSquare.Quantum.Sudoku` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Quantum/Sudoku.lean) · 91 public theorems · 17 definitions · 924 lines

Flags: 1 formalization caveat

This module develops simultaneous family isotopisms and classicality for indexed families of quantum Latin squares, coordinate supports and weights in `EuclideanSpace ℂ α`, standard form at a fixed row and the three quantum sudoku rules, the Musto--Vicary upper bound on the size of a mutually orthogonal family, and the maximal non-classical family size invariant `maxNonclassicalMOQLS` together with an explicit order-`4` non-classical Hadamard-block witness. All proved theorems rely only on standard Lean axioms.

**Main declarations**

- `QuantumLatinSquareOn.FamilyIsotopism`, `QuantumLatinSquareOn.FamilyIsotopic`, `QuantumLatinSquareOn.IsClassicalFamily`, `QuantumLatinSquareOn.isClassicalFamily_iff_forall_isClassical`, `QuantumLatinSquareOn.isClassicalFamily_iff_exists_latinSquare`, `QuantumLatinSquareOn.FamilyIsotopic.areMutuallyOrthogonal`, `QuantumLatinSquareOn.FamilyIsotopic.isClassicalFamily_iff`: simultaneous family isotopisms, family classicality characterizations, and invariance theorems.
- `QuantumLatinSquareOn.vecSupport`, `QuantumLatinSquareOn.vecWeight`, `QuantumLatinSquareOn.vecWeight_eq_one_iff`, `QuantumLatinSquareOn.IsStandardFormAt`, `QuantumLatinSquareOn.exists_familyIsotopic_isStandardFormAt`, `QuantumLatinSquareOn.IsStandardFormAt.not_mem_vecSupport_of_ne`, `QuantumLatinSquareOn.Orthogonal.disjoint_vecSupport_of_isStandardFormAt`: coordinate supports, weights, standard form, and the three quantum sudoku rules.
- `QuantumLatinSquareOn.ExistsMOQLS`, `QuantumLatinSquareOn.ExistsNonclassicalMOQLS`, `QuantumLatinSquareOn.maxNonclassicalMOQLS`, `QuantumLatinSquareOn.card_le_card_sub_one_of_areMutuallyOrthogonal`, `QuantumLatinSquareOn.hadamardBlockFour`, `QuantumLatinSquareOn.not_isClassical_hadamardBlockFour`, `QuantumLatinSquareOn.existsNonclassicalMOQLS_one_four`, `QuantumLatinSquareOn.one_le_maxNonclassicalMOQLS_four`: order-`n` existence predicates, Musto--Vicary bound, `M(n)`, and the order-`4` Hadamard-block witness.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Quantum Latin square family isotopisms, quantum sudoku rules, and Musto-Vicary MOQLS bounds. (91 declarations; Musto & Vicary 2016; Musto 2017)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Musto & Vicary 2016](https://doi.org/10.26421/qic16.15-16-4), *Quantum Latin squares and unitary error bases*; [Musto 2017](https://doi.org/10.4204/eptcs.236.8), *Constructing Mutually Unbiased Bases from Quantum Latin Squares*


### Andrén–Casselgren–Markström Sparse Restricted Completion Theorem and Consequences

`PaperLib.Combinatorics.LatinSquare.RestrictedCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/RestrictedCompletion.lean) · 8 public theorems · 0 definitions · 540 lines

This module proves the sparse restricted partial Latin square completion theorem of Andrén, Casselgren, and Markström (2019) together with its finite-carrier transfer, large-order partial avoidance corollary, linear cuboid layer-extension bound, and compatibility sharpness/base-case theorems:

1. **Compatibility necessity and `k = 1` base-case witness (`IsCompatiblePartialArray.of_partialExtends_of_avoidsArray`, `not_exists_completion_avoidsArray_of_not_compatible`, `exists_latinSquare_avoidsArray_singleton_of_one_lt`)**: cellwise compatibility necessity and the `k = 1` cyclic-shift avoidance witness for every order `n > 1`, complementing the `< 1` threshold completion, symbol-sparsity counterexample, and `(Fin k → ZMod 2)` isotopy obstruction in `PaperLib.Combinatorics.LatinSquare.Avoidance`.
2. **Andrén–Casselgren–Markström theorem (`exists_restricted_completion_constants`)**: existence of positive constants `αc, βc > 0` such that on `Fin n` (`n > 0`), every `αc`-sparse partial Latin square `P` and compatible `βc`-sparse forbidden-symbol array `A` have a completion `L` avoiding `A`, proved by binary-prime prolonged abelian templates, isotopic violation averaging, and protected two-row routed column-swap defect elimination.
3. **Finite-carrier transfer, large-order partial avoidance, and linear layer extension (`exists_restricted_completion_constants_fintype`, `exists_latinSquare_avoidsPartial_of_large_order`, `exists_latinSquare_avoidsPartial_of_large_card`, `exists_linear_layer_bound_latinSquare_avoiding`)**: consequences transported to arbitrary nonempty finite carriers and specialized to `P = none`.

**Main declarations**

- `IsCompatiblePartialArray.of_partialExtends_of_avoidsArray`, `not_exists_completion_avoidsArray_of_not_compatible`, `exists_latinSquare_avoidsArray_singleton_of_one_lt`
- `exists_restricted_completion_constants`
- `exists_restricted_completion_constants_fintype`
- `exists_latinSquare_avoidsPartial_of_large_order`, `exists_latinSquare_avoidsPartial_of_large_card`
- `exists_linear_layer_bound_latinSquare_avoiding`

**Literature-linked results**

- *theorem, exact match* — Formalized theorems, structural lemmas, and equivalences for Andren-Casselgren-Markstrom sparse restricted partial Latin square completion theorem and sharpness. (8 declarations; Andrén, Casselgren & Markström 2019; Andrén, Casselgren & Öhman 2012; Chetwynd & Rhodes 1997)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Andrén, Casselgren & Markström 2019](https://doi.org/10.1017/s096354831800055x), *Restricted completion of sparse partial Latin squares*; [Andrén, Casselgren & Öhman 2012](https://doi.org/10.1017/s0963548312000570), *Avoiding Arrays of Odd Order by Latin Squares*; [Chetwynd & Rhodes 1997](https://doi.org/10.1016/s0012-365x(96)00354-8), *Avoiding partial Latin squares and intricacy*


### Intra-Coset Cross-Symbol-Coset Prolonged Swap Routing

`PaperLib.Combinatorics.LatinSquare.RoutedDiffSym` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/RoutedDiffSym.lean) · 4 public theorems · 8 definitions · 1,314 lines

This module establishes intra-coset cross-symbol-coset column-swap routing (`r_a.1 = r_b.1`, `a.1 ≠ b.1`) on `G = ZMod m × (Fin D → ZMod 2)` inside `(G ⊕ Fin t) × (G ⊕ Fin t)`:

- **Decoupled shifted alternating-coset chain gadget (`LatinSquare.exists_shiftedChain_gadget`)**: for an odd prime `m` under the sharp counting threshold `(3 * m + 20) * B + 14 * S_snd.card + (2 * m + 8) * k + 5 < 2 ^ D`, whenever `r_a.1 = r_b.1`, `r_a ≠ r_b`, `a.1 ≠ b.1`, and `r_a, r_b ∉ badRows`, a `4`-swap second-coordinate-shifting bridge through `R₃ = (r_a.1 + d_half, r_a.2 + w₁)` and `R₂ = (r_a.1 + δ, r_a.2 + u)` combined with the `(m - 1)`-swap alternating-coset chain tail (`LatinSquare.exists_chainTail_colSwap`) yields an `(m + 3)`-swap exchange of `(a.1, y)` and `(b.1, y)` between `r_a` and `r_b` sparing all four endpoint cells needed for same-symbol-coset completion.
- **Full intra-coset cross-symbol-coset routing (`LatinSquare.routedDiffSymSwapBoundOf`, `LatinSquare.routedDiffSymSwapBound`, `LatinSquare.exists_routed_sameRowDiffSym`)**: combining the `(m + 3)`-swap gadget with two sequential calls to a same-symbol-coset router of length at most `sameBound` gives a total swap budget `routedDiffSymSwapBoundOf m sameBound = m + 3 + 2 * sameBound`; specializing `sameBound = 24` via `LatinSquare.exists_routed_sameRowSameSym` under the sufficient numeric budget `11 ≤ D`, `24 * S_snd.card ≤ 2 ^ D`, and `(1000 * m + 600) * (B + k + 1) + 40000 ≤ 2 ^ D` yields at most `routedDiffSymSwapBound m = m + 51` swaps.

**Main declarations**

- `LatinSquare.routedDiffSymSwapBoundOf`: parameterized swap-count budget `m + 3 + 2 * sameBound`.
- `LatinSquare.routedDiffSymSwapBound`, `LatinSquare.routedDiffSymSwapBound_eq`, `LatinSquare.routedDiffSymSwapBound_eq_of`: specialized swap-count budget `m + 51` (`sameBound = 24`).
- `LatinSquare.exists_shiftedChain_gadget`: decoupled `(m + 3)`-swap shifted alternating-coset chain gadget under the sharp counting threshold.
- `LatinSquare.exists_routed_sameRowDiffSym`: specialized intra-coset cross-symbol-coset router (`≤ m + 51` swaps).

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Intra-coset cross-symbol-coset swap routing on prolonged abelian Latin templates. (2 declarations; Andrén, Casselgren & Markström 2019; Andrén, Casselgren & Öhman 2012)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Andrén, Casselgren & Markström 2019](https://doi.org/10.1017/s096354831800055x), *Restricted completion of sparse partial Latin squares*; [Andrén, Casselgren & Öhman 2012](https://doi.org/10.1017/s0963548312000570), *Avoiding Arrays of Odd Order by Latin Squares*


### Cross-Row-Coset Prolonged Swap Routing and Unified Two-Row Router

`PaperLib.Combinatorics.LatinSquare.RoutedRowBalance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/RoutedRowBalance.lean) · 2 public theorems · 4 definitions · 1,296 lines

This module completes the prolonged column-swap router on `G = ZMod m × (Fin D → ZMod 2)` inside `(G ⊕ Fin t) × (G ⊕ Fin t)` by establishing the cross-row-coset routing layer (`r_a.1 ≠ r_b.1`) and unifying all coset configurations under `LatinSquare.exists_routed_twoRowSwap`:

- **Unified two-row prolonged swap router (`LatinSquare.routedTwoRowSwapBound`, `LatinSquare.exists_routed_twoRowSwap`)**: when `30 ≤ D`, `Odd m`, and `m = 1 ∨ (Nat.Prime m ∧ 521 ≤ m ∧ m ≤ 1021)`, any symbol pair `(a, b)` on clean rows `(r_a, r_b)` is exchanged in at most `6 * m + 250` column swaps while avoiding `A`, `exclG`, and the prolongation transversal shifts `S_snd`; when `r_a.1 ≠ r_b.1`, two Markov-coupled `cosetStepChain` instances targeting an auxiliary coset `k_* ∈ {0, 1, 2} \ {a.1, b.1}` are bridged to `r_a` and `r_b` by four calls to `LatinSquare.exists_routed_sameRowDiffSym`.

**Main declarations**

- `LatinSquare.routedTwoRowSwapBound`, `LatinSquare.routedTwoRowSwapBound_eq`: explicit swap-count budget `6 * m + 250` of a single routed two-row symbol exchange.
- `LatinSquare.exists_routed_twoRowSwap`: unified two-row symbol-exchange router (`≤ 6 * m + 250` swaps) across all coset configurations for `m = 1` and odd primes `521 ≤ m ≤ 1021`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Cross-row-coset prolonged swap routing and unified two-row router bounds. (2 declarations; Andrén, Casselgren & Markström 2019; Andrén, Casselgren & Öhman 2012)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Andrén, Casselgren & Markström 2019](https://doi.org/10.1017/s096354831800055x), *Restricted completion of sparse partial Latin squares*; [Andrén, Casselgren & Öhman 2012](https://doi.org/10.1017/s0963548312000570), *Avoiding Arrays of Odd Order by Latin Squares*


### Slice Load Invariants and Intra-Coset Same-Symbol Routing

`PaperLib.Combinatorics.LatinSquare.RoutedSameCoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/RoutedSameCoset.lean) · 30 public theorems · 13 definitions · 1,445 lines

This module establishes the excluded-cell slice invariants and `GF(2)^D` fiber pullback combinators on `G = ZMod m × (Fin D → ZMod 2)`, together with the first routing layer (`r_a.1 = r_b.1`, `a.1 = b.1`) of the prolonged column-swap router:

1. **Excluded-set line/transversal load bounds and `GF(2)^D` fiber combinators (`LatinSquare.exclBadRows`, `LatinSquare.exclBadCols`, `LatinSquare.exclBadSyms`, `LatinSquare.IsGoodExclSlice`, `LatinSquare.colSwapCellsG`)**: when `exclG.card ≤ B * B` and `0 < B`, at most `B` rows, `B` columns, and `B` additive symbol transversals `{(r, s - r)}` meet `exclG` in `B` or more cells; sequential swaps increment `B` additively by `2 * sw.length`.
2. **Same-coset fiber routing (`LatinSquare.exists_routed_sameRowSameSym`)**: when `11 ≤ D`, `r_a.1 = r_b.1`, `a.1 = b.1`, and `r_a ≠ r_b`, Markov-coupled pairs of `5`-cell XOR gadgets exchange `a` and `b` between `r_a` and `r_b` in at most `24` column swaps while avoiding `A`, `exclG`, and the prolongation transversal shifts `S_snd`.

**Main declarations**

- `LatinSquare.exclBadRows`, `LatinSquare.exclBadCols`, `LatinSquare.exclBadSyms`, `LatinSquare.IsGoodExclSlice`, `LatinSquare.isGoodExclSlice_of_card_le`, `LatinSquare.IsGoodExclSlice.union_right`, `LatinSquare.colSwapCellsG`, `LatinSquare.card_colSwapCellsG_le`, `LatinSquare.clean_after_applyColSwaps`.
- `LatinSquare.card_heavy_fst_mul_le`, `LatinSquare.injective_diag_sub_ortho`, `LatinSquare.card_pullback_fiber_le`, `LatinSquare.card_pullback_exclG_le`: Markov product fiber bounds, orthomorphism diagonal injectivity, and `GF(2)^D` fiber pullback combinators.
- `LatinSquare.exists_routed_sameRowSameSym`: intra-coset same-symbol-coset router (`≤ 24` swaps).

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Excluded-cell slice load invariants and intra-coset same-symbol swap routing. (30 declarations; Andrén, Casselgren & Markström 2019; Andrén, Casselgren & Öhman 2012)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Andrén, Casselgren & Markström 2019](https://doi.org/10.1017/s096354831800055x), *Restricted completion of sparse partial Latin squares*; [Andrén, Casselgren & Öhman 2012](https://doi.org/10.1017/s0963548312000570), *Avoiding Arrays of Odd Order by Latin Squares*


### The Shao–Wei Permanent Formula and Row-Set Enumeration of Latin Squares

`PaperLib.Combinatorics.LatinSquare.ShaoWei` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/ShaoWei.lean) · 41 public theorems · 13 definitions · 954 lines

This module formalizes the Shao–Wei permanent formula (Jia-yu Shao and Wan-di Wei, *A Formula for the Number of Latin Squares*, Discrete Mathematics 110 (1992), pp. 293–296) for the number of Latin squares of order `n`, together with the row-permutation-invariant (unordered-row) enumeration `Nat.card {S : Finset (Equiv.Perm α) // IsLatinRowSet S} = Nat.card (LatinSquare α) / n!`, the general reduction cardinality formula at any basepoint `e : α`, and exact small-order values for `0 ≤ n ≤ 4`.

**Main declarations**

- `Matrix.zeroOneMat`, `Matrix.zeroOneEquiv`, `Matrix.instDecidableIsZeroOne`, `Matrix.instFintypeIsZeroOne`, `Matrix.zeroCount`, `Matrix.permanent_zeroOneMat_eq_card`: zero-one `{0, 1}`-valued matrices over `ℕ` (using canonical `Matrix.IsZeroOne`), equivalence with `Bool`-valued matrices, zero-entry counts, and permanent evaluation as the number of all-one diagonals.
- `LatinSquare.instDecidableIsLatinSquare`, `LatinSquare.instDecidableEq`, `LatinSquare.instFintype`: decidable equality and finite enumeration instances on `LatinSquare α`.
- `LatinSquare.IsLatinRowSet`, `LatinSquare.isLatinRowSet_iff_exists_apply`, `LatinSquare.rowSet`, `LatinSquare.isLatinRowSet_rowSet`, `LatinSquare.factorial_mul_card_latinRowSet_eq_card_latinSquare`, `LatinSquare.factorial_dvd_card_latinSquare`, `LatinSquare.card_latinRowSet_eq_card_latinSquare_div_factorial`, `LatinSquare.reducedProdEquiv`, `LatinSquare.card_latinSquare_eq_factorial_mul_reduced`: unordered Latin row sets, fiber enumeration of `LatinSquare α` over `rowSet`, and isotopic reduction counting at a basepoint `e`.
- `LatinSquare.shaoWeiSum`, `LatinSquare.shaoWeiSum_eq_sum_isZeroOne`, `LatinSquare.card_latinRowSet_eq_shaoWeiSum`, `LatinSquare.card_latinSquare_eq_factorial_mul_shaoWeiSum`: the Shao–Wei alternating binomial permanent sum and its equality with unordered and ordered Latin-square counts for all `n : ℕ`.
- `LatinSquare.card_latinSquare_fin_zero`, `LatinSquare.card_isReducedAt_fin_one`, `LatinSquare.card_latinSquare_fin_one`, `LatinSquare.card_isReducedAt_fin_two`, `LatinSquare.card_latinSquare_fin_two`, `LatinSquare.card_isReducedAt_fin_three`, `LatinSquare.card_latinSquare_fin_three`, `LatinSquare.card_isReducedAt_fin_four`, `LatinSquare.card_latinSquare_fin_four`, `LatinSquare.shaoWeiSum_zero`, `LatinSquare.shaoWeiSum_one`, `LatinSquare.shaoWeiSum_two`, `LatinSquare.shaoWeiSum_three`, `LatinSquare.shaoWeiSum_four`: exact small-order counts for `0 ≤ n ≤ 4`.

**Literature-linked results**

- *theorem, exact match* — Formalized theorems, structural lemmas, and equivalences for Shao-Wei permanent formula and row-set enumeration of Latin squares. (41 declarations; Shao & Wei 1992; McKay & Wanless 2005)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Shao & Wei 1992](https://doi.org/10.1016/0012-365x(92)90722-r), *A formula for the number of Latin squares*; [McKay & Wanless 2005](https://doi.org/10.1007/s00026-005-0261-7), *On the Number of Latin Squares*


### Single-Cell Reassignment on Prolonged Abelian Templates

`PaperLib.Combinatorics.LatinSquare.SingleCellRepair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/SingleCellRepair.lean) · 10 public theorems · 5 definitions · 1,490 lines

This module proves, under standard Lean axioms, the abstract single-cell reassignment gadget (`PaperLib.LatinSquare.exists_fixCellTo_colSwaps`) on a prolonged abelian carrier `G ⊕ T`:

1. **Per-step swap and excluded-cell budgets (`PaperLib.LatinSquare.singleCellSwapBound`, `PaperLib.LatinSquare.singleCellCellBound`, `PaperLib.LatinSquare.defectStepSwapBound`, `PaperLib.LatinSquare.defectStepCellBound`)**: for any two-row router swap bound `R : ℕ`, each single-cell repair performs `10` local column swaps (`4`-cycles in `c₀` and `c₁` together with `3`-cycles in `c_w` and `c_v`) followed by `6` protected two-row exchanges, totaling at most `singleCellSwapBound R = 10 + 6 * R` column swaps and adding at most `singleCellCellBound R = 12 * R + 21` cells to the excluded set; instantiating `R` by `LatinSquare.routedTwoRowSwapBound m = 6 * m + 250` gives `defectStepSwapBound m = 36 * m + 1510` and `defectStepCellBound m = 72 * m + 3021` for every `m : ℕ`.
2. **Decoupled `10`-swap local frame and `6`-call row rebalancing (`PaperLib.LatinSquare.exists_fixCellTo_colSwaps`)**: given a finite abelian group `G`, a finite border type `T`, a `LatinSquare (G ⊕ T)`, a `k`-bounded forbidden array `A`, a `k`-locked-sparse set `locked`, a readiness predicate `Ready : G → G → Prop` on additive endpoints `(r, u - r)` failing on at most `E` elements per non-bad row or symbol outside `(badRows, badSyms)`, the sharp linear counting threshold `3 * Fintype.card T + 5 * E + 2 * badRows.card + 2 * badSyms.card + 8 * k + 29 < Fintype.card G`, and a protected two-row exchange router of swap bound `R`, any unlocked cell `(r₀, c₀)` with `L r₀ c₀ ≠ v₀` and unlocked divisions `(L.rdiv v₀ c₀, c₀)` and `(r₀, L.ldiv r₀ v₀)` can be reassigned to `v₀ ∉ A r₀ c₀` while avoiding `locked` and `A` and restoring every row multiset to `rowMultiset L r`.

**Main declarations**

- `PaperLib.LatinSquare.singleCellSwapBound`, `PaperLib.LatinSquare.singleCellSwapBound_zero`, `PaperLib.LatinSquare.singleCellSwapBound_mono`, `PaperLib.LatinSquare.singleCellCellBound`, `PaperLib.LatinSquare.singleCellCellBound_eq`, `PaperLib.LatinSquare.singleCellCellBound_mono`, `PaperLib.LatinSquare.one_le_singleCellCellBound`, `PaperLib.LatinSquare.card_le_singleCellCellBound`: general router-parameterized swap and excluded-cell budgets.
- `PaperLib.LatinSquare.defectStepSwapBound`, `PaperLib.LatinSquare.defectStepSwapBound_zero`, `PaperLib.LatinSquare.defectStepSwapBound_eq`, `PaperLib.LatinSquare.defectStepCellBound`, `PaperLib.LatinSquare.defectStepCellBound_eq`: prolonged template swap and excluded-cell budgets (`36 * m + 1510` and `72 * m + 3021`) for arbitrary `m : ℕ`.
- `PaperLib.LatinSquare.exists_fixCellTo_colSwaps`: abstract single-cell `A`-avoiding value reassignment preserving all row multisets and all locked cells.

**Literature-linked results**

- *theorem, close match* — Formalized budget inequalities and the abstract single-cell reassignment gadget on prolonged abelian templates. (10 declarations; Andrén, Casselgren & Markström 2019; Andrén, Casselgren & Öhman 2012)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Andrén, Casselgren & Markström 2019](https://doi.org/10.1017/s096354831800055x), *Restricted completion of sparse partial Latin squares*; [Andrén, Casselgren & Öhman 2012](https://doi.org/10.1017/s0963548312000570), *Avoiding Arrays of Odd Order by Latin Squares*


### Subsquares, Intercalate Counts, Prolongation, and Paratopy of Latin Squares

`PaperLib.Combinatorics.LatinSquare.Subsquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/Subsquare.lean) · 45 public theorems · 10 definitions · 864 lines

This module develops four reusable topics in the combinatorial theory of Latin squares:

1. **Subsquares and restriction**: `LatinSquare.IsSubsquare`, `LatinSquare.isSubsquare_finset_iff`, `LatinSquare.restrictSubsquare`, and uniqueness of defining/critical set restrictions (`LatinSquare.IsDefiningSet.restrict_subsquare`, `LatinSquare.IsCriticalSet.restrict_subsquare_unique`).
2. **Intercalates and extremal counts**: `LatinSquare.IsIntercalateAt`, `LatinSquare.intercalates`, `LatinSquare.intercalateCount`, `LatinSquare.maxIntercalateCount`, the 4-to-1 quadruple identity `LatinSquare.four_mul_intercalateCount_eq_card`, isotopy and parastrophy invariance, the Heinrich–Wallis product bounds (`LatinSquare.intercalateCount_prod_ge`, `LatinSquare.maxIntercalateCount_mul_ge`), and the elementary abelian `2`-group count `LatinSquare.intercalateCount_add_fin_zmodTwo`.
3. **Prolongation along a transversal**: `LatinSquare.prolong` on `Option α`.
4. **Paratopy (main classes)**: `LatinSquare.Paratopic`, `LatinSquare.paratopic_equivalence`, and `LatinSquare.Paratopic.intercalateCount_eq`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSubsquare`, `isSubsquare_of_finset_card`, `isSubsquare_finset_iff`, `restrictSubsquare`, `IsDefiningSet.restrict_subsquare`, `IsCriticalSet.restrict_subsquare_unique`, `IsIntercalateAt`, `hasIntercalate_iff_exists_isIntercalateAt`, `IsIntercalateAt.isSubsquare`, `intercalates`, `intercalateCount`, `maxIntercalateCount`, `four_mul_intercalateCount_eq_card`, `intercalateCount_pos_iff_hasIntercalate`, `Isotopism.intercalateCount_eq`, `Isotopic.intercalateCount_eq`, `parastrophy_intercalateCount`, `intercalateCount_le_maxIntercalateCount_card`, `exists_latinSquare_intercalateCount_eq_maxIntercalateCount`, `intercalateCount_prod_ge`, `maxIntercalateCount_mul_ge`, `four_mul_intercalateCount_add_of_add_self_eq_zero`, `intercalateCount_add_fin_zmodTwo`, `intercalateCount_add_fin_zmodTwo_eq`, `prolong`, `Paratopic`, `Isotopic.parastrophy`, `Paratopic.refl`, `Paratopic.symm`, `Paratopic.trans`, `paratopic_equivalence`, `Paratopic.intercalateCount_eq`, `intercalateCount_add_zmodTwo`, `intercalateCount_add_zmodThree`, `not_paratopic_order5Rep_zero_one`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Latin subsquares, intercalate upper bounds, prolongation, and paratopy invariants. (45 declarations; Heinrich & Wallis 1981; McKay & Wanless 2005; Cavenagh 2008)

**Sources**: [Dénes & Keedwell 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Heinrich & Wallis 1981](https://doi.org/10.1007/bfb0091822), *The maximum number of intercalates in a latin square*; [McKay & Wanless 2005](https://doi.org/10.1007/s00026-005-0261-7), *On the Number of Latin Squares*; [Cavenagh 2008](https://doi.org/10.2478/s12175-008-0103-2), *The theory and application of latin bitrades: A survey*


### Tripartite Graphs, Partite Minimum Degree, and Triangle Decompositions

`PaperLib.Combinatorics.LatinSquare.TriangleDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/TriangleDecomposition.lean) · 74 public theorems · 14 definitions · 979 lines

Flags: 1 formalization caveat

This module develops cross-neighborhoods, cross-degrees, tripartite vertex partitions, partite minimum degree $\widehat{\delta}_{X, Y, Z}(G)$, triangle-divisibility, and integral and fractional $K_3$-decompositions on finite simple graphs.

**Main declarations**

- `SimpleGraph.crossNeighbors`, `SimpleGraph.crossDegree`, `SimpleGraph.tripartiteTriangleFinset`, `SimpleGraph.crossDegreeSet`, `SimpleGraph.partiteMinDegree`
- `SimpleGraph.IsTripartiteWith`, `SimpleGraph.IsTripartiteWith.cliqueFinsetThreeEquiv`, `SimpleGraph.IsTriangleDivisible`
- `SimpleGraph.IsTriangleDecomposition`, `SimpleGraph.HasTriangleDecomposition`, `SimpleGraph.IsFractionalTriangleDecomposition`, `SimpleGraph.HasFractionalTriangleDecomposition`, `SimpleGraph.IsTripartiteFractionalTriangleDecomp`
- `SimpleGraph.IsTripartiteWith.hasFractionalTriangleDecomposition_iff_exists_tripartite`, `SimpleGraph.HasFractionalTriangleDecomposition.isTriangleDivisible`, `SimpleGraph.HasTriangleDecomposition.isTriangleDivisible`
- `SimpleGraph.Iso.partiteMinDegree_map`, `SimpleGraph.Iso.isTripartiteWith_map`, `SimpleGraph.Iso.isTriangleDivisible_map`, `SimpleGraph.Iso.hasTriangleDecomposition_iff_of_iso`, `SimpleGraph.Iso.hasFractionalTriangleDecomposition_iff_of_iso`
- `SimpleGraph.singleEdgeFinThree`: single-edge tripartite graph on `Fin 3` separating tripartiteness from triangle-divisibility and triangle decomposability

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Tripartite graphs, partite minimum degree, and fractional/integral triangle decompositions. (74 declarations; Barber, Kühn, Lo & Osthus 2015; Dross 2016; Wilson 1974)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Barber, Kühn, Lo & Osthus 2015](https://doi.org/10.1016/j.aim.2015.09.032), *Edge-decompositions of graphs with high minimum degree*; [Dross 2016](https://doi.org/10.1137/15m1014310), *Fractional Triangle Decompositions in Graphs with Large Minimum Degree*; [Wilson 1974](https://doi.org/10.1016/0012-365x(74)90148-4), *Concerning the number of mutually orthogonal latin squares*


### Truncated Transversal Design Constructions for MOLS

`PaperLib.Combinatorics.LatinSquare.TruncatedTransversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatinSquare/TruncatedTransversal.lean) · 6 public theorems · 3 definitions · 647 lines

This module formalizes the general `t`-group truncated transversal design construction for mutually orthogonal Latin squares inside `namespace LatinSquare`:

1. **General `t`-group truncated transversal design (`LatinSquare.existsMols_of_truncated_td`)**: given `2 ≤ k`, `t` truncated group sizes `size j ≤ m`, `k + t - 2` MOLS of order `m`, `r` MOLS of each truncated group size `size j`, and `r` idempotent MOLS of every block size `s` with `k ≤ s ≤ k + t`, truncating `t` groups of `TD(k + t, m)` and filling blocks and groups yields `r` MOLS of order `k * m + ∑ j, size j`.
2. **One- and two-group corollaries (`LatinSquare.existsMols_of_one_truncated_td`, `LatinSquare.existsMols_of_two_truncated_td`)**: specializations to `t = 1` and `t = 2` for arbitrary `r` and `2 ≤ k`, together with the `r = 2` convenience specializations `LatinSquare.existsMols_two_of_one_truncated_td`, `LatinSquare.existsMols_two_of_two_truncated_td`, and `LatinSquare.existsMols_two_fifty`.

**Main declarations**

- `LatinSquare.existsMols_of_truncated_td`: general `t`-group truncated `TD(k + t, m)` construction for `ExistsMols r (k * m + ∑ j, size j)`.
- `LatinSquare.existsMols_of_one_truncated_td`: one-group truncated `TD(k + 1, m)` construction for `ExistsMols r (k * m + u)`.
- `LatinSquare.existsMols_of_two_truncated_td`: two-group truncated `TD(k + 2, m)` construction for `ExistsMols r (k * m + u + w)`.
- `LatinSquare.existsMols_two_of_one_truncated_td`: `r = 2`, `4 ≤ k` specialization of the one-group construction.
- `LatinSquare.existsMols_two_of_two_truncated_td`: `r = 2`, `k = 7` specialization of the two-group construction.
- `LatinSquare.existsMols_two_fifty`: concrete application `ExistsMols 2 50`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Wilson-MacNeish truncated transversal design constructions for orthogonal Latin squares. (3 declarations; Wilson 1974; MacNeish 1922; Bose, Shrikhande & Parker 1960)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Wilson 1974](https://doi.org/10.1016/0012-365x(74)90148-4), *Concerning the number of mutually orthogonal latin squares*; [MacNeish 1922](https://doi.org/10.2307/1967920), *Euler Squares*; [Bose, Shrikhande & Parker 1960](https://doi.org/10.4153/cjm-1960-016-5), *Further Results on the Construction of Mutually Orthogonal Latin Squares and the Falsity of Euler's Conjecture*


