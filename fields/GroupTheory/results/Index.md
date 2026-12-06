# Index

Area `PaperLib.GroupTheory.Index` of DeepMind's PaperLib: 9 modules, 181 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Commensurable` | 32 | Commensurability Cocycle, Rational Index, Commensurator Character, and Torsion |
| `Coprime` | 20 | Coprime Subgroup Indices, Coset Product Decompositions, Normalized Joins, and Prime Parts |
| `FiniteIndexRigidity` | 39 | Finite-Index Rigidity, Reznikov Invariants, Ends, and Non-Elementary Hyperbolic Groups |
| `HyperbolicEnds` | 11 | Finite Presentability of Hyperbolic Groups, Hopf's Two-Ended Theorem, and Multi-Ended Bounds |
| `KerCoker` | 41 | Kernel–Cokernel Index Ratios of Group Homomorphisms |
| `NormalCore` | 22 | Normal Core Algebra, Stabilizer-Reduced Poincaré Bounds, and Index-Three Dichotomy |
| `OneEndedCoxeter` | 5 | One-Endedness of Right-Angled Coxeter Groups and Non-Elementary Hyperbolic Witness |
| `SubgroupQuasiIsometry` | 2 | Finite Generation and Cayley Quasi-Isometry of Finite-Index Subgroups |
| `SykiotisRigidity` | 9 | Sykiotis's Finite-Index Rigidity Theorem, Virtually Free Multi-Ended Rigidity, and Sharpness |

### Commensurability Cocycle, Rational Index, Commensurator Character, and Torsion

`PaperLib.GroupTheory.Index.Commensurable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Index/Commensurable.lean) · 32 public theorems · 9 definitions · 751 lines

Flags: 1 formalization caveat

Two subgroups `H` and `K` of a group `G` are commensurable (`Subgroup.Commensurable H K`) when their intersection `H ⊓ K` has finite index in both `H` and `K`. Building on `Mathlib.GroupTheory.Commensurable` and `TauCeti.GroupTheory.Index.NSmul`, this module develops the quantitative index calculus of commensurable subgroups:

1. **Cross-multiplied relative-index cocycle in `ℕ`**: for commensurable pairs `(H, K)` and `(K, L)`, `[H : H ⊓ K] [K : K ⊓ L] [L : H ⊓ L] = [K : H ⊓ K] [L : K ⊓ L] [H : H ⊓ L]`.
2. **Normalized joins and normalizer containment**: commensurability is preserved by joining with a normal subgroup (hence by arbitrary joins in commutative groups), and `Subgroup.normalizer H` lies inside `Subgroup.Commensurable.commensurator H`.
3. **Rational commensurability index**: `Subgroup.commensurableIndex H K : ℚ` evaluates the generalized index `[H : K]_ℚ = [H : H ⊓ K] / [K : H ⊓ K]`, vanishing precisely when `H` and `K` are not commensurable and satisfying inversion, tower multiplicativity, finite-index ratio reduction, injective homomorphism and isomorphism invariance, and pointwise action invariance.
4. **Modular character of the commensurator**: `Subgroup.Commensurable.commensuratorIndexHom H` packages `g ↦ [g H g⁻¹ : H]_ℚ` as a group homomorphism `commensurator H →* ℚˣ` into positive rationals, trivial on `Subgroup.normalizer H`, on finite subgroups, and on torsion elements, yet attaining `1 / 2` (and arbitrary positive rationals) on infinite-order dilations when `H` is infinite.
5. **Power-index and `n`-torsion invariance**: for commensurable subgroups `U` and `V` of a commutative group `G` and every `n : ℕ`, `[U : Uⁿ] · #V[n] = #U[n] · [V : Vⁿ]` unconditionally.

**Main declarations**

