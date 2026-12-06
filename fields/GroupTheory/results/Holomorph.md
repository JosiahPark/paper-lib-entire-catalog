# Holomorph

Area `PaperLib.GroupTheory.Holomorph` of DeepMind's PaperLib: 11 modules, 552 public theorems, 94 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineShift` | 52 | Holomorph Affine Transformations and Shift Cocycles |
| `Basic` | 58 | The Group Holomorph |
| `BorsInvariant` | 82 | Holomorph Element Orders and Bors Invariants |
| `BorsSimplePower` | 8 | Nonabelian Simple-Power Bors Bounds and Characteristically Simple Reductions |
| `ByottTranslation` | 47 | Bijective Crossed Homomorphisms, Regular Embeddings, and Byott's Translation |
| `ConjugationAction` | 14 | Conjugation Action of the Holomorph on Translations |
| `GammaBiSkew` | 16 | Relative Commutators, Bi-Skew Braces, and Normal Regular Subgroups |
| `GammaFunction` | 103 | Gamma Functions, Induced Circle Groups, and Skew Right Braces |
| `GammaNormalization` | 36 | Conjugation Orbits of Gamma Functions and Odd Prime-Power Circle Groups |
| `RegularSubgroup` | 54 | Regular Subgroups of the Group Holomorph |
| `RightHolomorph` | 82 | Regular Permutation Subgroups and the Right Permutational Holomorph |

### Holomorph Affine Transformations and Shift Cocycles

`PaperLib.GroupTheory.Holomorph.AffineShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Holomorph/AffineShift.lean) · 52 public theorems · 3 definitions · 635 lines

Flags: 1 formalization caveat

For a group $G$, an automorphism $\alpha \in \mathrm{Aut}(G)$, and a translation element $g \in G$, the right-affine transformation $\mathcal{A}_{\alpha, g}(x) = \alpha(x) \cdot g$ defines a permutation in $\mathrm{Sym}(G)$ encoding the natural action of the group holomorph $\mathrm{Hol}(G) = G \rtimes \mathrm{Aut}(G)$ on $G$. Its iterates are governed by the recursive partial shift cocycles $\sigma_{\alpha, k} : G \to G$ and the full shift $\sigma_\alpha(x) = \sigma_{\alpha, \mathrm{ord}(\alpha)}(x)$.

**Main declarations**

- `MulAut.affineMap`: right-affine permutation $x \mapsto \alpha(x) \cdot g$ in `Equiv.Perm G`.
- `MulAut.partialShift`, `MulAut.shift`: $k$-th partial $\alpha$-shift cocycle $\sigma_{\alpha, k}(x)$ and full $\alpha$-shift $\sigma_\alpha(x) = \sigma_{\alpha, \mathrm{ord}(\alpha)}(x)$.
- `MulAut.orderOf_affineMap`, `MulAut.apply_shift_eq_conj`: exact affine element order formula and shift conjugation identity.
- `MulAut.shift_eq_one_of_fixedPointFree`, `MulAut.shift_eq_one_of_fixedSubgroup_eq_bot`, `MulAut.orderOf_affineMap_of_fixedPointFree`, `MulAut.orderOf_affineMap_of_fixedSubgroup_eq_bot`: vanishing of full shifts and exact affine orders for fixed-point-free automorphisms of finite groups (reusing `TauCeti.fixedSubgroup_eq_bot_iff_fixedPointFree` from `FixedSubgroup.Basic`).
- `MulAut.orderOf_affineMap_conj_inv_of_center_eq_bot`, `MulAut.orderOf_affineMap_conj_of_center_eq_bot`: affine element order formulas for inner automorphisms of centerless groups.
- `MulEquiv.affineMap_congr`, `MulEquiv.affineMap_congr_apply`, `MulEquiv.affineMap_congr_pow_apply`, `MulEquiv.partialShift_congr`, `MulEquiv.shift_congr`, `MulEquiv.orderOf_affineMap_congr`: intertwining of affine maps, shifts, and element orders along group isomorphisms.
- `TauCeti.Subgroup.coe_congrOfMapEq_pow_apply`, `MulAut.coe_partialShift_congrOfMapEq_pow`, `MulAut.coe_partialShift_congrOfMapEq`, `MulAut.coe_affineMap_congrOfMapEq_pow_apply`, `MulAut.quotientGroup_congr_pow_mk`, `MulAut.partialShift_quotientGroup_congr_mk`, `MulAut.affineMap_quotientGroup_congr_pow_mk`, `MulAut.orderOf_affineMap_quotientGroup_congr_dvd`: compatibility of powers, shifts, and affine map orders with invariant subgroup restrictions and quotient groups.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### The Group Holomorph

`PaperLib.GroupTheory.Holomorph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Holomorph/Basic.lean) · 58 public theorems · 10 definitions · 798 lines

