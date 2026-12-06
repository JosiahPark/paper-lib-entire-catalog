# Induction

Area `PaperLib.RepresentationTheory.Induction` of DeepMind's PaperLib: 11 modules, 511 public theorems, 129 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlockMatrix` | 27 | Block-Matrix Realization of Induced Representations |
| `Duality` | 75 | Contragredient Induction–Coinduction Duality and Linear Character Twists |
| `Gallagher` | 41 | Cyclic-Quotient Clifford Extension, Gallagher's Theorem, and the Index-Two Dichotomy |
| `GelfandPair` | 58 | Multiplicity-Free Induced Representations, Finite Gelfand Pairs, and Strong Gelfand Pairs |
| `MGroup` | 38 | Quotient Stability of $M$-Groups, Poincaré Primitivity Bounds, and Separation Witnesses |
| `Monomial` | 44 | Monomial Representations, Imprimitivity, Tower Transitivity, and Kernel Normal Cores |
| `PseudoMonomial/Basic` | 40 | Pseudo-Monomial Representations and Taketa--Isaacs Solvability |
| `PseudoMonomial/GroupClass` | 61 | Classes of Finite Groups, $\mathcal{F}$-Residuals, and $\pi$-Separable Groups |
| `PseudoMonomial/TaketaBound` | 25 | Character Degree Sets, Taketa's Derived-Length Bound, and Extraspecial Extensions |
| `QuasiPrimitive` | 68 | Quasi-Primitive Representations, Character Primitivity, and Vanishing-Off Subgroups |
| `RelativeProjectivity` | 34 | Relative Trace Maps, Relative Projectivity, and Higman's Criterion |

### Block-Matrix Realization of Induced Representations

`PaperLib.RepresentationTheory.Induction.BlockMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Induction/BlockMatrix.lean) · 27 public theorems · 11 definitions · 732 lines

This module develops the concrete block-matrix realization of an induced representation of a group `G` from a subgroup `H ≤ G` relative to a right-coset transversal `S : ι → G`, proves its trace and characteristic-polynomial invariance laws, and establishes a Schur-complement determinant formula for block-cyclic shift matrices. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Representation.IsRightCosetTransversal`: predicate asserting that `S : ι → G` indexes a complete set of right-coset representatives for `H` in `G` (equivalently, `i ↦ (S i)⁻¹ H` is bijective onto `G ⧸ H`).
- `Representation.IsRightCosetTransversal.equivQuotient`: the canonical equivalence `ι ≃ G ⧸ H` induced by a right-coset transversal.
- `Representation.zeroExtMatrix`: zero-extension of a matrix monoid homomorphism `A : H →* Matrix d d k` from `H` to `G`.
- `Representation.blockIndMatrix`: the `(ι × d) × (ι × d)` block-induced matrix with `(i, j)` block `zeroExtMatrix H A (S i * σ * (S j)⁻¹)`.
- `Representation.blockIndMatrixHom`: the monoid homomorphism `G →* Matrix (ι × d) (ι × d) k` afforded by `blockIndMatrix`.
- `Representation.blockIndRep`: the linear representation `Representation k G (ι × d → k)` afforded by `blockIndMatrixHom`.
- `Representation.blockCycleMatrix`: the block-cyclic shift matrix of length `l` with wrap-around block `M`.

**Main results**

- `Representation.isRightCosetTransversal_iff`, `Representation.IsRightCosetTransversal.existsUnique`, `Representation.IsRightCosetTransversal.eq_of_mul_inv_mem`, `Representation.IsRightCosetTransversal.comp_equiv`, `Representation.exists_rightCosetTransversal`: coset uniqueness characterization, equivalence reindexing, and existence of right-coset transversals for every subgroup.
- `Representation.blockIndMatrix_one`, `Representation.blockIndMatrix_mul`: identity and multiplicativity laws for the block-induced matrix construction.
- `Representation.trace_blockIndMatrix`, `Representation.blockIndRep_character`: identification of the trace of `blockIndMatrix H S A σ` (and character of `blockIndRep`) with `Subgroup.indClassFun H (fun h ↦ Matrix.trace (A h)) σ`.
- `Representation.det_one_sub_smul_blockIndMatrix_conj`, `Representation.det_one_sub_smul_blockIndMatrix_transversal`: conjugacy and transversal invariance of `det (1 - t • blockIndMatrix H S A σ)`.
- `Representation.det_one_sub_smul_blockCycleMatrix`: Schur-complement determinant formula `det (1 - t • blockCycleMatrix l M) = det (1 - t ^ l • M)` for `0 < l`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Contragredient Induction–Coinduction Duality and Linear Character Twists

