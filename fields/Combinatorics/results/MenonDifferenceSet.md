# Menon Difference Set

Area `PaperLib.Combinatorics.MenonDifferenceSet` of DeepMind's PaperLib: 12 modules, 422 public theorems, 137 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CyclicFourExcluded` | 2 | Nonexistence of Menon Difference Sets in $G_{10}(p)$ and $G_{12}(p)$ ($p \ge 5$) |
| `CyclicFourObstruction` | 10 | Affine Line-Family Obstructions for Cyclic-Sylow-$2$ Menon Quotients |
| `Defs` | 60 | Menon Difference Sets, Complementation, and Small-Order Constructions |
| `Drad` | 66 | DRAD Difference Sets, Parameter Rigidity, and Character Obstructions |
| `ElementaryExcluded` | 5 | Excluded Elementary-Abelian-Sylow Families ($G_6, G_7, G_8, G_9, G_{11}$) |
| `ExcludedFamilies` | 29 | Menon-Quotient Character Obstructions and Excluded Cyclic-Sylow Families ($G_1, G_2, G_3, G_5$) |
| `GroupClassification` | 5 | Classification of Finite Groups of Order $4p^2$ ($p \ge 5$ Prime) |
| `IiamsModels` | 79 | Three-Generator Models and Structural Properties of Iiams' Groups of Order $4p^2$ |
| `IiamsPillar` | 25 | The McFarland–Iiams Classification of Menon Difference Set Groups of Order $4p^2$ |
| `ParabolaModFour` | 21 | One-Dimensional Projection Obstruction and Mod-4/Mod-8 Case-(B) Parity Analysis |
| `ParabolaObstruction` | 1 | Case-(B) Parabolic Autocorrelation Obstruction on $(\mathbb{Z}/p\mathbb{Z})^2$ |
| `PresentedGroups` | 119 | General Metacyclic and Three-Generator Semidirect Presentations |

### Nonexistence of Menon Difference Sets in $G_{10}(p)$ and $G_{12}(p)$ ($p \ge 5$)

`PaperLib.Combinatorics.MenonDifferenceSet.CyclicFourExcluded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/CyclicFourExcluded.lean) · 2 public theorems · 1 definitions · 786 lines

This module proves the nonexistence of Menon (Hadamard) difference sets in the two cyclic-Sylow-$2$ elementary-abelian-Sylow-$p$ groups of order $4p^2$ ($p \ge 5$ prime):

- $G_{10}(p) = (\mathbb{Z}/p\mathbb{Z})^2 \times \mathbb{Z}/4\mathbb{Z}$, and
- $G_{12}(p) = (\mathbb{Z}/p\mathbb{Z})^2 \rtimes_{-1} \mathbb{Z}/4\mathbb{Z}$.

**Main declarations**

- `Finset.not_exists_isMenonDifferenceSet_iiamsG10`
- `Finset.not_exists_isMenonDifferenceSet_iiamsG12`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for nonexistence of Menon difference sets in cyclic-Sylow-2 elementary-abelian-Sylow-p groups of order 4p^2. (2 declarations; Iiams 1995; Turyn 1965; Arasu, Davis & Jedwab 1995)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9781139507660), *Design Theory*; [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Iiams 1995](https://doi.org/10.1016/0097-3165(95)90064-0), *On difference sets in groups of order 4p^2*; [Turyn 1965](https://doi.org/10.2140/pjm.1965.15.319), *Character sums and difference sets*; [Arasu, Davis & Jedwab 1995](https://doi.org/10.1007/bf01299738), *A nonexistence result for abelian Menon difference sets using perfect binary arrays*


### Affine Line-Family Obstructions for Cyclic-Sylow-$2$ Menon Quotients

`PaperLib.Combinatorics.MenonDifferenceSet.CyclicFourObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/CyclicFourObstruction.lean) · 10 public theorems · 1 definitions · 1,190 lines

