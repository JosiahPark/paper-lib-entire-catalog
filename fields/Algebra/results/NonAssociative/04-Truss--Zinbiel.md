# Non Associative — Truss – Zinbiel

Area `PaperLib.Algebra.NonAssociative` of DeepMind's PaperLib: 264 modules, 16,306 public theorems, 4,285 definitions. This file is part 4 of 4 (14 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Truss/Absorber` | 126 | Truss Absorbers, Morphism Utilities, and Ring–Truss Correspondence |
| `Truss/AffineSpace` | 67 | Absolute Affine Spaces, Tangent Modules, and Affine Morphisms |
| `Truss/Basic` | 149 | Abelian Heaps, Trusses, and Braceable Subtrusses |
| `Truss/BiAffine` | 35 | Bi-Affine and Tri-Affine Maps, Multilinearization, and Vector Decomposition |
| `Truss/Heap` | 133 | Abelian Heap Morphisms, Subheaps, Interchange, and Realizations |
| `Truss/OddBracketing` | 17 | Odd-Length Bracketings, Cancellation, and Reshuffling in Abelian Heaps |
| `Truss/Product` | 80 | Semidirect, Twisted, and Hemisemi-Direct Product Trusses |
| `Variety` | 149 | Varieties of Non-Associative Algebras and Polynomial Identities |
| `WeakBrace/Basic` | 144 | Weak Left Braces, Additive Clifford Structure, and Completely Regular Yang--Baxter Solutions |
| `WeakBrace/Dual` | 18 | Dual Weak Left Braces, Quasi-Non-Degeneracy, and Deformed Solutions |
| `WeakBrace/DualExt` | 165 | Dual Weak Left Braces, Ideals, Quotients, and Strong Semilattices of Skew Braces |
| `Zinbiel/BaseChange` | 45 | Left Powers, Factorial Right Multiplications, and Scalar Extension of Zinbiel Algebras |
| `Zinbiel/Basic` | 136 | Zinbiel Rings, Algebras, Symmetrized Products, Ideals, and Left-Power Filtrations |
| `Zinbiel/Solvable` | 66 | Zinbiel Solvability, Dzhumadil'daev–Tulenbaev Theorem, and Divided-Power Models |

### Truss Absorbers, Morphism Utilities, and Ring–Truss Correspondence

`PaperLib.Algebra.NonAssociative.Truss.Absorber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Truss/Absorber.lean) · 126 public theorems · 36 definitions · 944 lines

Extensions to the foundational truss theory in `PaperLib.Algebra.NonAssociative.Truss.Basic`: unbundled truss multiplications (`PaperLib.IsTrussMul`, `PaperLib.Truss.ofMul`, `PaperLib.Truss.isTrussMul`), canonical product and terminal truss realizations (`Empty`, `PUnit`, `Prod`, `Pi`), unbundled homomorphisms and categorical product/graph constructions (`PaperLib.IsTrussHom`, `PaperLib.TrussHom.fst`, `PaperLib.TrussHom.snd`, `PaperLib.TrussHom.prod`, `PaperLib.TrussHom.diag`, `PaperLib.TrussHom.eval`, `PaperLib.TrussHom.pi`, `PaperLib.TrussHom.toPUnit`, `PaperLib.TrussHom.range`, `PaperLib.TrussHom.graph`, `PaperLib.TrussHom.graphEquiv`), left/right/two-sided absorbers (`PaperLib.Truss.IsLeftAbsorber`, `PaperLib.Truss.IsRightAbsorber`, `PaperLib.Truss.IsAbsorber`) with uniqueness, surjective transport, and sharpness counterexamples, and the correspondence between non-unital rings and trusses with a two-sided absorber (`PaperLib.RingTruss`, `PaperLib.AbsorberRing`, `PaperLib.AbsorberRing.trussEquiv`, `PaperLib.RingTruss.ringEquiv`).

**Main declarations**

- `PaperLib.IsTrussMul`, `PaperLib.isTrussMul_def`, `PaperLib.isTrussMul_iff`, `PaperLib.IsTrussMul.op`, `PaperLib.Truss.ofMul`, `PaperLib.Truss.ofMul_mul`, `PaperLib.Truss.isTrussMul`, `PaperLib.Truss.mul_bracket`, `PaperLib.Truss.bracket_mul`: unbundled heap-distributive multiplications and bracket-notation distributivity lemmas.
- `PaperLib.Empty.instTruss`, `PaperLib.PUnit.instTruss`, `PaperLib.Prod.instTruss`, `PaperLib.Pi.instTruss`: canonical trusses on empty, singleton, binary product, and indexed product types.
- `PaperLib.IsTrussHom`, `PaperLib.isTrussHom_def`, `PaperLib.isTrussHom_iff`, `PaperLib.IsTrussHom.comp`, `PaperLib.IsTrussHom.toTrussHom`, `PaperLib.TrussHom.toHeapHom`, `PaperLib.TrussHom.fst`, `PaperLib.TrussHom.snd`, `PaperLib.TrussHom.prod`, `PaperLib.TrussHom.diag`, `PaperLib.TrussHom.eval`, `PaperLib.TrussHom.pi`, `PaperLib.TrussHom.toPUnit`, `PaperLib.TrussHom.toPUnit_unique`, `PaperLib.TrussHom.toTrussEquiv`, `PaperLib.TrussHom.range`, `PaperLib.TrussHom.graph`, `PaperLib.TrussHom.graphEquiv`: morphism utilities, universal products, ranges, and graphs.
- `PaperLib.Truss.IsLeftAbsorber`, `PaperLib.Truss.IsRightAbsorber`, `PaperLib.Truss.IsAbsorber`, `PaperLib.Truss.IsLeftAbsorber.eq_of_isRightAbsorber`, `PaperLib.Truss.IsAbsorber.unique`, `PaperLib.Truss.IsAbsorber.map_of_surjective`, `PaperLib.Truss.IsAbsorber.map_equiv`: absorbers, uniqueness, and transport along surjections.
- `PaperLib.RingTruss`, `PaperLib.RingTruss.instTruss`, `PaperLib.RingTruss.isAbsorber_zero`, `PaperLib.NonUnitalRingHom.toTrussHom`, `PaperLib.RingEquiv.toRingTrussEquiv`, `PaperLib.AbsorberRing`, `PaperLib.AbsorberRing.instNonUnitalRing`, `PaperLib.TrussHom.toNonUnitalRingHom`, `PaperLib.TrussEquiv.toRingEquiv`, `PaperLib.AbsorberRing.trussEquiv`, `PaperLib.RingTruss.ringEquiv`: canonical correspondence between non-unital rings and trusses with a two-sided absorber.
- `PaperLib.Truss.not_isAbsorber_one_ringTruss_int`, `PaperLib.Truss.isLeftAbsorber_leftZeroInt`, `PaperLib.Truss.not_exists_isRightAbsorber_leftZeroInt`, `PaperLib.Truss.not_exists_isLeftOrRightAbsorber_shiftedInt`: realizations and counterexamples for absorber behavior.

**Sources**: [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Brzeziński 2019](https://doi.org/10.1090/tran/7705), *Trusses: Between braces and rings*; [Brzeziński 2019](https://doi.org/10.1016/j.jpaa.2019.106258), *Trusses: Paragons, ideals and modules*


### Absolute Affine Spaces, Tangent Modules, and Affine Morphisms

`PaperLib.Algebra.NonAssociative.Truss.AffineSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Truss/AffineSpace.lean) · 67 public theorems · 21 definitions · 785 lines