For a group $G$, the **holomorph** $\mathrm{Hol}(G) = G \rtimes \mathrm{Aut}(G)$ is the external semidirect product of $G$ with its automorphism group $\mathrm{Aut}(G)$ acting naturally on $G$. An element $(g, \alpha) \in \mathrm{Hol}(G)$ acts faithfully and transitively on the underlying carrier $G$ by Cayley-affine transformations $x \mapsto g \cdot \alpha(x)$. Under the resulting permutation representation `Holomorph.toPerm`, $\mathrm{Hol}(G)$ embeds onto the normalizer of the left regular subgroup in $\mathrm{Sym}(G)$, while $g \mapsto (g^{-1}, \mathrm{conj}(g))$ embeds $G$ as the opposing right regular subgroup commuting elementwise with left translations.

**Main declarations**

- `SemidirectProduct.mk_cardinal`, `SemidirectProduct.instFinite`, `SemidirectProduct.instFintype`, `SemidirectProduct.card_fintype`: set-theoretic cardinal, finiteness, and `Fintype` cardinality of semidirect products.
- `Holomorph`, `Holomorph.cardinalMk_eq`, `Holomorph.card_eq`, `Holomorph.card_pos`: the group holomorph $G \rtimes \mathrm{Aut}(G)$ and its set-theoretic, natural, and finite cardinalities.
- `Holomorph.instMulAction`, `Holomorph.instFaithfulSMul`, `Holomorph.instIsPretransitive`: the faithful transitive Cayley-affine action of $\mathrm{Hol}(G)$ on $G$.
- `Holomorph.toPerm`: the injective permutation representation $\mathrm{Hol}(G) \to \mathrm{Sym}(G)$.
- `Holomorph.translationSubgroup`, `Holomorph.autSubgroup`, `Holomorph.isComplement'_translationSubgroup_autSubgroup`: the canonical normal translation subgroup and complementary automorphism stabilizer of $1 \in G$.
- `Holomorph.rightRegHom`, `Holomorph.translationSubgroup_inf_range_rightRegHom`: the opposing right-regular embedding $g \mapsto (g^{-1}, \mathrm{conj}(g))$ and its intersection with left translations at $Z(G)$.
- `Holomorph.leftRegSubgroup`, `Holomorph.range_toPerm_eq_normalizer`, `Holomorph.mulEquivNormalizer`: realization of $\mathrm{Hol}(G)$ as the normalizer of the left regular subgroup in $\mathrm{Sym}(G)$.
- `Holomorph.mem_center_iff`, `Holomorph.left_mem_center_of_mem_center`, `Holomorph.center_eq_bot_of_center_eq_bot`: characterization of $Z(\mathrm{Hol}(G))$.
- `Holomorph.congr`, `Holomorph.mapQuotient`: functoriality under group isomorphisms and homomorphisms induced by characteristic quotients.
- `Holomorph.center_holomorph_multiplicative_zmod_two`, `Holomorph.center_holomorph_multiplicative_zmod_three`: nontrivial witnesses with $Z(\mathrm{Hol}(\mathbb{Z}/2\mathbb{Z})) = \top$ and $Z(\mathrm{Hol}(\mathbb{Z}/3\mathbb{Z})) = \bot$.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4419-8594-1_7), *Finite Permutation Groups*


### Holomorph Element Orders and Bors Invariants