- `Subgroup.Commensurable.relIndex_mul_relIndex_mul_relIndex`, `AddSubgroup.Commensurable.relIndex_mul_relIndex_mul_relIndex`: three-subgroup cross-multiplied relative-index cocycle in `ℕ`.
- `Subgroup.Commensurable.sup_right`, `AddSubgroup.Commensurable.sup_right`, `Subgroup.Commensurable.sup_left`, `AddSubgroup.Commensurable.sup_left`, `Subgroup.Commensurable.sup`, `AddSubgroup.Commensurable.sup`: closure of commensurability under joins with normal subgroups and under joins in commutative groups.
- `Subgroup.normalizer_le_commensurator`: containment `normalizer H ≤ commensurator H`.
- `Subgroup.commensurableIndex`, `AddSubgroup.commensurableIndex`: rational commensurability index `(K.relIndex H : ℚ) / (H.relIndex K : ℚ)`, together with `Subgroup.commensurableIndex_def`, `Subgroup.commensurableIndex_self`, `Subgroup.commensurableIndex_nonneg`, `Subgroup.commensurableIndex_pos_iff`, `Subgroup.commensurableIndex_eq_zero_iff`, `Subgroup.commensurableIndex_ne_zero_iff`, `Subgroup.commensurableIndex_of_ge`, `Subgroup.commensurableIndex_of_le`, `Subgroup.commensurableIndex_top_left`, `Subgroup.commensurableIndex_inv`, `Subgroup.Commensurable.commensurableIndex_mul_commensurableIndex`, `Subgroup.commensurableIndex_eq_div_index`, `Subgroup.commensurableIndex_map_of_injective`, `AddSubgroup.commensurableIndex_map_of_injective`, `Subgroup.commensurableIndex_map_equiv`, `AddSubgroup.commensurableIndex_map_equiv`, `Subgroup.commensurableIndex_pointwise_smul`, and `AddSubgroup.commensurableIndex_pointwise_smul`.
- `Subgroup.Commensurable.commensuratorIndexHom`: modular character `commensurator H →* ℚˣ`, together with `Subgroup.Commensurable.commensuratorIndexHom_def`, `Subgroup.Commensurable.coe_commensuratorIndexHom`, `Subgroup.Commensurable.commensuratorIndexHom_pos`, `Subgroup.Commensurable.commensuratorIndexHom_eq_one_iff`, `Subgroup.Commensurable.commensuratorIndexHom_eq_one_of_mem_normalizer`, `Subgroup.Commensurable.commensuratorIndexHom_eq_one_of_finite`, and `Subgroup.Commensurable.commensuratorIndexHom_eq_one_of_isOfFinOrder`.
- `Subgroup.Commensurable.index_range_pow_mul_card_ker`, `AddSubgroup.Commensurable.index_range_nsmul_mul_card_ker`: unconditional `n`-th power index and `n`-torsion invariance across commensurable subgroups of a commutative group.
- `AddSubgroup.int_commensurableIndex_three_halves_witness`, `AddSubgroup.int_prod_not_commensurable_witness`, `Subgroup.Commensurable.exists_commensuratorIndexHom_eq_half_witness`: `[Nontrivial]` positive, negative, and non-unimodular commensurator witnesses on `ℤ`, `ℤ × ℤ`, and `ℚ ⋊ ℚˣ`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Coprime Subgroup Indices, Coset Product Decompositions, Normalized Joins, and Prime Parts

