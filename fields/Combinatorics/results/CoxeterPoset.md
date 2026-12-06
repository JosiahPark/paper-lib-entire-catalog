# Coxeter Poset

Area `PaperLib.Combinatorics.CoxeterPoset` of DeepMind's PaperLib: 20 modules, 1,007 public theorems, 195 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BhzOrder` | 72 | The Bergeron–Hohlweg–Zabrocki Partial Order on Coxeter Groups |
| `Biclosed` | 16 | Biclosed Sets of Positive Geometric Roots and Inversion-Set Characterization |
| `CambrianCone` | 44 | Skip-Root Bases and Simplicial Cambrian Cones |
| `ChamberInterval` | 65 | Contragredient Tits Chambers and Weak-Order Chamber Intervals |
| `ElnitskyBruhat` | 17 | Symmetric-Group Bruhat Order and Elnitsky Border Precedence |
| `ElnitskyPolygon` | 110 | Generalized Elnitsky Polygons, Borders, and Horizontal Coordinates |
| `ElnitskyTiling` | 48 | Coxeter E-Embeddings and Elnitsky Polygon Tilings |
| `HigherBruhat/Orders` | 79 | Higher Bruhat Orders: Packets, Admissible Orders, and Packet Flips |
| `HigherBruhat/Realizable` | 63 | Realizable Sets, Packet Segmentations, and Single-Step Inclusion |
| `HigherBruhat/Ziegler` | 14 | Ziegler's Isomorphism and the Manin--Schechtman Theorem |
| `LatticeCongruence` | 46 | Lattice Congruences, Reading Projections, and Contracted Covers |
| `NewmanLattice` | 34 | Value Inversions, Type-$A$ Weak Order, and Multinomial Newman Lattices |
| `PermWeakOrder` | 32 | Weak Bruhat Order on the Symmetric Group |
| `ShardOrder` | 56 | Shard Intersection Order, Lower-Interval Isomorphism, and Möbius Function |
| `Sortable/Basic` | 30 | Periodic Subwords, First Reduced Positions, and `c`-Sortable Elements |
| `Sortable/Cambrian` | 25 | Downward Cambrian Retraction and Skip-Prefixes for `c`-Sortable Elements |
| `Sortable/Recursion` | 8 | Parabolic and Cyclic Recursions for `c`-Sortable Elements |
| `WeakLattice` | 116 | Dihedral Joins and Björner's Weak-Order Lattice Theorem |
| `WeakMobius` | 30 | Weak-Order Möbius Function and Maximal Chains on Coxeter Groups |
| `WeakOrder` | 102 | Reflection Inversion Sets and Weak Orders on Coxeter Groups |

### The Bergeron–Hohlweg–Zabrocki Partial Order on Coxeter Groups

`PaperLib.Combinatorics.CoxeterPoset.BhzOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/BhzOrder.lean) · 72 public theorems · 7 definitions · 884 lines

Let `cs : CoxeterSystem M W` be a Coxeter system on a group `W` with simple reflections indexed by `B`. Every element `w : W` factors uniquely along `cs.parabolic J` as `w = w^J * w_J`, where `w^J = cs.minimalCosetRep J w` has minimal length in its left coset and `w_J = cs.rightParabolicPart J w` lies in `cs.parabolic J`, with additive lengths.

**Main declarations**

- `CoxeterSystem.rightParabolicPart`, `CoxeterSystem.isMinimalCosetRep_mul_of_subset`, `CoxeterSystem.rightParabolicPart_rightParabolicPart_of_subset`, `CoxeterSystem.minimalCosetRep_eq_mul_of_subset`: right parabolic decomposition and nested compatibility for `I ⊆ K`.
- `CoxeterSystem.support_mul_of_length_add`, `CoxeterSystem.support_eq_union_minimalCosetRep_rightParabolicPart`: support additivity.
- `CoxeterSystem.parabolicSystem_support`, `CoxeterSystem.parabolicSystem_minimalCosetRep`, `CoxeterSystem.parabolicSystem_rightParabolicPart`: restriction to `cs.parabolicSystem J`.
- `CoxeterSystem.BhzLE`, `CoxeterSystem.BhzPoset`, `CoxeterSystem.isMax_bhzPoset_iff`, `CoxeterSystem.bhzIciEquiv`, `CoxeterSystem.bhzFixedSupportEquiv`: BHZ poset structure, maximal elements, and upper-ideal bijections.
- `CoxeterSystem.mu_bhzPoset`: exact Möbius function formula on `cs.BhzPoset`.
- `CoxeterSystem.exists_bhzOrder_witnesses_permCoxeterSystem`: concrete witnesses on `S₃`.

**Literature-linked results**

- *theorem, close match* — Parabolic coset factorization identities, poset axioms, interval decompositions, and Mobius function formulas for the BHZ poset on Coxeter groups. (72 declarations; Hohlweg, Lange & Thomas 2010; Deodhar 1977; Björner & Brenti 2005)

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Hohlweg, Lange & Thomas 2010](https://doi.org/10.1016/j.aim.2010.07.005), *Permutahedra and generalized associahedra*; [Deodhar 1977](https://doi.org/10.1007/bf01390109), *Some characterizations of Bruhat ordering on a Coxeter group and determination of the relative Möbius function*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*


### Biclosed Sets of Positive Geometric Roots and Inversion-Set Characterization

`PaperLib.Combinatorics.CoxeterPoset.Biclosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/Biclosed.lean) · 16 public theorems · 1 definitions · 545 lines

For an arbitrary Coxeter system `cs : CoxeterSystem M W` (with no finiteness assumptions on `B` or `W`), this module develops the theory of **biclosed sets** of positive geometric roots:

1. **Biclosed sets (`CoxeterSystem.IsBiclosed`)**: subsets `A ⊆ cs.posGeometricRoots` closed under two-element root cones (`cs.rootCone {α, β} ⊆ A` for `α, β ∈ A`) whose complements in `cs.posGeometricRoots` are likewise closed under two-element root cones.
2. **Complement symmetry**: `A ⊆ cs.posGeometricRoots` is biclosed if and only if `cs.posGeometricRoots \ A` is biclosed.
3. **Inversion sets are biclosed**: every root inversion set `cs.rootInversions w` is biclosed.
4. **Finite biclosed sets are root inversion sets**: every finite biclosed set `A` equals `cs.rootInversions w` for a unique `w : W`; thus `(cs.IsBiclosed A ∧ A.Finite)` characterizes the root inversion sets of `W`.
5. **Non-vacuity witnesses**: explicit proper biclosed and non-biclosed subsets on `TauCeti.permCoxeterSystem 3`, and an infinite biclosed set on `CoxeterMatrix.infiniteDihedral` not of the form `cs.rootInversions w`.

**Main declarations**

- `CoxeterSystem.IsBiclosed`, `CoxeterSystem.isBiclosed_def`, `CoxeterSystem.isBiclosed_iff`, `CoxeterSystem.IsBiclosed.subset_posGeometricRoots`, `CoxeterSystem.IsBiclosed.closed`, `CoxeterSystem.IsBiclosed.coclosed`, `CoxeterSystem.isBiclosed_empty`, `CoxeterSystem.isBiclosed_posGeometricRoots`.
- `CoxeterSystem.IsBiclosed.sdiff`, `CoxeterSystem.isBiclosed_sdiff_iff`.
- `CoxeterSystem.rootInversions_simple`, `CoxeterSystem.isBiclosed_rootInversions`.
- `CoxeterSystem.exists_rootInversions_eq_of_isBiclosed`, `CoxeterSystem.existsUnique_rootInversions_eq_of_isBiclosed`, `CoxeterSystem.isBiclosed_and_finite_iff_exists_rootInversions`.
- `CoxeterSystem.exists_isBiclosed_and_not_isBiclosed_permCoxeterSystem`, `CoxeterSystem.isBiclosed_posGeometricRoots_infiniteDihedral`.