`PaperLib.GroupTheory.Holomorph.BorsInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Holomorph/BorsInvariant.lean) · 82 public theorems · 5 definitions · 976 lines

Flags: 2 formalization caveats

For any group $G$, conjugating the Cayley-affine permutation representation `Holomorph.toPerm : Holomorph G →* Equiv.Perm G` by group inversion $\iota(x) = x^{-1}$ intertwines left-translation Cayley-affine maps with the right-affine permutations $\mathcal{A}_{\alpha, g}(x) = \alpha(x) \cdot g$ of `MulAut.affineMap`: specifically, $\iota \circ \Phi(g, \alpha) \circ \iota = \mathcal{A}_{\alpha, g^{-1}}$. Consequently, powers in $\mathrm{Hol}(G)$ are governed by the partial shift cocycles `MulAut.partialShift`, and element orders satisfy $\mathrm{ord}_{\mathrm{Hol}(G)}(g, \alpha) = \mathrm{ord}(\mathcal{A}_{\alpha, g^{-1}}) = \mathrm{ord}(\alpha) \cdot \mathrm{ord}(\sigma_\alpha(g^{-1}))$ without any finiteness assumption.

**Main declarations**

- `Holomorph.conj_inv_toPerm_mk_inv`, `Holomorph.conj_inv_toPerm_mk`, `Holomorph.conj_inv_toPerm`: conjugacy in `Equiv.Perm G` between `Holomorph.toPerm` and `MulAut.affineMap` via `Equiv.inv G`.
- `Holomorph.pow_left`, `Holomorph.pow_right`, `Holomorph.mk_pow`, `Holomorph.orderOf_eq_orderOf_affineMap`, `Holomorph.orderOf_eq_mul_orderOf_shift`, `Holomorph.orderOf_mk`: exact power and element order formulas in `Holomorph G`.
- `MulAut.borsF`, `MulAut.borsLittleF`, `Group.borsF`, `Group.borsLittleF`, `Group.maxAffineOrder`: automorphism and group Bors invariants $\mathfrak{F}$, $\mathfrak{f}$, and maximum affine order $\mathrm{maffo}(G)$ for finite groups.
- `Holomorph.orderOf_dvd_borsF_right`, `Holomorph.pow_borsF_right`, `Holomorph.borsF_eq_finset_lcm_orderOf`, `Group.maxAffineOrder_eq_sSup_holomorph`, `Group.maxAffineOrder_eq_sup_holomorph`: coset exponent and maximum holomorph element order characterizations.
- `MulAut.borsF_one`, `Group.exponent_le_borsF`, `MulAut.borsF_eq_orderOf_of_fixedPointFree`, `MulAut.borsF_eq_orderOf_of_fixedSubgroup_eq_bot`, `MulAut.borsF_conj_inv_of_center_eq_bot`, `MulAut.borsF_conj_of_center_eq_bot`: exact evaluations of $\mathfrak{F}(\alpha)$.
- `MulEquiv.borsF_congr`, `MulEquiv.borsLittleF_congr`, `MulEquiv.groupBorsF_eq`, `MulEquiv.groupBorsLittleF_eq`, `MulEquiv.maxAffineOrder_eq`: invariance under group isomorphisms.
- `MulAut.borsF_quotientGroup_congr_dvd_borsF`, `MulAut.borsF_dvd_borsF_quotientGroup_congr_mul_borsF_congrOfMapEq_pow`, `Group.borsF_le_mul_of_characteristic`, `Group.borsLittleF_le_mul_of_characteristic`, `Group.borsLittleF_le_min_of_characteristic_of_le_one`, `Group.borsF_le_natCard_of_characteristic`, `Group.borsF_le_card_of_characteristic`: quotient divisibility across $\alpha$-invariant normal subgroups and characteristic subgroup bounds.
- `MulAut.borsF_one_multiplicative_zmod_three`, `MulAut.borsF_inv_multiplicative_zmod_three`, `Group.borsF_multiplicative_zmod_three`, `Group.borsLittleF_multiplicative_zmod_three`, `Group.maxAffineOrder_multiplicative_zmod_three`: concrete evaluations on `Multiplicative (ZMod 3)`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*


### Nonabelian Simple-Power Bors Bounds and Characteristically Simple Reductions

`PaperLib.GroupTheory.Holomorph.BorsSimplePower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Holomorph/BorsSimplePower.lean) · 8 public theorems · 1 definitions · 224 lines

For a finite group $G$, the group Bors invariant $\mathfrak{F}(G)$ satisfies submultiplicativity $\mathfrak{F}(G) \le \mathfrak{F}(N) \cdot \mathfrak{F}(G / N)$ across every characteristic subgroup $N \le G$ (`Group.borsF_le_mul_of_characteristic`). Consequently, verifying the global bound $\mathfrak{F}(G) \le |G|$ for all finite groups reduces by strong induction on $|G|$ via a minimal nontrivial characteristic subgroup to finite characteristically simple groups, which are either elementary abelian $p$-groups (solvable) or finite direct powers $S^n$ ($n \ge 1$) of a finite nonabelian simple group $S$.

**Main declarations**

- `Group.NonabelianSimplePowerBorsBound`: `Prop`-packaged statement $2 \cdot \mathfrak{F}(S^n) \le |S^n|$ for all finite nonabelian simple groups $S$ and $n \ge 1$.
- `Group.nonabelianSimplePowerBorsBound_def`, `Group.nonabelianSimplePowerBorsBound_iff`: definitional unfolding and logical equivalence for `Group.NonabelianSimplePowerBorsBound`.
- `Group.NonabelianSimplePowerBorsBound.of_universe`, `Group.nonabelianSimplePowerBorsBound_iff_of_universe`: universe invariance of `Group.NonabelianSimplePowerBorsBound`.
- `Group.not_two_mul_borsF_fin_one_pi_le_natCard_multiplicative_zmod_three`: sharpness in Lean with standard axioms witness showing `[Group.IsNonabelianSimple S]` cannot be relaxed to `[IsSimpleGroup S]`.
- `Group.two_mul_borsF_le_natCard_of_isCharacteristicallySimple_not_isSolvable`: reduction from `Group.NonabelianSimplePowerBorsBound` to finite non-solvable characteristically simple groups.
- `Group.borsF_le_natCard_of_isCharacteristicallySimple_of_solvable`: combined bound $\mathfrak{F}(M) \le |M|$ for any finite characteristically simple group $M$ given the solvable bound on $M$.
- `Group.borsF_le_natCard_of_nonabelianSimplePowerBorsBound_of_solvable_bound`: strong-induction reduction deriving $\mathfrak{F}(G) \le |G|$ for all finite groups $G$ from `Group.NonabelianSimplePowerBorsBound` and the solvable-group bound $\mathfrak{F}(H) \le |H|$.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*


### Bijective Crossed Homomorphisms, Regular Embeddings, and Byott's Translation