`PaperLib.RepresentationTheory.Induction.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Induction/Duality.lean) · 75 public theorems · 29 definitions · 1,003 lines

This module develops universal contragredient duality between induced and coinduced group representations, self-duality predicates and their finite-index induction permanence in `Rep` and `FDRep`, categorical linear-character twists and their commutation with induction and class-function induction, and concrete separation witnesses over `ℂ` on the cyclic group of order `3`.

**Main declarations**

- `Representation.dualIndEquivCoindDual`: universal `H`-equivariant `k`-linear equivalence `(ρ.ind φ).dual.Equiv (ρ.dual.coind φ)` for an arbitrary group homomorphism `φ : G →* H` over a commutative ring `k`.
- `Rep.dualIndIsoCoindDual` and `Rep.dualIndIsoCoindDual_naturality`: bundled isomorphism `(Rep.ind φ A).dual ≅ Rep.coind φ A.dual` in `Rep k H`, natural in `A`.
- `Rep.IsSelfDual` and `FDRep.IsSelfDual`: contragredient self-duality predicates on `Rep k G` and `FDRep k G`, bridged in `FDRep k G` to both rigid duals `ᘁV` and `Vᘁ` via `FDRep.leftDualIsoOfDual` and `FDRep.rightDualIsoOfDual`.
- `Rep.dualIndIsoIndDual`, `Rep.IsSelfDual.ind`, `FDRep.dualIndFDRepIso`, and `FDRep.IsSelfDual.indFDRep`: finite-index commutation `(Ind_S^G A)^∨ ≅ Ind_S^G(A^∨)` and preservation of self-duality under induction from a finite-index subgroup `S ≤ G`.
- `Rep.charTwist`, `Rep.charTwistMap`, `FDRep.charTwist`, and `FDRep.charTwistMap`: categorical lifts of `Representation.charTwist` to `Rep k G` and `FDRep k G` with dimension, character, simplicity, and restriction `@[simp]` APIs.
- `Representation.indCharTwistEquiv`, `Rep.indCharTwistIso`, and `FDRep.indFDRepCharTwistIso`: explicit commutation of induction with twisting by a multiplicative linear character.
- `Subgroup.indClassFun_charTwist`: class-function twist identity `Subgroup.indClassFun S (fun s ↦ (χ s : k) * f s) g = (χ g : k) * Subgroup.indClassFun S f g`.
- `FDRep.isSelfDual_trivial`, `FDRep.not_isSelfDual_ofLinearCharacter_zmodThree`, `FDRep.exists_nontrivial_isSelfDual`, and `FDRep.exists_nontrivial_not_isSelfDual`: nontrivial positive and negative witnesses separating `FDRep.IsSelfDual` (and `Rep.IsSelfDual`) over `ℂ` on `Multiplicative (ZMod 3)`.

**Sources**: [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### Cyclic-Quotient Clifford Extension, Gallagher's Theorem, and the Index-Two Dichotomy

`PaperLib.RepresentationTheory.Induction.Gallagher` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Induction/Gallagher.lean) · 41 public theorems · 16 definitions · 1,488 lines

Building on `TauCeti.RepresentationTheory.Induction.Clifford`, `TauCeti.RepresentationTheory.Induction.FiniteDimensional.Projection`, and `PaperLib.RepresentationTheory.ProjectiveRepresentation.Abelian`, this module develops:

1. **Cyclic-quotient Clifford extension**: over an algebraically closed field `k`, every `TauCeti.FactorSet` on a finite cyclic group has trivial cohomology class, so `cliffordObstruction A hScalar = 0` whenever `inertia A ⧸ N` is finite cyclic, and `A` extends to an ordinary representation of `inertia A`.
2. **Inflation, the projection formula, and Gallagher's theorem**: for `N ⊴ G`, inflation `TauCeti.inflFDRep N U` pulls representations of `G ⧸ N` back to `G`. Whenever `B : FDRep k G` extends a simple `A : FDRep k N` over an algebraically closed field `k`, the trivial-cocycle specialization of `TauCeti.RepresentationTheory.Induction.Clifford.ProjectiveCorrespondence` establishes Gallagher's bijection, multiplicity formula, projection formula, and character decomposition over `Irr(G ⧸ N)`.
3. **Index-two normal subgroup dichotomy**: for `N ≤ G` of index `2` (without assuming `G` finite), `TauCeti.indexTwoSignChar k N hindex : G →* kˣ` cuts out `N` when `2 ≠ 0` in `k`, and every simple `A : FDRep k N` satisfies either `inertia A = ⊤` (splitting into two non-isomorphic simple extensions `B₁`, `B₂ ≅ charTwist χ B₁` with `indFDRep A ≅ B₁ ⊞ B₂`) or `inertia A = N` (with `indFDRep A` simple, restricting to `A ⊞ conjNormalFDRep s⁻¹ A`, and unique over `A`).
4. **Domain-authentic witnesses on `A₃ ◁ S₃`**: concrete realizations of both branches over `ℂ` on `alternatingGroup (Fin 3) ◁ Equiv.Perm (Fin 3)`.

**Main declarations**

- `TauCeti.FactorSet.cohomologyClass_eq_zero_of_isCyclic`, `TauCeti.cliffordObstruction_eq_zero_of_isCyclic_quotient`, `TauCeti.exists_extension_of_isCyclic_quotient`, `TauCeti.exists_extension_of_simple_of_isCyclic_quotient`, `TauCeti.exists_fdRep_extension_of_isCyclic_quotient`, `TauCeti.exists_extension_to_top_of_isCyclic_quotient`.
- `TauCeti.inflFDRep`, `TauCeti.inflFDRep_def`, `TauCeti.inflFDRep_ρ_apply`, `TauCeti.character_inflFDRep`, `TauCeti.finrank_inflFDRep`, `TauCeti.inflFDRepIso`, `TauCeti.simple_inflFDRep_iff`.
- `TauCeti.gallagher_simple_tensor_infl_iff`, `TauCeti.gallagher_simple_tensor_infl`, `TauCeti.gallagher_nonempty_iso_tensor_infl_iff`, `TauCeti.gallagher_liesOver_tensor_infl`, `TauCeti.gallagher_exists_simple_iso_tensor_infl`, `TauCeti.gallagher_liesOver_iff`, `TauCeti.gallagher_finrank_hom_indFDRep`.
- `TauCeti.indFDRepResFDRepIso`, `TauCeti.character_indFDRep_resFDRep`, `TauCeti.character_indFDRep_trivial_of_normal`, `TauCeti.gallagher_character_indFDRep`.
- `TauCeti.indexTwoSignChar`, `TauCeti.indexTwoSignChar_def`, `TauCeti.indexTwoSignChar_of_mem`, `TauCeti.indexTwoSignChar_of_notMem`, `TauCeti.indexTwoSignChar_mul_self`, `TauCeti.indexTwoSignChar_comp_subtype`, `TauCeti.ker_indexTwoSignChar`, `TauCeti.indexTwoSignChar_ne_one`, `TauCeti.eq_one_or_eq_indexTwoSignChar_of_le_ker`.
- `TauCeti.inertia_eq_top_or_eq_self_of_index_two`, `TauCeti.character_indFDRep_resFDRep_of_index_two`, `TauCeti.indFDRep_resFDRep_iso_biprod_charTwist_of_index_two`, `TauCeti.not_nonempty_iso_charTwist_indexTwoSignChar`, `TauCeti.liesOver_iff_of_extension_of_index_two`, `TauCeti.index_two_invariant_dichotomy`, `TauCeti.resFDRep_indFDRep_iso_biprod_conjNormal_of_index_two`, `TauCeti.simple_indFDRep_of_inertia_eq_self_of_index_two`, `TauCeti.liesOver_iff_nonempty_iso_indFDRep_of_index_two`, `TauCeti.index_two_dichotomy`.
- `TauCeti.s3_trivial_index_two_invariant_witness`, `TauCeti.s3_order_three_index_two_noninvariant_witness`.

**Sources**: [Gallagher 1962](https://doi.org/10.1017/s0027763000023849), *Group Characters and Normal Hall Subgroups*; [Clifford 1937](https://doi.org/10.2307/1968599), *Representations Induced in an Invariant Subgroup*; [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Multiplicity-Free Induced Representations, Finite Gelfand Pairs, and Strong Gelfand Pairs

`PaperLib.RepresentationTheory.Induction.GelfandPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Induction/GelfandPair.lean) · 58 public theorems · 8 definitions · 1,068 lines