`PaperLib.GroupTheory.Index.Coprime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Index/Coprime.lean) · 20 public theorems · 0 definitions · 394 lines

This module develops arithmetic divisibility, coprimality, product-set decomposition, normalized-join modularity, and prime-part preservation laws for subgroup indices (`Subgroup.index`) and relative indices (`Subgroup.relIndex`), together with their additive counterparts (`AddSubgroup.index`, `AddSubgroup.relIndex`). Because `Subgroup.index` and `Subgroup.relIndex` take the value `0` on infinite coset spaces, all coprimality, normalized-join, and prime-part statements are proved unconditionally in `ℕ` without ambient finiteness assumptions where mathematically valid, and with sharp `FiniteIndex` hypotheses for the coset product-set equivalences.

**Main declarations**

- `Subgroup.lcm_index_dvd_index_inf`, `AddSubgroup.lcm_index_dvd_index_inf`: `Nat.lcm H.index K.index ∣ (H ⊓ K).index` unconditionally.
- `Subgroup.lcm_relIndex_dvd_relIndex_inf`, `AddSubgroup.lcm_relIndex_dvd_relIndex_inf`: `Nat.lcm (H.relIndex L) (K.relIndex L) ∣ (H ⊓ K).relIndex L` unconditionally.
- `Subgroup.lcm_index_le_index_inf`, `AddSubgroup.lcm_index_le_index_inf`: `Nat.lcm H.index K.index ≤ (H ⊓ K).index` for finite-index subgroups `H` and `K`.
- `Subgroup.index_inf_eq_mul_of_coprime`, `AddSubgroup.index_inf_eq_mul_of_coprime`: `(H ⊓ K).index = H.index * K.index` unconditionally when `H.index.Coprime K.index`.
- `Subgroup.relIndex_eq_index_of_coprime`, `AddSubgroup.relIndex_eq_index_of_coprime`: `H.relIndex K = H.index` unconditionally when `H.index.Coprime K.index`.
- `Subgroup.relIndex_inf_eq_mul_of_coprime`, `AddSubgroup.relIndex_inf_eq_mul_of_coprime`: `(H ⊓ K).relIndex L = H.relIndex L * K.relIndex L` when `(H.relIndex L).Coprime (K.relIndex L)`.
- `Subgroup.relIndex_inf_right_eq_of_coprime`, `AddSubgroup.relIndex_inf_right_eq_of_coprime`: `H.relIndex (K ⊓ L) = H.relIndex L` when `(H.relIndex L).Coprime (K.relIndex L)`.
- `Subgroup.right_mul_coe_eq_univ_iff_relIndex_eq_index`, `AddSubgroup.right_add_coe_eq_univ_iff_relIndex_eq_index`, `Subgroup.mul_coe_eq_univ_iff_relIndex_eq_index`, `AddSubgroup.add_coe_eq_univ_iff_relIndex_eq_index`: characterizations of `(K : Set G) * (H : Set G) = Set.univ` and `(H : Set G) * (K : Set G) = Set.univ` by `H.relIndex K = H.index` under `[H.FiniteIndex]`.
- `Subgroup.index_inf_eq_mul_iff_mul_coe_eq_univ`, `AddSubgroup.index_inf_eq_mul_iff_add_coe_eq_univ`: `(H ⊓ K).index = H.index * K.index ↔ (H : Set G) * (K : Set G) = Set.univ` for finite-index subgroups `H` and `K`.
- `Subgroup.mul_coe_eq_univ_of_coprime_index`, `AddSubgroup.add_coe_eq_univ_of_coprime_index`, `Subgroup.sup_eq_top_of_coprime_index`, `AddSubgroup.sup_eq_top_of_coprime_index`, `Subgroup.codisjoint_of_coprime_index`, `AddSubgroup.codisjoint_of_coprime_index`: coprime indices force `(H : Set G) * (K : Set G) = Set.univ`, `H ⊔ K = ⊤`, and `Codisjoint H K` (dual to `Subgroup.disjoint_of_coprime_natCard`).
- `Subgroup.relIndex_mul_index_sup_of_le_normalizer`, `AddSubgroup.relIndex_mul_index_sup_of_le_normalizer`, `Subgroup.index_inf_mul_index_sup_of_le_normalizer`, `AddSubgroup.index_inf_mul_index_sup_of_le_normalizer`, `Subgroup.index_inf_mul_index_sup_of_normal`, `AddSubgroup.index_inf_mul_index_sup_of_normal`: unconditional modular index identities across a join when `H ≤ normalizer N` or `[N.Normal]`.
- `Subgroup.ordProj_natCard_eq_of_not_dvd_index`, `Subgroup.ordProj_index_eq_of_not_dvd_relIndex`: dual `p`-part (`ordProj[p]`) preservation for subgroup orders and indices, complementing `Subgroup.ordProj_index_eq_ordProj_natCard` from `TauCeti.GroupTheory.Index.PrimePart`.
- `AddSubgroup.int_coprime_zmultiples_index_witness`, `AddSubgroup.int_noncoprime_zmultiples_index_witness`: concrete non-vacuity and sharpness witnesses on `ℤ`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Finite-Index Rigidity, Reznikov Invariants, Ends, and Non-Elementary Hyperbolic Groups

`PaperLib.GroupTheory.Index.FiniteIndexRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Index/FiniteIndexRigidity.lean) · 39 public theorems · 12 definitions · 1,215 lines

Formalizes finite-index rigidity (`Group.IsFiniteIndexRigid`), Reznikov's asymptotic liminf invariants (`Group.reznikovLiminf`), one-ended and non-elementary word-hyperbolic groups (`Group.IsOneEnded`, `Group.IsNonElementaryWordHyperbolic`), and the Chiswell--Serre / Lazarovich double-coset Euler-characteristic criterion for multi-ended splittings.

**Main declarations**