This module proves the four branch obstructions for the coupled Fourier-autocorrelation system $(B, D', A, C)$ on $(\mathbb{Z}/p\mathbb{Z})^2$ ($p \ge 5$ prime) arising from Menon difference sets in groups of order $4p^2$ with elementary abelian Sylow $p$-subgroup and cyclic Sylow $2$-subgroup:

1. **Affine line projection and cyclotomic helpers**: additivity, negation, line cardinality, and projection-grouped character sums for `PaperLib.Cyclotomic.projDir`.
2. **Single-direction / quadratic $p$-line branch (`false_of_single_dir_quad_lines`)**: ruled out via the projective-arc quadratic envelope, mod-$4$ autocorrelation rigidity, and one-dimensional cyclotomic Fourier inversion.
3. **Constant-support branch (`false_of_constant_support`)**: ruled out by parity divisibility in $\mathbb{Z}[\zeta_p]$.
4. **Concurrent-pencils branch (`false_of_concurrent_pencils`)**: ruled out by a mod-$2$ shift-autocorrelation count parallel to a line of the $B$-pencil.
5. **Parabolic $(p - 1)$-line branch (`false_of_parabolic_line_family`)**: reduced by an affine change of coordinates to `Finset.not_exists_caseB_parabola_autocorr`.

**Main declarations**

- `Finset.CyclicFourObstruction.projDir_add`, `Finset.CyclicFourObstruction.projDir_neg`, `Finset.CyclicFourObstruction.projDir_zero`, `Finset.CyclicFourObstruction.card_projDir_eq`
- `Finset.CyclicFourObstruction.normSq_zmod_prime_to_sign`, `Finset.CyclicFourObstruction.zmod_prime_charSum_eq_proj`
- `Finset.CyclicFourObstruction.false_of_single_dir_quad_lines`
- `Finset.CyclicFourObstruction.false_of_constant_support`
- `Finset.CyclicFourObstruction.false_of_concurrent_pencils`
- `Finset.CyclicFourObstruction.false_of_parabolic_line_family`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for affine line-family Fourier-autocorrelation obstructions for cyclic-Sylow-2 Menon quotients. (10 declarations; Iiams 1995; Turyn 1965; Chan 1993)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9781139507660), *Design Theory*; [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Iiams 1995](https://doi.org/10.1016/0097-3165(95)90064-0), *On difference sets in groups of order 4p^2*; [Turyn 1965](https://doi.org/10.2140/pjm.1965.15.319), *Character sums and difference sets*; [Chan 1993](https://doi.org/10.1007/bf01388413), *Necessary conditions for Menon difference sets*


### Menon Difference Sets, Complementation, and Small-Order Constructions

`PaperLib.Combinatorics.MenonDifferenceSet.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/Defs.lean) · 60 public theorems · 11 definitions · 852 lines

This module establishes the foundational definitions, complementation laws, `@[to_additive]` multiplicative–additive bridges, translation and isomorphism invariance, product-fiber difference multiplicity decompositions, and explicit small-order constructions ($n = 1, 2, 3$) for Menon (Hadamard) difference sets in finite groups.

**Main declarations**

- `Finset.IsMenonDifferenceSet`, `Finset.IsAddMenonDifferenceSet`, `Finset.IsMenonDifferenceSet.exists_pos_card_eq`, `Finset.isMenonDifferenceSet_iff_of_card_eq`, `Finset.isMenonDifferenceSet_of_sub`, `Finset.isMenonDifferenceSet_of_add`.
- `Finset.mulDiffCount_univ_sdiff_add_two_mul`, `Finset.IsMulDifferenceSet.univ_sdiff`, `Finset.IsDifferenceSet.univ_sdiff`, `Finset.isMulDifferenceSet_univ_sdiff_iff`, `Finset.isMulDifferenceSet_univ_sdiff_menon_add_iff`, `Finset.isMenonDifferenceSet_univ_sdiff_iff`.
- `MulEquiv.isMenonDifferenceSet_map_iff`, `AddEquiv.isAddMenonDifferenceSet_map_iff`, `Finset.IsMenonDifferenceSet.image_mul_right`, `Finset.IsMenonDifferenceSet.image_mul_left`, `Finset.isMenonDifferenceSet_map_ofAdd_iff`, `Finset.isAddMenonDifferenceSet_map_ofMul_iff`.
- `Finset.isMenonDifferenceSet_singleton_of_card_eq_four`, `Finset.isMenonDifferenceSet_univ_sdiff_singleton_of_card_eq_four`, `Finset.menon16AddSet`, `Finset.menon16MulSet`, `Finset.isDifferenceSet_menon16AddSet`, `Finset.isMenonDifferenceSet_menon16MulSet`, `Finset.menon36AddSet`, `Finset.menon36MulSet`, `Finset.isDifferenceSet_menon36AddSet`, `Finset.isMenonDifferenceSet_menon36MulSet`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for foundational definitions, complementation laws, product-fiber multiplicities, and small-order constructions of Menon difference sets. (60 declarations; Kesava Menon 1962; Turyn 1965; Davis & Jedwab 1996)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9781139507660), *Design Theory*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Kesava Menon 1962](https://doi.org/10.1090/s0002-9939-1962-0142471-0), *On Difference Sets Whose Parameters Satisfy a Certain Relation*; [Turyn 1965](https://doi.org/10.2140/pjm.1965.15.319), *Character sums and difference sets*; [Davis & Jedwab 1996](https://doi.org/10.1515/9783110893106.145), *A survey of Hadamard difference sets*


### DRAD Difference Sets, Parameter Rigidity, and Character Obstructions

`PaperLib.Combinatorics.MenonDifferenceSet.Drad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/Drad.lean) · 66 public theorems · 6 definitions · 1,440 lines

This module develops the theory of doubly regular asymmetric digraph (DRAD) difference sets: nonempty multiplicative `(v, k, l)`-difference sets `D` in a finite group `G` equipped with a nontrivial normal subgroup `H` such that `D` and `D⁻¹` are disjoint and partition `G \ H`.

**Main declarations**