**Literature-linked results**

- *theorem, exact match* — Characterization of finite biclosed sets of positive geometric roots as exactly the reflection root-inversion sets of elements of the Coxeter group. (16 declarations; Dyer 1993; Björner & Brenti 2005)

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Dyer 1993](https://openalex.org/W2496965601), *Hecke algebras and shellings of Bruhat intervals*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*


### Skip-Root Bases and Simplicial Cambrian Cones

`PaperLib.Combinatorics.CoxeterPoset.CambrianCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/CambrianCone.lean) · 44 public theorems · 5 definitions · 955 lines

Let `cs : CoxeterSystem M W` be a Coxeter system with simple reflections indexed by `B`, acting on `B →₀ ℝ` via `cs.geometricRepresentation` and on `Module.Dual ℝ (B →₀ ℝ)` via the contragredient action `cs.dualRepresentation`. For any generator list `c : List B` and element `v : W`, this module introduces Reading's skip-roots `cs.skipRoot c v t`, the recursively defined Cambrian root sets `cs.cambrianRoots c v`, and the dual Cambrian cones `cs.cambrianCone c v`.

**Main declarations**

- `CoxeterSystem.skipRoot`: the skip-root `v_{< j_c(v, t)}(α_t) ∈ cs.geometricRoots`, with parabolic deletion and cyclic shift recursions for `c`-sortable elements.
- `CoxeterSystem.cambrianRoots` and `CoxeterSystem.cambrianCone`: the Cambrian root set `C_c(v)` and its nonnegative dual cone `K_c(v) ⊆ Module.Dual ℝ (B →₀ ℝ)`.
- `CoxeterSystem.cambrianRoots_eq_image_skipRoot`, `CoxeterSystem.linearIndependent_skipRoot_subtype`, `CoxeterSystem.span_cambrianRoots`, and `CoxeterSystem.ncard_cambrianRoots`: skip-root parameterization, linear independence, parabolic subspace span, and cardinality of `cs.cambrianRoots c v`.
- `CoxeterSystem.cambrianBasis`, `CoxeterSystem.cambrianDualBasis`, `CoxeterSystem.mem_cambrianCone_iff_dualBasis`, and `CoxeterSystem.cambrianCone_inter_neg_eq_singleton_zero`: full skip-root basis of `B →₀ ℝ`, dual ray basis of `Module.Dual ℝ (B →₀ ℝ)`, simplicial conical-hull expansion, and pointedness.
- `CoxeterSystem.disjoint_openFundamentalChamber_cambrianCone`: disjointness of `cs.cambrianCone c v` from `cs.openFundamentalChamber` for non-identity `c`-sortable `v`.
- `CoxeterSystem.chamber_subset_cambrianCone_cambrianProj` and `CoxeterSystem.biUnion_cambrianCone_eq_univ`: chamber coarsening `w D ⊆ K_c(π_↓^c(w))` and complete fan covering in finite Coxeter systems.

**Literature-linked results**

- *theorem, close match* — Inductive recurrences for skip-roots, linear independence of Cambrian root bases, union of Tits chambers over Cambrian fibers, and Cambrian fan decomposition. (44 declarations; Hohlweg & Lange 2007; Hohlweg, Lange & Thomas 2010)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Hohlweg & Lange 2007](https://doi.org/10.1007/s00454-007-1319-6), *Realizations of the Associahedron and Cyclohedron*; [Hohlweg, Lange & Thomas 2010](https://doi.org/10.1016/j.aim.2010.07.005), *Permutahedra and generalized associahedra*


### Contragredient Tits Chambers and Weak-Order Chamber Intervals

`PaperLib.Combinatorics.CoxeterPoset.ChamberInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/ChamberInterval.lean) · 65 public theorems · 12 definitions · 987 lines

Let `cs : CoxeterSystem M W` be a Coxeter system with simple reflections indexed by `B`, acting on `B →₀ ℝ` through `cs.geometricRepresentation`. Working in the algebraic dual `Module.Dual ℝ (B →₀ ℝ)` under the contragredient action `cs.dualRepresentation`, this module establishes the bijection between positive geometric roots and reflections, its restriction to a bijection between geometric root inversions and left reflection inversions, finite chamber covering when `W` and `B` are finite, and half-space convexity of weak-order chamber intervals.

**Main declarations**

- `CoxeterSystem.posGeometricRoots` and `CoxeterSystem.negGeometricRoots`: positive and negative geometric roots in `B →₀ ℝ`.
- `CoxeterSystem.dualRepresentation`: the contragredient representation of `W` on `Module.Dual ℝ (B →₀ ℝ)`.
- `CoxeterSystem.rootInversions`: the set of positive geometric roots sent to negative roots by `w⁻¹`.
- `CoxeterSystem.fundamentalChamber`, `CoxeterSystem.openFundamentalChamber`, `CoxeterSystem.chamber`, and `CoxeterSystem.openChamber`: the closed and open fundamental chambers and Coxeter chambers in `Module.Dual ℝ (B →₀ ℝ)`.
- `CoxeterSystem.rootSubspace`: the coordinate subspace of `B →₀ ℝ` spanned by simple roots in `J`, preserved by `cs.parabolic J`.
- `CoxeterSystem.reflectionOfPosRoot` and `CoxeterSystem.rootInversionsEquivLeftInversions`: canonical bijections `cs.posGeometricRoots ≃ {t : W // cs.IsReflection t}` and `cs.rootInversions w ≃ cs.leftInversions w`.
- `CoxeterSystem.iUnion_chamber_eq_univ`: when `W` and `B` are finite, the closed Coxeter chambers cover `Module.Dual ℝ (B →₀ ℝ)`.
- `CoxeterSystem.biUnion_chamber_rightWeakIcc`: half-space intersection formula for the union of closed chambers over any right weak order interval `[a, b]_R` in a finite Coxeter system.

**Literature-linked results**

- *theorem, close match* — Bijection between root inversions and left reflection inversions, hyperplane separation of contragredient chambers, and chamber union formulas over right weak intervals. (65 declarations; Björner 1984; Deodhar 1977; Björner & Brenti 2005)

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Björner 1984](https://doi.org/10.1090/conm/034/777701), *Orderings of Coxeter groups*; [Deodhar 1977](https://doi.org/10.1007/bf01390109), *Some characterizations of Bruhat ordering on a Coxeter group and determination of the relative Möbius function*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*


### Symmetric-Group Bruhat Order and Elnitsky Border Precedence

`PaperLib.Combinatorics.CoxeterPoset.ElnitskyBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/ElnitskyBruhat.lean) · 17 public theorems · 0 definitions · 526 lines

Connects the strong Bruhat order on `TauCeti.permCoxeterSystem n` (`Equiv.Perm (Fin n)`) to the planar border geometry of `ElnitskyPolygon` (Elnitsky 1997; Björner–Brenti 2005).

**Public declarations** (extracted from source; the module docstring lists none)

`angleBorderVertex_mul_swap_of_le`, `angleBorderVertex_mul_swap_of_lt_le`, `angleBorderVertex_mul_swap_of_add_one_le`, `angleHorizCoord_mul_swap_eq_of_not_mem_Ioo`, `angleHorizCoord_lt_angleHorizCoord_mul_swap_iff`, `angleBorderPrecedes_mul_swap`, `angleBorderPrecedes_of_bruhatStep`, `angleBorderPrecedes_of_bruhatLE`, `horizCoord_lt_horizCoord_mul_swap_iff`, `borderPrecedes_of_bruhatStep`, `borderPrecedes_of_bruhatLE`, `isTile_of_bruhatLE`, `borderPrecedes_finThree_step_witness`, `borderPrecedes_finThree_bruhat_witness`, `isTile_finThree_bruhat_witness`, `not_bruhatLE_finThree_witness`, `not_borderPrecedes_finThree_witness`

**Literature-linked results**

- *theorem, close match* — Monotonicity of horizontal coordinates along transposition Bruhat steps and border-precedence characterization of strong Bruhat order on Elnitsky polygons. (17 declarations; Elnitsky 1997; Humphreys 1990)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Elnitsky 1997](https://doi.org/10.1006/jcta.1997.2723), *Rhombic Tilings of Polygons and Classes of Reduced Words in Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Generalized Elnitsky Polygons, Borders, and Horizontal Coordinates

`PaperLib.Combinatorics.CoxeterPoset.ElnitskyPolygon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/ElnitskyPolygon.lean) · 110 public theorems · 26 definitions · 886 lines