Vector-free $F$-affine spaces (`PaperLib.AbelianHeap.AffineHeap F a`) extending `AbelianHeap` over an arbitrary unital ring `F`, following Ostermann--Schmidt and Breaz--Brzeziński--Rybołowicz--Saracco. Fixing any basepoint `o : a` equips the Prüfer--Baer retract `PaperLib.AbelianHeap.Retract o` with a canonical left `F`-module structure (`T_o a`), basepoint-change translation `τ_o^e` lifts to an `F`-linear equivalence `PaperLib.AbelianHeap.retractLinearEquiv`, and `a` carries a canonical `AddTorsor (PaperLib.AbelianHeap.Retract o) a` structure (`PaperLib.AbelianHeap.toAddTorsor`).

**Main declarations**

- `PaperLib.AbelianHeap.AffineHeap`, `PaperLib.AbelianHeap.AffineHeap.triScale`, `PaperLib.AbelianHeap.AffineHeap.triScale_self`, `PaperLib.AbelianHeap.AffineHeap.nonempty_carrier`.
- `PaperLib.AbelianHeap.Retract.instSMul`, `PaperLib.AbelianHeap.Retract.instModule`, `PaperLib.AbelianHeap.triScale_eq_ofRetract`, `PaperLib.AbelianHeap.retractLinearEquiv`, `PaperLib.AbelianHeap.toAddTorsor`.
- `PaperLib.Algebra.instAffineHeap`, `PaperLib.Algebra.triScale_apply`, `PaperLib.Algebra.retractZeroLinearEquiv`, `PaperLib.Module.toAffineHeap`, `PaperLib.Module.toAffineHeap_heapOp`, `PaperLib.Module.toAffineHeap_triScale_apply`, `PaperLib.Module.retractZeroLinearEquiv`.
- `PaperLib.AbelianHeap.IsAffineMap`, `PaperLib.AbelianHeap.AffineHom`, `PaperLib.AbelianHeap.AffineEquiv`, `PaperLib.AbelianHeap.linearizeMap`, `PaperLib.AbelianHeap.linearize`, `PaperLib.AbelianHeap.ofLinearMap`, `PaperLib.AbelianHeap.retractLinearEquiv_linearize`.
- `PaperLib.AbelianHeap.isAffineMap_iff_exists_linearMap_add`, `PaperLib.AbelianHeap.isAffineMap_iff_exists_affineMap`, `PaperLib.AffineMap.toAffineHom`.
- `PaperLib.AbelianHeap.isAffineMap_rat_linear_add`, `PaperLib.AbelianHeap.not_isAffineMap_rat_sq`.

**Sources**: [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Breaz, Brzeziński, Rybołowicz & Saracco 2024](https://doi.org/10.1007/s10231-023-01369-0), *Heaps of modules and affine spaces*; [Brzeziński 2019](https://doi.org/10.1016/j.jpaa.2019.106258), *Trusses: Paragons, ideals and modules*


### Abelian Heaps, Trusses, and Braceable Subtrusses

`PaperLib.Algebra.NonAssociative.Truss.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Truss/Basic.lean) · 149 public theorems · 40 definitions · 1,475 lines

This module develops Brzeziński's algebraic theory of abelian heaps, associative two-sided trusses, ring-induced trusses, subtrusses, braceable trusses, and unipotent affine coset subtrusses, together with the Prüfer--Baer retract correspondence between abelian heaps and abelian groups and Brzeziński's equivalence between braceable trusses and two-sided braces.

**Main declarations**

- `PaperLib.AbelianHeap`, `PaperLib.AbelianHeap.heapOp`, `PaperLib.AbelianHeap.heapOp_assoc`, `PaperLib.AbelianHeap.heapOp_self_left`, `PaperLib.AbelianHeap.heapOp_self_right`, `PaperLib.AbelianHeap.heapOp_comm`, `PaperLib.AbelianHeap.heapOp_cancel_mid_left`, `PaperLib.AbelianHeap.heapOp_cancel_mid_right`, `PaperLib.AbelianHeap.heapOp_cancel_outer_left`, `PaperLib.AbelianHeap.heapOp_cancel_outer_right`, `PaperLib.AbelianHeap.heapOp_cancel_mid`, `PaperLib.AbelianHeap.heapOp_mid_assoc`, `PaperLib.AbelianHeap.translateEquiv`, `PaperLib.AbelianHeap.reflectEquiv`: abelian heap typeclass, cancellation and middle-associativity identities, and ternary translation/reflection equivalences.
- `PaperLib.AbelianHeap.Retract`, `PaperLib.AbelianHeap.toRetract`, `PaperLib.AbelianHeap.ofRetract`, `PaperLib.AbelianHeap.Retract.instAddCommGroup`, `PaperLib.AbelianHeap.retractAddEquiv`, `PaperLib.AddCommGroup.toAbelianHeap`, `PaperLib.AbelianHeap.exists_addCommGroup_iff_nonempty`, `PaperLib.AbelianHeap.exists_addCommGroup_ternary_iff`: Prüfer--Baer $e$-retract abelian group, basepoint change isomorphism, abelian-group-induced heap, and nonemptiness characterization.
- `PaperLib.Truss`, `PaperLib.Truss.mul_heapOp`, `PaperLib.Truss.heapOp_mul`, `PaperLib.Ring.instTruss`, `PaperLib.Ring.heapOp_apply`, `PaperLib.Truss.ternarySet`, `PaperLib.Truss.mem_ternarySet_iff`: associative two-sided trusses, ring-induced trusses $T(R)$, and pointwise ternary subset products $[X, Y, Z]$.
- `PaperLib.TrussHom`, `PaperLib.TrussEquiv`, `PaperLib.RingHom.toTrussHom`, `PaperLib.RingEquiv.toTrussEquiv`, `PaperLib.TrussHom.image_ternarySet`, `PaperLib.TrussEquiv.image_ternarySet`, `PaperLib.TrussEquiv.ternarySet_eq_univ_iff`: bundled truss homomorphisms and isomorphisms, functoriality from rings, and invariance of ternary subset decompositions.
- `PaperLib.Subtruss`, `PaperLib.Subtruss.instCompleteLattice`, `PaperLib.Subtruss.closure`, `PaperLib.Subtruss.gi`, `PaperLib.Subtruss.instTruss`, `PaperLib.Subtruss.subtype`, `PaperLib.Subtruss.map`, `PaperLib.Subtruss.comap`, `PaperLib.Subtruss.gc_map_comap`, `PaperLib.Subtruss.equivMap`: bundled subtrusses, complete lattice structure, induced truss, and covariant/contravariant functoriality.
- `PaperLib.Truss.IsBraceable`, `PaperLib.Truss.isBraceable_iff_exists_group`, `PaperLib.Subtruss.IsBraceable`, `PaperLib.Subtruss.isBraceable_iff`, `PaperLib.Subtruss.isBraceable_map_equiv_iff`, `PaperLib.BraceableTruss`, `PaperLib.LeftBrace.IsTwoSided`, `PaperLib.BraceableTruss.instLeftBraceRetractOne`, `PaperLib.BraceableTruss.instIsTwoSidedRetractOne`, `PaperLib.BraceableTruss.retractOne_add_mul_add_self`, `PaperLib.LeftBrace.toBraceableTruss`: braceable trusses and subtrusses, invariance under truss isomorphisms, and Brzeziński's equivalence with two-sided braces.
- `PaperLib.NonUnitalSubring.oneAddSubtruss`, `PaperLib.NonUnitalSubring.mem_oneAddSubtruss_iff`, `PaperLib.NonUnitalSubring.isBraceable_oneAddSubtruss_of_isNilpotent`, `PaperLib.NonUnitalSubring.ternarySet_oneAddSubtruss_eq_univ`, `PaperLib.NonUnitalSubring.ternarySet_oneAddSubtruss_eq_univ_iff`, `PaperLib.NonUnitalSubring.toAddSubgroup_sup_eq_top_iff_ternarySet_eq_univ`: unipotent affine coset subtrusses $1 + S$ of non-unital subrings, braceability for nil subrings, and ternary ring decompositions $R = [1 + S_1, 1 + S_2, 1 + S_3]$.
- `PaperLib.Subtruss.oddIntSubtruss`, `PaperLib.Subtruss.zero_notMem_oddIntSubtruss`, `PaperLib.Subtruss.not_isBraceable_oddIntSubtruss`, `PaperLib.Subtruss.twoZMod4NonUnitalSubring`, `PaperLib.Subtruss.oneAddTwoZMod4Subtruss`, `PaperLib.Subtruss.zero_notMem_oneAddTwoZMod4Subtruss`, `PaperLib.Subtruss.isBraceable_oneAddTwoZMod4Subtruss`: concrete separation witnesses in $\mathbb{Z}$ and $\mathbb{Z}/4\mathbb{Z}$.

**Sources**: [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Brzeziński 2019](https://doi.org/10.1016/j.jpaa.2019.106258), *Trusses: Paragons, ideals and modules*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*


### Bi-Affine and Tri-Affine Maps, Multilinearization, and Vector Decomposition

`PaperLib.Algebra.NonAssociative.Truss.BiAffine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Truss/BiAffine.lean) · 35 public theorems · 6 definitions · 603 lines