- `Finset.IsDradDifferenceSet`, `Group.IsDradGroup`, `MulEquiv.isDradDifferenceSet_map_iff`, `MulEquiv.isDradGroup_iff`: DRAD difference sets, DRAD groups, and isomorphism invariance.
- `Finset.IsDradDifferenceSet.sq_eq_one_mem_subgroup`, `Finset.IsDradDifferenceSet.orderOf_eq_two_mem_subgroup`, `Finset.IsDradDifferenceSet.closure_sq_eq_one_le`, `Finset.IsDradDifferenceSet.closure_involutions_le`: involution closure inside `H`.
- `Finset.IsDradDifferenceSet.index_eq_card_subgroup`, `Finset.IsDradDifferenceSet.even_card_subgroup`, `Finset.IsDradDifferenceSet.card_group_eq_sq`, `Finset.IsDradDifferenceSet.two_mul_card_eq`, `Finset.IsDradDifferenceSet.four_mul_mulDiff_eq`, `Finset.IsDradDifferenceSet.cast_card_eq`, `Finset.IsDradDifferenceSet.cast_mulDiff_eq`, `Finset.IsDradDifferenceSet.four_le_card_subgroup_of_one_lt_card`, `Finset.IsDradDifferenceSet.card_inter_rightCoset_eq`, `Finset.IsDradDifferenceSet.card_filter_mul_inv_mem_eq`: Hoagland–Humphries–Nicholson–Poulsen parameter rigidity and non-trivial coset equidistribution via quotient Cauchy–Schwarz.
- `Finset.IsDradDifferenceSet.sum_char_sq_eq`, `Finset.not_isDradDifferenceSet_of_not_isSquare_neg_one`, `Finset.not_isDradDifferenceSet_of_not_exists_sq_eq_neg_one`, `Finset.not_isDradDifferenceSet_of_subfield_complex`, `CyclotomicField.not_isSquare_neg_one_of_odd`, `Finset.IsDradDifferenceSet.isPGroup_two`, `Group.IsDradGroup.isPGroup_two`: linear character obstruction and the theorem that every finite abelian DRAD group is a `2`-group.
- `Finset.not_isDradDifferenceSet_of_abelian_index_two_inv_ext`, `Group.not_isDradGroup_of_abelian_index_two_inv_ext`: nonexistence of DRAD difference sets in groups of order `4 * p ^ 2` (`p` an odd prime) possessing an index-`2` abelian normal subgroup inverted under conjugation by a complement element `z` of order `4` with `z ^ 2 ∈ N \ {1}`.
- `Finset.isDradDifferenceSet_dradZModFourDiffSet`, `Group.isDradGroup_multiplicative_zmod_four`, `Finset.isDradDifferenceSet_dradZModFourProdDiffSet`, `Group.isDradGroup_multiplicative_zmod_four_prod`: concrete `(4, 1, 0)` and `(16, 6, 2)` DRAD witnesses in `Multiplicative (ZMod 4)` and `Multiplicative (ZMod 4 × ZMod 4)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for doubly regular asymmetric digraph (DRAD) difference sets, parameter rigidity, and character-sum obstructions. (66 declarations; Ito 1988; Ding & Yuan 2005; Feng & Xiang 2011)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9781139507660), *Design Theory*; [Ionin & Shrikhande 2006](https://doi.org/10.1017/cbo9780511542992), *Combinatorics of Symmetric Designs*; [Ito 1988](https://doi.org/10.1016/0012-365x(88)90208-7), *Doubly regular asymmetric digraphs*; [Ding & Yuan 2005](https://doi.org/10.1016/j.jcta.2005.10.006), *A family of skew Hadamard difference sets*; [Feng & Xiang 2011](https://doi.org/10.1016/j.jcta.2011.08.007), *Cyclotomic constructions of skew Hadamard difference sets*


### Excluded Elementary-Abelian-Sylow Families ($G_6, G_7, G_8, G_9, G_{11}$)

`PaperLib.Combinatorics.MenonDifferenceSet.ElementaryExcluded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/ElementaryExcluded.lean) · 5 public theorems · 2 definitions · 1,034 lines

This module proves the nonexistence of Menon difference sets of order $4p^2$ ($p \ge 5$ prime) in the four universally excluded elementary-abelian-Sylow-$p$ Iiams families $G_6(p)$, $G_8(p)$, $G_7(p)$, and $G_9(p)$, as well as in the family $G_{11}(p)$ whenever $p \equiv 3 \pmod{4}$. All proofs use standard Lean axioms.

**Main declarations**