Flags: 4 formalization caveats

Planar polygon geometry attached to `Equiv.Perm (Fin n)` for strictly increasing `θ : Fin n → ℝ` in `(0, π)` and the equally-spaced specialization `edgeAngle n α`, following Elnitsky (1997): edge vectors `angleVec`, inverse slopes `angleSlope`, border vertices `angleBorderVertex`, edges `angleBorderEdge`, borders `angleBorder`, height `angleMaxHeight`, horizontal slices `angleHorizCoord` (existence, uniqueness, continuity, `angleBorder_injective`, `1`-Lipschitzness on `[π / 4, 3 * π / 4]`), precedence `AngleBorderPrecedes`, polygons `anglePolygon`, tiles `IsAngleTile`, and equally-spaced specializations (`edgeAngle`, `border`, `ePolygon`, `ePolygonId`, `horizCoord`, `BorderPrecedes`, `IsTile`) with `Equiv.Perm (Fin 2)` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`angleVec`, `angleVec_def`, `angleVec_fst`, `angleVec_snd`, `angleVec_snd_pos`, `abs_angleVec_fst_le_snd`, `angleSlope`, `angleSlope_def`, `angleSlope_mul_snd`, `abs_angleSlope_le_one`, `strictMono_angleSlope`, `angleBorderVertex`, `angleBorderVertex_def`, `angleBorderVertex_zero`, `angleBorderVertex_succ`, `angleBorderVertex_of_le`, `angleBorderVertex_n`, `angleMaxHeight`, `angleMaxHeight_def`, `angleMaxHeight_zero`, `angleBorderVertex_n_snd`, `angleMaxHeight_nonneg`, `angleMaxHeight_pos`, `angleBorderVertex_snd_mono`, `angleBorderVertex_snd_lt_succ`, `angleBorderVertex_snd_lt_of_lt`, `angleBorderVertex_snd_mem_Icc`, `angleBorderEdge`, `angleBorderEdge_def`, `mem_angleBorderEdge_iff`, `angleBorder`, `angleBorder_def`, `mem_angleBorder`, `angleBorderVertex_mem_angleBorder`, `angleEdgeHorizCoord`, `angleEdgeHorizCoord_def`, `angleEdgeHorizCoord_left`, `angleEdgeHorizCoord_right`, `angleEdgeHorizCoord_eq_right_sub`, `mem_angleBorderEdge_iff_eq_angleEdgeHorizCoord` …

**Literature-linked results**

- *theorem, close match* — Piecewise-linear continuity and monotonicity of Elnitsky border coordinates, convexity and interior characterizations of Elnitsky polygons, and antisymmetry of border precedence. (110 declarations; Elnitsky 1997)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Elnitsky 1997](https://doi.org/10.1006/jcta.1997.2723), *Rhombic Tilings of Polygons and Classes of Reduced Words in Coxeter Groups*


### Coxeter E-Embeddings and Elnitsky Polygon Tilings

`PaperLib.Combinatorics.CoxeterPoset.ElnitskyTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/ElnitskyTiling.lean) · 48 public theorems · 12 definitions · 729 lines

Develops Elnitsky's E-embedding condition and word-indexed polygon tilings for general Coxeter systems `cs : CoxeterSystem M W` (Elnitsky 1997; Björner–Brenti 2005):

- `CoxeterSystem.IsEEmbedding`: an injective homomorphism `φ : W →* Equiv.Perm (Fin n)` carrying `cs.RightWeakLE` into `(TauCeti.permCoxeterSystem n).BruhatLE`, equivalently characterized via strict weak comparisons or simple right-extension covers.
- `Elnitsky.embBorder`, `Elnitsky.embHorizCoord`, `Elnitsky.embPolygon`, `Elnitsky.embStdPolygon`, `Elnitsky.embPolygonInterior`, `Elnitsky.strictEmbPolygonInterior`, `Elnitsky.EmbBorderPrecedes`, and `Elnitsky.IsEmbTile`: pulled-back polygon geometry along `φ`.
- `Elnitsky.wordTiling`, `Elnitsky.tilingSet`, and `Elnitsky.IsWordTiling`: the tiling of `embStdPolygon φ α (cs.wordProd ω)` by consecutive prefix-product tiles of a reduced word `ω`, proved via `CoxeterSystem.IsEEmbedding.isWordTiling_of_isReduced`, `Elnitsky.wordTiling_mem_tilingSet`, `Elnitsky.sUnion_wordTiling_eq_embStdPolygon`, `Elnitsky.disjoint_strictEmbPolygonInterior_wordProd_take`, and `Elnitsky.biUnion_embPolygonInterior_eq`.
- Positive and negative witnesses on `TauCeti.permCoxeterSystem 3` at `α = π / 4`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsEEmbedding`, `isEEmbedding_def`, `isEEmbedding_iff_strict`, `isEEmbedding_iff_length_mul_simple`, `injective`, `bruhatLE_of_rightWeakLE`, `embBorder`, `embBorder_def`, `embHorizCoord`, `embHorizCoord_def`, `embPolygon`, `embPolygon_def`, `mem_embPolygon_iff`, `embStdPolygon`, `embStdPolygon_def`, `embStdPolygon_eq_ePolygonId`, `mem_embStdPolygon_iff`, `embPolygonInterior`, `embPolygonInterior_def`, `mem_embPolygonInterior_iff`, `embPolygonInterior_self`, `embPolygonInterior_subset_embPolygon`, `strictEmbPolygonInterior`, `strictEmbPolygonInterior_def`, `mem_strictEmbPolygonInterior_iff`, `strictEmbPolygonInterior_subset_embPolygonInterior`, `interior_embPolygon_subset`, `EmbBorderPrecedes`, `embBorderPrecedes_def`, `embBorderPrecedes_iff`, `EmbBorderPrecedes.refl`, `EmbBorderPrecedes.trans`, `EmbBorderPrecedes.antisymm`, `IsEmbTile`, `isEmbTile_def`, `isEmbTile_iff`, `IsEmbTile.refl`, `IsEmbTile.trans`, `IsEmbTile.antisymm`, `wordTiling` …

**Literature-linked results**

- *theorem, exact match* — Characterization of E-embeddings via Bruhat step preservation and correspondence between reduced words in Coxeter groups and interior-disjoint Elnitsky polygon tilings. (48 declarations; Elnitsky 1997; Humphreys 1990)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Elnitsky 1997](https://doi.org/10.1006/jcta.1997.2723), *Rhombic Tilings of Polygons and Classes of Reduced Words in Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Higher Bruhat Orders: Packets, Admissible Orders, and Packet Flips

`PaperLib.Combinatorics.CoxeterPoset.HigherBruhat.Orders` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/HigherBruhat/Orders.lean) · 79 public theorems · 39 definitions · 1,266 lines

Combinatorial foundation for Manin--Schechtman higher Bruhat orders on finite linearly ordered ground sets `V : Finset α`:

- `HigherBruhat.packet`, `HigherBruhat.SharePacket`, `HigherBruhat.sharePacket_iff_card_inter`
- `HigherBruhat.lexLt`, `HigherBruhat.antiLt`, `HigherBruhat.erase_lexLt_erase_iff`
- `HigherBruhat.FinsetOrder`, `HigherBruhat.FinsetOrder.rev`, `HigherBruhat.FinsetOrder.restrict`, `HigherBruhat.FinsetOrder.swapAdj`, `HigherBruhat.FinsetOrder.ofStrictTotalOn`
- `HigherBruhat.IsAdmissible`, `HigherBruhat.AdmOrder`, `HigherBruhat.invSet`, `HigherBruhat.invSet_rev`
- `HigherBruhat.ElemEquivOne`, `HigherBruhat.ElemEquiv`, `HigherBruhat.HigherBruhatOrder`, `HigherBruhat.invSetQ`, `HigherBruhat.elemEquiv_iff_invSet_eq`
- `HigherBruhat.flippablePackets`, `HigherBruhat.packetFlip`, `HigherBruhat.invSet_packetFlip`, `HigherBruhat.UpwardFlip`, `HigherBruhat.ManinSchechtmanLE`, `HigherBruhat.instPartialOrderHigherBruhatOrder`

**Public declarations** (extracted from source; the module docstring lists none)

`packet`, `packet_def`, `mem_packet`, `card_packet`, `packet_subset_powersetCard`, `SharePacket`, `sharePacket_symm`, `disjoint_packet_of_not_sharePacket`, `mem_packet_erase`, `eq_erase_of_mem_packet`, `sharePacket_iff_card_inter`, `sharePacket_iff_card_inter'`, `inter_packet_eq_of_sharePacket`, `lexLt`, `antiLt`, `lexLt_iff_symmDiff_min'`, `lexLt_trichotomous`, `isStrictTotalOrder_lexLt`, `isStrictTotalOrder_antiLt`, `insert_lexLt_insert_iff`, `erase_lexLt_erase_iff`, `erase_max'_lexLe_of_mem_packet`, `lexLe_erase_min'_of_mem_packet`, `FinsetOrder`, `lt`, `lt.mem_left`, `lt.mem_right`, `lt_irrefl`, `lt_trans`, `lt_asymm`, `lt_trichotomous`, `length_toList`, `pairwise_lt`, `rev`, `rev_toList`, `rev_rev`, `lt_rev_iff`, `restrict`, `lt_restrict_iff`, `ofStrictTotalOn` …

**Literature-linked results**

- *theorem, close match* — Invariance of inversion sets under elementary commutation of non-sharing packets, upward packet-flip monotonicity, and partial-order axioms for higher Bruhat orders. (79 declarations; Manin & Schechtman 2018; Ziegler 1993)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Manin & Schechtman 2018](https://doi.org/10.2969/aspm/01710289), *Arrangements of Hyperplanes, Higher Braid Groups and Higher Bruhat Orders*; [Ziegler 1993](https://doi.org/10.1016/0040-9383(93)90019-r), *Higher bruhat orders and cyclic hyperplane arrangements*


### Realizable Sets, Packet Segmentations, and Single-Step Inclusion

`PaperLib.Combinatorics.CoxeterPoset.HigherBruhat.Realizable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/HigherBruhat/Realizable.lean) · 63 public theorems · 10 definitions · 1,136 lines

This module develops Ziegler's realizable-set formulation of higher Bruhat orders on arbitrary finite linearly ordered ground sets `V : Finset α`:

1. **Packet prefixes, suffixes, and realizability**: `HigherBruhat.IsLexPrefix`, `HigherBruhat.IsLexSuffix`, the four-way partition `prefixPackets` ($J_p$), `suffixPackets` ($J_s$), `fullPackets` ($J_F$), `emptyPackets` ($J_\varnothing$), and `HigherBruhat.IsRealizable`, `HigherBruhat.RealizableSet`.
2. **Complements, subset decompositions, and convexity**: `HigherBruhat.prefixPackets_sdiff`, `HigherBruhat.suffixPackets_sdiff`, `HigherBruhat.isRealizable_iff_convex`, and `HigherBruhat.invSet_isRealizable`.
3. **Realizability of $J_s, J_p$, interval segmentations, and forbidden configurations**: `HigherBruhat.suffixPackets_isRealizable`, `HigherBruhat.prefixPackets_isRealizable`, `HigherBruhat.disjoint_fullPackets_emptyPackets`, `HigherBruhat.packet_segmentation`, `HigherBruhat.union_suffix_full_isRealizable`, and `HigherBruhat.disjoint_fullPackets_suffixPackets_suffixPackets`.
4. **Single-step inclusion partial order**: `HigherBruhat.SingleStepCov`, `HigherBruhat.SingleStepLE`, and `HigherBruhat.instPartialOrderRealizableSet`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsLexPrefix`, `IsLexSuffix`, `isLexPrefix_empty`, `isLexSuffix_empty`, `isLexPrefix_univ`, `isLexSuffix_univ`, `isLexPrefix_sdiff_iff`, `isLexSuffix_sdiff_iff`, `not_isLexPrefix_and_isLexSuffix`, `prefixPackets`, `suffixPackets`, `fullPackets`, `emptyPackets`, `mem_prefixPackets`, `mem_suffixPackets`, `mem_fullPackets`, `mem_emptyPackets`, `prefixPackets_subset`, `suffixPackets_subset`, `fullPackets_subset`, `emptyPackets_subset`, `IsRealizable`, `RealizableSet`, `empty_isRealizable`, `powersetCard_isRealizable`, `packet_mem_cases`, `disjoint_prefix_suffix`, `packet_erase_mem_of_prefix`, `packet_erase_notMem_of_prefix`, `packet_erase_notMem_of_suffix`, `packet_erase_mem_of_suffix`, `prefixPackets_sdiff`, `suffixPackets_sdiff`, `fullPackets_sdiff`, `emptyPackets_sdiff`, `isRealizable_sdiff_iff`, `emptyPackets_subset_of_subset`, `fullPackets_subset_of_subset`, `suffixPackets_subset_of_subset`, `prefixPackets_subset_of_subset` …

**Literature-linked results**

- *theorem, close match* — Closure properties of packet prefixes and suffixes, complementation duality on realizable sets, and partial-order properties of single-step inclusion. (63 declarations; Ziegler 1993; Manin & Schechtman 2018)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Ziegler 1993](https://doi.org/10.1016/0040-9383(93)90019-r), *Higher bruhat orders and cyclic hyperplane arrangements*; [Manin & Schechtman 2018](https://doi.org/10.2969/aspm/01710289), *Arrangements of Hyperplanes, Higher Braid Groups and Higher Bruhat Orders*


### Ziegler's Isomorphism and the Manin--Schechtman Theorem

`PaperLib.Combinatorics.CoxeterPoset.HigherBruhat.Ziegler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/HigherBruhat/Ziegler.lean) · 14 public theorems · 8 definitions · 1,462 lines

This module completes the correspondence between Manin--Schechtman higher Bruhat orders `HigherBruhatOrder V k` and Ziegler's single-step inclusion posets `RealizableSet V (k + 1)`:

1. **Prefix characterization & commutation**: `HigherBruhat.isAdmissible_iff_forall_prefix_isRealizable`, `HigherBruhat.exists_elemEquiv_prefix`, `HigherBruhat.exists_elemEquiv_two_prefixes`, and `HigherBruhat.singleStepLE_of_prefixes`.
2. **Ziegler's surjectivity & poset isomorphism**: `HigherBruhat.invSet_surj`, `HigherBruhat.singleStep_flip`, and `HigherBruhat.zieglerOrderIso`.
3. **Manin--Schechtman structure theorem**: `HigherBruhat.rMin_le`, `HigherBruhat.le_rMax`, `HigherBruhat.covBy_iff_upwardFlip`, `HigherBruhat.MaxChain`, and `HigherBruhat.maninSchechtmanMaxChainEquiv`.

**Public declarations** (extracted from source; the module docstring lists none)

`isRealizable_of_isPrefixOf`, `isAdmissible_iff_forall_prefix_isRealizable`, `exists_elemEquiv_prefix`, `exists_elemEquiv_two_prefixes`, `singleStepLE_of_prefixes`, `invSet_surj`, `singleStep_flip`, `zieglerOrderIso`, `zieglerOrderIso_apply`, `isRealizable_iff_exists_admOrder_prefix`, `singleStepLE_iff_exists_admOrder_prefixes`, `singleStepLE_iff_suffixPackets_subset`, `rMin_le`, `le_rMax`, `covBy_iff_upwardFlip`, `MaxChain`, `maninSchechtmanMaxChainEquiv`

**Literature-linked results**

- *theorem, exact match* — Surjectivity of inversion-set maps onto realizable sets, Ziegler order isomorphism, minimum/maximum bounds, and covering-relation equivalence with upward packet flips. (14 declarations; Ziegler 1993; Manin & Schechtman 2018)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Ziegler 1993](https://doi.org/10.1016/0040-9383(93)90019-r), *Higher bruhat orders and cyclic hyperplane arrangements*; [Manin & Schechtman 2018](https://doi.org/10.2969/aspm/01710289), *Arrangements of Hyperplanes, Higher Braid Groups and Higher Bruhat Orders*


### Lattice Congruences, Reading Projections, and Contracted Covers

`PaperLib.Combinatorics.CoxeterPoset.LatticeCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/LatticeCongruence.lean) · 46 public theorems · 4 definitions · 474 lines