Multiplicity-free finite-dimensional representations, field-parametric Gelfand and strong Gelfand subgroups, complex finite-group Gelfand and strong Gelfand pairs, character-pairing and Hermitian inner-product equivalences, Barton–Humphries upward subgroup monotonicity, abelian rigidity, and the classification of strong Gelfand pairs for index-two subgroups inverted by conjugation.

**Main declarations**

- `FDRep.IsMultiplicityFree`, `FDRep.isMultiplicityFree_of_finrank_le_one`, `FDRep.isMultiplicityFree_of_simple`, `FDRep.isMultiplicityFree_biprod_ofLinearCharacter_iff`.
- `FDRep.IsGelfandSubgroup`, `FDRep.IsStrongGelfandSubgroup`, `FDRep.isGelfandSubgroup_iff_finrank_invariants`, `FDRep.isStrongGelfandSubgroup_iff_resFDRep`, `FDRep.IsGelfandSubgroup.mono`, `FDRep.IsStrongGelfandSubgroup.mono`, `FDRep.isStrongGelfandSubgroup_of_isMulCommutative`.
- `Subgroup.IsGelfandPair`, `Subgroup.IsStrongGelfandPair`, `Subgroup.IsStrongGelfandSubgroup`, `Subgroup.isStrongGelfandPair_iff_characterPairing`, `Subgroup.isStrongGelfandPair_iff_innerProduct_le_one`, `Subgroup.isGelfandPair_iff_characterPairing`, `Subgroup.isGelfandPair_iff_innerProduct_le_one`, `Subgroup.IsStrongGelfandPair.mono`, `Subgroup.IsGelfandPair.mono`, `MulEquiv.isStrongGelfandPair_map_iff`, `MulEquiv.isGelfandPair_map_iff`, `Subgroup.isStrongGelfandPair_of_isMulCommutative`, `Subgroup.isGelfandPair_bot_iff_isMulCommutative`, `Subgroup.isStrongGelfandPair_bot_iff_isMulCommutative`.
- `Subgroup.isStrongGelfandPair_of_not_le_of_index_two_conj_eq_inv`, `Subgroup.isStrongGelfandPair_iff_of_le_of_index_two_conj_eq_inv`, `Subgroup.isStrongGelfandPair_iff_of_le_cyclic_of_index_two_conj_eq_inv`, `Subgroup.isStrongGelfandPair_perm_fin_three_alternating`, `Subgroup.isStrongGelfandPair_perm_fin_three_swap`, `Subgroup.not_isGelfandPair_perm_fin_three_bot`.