Vector-free bi-affine (`PaperLib.AbelianHeap.IsBiAffineMap`) and tri-affine (`PaperLib.AbelianHeap.IsTriAffineMap`) maps between absolute `F`-affine spaces, affgebra multiplications (`PaperLib.AbelianHeap.IsAffgebraMul`), structural closure operations (constants, argument swap, composition with affine maps, and pointwise heap combinations), bilinear and trilinear tangent linearizations (`PaperLib.AbelianHeap.linearizeBi`, `PaperLib.AbelianHeap.linearizeTri`) with basepoint-change naturality, the canonical `B x y + l x + m y + c` decomposition of bi-affine maps between `F`-modules (`PaperLib.AbelianHeap.isBiAffineMap_iff_exists_bilin_linear_add`), and concrete `ℚ` witnesses.

**Main declarations**

- `PaperLib.AbelianHeap.IsBiAffineMap`, `PaperLib.AbelianHeap.isBiAffineMap_def`, `PaperLib.AbelianHeap.isBiAffineMap_iff`, `PaperLib.AbelianHeap.isBiAffineMap_const`, `PaperLib.AbelianHeap.IsBiAffineMap.swap`, `PaperLib.AbelianHeap.IsAffineMap.comp_biAffineMap`, `PaperLib.AbelianHeap.IsBiAffineMap.comp`, `PaperLib.AbelianHeap.IsBiAffineMap.comp_left`, `PaperLib.AbelianHeap.IsBiAffineMap.comp_right`, `PaperLib.AbelianHeap.IsBiAffineMap.heapOp`.
- `PaperLib.AbelianHeap.IsTriAffineMap`, `PaperLib.AbelianHeap.isTriAffineMap_def`, `PaperLib.AbelianHeap.isTriAffineMap_iff`, `PaperLib.AbelianHeap.IsTriAffineMap.fst`, `PaperLib.AbelianHeap.IsTriAffineMap.snd`, `PaperLib.AbelianHeap.IsTriAffineMap.thd`, `PaperLib.AbelianHeap.IsTriAffineMap.biAffine_fst_snd`, `PaperLib.AbelianHeap.IsAffgebraMul`, `PaperLib.AbelianHeap.isAffgebraMul_def`, `PaperLib.AbelianHeap.isAffgebraMul_iff`.
- `PaperLib.AbelianHeap.linearizeBi`, `PaperLib.AbelianHeap.ofRetract_linearizeBi_apply`, `PaperLib.AbelianHeap.linearizeBi_apply`, `PaperLib.AbelianHeap.linearizeBi_eq_sub_linearizeMap`, `PaperLib.AbelianHeap.linearizeBi_eq_sub_linearizeMap_left`, `PaperLib.AbelianHeap.linearizeBi_retractLinearEquiv`.
- `PaperLib.AbelianHeap.linearizeTri`, `PaperLib.AbelianHeap.linearizeTri_apply`, `PaperLib.AbelianHeap.linearizeTri_eq_alternating_sum`, `PaperLib.AbelianHeap.linearizeTri_retractLinearEquiv`.
- `PaperLib.AbelianHeap.isBiAffineMap_iff_exists_bilin_linear_add`, `PaperLib.AbelianHeap.bilin_linear_add_unique`, `PaperLib.AbelianHeap.existsUnique_bilin_linear_add_of_isBiAffineMap`.
- `PaperLib.AbelianHeap.isBiAffineMap_rat_bilin_affine`, `PaperLib.AbelianHeap.not_isBiAffineMap_rat_sq_add`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Breaz, Brzeziński, Rybołowicz & Saracco 2024](https://doi.org/10.1007/s10231-023-01369-0), *Heaps of modules and affine spaces*; [Brzeziński 2019](https://doi.org/10.1090/tran/7705), *Trusses: Between braces and rings*


### Abelian Heap Morphisms, Subheaps, Interchange, and Realizations

`PaperLib.Algebra.NonAssociative.Truss.Heap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Truss/Heap.lean) · 133 public theorems · 35 definitions · 955 lines

Extensions to the foundational abelian heap theory in `PaperLib.Algebra.NonAssociative.Truss.Basic`: ternary bracket notation `⦃a, b, c⦄`, middle reassociation, the $3 \times 3$ interchange law and cancellation laws (`PaperLib.AbelianHeap.bracket_middle`, `PaperLib.AbelianHeap.interchange`, `PaperLib.AbelianHeap.bracket_left_cancel`, `PaperLib.AbelianHeap.bracket_mid_cancel`, `PaperLib.AbelianHeap.bracket_right_cancel`), the additive-group heap wrapper (`PaperLib.AdditiveHeap`, `PaperLib.AdditiveHeap.retractAddEquiv`), unbundled and bundled heap morphisms (`PaperLib.IsHeapHom`, `PaperLib.HeapHom`, `PaperLib.HeapEquiv`) with `AddMonoidHom`/`AddEquiv` bridges to basepoint retracts, subheaps (`PaperLib.Subheap`) with complete lattice structure, closure, `PaperLib.HeapHom.range`, and `PaperLib.HeapHom.graph` inside $H_2 \times H_1$, canonical realizations (`PUnit`, `Prod`, `Pi`, `PaperLib.AbelianHeap.OddInt`), and the negative witness `PaperLib.AbelianHeap.not_isHeapHom_int_sq`.

**Main declarations**

- `PaperLib.AbelianHeap.bracket_middle`, `PaperLib.AbelianHeap.interchange`, `PaperLib.AbelianHeap.bracket_left_cancel`, `PaperLib.AbelianHeap.bracket_mid_cancel`, `PaperLib.AbelianHeap.bracket_right_cancel`, `PaperLib.AbelianHeap.bracket_eq_iff`, `PaperLib.AbelianHeap.bracket_mid_eq_iff`: ternary notation `⦃a, b, c⦄`, interchange law, and cancellation laws for `PaperLib.AbelianHeap`.
- `PaperLib.AdditiveHeap`, `PaperLib.AdditiveHeap.equiv`, `PaperLib.AdditiveHeap.instAbelianHeap`, `PaperLib.AdditiveHeap.retractAddEquiv`: type wrapper equipping an abelian group with $a - b + c$ without global typeclass diamonds, together with its retract isomorphism.
- `PaperLib.IsHeapHom`, `PaperLib.HeapHom`, `PaperLib.HeapEquiv`, `PaperLib.AddMonoidHom.toHeapHom`, `PaperLib.AddEquiv.toHeapEquiv`, `PaperLib.HeapHom.toAddMonoidHom`, `PaperLib.HeapEquiv.toAddEquiv`: unbundled and bundled morphisms and bridges.
- `PaperLib.PUnit.instAbelianHeap`, `PaperLib.HeapHom.toPUnit`, `PaperLib.HeapHom.toPUnit_unique`, `PaperLib.Prod.instAbelianHeap`, `PaperLib.Pi.instAbelianHeap`, `PaperLib.AbelianHeap.OddInt`, `PaperLib.AbelianHeap.OddInt.instAbelianHeap`, `PaperLib.AbelianHeap.OddInt.retractOneAddEquiv`, `PaperLib.AbelianHeap.not_isHeapHom_int_sq`: realizations, odd integers, and negative witness.
- `PaperLib.Subheap`, `PaperLib.Subheap.instAbelianHeap`, `PaperLib.Subheap.instCompleteLattice`, `PaperLib.Subheap.closure`, `PaperLib.HeapHom.range`, `PaperLib.HeapHom.graph`, `PaperLib.HeapHom.graphEquiv`: subheaps, complete lattice, ranges, and graph subheaps inside $H_2 \times H_1$.

**Sources**: [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Breaz, Brzeziński, Rybołowicz & Saracco 2024](https://doi.org/10.1007/s10231-023-01369-0), *Heaps of modules and affine spaces*; [Brzeziński 2019](https://doi.org/10.1016/j.jpaa.2019.106258), *Trusses: Paragons, ideals and modules*


### Odd-Length Bracketings, Cancellation, and Reshuffling in Abelian Heaps

`PaperLib.Algebra.NonAssociative.Truss.OddBracketing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Truss/OddBracketing.lean) · 17 public theorems · 5 definitions · 409 lines

