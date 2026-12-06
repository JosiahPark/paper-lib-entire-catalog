# Inverse Semigroup

Area `PaperLib.GroupTheory.InverseSemigroup` of DeepMind's PaperLib: 17 modules, 958 public theorems, 268 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CongruencePair` | 69 | Kernel–Trace Theory and Congruence Pairs on Inverse Semigroups |
| `FreeInverseMonoid/MunnTree` | 97 | Munn Trees and the Scheiblich–Munn Theorem for Free Inverse Monoids |
| `PartialCatGroupoidInterop/PartialInductiveAction` | 98 | Interoperability of Action Categories, Inductive Groupoids, and Partial Categories |
| `PatersonUniversalGroupoid/FinitePatersonClifford` | 16 | Finite Paterson Groupoids, Clifford's Characterization, and Sharpness Witnesses |
| `PatersonUniversalGroupoid/PatersonGermGroupoid` | 64 | Paterson's Universal Groupoid and Filter Spectrum |
| `PatersonUniversalGroupoid/SteinbergMatrixDecomposition` | 32 | Steinberg Algebra Isomorphism and Matrix Decomposition for Finite Inverse Semigroups |
| `PolycyclicMonoid/Basic` | 77 | Polycyclic Monoids and Polycyclic Generating Sets |
| `PolycyclicMonoid/Presentation` | 30 | Word-Congruence Presentation of Polycyclic Monoids |
| `PolycyclicMonoid/Structure` | 74 | Polycyclic Monoid Structure: Congruence-Freeness, Green's Classes, and Rank Invariance |
| `PolycyclicMonoid/Submonoid` | 40 | Word Lengths, Prefixes, and Restricted Polycyclic Submonoids |
| `PolycyclicMonoid/Topological` | 65 | Topologies on Polycyclic Monoids |
| `SymmetricInverse/Category` | 67 | The Symmetric Inverse Category $\mathcal{I}$ |
| `SymmetricInverse/CategoryPresentation` | 8 | East's Tensor Category Presentation of $\mathcal{I}$ |
| `SymmetricInverse/Monoid` | 61 | The Symmetric Inverse Monoid $\mathcal{I}_n$: Algebraic API and Presentations |
| `SymmetricInverse/Singular` | 25 | The Singular Symmetric Inverse Semigroup $\mathrm{Sing}(\mathcal{I}_n)$ and East's Presentation |
| `WagnerPreston/SymmetricInverseOrder` | 75 | Natural Partial Order, ESN Inductive Groupoids, Munn's Theorem, and $\mathcal{I}(X)$ |
| `WagnerPrestonMunn/WagnerPrestonOrder` | 60 | Inverse Semigroups: Natural Partial Order, Wagner–Preston Embedding, $\sigma$, and Munn Theory |

### Kernel–Trace Theory and Congruence Pairs on Inverse Semigroups

`PaperLib.GroupTheory.InverseSemigroup.CongruencePair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/CongruencePair.lean) · 69 public theorems · 15 definitions · 1,172 lines

This module develops the Preston–Petrich–Howie kernel–trace correspondence and congruence-pair theory for inverse semigroups (Howie, *Fundamentals of Semigroup Theory*, 1995, Section 5.3, pp. 154–158; Lawson, *Inverse Semigroups*, 1998, Section 5.1):

1. **Semilattice multiplication on `Semigroup.IdempotentPoset S`**: commutative semigroup structure (`PaperLib.Semigroup.IdempotentPoset.instCommSemigroup`) with `e * f = e ⊓ f`.
2. **Normal inverse subsemigroups (`PaperLib.InverseSemigroup.IsNormalSubsemigroup`, `PaperLib.InverseSemigroup.NormalSubsemigroup`)**: full, self-conjugate inverse subsemigroups with `SetLike`, bounded `PartialOrder` (`⊥` given by $E(S)$ and `⊤` given by $S$), and conjugation closure.
3. **Normal traces (`PaperLib.InverseSemigroup.conjIdempotent`, `PaperLib.InverseSemigroup.IsNormalTrace`)**: conjugation-invariant congruences on $(E(S), \cdot)$, including universal normality on Clifford semigroups (`PaperLib.Semigroup.IsCliffordSemigroup.isNormalTrace`).
4. **Kernel and trace of a congruence (`PaperLib.InverseSemigroup.conKer`, `PaperLib.InverseSemigroup.conTrace`)**: $\mathrm{Ker}\,c = \{a \in S \mid [a]_c \in E(S / c)\}$ and $\mathrm{tr}\,c = c|_{E(S) \times E(S)}$.
5. **Congruence pairs and Howie's Theorem 5.3.3 (`PaperLib.InverseSemigroup.IsCongruencePair`, `PaperLib.InverseSemigroup.CongruencePair`, `PaperLib.InverseSemigroup.pairOfCon`, `PaperLib.InverseSemigroup.conOfPair`, `PaperLib.InverseSemigroup.conOrderIsoCongruencePair`)**: the order-isomorphism between congruences on $S$ and congruence pairs on $S$.
6. **Group congruences and Clifford specialization**: characterization of group congruences via universal trace (`PaperLib.InverseSemigroup.isGroupCongruence_iff_conTrace_eq_top`), universal-trace constructor `PaperLib.InverseSemigroup.CongruencePair.ofTopTrace`, and Clifford simplification (`PaperLib.Semigroup.IsCliffordSemigroup.isCongruencePair_iff`, `PaperLib.Semigroup.IsCliffordSemigroup.mkCongruencePair`).
7. **Sharpness counterexamples**: concrete witnesses showing that inversion closure on `Semigroup.GroupAsInverseSemigroup (Multiplicative ℤ)` and axiom `(CP2)` on `InverseSemigroup.PartialPerm ℕ` are both necessary.

**Main declarations**

- `PaperLib.Semigroup.IdempotentPoset.instCommSemigroup`, `PaperLib.Semigroup.IdempotentPoset.val_mul`, `PaperLib.Semigroup.IdempotentPoset.mul_eq_inf`.
- `PaperLib.InverseSemigroup.IsNormalSubsemigroup`, `PaperLib.InverseSemigroup.NormalSubsemigroup`.
- `PaperLib.InverseSemigroup.conjIdempotent`, `PaperLib.InverseSemigroup.IsNormalTrace`, `PaperLib.Semigroup.IsCliffordSemigroup.isNormalTrace`.
- `PaperLib.InverseSemigroup.conKer`, `PaperLib.InverseSemigroup.conTrace`.
- `PaperLib.InverseSemigroup.IsCongruencePair`, `PaperLib.InverseSemigroup.CongruencePair`, `PaperLib.InverseSemigroup.pairOfCon`, `PaperLib.InverseSemigroup.conOfPair`, `PaperLib.InverseSemigroup.conOrderIsoCongruencePair`.
- `PaperLib.InverseSemigroup.isGroupCongruence_iff_conTrace_eq_top`, `PaperLib.InverseSemigroup.isGroupCongruence_conOfPair_iff`, `PaperLib.InverseSemigroup.CongruencePair.ofTopTrace`, `PaperLib.Semigroup.IsCliffordSemigroup.isCongruencePair_iff`, `PaperLib.Semigroup.IsCliffordSemigroup.mkCongruencePair`.
- `PaperLib.InverseSemigroup.exists_nonSymmetric_rel_of_not_star_mem`, `PaperLib.InverseSemigroup.not_left_mul_compat_of_not_trace_mul_star_self`.

**Literature-linked results**

- *theorem, exact match* — Normal inverse subsemigroups, normal idempotent traces, kernel and trace of a congruence, Petrich congruence pairs, and the order isomorphism Con(S) ≃o CongruencePair S. (11 declarations; Petrich 1978; Howie 1995; Lawson 1998)
- *theorem, exact match* — Petrich–Howie kernel–trace theorem, group-congruence characterization via universal trace, Clifford semigroup simplification, and axiom-sharpness counterexamples. (6 declarations; Petrich 1978; Howie 1995; Lawson 1998)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Petrich 1978](https://doi.org/10.1016/0021-8693(78)90219-3), *Congruences on inverse semigroups*


### Munn Trees and the Scheiblich–Munn Theorem for Free Inverse Monoids

`PaperLib.GroupTheory.InverseSemigroup.FreeInverseMonoid.MunnTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/FreeInverseMonoid/MunnTree.lean) · 97 public theorems · 17 definitions · 1,142 lines

Munn trees of signed words and of `FreeInverseMonoid α`, Cayley word walks, the faithful embedding into `InverseSemigroup.ExelMonoid (FreeGroup α)` via Scheiblich's normal form, the Scheiblich–Munn word-problem theorem, $F$-inverse/idempotent structure, and geodesic visit decompositions.

**Main declarations**