**Sources**: [Ceccherini-Silberstein, Scarabotti & Tolli 2008](https://doi.org/10.1017/cbo9780511619823), *Harmonic Analysis on Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*


### Quotient Stability of $M$-Groups, Poincaré Primitivity Bounds, and Separation Witnesses

`PaperLib.RepresentationTheory.Induction.MGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Induction/MGroup.lean) · 38 public theorems · 13 definitions · 957 lines

This module establishes group-isomorphism invariance and Dornhoff–Isaacs quotient stability of $M$-groups over arbitrary fields, the universe-polymorphic Taketa–Dade–Isaacs theorem for finite nilpotent groups, Poincaré's factorial primitivity bound `(Module.finrank k W).factorial < Nat.card G` for simple modules of finite simple groups, and concrete positive and negative separation witnesses on `DihedralGroup 4`, `alternatingGroup (Fin 5)`, and `Multiplicative (ZMod 3)` over $\mathbb{C}$ and $\mathbb{R}$.

**Main declarations**

- `FDRep.IsMGroup.of_mulEquiv` and `FDRep.isMGroup_congr`: invariance of the $M$-group property across group isomorphisms `G ≃* G'` across arbitrary universes.
- `FDRep.actionResQuotientMkIndFDRepIso` and `FDRep.IsMGroup.quotient`: inflation of induced and monomial representations along quotient projections and the Dornhoff–Isaacs theorem that every quotient `G ⧸ N` of an $M$-group over an arbitrary field `k` is an $M$-group over `k`.
- `FDRep.isMGroup_of_isNilpotent`: Taketa–Dade–Isaacs theorem that finite nilpotent groups are $M$-groups over algebraically closed fields of characteristic zero, across arbitrary universes.
- `FDRep.isPrimitiveRep_of_isSimpleGroup_of_factorial_lt_card`: Poincaré factorial primitivity criterion `(Module.finrank k W).factorial < Nat.card G` for simple modules of finite simple groups, implying non-monomiality and `¬ FDRep.IsMGroup k G` whenever `1 < Module.finrank k W`.
- `FDRep.dihedralFourTwoDimRep`, `FDRep.altFiveAugmentationRep`, and `FDRep.zmodThreeRealRotRep`: domain-authentic separation witnesses on `DihedralGroup 4` over `ℂ`, `alternatingGroup (Fin 5)` over `ℂ` (and any field of characteristic `≠ 5`), and `Multiplicative (ZMod 3)` over `ℝ`.

**Sources**: [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; Gorenstein 2007, *Finite Groups*


### Monomial Representations, Imprimitivity, Tower Transitivity, and Kernel Normal Cores

`PaperLib.RepresentationTheory.Induction.Monomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Induction/Monomial.lean) · 44 public theorems · 12 definitions · 654 lines

This module develops the foundational predicates of induced, imprimitive, primitive, and monomial finite-dimensional representations of groups over arbitrary fields, together with the $M$-group predicate, universe-polymorphic tower transitivity of finite-dimensional subgroup induction, and the exact normal core formula for kernels of induced representations.

**Main declarations**

- `FDRep.IsInducedFrom`: predicate that `W : FDRep k G` is isomorphic to `TauCeti.indFDRep A` for some finite-index subgroup `H ≤ G` and `A : FDRep k H`.
- `FDRep.IsImprimitive` and `FDRep.IsPrimitiveRep`: imprimitivity (induction from a proper subgroup `H ≠ ⊤`) and primitivity (`Simple W ∧ ¬ W.IsImprimitive`) in `FDRep k G`.
- `FDRep.IsMonomial` and `FDRep.IsMGroup`: monomiality (induction of `FDRep.ofLinearCharacter χ` from a finite-index subgroup) and the $M$-group property that every simple `W : FDRep k G` is monomial.
- `FDRep.indFDRepSubgroupOfIso` and `FDRep.IsMonomial.indFDRep`: tower transitivity of `TauCeti.indFDRep` along `K ≤ H ≤ G` across arbitrary universes, and closure of induced and monomial representations under finite-index induction.
- `Representation.ker_ind_eq_normalCore_map_ker` and `FDRep.ker_indFDRep_eq_normalCore`: exact normal core formula $\ker(\mathrm{Ind}_H^G(\rho)) = \mathrm{Core}_G(\ker(\rho))$ for nontrivial representations without finiteness assumptions on `G` or `H`.

**Sources**: [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Pseudo-Monomial Representations and Taketa--Isaacs Solvability

`PaperLib.RepresentationTheory.Induction.PseudoMonomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Induction/PseudoMonomial/Basic.lean) · 40 public theorems · 7 definitions · 1,031 lines

This module develops characteristic-free semisimple Clifford retractions and normal-constituent conjugacy, inducing degree sets $D_k(W)$, pseudo-monomial representations and pseudo-$M$-groups, prime-power degree monomiality, Isaacs' group-class induction theorem, Taketa's $M$-group solvability theorem, and Isaacs' solvability theorem for finite pseudo-$M$-groups over algebraically closed fields of characteristic zero.

**Main declarations**

- `PaperLib.FDRep.exists_retraction_of_ne_zero`, `PaperLib.FDRep.liesOver_of_hom_res_ne_zero`, `PaperLib.FDRep.exists_conjNormal_iso_of_liesOver`: characteristic-free semisimple Clifford retractions, sections, and $G$-conjugacy / dimension equality of simple normal-subgroup constituents.
- `PaperLib.FDRep.inducingDegrees`, `PaperLib.FDRep.IsPseudoMonomial`, `PaperLib.FDRep.IsPseudoMGroup`, `PaperLib.RepresentationTheory.characterInducingDegrees`: inducing degree sets, pseudo-monomial representations and characters, pseudo-$M$-groups, isomorphism invariance, and characteristic-zero character equivalence.
- `PaperLib.FDRep.IsPseudoMonomial.isMonomial_of_prime_pow`, `PaperLib.RepresentationTheory.exists_monomial_of_prime_pow_of_gcd_characterInducingDegrees`: monomiality of prime-power-degree pseudo-monomial representations and ordinary characters.
- `PaperLib.FDRep.mem_isGroupClass_of_forall_simple_induced`, `PaperLib.FDRep.IsMGroup.isSolvable`, `PaperLib.FDRep.IsPseudoMGroup.isSolvable`: Isaacs' group-class induction theorem, Taketa's theorem, and solvability of finite pseudo-$M$-groups, with `DihedralGroup 4` and `alternatingGroup (Fin 5)` witnesses.

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Dornhoff 1967](https://doi.org/10.1007/bf01109806), *M-groups and 2-groups*


### Classes of Finite Groups, $\mathcal{F}$-Residuals, and $\pi$-Separable Groups

`PaperLib.RepresentationTheory.Induction.PseudoMonomial.GroupClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Induction/PseudoMonomial/GroupClass.lean) · 61 public theorems · 6 definitions · 974 lines

This module develops subgroup- and extension-closed classes of finite groups, the unique minimal normal $\mathcal{F}$-residual $G^{\mathcal{F}}$ and its idempotence $(G^{\mathcal{F}})^{\mathcal{F}} = G^{\mathcal{F}}$, bridges to `TauCeti.FiniteGroupClass` and `formationResidual` (`PaperLib.GroupTheory.Formation.Defs`), and $\pi$-separable and $\pi'$-solvable finite groups.

**Main declarations**

- `PaperLib.Group.IsGroupClassAxioms`, `PaperLib.Group.isGroupClassAxioms_empty`, `PaperLib.Group.not_exists_normal_quotient_empty`: three-condition closure predicate without nonemptiness and the empty-class counterexample.
- `PaperLib.Group.IsGroupClass`, `PaperLib.Group.isGroupClass_of_groupClass`, `PaperLib.Group.isGroupClass_isSolvable`, `PaperLib.Group.isGroupClass_isPiGroup`, `PaperLib.Group.isGroupClass_isPGroup`, `PaperLib.Group.isGroupClass_of_finiteGroupClass`: finite group classes containing the trivial group and closed under isomorphisms, subgroups, and extensions, with bridges from ambient `GroupClass` and `TauCeti.FiniteGroupClass`.
- `PaperLib.Subgroup.classResidual`, `PaperLib.Subgroup.classResidual_groupClass_eq_formationResidual`, `PaperLib.Subgroup.classResidual_mem`, `PaperLib.Subgroup.eq_classResidual_iff`, `PaperLib.Subgroup.existsUnique_classResidual`, `PaperLib.Subgroup.classResidual_idem`, `PaperLib.Subgroup.commutator_solvableResidual_eq_top`: the unique minimal normal $\mathcal{F}$-residual $G^{\mathcal{F}}$, agreement with `formationResidual` on finite groups, characteristicity, idempotence, and perfectness of the solvable residual.
- `PaperLib.Group.IsPiSeparable`, `PaperLib.Group.IsPiSeparable.piCore_ne_bot_or_piCore_compl_ne_bot`, `PaperLib.Group.IsPiPrimeSolvable`: $\pi$-separable groups, nontrivial core dichotomy $O_\pi(G) \ne \bot \lor O_{\pi'}(G) \ne \bot$, and $\pi'$-solvable groups.

**Sources**: [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Character Degree Sets, Taketa's Derived-Length Bound, and Extraspecial Extensions

`PaperLib.RepresentationTheory.Induction.PseudoMonomial.TaketaBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Induction/PseudoMonomial/TaketaBound.lean) · 25 public theorems · 1 definitions · 994 lines