This module develops odd-length iterated ternary operations on a `PaperLib.AbelianHeap A`, establishing independence of bracketing via ternary expression trees (`PaperLib.AbelianHeap.HeapExpr`), evaluation in a group retract (`PaperLib.AbelianHeap.toRetract_heapList_eq_sum`), parity-preserving reshuffling (`PaperLib.AbelianHeap.heapList_reshuffle`), opposite-parity pair removal (`PaperLib.AbelianHeap.heapList_remove_opposite_parity`), and adjacent pair cancellation (`PaperLib.AbelianHeap.heapList_cancel_adj`), under standard Lean axioms.

**Main declarations**

- `PaperLib.AbelianHeap.heapList`: canonical $(2n+1)$-ary abelian heap evaluation.
- `PaperLib.AbelianHeap.toRetract_heapList_eq_sum`: alternating-sum formula in `PaperLib.AbelianHeap.Retract o`.
- `PaperLib.AbelianHeap.HeapExpr`: ternary parenthesization trees and `PaperLib.AbelianHeap.HeapExpr.eval_eq_heapList`.
- `PaperLib.AbelianHeap.heapList_reshuffle`: invariance under independent permutations of even and odd indices.
- `PaperLib.AbelianHeap.heapList_remove_opposite_parity`: removal of equal elements at opposite parities.
- `PaperLib.AbelianHeap.heapList_cancel_adj`: adjacent equal-pair cancellation.