`PaperLib.GroupTheory.Holomorph.ByottTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Holomorph/ByottTranslation.lean) · 47 public theorems · 18 definitions · 1,205 lines

Flags: 3 formalization caveats

Building on regular subgroups of `Holomorph N` (`Holomorph.IsRegularSubgroup` in `PaperLib.GroupTheory.Holomorph.RegularSubgroup`), this module develops the algebraic and enumerative bridge between regular subgroups of the holomorph and Greither--Pareigis Hopf--Galois structures:

1. **Complementarity and isomorphism transport**: `IsRegularSubgroup H` holds if and only if `H` is a subgroup complement to `Holomorph.autSubgroup N` in `Holomorph N` (for finite `N`, equivalently `Disjoint H (autSubgroup N)` and `Nat.card H = Nat.card N`), and regularity is invariant under `Holomorph.congr e` for any group isomorphism `e : N ≃* N'`.
2. **Regular embeddings and bijective crossed homomorphisms**: a homomorphism `φ : G →* Holomorph N` is a regular embedding (`IsRegularEmbedding φ`) when `φ` is injective and `φ.range` is regular, equivalently when `g ↦ (φ g).left` is bijective. Under Tsang's correspondence, regular embeddings and regular subgroups `H ∈ regularSubgroups G N` are classified by bijective crossed homomorphisms ($1$-cocycles) `g : G → N` twisted by `f : G →* MulAut N`, and by a theorem of Tsang and Qin the preimage `g ⁻¹' M` of any characteristic subgroup `M ≤ N` is realizable inside `Holomorph M`.
3. **Byott's Translation Theorem and orbit-stabilizer counts**: double counting bijections `β : G ≃ N` conjugating left translations of `G` into `Holomorph.toPerm` yields \[ e(G, N) \cdot \lvert\mathrm{Aut}(N)\rvert = e'(G, N) \cdot \lvert\mathrm{Aut}(G)\rvert \] (`hopfGaloisCount_mul_card_mulAut`), relating the Greither--Pareigis count `hopfGaloisCount G N` to the holomorph regular subgroup count `regularSubgroupCount G N`, together with the orbit-stabilizer count `regularEmbeddingCount G N = regularSubgroupCount G N * Nat.card (MulAut G)` and isomorphism invariance of realizability and counts.

**Main declarations**

- `Holomorph.isRegularSubgroup_iff_isComplement'_autSubgroup`, `Holomorph.isRegularSubgroup_iff_disjoint_autSubgroup_and_card_eq`, `Holomorph.isRegularSubgroup_map_congr`: complementarity, finite disjointness/cardinality, and isomorphism transport for regular subgroups of `Holomorph N`.
- `Holomorph.IsRegularEmbedding`, `Holomorph.isRegularEmbedding_iff_bijective_left`, `Holomorph.isRegularEmbedding_iff_ker_left_trivial`, `Holomorph.IsRegularEmbedding.comp_mulEquiv`, `Holomorph.IsRegularEmbedding.congr_comp`: regular embeddings $G \to \mathrm{Hol}(N)$ and their characterizations and transport laws.
- `Holomorph.IsRegularPermSubgroup`, `Holomorph.hopfGaloisSubgroups`, `Holomorph.hopfGaloisCount`, `Holomorph.regularSubgroups`, `Holomorph.regularSubgroupCount`, `Holomorph.regularEmbeddings`, `Holomorph.regularEmbeddingCount`, `Holomorph.IsRealizable`: Greither--Pareigis regular permutation subgroups, Byott's counts $e(G, N)$ and $e'(G, N)$, and realizability.
- `Holomorph.IsCrossedHom`, `Holomorph.IsBijectiveCrossedHom`, `Holomorph.ofCrossedHom`, `Holomorph.isRegularEmbedding_ofCrossedHom_iff`, `Holomorph.mem_regularSubgroups_iff_exists_bijectiveCrossedHom`, `Holomorph.IsBijectiveCrossedHom.characteristicPreimage`, `Holomorph.IsBijectiveCrossedHom.isRealizable_characteristicPreimage`: crossed homomorphisms, graph embeddings, classification of regular subgroups, and characteristic preimage realizability.
- `Holomorph.hopfGaloisCount_mul_card_mulAut`, `Holomorph.card_mulAut_dvd_regularSubgroupCount_mul`, `Holomorph.hopfGaloisCount_eq`, `Holomorph.regularEmbeddingCount_eq`, `Holomorph.regularEmbeddingCount_eq_hopfGaloisCount_mul`: Byott's Translation Theorem and regular-embedding orbit-stabilizer count.
- `Holomorph.isRealizable_iff_regularSubgroupCount_ne_zero`, `Holomorph.isRealizable_iff_hopfGaloisCount_ne_zero`, `Holomorph.isRealizable_iff_exists_bijectiveCrossedHom`, `Holomorph.isRealizable_self`, `Holomorph.regularSubgroupCount_congr`, `Holomorph.regularEmbeddingCount_congr`, `Holomorph.hopfGaloisCount_congr`, `Holomorph.isRealizable_congr`: realizability criteria and isomorphism invariance.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Byott 1996](https://doi.org/10.1080/00927879608825743), *Uniqueness of Hopf Galois structure for separable field extensions*; [Campedel, Caranti & Del Corso 2020](https://doi.org/10.1016/j.jalgebra.2020.04.009), *Hopf–Galois structures on extensions of degree p²q and skew braces of order p²q: The cyclic Sylow p-subgroup case*


### Conjugation Action of the Holomorph on Translations

`PaperLib.GroupTheory.Holomorph.ConjugationAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Holomorph/ConjugationAction.lean) · 14 public theorems · 1 definitions · 189 lines

This module develops the canonical conjugation homomorphism $\alpha_G : \mathrm{Hol}(G) \to \mathrm{Aut}(G)$ induced by conjugating the normal translation subgroup $G_0 = \{(g, 1) \mid g \in G\} \trianglelefteq \mathrm{Hol}(G)$, together with kernel-intersection criteria for subgroups of $\mathrm{Hol}(G)$.

**Main declarations**

- `Holomorph.conjMulAut`: canonical homomorphism `Holomorph G →* MulAut G` sending `(g, α)` to `MulAut.conj g * α`.
- `Holomorph.conjMulAut_def`, `Holomorph.conjMulAut_apply`, `Holomorph.conjMulAut_inl`, `Holomorph.conjMulAut_inr`, `Holomorph.inl_conjMulAut`: evaluation and conjugation formulas.
- `Holomorph.map_conjMulAut_translationSubgroup`, `Holomorph.map_conjMulAut_autSubgroup`, `Holomorph.conjMulAut_surjective`: images of the translation and automorphism subgroups.
- `Holomorph.ker_conjMulAut`, `Holomorph.ker_conjMulAut_eq_range_rightRegHom`: identification of `ker (conjMulAut G)` with `C_{Hol(G)}(G_0)` and the opposing right-regular subgroup.
- `Holomorph.map_ker_rightHom_domRestrict`, `Holomorph.map_ker_conjMulAut_domRestrict`, `Holomorph.map_ker_rightHom_inf_ker_conjMulAut`, `Holomorph.disjoint_ker_rightHom_ker_conjMulAut_of_center_eq_bot`: intersection of the kernels of `rightHom|_H` and `conjMulAut|_H` equals `H ∩ Z(G)_0` (hence `⊥` when `Z(G) = ⊥`).

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### Relative Commutators, Bi-Skew Braces, and Normal Regular Subgroups

`PaperLib.GroupTheory.Holomorph.GammaBiSkew` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Holomorph/GammaBiSkew.lean) · 16 public theorems · 7 definitions · 609 lines

Let $G$ be a group. Continuing `PaperLib.GroupTheory.Holomorph.GammaFunction`, we study automorphism commutators `[g, α] = g⁻¹ * α g` (`Holomorph.gammaCommutator`) and characterizations of bi-skew braces and normal regular subgroups of `Holomorph.rightHolomorph G`, matching the left-composition convention of `MulAut G` and `Equiv.Perm G` under standard Lean axioms.

**Main declarations**

- `Holomorph.gammaCommutator`, `Holomorph.gammaCommutator_def`, `Holomorph.gammaCommutator_apply`, `Holomorph.gammaCommutatorSet`, `Holomorph.gammaCommutatorSet_def`, `Holomorph.mem_gammaCommutatorSet_iff`.
- `Holomorph.gamma_morphism_ker_relGammaEq_of_killsComm_of_antiHom`, `Holomorph.gamma_morphism_ker_killsComm_of_antiHom_of_relGammaEq`, `Holomorph.gamma_morphism_ker_antiHom_of_killsComm_of_relGammaEq`, `Holomorph.gamma_morphism_ker_tfae_of_finite`.
- `Holomorph.isGammaFunEq_and_hom_tfae`, `Holomorph.isBiSkewBrace_gammaSkewRightBrace_tfae`, `Holomorph.normal_regularSubgroupOfGamma_tfae`, `Holomorph.isBiSkewBrace_of_normal_regularSubgroupOfGamma`, `Holomorph.isGammaFunEq_and_conj_iff_hom_and_conj`.
- `Holomorph.exists_nontrivial_normal_biSkew_zmod_four`, `Holomorph.exists_gammaFun_not_isBiSkewBrace_zmod_eight`, `Holomorph.exists_isBiSkewBrace_not_normal_zmod_nine`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Caranti 2020](https://doi.org/10.1016/j.jalgebra.2020.07.006), *Bi-skew braces and regular subgroups of the holomorph*; [Campedel, Caranti & Del Corso 2020](https://doi.org/10.1016/j.jalgebra.2020.04.009), *Hopf–Galois structures on extensions of degree p²q and skew braces of order p²q: The cyclic Sylow p-subgroup case*


### Gamma Functions, Induced Circle Groups, and Skew Right Braces

`PaperLib.GroupTheory.Holomorph.GammaFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Holomorph/GammaFunction.lean) · 103 public theorems · 27 definitions · 1,244 lines