- `Finset.not_exists_isMenonDifferenceSet_iiamsG6`: nonexistence in $G_6(p) = C_p^2 \times V_4$.
- `Finset.not_exists_isMenonDifferenceSet_iiamsG8`: nonexistence in $G_8(p) = \mathrm{Dih}(C_p^2 \times C_2)$.
- `Finset.not_exists_isMenonDifferenceSet_iiamsG7`: nonexistence in $G_7(p) = \mathrm{Dih}(C_p) \times C_p \times C_2$.
- `Finset.not_exists_isMenonDifferenceSet_iiamsG9`: nonexistence in $G_9(p) = \mathrm{Dih}(C_p) \times \mathrm{Dih}(C_p)$.
- `Finset.not_exists_isMenonDifferenceSet_iiamsG11_of_mod_four_eq_three`: nonexistence in any finite group isomorphic to $G_{11}(p)$ when $p \equiv 3 \pmod{4}$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for nonexistence of Menon difference sets of order 4p^2 in the excluded elementary-abelian-Sylow-p Iiams group families. (5 declarations; Iiams 1995; McFarland 1990; Chan 1993)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9781139507660), *Design Theory*; [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Iiams 1995](https://doi.org/10.1016/0097-3165(95)90064-0), *On difference sets in groups of order 4p^2*; [McFarland 1990](https://doi.org/10.1016/0097-3165(90)90009-l), *Sub-difference sets of Hadamard difference sets*; [Chan 1993](https://doi.org/10.1007/bf01388413), *Necessary conditions for Menon difference sets*


### Menon-Quotient Character Obstructions and Excluded Cyclic-Sylow Families ($G_1, G_2, G_3, G_5$)

`PaperLib.Combinatorics.MenonDifferenceSet.ExcludedFamilies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/ExcludedFamilies.lean) · 29 public theorems · 3 definitions · 1,145 lines

This module develops shared quotient-convolution, dihedral-dichotomy, and $V_4$/$C_4$ character-sum obstruction tools for Menon difference sets of order $4p^2$ ($p \ge 5$ prime) under `Finset.MenonQuotient`, and proves the nonexistence of Menon difference sets in the four excluded cyclic-Sylow-$p$ Iiams families $G_1(p)$, $G_2(p)$, $G_3(p)$, and $G_5(p)$. All proofs use standard Lean axioms.

**Main declarations**

- `Finset.MenonQuotient.exists_menon_sub_of_menon`, `Finset.MenonQuotient.fiberCount`, `Finset.MenonQuotient.fiberCount_add_conv_of_menon`, `Finset.MenonQuotient.char_normSq_of_conv`, `Finset.MenonQuotient.dihedral_fiber_conv_of_menon`, `Finset.MenonQuotient.dihedral_char_dichotomy`, `Finset.MenonQuotient.v4_coset_sizes_of_conv`, `Finset.MenonQuotient.c4_coset_sizes_of_conv`, `Finset.MenonQuotient.not_two_mul_charSum_eq_prime_mul_pow`, `Finset.MenonQuotient.v4_four_charSum_unique`, `Finset.MenonQuotient.false_of_charSum_eq_and_bounds`.
- `Finset.not_exists_isMenonDifferenceSet_iiamsG1`, `Finset.not_exists_isMenonDifferenceSet_iiamsG2`, `Finset.not_exists_isMenonDifferenceSet_iiamsG3`, `Finset.not_exists_isMenonDifferenceSet_iiamsG5`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Menon-quotient character obstructions and excluded cyclic-Sylow group families of order 4p^2. (29 declarations; Iiams 1995; Turyn 1965; McFarland 1990)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9781139507660), *Design Theory*; [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Iiams 1995](https://doi.org/10.1016/0097-3165(95)90064-0), *On difference sets in groups of order 4p^2*; [Turyn 1965](https://doi.org/10.2140/pjm.1965.15.319), *Character sums and difference sets*; [McFarland 1990](https://doi.org/10.1016/0097-3165(90)90009-l), *Sub-difference sets of Hadamard difference sets*


### Classification of Finite Groups of Order $4p^2$ ($p \ge 5$ Prime)

`PaperLib.Combinatorics.MenonDifferenceSet.GroupClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/GroupClassification.lean) · 5 public theorems · 31 definitions · 897 lines

This module classifies every finite group $G$ of order $4p^2$ ($p \ge 5$ prime) into the 16 canonical isomorphism classes $G_1, \dots, G_{16}$: the six presented families `IiamsG4`, `IiamsG11`, `IiamsG13`, `IiamsG14`, `IiamsG15`, `IiamsG16` and the ten concrete models `IiamsG1`, `IiamsG2`, `IiamsG3`, `IiamsG5`, `IiamsG6`, `IiamsG7`, `IiamsG8`, `IiamsG9`, `IiamsG10`, `IiamsG12`. All proofs use standard Lean axioms.

**Main declarations**

- `PresentedGroup.IiamsG1`, `PresentedGroup.IiamsG2`, `PresentedGroup.IiamsG3`, `PresentedGroup.IiamsG5`, `PresentedGroup.IiamsG6`, `PresentedGroup.IiamsG7`, `PresentedGroup.IiamsG8`, `PresentedGroup.IiamsG9`, `PresentedGroup.IiamsG10`, `PresentedGroup.IiamsG12`, together with `natCard_iiamsG1`, `natCard_iiamsG2`, `natCard_iiamsG6`, `natCard_iiamsG10`.
- `PresentedGroup.classify_group_four_mul_prime_sq`: classification of finite groups of order $4p^2$ ($p \ge 5$ prime) into $G_1, \dots, G_{16}$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for isomorphism classification of finite groups of order 4p^2 for primes p at least 5 into the sixteen Iiams classes. (5 declarations; Iiams 1995; Smith 1995; Davis & Jedwab 1996)