**Sources**: [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Brzeziński 2019](https://doi.org/10.1090/tran/7705), *Trusses: Between braces and rings*; [Breaz, Brzeziński, Rybołowicz & Saracco 2024](https://doi.org/10.1007/s10231-023-01369-0), *Heaps of modules and affine spaces*


### Semidirect, Twisted, and Hemisemi-Direct Product Trusses

`PaperLib.Algebra.NonAssociative.Truss.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Truss/Product.lean) · 80 public theorems · 26 definitions · 957 lines

Construction and classification of associative distributive product multiplications on the Cartesian square $T \times T$ of a truss $T$ (equipped with the coordinatewise abelian heap structure): unbundled twisted and semidirect operations (`PaperLib.Truss.twistedMul`, `PaperLib.Truss.semidirectMul`), central twisted product trusses `PaperLib.Truss.TwistedProd` ($T \bowtie_e T$ for central $e \in Z(T)$), absorber semidirect product trusses `PaperLib.Truss.Semidirect` ($T \ltimes T$ for a two-sided absorber $e \in T$), non-associativity counterexamples showing sharpness of the absorber and centrality hypotheses (`PaperLib.Truss.semidirectMul_distrib`, `PaperLib.Truss.not_assoc_semidirectMul_ringTruss_int_one`, `PaperLib.Truss.not_assoc_twistedMul_matrix_int_e11`), left, right, and medium hemisemi-direct product trusses (`PaperLib.Truss.LeftHemiProd`, `PaperLib.Truss.RightHemiProd`, `PaperLib.Truss.MediumProd`), and equational operator-graph characterizations via subtrusses.

**Main declarations**

- `PaperLib.Truss.twistedMul`, `PaperLib.Truss.semidirectMul`, `PaperLib.Truss.isTrussMul_twistedMul`, `PaperLib.Truss.semidirectMul_distrib`: unbundled twisted and absorber semidirect operations on $T \times T$, truss-multiplication criterion for central twists, and unconditional heap distributivity of `PaperLib.Truss.semidirectMul`.
- `PaperLib.Truss.TwistedProd`, `PaperLib.Truss.TwistedProd.equiv`, `PaperLib.Truss.TwistedProd.instAbelianHeap`, `PaperLib.Truss.TwistedProd.instTruss`, `PaperLib.Truss.TwistedProd.fst`, `PaperLib.Truss.TwistedProd.diag`, `PaperLib.Truss.exists_subtruss_graph_twistedProd_iff`: central twisted product truss $T \bowtie_e T$ and weight-$e$ Rota--Baxter graph characterization.
- `PaperLib.Truss.Semidirect`, `PaperLib.Truss.Semidirect.equiv`, `PaperLib.Truss.Semidirect.instAbelianHeap`, `PaperLib.Truss.Semidirect.instTruss`, `PaperLib.Truss.Semidirect.isAbsorber_zero`, `PaperLib.Truss.Semidirect.equivTwistedProd`, `PaperLib.Truss.exists_subtruss_graph_semidirect_iff`: absorber semidirect product truss $T \ltimes T$, its two-sided absorber $(e, e)$, isomorphism with $T \bowtie_e T$, and weight-$0$ Rota--Baxter graph characterization.
- `PaperLib.Truss.not_assoc_semidirectMul_ringTruss_int_one`, `PaperLib.Truss.not_assoc_twistedMul_matrix_int_e11`: sharpness counterexamples on $\mathcal{T}(\mathbb{Z})$ at $e_0 = 1$ and $\mathcal{T}(M_2(\mathbb{Z}))$ at $E_{11}$.
- `PaperLib.Truss.LeftHemiProd`, `PaperLib.Truss.RightHemiProd`, `PaperLib.Truss.MediumProd`, `PaperLib.Truss.MediumProd.trussEquivProd`, `PaperLib.Truss.MediumProd.snd`, `PaperLib.Truss.not_isTrussHom_snd_leftHemiProd_int`, `PaperLib.Truss.not_isTrussHom_snd_rightHemiProd_int`, `PaperLib.Truss.exists_subtruss_graph_leftHemiProd_iff`, `PaperLib.Truss.exists_subtruss_graph_rightHemiProd_iff`, `PaperLib.Truss.exists_subtruss_graph_mediumProd_iff`: left, right, and medium hemisemi-direct product trusses, projection/diagonal homomorphisms, absorber preservation, and operator-graph characterizations.

**Sources**: [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Brzeziński 2019](https://doi.org/10.1090/tran/7705), *Trusses: Between braces and rings*; [Brzeziński 2019](https://doi.org/10.1016/j.jpaa.2019.106258), *Trusses: Paragons, ideals and modules*


### Varieties of Non-Associative Algebras and Polynomial Identities

`PaperLib.Algebra.NonAssociative.Variety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Variety.lean) · 149 public theorems · 50 definitions · 1,443 lines

Free non-associative words and polynomials over commutative rings, homogeneity, multilinearity, polynomial identities, Birkhoff closure, `NonAssocAlgCat R` and `NonAssocVarietyCat R I` with limits and pointed-protomodularity, standard varieties (`AbAlg`, `Com`, `ACom`, `Assoc`, `CAssoc`, `Alt` with octonion witness, `Lie` and operadic `Lie`, `JJord`, `ACAAssoc`, `Leib`, `BoolRng`, `Nil_k`), and nontrivial polynomial witnesses.

**Main declarations**

- `FreeMagma.wordType`, `FreeMagma.varCount`, `FreeMagma.degree`, `FreeMagma.IsMultilinear`
- `FreeNonUnitalNonAssocAlgebra.support`, `IsMonomial`, `degree`, `IsHomogeneous`, `IsMultilinear`, `eval`, `SatisfiesIdentity`, `SatisfiesIdentities`, `IsHomogeneousSet`, `IsOperadicSet`, `IsQuadraticSet`
- `NonAssocAlgCat`, `NonAssocAlgCat.isProtomodular`, `varietyObjProp`, `NonAssocVarietyCat`, `NonAssocVarietyCat.forgetToAlg`, `NonAssocVarietyCat.isProtomodular`
- `FreeNonUnitalNonAssocAlgebra.abAlgIdentities`, `comIdentities`, `acomIdentities`, `assocIdentities`, `cassocIdentities`, `altIdentities`, `lieIdentities`, `lieOperadicIdentities`, `jacobiJordanIdentities`, `acaAssocIdentities`, `rightLeibnizIdentities`, `boolRngIdentities`, `nilpotentIdentities`

**Sources**: [Birkhoff 1935](https://doi.org/10.1017/s0305004100013463), *On the structure of abstract algebras*; [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Bourn & Janelidze 1998](https://doi.org/10.70930/tac/mzzcbybd), *Protomodularity, descent, and semidirect products*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*


### Weak Left Braces, Additive Clifford Structure, and Completely Regular Yang--Baxter Solutions

`PaperLib.Algebra.NonAssociative.WeakBrace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/WeakBrace/Basic.lean) · 144 public theorems · 42 definitions · 1,323 lines

Theory of **weak left braces** $(S, +, \cdot)$, coupling an additive inverse semigroup $(S, +)$ and a multiplicative inverse semigroup $(S, \cdot)$ via $a \cdot (b + c) = a \cdot b - a + a \cdot c$ and $a \cdot a^* = -a + a$: idempotent coincidence ($E_+(S) = E_\cdot(S)$, $e_1 + e_2 = e_1 e_2$), the additive Clifford theorem (`WeakLeftBrace.isAddCliffordSemigroup`), the $\lambda$-action and $\rho$-anti-action, morphisms and canonical constructions, completely regular set-theoretic Yang--Baxter solutions (`WeakLeftBrace.isYBESolution_toBraidSolution`, `WeakLeftBrace.memSubgroup_toBraidSolution`), and the non-dual five-element Brandt weak left brace `BrandtFiveWeakBrace`.

**Main declarations**

- `PaperLib.WeakLeftBrace`, `PaperLib.WeakLeftBrace.idempotents_add_eq_mul`, `PaperLib.WeakLeftBrace.add_eq_mul_of_mem_idempotents`, `PaperLib.WeakLeftBrace.isAddCliffordSemigroup`.
- `PaperLib.WeakLeftBrace.lambdaFun`, `PaperLib.WeakLeftBrace.lambdaAddHom`, `PaperLib.WeakLeftBrace.lambdaEndHom`, `PaperLib.WeakLeftBraceHom`, `PaperLib.WeakLeftBraceEquiv`, `PaperLib.SkewLeftBrace.AsWeakBrace`, `PaperLib.TrivialWeakLeftBrace`, `PaperLib.AlmostTrivialWeakLeftBrace`, `PaperLib.AddTrivialWeakLeftBrace`, `PaperLib.AddAlmostTrivialWeakLeftBrace`, `PaperLib.OppositeWeakLeftBrace`.
- `PaperLib.Semigroup.memSubgroup_iff_exists_comm_inverse`, `PaperLib.WeakLeftBrace.rhoFun`, `PaperLib.WeakLeftBrace.rhoAntiHom`, `PaperLib.WeakLeftBrace.toBraidSolution`, `PaperLib.WeakLeftBrace.isYBESolution_toBraidSolution`, `PaperLib.WeakLeftBraceEquiv.solEquiv`, `PaperLib.WeakLeftBrace.toBraidSolutionOp`, `PaperLib.WeakLeftBrace.memSubgroup_toBraidSolution`, `PaperLib.BrandtFiveWeakBrace`.

**Literature-linked results**

- *theorem, close match* — Coincidence of additive and multiplicative idempotents (`E_+(S) = E_·(S)`, `e₁ + e₂ = e₁ · e₂`), additive Clifford semigroup theorem, set-theoretic Yang–Baxter braid equation and complete regularity (`H`-class invertibility) of `toBraidSolution`, and the 5-element Brandt non-dual witness. (144 declarations; Rump 2006; Smoktunowicz & Vendramin 2018; Bachiller 2018; Lawson 1998)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Bachiller 2018](https://doi.org/10.1142/s0218216518500554), *Solutions of the Yang–Baxter equation associated to skew left braces, with applications to racks*


### Dual Weak Left Braces, Quasi-Non-Degeneracy, and Deformed Solutions

`PaperLib.Algebra.NonAssociative.WeakBrace.Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/WeakBrace/Dual.lean) · 18 public theorems · 12 definitions · 863 lines