This module defines the set `PaperLib.RepresentationTheory.characterDegrees k G` of dimensions of finite-dimensional irreducible `k`-linear representations of a group `G`, establishes its basic functorial and character-theoretic properties, proves Taketa's derived-length bound `Group.derivedLength G ≤ (PaperLib.RepresentationTheory.characterDegrees K G).ncard` for finite $M$-groups (and hence finite nilpotent groups) over algebraically closed fields of characteristic zero, determines the character degree sets of groups of order $p^6$ and of extraspecial $p$-groups of order $p^{2n+1}$, and classifies the character degrees of finite central-fixing cyclic extensions of extraspecial $p$-groups via Itô's theorem, Clifford inertia invariance, vanishing cyclic Schur multipliers, and Gallagher's theorem.

**Main declarations**

- `PaperLib.RepresentationTheory.characterDegrees`, `PaperLib.RepresentationTheory.characterDegrees_def`, `PaperLib.RepresentationTheory.mem_characterDegrees_iff`, `PaperLib.RepresentationTheory.mem_characterDegrees_iff_exists_simple_fdRep`, `PaperLib.RepresentationTheory.mem_characterDegrees_iff_exists_irreducibleCharacters`, `PaperLib.RepresentationTheory.range_characterDegree_eq_characterDegrees`: the character degree set $\mathrm{cd}_k(G)$ and its equivalences with simple `FDRep` dimensions, ordinary irreducible characters, and character-table degrees.
- `PaperLib.RepresentationTheory.one_mem_characterDegrees`, `PaperLib.RepresentationTheory.nonempty_characterDegrees`, `PaperLib.RepresentationTheory.pos_of_mem_characterDegrees`, `PaperLib.RepresentationTheory.dvd_card_of_mem_characterDegrees`, `PaperLib.RepresentationTheory.finite_characterDegrees`, `PaperLib.RepresentationTheory.characterDegrees_congr`, `PaperLib.RepresentationTheory.characterDegrees_quotient_subset`, `PaperLib.RepresentationTheory.characterDegrees_eq_singleton_one_iff_isMulCommutative`: positivity, divisibility, finiteness, isomorphism invariance, quotient inclusion, and abelian characterization of $\mathrm{cd}_k(G)$.
- `PaperLib.FDRep.IsMGroup.derivedLength_le_ncard_characterDegrees`, `PaperLib.Group.derivedLength_le_ncard_characterDegrees_of_isNilpotent`: Taketa's derived-length bound for finite $M$-groups and finite nilpotent groups.
- `PaperLib.RepresentationTheory.characterDegrees_subset_of_card_eq_prime_pow_six`, and PaperLib.RepresentationTheory.characterDegrees_eq_of_card_eq_prime_pow_six_of_derivedLength_eq_three giving character degree bounds and exact evaluation for groups of order $p^6$.
- `PaperLib.IsExtraspecialPGroup.character_apply_eq_zero_of_notMem_center`, `PaperLib.IsExtraspecialPGroup.finrank_eq_prime_pow_of_not_center_le_ker`, `PaperLib.IsExtraspecialPGroup.characterDegrees_eq`: character vanishing off the center, degree $p^n$ of nonlinear simple representations, and $\mathrm{cd}_K(G) = \{1, p^n\}$ for extraspecial $p$-groups of order $p^{2n+1}$.
- `PaperLib.IsExtraspecialPGroup.characterDegrees_subset_of_normal_isCyclic_quotient`, `PaperLib.IsExtraspecialPGroup.characterDegrees_eq_of_index_eq_prime_of_derivedLength_eq_three`, `PaperLib.IsExtraspecialPGroup.characterDegrees_eq_of_index_eq_nine_of_derivedLength_eq_three`: character degrees of central-fixing cyclic extensions of extraspecial $p$-groups and derived-length-$3$ specializations.
- `PaperLib.RepresentationTheory.derivedLength_dihedralGroup_four_eq_ncard_characterDegrees`, and `PaperLib.RepresentationTheory.derivedLength_heisenberg_prod_dihedralFour_lt_ncard_characterDegrees` giving domain-authentic equality and strict-inequality witnesses for Taketa's bound on `DihedralGroup 4` and `TauCeti.HeisenbergGroup (ZMod 3) × DihedralGroup 4`.