- `Group.IsFiniteIndexRigid`, `Group.isFiniteIndexRigid_def`, `Group.isFiniteIndexRigid_iff`, `MulEquiv.isFiniteIndexRigid_iff`, `Group.isFiniteIndexRigid_of_finite`, `Group.not_isFiniteIndexRigid_multiplicative_int`, `FreeGroup.isFiniteIndexRigid_fin_iff`, `Group.exists_mulEquiv_index_gt_mul_of_not_isFiniteIndexRigid`.
- `Group.FiniteIndexSubgroup`, `Group.reznikovLiminf`, `Group.reznikovLiminf_def`, `MulEquiv.reznikovLiminf_eq`, `Group.reznikovLiminf_subgroup`, `Group.reznikovLiminf_sandwich`, `Group.isFiniteIndexRigid_of_reznikovLiminf_pos_lt_top`, `Group.isFiniteIndexRigid_of_sandwich`.
- `Group.IsOneEnded`, `Group.isOneEnded_def`, `Group.isOneEnded_iff`, `MulEquiv.isOneEnded_iff`, `Group.isOneEnded_iff_endCount_mulCayley`, `Group.isOneEnded_multiplicative_int_prod`, `Group.not_isOneEnded_of_finite`, `Group.not_isOneEnded_multiplicative_int`.
- `Group.IsNonElementaryWordHyperbolic`, `Group.isNonElementaryWordHyperbolic_def`, `Group.isNonElementaryWordHyperbolic_iff`, `Group.IsNonElementaryWordHyperbolic.isWordHyperbolicGroup`, `Group.isNonElementaryWordHyperbolic_iff_of_isFiniteSymmGenSet`, `MulEquiv.isNonElementaryWordHyperbolic_iff`, `Group.not_isNonElementaryWordHyperbolic_of_finite`, `Group.not_isNonElementaryWordHyperbolic_multiplicative_int`, `Group.not_isNonElementaryWordHyperbolic_of_isCyclic`, `Group.isNonElementaryWordHyperbolic_freeGroup_fin_two`, `Group.isNonElementaryWordHyperbolic_subgroup_iff`.
- `TauCeti.finsum_inv_cardStabilizerOnOrbit_subgroup`, `TauCeti.GTree.isFiniteIndexRigid_of_eulerChar_ne_zero`, `Group.HasMultiEndedHyperbolicRigidity`, `Group.hasMultiEndedHyperbolicRigidity_def`, `Group.hasMultiEndedHyperbolicRigidity_iff`, `Group.isFiniteIndexRigid_of_oneEnded_case`.

**Sources**: [Reznikov 1996](https://doi.org/10.1007/bf01445265), *Volumes of discrete groups and topological complexity of homology spheres*; [Reznikov 2008](https://doi.org/10.1007/978-3-7643-8608-5_1), *Analytic Topology of Groups, Actions, Strings and Varieties*; [Chiswell 1976](https://doi.org/10.1007/bf01214269), *Euler characteristics of groups*; [Serre 1971](https://doi.org/10.1007/bfb0058710), *Cohomologie des groupes discrets*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Schreier 1927](https://doi.org/10.1007/bf02952517), *Die Untergruppen der freien Gruppen*


### Finite Presentability of Hyperbolic Groups, Hopf's Two-Ended Theorem, and Multi-Ended Bounds

`PaperLib.GroupTheory.Index.HyperbolicEnds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Index/HyperbolicEnds.lean) · 11 public theorems · 6 definitions · 1,445 lines

This module proves under standard Lean axioms:

1. **Bounded-relator finite presentability of word-hyperbolic groups**: every Gromov word-hyperbolic group (`TauCeti.IsWordHyperbolicGroup G`, and in particular every `Group.IsNonElementaryWordHyperbolic G`) is finitely presented (`Group.IsFinitelyPresented G`), proved via Gromov's four-point shortcut inequality on closed walks in `SimpleGraph.rightCayley` together with `Group.isFinitelyPresented_of_closedWalk_words`.
2. **Invariance of `Group.pairEndCount` and free-group end lower bounds**: invariance of `Group.pairEndCount · ⊥` under group isomorphisms (`MulEquiv.pairEndCount_bot_eq`) and finite-index subgroups (`Group.pairEndCount_subgroup_bot_eq`), and the sharp lower bound `(2 * d : ℕ∞) ≤ Group.pairEndCount (FreeGroup (Fin d)) ⊥` for all `d : ℕ` (yielding `3 ≤ Group.pairEndCount (FreeGroup (Fin d)) ⊥` and `Group.IsNonElementaryWordHyperbolic` for `2 ≤ d`, and `¬ Group.IsOneEnded (FreeGroup (Fin d))` for all `d : ℕ`).
3. **Hopf's two-ended theorem and three-end lower bound for multi-ended non-elementary hyperbolic groups**: every group `G` with `Group.pairEndCount G ⊥ = 2` contains an infinite cyclic subgroup of finite index (`Group.exists_finiteIndex_isCyclic_of_pairEndCount_eq_two`) and is virtually free (`Group.isVirtuallyFree_of_pairEndCount_eq_two`); consequently, every multi-ended non-elementary word-hyperbolic group satisfies `3 ≤ Group.pairEndCount G ⊥` (`Group.three_le_pairEndCount_of_isNonElementaryWordHyperbolic_of_not_isOneEnded`).

**Main declarations**

- `TauCeti.IsWordHyperbolicGroup.isFinitelyPresented`, `Group.IsNonElementaryWordHyperbolic.isFinitelyPresented`.
- `MulEquiv.pairEndCount_bot_eq`, `Group.pairEndCount_subgroup_bot_eq`, `FreeGroup.two_mul_le_pairEndCount_fin`, `FreeGroup.three_le_pairEndCount_fin`, `FreeGroup.not_isOneEnded_fin`, `Group.isNonElementaryWordHyperbolic_freeGroup_fin`.
- `Group.exists_finiteIndex_isCyclic_of_pairEndCount_eq_two`, `Group.isVirtuallyFree_of_pairEndCount_eq_two`, `Group.three_le_pairEndCount_of_isNonElementaryWordHyperbolic_of_not_isOneEnded`.

**Sources**: [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Hopf 1943](https://doi.org/10.1007/bf02568567), *Enden offener Räume und unendliche diskontinuierliche Gruppen*; [Stallings 1968](https://doi.org/10.2307/1970577), *On Torsion-Free Groups with Infinitely Many Ends*; [Scott & Wall 1979](https://doi.org/10.1017/cbo9781107325449.007), *Topological methods in group theory*


### Kernel–Cokernel Index Ratios of Group Homomorphisms

`PaperLib.GroupTheory.Index.KerCoker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Index/KerCoker.lean) · 41 public theorems · 2 definitions · 639 lines