This module develops the theory of **dual weak left braces**—weak left braces whose multiplicative inverse semigroup is also Clifford ($a \cdot a^* = a^* \cdot a$)—on top of `PaperLib.Algebra.NonAssociative.WeakBrace.Basic` and `PaperLib.Algebra.YangBaxter.QuasiBijective`.

**Main declarations**

- `PaperLib.WeakLeftBrace.idempotent_mul_eq_add`, `PaperLib.WeakLeftBrace.lambdaFun_mul_star`, `PaperLib.WeakLeftBrace.lambdaFun_star_mul`, `PaperLib.WeakLeftBrace.isQuasiBijective_toBraidSolution`.
- `PaperLib.WeakLeftBrace.DualWeakLeftBrace`, `PaperLib.WeakLeftBrace.toDualWeakLeftBrace`, `PaperLib.WeakLeftBrace.DualWeakLeftBrace.isCliffordSemigroup`, `PaperLib.SkewLeftBrace.AsWeakBrace.instDualWeakLeftBrace`, `PaperLib.TrivialWeakLeftBrace.dualWeakLeftBrace`, `PaperLib.AlmostTrivialWeakLeftBrace.dualWeakLeftBrace`, `PaperLib.OppositeWeakLeftBrace.instDualWeakLeftBrace`.
- `PaperLib.WeakLeftBrace.DualWeakLeftBrace.isQuasiNondegenerate_toBraidSolution`.
- `PaperLib.WeakLeftBrace.DualWeakLeftBrace.deformedDistributiveSet`, `PaperLib.WeakLeftBrace.DualWeakLeftBrace.idempotents_subset_deformedDistributiveSet`, `PaperLib.WeakLeftBrace.DualWeakLeftBrace.deformedSolution`, `PaperLib.WeakLeftBrace.DualWeakLeftBrace.deformedSolution_of_mem_idempotents`, `PaperLib.WeakLeftBrace.DualWeakLeftBrace.isYBESolution_deformedSolution_iff`.
- Concrete separation theorems (in `PaperLib.WeakLeftBrace` / `DualWeakLeftBrace`): `exists_nontrivial_strongSemilattice_dualWeakLeftBrace`, `exists_nontrivial_deformedDistributiveSet_strict_between`, `brandtFiveWeakBrace_quasiBijective_not_quasiLeftNondegenerate`.
- All proofs use only standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Quasi-bijectivity of weak-brace solutions, quasi-non-degeneracy of dual weak-brace solutions, Mazzotta–Rybołowicz–Stefanelli characterization of parameters `z` for which `deformedSolution` satisfies the Yang–Baxter equation (`z ∈ deformedDistributiveSet`), and `ZMod 4` / strong-semilattice witnesses. (18 declarations; Mazzotta, Rybołowicz & Stefanelli 2024; Catino, Mazzotta, Miccoli & Stefanelli 2022; Catino, Mazzotta & Stefanelli 2021)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Mazzotta, Rybołowicz & Stefanelli 2024](https://doi.org/10.1007/s10231-024-01502-7), *Deformed solutions of the Yang–Baxter equation associated to dual weak braces*; [Catino, Mazzotta, Miccoli & Stefanelli 2022](https://doi.org/10.1007/s00233-022-10264-8), *Set-theoretic solutions of the Yang–Baxter equation associated to weak braces*; [Catino, Mazzotta & Stefanelli 2021](https://doi.org/10.1016/j.jalgebra.2021.01.009), *Inverse semi-braces and the Yang-Baxter equation*


### Dual Weak Left Braces, Ideals, Quotients, and Strong Semilattices of Skew Braces

`PaperLib.Algebra.NonAssociative.WeakBrace.DualExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/WeakBrace/DualExt.lean) · 165 public theorems · 29 definitions · 1,432 lines

Structural theory of **dual weak left braces** $(S, +, \cdot)$—weak left braces whose multiplicative inverse semigroup $(S, \cdot)$ is also a Clifford semigroup—together with general weak left brace prerequisites, sub-structures, quotients by ideals, and strong semilattices of skew left braces:

1. **General `WeakLeftBrace` prerequisites**: `PaperLib.WeakLeftBrace.lambdaFun_idem_eq_mul`, `PaperLib.WeakLeftBrace.lambdaFun_idem_eq_add`, `PaperLib.WeakLeftBrace.rhoFun_idem_eq_mul`, and `PaperLib.WeakLeftBrace.add_eq_mul_lambdaFun_star`.
2. **Dual weak left braces (`PaperLib.WeakLeftBrace.IsDual`)**: multiplicative Clifford predicate, idempotent-star calculus, constructions (`PaperLib.OppositeWeakLeftBrace`, trivial weak braces, `PaperLib.SkewLeftBrace.AsWeakBrace`), and non-duality of `PaperLib.BrandtFiveWeakBrace`.
3. **Sub-structures and ideals**: `PaperLib.WeakLeftBrace.WeakSubbrace`, `PaperLib.WeakLeftBrace.LeftIdeal`, `PaperLib.WeakLeftBrace.StrongLeftIdeal`, `PaperLib.WeakLeftBrace.Ideal` (`SetLike` and `CompleteLattice` APIs, normality bridges, $I \sqcup J = I + J = I \cdot J$), and `PaperLib.WeakLeftBrace.socle`.
4. **Quotients and kernels**: `PaperLib.WeakLeftBraceHom.ker`, `PaperLib.WeakLeftBrace.Ideal.addCon`, `PaperLib.WeakLeftBrace.Ideal.con`, `PaperLib.WeakLeftBrace.Ideal.Quotient`, `PaperLib.WeakLeftBrace.Ideal.Quotient.mk`, `PaperLib.WeakLeftBrace.Ideal.Quotient.lift`, `PaperLib.WeakLeftBrace.Ideal.Quotient.isDual`, and $E(S) \simeq_o E(S / I)$.
5. **Strong semilattices of skew left braces**: `PaperLib.WeakLeftBrace.StrongSemilatticeBundle`, `PaperLib.WeakLeftBrace.StrongSemilattice`, induced `WeakLeftBrace` and `IsDual` structures, $E(S) \simeq_o Y$, `idealOrderIso`, socle characterization, and non-degenerate witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`lambdaFun_idem_eq_mul`, `lambdaFun_idem_eq_add`, `idem_add_eq_mul`, `add_eq_mul_lambdaFun_star`, `star_eq_lambdaFun_star_neg`, `star_idem`, `lambdaFun_mem_idempotents`, `rhoFun_idem_eq_mul`, `IsDual`, `isDual_iff`, `isDual_iff_mul_star_eq_star_mul`, `toClifford`, `mul_star_eq_star_mul`, `idem_eq_star_mul`, `mul_idem_self`, `idem_comm`, `idem_mul`, `idem_mul_eq_add`, `idem_add_eq_mul`, `star_idem`, `idem_star`, `mul_add_idem_right`, `lambdaFun_add_idem_right`, `OppositeWeakLeftBrace.isDual_iff`, `TrivialWeakLeftBrace.isDual`, `AlmostTrivialWeakLeftBrace.isDual`, `AddTrivialWeakLeftBrace.isDual`, `AddAlmostTrivialWeakLeftBrace.isDual`, `SkewLeftBrace.AsWeakBrace.isDual`, `BrandtFiveWeakBrace.not_isDual`, `WeakSubbrace`, `ext`, `idempotents_subset`, `idempotent_mem`, `add_mem`, `neg_mem`, `sub_mem`, `mul_mem`, `star_mem`, `lambdaFun_mem` …

**Literature-linked results**

- *theorem, exact match* — Idempotent-star calculus on dual weak left braces, complete-lattice and join formula `I ⊔ J = I + J = I · J` for ideals, quotient weak/dual brace theorems with `E(S) ≃_o E(S/I)` when `I ≤ ker λ`, and equivalence with strong semilattices of skew left braces. (165 declarations; Catino, Mazzotta, Miccoli & Stefanelli 2022; Catino, Mazzotta & Stefanelli 2021; Konovalov, Smoktunowicz & Vendramin 2018; Mazzotta, Rybołowicz & Stefanelli 2024)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Catino, Mazzotta, Miccoli & Stefanelli 2022](https://doi.org/10.1007/s00233-022-10264-8), *Set-theoretic solutions of the Yang–Baxter equation associated to weak braces*; [Catino, Mazzotta & Stefanelli 2021](https://doi.org/10.1016/j.jalgebra.2021.01.009), *Inverse semi-braces and the Yang-Baxter equation*; [Konovalov, Smoktunowicz & Vendramin 2018](https://doi.org/10.1080/10586458.2018.1492476), *On skew braces and their ideals*; [Mazzotta, Rybołowicz & Stefanelli 2024](https://doi.org/10.1007/s10231-024-01502-7), *Deformed solutions of the Yang–Baxter equation associated to dual weak braces*


### Left Powers, Factorial Right Multiplications, and Scalar Extension of Zinbiel Algebras

`PaperLib.Algebra.NonAssociative.Zinbiel.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Zinbiel/BaseChange.lean) · 45 public theorems · 8 definitions · 724 lines