- **Cayley graph**: `PaperLib.FreeGroup.cayleyGraph`, `PaperLib.FreeGroup.letterEdge`, `PaperLib.FreeGroup.cayleySym2OfEdge`, `PaperLib.FreeGroup.cayleySym2OfEdge_injective`, `PaperLib.FreeGroup.mem_edgeSet_cayleyGraph_iff`.
- **Word walks & Munn trees**: `PaperLib.FreeInverseMonoid.munnVertsWord`, `PaperLib.FreeInverseMonoid.munnEdgesWord`, `PaperLib.FreeInverseMonoid.munnSubgraphWord`, `PaperLib.FreeInverseMonoid.mem_munnEdgesWord_iff_verts`, `PaperLib.FreeInverseMonoid.letterEdge_one_mem_munnEdgesWord_iff`, `PaperLib.FreeInverseMonoid.mk_singleton_mem_munnVertsWord_iff_exists_isReduced`, `PaperLib.FreeInverseMonoid.munnEdgesWord_subset_of_isReduced`, `PaperLib.FreeInverseMonoid.munnVertsWord_subset_of_isReduced`, `PaperLib.FreeInverseMonoid.isInduced_munnSubgraphWord`, `PaperLib.FreeInverseMonoid.munnSubgraphWord_eq_iff_munnEdgesWord_eq`, `PaperLib.FreeInverseMonoid.munnEdgesWord_eq_iff_munnVertsWord_eq`.
- **Scheiblich–Munn & Exel**: `PaperLib.ExelMonoid.instInverseMonoid`, `PaperLib.FreeInverseMonoid.toExelMonoid`, `PaperLib.FreeInverseMonoid.toExelMonoid_injective`, `PaperLib.FreeInverseMonoid.mk_ofList_eq_iff_munnVerts`, `PaperLib.FreeInverseMonoid.mk_ofList_eq_iff_munnEdges`, `PaperLib.FreeInverseMonoid.mk_ofList_eq_iff_munnSubgraph`, `PaperLib.FreeInverseMonoid.munnVerts`, `PaperLib.FreeInverseMonoid.munnEdges`, `PaperLib.FreeInverseMonoid.munnSubgraph`, `PaperLib.FreeInverseMonoid.ext_munnEdges`, `PaperLib.FreeInverseMonoid.naturalLE_iff`, `PaperLib.FreeInverseMonoid.minGroupCon_iff`, `PaperLib.FreeInverseMonoid.isFInverse`.
- **Idempotents & visits**: `PaperLib.FreeInverseMonoid.isIdempotentElem_iff_toFreeGroup_eq_one`, `PaperLib.FreeInverseMonoid.even_length_of_isIdempotentElem`, `PaperLib.FreeInverseMonoid.exists_firstVisit_singleton`, `PaperLib.FreeInverseMonoid.exists_firstVisit_isReduced`, `PaperLib.FreeInverseMonoid.exists_lastVisit_isReduced`.

**Literature-linked results**

- *theorem, exact match* — Scheiblich-Munn theorem: two words represent the same element of the free inverse monoid iff they have the same reduced FreeGroup value and the same Munn tree, yielding natural partial order, F-inverse, and idempotent characterizations. (8 declarations; Scheiblich 1973)

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Munn 1974](https://doi.org/10.1112/plms/s3-29.3.385), *Free Inverse Semigroups*; [Scheiblich 1973](https://doi.org/10.1090/s0002-9939-1973-0310093-1), *Free inverse semigroups*; [Exel 1998](https://doi.org/10.1090/s0002-9939-98-04575-4), *Partial actions of groups and actions of inverse semigroups*


### Interoperability of Action Categories, Inductive Groupoids, and Partial Categories

`PaperLib.GroupTheory.InverseSemigroup.PartialCatGroupoidInterop.PartialInductiveAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/PartialCatGroupoidInterop/PartialInductiveAction.lean) · 98 public theorems · 24 definitions · 1,484 lines

Bridges single-sorted partial categories (`CategoryTheory.PartialCategory`), ESN inductive groupoids (`InductiveGroupoid`), Nystedt global groupoid actions (`CategoryTheory.GlobalGroupoidAction`), and action categories (`CategoryTheory.ActionCategory`).

**Public declarations** (extracted from source; the module docstring lists none)

`actionTotalPartialCategory`, `actionTotalPartialCategory_comp_iff`, `actionTotalPartialCategory_comp`, `actionTotalPartialCategory_isIdentity_iff`, `actionTotalIdentitiesEquiv`, `actionGroupoidPartialGroupoid`, `actionGroupoidPartialGroupoid_comp_iff`, `actionGroupoidPartialGroupoid_mul`, `actionGroupoidPartialGroupoid_isIdentity_iff`, `actionGroupoidPartialGroupoid_toPartialCategory`, `ofCatGroupoid_toPartialCategory_eq_ofSmallCategory`, `actionTotalIsoOfSmallCategory`, `actionGroupoidIsoOfCatGroupoid`, `actionGroupoid_toPartialCategory_total`, `actionTotalMapHom`, `actionTotalMapHom_id`, `actionTotalMapHom_comp`, `isStrongHom_actionTotalMap_iff`, `actionTotalMapStrongHom`, `inductiveGroupoidToPartialGroupoid`, `inductiveGroupoidToPartialGroupoid_comp_iff`, `inductiveGroupoidToPartialGroupoid_mul`, `inductiveGroupoidToPartialGroupoid_isIdentity_iff`, `inductiveGroupoidToPartialCategory`, `inductiveGroupoidToPartialCategory_comp_iff`, `inductiveGroupoidToPartialCategory_comp`, `inductiveGroupoidToPartialCategory_isIdentity_iff`, `inductiveGroupoidToPartialGroupoid_isInductiveGroupoid`, `partialCategory_restrictedComp_assoc_iff`, `partialCategory_restrictedComp_assoc_left_iff`, `partialCategory_restrictedComp_triple_eq`, `inductiveGroupoid_restrictedComp_assoc_iff`, `inductiveGroupoid_restrictedComp_triple_eq`, `esnCarrierInductiveGroupoid`, `esnToPartialCategoryIso`, `esnRoundTripPartialCategoryIso`, `inductiveGroupoidToPartialGroupoid_pseudoproduct_eq`, `inductiveGroupoidToPartialCategory_restrict_unique_iff`, `inductiveGroupoidToPartialCategory_corestrict_unique_iff`, `inductiveGroupoidToPartialCategory_pseudoproduct_eq_comp` …

**Sources**: Riehl 2017, *Category Theory in Context*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*


### Finite Paterson Groupoids, Clifford's Characterization, and Sharpness Witnesses

`PaperLib.GroupTheory.InverseSemigroup.PatersonUniversalGroupoid.FinitePatersonClifford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/PatersonUniversalGroupoid/FinitePatersonClifford.lean) · 16 public theorems · 2 definitions · 640 lines

This module specializes Paterson's universal groupoid $\mathcal{G}_u(S)$ to finite inverse semigroups and establishes Clifford's structural and groupoid-isotropy characterization for arbitrary inverse semigroups, proved under standard Lean axioms:

1. **Finite Paterson universal groupoids (`patersonTotalEquiv`)**: when `S` is finite, both the object space `PatersonGroupoid S` and the arrow space `Quiver.Total (PatersonGroupoid S)` are finite, discrete, compact, and Hausdorff. We construct the canonical bijection `patersonTotalEquiv S : Quiver.Total (PatersonGroupoid S) ≃ S` sending an arrow to its unique minimal germ representative at a principal character, together with the source/target formulas (`patersonTotalEquiv_left`, `patersonTotalEquiv_right`), inversion and composition laws (`patersonTotalEquiv_geomInv`, `patersonTotalEquiv_comp`, `patersonTotalEquiv_geomComp`), and the natural-order slice characterization (`mem_patersonSlice_iff_finite`, `symm_mem_patersonSlice_iff`).
2. **Clifford's theorem (`cliffordInverseSemigroup_semilatticeOfGroups`)**: for any inverse semigroup `S`, `Semigroup.IsCliffordSemigroup S` is equivalent to normality $x x^* = x^* x$, to $\mathcal{D} = \mathcal{H}$, to a `Semigroup.StrongSemilattice` decomposition into groups (via `strongSemilatticeMulEquivToGroupInverse`), and to pure isotropy of `PatersonGroupoid S` (`isCliffordSemigroup_iff_patersonGroupoid_isotropy`).
3. **Private non-vacuity and sharpness checks**:
- `SymmetricInverseMonoid 2` gives a finite nontrivial non-Clifford inverse semigroup whose Paterson groupoid is ample with injective `patersonSliceHom` and non-isotropy arrows;
- `Semigroup.StrongSemilattice` over `Bool` with fiber `Multiplicative (ZMod 2)` gives a finite nontrivial Clifford semigroup that is not a group and has a pure-isotropy ample Paterson groupoid with non-identity isotropy arrows.

**Public declarations** (extracted from source; the module docstring lists none)