Flags: 1 formalization caveat

For a homomorphism `f : A →* B` between arbitrary (not necessarily commutative) groups, the coset index `f.range.index` (`[B : f(A)]`) and kernel order `Nat.card f.ker` (`#ker(f)`) measure the size of the cokernel coset space and kernel of `f`. When both quantities are finite—captured here by the predicate `MonoidHom.HasFiniteKerCoker f` (and its additive counterpart `AddMonoidHom.HasFiniteKerCoker f`)—their rational quotient

**Main declarations**

- `MonoidHom.HasFiniteKerCoker`, `AddMonoidHom.HasFiniteKerCoker`: predicate asserting `Finite f.ker ∧ f.range.FiniteIndex`.
- `MonoidHom.HasFiniteKerCoker.comp`, `MonoidHom.HasFiniteKerCoker.of_comp_of_finite_ker`, `MonoidHom.HasFiniteKerCoker.of_comp_of_finiteIndex_range`, `MonoidHom.HasFiniteKerCoker.finite_ker_iff_finiteIndex_range_of_comp`: composition closure and two-out-of-three calculus for `HasFiniteKerCoker`.
- `MonoidHom.indexRatio`, `AddMonoidHom.indexRatio`: rational kernel–cokernel index ratio `(f.range.index : ℚ) / (Nat.card f.ker : ℚ)`.
- `MonoidHom.indexRatio_pos_iff`, `MonoidHom.indexRatio_eq_zero_iff`: exact positivity and totalized-zero characterizations in terms of `HasFiniteKerCoker`.
- `MonoidHom.indexRatio_eq_card_div_card`, `MonoidHom.indexRatio_endomorphism_of_finite`: order ratio formula from a finite domain and unit index ratio for endomorphisms of finite groups.
- `MonoidHom.HasFiniteKerCoker.indexRatio_comp`: multiplicativity `(g.comp f).indexRatio = g.indexRatio * f.indexRatio`.
- `MonoidHom.indexRatio_mul_card_comap`, `AddMonoidHom.indexRatio_mul_card_comap`: normal-subgroup quotient comparison formula for `indexRatio`.
- `AddMonoidHom.hasFiniteKerCoker_nsmulAddMonoidHom_of_fg`, `AddMonoidHom.indexRatio_nsmulAddMonoidHom_of_fg`, `MonoidHom.hasFiniteKerCoker_powMonoidHom_of_fg`, `MonoidHom.indexRatio_powMonoidHom_of_fg`: finitely generated commutative group rank formulas.
- `AddMonoidHom.hasFiniteKerCoker_of_comp_eq_nsmul`, `AddMonoidHom.indexRatio_eq_div_card_primaryComponent`: primary-component ratio formula for homomorphisms invertible up to `n`.
- `AddMonoidHom.int_prod_zmod_two_nsmul_indexRatio_witness`, `AddMonoidHom.int_zero_not_hasFiniteKerCoker_witness`: `[Nontrivial]` positive and negative witnesses on `ℤ × ZMod 2` and `ℤ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### Normal Core Algebra, Stabilizer-Reduced Poincaré Bounds, and Index-Three Dichotomy

`PaperLib.GroupTheory.Index.NormalCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Index/NormalCore.lean) · 22 public theorems · 0 definitions · 409 lines