For an arbitrary lattice `α`, equivalence relations compatible with binary meets and joins (`LatticeCon α`) form a complete lattice ordered by refinement, have order-convex equivalence classes, and induce a quotient lattice structure on `c.Quotient` satisfying the universal property of lattice homomorphisms (`PaperLib.Order.Lattice.ZeroOneCongruence`, `PaperLib.Order.Lattice.CongruenceQuotient`).

**Main declarations**

- `LatticeCon.r_bot_iff`, `LatticeCon.r_top`, `LatticeCon.r_inf_iff`, `LatticeCon.r_sInf_iff`, `LatticeCon.r_iInf_iff`: relational characterizations on the complete lattice of lattice congruences (`PaperLib.Order.Lattice.ZeroOneCongruence`).
- `LatticeCon.r_of_le_of_le`, `LatticeCon.r_of_mem_Icc`: interval convexity of congruence classes.
- `LatticeCon.mkHom_surjective`, `LatticeCon.lift_comp_mkHom`, `LatticeCon.lift_unique`: surjectivity and universal uniqueness for `c.Quotient` (`PaperLib.Order.Lattice.CongruenceQuotient`).
- `LatticeCon.downProj`, `LatticeCon.upProj`: Reading's downward and upward projections on a finite lattice.
- `LatticeCon.r_iff_mem_Icc`: interval characterization of congruence classes in a finite lattice.
- `LatticeCon.downProj_sup`, `LatticeCon.upProj_inf`: join-preservation of `downProj` and meet-preservation of `upProj`.
- `LatticeCon.instLatticeRangeDownProj`, `LatticeCon.quotientOrderIso`: lattice structure on `Set.range c.downProj` and explicit order isomorphism with `c.Quotient`.
- `LatticeCon.ContractedCovBy`: cover relations `x ⋖ y` contracted by a lattice congruence.
- `LatticeCon.le_iff_contractedCovBy`, `LatticeCon.ext_contractedCovBy`, `LatticeCon.mem_range_downProj_iff_forall_covBy`: recovery of congruences and downward-projected elements from contracted covers on a finite lattice.
- `LatticeCon.ker_fst_bool_nonvacuous`: domain-authentic witness on `Bool × Bool`.

**Literature-linked results**

- *theorem, close match* — Order-convexity of lattice congruence classes, Galois/idempotent properties of downward and upward projections, and determination of congruences by contracted covers. (46 declarations; Grätzer 2011; Caspard, Le Conte de Poly-Barbut & Morvan 2004)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Caspard, Le Conte de Poly-Barbut & Morvan 2004](https://doi.org/10.1016/j.aam.2003.09.002), *Cayley lattices of finite Coxeter groups are bounded*


### Value Inversions, Type-$A$ Weak Order, and Multinomial Newman Lattices

`PaperLib.Combinatorics.CoxeterPoset.NewmanLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/NewmanLattice.lean) · 34 public theorems · 11 definitions · 870 lines

This module develops value-inversion sets on finite symmetric groups $\mathfrak{S}_N$, their identification with the right weak Bruhat order, and the Bennett--Birkhoff multinomial Newman lattices $L(\mathbf{m})$ on multiset permutations:

1. **Value-inversion sets and the right weak Bruhat order on $\mathfrak{S}_N$**: `CoxeterPoset.valInversions` defines $\mathrm{inv}(\pi) = \{(\pi_i, \pi_j) : i < j \text{ and } \pi_i > \pi_j\}$, proves $\#\mathrm{inv}(\pi) = \ell(\pi)$ and injectivity of `valInversions`, identifies `(permCoxeterSystem N).RightWeakLE π σ` with value-inversion inclusion `valInversions π ⊆ valInversions σ`, and characterizes covers in `(permCoxeterSystem N).RightWeak` by adjacent-entry transpositions.
2. **Multinomial Newman lattices $L(\mathbf{m})$**: `CoxeterPoset.MultiPerm m` models multiset permutations of $\{0^{m_0}, \dots, (n-1)^{m_{n-1}}\}$ of total length $N = \sum_a m_a$. Schensted standardization `CoxeterPoset.MultiPerm.stdEmbed` ($\iota : L(\mathbf{m}) \hookrightarrow \mathfrak{S}_N$) embeds $L(\mathbf{m})$ onto the principal right weak-order ideal generated by $\iota(\hat{1})$, equipping $L(\mathbf{m})$ with canonical `PartialOrder`, `Lattice`, and `BoundedOrder` instances and characterizing covers via adjacent numerical swaps.

**Main declarations**

- `CoxeterPoset.valInversions`, `CoxeterPoset.card_valInversions`, `CoxeterPoset.rightWeakLE_iff_valInversions_subset`, `CoxeterPoset.valInversions_injective`, `CoxeterPoset.covBy_rightWeak_iff_transposition`.
- `CoxeterPoset.MultiPerm`, `CoxeterPoset.MultiPerm.stdEmbed`, `CoxeterPoset.MultiPerm.stdEmbed_injective`, `CoxeterPoset.MultiPerm.botMultiPerm`, `CoxeterPoset.MultiPerm.topMultiPerm`, `CoxeterPoset.MultiPerm.range_stdEmbed_eq_Iic`, `CoxeterPoset.MultiPerm.newmanOrderIsoIic`.
- `CoxeterPoset.MultiPerm.instPartialOrder`, `CoxeterPoset.MultiPerm.instLattice`, `CoxeterPoset.MultiPerm.instBoundedOrder`, `CoxeterPoset.MultiPerm.covBy_iff`.

**Literature-linked results**

- *theorem, close match* — Identification of right weak order with value-inversion inclusion and order isomorphism between multinomial Newman lattices and principal lower intervals in symmetric-group weak order. (34 declarations; Bennett & Birkhoff 1994; Stanley 1997)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Bennett & Birkhoff 1994](https://doi.org/10.1007/bf01190819), *Two families of Newman lattices*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*


### Weak Bruhat Order on the Symmetric Group

`PaperLib.Combinatorics.CoxeterPoset.PermWeakOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/PermWeakOrder.lean) · 32 public theorems · 6 definitions · 695 lines