`patersonTotalEquiv`, `patersonTotalEquiv_symm_apply`, `patersonTotalEquiv_symm_left`, `patersonTotalEquiv_symm_right`, `patersonTotalEquiv_left`, `patersonTotalEquiv_right`, `patersonTotalEquiv_geomInv`, `patersonTotalEquiv_symm_geomInv`, `patersonTotalEquiv_comp`, `patersonTotalEquiv_geomComp`, `mem_patersonSlice_iff_finite`, `symm_mem_patersonSlice_iff`, `isCliffordSemigroup_iff_patersonGroupoid_isotropy`, `strongSemilatticeMulEquivToGroupInverse`, `strongSemilatticeMulEquivToGroupInverse_apply`, `strongSemilatticeMulEquivToGroupInverse_symm_apply`, `strongSemilattice_toGroupInverse_isCliffordSemigroup`, `cliffordInverseSemigroup_semilatticeOfGroups`

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; Petrich 1984, *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*; [Clifford 1941](https://doi.org/10.2307/1968781), *Semigroups Admitting Relative Inverses*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*


### Paterson's Universal Groupoid and Filter Spectrum

`PaperLib.GroupTheory.InverseSemigroup.PatersonUniversalGroupoid.PatersonGermGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/PatersonUniversalGroupoid/PatersonGermGroupoid.lean) · 64 public theorems · 14 definitions · 1,273 lines

Flags: 1 formalization caveat

This module develops Paterson's universal groupoid model for an arbitrary inverse semigroup $S$ (`InverseSemigroup S`) and connects it to the bisection representation of $S$, proved under standard Lean axioms:

1. **Filter / character spectrum (`FilterSpectrum S`)**: nonempty multiplicative characters $\chi : E(S) \to \mathrm{Bool}$ on `Semigroup.IdempotentPoset S`, equipped with the product topology. We prove `T2Space`, `ZeroDimensionalSpace`, and `LocallyCompactSpace` (since multiplicative maps form a closed subset of the compact Hausdorff zero-dimensional space $E(S) \to \mathrm{Bool}$, and removing the zero character leaves an open locally compact subset), establish clopenness and compactness of cylinder sets `cylinderSet e`, and show that for finite $S$ the spectrum is finite discrete compact and bijective to $E(S)$ via principal filters `principalEquiv`.
2. **Paterson genuine action and universal groupoid (`PatersonGroupoid S`)**: the canonical conjugation partial homeomorphisms `patersonPartialHomeomorph S s` from `cylinderSet (domIdem s)` to `cylinderSet (ranIdem s)` assemble into `patersonAction S : InverseSemigroup.GenuineAction`, whose germ groupoid `PatersonGroupoid S` is an ample topological groupoid (`PaperLib.CategoryTheory.IsAmpleGroupoid`). The canonical compact open bisection slices `patersonSlice S s` and `patersonSliceBisection S s` induce an injective star-preserving homomorphism `patersonSliceHom` reflecting `NaturalLE` (`inverseSemigroup_germGroupoid_bisectionIso`).

**Public declarations** (extracted from source; the module docstring lists none)

`FilterSpectrum`, `ext`, `toFun_eq_coe`, `coe_mk`, `map_inf`, `map_inf_eq_true_iff`, `exists_true`, `map_eq_true_of_le`, `isEmbedding_coe`, `continuous_eval`, `cylinderSet`, `cylinderSet_def`, `mem_cylinderSet_iff`, `isOpen_cylinderSet`, `isClosed_cylinderSet`, `isClopen_cylinderSet`, `isCompact_cylinderSet`, `cylinderSet_inter`, `cylinderSet_mono`, `iUnion_cylinderSet`, `principal`, `principal_apply`, `mem_cylinderSet_principal_iff`, `cylinderSet_nonempty`, `principal_injective`, `principal_inj`, `exists_eq_principal`, `principalEquiv`, `principalEquiv_apply`, `principalEquiv_symm_principal`, `principal_principalEquiv_symm`, `domIdem`, `val_domIdem`, `ranIdem`, `val_ranIdem`, `domIdem_star`, `ranIdem_star`, `domIdem_of_idempotent`, `ranIdem_of_idempotent`, `conjIdem` …

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*; [Exel 2008](https://doi.org/10.1007/s00574-008-0080-7), *Inverse semigroups and combinatorial C*-algebras*


### Steinberg Algebra Isomorphism and Matrix Decomposition for Finite Inverse Semigroups

`PaperLib.GroupTheory.InverseSemigroup.PatersonUniversalGroupoid.SteinbergMatrixDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/PatersonUniversalGroupoid/SteinbergMatrixDecomposition.lean) · 32 public theorems · 21 definitions · 1,419 lines

This module establishes Steinberg's groupoid-algebra isomorphism and the Munn–Ponizovskiĭ–Steinberg $\mathcal{D}$-class matrix decomposition for finite inverse semigroups over arbitrary commutative rings, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Arrow basis (`arrowBasis`)**: singleton sets `{a}` in `Quiver.Total (PatersonGroupoid S)` are compact open bisections when `S` is finite, giving an `R`-basis with multiplication `arrowBasis_mul`, basis expansion `eq_sum_arrowBasis`, and unit decomposition `one_eq_sum_idempotent_arrowBasis`.
2. **Stage 1 (`monoidAlgebraEquivSteinbergAlgebra`)**: extending `patersonSliceMagmaHom` yields `MonoidAlgebra R S ≃ₙₐ[R] SteinbergAlgebra R (PatersonGroupoid S)` with explicit Möbius inversion inverse (`naturalOrderMu`) on the natural partial order of `S`.
3. **Stage 2 (`steinbergAlgebraEquivMatrixProduct`)**: coordinatizing each $\mathcal{D}$-class `d` over a base idempotent `dBaseIdem S d` gives `SteinbergAlgebra R (PatersonGroupoid S) ≃ₐ[R] ∀ d, Matrix (IdemInDClass S d) (IdemInDClass S d) (MonoidAlgebra R (MaximalSubgroup (dBaseIdem S d).1))` (with `IdempotentPoset.MaximalSubgroup`), yielding `monoidAlgebraEquivMatrixProduct` and `steinbergBooleanAlgebra_finiteInverse_matrixIso`.
4. **Private non-vacuity and non-commutativity check**: on `SymmetricInverseMonoid 3` over `ℤ`, we certify privately that `Fintype.card = 34`, that both algebras are non-commutative, and that the four $\mathcal{D}$-classes have idempotent counts `1, 3, 3, 1` and maximal subgroup orders `1, 1, 2, 6`.

**Public declarations** (extracted from source; the module docstring lists none)

`isOpenBisection_singleton_paterson`, `arrowBasis`, `arrowBasis_def`, `arrowBasis_apply`, `arrowBasis_self`, `arrowBasis_ne`, `eq_sum_arrowBasis`, `arrowBasis_mul_of_eq`, `arrowBasis_mul_of_ne`, `arrowBasis_mul`, `one_eq_sum_idempotent_arrowBasis`, `patersonSliceMagmaHom`, `patersonSliceMagmaHom_def`, `patersonSliceMagmaHom_apply`, `naturalOrderMu`, `naturalOrderMu_self`, `naturalOrderMu_eq_zero_of_not_naturalLE`, `sum_naturalOrderMu_right`, `sum_naturalOrderMu_left`, `monoidAlgebraEquivSteinbergAlgebra`, `monoidAlgebraEquivSteinbergAlgebra_single`, `monoidAlgebraEquivSteinbergAlgebra_symm_patersonSlice`, `monoidAlgebraEquivSteinbergAlgebra_symm_arrowBasis`, `coeff_monoidAlgebraEquivSteinbergAlgebra_symm_arrowBasis`, `IdemInDClass`, `mk_domIdem`, `mk_ranIdem`, `dBaseIdem`, `dClassBridge`, `dClassBridge_mul_star`, `star_mul_dClassBridge`, `ranIdem_dClassBridge`, `domIdem_dClassBridge`, `dCoord_mem_greenHClass_at`, `steinbergAlgebraEquivMatrixProduct`, `steinbergAlgebraEquivMatrixProduct_arrowBasis_self`, `steinbergAlgebraEquivMatrixProduct_arrowBasis_ne`, `monoidAlgebraEquivMatrixProduct`, `monoidAlgebraEquivMatrixProduct_apply`, `monoidAlgebraEquivMatrixProduct_symm_apply` …