**Sources**: [Lander 1983](https://doi.org/10.1017/cbo9780511662164), *Symmetric Designs*; [de Launey & Flannery 2011](https://doi.org/10.1090/surv/175), *Algebraic Design Theory*; [Iiams 1995](https://doi.org/10.1016/0097-3165(95)90064-0), *On difference sets in groups of order 4p^2*; [Smith 1995](https://doi.org/10.1016/0097-3165(95)90084-5), *Non-abelian Hadamard difference sets*; [Davis & Jedwab 1996](https://doi.org/10.1515/9783110893106.145), *A survey of Hadamard difference sets*


### Three-Generator Models and Structural Properties of Iiams' Groups of Order $4p^2$

`PaperLib.Combinatorics.MenonDifferenceSet.IiamsModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/IiamsModels.lean) · 79 public theorems · 18 definitions · 1,470 lines

This module develops the cyclic $\mathbb{Z}/4\mathbb{Z}$ semidirect-product models for the five three-generator presented groups $G_{11}, G_{13}, G_{14}, G_{15}, G_{16}$ defined in `PaperLib.Combinatorics.MenonDifferenceSet.PresentedGroups`, and proves the structural consequences across all six Iiams groups $G_4, G_{11}, G_{13}, G_{14}, G_{15}, G_{16}$:

- finiteness and exact order $4p^2$ for prime $p$;
- exact generator order $\mathrm{ord}(z) = 4$ and existence of an element of order $4$;
- independence of $G_4(p, f)$, $G_{14}(p, f)$, $G_{15}(p, f)$, and $G_{16}(p, f)$ from the choice of modular square root $f$ of $-1$;
- explicit computation of the involution-generated subgroup in $G_4$, $G_{13}$, and $G_{16}$, showing that it has index $2$ and cardinality $2p^2$ (and in particular at least $2p^2$).

**Main declarations**

- `PresentedGroup.SemidirectThreeGen`, `PresentedGroup.presentedThreeGenMulEquiv`: generic cyclic $\mathbb{Z}/4\mathbb{Z}$ three-generator semidirect-product equivalence.
- `PresentedGroup.iiamsG11Aut`, `PresentedGroup.SemidirectG11`, `PresentedGroup.iiamsG11MulEquiv`, `PresentedGroup.iiamsG13Aut`, `PresentedGroup.SemidirectG13`, `PresentedGroup.iiamsG13MulEquiv`, `PresentedGroup.iiamsG14Aut`, `PresentedGroup.SemidirectG14`, `PresentedGroup.iiamsG14MulEquiv`, `PresentedGroup.iiamsG15Aut`, `PresentedGroup.SemidirectG15`, `PresentedGroup.iiamsG15MulEquiv`, `PresentedGroup.iiamsG16Aut`, `PresentedGroup.SemidirectG16`, `PresentedGroup.iiamsG16MulEquiv`: concrete semidirect-product models and group isomorphisms for $G_{11}, G_{13}, G_{14}, G_{15}, G_{16}$.
- `PresentedGroup.IiamsG4.finite`, `PresentedGroup.IiamsG4.natCard_eq`, `PresentedGroup.IiamsG4.orderOf_z`, `PresentedGroup.IiamsG4.exists_orderOf_eq_four`, `PresentedGroup.IiamsG11.finite`, `PresentedGroup.IiamsG11.natCard_eq`, `PresentedGroup.IiamsG11.orderOf_z`, `PresentedGroup.IiamsG11.exists_orderOf_eq_four`, `PresentedGroup.IiamsG13.finite`, `PresentedGroup.IiamsG13.natCard_eq`, `PresentedGroup.IiamsG13.orderOf_z`, `PresentedGroup.IiamsG13.exists_orderOf_eq_four`, `PresentedGroup.IiamsG14.finite`, `PresentedGroup.IiamsG14.natCard_eq`, `PresentedGroup.IiamsG14.orderOf_z`, `PresentedGroup.IiamsG14.exists_orderOf_eq_four`, `PresentedGroup.IiamsG15.finite`, `PresentedGroup.IiamsG15.natCard_eq`, `PresentedGroup.IiamsG15.orderOf_z`, `PresentedGroup.IiamsG15.exists_orderOf_eq_four`, `PresentedGroup.IiamsG16.finite`, `PresentedGroup.IiamsG16.natCard_eq`, `PresentedGroup.IiamsG16.orderOf_z`, `PresentedGroup.IiamsG16.exists_orderOf_eq_four`.
- `PresentedGroup.IiamsG4.nonempty_mulEquiv`, `PresentedGroup.IiamsG14.nonempty_mulEquiv`, `PresentedGroup.IiamsG15.nonempty_mulEquiv`, `PresentedGroup.IiamsG16.nonempty_mulEquiv`: independence of $f$.
- `PresentedGroup.IiamsG4.natCard_closure_involutions_eq`, `PresentedGroup.IiamsG4.two_mul_sq_le_natCard_closure_involutions`, `PresentedGroup.IiamsG13.natCard_closure_involutions_eq`, `PresentedGroup.IiamsG13.two_mul_sq_le_natCard_closure_involutions`, `PresentedGroup.IiamsG16.natCard_closure_involutions_eq`, `PresentedGroup.IiamsG16.two_mul_sq_le_natCard_closure_involutions`: involution-closure cardinalities and lower bounds.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for semidirect-product models and structural properties of Iiams' three-generator groups of order 4p^2. (79 declarations; Iiams 1995; Smith 1995)

**Sources**: [Lander 1983](https://doi.org/10.1017/cbo9780511662164), *Symmetric Designs*; [de Launey & Flannery 2011](https://doi.org/10.1090/surv/175), *Algebraic Design Theory*; [Iiams 1995](https://doi.org/10.1016/0097-3165(95)90064-0), *On difference sets in groups of order 4p^2*; [Smith 1995](https://doi.org/10.1016/0097-3165(95)90084-5), *Non-abelian Hadamard difference sets*


### The McFarland–Iiams Classification of Menon Difference Set Groups of Order $4p^2$

`PaperLib.Combinatorics.MenonDifferenceSet.IiamsPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/IiamsPillar.lean) · 25 public theorems · 0 definitions · 654 lines