**Sources**: [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Dornhoff 1967](https://doi.org/10.1007/bf01109806), *M-groups and 2-groups*; [Dade 1973](https://doi.org/10.1007/bf01177871), *Normal subgroups of M-groups need not be M-groups*; [Isaacs 1981](https://doi.org/10.1007/bf01214205), *Primitive characters, normal subgroups, and M-groups*


### Quasi-Primitive Representations, Character Primitivity, and Vanishing-Off Subgroups

`PaperLib.RepresentationTheory.Induction.QuasiPrimitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Induction/QuasiPrimitive.lean) · 68 public theorems · 23 definitions · 1,494 lines

Homogeneous (nontrivial, completely reducible, isotypic) and quasi-primitive representations in `FDRep k G`, their full-inertia characterization and Isaacs's Corollary 6.12 (`IsPrimitiveRep` ⇒ `IsQuasiPrimitiveRep`), enumeration-free irreducible constituents, conjugation invariance, primitive, quasi-primitive (`0 < e`), and monomial characters across arbitrary universes, cyclic-quotient extensions (Isaacs's Corollary 11.22), vanishing-off subgroups `PaperLib.RepresentationTheory.vanishingOffSubgroup` (Isaacs, Definition 12.23), and separation witnesses on `Equiv.Perm (Fin 3)` over `ZMod 3`, `alternatingGroup (Fin 5)` over `ℂ`, and `DihedralGroup 4` over `ℂ`. All results use standard Lean axioms.

**Main definitions and results**

- `PaperLib.FDRep.IsHomogeneous`, `PaperLib.FDRep.isHomogeneous_iff_isIsotypic`, `PaperLib.FDRep.isHomogeneous_iff_exists_directSum`: nontrivial completely reducible isotypic representations and their `IsIsotypic` and finite positive direct-sum characterizations.
- `PaperLib.FDRep.IsQuasiPrimitiveRep`, `PaperLib.FDRep.isQuasiPrimitiveRep_iff_forall_inertia_eq_top`, `PaperLib.FDRep.IsPrimitiveRep.isQuasiPrimitiveRep`: quasi-primitive representations, full-inertia characterization, and Isaacs's Corollary 6.12 (module form).
- `PaperLib.RepresentationTheory.IsIrreducibleConstituent`, `IsConjInvariant`, `IsPrimitiveCharacter`, `primitiveCharacters`, `IsQuasiPrimitiveCharacter`, `quasiPrimitiveCharacters`, `IsMonomialCharacter`, `monomialCharacters`: enumeration-free character predicates, sets, module bridges, Isaacs's Corollaries 6.12 and 11.22.
- `PaperLib.RepresentationTheory.IsVanishingOffElement`, `vanishingOffSubgroup`, `vanishingOffSubgroup_le_iff`, `vanishingOffSubgroup_normal_of_mem_irreducibleCharacters`.
- `PaperLib.FDRep.permThreeSignChar`, `PaperLib.FDRep.not_isHomogeneous_permThreeModThreeAugmentation`, `PaperLib.FDRep.not_isQuasiPrimitiveRep_dihedralFourTwoDimRep`, and `A₅` / `D₄` character separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Full-inertia characterization of homogeneous normal restrictions and quasi-primitivity, Isaacs Corollaries 6.12 and 11.22, character-module bridges, vanishing-off subgroup minimality/normality, and A_5 / D_4 separation witnesses. (13 declarations; Isaacs 2006; Gorenstein 2007)

**Sources**: [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*; Gorenstein 2007, *Finite Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Relative Trace Maps, Relative Projectivity, and Higman's Criterion

`PaperLib.RepresentationTheory.Induction.RelativeProjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Induction/RelativeProjectivity.lean) · 34 public theorems · 3 definitions · 745 lines