Let $G$ be a group. A map $\gamma : G \to \mathrm{Aut}(G)$ satisfies `Holomorph.IsGammaFunEq γ` if $\gamma((\gamma h)(g) \cdot h) = \gamma h \circ \gamma g$ for all $g, h \in G$, i.e., $\gamma$ is an anti-homomorphism on `Holomorph.gammaCircleOp γ g h := (γ h) g * h` (matching the left-composition convention of `MulAut G` and `Equiv.Perm G`, dual to the right-composition convention in Campedel--Caranti--Del Corso and Caranti--Stefanello). Under standard Lean axioms, gamma functions correspond bijectively to regular subgroups `N ≤ Holomorph.rightHolomorph G` (`MulAction.IsRegular N G`) and induce the circle group `GammaCircleGroup γ` and skew right brace `GammaSkewRightBrace γ`.

**Main declarations**

- `Subgroup.MulAutRestrict`, `Subgroup.map_eq_of_mem_of_finite`.
- `Holomorph.gammaCircleOp`, `Holomorph.IsGammaFunEq`, `Holomorph.IsRelativeGammaFun`, `Holomorph.IsRelativeGammaFun.restrictOfMapEq`, `Holomorph.IsRelativeGammaFun.restrict`.
- `GammaCircleGroup`, `GammaCircleGroup.instGroup`, `GammaCircleGroup.gammaHom`, `GammaCircleGroup.toPermHom`, `GammaCircleGroup.mulEquivRegularSubgroup`, `GammaCircleGroup.leftCosetEquiv`.
- `GammaSkewRightBrace`, `GammaSkewRightBrace.instAddGroup`, `GammaSkewRightBrace.instGroup`, `GammaSkewRightBrace.instSkewRightBrace`, `GammaSkewRightBrace.toCircleMulEquiv`, `GammaSkewRightBrace.val_gammaFun`, `GammaSkewRightBrace.isTrivial_iff`.
- `Holomorph.gammaOfRegularSubgroup`, `Holomorph.regularSubgroupOfGamma`, `Holomorph.regularSubgroupOfGamma_isRegular`, `Holomorph.regularSubgroupEquivGammaFun`, `Holomorph.map_rightHolomorphMulEquiv_symm_regularSubgroup`, `Holomorph.autSubgroupRightHolomorph`, `Holomorph.isComplement'_regularSubgroup_autSubgroup`.
- `Holomorph.conjGamma`, `GammaCircleGroup.conjMulEquiv`, `GammaSkewRightBrace.conjEquiv`, `Holomorph.invGamma`, `GammaCircleGroup.invMulEquiv`, `Holomorph.regularSubgroupOfGamma_conjGamma`, `Holomorph.regularSubgroupOfGamma_invGamma`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Campedel, Caranti & Del Corso 2020](https://doi.org/10.1016/j.jalgebra.2020.04.009), *Hopf–Galois structures on extensions of degree p²q and skew braces of order p²q: The cyclic Sylow p-subgroup case*; [Caranti 2020](https://doi.org/10.1016/j.jalgebra.2020.07.006), *Bi-skew braces and regular subgroups of the holomorph*; [Caranti, Dalla Volta & Sala 2006](https://doi.org/10.5486/pmd.2006.3594), *Abelian regular subgroups of the affine group and radical rings*


### Conjugation Orbits of Gamma Functions and Odd Prime-Power Circle Groups

`PaperLib.GroupTheory.Holomorph.GammaNormalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Holomorph/GammaNormalization.lean) · 36 public theorems · 11 definitions · 1,066 lines

This module establishes two general structural results on gamma functions and regular subgroups of the right holomorph (Campedel--Caranti--Del Corso):

1. **Odd prime-power cyclic circle groups**: For a finite group `G`, an odd prime `p`, and a cyclic subgroup `A ≤ G` of order `p ^ n`, every relative gamma function `γ : A → MulAut G` induces a cyclic circle group `GammaCircleGroup (hγ.restrict A)` of order `p ^ n` (`Holomorph.isCyclic_gammaCircleGroup_of_prime_pow_of_odd`, `Holomorph.isCyclic_gammaCircleGroup_restrict_of_isRelativeGammaFun`).
2. **Automorphism conjugacy orbits and counting**: For any group `G` and gamma function `γ : G → MulAut G` with regular subgroup `N = regularSubgroupOfGamma γ hγ`, `MulAut G` acts transitively by conjugation on `conjGammaOrbit γ`, with point stabilizer `autNormalizer G N = (normalizer N).comap (MulAut.toPerm G)` isomorphic to `normalizer N ⊓ (MulAut.toPerm G).range`. When `MulAut G` is abelian, `MulAut G ⧸ autNormalizer G N` acts regularly on `conjGammaOrbit γ`; for finite `G`, the orbit cardinalities equal `Nat.card (MulAut G) / Nat.card (normalizer N ⊓ (MulAut.toPerm G).range)`.
3. **Witness**: On `Multiplicative (ZMod 8)`, `zmodEightScaleGamma` exhibits a conjugation orbit and regular-subgroup orbit of cardinality `2 < |MulAut (ZMod 8)| = 4` (`Holomorph.exists_conjGammaOrbit_card_two_zmod_eight`).

**Main declarations**

- `Holomorph.isCyclic_gammaCircleGroup_of_prime_pow_of_odd`, `Holomorph.isCyclic_gammaCircleGroup_restrict_of_isRelativeGammaFun`.
- `Holomorph.autNormalizer`, `Holomorph.autNormalizer_def`, `Holomorph.mem_autNormalizer_iff`, `Holomorph.autNormalizerMulEquiv`, `Holomorph.autNormalizerMulEquiv_def`, `Holomorph.coe_autNormalizerMulEquiv_apply`, `Holomorph.toPerm_autNormalizerMulEquiv_symm_apply`.
- `Holomorph.regularSubgroupOfGamma_eq_iff`, `Holomorph.conjGammaOrbit`, `Holomorph.conjGammaOrbit_def`, `Holomorph.mem_conjGammaOrbit_iff`, `Holomorph.self_mem_conjGammaOrbit`, `Holomorph.isGammaFunEq_of_mem_conjGammaOrbit`.
- `Holomorph.regularSubgroupOrbit`, `Holomorph.regularSubgroupOrbit_def`, `Holomorph.mem_regularSubgroupOrbit_iff`, `Holomorph.isRegular_of_mem_regularSubgroupOrbit`, `Holomorph.le_rightHolomorph_of_mem_regularSubgroupOrbit`.
- `Holomorph.mem_autNormalizer_regularSubgroupOfGamma_iff`, `Holomorph.conjGamma_eq_self_iff_of_isMulCommutative`, `Holomorph.regularSubgroupOrbitEquivConjGammaOrbit`, `Holomorph.regularSubgroupOrbitEquivConjGammaOrbit_def`, `Holomorph.coe_regularSubgroupOrbitEquivConjGammaOrbit_apply`, `Holomorph.coe_regularSubgroupOrbitEquivConjGammaOrbit_symm_apply`.
- `Holomorph.conjGammaOrbitAction`, `Holomorph.conjGammaOrbitAction_def`, `Holomorph.conjGammaOrbitAction_smul`, `Holomorph.isPretransitive_conjGammaOrbitAction`, `Holomorph.autNormalizer_normal_of_isMulCommutative`, `Holomorph.conjGamma_eq_of_leftRel`, `Holomorph.conjGammaQuotientAction`, `Holomorph.conjGammaQuotientAction_def`, `Holomorph.conjGammaQuotientAction_smul_mk`, `Holomorph.conjGammaQuotientAction_isRegular`, `Holomorph.quotientAutNormalizerEquivConjGammaOrbit`, `Holomorph.quotientAutNormalizerEquivConjGammaOrbit_def`, `Holomorph.coe_quotientAutNormalizerEquivConjGammaOrbit_mk`, `Holomorph.quotientAutNormalizerEquivConjGammaOrbit_symm_conjGamma`, `Holomorph.natCard_conjGammaOrbit_mul_eq`, `Holomorph.natCard_conjGammaOrbit_eq_div`, `Holomorph.natCard_regularSubgroupOrbit_eq_div`.
- `Holomorph.exists_conjGammaOrbit_card_two_zmod_eight`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Campedel, Caranti & Del Corso 2020](https://doi.org/10.1016/j.jalgebra.2020.04.009), *Hopf–Galois structures on extensions of degree p²q and skew braces of order p²q: The cyclic Sylow p-subgroup case*; [Caranti 2020](https://doi.org/10.1016/j.jalgebra.2020.07.006), *Bi-skew braces and regular subgroups of the holomorph*


### Regular Subgroups of the Group Holomorph

`PaperLib.GroupTheory.Holomorph.RegularSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Holomorph/RegularSubgroup.lean) · 54 public theorems · 4 definitions · 709 lines