**Sources**: Okniński 1991, *Semigroup algebras*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Steinberg 2009](https://doi.org/10.1016/j.aim.2009.09.001), *A groupoid approach to discrete inverse semigroup algebras*; [Steinberg 2016](https://doi.org/10.1007/978-3-319-43932-7), *Representation Theory of Finite Monoids*; [Munn 1961](https://doi.org/10.1017/s2040618500034286), *A Class of Irreducible matrix representations of an Arbitrary Inverse Semigroup*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*


### Polycyclic Monoids and Polycyclic Generating Sets

`PaperLib.GroupTheory.InverseSemigroup.PolycyclicMonoid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/PolycyclicMonoid/Basic.lean) · 77 public theorems · 12 definitions · 1,046 lines

Algebraic foundations for inverse monoids with zero (`PaperLib.Semigroup.InverseMonoidWithZero`), inverse-monoid generating sets (`PaperLib.InverseMonoid.IsGeneratingSet`), abstract polycyclic monoids (`PaperLib.Semigroup.IsPolycyclicGeneratingSet`, `PaperLib.Semigroup.IsPolycyclicMonoid`), the canonical normal-form polycyclic monoid $\mathcal{P}_\alpha$ (`PaperLib.Semigroup.PolycyclicMonoid`), its faithful partial-bijection representation into `InverseSemigroup.PartialPerm (FreeMonoid α)` (`PaperLib.Semigroup.PolycyclicMonoid.toPartialPerm`, `PaperLib.Semigroup.PolycyclicMonoid.toPartialPermMonoidHom`), idempotent semilattice and natural partial order characterizations, quantitative finiteness and cardinality bounds for two-sided multiplication fibers, and the cardinal-indexed $\kappa$-polycyclic monoid $\mathcal{P}_\kappa$ (`PaperLib.Semigroup.CardinalPolycyclicMonoid`).

**Main definitions**

- `PaperLib.Semigroup.InverseMonoidWithZero`: inverse monoid with a two-sided absorbing zero.
- `PaperLib.InverseMonoid.IsGeneratingSet`: inverse-monoid generating set predicate.
- `PaperLib.Semigroup.IsPolycyclicGeneratingSet`, `PaperLib.Semigroup.IsPolycyclicMonoid`: abstract polycyclic generating sets and polycyclic monoids.
- `PaperLib.Semigroup.PolycyclicMonoid`, `PaperLib.Semigroup.PolycyclicMonoid.toPartialPerm`, `PaperLib.Semigroup.PolycyclicMonoid.toPartialPermMonoidHom`, `PaperLib.Semigroup.PolycyclicMonoid.gen`, `PaperLib.Semigroup.PolycyclicMonoid.posHom`, `PaperLib.Semigroup.PolycyclicMonoid.genSet`, `PaperLib.Semigroup.CardinalPolycyclicMonoid`: canonical reduced normal-form polycyclic monoid $\mathcal{P}_\alpha$, its partial-bijection representation, generators, positive-word embedding, and cardinal-indexed $\mathcal{P}_\kappa$.

**Main results**

- `PaperLib.Semigroup.InverseMonoidWithZero.star_zero`, `PaperLib.Semigroup.InverseMonoidWithZero.star_eq_zero`, `PaperLib.Semigroup.greenRClass_zero`, `PaperLib.Semigroup.greenLClass_zero`, `PaperLib.Semigroup.greenHClass_zero`, `PaperLib.MulEquiv.map_zero_of_mulZeroClass`.
- `PaperLib.InverseMonoid.IsGeneratingSet.induction_on`, `PaperLib.Semigroup.isPolycyclicGeneratingSet_iff_submonoid_closure`, `PaperLib.Semigroup.IsPolycyclicGeneratingSet.nontrivial`, `PaperLib.Semigroup.IsPolycyclicGeneratingSet.two_le_card`.
- `PaperLib.Semigroup.PolycyclicMonoid.mem_toPartialPerm_elem_iff`, `PaperLib.Semigroup.PolycyclicMonoid.toPartialPerm_injective`, `PaperLib.Semigroup.PolycyclicMonoid.instInverseMonoidWithZero`, `PaperLib.Semigroup.PolycyclicMonoid.isPolycyclicGeneratingSet_genSet`, `PaperLib.Semigroup.PolycyclicMonoid.instIsPolycyclicMonoid`, `PaperLib.Semigroup.PolycyclicMonoid.isIdempotentElem_elem_iff`, `PaperLib.Semigroup.PolycyclicMonoid.mem_idempotents_iff_eq_zero_or_exists_elem_self`, `PaperLib.Semigroup.PolycyclicMonoid.idempotents_eq`, `PaperLib.Semigroup.PolycyclicMonoid.naturalLE_elem_self_iff`, `PaperLib.Semigroup.PolycyclicMonoid.mul_eq_fiber_eq_empty_of_eq_zero`, `PaperLib.Semigroup.PolycyclicMonoid.ncard_mul_eq_fiber_elem_le`, `PaperLib.Semigroup.PolycyclicMonoid.finite_mul_eq_fiber`, `PaperLib.Semigroup.PolycyclicMonoid.finite_mul_eq_fiber_of_ne_zero`, `PaperLib.Semigroup.isPolycyclicGeneratingSet_cardinalPolycyclicMonoid`, `PaperLib.Semigroup.isPolycyclicMonoid_cardinalPolycyclicMonoid`.

**Literature-linked results**

- *theorem, exact match* — Proves the Cuntz-polycyclic orthogonality relations x * x^* = 1 and x * y^* = 0 (x != y), injectivity of the partial-bijection representation, characterization of idempotents p^* p and their natural partial order via prefix extension, and finiteness of nonzero multiplication fibers. (7 declarations; Lawson 1998; Paterson 1999; Exel 2008)

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*; [Exel 2008](https://doi.org/10.1007/s00574-008-0080-7), *Inverse semigroups and combinatorial C*-algebras*


### Word-Congruence Presentation of Polycyclic Monoids

`PaperLib.GroupTheory.InverseSemigroup.PolycyclicMonoid.Presentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/PolycyclicMonoid/Presentation.lean) · 30 public theorems · 16 definitions · 720 lines

Nivat–Perrot signed-word congruence presentation $\mathcal{M}_{\alpha^\pm}^0 / {\sim}$ of the polycyclic monoid over an arbitrary alphabet $\alpha$, extending `PaperLib.GroupTheory.InverseSemigroup.PolycyclicMonoid.Basic`:

1. **Congruence presentation** (`PaperLib.Semigroup.PolycyclicWordRel`, `PaperLib.Semigroup.polycyclicWordCon`, `PaperLib.Semigroup.PresentedPolycyclicMonoid`): the quotient of `WithZero (FreeMonoid (α × Bool))` by the multiplicative congruence generated by `(x · x⁻¹, 1)` and `(x · y⁻¹, 0)` ($x \ne y$).
2. **Involution and inverse-monoid structure**: formal word-reversal anti-involution descending to `PresentedPolycyclicMonoid α`, making it a `PaperLib.Semigroup.InverseMonoidWithZero` and (when `Nontrivial α`) a `PaperLib.Semigroup.IsPolycyclicMonoid`.
3. **Canonical presentation equivalence and discrete-model bridge** (`PaperLib.Semigroup.presentedPolycyclicMulEquiv`, `PaperLib.Semigroup.presentedPolycyclicDiscreteMulEquiv`): explicit multiplicative and `star`-preserving isomorphism `PresentedPolycyclicMonoid α ≃* PolycyclicMonoid α` whose inverse is the algebraic normal-form inclusion `PaperLib.Semigroup.PresentedPolycyclicMonoid.ofPolycyclicNormalForm` (distinct from the topological type-synonym equivalences `PaperLib.Semigroup.DiscretePolycyclicMonoid.ofPolycyclic` and `PaperLib.Semigroup.CompactPolycyclicMonoid.ofPolycyclic` in `PaperLib.GroupTheory.InverseSemigroup.PolycyclicMonoid.Topological`), together with the induced multiplicative equivalence `PresentedPolycyclicMonoid α ≃* DiscretePolycyclicMonoid α` intertwining `DiscretePolycyclicMonoid.ofPolycyclic` with `ofPolycyclicNormalForm`.

**Main definitions**

- `PaperLib.Semigroup.PolycyclicWordRel`, `PaperLib.Semigroup.polycyclicWordCon`, `PaperLib.Semigroup.PresentedPolycyclicMonoid`: signed-word generating relations, congruence, and word-presented polycyclic monoid $\mathcal{M}_{\alpha^\pm}^0 / {\sim}$.
- `PaperLib.Semigroup.PresentedPolycyclicMonoid.instMonoid`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.instZero`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.instMonoidWithZero`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.instStar`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.instInverseMonoidWithZero`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.mk`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.of`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.genSet`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.evalHom`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.ofPolycyclicNormalForm`.
- `PaperLib.Semigroup.presentedPolycyclicMulEquiv`, `PaperLib.Semigroup.presentedPolycyclicDiscreteMulEquiv`: canonical multiplicative isomorphisms onto `PolycyclicMonoid α` and `DiscretePolycyclicMonoid α`.

**Main results**

- `PaperLib.Semigroup.polycyclicWordCon_def`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.of_true_mul_of_false_self`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.of_true_mul_of_false_of_ne`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.star_zero`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.star_of`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.ofPolycyclicNormalForm_zero`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.ofPolycyclicNormalForm_elem`.
- `PaperLib.Semigroup.presentedPolycyclicMulEquiv_zero`, `PaperLib.Semigroup.presentedPolycyclicMulEquiv_one`, `PaperLib.Semigroup.presentedPolycyclicMulEquiv_of_true`, `PaperLib.Semigroup.presentedPolycyclicMulEquiv_of_false`, `PaperLib.Semigroup.presentedPolycyclicMulEquiv_star`, `PaperLib.Semigroup.presentedPolycyclicMulEquiv_symm_apply`, `PaperLib.Semigroup.presentedPolycyclicMulEquiv_symm_zero`, `PaperLib.Semigroup.presentedPolycyclicMulEquiv_symm_gen`, `PaperLib.Semigroup.presentedPolycyclicMulEquiv_symm_star_gen`, `PaperLib.Semigroup.presentedPolycyclicDiscreteMulEquiv_apply`, `PaperLib.Semigroup.presentedPolycyclicDiscreteMulEquiv_symm_apply`, `PaperLib.Semigroup.presentedPolycyclicDiscreteMulEquiv_symm_ofPolycyclic`.
- `PaperLib.Semigroup.PresentedPolycyclicMonoid.isPolycyclicGeneratingSet_genSet`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.instIsPolycyclicMonoid`, `PaperLib.Semigroup.PresentedPolycyclicMonoid.isPolycyclicMonoid_iff_nontrivial`.

**Literature-linked results**