This module specializes the weak Bruhat order on Coxeter groups to the symmetric group `Equiv.Perm (Fin n)` equipped with the type-`A_{n-1}` Coxeter system `TauCeti.permCoxeterSystem n`.

**Main definitions**

- `Equiv.Perm.RightWeakLE` and `Equiv.Perm.LeftWeakLE`: the right and left weak Bruhat order relations on `Equiv.Perm (Fin n)` induced by `TauCeti.permCoxeterSystem n`.
- `Equiv.Perm.rightWeakPartialOrder` and `Equiv.Perm.leftWeakPartialOrder`: bundled `PartialOrder` instances on `Equiv.Perm (Fin n)` for the right and left weak orders.
- `Equiv.Perm.RightWeakCovBy` and `Equiv.Perm.LeftWeakCovBy`: covering relations in the right and left weak orders on `Equiv.Perm (Fin n)`.

**Main results**

- `Equiv.Perm.card_inversions_eq_permCoxeterSystem_length`: the cardinality of `Finset.univ.inversions w` equals `(TauCeti.permCoxeterSystem n).length w`.
- `Equiv.Perm.inversions_mul_transposition_of_lt` and `Equiv.Perm.inversions_transposition_mul_of_lt`: exact updates of `Finset.univ.inversions` under right and left multiplication by an adjacent transposition `TauCeti.BraidGroup.transposition i`.
- `Equiv.Perm.leftWeakLE_iff_inversions_subset` and `Equiv.Perm.rightWeakLE_iff_inv_inversions_subset`: characterization of the left weak order by inclusion of inversion sets `Finset.univ.inversions u ⊆ Finset.univ.inversions w`, and of the right weak order by inclusion of inverse inversion sets `Finset.univ.inversions (u⁻¹ : Equiv.Perm (Fin n)) ⊆` `Finset.univ.inversions (w⁻¹ : Equiv.Perm (Fin n))`.
- `Equiv.Perm.rightWeakCovBy_iff_exists_transposition` and `Equiv.Perm.leftWeakCovBy_iff_exists_transposition`: adjacent-transposition characterizations of covering relations in the right and left weak orders.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Inversion-set inclusion criteria, inversion anti-automorphism between left and right weak orders, and adjacent-transposition covering characterizations on Perm (Fin n). (32 declarations; Björner 1984; Stanley 1997)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Björner 1984](https://doi.org/10.1090/conm/034/777701), *Orderings of Coxeter groups*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*


### Shard Intersection Order, Lower-Interval Isomorphism, and Möbius Function

`PaperLib.Combinatorics.CoxeterPoset.ShardOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/ShardOrder.lean) · 56 public theorems · 10 definitions · 1,194 lines

Purely algebraic theory of Reading's shard intersection order on any Coxeter system `cs : CoxeterSystem M W`: parabolic projection lattice homomorphisms (`cs.parabolicProj`, `cs.leftParabolicProj`), shard subgroups `cs.shardSubgroup`, the shard intersection partial order `cs.ShardLE` and bundled poset `cs.ShardPoset`, Reading's lower-interval order isomorphism `cs.shardIicOrderIso` and strict descent-count monotonicity `cs.shardRank_lt_of_shardLT`, Reading's shard Möbius function formula `cs.mu_shardPoset_bot`, and concrete witnesses on `TauCeti.permCoxeterSystem 3`.

**Main declarations**

- `CoxeterSystem.leftParabolicProj`, `CoxeterSystem.shardSubgroup`, `CoxeterSystem.ShardLE`, `CoxeterSystem.ShardPoset`, `CoxeterSystem.parabolicSystem_shardLE_iff`: left-weak parabolic projection, shard subgroups, and shard intersection partial order.
- `CoxeterSystem.mem_parabolic_of_rightWeakLE`, `CoxeterSystem.parabolicProj_mono`, `CoxeterSystem.parabolicProj_inf`, `CoxeterSystem.parabolicProj_rightWeakLE_iff`, `CoxeterSystem.parabolicProj_sup`, `CoxeterSystem.leftParabolicProj_inf`, `CoxeterSystem.leftParabolicProj_sup`: parabolic projection lattice homomorphisms.
- `CoxeterSystem.shardIntervalProj`, `CoxeterSystem.leftInversions_inter_shardSubgroup`, `CoxeterSystem.shardIntervalProj_inf`, `CoxeterSystem.shardIntervalProj_sup`, `CoxeterSystem.shardIntervalLift`, `CoxeterSystem.shardSubgroup_shardIntervalLift`, `CoxeterSystem.shardIicOrderIso`, `CoxeterSystem.shardRank_lt_of_shardLT`: Reading's lower-interval isomorphism and strict descent-count monotonicity.
- `CoxeterSystem.mu_shardPoset_bot`: Reading's shard Möbius function formula on finite Coxeter groups.
- `CoxeterSystem.exists_shardOrder_witness_permCoxeterSystem`: concrete witnesses on `S₃`.

**Literature-linked results**

- *theorem, close match* — Lattice homomorphism properties of parabolic projections, isomorphism of principal lower shard intervals with parabolic weak orders, and Mobius function at the identity. (56 declarations; Bessis 2003; Deodhar 1977; Caspard, Le Conte de Poly-Barbut & Morvan 2004; Björner & Brenti 2005)

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Bessis 2003](https://doi.org/10.1016/j.ansens.2003.01.001), *The dual braid monoid*; [Caspard, Le Conte de Poly-Barbut & Morvan 2004](https://doi.org/10.1016/j.aam.2003.09.002), *Cayley lattices of finite Coxeter groups are bounded*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Deodhar 1977](https://doi.org/10.1007/bf01390109), *Some characterizations of Bruhat ordering on a Coxeter group and determination of the relative Möbius function*


### Periodic Subwords, First Reduced Positions, and `c`-Sortable Elements

`PaperLib.Combinatorics.CoxeterPoset.Sortable.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/Sortable/Basic.lean) · 30 public theorems · 5 definitions · 484 lines

Flags: 1 formalization caveat

Let `cs : CoxeterSystem M W` be a Coxeter system on a group `W` with simple reflections indexed by `B`. Following Reading, to any list `c : List B` of simple generators we attach the semi-infinite periodic word `c^∞`, reduced subword position sequences `cs.IsReducedSubwordPos c w P`, the unique coordinatewise lexicographically minimum reduced subword position sequence `cs.firstSubwordPos c w` (`I_c(w)`), the block sets `cs.sortableBlock c w b` (`K_b^c(w)`), and the predicate `cs.IsSortable c w` characterizing `c`-sortable elements via antitone block sets.

**Main declarations**

- `CoxeterSystem.IsReducedSubwordPos`: strictly lexicographically increasing position lists in `c^∞` of length `cs.length w` spelling `w`, with `mem_parabolic` and `isReduced_map`.
- `CoxeterSystem.exists_isReducedSubwordPos` and `CoxeterSystem.existsUnique_min_isReducedSubwordPos`: existence and lexicographic minimum uniqueness of reduced subword position sequences for `w ∈ cs.parabolic {i | i ∈ c}`.
- `CoxeterSystem.firstSubwordPos`: the unique lexicographically minimum reduced subword position sequence `I_c(w)`, together with its minimality characterization `eq_firstSubwordPos_iff` and the empty-block shift-down bound `firstSubwordPos_fst_lt_length`.
- `CoxeterSystem.sortableBlock`: block sets `K_b^c(w)` and the duplicate-free membership criterion `getElem_mem_sortableBlock_iff_of_nodup`.
- `CoxeterSystem.IsSortable`: the `c`-sortability predicate (`w ∈ cs.parabolic {i | i ∈ c}` with antitone block sets `cs.sortableBlock c w`) and its basic API.