This file develops the lattice algebra of the normal core `Subgroup.normalCore`, refines Poincaré's factorial index bound by dividing out the stabilizer factor `H.index` to obtain `H.normalCore.relIndex H ∣ (H.index - 1)!`, deduces coprime-factorial and prime-divisor normality criteria, establishes unconditional factorial product bounds for normal cores of binary and finite indexed intersections, and proves the index-three normal core dichotomy together with the normal converse of `Subgroup.index_eq_three_of_sq_notMem` from `TauCeti.GroupTheory.Index.Three`.

**Main declarations**

- `Subgroup.normalCore_top`, `AddSubgroup.normalCore_top`: the normal core of `⊤` is `⊤`.
- `Subgroup.normalCore_bot`, `AddSubgroup.normalCore_bot`: the normal core of `⊥` is `⊥`.
- `Subgroup.normalCore_inf`, `AddSubgroup.normalCore_inf`: `normalCore` commutes with binary intersections.
- `Subgroup.normalCore_iInf`, `AddSubgroup.normalCore_iInf`: `normalCore` commutes with arbitrary indexed infima.
- `Subgroup.normal_iff_normalCore_eq_self`, `AddSubgroup.normal_iff_normalCore_eq_self`: a subgroup is normal if and only if it equals its normal core.
- `Subgroup.le_normalCore_self_iff`, `AddSubgroup.le_normalCore_self_iff`: `H ≤ H.normalCore` holds if and only if `H` is normal.
- `Subgroup.relIndex_normalCore_eq_one_iff`, `AddSubgroup.relIndex_normalCore_eq_one_iff`: the relative index of `H.normalCore` in `H` equals `1` if and only if `H` is normal.
- `Subgroup.index_normalCore_eq_iff_normal`, `AddSubgroup.index_normalCore_eq_iff_normal`: for a finite-index subgroup `H`, `H.normalCore.index = H.index` if and only if `H` is normal.
- `Subgroup.relIndex_normalCore_dvd_factorial_pred`, `AddSubgroup.relIndex_normalCore_dvd_factorial_pred`: for a finite-index subgroup `H`, `H.normalCore.relIndex H ∣ (H.index - 1)!`.
- `Subgroup.relIndex_normalCore_le_factorial_pred`, `AddSubgroup.relIndex_normalCore_le_factorial_pred`: for a finite-index subgroup `H`, `H.normalCore.relIndex H ≤ (H.index - 1)!`.
- `Subgroup.normal_of_coprime_relIndex_factorial_pred`, `AddSubgroup.normal_of_coprime_relIndex_factorial_pred`: normality of a finite-index subgroup `H` when `H.normalCore.relIndex H` is coprime to `(H.index - 1)!`.
- `Subgroup.normal_of_coprime_natCard_factorial_pred`, `AddSubgroup.normal_of_coprime_natCard_factorial_pred`: normality of a finite-index subgroup `H` when `Nat.card H` is coprime to `(H.index - 1)!`.
- `Subgroup.normal_of_forall_prime_le_index`, `AddSubgroup.normal_of_forall_prime_le_index`: normality of a finite-index subgroup `H` whenever every prime divisor of `Nat.card H` is at least `H.index`.
- `Subgroup.index_normalCore_inf_le`, `AddSubgroup.index_normalCore_inf_le`: unconditional product bound `(H ⊓ K).normalCore.index ≤ H.normalCore.index * K.normalCore.index`.
- `Subgroup.index_normalCore_inf_le_mul_factorial`, `AddSubgroup.index_normalCore_inf_le_mul_factorial`: unconditional factorial product bound `(H ⊓ K).normalCore.index ≤ H.index ! * K.index !`.
- `Subgroup.index_normalCore_iInf_le_prod_factorial`, `AddSubgroup.index_normalCore_iInf_le_prod_factorial`: unconditional finite product bound `(⨅ i, f i).normalCore.index ≤ ∏ i, (f i).index !`.
- `Subgroup.relIndex_normalCore_eq_one_or_two_of_index_three`, `AddSubgroup.relIndex_normalCore_eq_one_or_two_of_index_three`: for `H.index = 3`, `H.normalCore.relIndex H` is `1` or `2`.
- `Subgroup.normal_or_index_normalCore_eq_six_of_index_three`, `AddSubgroup.normal_or_index_normalCore_eq_six_of_index_three`: dichotomy between normality with core index `3` and non-normality with core index `6` when `H.index = 3`.
- `Subgroup.index_eq_three_iff_of_normal`, `AddSubgroup.index_eq_three_iff_of_normal`: a normal subgroup `H` has index `3` if and only if some `g` satisfies `g ^ 2 ∉ H` and `1, g, g⁻¹` cover all cosets of `H`.
- `Subgroup.dihedral_zero_relIndex_normalCore_sharpness_witness`: `[Nontrivial]` sharpness witness on `DihedralGroup 0` showing that `[H.FiniteIndex]` cannot be omitted in `Subgroup.relIndex_normalCore_dvd_factorial_pred` and `Subgroup.relIndex_normalCore_le_factorial_pred`.
- `AddSubgroup.int_index_three_normal_witness`: `[Nontrivial]` witness for the normal branch of the index-three dichotomy on `ℤ`.
- `Subgroup.perm_fin_three_index_three_nonnormal_witness`: `[Nontrivial]` witness for the non-normal branch of the index-three dichotomy on `Equiv.Perm (Fin 3)`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Gorenstein 2007, *Finite Groups*