This module proves the McFarland–Iiams classification of finite groups of order $4p^2$ ($p \ge 5$ prime) admitting Menon difference sets completely under standard Lean axioms, together with its structural and abelian-nonexistence corollaries, the DRAD-to-Menon bridge, unconditional generator-order obstructions, non-commutativity proofs, and hypothesis-sharpness counterexamples at $p = 3$ and $p = 5$:

1. **DRAD-to-Menon bridge, generator orders, non-commutativity, and sharpness witnesses**:
- `Finset.IsDradDifferenceSet.exists_pos_menon_params` and `Finset.IsDradDifferenceSet.isMenonDifferenceSet`: every `(v, k, l)`-DRAD difference set has Menon parameters `(4n^2, 2n^2 - n, n^2 - n)` with `|H| = 2n` (`n > 0`) and is therefore a Menon difference set.
- `PresentedGroup.IiamsG4.orderOf_z_eq_four`, `PresentedGroup.IiamsG11.orderOf_z_eq_four`, `PresentedGroup.IiamsG13.orderOf_z_eq_four`, `PresentedGroup.IiamsG14.orderOf_z_eq_four`, `PresentedGroup.IiamsG15.orderOf_z_eq_four`, `PresentedGroup.IiamsG16.orderOf_z_eq_four`: unconditional proof that $\mathrm{ord}(z) = 4$ for all $p, f \in \mathbb{N}$ via the canonical quotient homomorphism onto `Multiplicative (ZMod 4)`, together with the isomorphism obstructions `PresentedGroup.not_nonempty_mulEquiv_iiams_of_forall_orderOf_ne_four` and `PresentedGroup.not_nonempty_mulEquiv_iiams_of_pow_eq_one`.
- `PresentedGroup.IiamsG4.exists_mul_ne`, `PresentedGroup.IiamsG11.exists_mul_ne`, `PresentedGroup.IiamsG13.exists_mul_ne`, `PresentedGroup.IiamsG14.exists_mul_ne`, `PresentedGroup.IiamsG15.exists_mul_ne`, `PresentedGroup.IiamsG16.exists_mul_ne`: explicit non-commutativity of all six Iiams group families for every odd prime $p$.
- `Finset.menon36MulSet_sharpness_prime_three` and `Finset.singleton_sharpness_non_menon_prime_five`: sharpness counterexamples demonstrating that the classification fails at $p = 3$ (`G₃₆ = (ℤ/2ℤ)² × (ℤ/3ℤ)²` with McFarland's `(36, 15, 6)` Menon difference set) and fails at $p = 5$ if the Menon parameter hypothesis is weakened to `Finset.IsMulDifferenceSet` (`G₁₀₀ = (ℤ/25ℤ) × (ℤ/2ℤ)²` with the singleton `(100, 1, 0)`-difference set).
2. **Main theorem (`Finset.IsMenonDifferenceSet.iiams_classification_four_mul_prime_sq`)**: for every prime $p \ge 5$ and finite group $G$ of order $4p^2$ containing a Menon difference set, either $p \equiv 1 \pmod 4$ and $G \simeq^* G_{11}(p)$, or $G$ is isomorphic to one of $G_4(p, f)$ ($(f^2 + 1) \bmod p^2 = 0$), $G_{13}(p)$, or $G_{14}(p, f), G_{15}(p, f), G_{16}(p, f)$ ($(f^2 + 1) \bmod p = 0$). Proved unconditionally by combining the $16$-family group classification of order $4p^2$ (`GroupClassification`) with the nonexistence proofs for $G_1, G_2, G_3, G_5$ (`ExcludedFamilies`), $G_6, G_7, G_8, G_9$ and $G_{11}$ at $p \equiv 3 \pmod 4$ (`ElementaryExcluded`), and $G_{10}, G_{12}$ (`CyclicFourExcluded`).
3. **Corollaries**:
- `Finset.IsMulDifferenceSet.iiams_classification_four_mul_prime_sq_sub` and `Finset.IsMulDifferenceSet.iiams_classification_four_mul_prime_sq_add`: direct specializations to `(4p^2, 2p^2 - p, p^2 - p)`- and `(4p^2, 2p^2 + p, p^2 + p)`-difference sets.
- `Finset.IsMenonDifferenceSet.nonempty_mulEquiv_iiamsG13_of_mod_four_eq_three`: when $p \ge 5$ is prime and $p \equiv 3 \pmod 4$, every group of order $4p^2$ admitting a Menon difference set is isomorphic to $G_{13}(p)$.
- `Finset.IsMenonDifferenceSet.exists_mul_ne_of_four_mul_prime_sq`, `Finset.IsMenonDifferenceSet.not_exists_of_commGroup_four_mul_prime_sq`, and `Finset.IsAddMenonDifferenceSet.not_exists_of_addCommGroup_four_mul_prime_sq`: McFarland's abelian nonexistence theorem for groups of order $4p^2$ ($p \ge 5$ prime).

**Main declarations**

- `Finset.IsDradDifferenceSet.exists_pos_menon_params`
- `Finset.IsDradDifferenceSet.isMenonDifferenceSet`
- `PresentedGroup.IiamsG4.orderOf_z_eq_four`, `PresentedGroup.IiamsG11.orderOf_z_eq_four`, `PresentedGroup.IiamsG13.orderOf_z_eq_four`, `PresentedGroup.IiamsG14.orderOf_z_eq_four`, `PresentedGroup.IiamsG15.orderOf_z_eq_four`, `PresentedGroup.IiamsG16.orderOf_z_eq_four`
- `PresentedGroup.not_nonempty_mulEquiv_iiams_of_forall_orderOf_ne_four`, `PresentedGroup.not_nonempty_mulEquiv_iiams_of_pow_eq_one`
- `PresentedGroup.IiamsG4.exists_mul_ne`, `PresentedGroup.IiamsG11.exists_mul_ne`, `PresentedGroup.IiamsG13.exists_mul_ne`, `PresentedGroup.IiamsG14.exists_mul_ne`, `PresentedGroup.IiamsG15.exists_mul_ne`, `PresentedGroup.IiamsG16.exists_mul_ne`
- `Finset.menon36MulSet_sharpness_prime_three`, `Finset.singleton_sharpness_non_menon_prime_five`
- `Finset.IsMenonDifferenceSet.iiams_classification_four_mul_prime_sq`
- `Finset.IsMulDifferenceSet.iiams_classification_four_mul_prime_sq_sub`, `Finset.IsMulDifferenceSet.iiams_classification_four_mul_prime_sq_add`
- `Finset.IsMenonDifferenceSet.nonempty_mulEquiv_iiamsG13_of_mod_four_eq_three`
- `Finset.IsMenonDifferenceSet.exists_mul_ne_of_four_mul_prime_sq`, `Finset.IsMenonDifferenceSet.not_exists_of_commGroup_four_mul_prime_sq`, `Finset.IsAddMenonDifferenceSet.not_exists_of_addCommGroup_four_mul_prime_sq`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for McFarland-Iiams classification of finite groups of order 4p^2 admitting Menon difference sets and abelian nonexistence. (25 declarations; Iiams 1995; McFarland 1990; Arasu, Davis, Jedwab & Sehgal 1993; Chen 1997)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9781139507660), *Design Theory*; [Hughes & Piper 1985](https://doi.org/10.1017/cbo9780511566066), *Design Theory*; [Iiams 1995](https://doi.org/10.1016/0097-3165(95)90064-0), *On difference sets in groups of order 4p^2*; [McFarland 1990](https://doi.org/10.1016/0097-3165(90)90009-l), *Sub-difference sets of Hadamard difference sets*; [Arasu, Davis, Jedwab & Sehgal 1993](https://doi.org/10.1016/0097-3165(93)90101-d), *New constructions of Menon difference sets*; [Chen 1997](https://doi.org/10.1006/ffta.1997.0184), *On the Existence of Abelian Hadamard Difference Sets and a New Family of Difference Sets*; [Wilson & Xiang 1997](https://doi.org/10.1006/jcta.1996.2740), *Constructions of Hadamard Difference Sets*


### One-Dimensional Projection Obstruction and Mod-4/Mod-8 Case-(B) Parity Analysis

`PaperLib.Combinatorics.MenonDifferenceSet.ParabolaModFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/ParabolaModFour.lean) · 21 public theorems · 5 definitions · 867 lines

This module establishes the prime-order one-dimensional projection autocorrelation obstruction `Finset.not_exists_zero_proj_autocorr_prime` together with the mod-8 line-projection parity and mod-4 autocorrelation identities for the Case-(B) parabolic configuration on `ZMod p × ZMod p` (`p ≥ 5` prime). All proofs use standard Lean axioms.

**Main declarations**

- `Finset.not_exists_zero_proj_autocorr_prime`: no integer function on `ZMod p` (`p ≥ 5` prime) with `a 0 ∈ {1, -1}`, `|∑ u, a u| = p`, and flat autocorrelation `∑ u, a u * a (u - g) = p^2 δ_{g,0}` exists.
- `Finset.CaseBParabola.lineCount`, `Finset.CaseBParabola.abs_sum_A_eq`, `Finset.CaseBParabola.false_of_rowSum_C_eq_zero`, `Finset.CaseBParabola.false_of_colSum_C_eq_zero`, `Finset.CaseBParabola.c_lineProj_mod8`, and `Finset.CaseBParabola.autocorr_C_mod4`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for prime-order one-dimensional projection autocorrelation obstructions and mod-4/mod-8 parity identities for Case-(B) Menon sets. (21 declarations; Iiams 1995; Jedwab 1992; Arasu, Davis & Jedwab 1995)

**Sources**: [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Baumert 1971](https://doi.org/10.1007/bfb0061260), *Cyclic Difference Sets*; [Iiams 1995](https://doi.org/10.1016/0097-3165(95)90064-0), *On difference sets in groups of order 4p^2*; [Jedwab 1992](https://doi.org/10.1007/bf00124209), *Generalized perfect arrays and Menon difference sets*; [Arasu, Davis & Jedwab 1995](https://doi.org/10.1007/bf01299738), *A nonexistence result for abelian Menon difference sets using perfect binary arrays*


### Case-(B) Parabolic Autocorrelation Obstruction on $(\mathbb{Z}/p\mathbb{Z})^2$

`PaperLib.Combinatorics.MenonDifferenceSet.ParabolaObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/ParabolaObstruction.lean) · 1 public theorems · 0 definitions · 1,004 lines