Left-iterated element powers `z^{[n]}`, their universal divided-power and factorial right-multiplication laws over arbitrary Zinbiel rings and semirings (forcing `R_z^p = 0` in characteristic `p`), and scalar extension `Ω ⊗[R] Z` along any commutative `R`-algebra `Ω`, including compatibility with product submodules, the left-power filtration, and the derived series, together with faithfully flat descent of nilpotency and solvability over field extensions.

**Main definitions**

- `Zinbiel.leftElemPow`: one-indexed left-iterated element powers `z^{[n]}`.
- `Zinbiel.BaseChange`, `Zinbiel.BaseChange.toTensor`, `Zinbiel.BaseChange.ofTensor`, `Zinbiel.BaseChange.tmul`, `Zinbiel.BaseChange.mulBilin`: scalar extension `Ω ⊗[R] Z` as a Zinbiel `Ω`-algebra and its pure-tensor constructors.
- `Zinbiel.BaseChange.includeHom`: canonical non-unital `R`-algebra inclusion `Z →ₙₐ[R] BaseChange Ω R Z`.
- `Zinbiel.baseChangeSubmodule`: extended `Ω`-submodule `Ω I ⊆ BaseChange Ω R Z` associated to an `R`-submodule `I ⊆ Z`.

**Main results**

- `Zinbiel.leftElemPow_mul_self`, `Zinbiel.leftElemPow_mul_leftElemPow`: universal right multiplication and divided-power multiplication laws for left-iterated powers.
- `Zinbiel.symmPow_eq_factorial_nsmul_leftElemPow`, `Zinbiel.iterate_mul_right_eq_factorial_nsmul`, `Zinbiel.mulRight_pow_apply`, `Zinbiel.iterate_mul_right_eq_zero_of_nsmul_eq_zero`, `Zinbiel.mulRight_pow_eq_zero_of_charP`: factorial formulas for symmetrized powers and right-multiplication iterates, and characteristic-`p` vanishing `R_z^p = 0`.
- `Zinbiel.mulSubmodule_baseChangeSubmodule`, `Zinbiel.leftPower_baseChange`, `Zinbiel.derivedSeries_baseChange`: compatibility of scalar extension with submodule products, the left-power filtration, and the derived series.
- `Zinbiel.baseChangeSubmodule_eq_bot_iff`, `Zinbiel.isNilpotent_baseChange_iff`, `Zinbiel.isSolvable_baseChange_iff`: faithfully flat vanishing, nilpotency, and solvability descent along nontrivial commutative algebras over a field.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*


### Zinbiel Rings, Algebras, Symmetrized Products, Ideals, and Left-Power Filtrations