### One-Endedness of Right-Angled Coxeter Groups and Non-Elementary Hyperbolic Witness

`PaperLib.GroupTheory.Index.OneEndedCoxeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Index/OneEndedCoxeter.lean) · 5 public theorems · 3 definitions · 578 lines

This module proves the combinatorial one-endedness criterion for right-angled Coxeter groups `Γ.RightAngledCoxeterGroup` (`W(Γ)`) over finite simple graphs `Γ`, establishes that `W(C₅)` is both one-ended and non-elementary word-hyperbolic via an exact isometric embedding of the three-ray star `Metric.ThreeRayStar`, and exhibits the sharpness counterexample `W(⊥ : Fin 2)` (the infinite dihedral group `D_∞`, which has `2` ends and is not one-ended).

**Main declarations**

- `SimpleGraph.davisOneSkeleton_eq_mulCayley`: exact identification of the Davis `1`-skeleton `Γ.davisOneSkeleton` with `SimpleGraph.mulCayley (Set.range Γ.racgSimple)`.
- `SimpleGraph.isOneEnded_rightAngledCoxeterGroup`: if `Γ` is a finite simple graph with no separating clique (`∀ S : Finset V, Γ.IsClique S → (Γ.induce Sᶜ).Connected`), then `Group.IsOneEnded Γ.RightAngledCoxeterGroup`.
- `SimpleGraph.isOneEnded_racg_cycleGraph_five`, `SimpleGraph.isNonElementaryWordHyperbolic_racg_cycleGraph_five`: concrete witness showing that `(SimpleGraph.cycleGraph 5).RightAngledCoxeterGroup` is both one-ended and non-elementary word-hyperbolic.
- `SimpleGraph.not_isOneEnded_racg_bot_fin_two`: unconditional sharpness counterexample showing that `(⊥ : SimpleGraph (Fin 2)).RightAngledCoxeterGroup` is not one-ended.

**Sources**: [Davis 2025](https://doi.org/10.1007/978-3-031-91303-7), *The Geometry and Topology of Coxeter Groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Meier & VanWyk 1995](https://doi.org/10.1112/plms/s3-71.2.263), *The Bieri-Neumann-Strebel Invariants for Graph Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Finite Generation and Cayley Quasi-Isometry of Finite-Index Subgroups

`PaperLib.GroupTheory.Index.SubgroupQuasiIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Index/SubgroupQuasiIsometry.lean) · 2 public theorems · 0 definitions · 139 lines

This module proves under standard Lean axioms that finite generation passes along finite-index subgroups (`Group.fg_iff_of_finiteIndex`) and that the inclusion `H.subtype : H → G` of any finite-index subgroup `H ≤ G` is a quasi-isometry between the Cayley word metrics induced by any finite symmetric generating sets (`Group.exists_isQuasiIsometry_subtype_cayleyWordMetric`).

**Main declarations**

- `Group.fg_iff_of_finiteIndex`: a finite-index subgroup `H ≤ G` is finitely generated if and only if `G` is finitely generated.
- `Group.exists_isQuasiIsometry_subtype_cayleyWordMetric`: the inclusion `H.subtype : H → G` of a finite-index subgroup is a quasi-isometry between the corresponding Cayley word metrics.