This module completes the two-dimensional Case-(B) parabolic autocorrelation obstruction in $\mathbb{Z}[\mathbb{Z}/p\mathbb{Z} \times \mathbb{Z}/p\mathbb{Z}]$ for every prime $p \ge 5$ across both congruence branches $p \equiv 1 \pmod{4}$ and $p \equiv 3 \pmod{4}$, building on the mod-4/mod-8 parity analysis in `PaperLib.Combinatorics.MenonDifferenceSet.ParabolaModFour`. All proofs use standard Lean axioms.

**Main declarations**

- `Finset.not_exists_caseB_parabola_autocorr`: for every prime `p ≥ 5`, no pair of `{0, ±1}`-valued functions `A, C` on `(ZMod p) × (ZMod p)` supported on the punctured grid `{(x, y) | x ≠ 0 ∧ y ≠ 0} ∪ {(0, 0)}` and on the multiplicity-`1` locus of a `3`-line-free parabolic family of `p - 1` affine lines can satisfy `(A * A^{(-1)} + C * C^{(-1)})(g) = p^2 δ_{g,0}`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for two-dimensional Case-(B) parabolic autocorrelation obstruction in the group ring of (Z/pZ)^2. (1 declaration; Iiams 1995; Davis 1991; Arasu, Davis & Jedwab 1995)