This module develops the structural theory of regular subgroups of the group holomorph $\mathrm{Hol}(G) = G \rtimes \mathrm{Aut}(G)$ (`Holomorph G`), built over `PaperLib.GroupTheory.Holomorph.Basic` and `MulAction.IsRegular` (`PaperLib.GroupTheory.FiniteSimpleGroup.PrimitiveSocle`).

**Main declarations**

- `Holomorph.projLeft`, `Holomorph.projLeft_eq_smul_one`: first-coordinate projection $\pi_G : \mathrm{Hol}(G) \to G$.
- `Holomorph.orbit_one_eq_image_projLeft`, `Holomorph.stabilizer_one_map_subtype`, `Holomorph.natCard_subgroup_eq_mul_natCard_inf_autSubgroup`, `Holomorph.surjective_projLeft_restrict_iff`: orbit-stabilizer counting formula and surjective-projection criterion.
- `Holomorph.IsRegularSubgroup`, `Holomorph.isRegularSubgroup_iff_existsUnique_smul`, `Holomorph.isRegularSubgroup_iff_existsUnique_smul_eq_one`, `Holomorph.isRegularSubgroup_iff_bijective_projLeft`, `Holomorph.isRegularSubgroup_iff_inf_autSubgroup_eq_bot_and_surjective_projLeft`: regular subgroups of $\mathrm{Hol}(G)$ and general characterizations.
- `Holomorph.isRegularSubgroup_of_natCard_eq_of_inf_autSubgroup_eq_bot`, `Holomorph.isRegularSubgroup_of_natCard_eq_of_surjective_projLeft`, `Holomorph.isRegularSubgroup_of_inf_autSubgroup_eq_bot_of_surjective_projLeft`: finite two-out-of-three characterization of regular subgroups.
- `Holomorph.IsRegularSubgroup.projLeftEquiv`, `Holomorph.IsRegularSubgroup.lambda`, `Holomorph.IsRegularSubgroup.mem_iff_eq_mk_lambda`, `Holomorph.IsRegularSubgroup.lambda_one`, `Holomorph.IsRegularSubgroup.lambda_mul_apply`, `Holomorph.IsRegularSubgroup.lambda_inv`: the graph parametrization $H = \{(g, \lambda_g) \mid g \in G\}$ and cocycle identities.
- `Holomorph.IsRegularSubgroup.conj`, `Holomorph.IsRegularSubgroup.exists_aut_conj_eq`, `Holomorph.IsRegularSubgroup.conj_inr_lambda`, `Holomorph.IsRegularSubgroup.exists_holomorph_conj_iff_exists_aut_conj`: regularity preservation and reduction of $\mathrm{Hol}(G)$-conjugation to $\mathrm{Aut}(G)$-conjugation.
- `Holomorph.IsRegularSubgroup.isPGroup`, `Holomorph.IsRegularSubgroup.exists_conj_le_sylow`, `Holomorph.IsRegularSubgroup.exists_aut_conj_le_sylow`: Sylow $p$-subgroup reduction for regular subgroups of finite $p$-groups.
- `Holomorph.isRegularSubgroup_translationSubgroup`, `Holomorph.isRegularSubgroup_range_rightRegHom`, `Holomorph.not_isRegularSubgroup_autSubgroup_zmod_three`: canonical positive and negative witnesses.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Byott 1996](https://doi.org/10.1080/00927879608825743), *Uniqueness of Hopf Galois structure for separable field extensions*; [Caranti, Dalla Volta & Sala 2006](https://doi.org/10.5486/pmd.2006.3594), *Abelian regular subgroups of the affine group and radical rings*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4419-8594-1_7), *Finite Permutation Groups*


### Regular Permutation Subgroups and the Right Permutational Holomorph

`PaperLib.GroupTheory.Holomorph.RightHolomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Holomorph/RightHolomorph.lean) · 82 public theorems · 7 definitions · 840 lines

A subgroup `N ≤ Equiv.Perm X` acts **regularly** (`MulAction.IsRegular N X`, from `PaperLib.GroupTheory.FiniteSimpleGroup.PrimitiveSocle`) when `X` is nonempty, `N` acts pretransitively on `X`, and only `1` fixes any point; equivalently, `X` is nonempty and points map uniquely to points, or basepoint evaluation `N → X` is bijective. Regularity is invariant under bijections and conjugation.

**Main declarations**

- `Equiv.Perm.isRegular_iff`, `Equiv.Perm.isRegular_iff_forall_existsUnique`, `Equiv.Perm.isRegular_iff_bijective_eval`, `Equiv.Perm.isRegular_map_permCongrHom_iff`, `Equiv.Perm.isRegular_comap_permCongrHom_iff`, `Equiv.Perm.isRegular_map_conj_iff`: regularity characterizations and invariance for subgroups of `Equiv.Perm X`.
- `Subgroup.normalizer_map_mulEquiv`: pushing forward a normalizer along a group isomorphism.
- `Holomorph.rightRegPermHom`, `Holomorph.rightRegSubgroup`, `Holomorph.rightRegSubgroup_isRegular`, `Holomorph.map_conj_inv_leftRegSubgroup`, `Holomorph.rightHolomorph`, `Holomorph.rightAffineHom`, `Holomorph.rightHolomorphMulEquiv`, `Holomorph.mem_rightHolomorph_iff_existsUnique`, `Holomorph.rightHolomorph_eq_closure`, `Holomorph.rightHolomorph_eq_range_toPerm`, `Holomorph.subgroupLeRightHolomorphOrderIso`, `Holomorph.isRegular_iff_existsUnique_affineMap`, `Holomorph.isRegular_iff_bijective_left_comap`, `Holomorph.isRegular_iff_isRegularSubgroup_comap_rightAffineHom`, `Holomorph.isRegularSubgroup_iff_isRegular_map_rightAffineHom`, `Holomorph.regularSubgroupLeRightHolomorphEquiv`, `Holomorph.conj_affineMap_affineMap`, `Holomorph.mem_normalizer_rightHolomorph_toPerm_iff`, `Holomorph.map_conj_toPerm_le_rightHolomorph`.
- `Holomorph.rightRegSubgroup_isRegular_multiplicative_zmod_three`, `Equiv.Perm.not_isPretransitive_range_toPerm`, `Equiv.Perm.not_isRegular_range_toPerm`, `Holomorph.not_isRegular_rightHolomorph_of_nontrivial_mulAut`, `Holomorph.not_isRegular_range_toPerm_multiplicative_zmod_three`, `Holomorph.not_isRegular_rightHolomorph_multiplicative_zmod_three`, `Holomorph.swap_not_mem_rightHolomorph_multiplicative_zmod_four`, `Holomorph.rightHolomorph_lt_top_multiplicative_zmod_four`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4419-8594-1_7), *Finite Permutation Groups*; [Campedel, Caranti & Del Corso 2020](https://doi.org/10.1016/j.jalgebra.2020.04.009), *Hopf–Galois structures on extensions of degree p²q and skew braces of order p²q: The cyclic Sylow p-subgroup case*