This module develops Higman's theory of relative trace maps and relatively projective representations for a subgroup `H ≤ G` over a commutative ring `k` in `Rep k G`:

- For a finite-index subgroup `H ≤ G`, the relative trace map `Rep.relTrace H` sends any `H`-equivariant morphism `φ : Rep.res H.subtype M ⟶ Rep.res H.subtype N` to the `G`-equivariant morphism `m ↦ ∑ q : G ⧸ H, N.ρ q.out (φ.hom (M.ρ (q.out : G)⁻¹ m))`, independent of the choice of left transversal (`Rep.relTrace_eq_sum_of_bijective`), `Hom_G`-bimodule linear (`Rep.relTrace_res_comp`, `Rep.relTrace_comp_res`), equal to `H.index • h` on restrictions of `G`-morphisms (`Rep.relTrace_res`, `Rep.relTrace_id`), and transitive along finite-index subgroup towers `K ≤ H ≤ G` (`Rep.relTrace_relTrace`).
- For an arbitrary subgroup `H ≤ G` (with no finiteness hypothesis), `Rep.IsRelProjective H M` asserts that the induction-restriction counit `(Rep.indResAdjunction k H.subtype).counit.app M` splits in `Rep k G`. Part (A) of Higman's criterion (`Rep.isRelProjective_tfae_of_subgroup`) proves the equivalence of counit splitting, being a retract of an induced representation `Rep.ind H.subtype A`, and the `H`-split lifting property.
- When `[H.FiniteIndex]`, Part (B) of Higman's criterion (`Rep.isRelProjective_tfae`) extends these equivalences to retraction of the restriction-coinduction unit `(Rep.resCoindAdjunction k H.subtype).unit.app M` and Higman's trace identity `∃ φ, Rep.relTrace H φ = 𝟙 M`.
- Structural closure laws (`Rep.isRelProjective_top`, `Rep.isRelProjective_ind`, `Rep.IsRelProjective.mono`, `Rep.IsRelProjective.of_retract`, `Rep.IsRelProjective.of_iso`, `Rep.isRelProjective_congr`, `Rep.IsRelProjective.biprod`), the invertible-index relative Maschke principle (`Rep.isRelProjective_of_isUnit_index`), Sylow `p`-subgroup relative projectivity over fields of characteristic `p` (`Rep.isRelProjective_sylow`), and nontrivial modular separation witnesses over `ZMod 2` (`Rep.isRelProjective_bot_leftRegular_zmod_two`, `Rep.not_isRelProjective_bot_trivial_zmod_two`).