**Sources**: [Schreier 1927](https://doi.org/10.1007/bf02952517), *Die Untergruppen der freien Gruppen*; [Milnor 1968](https://doi.org/10.4310/jdg/1214501132), *A note on curvature and fundamental group*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; Lyndon & Schupp 1977, *Combinatorial Group Theory*


### Sykiotis's Finite-Index Rigidity Theorem, Virtually Free Multi-Ended Rigidity, and Sharpness

`PaperLib.GroupTheory.Index.SykiotisRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Index/SykiotisRigidity.lean) · 9 public theorems · 0 definitions · 441 lines

This module proves unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Upward finite-index inheritance and virtually free multi-ended rigidity**:
- `Group.IsFiniteIndexRigid.of_finiteIndex`: if $F \le G$ has finite index and $F$ is finite-index rigid, then $G$ is finite-index rigid;
- `Group.isFiniteIndexRigid_of_isVirtuallyFree_of_three_le_pairEndCount`: every virtually free group $G$ with $3 \le e(G, \{1\})$ is finite-index rigid (combining finite-index end invariance with Schreier's rank formula `FreeGroup.isFiniteIndexRigid_fin_iff`);
- `FreeGroup.sykiotis_baseCase_fin`: for every $d \ge 2$, `FreeGroup (Fin d)` jointly satisfies `Group.IsFinitelyPresented`, `3 ≤ Group.pairEndCount (FreeGroup (Fin d)) ⊥`, `Group.IsNonElementaryWordHyperbolic`, `¬ Group.IsOneEnded`, and `Group.IsFiniteIndexRigid`;
- `Group.sykiotis_sharpness_two_ends_int`, `Group.sykiotis_sharpness_one_ended_int_prod`, and `Group.sykiotis_sharpness_not_finitelyPresented_pi_int`: hypothesis-sharpness counterexamples showing that `3 ≤ Group.pairEndCount G ⊥` cannot be relaxed to $2$ ends (`Multiplicative ℤ`) or $1$ end (`Multiplicative (ℤ × ℤ)`), and that finite presentability cannot be dropped (`ℕ → Multiplicative ℤ`).
2. **Sykiotis's Finite-Index Rigidity Theorem and hyperbolic reduction**:
- `Group.isFiniteIndexRigid_of_three_le_pairEndCount`: every finitely presented group `G` in universe `u` with at least `3` ends (`3 ≤ Group.pairEndCount G ⊥`) is finite-index rigid, proved via positivity and finite-index multiplicativity of the first $L^2$-Betti number (`PaperLib.GroupTheory.Cohomology.firstL2Betti_pos_of_three_le_pairEndCount` and `PaperLib.GroupTheory.Cohomology.isFiniteIndexRigid_of_firstL2Betti_pos`);
- `Group.isFiniteIndexRigid_of_isNonElementaryWordHyperbolic_of_not_isOneEnded`: every multi-ended non-elementary word-hyperbolic group is finite-index rigid;
- `Group.isFiniteIndexRigid_of_oneEnded_hyperbolic_case`: reduction of finite-index rigidity for all non-elementary word-hyperbolic groups to the one-ended case.

**Main results**

- `Group.IsFiniteIndexRigid.of_finiteIndex`, `Group.isFiniteIndexRigid_of_isVirtuallyFree_of_three_le_pairEndCount`, `FreeGroup.sykiotis_baseCase_fin`, `Group.isFinitelyPresented_multiplicative_int_prod`, `Group.sykiotis_sharpness_two_ends_int`, `Group.sykiotis_sharpness_one_ended_int_prod`, `Group.sykiotis_sharpness_not_finitelyPresented_pi_int`.
- `Group.isFiniteIndexRigid_of_three_le_pairEndCount`, `Group.isFiniteIndexRigid_of_isNonElementaryWordHyperbolic_of_not_isOneEnded`, `Group.isFiniteIndexRigid_of_oneEnded_hyperbolic_case`.

**Sources**: [Stallings 1968](https://doi.org/10.2307/1970577), *On Torsion-Free Groups with Infinitely Many Ends*; [Dunwoody 1979](https://doi.org/10.1112/plms/s3-38.2.193), *Accessibility and Groups of Cohomological Dimension One*; [Dicks 1980](https://doi.org/10.1007/bfb0088143), *Groups acting on graphs*; [Chiswell 1976](https://doi.org/10.1007/bf01214269), *Euler characteristics of groups*; [Reznikov 1996](https://doi.org/10.1007/bf01445265), *Volumes of discrete groups and topological complexity of homology spheres*; [Schreier 1927](https://doi.org/10.1007/bf02952517), *Die Untergruppen der freien Gruppen*