`PaperLib.Algebra.NonAssociative.Zinbiel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Zinbiel/Basic.lean) · 136 public theorems · 44 definitions · 1,453 lines

Foundational theory of Zinbiel (dual Leibniz) magmas, rings, and algebras over arbitrary commutative semirings and commutative rings, including the bilinear bridge to `ZinbielAlgebra`, closure under substructures, products, and homomorphisms, right-commutativity, the symmetrized commutative associative ring, characteristic-free idempotent-freeness, ideal calculus, quotient Zinbiel algebras, and the left-power filtration collapse onto the two-sided lower central and lower-power series.

**Main declarations**

- **Zinbiel magmas, rings, and `ZinbielAlgebra` bridges**: `IsZinbiel`, `Zinbiel.mul_zinbiel`, `ZinbielRing`, `ZinbielRing.ofIsZinbiel`, `Zinbiel.mulLinearMap`, `Zinbiel.isZinbielOp_mulLinearMap`, `Zinbiel.toZinbielAlgebra`, `ZinbielAlgebra.Alg`, `ZinbielAlgebra.toAlg`, `ZinbielAlgebra.ofAlg`, `ZinbielHom.equivNonUnitalAlgHom`.
- **Closure under substructures, products, and morphisms**: `Function.Surjective.isZinbiel`, `Function.Injective.isZinbiel`, `NonUnitalAlgEquiv.isZinbiel_iff`, and `IsZinbiel` / `ZinbielRing` instances on `Subsingleton`, `PUnit`, `Z × W`, `NonUnitalSubsemiring`, `NonUnitalSubring`, and `NonUnitalSubalgebra`.
- **Right-commutativity, symmetrized ring, and idempotent-freeness**: `Zinbiel.symmMul`, `Zinbiel.mul_symmMul`, `Zinbiel.mul_right_comm`, `Zinbiel.mulRight`, `Zinbiel.mulRight_comp_mulRight`, `Zinbiel.mulRight_commute`, `Zinbiel.symmMul_assoc`, `Zinbiel.Symmetrized`, `Zinbiel.toSymmetrized`, `Zinbiel.ofSymmetrized`, `Zinbiel.symmPow`, `Zinbiel.foldl_mul_eq_mul_foldl_symmMul`, `Zinbiel.eq_zero_of_symmMul_self`, `Zinbiel.eq_zero_of_mul_self`, `Zinbiel.not_exists_twoSidedIdentity`.
- **Ideals, submodule calculus, and quotients**: lattice closure of `NonAssocAlgebra.IsLeftIdealSubmodule`, `NonAssocAlgebra.IsRightIdealSubmodule`, and `NonAssocAlgebra.IsTwoSidedIdealSubmodule`, bundled `ZinbielRightIdeal` and `ZinbielIdeal` complete lattices, `Zinbiel.mulSubmodule_assoc_le`, `Zinbiel.mulSubmodule_right_comm`, `ZinbielRightIdeal.leftMulTop`, `ZinbielRightIdeal.mulIdeal`, `ZinbielIdeal.Quotient`, `ZinbielIdeal.mkQ`, `ZinbielIdeal.liftQ`, `ZinbielIdeal.subalgebraOrderIso`, `ZinbielIdeal.idealOrderIso`.
- **Left-power filtration and lower-power collapse**: `Zinbiel.leftPower`, `Zinbiel.rightPowerSeries`, `Zinbiel.lowerCentral`, `Zinbiel.mulSubmodule_leftPower_le`, `Zinbiel.mulSubmodule_leftPower_top_le`, `Zinbiel.leftPower_antitone`, `Zinbiel.leftPowerIdeal`, `Zinbiel.leftPower_eq_lowerCentral`, `Zinbiel.leftPower_eq_lowerPower`, `Zinbiel.isNilpotent_iff_exists_leftPower_eq_bot`, `Zinbiel.leftPower_map_surjective`.

**Sources**: [Loday 1995](https://doi.org/10.7146/math.scand.a-12560), *CUP-Product for Leibnitz Cohomology and Dual Leibniz Algebras.*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Dzhumadil'daev & Tulenbaev 2005](https://doi.org/10.1007/s10883-005-4170-1), *Nilpotency of Zinbiel algebras*


### Zinbiel Solvability, Dzhumadil'daev–Tulenbaev Theorem, and Divided-Power Models

`PaperLib.Algebra.NonAssociative.Zinbiel.Solvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Zinbiel/Solvable.lean) · 66 public theorems · 15 definitions · 1,339 lines

Formal magma word evaluation, derived filtration bounds, inheritance of nilpotency and solvability under subalgebras, surjective homomorphisms, and quotients, the characteristic-free Dzhumadil'daev–Tulenbaev theorem that every finite-dimensional Zinbiel algebra over an arbitrary field is right-nilpotent and solvable, and the infinite-dimensional and truncated divided-power Zinbiel algebra models.

**Main definitions**

- `Zinbiel.MagmaWord`, `Zinbiel.MagmaWord.length`, `Zinbiel.MagmaWord.eval`: binary parenthesized magma words and their evaluation.
- `Zinbiel.derivedSeriesSubalgebra`: steps of the derived series bundled as non-unital subalgebras.
- `Zinbiel.symmLeft`: left symmetrized multiplication `x ↦ symmMul a x` as a linear endomorphism.
- `DividedPowerZinbiel`, `DividedPowerZinbiel.basisElem`, `DividedPowerZinbiel.stdBasis`: infinite-dimensional divided-power Zinbiel algebra `𝒟_R = ⨁_{m : ℕ} R e_m`.
- `TruncatedDividedPowerZinbiel`, `TruncatedDividedPowerZinbiel.basisElem`, `TruncatedDividedPowerZinbiel.stdBasis`: finite-dimensional `d`-truncated divided-power Zinbiel algebra `𝒟_R^{(d)} = R^d`.

**Main results**

- `Zinbiel.eval_mem_leftPower`, `Zinbiel.derivedSeries_le_rightPowerSeries`, `Zinbiel.derivedSeries_le_leftPower`, `Zinbiel.isSolvable_of_isRightNilpotent`, `Zinbiel.isSolvable_of_isNilpotent`: filtration containment bounds and solvability from right-nilpotency or nilpotency.
- `Zinbiel.isSolvable_subalgebra`, `Zinbiel.isNilpotent_subalgebra`, `Zinbiel.isSolvable_of_surjective`, `Zinbiel.isNilpotent_of_surjective`, `Zinbiel.isSolvable_quotient`, `Zinbiel.isNilpotent_quotient`: inheritance of solvability and nilpotency under subalgebras, morphisms, and quotients.
- `Zinbiel.exists_symmPow_eq_zero`, `Zinbiel.exists_uniform_symmMul_eq_zero`, `Zinbiel.exists_rightPowerSeries_eq_bot`, `Zinbiel.isRightNilpotent_of_finiteDimensional`, `Zinbiel.isSolvable_of_finiteDimensional`: characteristic-free Dzhumadil'daev–Tulenbaev theorem.
- `DividedPowerZinbiel.not_isSolvable`, `DividedPowerZinbiel.not_isNilpotent`: non-solvability and non-nilpotency of `DividedPowerZinbiel R` in characteristic zero.
- `TruncatedDividedPowerZinbiel.leftPower_eq_span`, `TruncatedDividedPowerZinbiel.isNilpotent`, `TruncatedDividedPowerZinbiel.exists_mul_ne_comm`, `TruncatedDividedPowerZinbiel.exists_mul_assoc_ne`: exact left-power filtration, nilpotency, non-commutativity, and non-associativity of `TruncatedDividedPowerZinbiel R d`.

**Sources**: [Dzhumadil'daev & Tulenbaev 2005](https://doi.org/10.1007/s10883-005-4170-1), *Nilpotency of Zinbiel algebras*; [Loday 1995](https://doi.org/10.7146/math.scand.a-12560), *CUP-Product for Leibnitz Cohomology and Dual Leibniz Algebras.*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*