**Sources**: [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Baumert 1971](https://doi.org/10.1007/bfb0061260), *Cyclic Difference Sets*; [Iiams 1995](https://doi.org/10.1016/0097-3165(95)90064-0), *On difference sets in groups of order 4p^2*; [Davis 1991](https://doi.org/10.1016/0097-3165(91)90050-q), *Difference sets in abelian 2-groups*; [Arasu, Davis & Jedwab 1995](https://doi.org/10.1007/bf01299738), *A nonexistence result for abelian Menon difference sets using perfect binary arrays*


### General Metacyclic and Three-Generator Semidirect Presentations

`PaperLib.Combinatorics.MenonDifferenceSet.PresentedGroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MenonDifferenceSet/PresentedGroups.lean) · 119 public theorems · 59 definitions · 1,432 lines

This module develops general finite group presentations in `PresentedGroup` together with cyclic semidirect-product models over `ZMod`, and specializes them to the six presented group families arising in the classification of Menon difference sets of order $4p^2$.

**Public declarations** (extracted from source; the module docstring lists none)

`hom_ext_fin`, `metacyclicRels`, `mem_metacyclicRels_iff`, `MetacyclicPres`, `x`, `z`, `x_pow`, `z_pow`, `z_inv_mul_x_mul_z`, `hom_ext`, `lift`, `lift_x`, `lift_z`, `abelianTwoGenSemidirectRels`, `mem_abelianTwoGenSemidirectRels_iff`, `AbelianTwoGenSemidirectPres`, `x`, `y`, `z`, `x_pow`, `y_pow`, `mul_comm_x_y`, `commute_x_y`, `z_pow`, `z_inv_mul_x_mul_z`, `z_inv_mul_y_mul_z`, `hom_ext`, `lift`, `lift_x`, `lift_y`, `lift_z`, `zmodPowHom`, `zmodPowHom_ofAdd_one`, `zmodPowHom_ofAdd_neg_one`, `zmodPowHom_ofAdd_natCast`, `monoidHom_ext_zmod`, `zmodProdPowHom`, `zmodProdPowHom_ofAdd_fst`, `zmodProdPowHom_ofAdd_snd`, `monoidHom_ext_zmodProd` …

**Literature-linked results**

- *theorem, close match* — Universal properties, defining relations, semidirect product isomorphisms, and Menon difference set specializations. (119 declarations; Iiams 1995; Smith 1995)

**Sources**: [Lander 1983](https://doi.org/10.1017/cbo9780511662164), *Symmetric Designs*; [de Launey & Flannery 2011](https://doi.org/10.1090/surv/175), *Algebraic Design Theory*; [Iiams 1995](https://doi.org/10.1016/0097-3165(95)90064-0), *On difference sets in groups of order 4p^2*; [Smith 1995](https://doi.org/10.1016/0097-3165(95)90084-5), *Non-abelian Hadamard difference sets*