**Literature-linked results**

- *theorem, close match* — Existence and uniqueness of lexicographically first reduced subwords in c^infty and nested block inclusion criteria for c-sortable Coxeter group elements. (30 declarations; Hohlweg & Lange 2007; Hohlweg, Lange & Thomas 2010; Bessis 2003)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Hohlweg & Lange 2007](https://doi.org/10.1007/s00454-007-1319-6), *Realizations of the Associahedron and Cyclohedron*; [Hohlweg, Lange & Thomas 2010](https://doi.org/10.1016/j.aim.2010.07.005), *Permutahedra and generalized associahedra*; [Bessis 2003](https://doi.org/10.1016/j.ansens.2003.01.001), *The dual braid monoid*


### Downward Cambrian Retraction and Skip-Prefixes for `c`-Sortable Elements

`PaperLib.Combinatorics.CoxeterPoset.Sortable.Cambrian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/Sortable/Cambrian.lean) · 25 public theorems · 5 definitions · 754 lines

Flags: 1 formalization caveat

Let `cs : CoxeterSystem M W` be a Coxeter system on a group `W` with simple reflections indexed by `B`. Building on `PaperLib.Combinatorics.CoxeterPoset.Sortable.Basic` and `PaperLib.Combinatorics.CoxeterPoset.Sortable.Recursion`, this module defines Reading's downward Cambrian projection `cs.cambrianProj c w` (`π_↓^c(w)`), proves the downward Cambrian retraction theorem beneath `cs.parabolicProj {i | i ∈ c}`, develops the skip-position `cs.skipPos` and skip-prefix `cs.skipPrefix` (`v_{< j_c(v, t)}`) recursion API underlying simplicial Cambrian cones, and provides a concrete non-vacuity witness on `Equiv.Perm (Fin 3)`.

**Main declarations**

- `CoxeterSystem.cambrianProj`: Reading's downward Cambrian projection `π_↓^c : W → W` retracting `W` onto `{v | cs.IsSortable c v}` beneath `cs.parabolicProj {i | i ∈ c}`.
- `CoxeterSystem.isSortable_cambrianProj`, `CoxeterSystem.cambrianProj_mem_parabolic`, `CoxeterSystem.cambrianProj_rightWeakLE_parabolicProj`, `CoxeterSystem.cambrianProj_rightWeakLE`, `CoxeterSystem.IsSortable.cambrianProj_eq`, and `CoxeterSystem.cambrianProj_idem`: Reading's downward Cambrian retraction theorem for duplicate-free generator lists `c`.
- `CoxeterSystem.skipPos` and `CoxeterSystem.skipPrefix`: first skipped occurrence `j_c(v, t)` and prefix product `v_{< j_c(v, t)}` with deletion, cyclic shift, and right-descent fixed-point APIs.
- `CoxeterSystem.isSortable_and_not_isSortable_permCoxeterSystem`: domain-authentic non-vacuity witness on `TauCeti.permCoxeterSystem 3`.

**Literature-linked results**

- *theorem, close match* — Idempotence, weak-order inflation/retraction properties, and inductive descent recurrences for downward Cambrian projections and skip-prefixes. (25 declarations; Hohlweg & Lange 2007; Hohlweg, Lange & Thomas 2010)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Hohlweg & Lange 2007](https://doi.org/10.1007/s00454-007-1319-6), *Realizations of the Associahedron and Cyclohedron*; [Hohlweg, Lange & Thomas 2010](https://doi.org/10.1016/j.aim.2010.07.005), *Permutahedra and generalized associahedra*


### Parabolic and Cyclic Recursions for `c`-Sortable Elements

`PaperLib.Combinatorics.CoxeterPoset.Sortable.Recursion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/Sortable/Recursion.lean) · 8 public theorems · 3 definitions · 567 lines

Let `cs : CoxeterSystem M W` be a Coxeter system on a group `W` with simple reflections indexed by `B`. Building on `PaperLib.Combinatorics.CoxeterPoset.Sortable.Basic`, this module establishes compatibility of `cs.firstSubwordPos` and `cs.IsSortable` with restriction to a standard parabolic Coxeter system `cs.parabolicSystem J`, together with Reading's parabolic deletion and cyclic shift recursions for duplicate-free generator lists `c`.

**Main declarations**

- `CoxeterSystem.parabolicSystem_firstSubwordPos` and `CoxeterSystem.parabolicSystem_isSortable_iff`: compatibility of `firstSubwordPos` and `IsSortable` with restriction to `cs.parabolicSystem J`.
- `CoxeterSystem.firstSubwordPos_cons_of_not_isLeftDescent` and `CoxeterSystem.isSortable_cons_iff_of_not_isLeftDescent`: parabolic deletion recursion when `s` is not a left descent of `w`.
- `CoxeterSystem.cyclicShiftPos`: shift of positions in `(c' ++ [s])^∞` forward by one step into `(s :: c')^∞ \ {(0, 0)}`, with `cyclicShiftPos_def` and `getElem_cyclicShiftPos`.
- `CoxeterSystem.firstSubwordPos_cons_of_isLeftDescent` and `CoxeterSystem.isSortable_cons_iff_of_isLeftDescent`: cyclic shift recursion when `s` is a left descent of `w`.

**Literature-linked results**

- *theorem, close match* — Parabolic restriction and initial-descent / non-descent inductive characterizations of first subword positions and c-sortability. (8 declarations; Hohlweg & Lange 2007; Hohlweg, Lange & Thomas 2010; Bessis 2003)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Hohlweg & Lange 2007](https://doi.org/10.1007/s00454-007-1319-6), *Realizations of the Associahedron and Cyclohedron*; [Hohlweg, Lange & Thomas 2010](https://doi.org/10.1016/j.aim.2010.07.005), *Permutahedra and generalized associahedra*; [Bessis 2003](https://doi.org/10.1016/j.ansens.2003.01.001), *The dual braid monoid*


### Dihedral Joins and Björner's Weak-Order Lattice Theorem

`PaperLib.Combinatorics.CoxeterPoset.WeakLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/WeakLattice.lean) · 116 public theorems · 9 definitions · 1,127 lines

Let `cs : CoxeterSystem M W` be a Coxeter system on a group `W` with simple reflections indexed by `B`. When two distinct simple reflections `cs.simple i` and `cs.simple j` lie below a common element `w : W` in the right weak order, the Coxeter entry `M i j` is finite (`0 < M i j`) and the alternating dihedral element of length `M i j` lies below `w` in the right weak order.

**Main declarations**

- `CoxeterSystem.matrix_pos_of_simple_rightWeakLE_pair`, `CoxeterSystem.wordProd_alternatingWord_matrix_eq`, `CoxeterSystem.wordProd_alternatingWord_rightWeakLE`: the rank-two dihedral upper-bound property.
- `CoxeterSystem.exists_isLUB_rightWeak_of_bddAbove`, `CoxeterSystem.rightWeakBddSup`, `CoxeterSystem.exists_isLUB_leftWeak_of_bddAbove`, `CoxeterSystem.leftWeakBddSup`: bounded joins in the right and left weak orders on an arbitrary Coxeter system.
- `CoxeterSystem.finite_setOf_rightWeakLE`, `CoxeterSystem.finite_setOf_leftWeakLE`: finiteness of principal weak-order ideals.
- `CoxeterSystem.exists_isGLB_rightWeak`, `CoxeterSystem.rightWeakInf`, `CoxeterSystem.leftWeakInf`: binary meets in the right and left weak orders, equipping `cs.RightWeak` and `cs.LeftWeak` with `SemilatticeInf` instances and principal ideals `Set.Iic a` with `Finite`, `Lattice`, and `BoundedOrder` instances.
- `CoxeterSystem.existsUnique_isLongest`, `CoxeterSystem.longestElement`: existence, uniqueness, and reflection-inversion complementation of the longest element in a finite Coxeter system.
- `CoxeterSystem.rightWeakSup`, `CoxeterSystem.leftWeakSup`, `CoxeterSystem.rightWeakDualIso`, `CoxeterSystem.leftWeakDualIso`: binary joins, `Lattice` and `BoundedOrder` instances, and self-dual order isomorphisms on `cs.RightWeak` and `cs.LeftWeak` when `[Finite W]`.

**Literature-linked results**

- *theorem, exact match* — Dihedral alternating-word upper bounds, Bjorner theorem that bounded subsets in weak order admit least upper bounds, and complete lattice structure for finite Coxeter groups. (116 declarations; Björner 1984; Deodhar 1977; Björner & Brenti 2005)

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Björner 1984](https://doi.org/10.1090/conm/034/777701), *Orderings of Coxeter groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Deodhar 1977](https://doi.org/10.1007/bf01390109), *Some characterizations of Bruhat ordering on a Coxeter group and determination of the relative Möbius function*


### Weak-Order Möbius Function and Maximal Chains on Coxeter Groups

`PaperLib.Combinatorics.CoxeterPoset.WeakMobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/WeakMobius.lean) · 30 public theorems · 7 definitions · 911 lines