**Main declarations**

- `Rep.relTrace`, `Rep.relTrace_eq_sum_of_bijective`, `Rep.relTrace_eq_sum_rightRel`, `Rep.relTrace_res_comp`, `Rep.relTrace_comp_res`, `Rep.relTrace_res`, `Rep.relTrace_id`, `Rep.resSubgroupOf`, `Rep.relTrace_relTrace`: relative trace map on equivariant homomorphisms, transversal independence, `Hom_G`-bimodule laws, index scaling on `G`-morphisms, and tower transitivity.
- `Rep.IsRelProjective`, `Rep.isRelProjective_iff_exists_retract_ind`, `Rep.isRelProjective_iff_forall_lifting`, `Rep.isRelProjective_tfae_of_subgroup`: relative `H`-projectivity and Part (A) of Higman's criterion for arbitrary subgroups.
- `Rep.isRelProjective_iff_exists_retraction_coind`, `Rep.isRelProjective_iff_exists_relTrace_eq_id`, `Rep.isRelProjective_tfae`: Part (B) of Higman's criterion for finite-index subgroups via coinduction unit splitting and relative trace identities.
- `Rep.isRelProjective_top`, `Rep.isRelProjective_ind`, `Rep.IsRelProjective.mono`, `Rep.IsRelProjective.of_retract`, `Rep.IsRelProjective.of_iso`, `Rep.isRelProjective_congr`, `Rep.IsRelProjective.biprod`, `Rep.isRelProjective_of_isUnit_index`, `Rep.isRelProjective_sylow`: closure properties, relative Maschke theorem, and Sylow `p`-projectivity.
- `Rep.isRelProjective_bot_leftRegular_zmod_two`, `Rep.exists_nontrivial_isRelProjective_bot`, `Rep.not_isRelProjective_bot_trivial_zmod_two`, `Rep.exists_nontrivial_not_isRelProjective_bot`: nontrivial positive and negative modular separation witnesses at `H = ⊥`.

**Sources**: [Higman 1954](https://doi.org/10.1215/s0012-7094-54-02137-7), *Modules with a group of operators*; [Higman 1955](https://doi.org/10.4153/cjm-1955-052-4), *Induced and Produced Modules*; [Green 1958](https://doi.org/10.1007/bf01558601), *On the indecomposable representations of a finite group*; [Thompson 1967](https://doi.org/10.1016/0021-8693(67)90009-9), *Vertices and sources*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*