- *theorem, exact match* — Proves that the word-presented quotient satisfies the polycyclic relations, carries an induced involution isomorphic to normal-form PolycyclicMonoid Lambda, and is a polycyclic monoid whenever |Lambda| >= 2. (5 declarations; Lawson 1998; Paterson 1999; Exel 2008)

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*; [Exel 2008](https://doi.org/10.1007/s00574-008-0080-7), *Inverse semigroups and combinatorial C*-algebras*


### Polycyclic Monoid Structure: Congruence-Freeness, Green's Classes, and Rank Invariance

`PaperLib.GroupTheory.InverseSemigroup.PolycyclicMonoid.Structure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/PolycyclicMonoid/Structure.lean) · 74 public theorems · 4 definitions · 1,160 lines

Structural theory for polycyclic monoids extending `PaperLib.GroupTheory.InverseSemigroup.PolycyclicMonoid.Basic`: congruence-freeness of $\mathcal{P}_\alpha$ ($|\alpha| \ge 2$) and the universal isomorphism $\mathcal{P}_\Lambda \simeq^* S$; the positive submonoid $S^+ \simeq^* \Lambda^*$, unique normal forms, Green's $\mathcal{R}$- and $\mathcal{L}$-classes, combinatoriality ($\mathcal{H} = \Delta$), and $0$-bisimplicity both for abstract polycyclic monoids $S$ and for $\mathcal{P}_\alpha$ over arbitrary alphabets $\alpha$; and intrinsic recovery of $\Lambda = \mathrm{Irr}(\mathcal{R}_1)$, unrestricted rank invariance, and finite two-sided multiplication fibers.

**Main definitions**

- `PaperLib.Semigroup.PolycyclicMonoid.congr`: functorial isomorphism $\mathcal{P}_\alpha \simeq^* \mathcal{P}_\beta$ induced by $\alpha \simeq \beta$.
- `PaperLib.Semigroup.polycyclicEvalMulEquiv`: universal isomorphism $\mathcal{P}_\Lambda \simeq^* S$ for any polycyclic generating set $\Lambda \subseteq S$.
- `PaperLib.Semigroup.posSubmonoid`, `PaperLib.Semigroup.posSubmonoidMulEquiv`: positive submonoid $S^+ = \langle \Lambda \rangle$ and canonical isomorphism $\Lambda^* \simeq^* S^+$.

**Main results**

- `PaperLib.Semigroup.PolycyclicMonoid.con_eq_bot_or_top`, `PaperLib.Semigroup.polycyclicEvalMulEquiv_unique`, `PaperLib.Semigroup.IsPolycyclicMonoid.con_eq_bot_or_top`.
- `PaperLib.Semigroup.mul_star_self_of_mem_posSubmonoid`, `PaperLib.Semigroup.ne_zero_of_mem_posSubmonoid`, `PaperLib.Semigroup.star_mul_eq_star_mul_iff_of_mem_posSubmonoid`, `PaperLib.Semigroup.existsUnique_posSubmonoid_normalForm`, `PaperLib.Semigroup.greenRClass_one_eq_posSubmonoid`, `PaperLib.Semigroup.rightUnitSubmonoid_eq_posSubmonoid`, `PaperLib.Semigroup.greenRClass_star_pos`, `PaperLib.Semigroup.greenRClass_star_mul_pos`, `PaperLib.Semigroup.greenRClass_star_mul_self`, `PaperLib.Semigroup.greenRClass_star_pos_inj`, `PaperLib.Semigroup.exists_mem_posSubmonoid_greenRClass_eq`, `PaperLib.Semigroup.existsUnique_mem_posSubmonoid_greenRClass_eq`, `PaperLib.Semigroup.mem_image_star_posSubmonoid_iff_star_mul_eq_one`, `PaperLib.Semigroup.mem_image_star_posSubmonoid_iff_greenL_one`, `PaperLib.Semigroup.greenLClass_one_eq_image_star_posSubmonoid`, `PaperLib.Semigroup.greenLClass_pos`, `PaperLib.Semigroup.greenLClass_star_mul_pos`, `PaperLib.Semigroup.greenLClass_star_mul_self_right`, `PaperLib.Semigroup.greenLClass_pos_inj`, `PaperLib.Semigroup.exists_mem_posSubmonoid_greenLClass_eq`, `PaperLib.Semigroup.existsUnique_mem_posSubmonoid_greenLClass_eq`, `PaperLib.Semigroup.IsPolycyclicMonoid.isCombinatorial`, `PaperLib.Semigroup.IsPolycyclicMonoid.greenD_of_ne_zero`.
- `PaperLib.Semigroup.PolycyclicMonoid.greenRClass_one_eq_range_posHom`, `PaperLib.Semigroup.PolycyclicMonoid.greenRClass_elem`, `PaperLib.Semigroup.PolycyclicMonoid.greenRClass_elem_eq_elem_one`, `PaperLib.Semigroup.PolycyclicMonoid.greenRClass_elem_self`, `PaperLib.Semigroup.PolycyclicMonoid.greenLClass_one_eq_range_star_posHom`, `PaperLib.Semigroup.PolycyclicMonoid.greenLClass_elem`, `PaperLib.Semigroup.PolycyclicMonoid.greenLClass_elem_eq_one_elem`, `PaperLib.Semigroup.PolycyclicMonoid.greenLClass_elem_self`, `PaperLib.Semigroup.PolycyclicMonoid.isCombinatorial`, `PaperLib.Semigroup.PolycyclicMonoid.greenD_of_ne_zero`.
- `PaperLib.Semigroup.IsPolycyclicGeneratingSet.eq_irreducibles_greenRClass_one`, `PaperLib.Semigroup.eq_of_isPolycyclicGeneratingSet`, `PaperLib.MulEquiv.image_isPolycyclicGeneratingSet`, `PaperLib.MulEquiv.isPolycyclicMonoid`, `PaperLib.Semigroup.PolycyclicMonoid.nonempty_mulEquiv_iff_nonempty_equiv`, `PaperLib.Semigroup.PolycyclicMonoid.nonempty_mulEquiv_iff_cardinal_eq`, `PaperLib.Semigroup.existsUnique_cardinal_mulEquiv`, `PaperLib.Semigroup.finite_mul_eq_fiber`, `PaperLib.Semigroup.finite_mul_eq_fiber_of_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves congruence-freeness of P_Lambda for |Lambda| >= 2, Green's R/L/D structure (0-bisimplicity and trivial H-classes), intrinsic recovery of the generating alphabet A as irreducibles of R_1, and classification of polycyclic monoids up to isomorphism by cardinal rank |Lambda|. (10 declarations; Lawson 1998; Paterson 1999; Exel 2008)

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*; [Exel 2008](https://doi.org/10.1007/s00574-008-0080-7), *Inverse semigroups and combinatorial C*-algebras*


### Word Lengths, Prefixes, and Restricted Polycyclic Submonoids

`PaperLib.GroupTheory.InverseSemigroup.PolycyclicMonoid.Submonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/PolycyclicMonoid/Submonoid.lean) · 40 public theorems · 5 definitions · 784 lines

Positive word lengths, signed-word prefix sets, two-sided cancellativity of the positive submonoid $S^+$, and restricted polycyclic submonoids $S_F \le S$ generated by subsets $F \subseteq \Lambda$ of a polycyclic generating set, extending `PaperLib.GroupTheory.InverseSemigroup.PolycyclicMonoid.Structure`.

**Main definitions**

- `PaperLib.Semigroup.posWordLength`: positive word length on `PaperLib.Semigroup.posSubmonoid Λ`.
- `PaperLib.Semigroup.wordPrefixes`, `PaperLib.Semigroup.setPrefixes`: signed-word prefix sets ${\downarrow} a$ and ${\downarrow} C$.
- `PaperLib.Semigroup.cancelMonoidPosSubmonoid`: canonical `CancelMonoid` structure on $S^+$.
- `PaperLib.Semigroup.polycyclicSubmonoid`, `PaperLib.Semigroup.instInverseMonoidWithZeroPolycyclicSubmonoid`: restricted polycyclic submonoid $S_F = \langle F \cup F^* \cup \{0, 1\} \rangle \le S$.

**Main results**

- `PaperLib.Semigroup.posWordLength_one`, `PaperLib.Semigroup.posWordLength_gen`, `PaperLib.Semigroup.posWordLength_mul`, `PaperLib.Semigroup.posWordLength_eq_zero_iff`.
- `PaperLib.Semigroup.finite_wordPrefixes`, `PaperLib.Semigroup.finite_setPrefixes`, `PaperLib.Semigroup.ncard_wordPrefixes_zero`, `PaperLib.Semigroup.ncard_wordPrefixes_star_mul`, `PaperLib.Semigroup.mem_wordPrefixes_star_mul_iff`, `PaperLib.Semigroup.mem_wordPrefixes_of_mem_posSubmonoid_iff`, `PaperLib.Semigroup.one_mem_wordPrefixes_of_ne_zero`, `PaperLib.Semigroup.self_mem_wordPrefixes_of_ne_zero`, `PaperLib.Semigroup.self_mem_wordPrefixes_of_mem_posSubmonoid`.
- `PaperLib.Semigroup.isCancelMul_posSubmonoid`, `PaperLib.Semigroup.mul_left_cancel_of_mem_posSubmonoid`, `PaperLib.Semigroup.mul_right_cancel_of_mem_posSubmonoid`, `PaperLib.Semigroup.mem_wordPrefixes_of_mul_mem`, `PaperLib.Semigroup.mem_setPrefixes_of_mul_mem`, `PaperLib.Semigroup.existsUnique_max_posWordLength_mem_wordPrefixes_inter`.
- `PaperLib.Semigroup.coe_polycyclicSubmonoid_eq_subsemigroup_closure`, `PaperLib.Semigroup.mem_polycyclicSubmonoid_iff`, `PaperLib.Semigroup.polycyclicSubmonoid_inter_greenRClass_one`, `PaperLib.Semigroup.infinite_polycyclicSubmonoid_inter_greenRClass_one`, `PaperLib.Semigroup.isPolycyclicGeneratingSet_polycyclicSubmonoid`, `PaperLib.Semigroup.isPolycyclicMonoid_polycyclicSubmonoid`, `PaperLib.Semigroup.finite_polycyclicGeneratingSet_polycyclicSubmonoid`, `PaperLib.Semigroup.exists_finite_superset_mem_polycyclicSubmonoid`.

**Literature-linked results**

- *theorem, close match* — Proves finiteness of word-prefix sets, two-sided cancellation in the positive submonoid, polycyclic structure of P_B for any subset B with |B| >= 2, and exhaustion of P_A by finite-rank polycyclic submonoids. (7 declarations; Lawson 1998; Paterson 1999)

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*


### Topologies on Polycyclic Monoids

`PaperLib.GroupTheory.InverseSemigroup.PolycyclicMonoid.Topological` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/PolycyclicMonoid/Topological.lean) · 65 public theorems · 16 definitions · 972 lines

Topological-algebraic theory for the discrete and Alexandroff one-point compactified topologies on the canonical polycyclic monoids $\mathcal{P}_\alpha$ and $\mathcal{P}_\kappa$ from `PaperLib.GroupTheory.InverseSemigroup.PolycyclicMonoid.Basic` and `PaperLib.GroupTheory.InverseSemigroup.PolycyclicMonoid.Structure`:

1. **Discrete polycyclic monoids $\mathcal{P}_\alpha^d$ and $\mathcal{P}_\kappa^d$**: `PaperLib.Semigroup.DiscretePolycyclicMonoid` (defined via `def` to isolate its `⊥` topology from `PaperLib.Semigroup.PolycyclicMonoid`) and `PaperLib.Semigroup.DiscreteCardinalPolycyclicMonoid`, with `DiscreteTopology`, `T2Space`, `LocallyCompactSpace`, `ContinuousMul`, `SeparatelyContinuousMul`, `ContinuousStar`, `IsPolycyclicMonoid`, non-compactness for nonempty alphabets (`PaperLib.Semigroup.DiscretePolycyclicMonoid.not_compactSpace`), and topological isomorphism lifting (`PaperLib.Semigroup.DiscretePolycyclicMonoid.continuousMulEquivOfMulEquiv`).
2. **Compactified polycyclic monoids $\mathcal{P}_\alpha^c$ and $\mathcal{P}_\kappa^c$**: `PaperLib.Semigroup.CompactPolycyclicMonoid` and `PaperLib.Semigroup.CompactCardinalPolycyclicMonoid` equipped with the one-point compactification topology around `0`, the explicit Alexandroff homeomorphism `PaperLib.Semigroup.CompactPolycyclicMonoid.homeomorphOnePoint` onto `OnePoint {x : DiscretePolycyclicMonoid α // x ≠ 0}`, compactness, Hausdorffness, local compactness, separate continuity of multiplication (`SeparatelyContinuousMul`), continuity of `star` (`ContinuousStar`), non-discreteness and failure of joint continuity of multiplication for nonempty alphabets (`PaperLib.Semigroup.CompactPolycyclicMonoid.not_discreteTopology`, `PaperLib.Semigroup.CompactPolycyclicMonoid.not_continuousMul`), and topological isomorphism criteria, rank uniqueness, mutual exclusivity, and sharpness at `Empty`.

**Main definitions**

- `PaperLib.Semigroup.DiscretePolycyclicMonoid`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.ofPolycyclic`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.toPolycyclic`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.instInverseMonoidWithZero`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.instTopologicalSpace`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.starHomeomorph`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.continuousMulEquivOfMulEquiv`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.continuousMulEquivCongr`, `PaperLib.Semigroup.DiscreteCardinalPolycyclicMonoid`.
- `PaperLib.Semigroup.CompactPolycyclicMonoid`, `PaperLib.Semigroup.CompactPolycyclicMonoid.ofPolycyclic`, `PaperLib.Semigroup.CompactPolycyclicMonoid.toPolycyclic`, `PaperLib.Semigroup.CompactPolycyclicMonoid.instInverseMonoidWithZero`, `PaperLib.Semigroup.CompactPolycyclicMonoid.instTopologicalSpace`, `PaperLib.Semigroup.CompactPolycyclicMonoid.homeomorphOnePoint`, `PaperLib.Semigroup.CompactPolycyclicMonoid.starHomeomorph`, `PaperLib.Semigroup.CompactPolycyclicMonoid.continuousMulEquivOfMulEquiv`, `PaperLib.Semigroup.CompactPolycyclicMonoid.continuousMulEquivCongr`, `PaperLib.Semigroup.CompactCardinalPolycyclicMonoid`.
- `PaperLib.Semigroup.discreteEmptyContinuousMulEquivCompactEmpty`.

**Main results**

- `PaperLib.Semigroup.DiscretePolycyclicMonoid.instDiscreteTopology`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.instLocallyCompactSpace`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.instContinuousMul`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.instContinuousStar`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.instIsPolycyclicMonoid`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.not_compactSpace`, `PaperLib.Semigroup.DiscretePolycyclicMonoid.continuousMulEquiv_iff_discreteTopology`, `PaperLib.Semigroup.isPolycyclicMonoid_discreteCardinalPolycyclicMonoid`, `PaperLib.Semigroup.not_compactSpace_discreteCardinalPolycyclicMonoid`.
- `PaperLib.Semigroup.CompactPolycyclicMonoid.instIsPolycyclicMonoid`, `PaperLib.Semigroup.CompactPolycyclicMonoid.isOpen_iff`, `PaperLib.Semigroup.CompactPolycyclicMonoid.isOpen_singleton_of_ne_zero`, `PaperLib.Semigroup.CompactPolycyclicMonoid.instCompactSpace`, `PaperLib.Semigroup.CompactPolycyclicMonoid.instT2Space`, `PaperLib.Semigroup.CompactPolycyclicMonoid.locallyCompactSpace`, `PaperLib.Semigroup.CompactPolycyclicMonoid.instSeparatelyContinuousMul`, `PaperLib.Semigroup.CompactPolycyclicMonoid.instContinuousStar`, `PaperLib.Semigroup.CompactPolycyclicMonoid.not_discreteTopology`, `PaperLib.Semigroup.CompactPolycyclicMonoid.tendsto_gen_pow_zero`, `PaperLib.Semigroup.CompactPolycyclicMonoid.tendsto_star_gen_pow_zero`, `PaperLib.Semigroup.CompactPolycyclicMonoid.not_continuousMul`, `PaperLib.Semigroup.CompactPolycyclicMonoid.isOpen_iff_compact_t1_isolated`, `PaperLib.Semigroup.CompactPolycyclicMonoid.continuousMulEquiv_iff_compact_t1_isolated`, `PaperLib.Semigroup.isPolycyclicMonoid_compactCardinalPolycyclicMonoid`, `PaperLib.Semigroup.not_discreteTopology_compactCardinalPolycyclicMonoid`, `PaperLib.Semigroup.not_continuousMul_compactCardinalPolycyclicMonoid`.
- `PaperLib.Semigroup.discretePolycyclicMonoid_continuousMulEquiv_iff`, `PaperLib.Semigroup.compactPolycyclicMonoid_continuousMulEquiv_iff`, `PaperLib.Semigroup.discreteCardinalPolycyclicMonoid_continuousMulEquiv_iff`, `PaperLib.Semigroup.compactCardinalPolycyclicMonoid_continuousMulEquiv_iff`, `PaperLib.Semigroup.isEmpty_discrete_continuousMulEquiv_compact_of_nonempty_left`, `PaperLib.Semigroup.isEmpty_discrete_continuousMulEquiv_compact_of_nonempty_right`.

**Literature-linked results**

- *theorem, exact match* — Proves that the one-point compactification topology on P_Lambda makes inversion continuous and multiplication separately continuous (but not jointly continuous since x^n -> 0 while x^n (x^*)^n = 1), and classifies topological isomorphisms within and between the discrete and compact models. (8 declarations; Bardyla 2016; Pettis 1950; Lawson 1998)

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*; [Bardyla 2016](https://arxiv.org/abs/1609.02865), *Classifying locally compact semitopological polycyclic monoids*; [Pettis 1950](https://doi.org/10.2307/1969471), *On Continuity and Openness of Homomorphisms in Topological Groups*


### The Symmetric Inverse Category $\mathcal{I}$

`PaperLib.GroupTheory.InverseSemigroup.SymmetricInverse.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/SymmetricInverse/Category.lean) · 67 public theorems · 15 definitions · 622 lines

This module formalizes the symmetric inverse category $\mathcal{I}$ (`PaperLib.SymmetricInverseCat`) of partial bijections between finite sets $\mathrm{Fin}\,m$ and $\mathrm{Fin}\,n$ as a strict $\mathbb{N}$-object tensor category (`StrictNatTensorCat`), relates its endomorphism monoids to `PaperLib.SymmetricInverseMonoid n` via `PaperLib.SymmetricInverseCat.endMonoidMulEquiv`, defines canonical generators and basic relations in $\mathcal{I}$, and sets up the digraph $\Delta_{\mathcal{I}}$ and defining relation set $\Xi_{\mathcal{I}}$ for East's tensor category presentation of $\mathcal{I}$.

**Main definitions**

- `PaperLib.pequivTensor`: horizontal disjoint sum of partial bijections `Fin m₁ ≃. Fin n₁` and `Fin m₂ ≃. Fin n₂`, together with its `@[simp, grind =]` API.
- `PaperLib.SymmetricInverseCat`: the symmetric inverse category $\mathcal{I}$, equipped with `PaperLib.SymmetricInverseCat.instStrictNatTensorCat`, `DecidableEq`, `Inhabited`, `Nontrivial`, and canonical generators `PaperLib.SymmetricInverseCat.swapMor`, `PaperLib.SymmetricInverseCat.cupMor`, `PaperLib.SymmetricInverseCat.capMor`, `PaperLib.SymmetricInverseCat.lamMor`, `PaperLib.SymmetricInverseCat.rhoMor`.
- `PaperLib.SymmetricInverseCat.endMonoidMulEquiv`: monoid isomorphism between `PaperLib.CategoryTheory.NatCat.EndMonoid PaperLib.SymmetricInverseCat n` and `PaperLib.SymmetricInverseMonoid n`.
- `PaperLib.SymmInvTensorGen`, `PaperLib.symmInvTensorSrc`, `PaperLib.symmInvTensorTgt`, `PaperLib.symmInvTensorEval`, `PaperLib.symmInvTensorHom`, `PaperLib.SymmInvTensorRel`, `PaperLib.symmInvTensorRels`.

**Main results**

- `PaperLib.pequivTensor_trans`: bifunctoriality of horizontal disjoint sum with respect to relational composition.
- `PaperLib.SymmetricInverseCat.swapMor_ne_idMor_two`: nontriviality witness $X \ne \iota_2$.
- `PaperLib.SymmetricInverseCat.swapMor_comp_swapMor`, `PaperLib.SymmetricInverseCat.braid_swapMor`, `PaperLib.SymmetricInverseCat.capMor_comp_cupMor`, `PaperLib.SymmetricInverseCat.swapMor_comp_cup_tensor_id`, `PaperLib.SymmetricInverseCat.cap_tensor_id_comp_swapMor`: soundness of the defining relations `(I1)`–`(I2)` in $\mathcal{I}$.
- `PaperLib.SymmetricInverseCat.lamMor_comp_rhoMor`: section-retraction identity $\lambda_n \circ \rho_n = \iota_n$.

**Sources**: [East 2023](https://doi.org/10.4171/jca/82), *Presentations for tensor categories*; [FitzGerald & Leech 1998](https://doi.org/10.1017/s1446788700039227), *Dual symmetric inverse monoids and representation theory*; [Lipscomb 1996](https://doi.org/10.1090/surv/046), *Symmetric Inverse Semigroups*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category Theory in Context*


### East's Tensor Category Presentation of $\mathcal{I}$

`PaperLib.GroupTheory.InverseSemigroup.SymmetricInverse.CategoryPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/SymmetricInverse/CategoryPresentation.lean) · 8 public theorems · 15 definitions · 1,289 lines

This module proves East's 3-generator, 5-relation strict tensor category presentation $\mathrm{TCat}\langle \Delta_{\mathcal{I}} : \Xi_{\mathcal{I}} \rangle$ of the symmetric inverse category $\mathcal{I}$ (`PaperLib.SymmetricInverseCat.hasTensorCatPresentation`), deduces the canonical strict tensor isomorphism `PaperLib.SymmetricInverseCat.presentedEquiv`, and exposes reusable congruence rewriting lemmas for whiskered generators under `PaperLib.CategoryTheory.tensorConGen PaperLib.symmInvTensorRels`.

**Main definitions**

- `PaperLib.SymmetricInverseCat.presentedEquiv`: canonical strict tensor equivalence $\mathrm{TCat}\langle \Delta_{\mathcal{I}} : \Xi_{\mathcal{I}} \rangle \simeq \mathcal{I}$.

**Main results**

- `PaperLib.SymmetricInverseCat.tensorConGen_cup_tensor_idMor`, `PaperLib.SymmetricInverseCat.tensorConGen_cap_tensor_idMor`, `PaperLib.SymmetricInverseCat.tensorConGen_whiskerTensorEdge_cup_succ`, `PaperLib.SymmetricInverseCat.tensorConGen_whiskerTensorEdge_cap_succ`: sliding rules for whiskered `cup` and `cap` edges modulo `tensorConGen symmInvTensorRels`.
- `PaperLib.SymmetricInverseCat.hasTensorCatPresentation`: East's tensor presentation theorem for $\mathcal{I}$.
- `PaperLib.SymmetricInverseCat.surjective_symmInvTensorHom`, `PaperLib.SymmetricInverseCat.symmInvTensorHom_eq_iff`, `PaperLib.SymmetricInverseCat.not_tensorConGen_cross_idMor`.

**Sources**: [East 2023](https://doi.org/10.4171/jca/82), *Presentations for tensor categories*; [Lipscomb 1996](https://doi.org/10.1090/surv/046), *Symmetric Inverse Semigroups*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category Theory in Context*


### The Symmetric Inverse Monoid $\mathcal{I}_n$: Algebraic API and Presentations

`PaperLib.GroupTheory.InverseSemigroup.SymmetricInverse.Monoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/SymmetricInverse/Monoid.lean) · 61 public theorems · 29 definitions · 1,106 lines

This module formalizes the finite symmetric inverse monoid $\mathcal{I}_n$ (`PaperLib.SymmetricInverseMonoid`) of partial bijections on $\mathbf{n} = \{0, \dots, n - 1\}$ under left-to-right relational composition, together with the Gilbert–East presentation ($n \ge 0$) and Popova's minimal-generator presentation ($n \ge 1$).

**Main definitions**

- `PaperLib.SymmetricInverseMonoid`, `PaperLib.SymmetricInverseMonoid.dom`, `PaperLib.SymmetricInverseMonoid.ran`, `PaperLib.SymmetricInverseMonoid.partialId`, `PaperLib.SymmetricInverseMonoid.ofPerm`, `PaperLib.SymmetricInverseMonoid.sGen`, `PaperLib.SymmetricInverseMonoid.eGen`.
- `PaperLib.SymmInvGen`, `PaperLib.symmInvEval`, `PaperLib.SymmInvRel`, `PaperLib.symmInvRels`, `PaperLib.SymmetricInverseMonoid.presentedMulEquiv`.
- `PaperLib.PopovaGen`, `PaperLib.popovaEval`, `PaperLib.PopovaRel`, `PaperLib.popovaRels`, `PaperLib.SymmetricInverseMonoid.popovaMulEquiv`.

**Main results**

- `PaperLib.SymmetricInverseMonoid.instInverseSemigroup`, `PaperLib.SymmetricInverseMonoid.isUnit_iff_dom_eq_univ`.
- `PaperLib.SymmetricInverseMonoid.surjective_lift_symmInvEval`, `PaperLib.SymmetricInverseMonoid.lift_symmInvEval_eq_iff`: Gilbert–East presentation of $\mathcal{I}_n$ ($n \ge 0$).
- `PaperLib.SymmetricInverseMonoid.surjective_lift_popovaEval`, `PaperLib.SymmetricInverseMonoid.lift_popovaEval_eq_iff`: Popova's minimal-generator presentation of $\mathcal{I}_n$ ($n \ge 1$).

**Sources**: [Lipscomb 1996](https://doi.org/10.1090/surv/046), *Symmetric Inverse Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [East 2006](https://doi.org/10.1080/00927870500542689), *A Presentation of the Singular Part of the Symmetric Inverse Monoid*


### The Singular Symmetric Inverse Semigroup $\mathrm{Sing}(\mathcal{I}_n)$ and East's Presentation

`PaperLib.GroupTheory.InverseSemigroup.SymmetricInverse.Singular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/SymmetricInverse/Singular.lean) · 25 public theorems · 28 definitions · 1,492 lines

This module formalizes the singular ideal $\mathrm{Sing}(\mathcal{I}_n) = \mathcal{I}_n \setminus \mathcal{S}_n$ (`PaperLib.SingularSymmetricInverse`) of non-bijective partial bijections on `Fin n`, East's rank-$(n-1)$ near-identities $f_{i,j}$ (`PaperLib.SingularSymmetricInverse.fGen`), and East's positive semigroup presentation $\langle X_S \mid R_S \rangle^+$ of $\mathrm{Sing}(\mathcal{I}_n)$ for $n \ge 2$.

**Main definitions**

- `PaperLib.SingularSymmetricInverse`, `PaperLib.SingularSymmetricInverse.fGen`.
- `PaperLib.SingSymmInvGen`, `PaperLib.singSymmInvEval`, `PaperLib.SingSymmInvRel`, `PaperLib.singSymmInvRels`, `PaperLib.SingularSymmetricInverse.presentedMulEquiv`.

**Main results**

- `PaperLib.SingularSymmetricInverse.not_isUnit_val`, `PaperLib.SingularSymmetricInverse.equivNotIsUnit`, `PaperLib.SingularSymmetricInverse.nontrivial_of_two_le`.
- `PaperLib.SingularSymmetricInverse.surjective_lift_singSymmInvEval`, `PaperLib.SingularSymmetricInverse.lift_singSymmInvEval_eq_iff`, `PaperLib.SingularSymmetricInverse.presentedSemigroup_nontrivial_of_two_le`, `PaperLib.SingularSymmetricInverse.of_singSymmInvRels_ne_of_ne`.

**Sources**: [East 2006](https://doi.org/10.1080/00927870500542689), *A Presentation of the Singular Part of the Symmetric Inverse Monoid*; [East 2015](https://doi.org/10.1007/s00012-015-0347-y), *A symmetrical presentation for the singular part of the symmetric inverse monoid*; [Lipscomb 1996](https://doi.org/10.1090/surv/046), *Symmetric Inverse Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Natural Partial Order, ESN Inductive Groupoids, Munn's Theorem, and $\mathcal{I}(X)$

`PaperLib.GroupTheory.InverseSemigroup.WagnerPreston.SymmetricInverseOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/WagnerPreston/SymmetricInverseOrder.lean) · 75 public theorems · 28 definitions · 1,491 lines

This module extends the canonical inverse semigroup carriers in `PaperLib.Algebra.Group.{InverseSemigroup,PseudogroupQuantale}` and `PaperLib.GroupTheory.Semigroup.{GreenRelations,MunnSemilattice}` with:

1. **Unique inverses & Wagner–Preston embedding** (`idempotents_commute_unique_inverse`, `wagnerPreston_injective_hom`): equivalence with regularity plus commuting idempotents, generalized inverse laws, and order-embedding and compatibility reflection of `wagnerPrestonHom`.
2. **Natural partial order & ESN inductive groupoid correspondence**: `domIdem`, `ranIdem`, `restrictElem`, `corestrictElem`, pseudoproduct reconstruction, `InductiveGroupoid.{u}`, `toInductiveGroupoid`, `InductiveGroupoid.toInverseSemigroup`, and the round-trip isomorphism `esnRoundTripEquiv : S ≃* (toInductiveGroupoid S).carrier`.
3. **Munn's congruence & Munn's theorem** (`munnCongr`, `munnRel`, `IsFundamental`, `isFundamental_iff_centralizer_idempotents`): kernel of `munnRepHom`, maximality among idempotent-separating congruences via Lallement's lemma, and the centralizer characterization.
4. **Structure of $\mathcal{I}(X)$**: `(SymmetricInverseMonoid X)ˣ ≃* Equiv.Perm X`, `Semigroup.IdempotentPoset (SymmetricInverseMonoid X) ≃o Set X`, and `card_symmetricInverseMonoid`.
5. **Non-vacuity & sharpness witnesses**: `SymmetricInverseMonoid (Fin 2)` (cardinality `7`, non-commutative, non-group, fundamental, nontrivial ESN groupoid), `groupToInverseSemigroup`, and negative witnesses on multiplicative `ℤ` and `SymmetricInverseMonoid (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`InverseSemigroup`, `SymmetricInverseMonoid`, `idempotents_commute_unique_inverse`, `inverseSemigroupOfRegularComm`, `star_mul_rev`, `star_star_eq`, `star_idempotent_eq`, `unique_inverse_laws`, `wagnerPrestonHom_le_iff`, `wagnerPrestonHom_areCompatible_iff`, `wagnerPreston_injective_hom`, `domIdem`, `val_domIdem`, `ranIdem`, `val_ranIdem`, `domIdem_star`, `ranIdem_star`, `domIdem_of_idempotent`, `ranIdem_of_idempotent`, `mul_domIdem`, `ranIdem_mul`, `domIdem_mono`, `ranIdem_mono`, `restrictElem`, `corestrictElem`, `restrictElem_domIdem`, `corestrictElem_ranIdem`, `restrictElem_le`, `corestrictElem_le`, `domIdem_restrictElem`, `ranIdem_corestrictElem`, `domIdem_restrictElem_of_le`, `ranIdem_corestrictElem_of_le`, `restrictElem_mono`, `corestrictElem_mono`, `restrictElem_unique_iff`, `corestrictElem_unique_iff`, `domIdem_mul_of_dom_eq_ran`, `ranIdem_mul_of_dom_eq_ran`, `esn_pseudoproduct_eq_mul` …

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; Petrich 1984, *Inverse Semigroups*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Munn 1970](https://doi.org/10.1093/qmath/21.2.157), *Fundamental Inverse Semigroups*; [Nambooripad 1980](https://doi.org/10.1017/s0013091500003801), *The natural partial order on a regular semigroup*; [Mitsch 1986](https://doi.org/10.1090/s0002-9939-1986-0840614-0), *A Natural Partial Order for Semigroups*


### Inverse Semigroups: Natural Partial Order, Wagner–Preston Embedding, $\sigma$, and Munn Theory

`PaperLib.GroupTheory.InverseSemigroup.WagnerPrestonMunn.WagnerPrestonOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/InverseSemigroup/WagnerPrestonMunn/WagnerPrestonOrder.lean) · 60 public theorems · 7 definitions · 1,017 lines

This module develops a unified, universe-polymorphic theory of inverse semigroups on top of `InverseSemigroup`, `InverseSemigroup.PartialPerm`, `Semigroup.IdempotentPoset`, `InverseSemigroup.minGroupCon`, `InverseSemigroup.MaxGroupQuotient`, `PaperLib.GroupTheory.InverseWreathCohom.munnCongr`, `PaperLib.GroupTheory.InverseWreathCohom.IsFundamental`, and `InverseSemigroup.ExelMonoid`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.InverseSemigroup.idempotentPosetInfSemigroupOrderIso`: canonical order isomorphism `Semigroup.IdempotentPoset (InfSemigroup E) ≃o E` for any meet-semilattice `E`.
- `PaperLib.GroupTheory.InverseSemigroup.compatInf`: explicit compatible binary meet candidate `a * (star b * b)` in an inverse semigroup.
- `PaperLib.GroupTheory.InverseSemigroup.wagnerPrestonOrderEmbedding`: bundled order embedding `(S, naturalPartialOrder S) ↪o PartialPerm S` induced by `wagnerPrestonHom`.
- `PaperLib.GroupTheory.InverseSemigroup.wagnerPrestonGroupUnitHom`, `PaperLib.GroupTheory.InverseSemigroup.wagnerPrestonCayleyHom`: group unit lift and Cayley permutation embedding `G →* Equiv.Perm G` via `(PartialPerm G)ˣ ≃* Equiv.Perm G`.
- `PaperLib.GroupTheory.InverseSemigroup.maxGroupQuotientMap`, `PaperLib.GroupTheory.InverseSemigroup.maxGroupQuotientCongr`: functoriality of the maximal group quotient `MaxGroupQuotient`.

**Main results**

- `PaperLib.GroupTheory.InverseSemigroup.idempotents_commute_semilattice`, `PaperLib.GroupTheory.InverseSemigroup.idempotentSemilattice_val_inf`, `PaperLib.GroupTheory.InverseSemigroup.idempotentSemilattice_le_iff`, `PaperLib.GroupTheory.InverseSemigroup.idempotentSemilattice_inf_isGLB`, `PaperLib.GroupTheory.InverseSemigroup.generalizedInverse_laws`, `PaperLib.GroupTheory.InverseSemigroup.inverseSemigroup_ext_of_toSemigroup_eq`, `PaperLib.GroupTheory.InverseSemigroup.hasUniqueInverses_iff_existsUnique_inverseSemigroup`: Lawson–Munn characterization of unique inverses, meet-semilattice order on idempotents, generalized inverse laws, and uniqueness of extending `InverseSemigroup` instances.
- `PaperLib.GroupTheory.InverseSemigroup.ehresmannLawson_naturalPartialOrder`, `PaperLib.GroupTheory.InverseSemigroup.naturalLE_four_way_tfae`, `PaperLib.GroupTheory.InverseSemigroup.compatInf_isGLB`, `PaperLib.GroupTheory.InverseSemigroup.domIdem_compatInf`, `PaperLib.GroupTheory.InverseSemigroup.ranIdem_compatInf`, `PaperLib.GroupTheory.InverseSemigroup.greenR_iff_eq_of_naturalLE`, `PaperLib.GroupTheory.InverseSemigroup.greenL_iff_eq_of_naturalLE`: Ehresmann–Lawson natural partial order, greatest lower bounds of compatible pairs, and Green cancellation under `NaturalLE`.
- `PaperLib.GroupTheory.InverseSemigroup.wagnerPreston_symmetricInverse_embedding`, `PaperLib.GroupTheory.InverseSemigroup.wagnerPrestonHom_compatInf_mem_iff`, `PaperLib.GroupTheory.InverseSemigroup.wagnerPreston_group_cayley_embedding`: Wagner–Preston embedding into `PartialPerm S` preserving meets of compatible pairs, and Cayley specialization for groups.
- `PaperLib.GroupTheory.InverseSemigroup.minGroupCon_characterizations`, `PaperLib.GroupTheory.InverseSemigroup.minGroupCon_universal_minimality`, `PaperLib.GroupTheory.InverseSemigroup.isEUnitary_tfae`, `PaperLib.GroupTheory.InverseSemigroup.munnCongr_eq_ker_munnRepHom`, `PaperLib.GroupTheory.InverseSemigroup.munnCongr_le_greenH`, `PaperLib.GroupTheory.InverseSemigroup.isFundamental_munnQuotient`, `PaperLib.GroupTheory.InverseSemigroup.munnCongr_maximality_and_fundamental`: minimum group congruence $\sigma$, five-way $E$-unitary equivalence, and Munn congruence $\mu$ with fundamentality of $S / \mu$.

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; Petrich 1984, *Inverse Semigroups*