For an arbitrary Coxeter system `cs : CoxeterSystem M W` with generators indexed by `B`, this module proves Björner's weak-order Möbius function theorem and the bijection between maximal chains (`Flag`) of principal right-weak order ideals and reduced words:

- **Parabolic finiteness and joins of simple reflections**: if every simple reflection in `J : Set B` precedes `w : W` in right weak order, then `cs.parabolic J` is finite, every element of `cs.parabolic J` precedes `cs.parabolicProj J w`, and `((cs.parabolicSystem J).longestElement : W) = cs.parabolicProj J w`. A subset of atoms of `Set.Iic (RightWeak.ofElem (cs := cs) w)` joins to `⊤` iff it equals all atoms (`{i | cs.IsLeftDescent w i}`) and `w` is the longest element of that parabolic subgroup.
- **Interval translation and Björner's Möbius formula**: every interval `[s, t]_R` in `cs.RightWeak` (`cs.RightWeakLE s t`) is order-isomorphic to `[1, s⁻¹ * t]_R` via `u ↦ s⁻¹ * u`. Rota's atom cross-cut theorem yields `IncidenceAlgebra.mu 𝕜 (RightWeak.ofElem (cs := cs) s) (RightWeak.ofElem t) = (-1 : 𝕜) ^ #J` when `s ≤_R t` and `t = s * w₀(J)` for a finite parabolic subgroup `J`, and `0` otherwise.
- **Maximal chains and reduced words**: `Flag (Set.Iic (RightWeak.ofElem (cs := cs) w))` is in canonical bijection with `{ω : List B // cs.IsReduced ω ∧ cs.wordProd ω = w}`.

**Main declarations**

- `CoxeterSystem.parabolic_finite_of_forall_rightWeakLE`, `CoxeterSystem.rightWeakLE_parabolicProj_of_mem_parabolic`, `CoxeterSystem.parabolicSystem_longestElement_eq_parabolicProj`: parabolic finiteness and longest-element identification below `w`.
- `CoxeterSystem.isAtom_Iic_rightWeak_iff`, `CoxeterSystem.sup_eq_top_Iic_rightWeak_iff`: atoms and top-joining atom subsets in principal right-weak order ideals.
- `CoxeterSystem.rightWeakIccOrderIsoIic`: interval translation `[s, t]_R ≃o [1, s⁻¹ * t]_R`.
- `CoxeterSystem.mu_Iic_rightWeak_eq_neg_one_pow`, `CoxeterSystem.mu_Iic_rightWeak_eq_zero`, `CoxeterSystem.mu_rightWeak_eq_neg_one_pow`, `CoxeterSystem.mu_rightWeak_eq_zero_of_not_rightWeakLE`, `CoxeterSystem.mu_rightWeak_eq_zero_of_forall_ne`: Björner's weak-order Möbius theorem.
- `CoxeterSystem.flagIicRightWeakEquivIsReduced`, `CoxeterSystem.flagRightWeakEquivIsReduced`: bijections between maximal chains (`Flag`) and reduced words.
- `CoxeterSystem.exists_rightWeak_mobius_and_flag_witness_permCoxeterSystem`: concrete non-vacuity and sharpness witnesses on `TauCeti.permCoxeterSystem 3`.

**Literature-linked results**

- *theorem, exact match* — Characterization of join-of-atoms intervals as parabolic longest elements, Bjorner weak-order Mobius function formula, and maximal-chain enumeration via reduced words. (30 declarations; Björner 1984; Deodhar 1977; Björner & Brenti 2005)

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Björner 1984](https://doi.org/10.1090/conm/034/777701), *Orderings of Coxeter groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Deodhar 1977](https://doi.org/10.1007/bf01390109), *Some characterizations of Bruhat ordering on a Coxeter group and determination of the relative Möbius function*


### Reflection Inversion Sets and Weak Orders on Coxeter Groups

`PaperLib.Combinatorics.CoxeterPoset.WeakOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoxeterPoset/WeakOrder.lean) · 102 public theorems · 15 definitions · 1,062 lines

Let `cs : CoxeterSystem M W` be a Coxeter system on a group `W` with simple reflections indexed by `B`. This module develops the reflection inversion sets of elements of `W`, their twisted cocycle law under group multiplication, the right and left weak orders on `W`, the standard parabolic Coxeter system on `cs.parabolic J`, and the parabolic weak-order projection onto `cs.parabolic J`.

**Main declarations**

- `CoxeterMatrix.comap`: pullback of a Coxeter matrix along an injective map of index types.
- `CoxeterSystem.parabolicSystem`: canonical Coxeter system on the standard parabolic subgroup `cs.parabolic J` with Coxeter matrix `M.comap Subtype.val_injective`.
- `CoxeterSystem.leftInversions` and `CoxeterSystem.rightInversions`: the finite sets of left and right reflection inversions of an element, of cardinality `cs.length w`.
- `CoxeterSystem.leftInversions_mul`: twisted symmetric-difference cocycle identity for `cs.leftInversions (u * v)`.
- `CoxeterSystem.RightWeakLE` and `CoxeterSystem.LeftWeakLE`: the right and left weak order relations on `W`, characterized equivalently by length additivity, inversion-set inclusion, and reduced-word prefixes, and refining `CoxeterSystem.BruhatLE`.
- `CoxeterSystem.RightWeak` and `CoxeterSystem.LeftWeak`: bundled order carriers for the right and left weak partial orders with bottom element `1`, inversion order isomorphism `CoxeterSystem.rightWeakOrderIsoLeftWeak`, and cover characterization `CoxeterSystem.covBy_rightWeak_iff`.
- `CoxeterSystem.parabolicProj`: the parabolic weak-order projection onto `cs.parabolic J`, satisfying `cs.leftInversions (cs.parabolicProj J w) = cs.leftInversions w ∩ cs.parabolic J` and `cs.RightWeakLE x (cs.parabolicProj J w) ↔ cs.RightWeakLE x w` for `x ∈ cs.parabolic J`.

**Literature-linked results**

- *theorem, close match* — Twisted cocycle law for reflection inversion sets, equivalence of weak order with reflection-inversion inclusion, and Galois properties of parabolic projections. (102 declarations; Björner 1984; Deodhar 1977; Björner & Brenti 2005)

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Björner 1984](https://doi.org/10.1090/conm/034/777701), *Orderings of Coxeter groups*; [Deodhar 1977](https://doi.org/10.1007/bf01390109), *Some characterizations of Bruhat ordering on a Coxeter group and determination of the relative Möbius function*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*


