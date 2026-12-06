# Character Table

Area `PaperLib.RepresentationTheory.CharacterTable` of DeepMind's PaperLib: 13 modules, 355 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrauerPair` | 43 | Character-Table Isomorphisms, Structural Invariants, and the $D_4$--$Q_8$ Brauer Pair |
| `Center` | 42 | Scalar-Action Centers, Extremal Character Norms, and Center Recovery |
| `Constituents` | 42 | Irreducible Constituents and Normal-Subgroup Linear Induction |
| `DefectZero` | 12 | Characters of `p`-Defect Zero and Prime-Pair Divisibility in Simple Groups |
| `Determinant` | 28 | Orthogonality Inverse, Signed Determinant Square, and Commuting Probability |
| `FrobeniusFormula` | 22 | The General $r$-Tuple Frobenius Character Formula |
| `HaradaNumber` | 15 | Harada's Number and the Harada–Chigira Conjectures |
| `Ito` | 21 | Schur's Center-Index Bounds, Central-Type Character Equality, and Itô's Degree Theorem |
| `LinearDegree` | 39 | Abelianization Characters, Degree-One Character Rows, and Derived-Subgroup Recovery |
| `PGroupExtension` | 13 | Prime-Power Character Vanishing and Clifford–Determinant $p$-Group Extensions |
| `RationalCharacter` | 17 | Commuting Probability via Irreducible Characters and Rational Cyclic Class Functions |
| `Thompson` | 4 | Thompson's Character-Degree Normal $p$-Complement Theorem |
| `VanishingElement` | 57 | Vanishing Elements, Rational Elements, and Class-Sum Units |

### Character-Table Isomorphisms, Structural Invariants, and the $D_4$--$Q_8$ Brauer Pair

`PaperLib.RepresentationTheory.CharacterTable.BrauerPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/BrauerPair.lean) · 43 public theorems · 6 definitions · 933 lines

Two finite groups `G` and `H` have **isomorphic character tables** over an algebraically closed field `k` (in which `|G|` and `|H|` are invertible) when there exist a bijection `rowEquiv` of row indices and a bijection `classEquiv` of conjugacy classes matching all entries of `TauCeti.characterTable`: `characterTable k H (rowEquiv i) (classEquiv C) = characterTable k G i C`.

**Main declarations**

- `TauCeti.CharacterTableIso`: bundled isomorphism between `TauCeti.characterTable k G` and `TauCeti.characterTable k H`, consisting of `rowEquiv`, `classEquiv`, and the entrywise agreement law `characterTable_apply_eq`, together with `submatrix_characterTable` and `card_conjClasses_eq`.
- `TauCeti.CharacterTableIso.refl`, `TauCeti.CharacterTableIso.symm`, `TauCeti.CharacterTableIso.trans`, and `TauCeti.CharacterTableIso.ofMulEquiv`: equivalence operations on character-table isomorphisms and functoriality from group isomorphisms `G ≃* H`.
- `TauCeti.CharacterTableIso.characterDegree_rowEquiv`, `TauCeti.CharacterTableIso.classEquiv_mk_one`, and `TauCeti.CharacterTableIso.classEquiv_one`: automatic preservation of character degrees and the identity conjugacy class over `ℂ`.
- `TauCeti.CharacterTableIso.card_eq`, `TauCeti.CharacterTableIso.card_carrier_classEquiv`, and `TauCeti.CharacterTableIso.card_centralizer_eq`: preservation of group order, conjugacy-class sizes, and centralizer orders over `ℂ`.
- `TauCeti.CharacterTableIso.classEquiv_inv` and `TauCeti.CharacterTableIso.isRealClass_classEquiv_iff`: preservation of conjugacy-class inversion and real conjugacy classes (`TauCeti.IsRealClass`) over `ℂ`.
- `TauCeti.CharacterTableIso.mem_ker_iff`, `TauCeti.CharacterTableIso.mem_scalarCenter_iff`, `TauCeti.CharacterTableIso.card_ker_eq`, `TauCeti.CharacterTableIso.card_scalarCenter_eq`, `TauCeti.CharacterTableIso.mem_commutator_iff`, `TauCeti.CharacterTableIso.card_commutator_eq`, `TauCeti.CharacterTableIso.card_abelianization_eq`, `TauCeti.CharacterTableIso.mem_center_iff`, `TauCeti.CharacterTableIso.card_center_eq`, `TauCeti.CharacterTableIso.isMulCommutative_iff`, `TauCeti.CharacterTableIso.commutator_eq_top_iff`, and `TauCeti.CharacterTableIso.isSimpleGroup_iff`: preservation of representation kernels, scalar-action centers, derived subgroups, abelianization orders, centers, commutativity, perfectness, and group simplicity over `ℂ`.
- `TauCeti.nonempty_characterTableIso_dihedralGroupFour_quaternionGroupTwo`, `TauCeti.isEmpty_characterTableIso_dihedralGroupFour_zmodEight`, `TauCeti.card_orderOf_eq_four_dihedralGroupFour`, `TauCeti.card_orderOf_eq_four_quaternionGroupTwo`, `TauCeti.card_orderOf_eq_two_dihedralGroupFour`, `TauCeti.card_orderOf_eq_two_quaternionGroupTwo`, `TauCeti.isEmpty_mulEquiv_dihedralGroupFour_quaternionGroupTwo`, and `TauCeti.exists_orderOf_ne_of_characterTableIso_dihedralGroupFour_quaternionGroupTwo`: the `DihedralGroup 4`--`QuaternionGroup 2` Brauer pair, non-isomorphism with `Multiplicative (ZMod 8)`, and non-invariance of element orders across every complex character-table isomorphism between `DihedralGroup 4` and `QuaternionGroup 2`.

**Literature-linked results**

- *theorem, exact match* — Invariance of structural group properties under character-table isomorphism (Brauer's problem perspective) and the non-isomorphic Brauer pair D₄ and Q₈ sharing the same complex character table despite differing element-order counts. (14 declarations; Isaacs 1976; James & Liebeck 2001; Navarro 2018)

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [James & Liebeck 2001](https://doi.org/10.1017/cbo9780511814532), *Representations and Characters of Groups*; [Navarro 2018](https://doi.org/10.1017/9781108552790), *Character Theory and the McKay Conjecture*; [Huppert 1998](https://doi.org/10.1515/9783110809237), *Character Theory of Finite Groups*


### Scalar-Action Centers, Extremal Character Norms, and Center Recovery

`PaperLib.RepresentationTheory.CharacterTable.Center` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/Center.lean) · 42 public theorems · 5 definitions · 738 lines

Let `k` be a commutative semiring, `G` a group, and `V` a left `k`-module carrying a `k`-linear representation `ρ : Representation k G V`. While the representation kernel `ρ.ker` consists of group elements acting as `1 : Module.End k V`, the **scalar-action center** `ρ.scalarCenter` consists of all group elements acting by invertible homotheties `(u : k) • 1` (`u : kˣ`).

**Main declarations**

- `Representation.scalarCenter` and `FDRep.scalarCenter`: the normal subgroup of `G` consisting of group elements acting by unit scalar multiples of the identity operator.
- `Representation.ker_le_scalarCenter`, `Representation.commute_apply_of_mem_scalarCenter`, `Representation.commutatorElement_mem_ker_of_mem_scalarCenter`: containment of `ρ.ker`, commutation of scalar-central operators with all `ρ x`, and triviality of commutators modulo `ρ.ker`.
- `Representation.scalarCenter_eq_of_equiv`, `FDRep.scalarCenter_eq_of_iso`, `Representation.scalarCenter_charTwist`, `Representation.scalarCenter_ofLinearCharacter`, `Representation.scalarCenter_trivial`: invariance under linear equivalence and character twisting, and evaluation on one-dimensional and trivial representations.
- `Representation.mem_scalarCenter_iff_exists_smul`: over a field `k`, `g ∈ ρ.scalarCenter` holds if and only if `ρ g = c • 1` for some arbitrary scalar `c : k`.
- `Representation.scalarCenterHom` and `Representation.scalarCenterQuotientHom`: when `V` is nontrivial over a field `k`, the homomorphism `ρ.scalarCenter →* kˣ` extracting the unique unit scalar of `ρ g`, its kernel identification `ρ.ker.comap ρ.scalarCenter.subtype`, its injective quotient homomorphism into `kˣ`, cyclicity `Representation.isCyclic_scalarCenter_quotient` for finite `G`, and trace character formula `Representation.char_apply_of_mem_scalarCenter`.
- `Representation.mem_scalarCenter_iff_norm_char_eq_finrank`, `Representation.mem_scalarCenter_iff_norm_char_eq_norm_char_one`, `FDRep.mem_scalarCenter_iff_norm_char_eq`, `FDRep.coe_scalarCenter`, `FDRep.scalarCenter_eq_scalarCenter_of_char_eq`, and `FDRep.coe_iInf_scalarCenter`: complex character-norm criteria for `Z(ρ)` on elements of finite order and torsion groups.
- `Representation.center_le_scalarCenter`, `TauCeti.iInf_ker_irreducibleRepresentation`, and `TauCeti.iInf_scalarCenter_irreducibleRepresentation`: Schur inclusion `Z(G) ≤ Z(ρ)` for finite-dimensional irreducible representations over algebraically closed fields, common-kernel faithfulness of the enumerated irreducible representations via Wedderburn blocks, and exact recovery `⨅ i, (irreducibleRepresentation k i).scalarCenter = Subgroup.center G`.
- `TauCeti.mem_center_iff_forall_norm_irreducibleCharacter_eq`, `TauCeti.mem_center_iff_forall_norm_characterTable_eq`, `TauCeti.sum_characterTable_mul_conj_mk_self_eq_card_centralizer`, `TauCeti.sum_norm_sq_irreducibleCharacter_eq_card_centralizer`, and `TauCeti.mem_center_iff_sum_norm_sq_irreducibleCharacter_eq_card`: complex character-table criteria for `Z(G)` and column-orthogonality formulas for `|C_G(g)|`.
- `TauCeti.exists_irreducibleRepresentation_dihedralGroupFour_ker_lt_scalarCenter` and `TauCeti.center_lt_scalarCenter_trivial_dihedralGroupFour`: concrete strict-inclusion witnesses `ker(ρ) < Z(ρ)` and `Z(G) < Z(ρ_χ)` on `DihedralGroup 4`.

**Literature-linked results**

- *theorem, exact match* — Column orthogonality recovery of |C_G(g)| = ∑_χ |χ(g)|² and recovery of the group center Z(G) = ⋂_χ Z(χ) directly from the character table. (8 declarations; Isaacs 1976; James & Liebeck 2001; Serre 1977)

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [James & Liebeck 2001](https://doi.org/10.1017/cbo9780511814532), *Representations and Characters of Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Huppert 1998](https://doi.org/10.1515/9783110809237), *Character Theory of Finite Groups*


### Irreducible Constituents and Normal-Subgroup Linear Induction

`PaperLib.RepresentationTheory.CharacterTable.Constituents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/Constituents.lean) · 42 public theorems · 2 definitions · 1,054 lines

This module develops the set of **irreducible constituents** of a function `f : G → k` on a finite group `G` over a field `k`, together with character-theoretic conjugation, irreducibility, equivalence, self-product decomposition, and abelian-quotient constituent formulas for linear characters induced from a normal subgroup `N ⊴ G`.

**Main declarations**

- `TauCeti.irreducibleConstituents`: the set of irreducible characters `χ ∈ irreducibleCharacters k G` having nonzero character pairing `(Nat.card G : k)⁻¹ * ∑ g : G, f g * χ g⁻¹ ≠ 0` with `f`, with `TauCeti.irreducibleConstituents_def`, `TauCeti.mem_irreducibleConstituents_iff`, `TauCeti.irreducibleConstituents_subset_irreducibleCharacters`, `TauCeti.irreducibleConstituents_zero`, `TauCeti.finite_irreducibleConstituents`, `TauCeti.irreducibleConstituents_eq_singleton_of_mem`, `TauCeti.card_irreducibleConstituents_of_mem`, `TauCeti.mem_irreducibleConstituents_character_iff`, `TauCeti.mem_irreducibleConstituents_character_iff_finrank`, `TauCeti.irreducibleConstituents_add_character`, `TauCeti.irreducibleConstituents_sum_character`, `TauCeti.irreducibleConstituents_sum_of_exists_fdRep`, and `TauCeti.disjoint_irreducibleConstituents_of_apply_one_ne`.
- `TauCeti.conjLinearChar`: the conjugate linear character `g • λ` on a normal subgroup `N ⊴ G` given by `n ↦ λ (g⁻¹ n g)`, with `TauCeti.conjLinearChar_def`, `TauCeti.conjLinearChar_apply`, `TauCeti.conjLinearChar_one`, `TauCeti.conjLinearChar_mul`, `TauCeti.conjLinearChar_eq_self_of_mem`, `TauCeti.conjLinearChar_one_char`, `TauCeti.conjLinearChar_inv`, and `TauCeti.conjLinearChar_mul_char`.
- `TauCeti.character_indFDRep_ofLinearCharacter_apply_mem`, `TauCeti.character_indFDRep_ofLinearCharacter_apply_one`, `TauCeti.character_indFDRep_ofLinearCharacter_conj`, and `TauCeti.characterPairing_indFDRep_ofLinearCharacter`: character evaluation, conjugation invariance, and Mackey-type pairing formula for linear characters induced from `N ⊴ G`.
- `TauCeti.indFDRep_ofLinearCharacter_mem_irreducibleCharacters_iff` and `TauCeti.character_indFDRep_ofLinearCharacter_eq_iff`: Isaacs's irreducibility and conjugate-equivalence criteria for linear characters induced from a normal subgroup `N ⊴ G`.
- `TauCeti.star_character_indFDRep_ofLinearCharacter` and `TauCeti.character_indFDRep_ofLinearCharacter_mul_star`: self-product decomposition `χ * star χ = ∑ t : G ⧸ N, Ind_N^G (t.out • λ * λ⁻¹)` over `ℂ`.
- `TauCeti.apply_one_eq_one_of_mem_irreducibleConstituents_indFDRep_one` and `TauCeti.card_irreducibleConstituents_indFDRep_one_of_isMulCommutative`: when `G ⧸ N` is abelian, every irreducible constituent of `(1_N)^G` has degree `1` and there are `N.index` of them.
- `TauCeti.dihedralThree_trivial_constituents_witness`, `TauCeti.indFDRep_ofLinearCharacter_dihedralThree_mem_irreducibleCharacters`, `TauCeti.card_irreducibleConstituents_indFDRep_dihedralThree_mul_star`, and `TauCeti.exists_nontrivial_linearChar_dihedralThree_witness`: domain-authentic `[Nontrivial]` witnesses on `DihedralGroup 3` (order `6`) with rotation subgroup `dihedralRotations 3` of order `3` and index `2`.

**Literature-linked results**

- *theorem, exact match* — Mackey/Clifford irreducibility and equivalence criteria for characters induced from linear characters of normal subgroups, and constituent enumeration for abelian quotients. (7 declarations; Isaacs 1976; Clifford 1937; Serre 1977)

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Clifford 1937](https://doi.org/10.2307/1968599), *Representations Induced in an Invariant Subgroup*; [James & Liebeck 2001](https://doi.org/10.1017/cbo9780511814532), *Representations and Characters of Groups*


### Characters of `p`-Defect Zero and Prime-Pair Divisibility in Simple Groups

`PaperLib.RepresentationTheory.CharacterTable.DefectZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/DefectZero.lean) · 12 public theorems · 0 definitions · 697 lines

Let `G` be a finite group and `p` a prime. An irreducible complex character `χ` of `G` has **`p`-defect zero** when `p ∤ |G| / χ(1)` (equivalently, the `p`-part `|G|_p = p^{v_p(|G|)}` of the group order divides `χ(1)`). **Isaacs' Theorem 8.17** asserts that every complex irreducible character of `p`-defect zero vanishes on all `p`-singular elements (`p ∣ orderOf g`).

**Main declarations**

- `Group.IsNilpotent.exists_normal_subgroup_not_dvd_orderOf`, `TauCeti.IsElementary.exists_normal_subgroup_not_dvd_orderOf`: existence of the normal Hall `p'`-subgroup `{x | ¬ p ∣ orderOf x}` of index `p ^ (Nat.card E).factorization p`.
- `Representation.character_eq_zero_of_not_dvd_card_div_finrank`, `Representation.character_eq_zero_of_ordProj_dvd_finrank`, `FDRep.character_eq_zero_of_not_dvd_card_div_finrank`, `CharacterTable.irreducibleCharacter_eq_zero_of_not_dvd_card_div_degree`, `CharacterTable.irreducibleCharacter_eq_zero_of_ordProj_dvd_degree`: vanishing of complex irreducible characters of `p`-defect zero on `p`-singular elements.
- `CharacterTable.exists_irreducibleCharacter_prime_mul_prime_dvd_card_div_degree`: for a finite nonabelian simple group `G` and distinct primes `p, q ∣ |G|`, existence of an irreducible complex character of degree `> 1` with `p * q ∣ |G| / χ(1)`.
- `CharacterTable.exists_defectZero_two_irreducibleCharacter_dihedralGroup_three`, `Representation.exists_not_character_eq_zero_of_dvd_card_div_finrank`, `CharacterTable.not_exists_irreducibleCharacter_two_mul_three_dvd_dihedralGroup_three`, `CharacterTable.exists_irreducibleCharacter_six_dvd_card_div_degree_alternating_five`: concrete base witnesses and sharpness counterexamples under standard Lean axioms on `DihedralGroup 3`, `Multiplicative (ZMod 2)`, and `alternatingGroup (Fin 5)`.

**Literature-linked results**

- *theorem, exact match* — Vanishing of p-defect-zero complex irreducible characters on all p-singular elements (p ∣ ord g) and prime-pair divisibility corollary for non-abelian finite simple groups (witnessed on A₅). (9 declarations; Isaacs 1976; Navarro 2018; Huppert 1998)

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Navarro 2018](https://doi.org/10.1017/9781108552790), *Character Theory and the McKay Conjecture*; [Huppert 1998](https://doi.org/10.1515/9783110809237), *Character Theory of Finite Groups*; Gorenstein 2007, *Finite Groups*


### Orthogonality Inverse, Signed Determinant Square, and Commuting Probability

`PaperLib.RepresentationTheory.CharacterTable.Determinant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/Determinant.lean) · 28 public theorems · 3 definitions · 745 lines

Flags: 1 formalization caveat

Let $G$ be a finite group with $r = |\mathrm{Cl}(G)|$ conjugacy classes, and let $k$ be an algebraically closed field in which $|G| \cdot 1_k$ is invertible. Because the ordinary character table $X_{k, G}$ (`TauCeti.characterTable k G`) has rows indexed by $\mathrm{Fin}\, r$ and columns indexed by $\mathrm{Cl}(G)$, Schur's first and second orthogonality relations assemble into an explicit two-sided matrix inverse $Y_{k, G}$ (`TauCeti.characterTableInv k G`), determine the square of the determinant of $X_{k, G}$ up to a sign governed by the non-real conjugacy classes of $G$, and combine with degree-one character enumeration to control the rational commuting probability $\mathrm{Pr}_{\mathrm{comm}}(G)$ (`commProb G`).

**Main declarations**

- `TauCeti.characterTableInv`: the orthogonality inverse matrix $Y_{k, G} \in \mathrm{Mat}_{\mathrm{Cl}(G) \times \mathrm{Fin}\, r}(k)$, with `TauCeti.characterTableInv_def`, `TauCeti.characterTableInv_apply`, and `TauCeti.characterTableInv_complex_apply`.
- `TauCeti.nonRealClassCount` and `TauCeti.nonRealClassPairs`: the count $n_{\mathrm{nr}}(G)$ of non-real conjugacy classes $C^{-1} \ne C$ and the count $s(G) = n_{\mathrm{nr}}(G) / 2$ of mutually inverse non-real class pairs, with `TauCeti.nonRealClassCount_eq_card_not_isRealClass` and `TauCeti.nonRealClassCount_eq_card_filter`.
- `TauCeti.characterTable_mul_characterTableInv`, `TauCeti.characterTableInv_mul_characterTable`, `TauCeti.isUnit_characterTable_submatrix`, `TauCeti.isUnit_det_characterTable_submatrix`, and `TauCeti.det_characterTable_submatrix_ne_zero`: two-sided orthogonality inversion and invertibility of square-reindexed character tables.
- `TauCeti.even_nonRealClassCount`, `TauCeti.two_mul_nonRealClassPairs`, `TauCeti.sign_inv_conjClasses`, `TauCeti.det_characterTable_submatrix_sq`, `TauCeti.det_characterTable_submatrix_sq_eq_nat_div`, `TauCeti.det_characterTable_submatrix_sq_eq`, and `TauCeti.exists_intCast_eq_det_characterTable_submatrix_sq`: parity of non-real classes, sign of class inversion, and the signed determinant-square formula.
- `TauCeti.four_mul_card_conjClasses_le`, `TauCeti.four_mul_card_conjClasses_eq_iff`, `TauCeti.commProb_le_one_fourth_mul_one_add_three_div`, `TauCeti.eight_mul_card_conjClasses_le_five_mul_card`, and `TauCeti.not_isMulCommutative_of_center_index_eq_four`: derived-subgroup class bounds and character-table commuting-probability bounds (with `commProb_le_five_eighths_of_not_isMulCommutative`, `commProb_eq_five_eighths_iff_index_center_eq_four`, and `DihedralGroup.commProb_four` re-exported from `PaperLib.GroupTheory.Commutator.CommutingProbability`).
- `TauCeti.nonRealClassPairs_multiplicative_zmod_three`, `TauCeti.det_characterTable_multiplicative_zmod_three_sq`, `TauCeti.nonRealClassPairs_dihedral_three`, and `TauCeti.commProb_dihedral_three`: concrete witnesses on $\mathrm{Multiplicative}(\mathbb{Z}/3\mathbb{Z})$ and $D_3$.

**Literature-linked results**

- *theorem, exact match* — Two-sided matrix inversion of the character table via Schur orthogonality and the exact signed-square formula det(X_G)² = (-1)^m ∏_C |C_G(C)| ∈ ℤ. (5 declarations; Isaacs 1976; James & Liebeck 2001)
- *theorem, exact match* — Gustafson's (1973) 5/8 bound on commuting probability (8 |Cl(G)| ≤ 5 |G| for every non-abelian finite group, sharp on D₄ and Q₈) and the sharper (1 + 3/[G : Z(G)])/4 inequality. (4 declarations; Gustafson 1973; Isaacs 1976)

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Gustafson 1973](https://doi.org/10.1080/00029890.1973.11993437), *What is the Probability that Two Group Elements Commute?*; [James & Liebeck 2001](https://doi.org/10.1017/cbo9780511814532), *Representations and Characters of Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### The General $r$-Tuple Frobenius Character Formula

`PaperLib.RepresentationTheory.CharacterTable.FrobeniusFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/FrobeniusFormula.lean) · 22 public theorems · 3 definitions · 766 lines

Let $G$ be a finite group, $r \in \mathbb{N}$, and $C_0, \dots, C_{r-1} \in \mathrm{Cl}(G)$ a tuple of conjugacy classes of $G$. For any $g \in G$, the set of **product-$g$ tuples** (`TauCeti.productEqTuples`) consists of all $r$-tuples $(x_0, \dots, x_{r-1}) \in G^r$ with $x_i \in C_i$ for every $i$ and ordered product $x_0 x_1 \cdots x_{r-1} = g$; taking $g = 1$ gives the **product-one tuples** (`TauCeti.productOneTuples`), generalizing `TauCeti.productOneTriples` from $r = 3$ to arbitrary tuple length $r$.

**Main declarations**

- `TauCeti.productEqTuples` and `TauCeti.productOneTuples`: the finite sets of $r$-tuples in prescribed conjugacy classes with prescribed ordered product $g$ (resp. $1$), with `TauCeti.productEqTuples_def`, `TauCeti.mem_productEqTuples`, `TauCeti.productOneTuples_def`, and `TauCeti.mem_productOneTuples`.
- `TauCeti.classTupleCount`: the class-invariant count of product-$g$ tuples for any $g \in K$, with `TauCeti.classTupleCount_mk`, `TauCeti.card_productEqTuples_eq_classTupleCount`, and `TauCeti.card_productOneTuples_eq_classTupleCount`.
- `TauCeti.classTupleCount_zero`, `TauCeti.classTupleCount_one`, `TauCeti.classTupleCount_two`, `TauCeti.classTupleCount_snoc`, `TauCeti.card_productOneTuples_two`, `TauCeti.card_productOneTuples_snoc`, `TauCeti.card_productOneTuples_three`, and `TauCeti.card_productOneTuples_three_rev`: small-length evaluations, the `Fin.snoc` recurrence, and the $r = 3$ bridge to `TauCeti.productOneTriples`.
- `TauCeti.sum_classTupleCount_mul_centralCharacterTable`: central character evaluation of the class-tuple counts.
- `TauCeti.classTupleCount_eq_sum_characterTable`, `TauCeti.classTupleCount_eq_sum_characterTable_of_one_le`, `TauCeti.card_productOneTuples_eq_sum_characterTable_zpow`, and `TauCeti.card_productOneTuples_eq_sum_characterTable`: the general $r$-tuple Frobenius character formulas.
- `TauCeti.card_productOneTuples_perm_three_swap_four` and `TauCeti.card_productOneTuples_perm_three_swap_three_one`: concrete nonzero ($27$) and vanishing ($0$) $4$-tuple witnesses on $S_3$.

**Literature-linked results**

- *theorem, exact match* — Frobenius's character formula N(C_0, ..., C_{r-1}; K) = (∏ |C_i| / |G|) ∑_χ (∏ χ(C_i)) χ(K⁻¹) / χ(1)^{r-1} and its product-one specialization. (6 declarations; Isaacs 1976; Serre 1977; Fulton & Harris 2004)

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [James & Liebeck 2001](https://doi.org/10.1017/cbo9780511814532), *Representations and Characters of Groups*


### Harada's Number and the Harada–Chigira Conjectures

`PaperLib.RepresentationTheory.CharacterTable.HaradaNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/HaradaNumber.lean) · 15 public theorems · 6 definitions · 510 lines

Flags: 1 formalization caveat

For a finite group $G$ with conjugacy classes $K_1, \dots, K_s$ and complex irreducible characters $\chi_1, \dots, \chi_s$, **Harada's number** is the positive rational number \[ h(G) := \frac{\prod_{i=1}^s |K_i|}{\prod_{i=1}^s \chi_i(1)} \in \mathbb{Q}_{>0}. \] In 2018, K. Harada conjectured that $h(G)$ is always an integer (**Harada's conjecture II**), and the stronger **Harada–Chigira conjecture** asserts that the derived-subgroup order $|[G, G]|$ divides $h(G)$, i.e., $h(G) / |[G, G]| \in \mathbb{Z}$.

**Main declarations**

- `Group.haradaNumber`: Harada's rational invariant $h(G)$ for a finite group $G$, with `Group.haradaNumber_def`, `Group.haradaNumber_eq_div`, `Group.haradaNumber_pos`, `Group.haradaNumber_ne_zero`, `Group.haradaNumber_congr`, `Group.haradaNumber_eq_one_of_isMulCommutative`, and `Group.haradaNumber_eq_one_of_subsingleton`.
- `Group.HaradaConjectureII`: Harada's conjecture II ($h(G) \in \mathbb{Z}$ for every finite group $G$), with `Group.haradaConjectureII_def`, `Group.haradaConjectureII_iff`, and `Group.haradaConjectureII_iff_type0`.
- `Group.HaradaChigiraConjecture`: the Harada–Chigira conjecture ($|[G, G]| \mid h(G)$ for every finite group $G$), with `Group.haradaChigiraConjecture_def`, `Group.haradaChigiraConjecture_iff`, `Group.haradaChigiraConjecture_iff_type0`, and `Group.HaradaChigiraConjecture.haradaConjectureII`.
- `Group.haradaNumber_dihedralGroup_four`: concrete non-abelian evaluation $h(\mathrm{DihedralGroup}\; 4) = 4$.

**Literature-linked results**

- *theorem, exact match* — Positivity, isomorphism invariance, h(A) = 1 for finite abelian groups, h(D₄) evaluation, and implication from the Harada-Chigira conjecture to Harada's conjecture II. (7 declarations; Sambale 2018; Ando & Aokage 2025)

**Sources**: [Sambale 2018](https://doi.org/10.1007/s11856-018-1772-3), *Remarks on Harada’s conjecture*; [Ando & Aokage 2025](https://doi.org/10.14492/hokmj/2023-770), *A combinatorial approach to Harada's conjecture II of the groups related to the symmetric groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*


### Schur's Center-Index Bounds, Central-Type Character Equality, and Itô's Degree Theorem

`PaperLib.RepresentationTheory.CharacterTable.Ito` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/Ito.lean) · 21 public theorems · 0 definitions · 679 lines

Over an algebraically closed field `k` of characteristic zero, the degrees of the finite-dimensional irreducible representations of a finite group `G` — and hence all character degrees `TauCeti.characterDegree k i` in `TauCeti.characterTable k G` — satisfy three progressively sharper structural constraints governed by scalar-acting and normal abelian subgroups:

1. **Scalar-subgroup divisibility and Schur's center-index bounds**: for every irreducible representation `ρ` (or simple `W : FDRep k G`), the degree divides `[G : H]` for every subgroup `H ≤ ρ.scalarCenter`, and in particular divides both `[G : ρ.scalarCenter]` and `[G : Subgroup.center G]` on every row of `TauCeti.characterTable k G`.
2. **Squared character-degree inequality and central-type vanishing criterion**: Frobenius reciprocity along the extracted scalar character `ρ.scalarCenterHom` bounds the squared degree by `dim_k(V) ^ 2 ≤ [G : ρ.scalarCenter] ≤ [G : Subgroup.center G]`; over `ℂ`, equality `characterDegree ℂ i ^ 2 = [G : Z(ρ_i)]` holds if and only if `irreducibleCharacter ℂ i` vanishes identically outside `(irreducibleRepresentation ℂ i).scalarCenter`.
3. **Clifford inertia scalar-center inclusion and Itô's theorem**: for any normal abelian subgroup `A ◁ G`, any simple `V : FDRep k A`, and any simple `U : FDRep k (TauCeti.inertia V)` lying over `V`, the subgroup `A.subgroupOf (TauCeti.inertia V)` lies inside `U.scalarCenter`. Combining Clifford surjectivity with scalar-center index divisibility yields an induction-free proof of Itô's theorem (`Module.finrank k W ∣ A.index` and `TauCeti.characterDegree k i ∣ A.index`), complemented by dihedral sharpness (`characterDegree k i ∣ 2` on `DihedralGroup n`, strictly improving `[D_6 : Z(D_6)] = 6` and `|D_6| = 12` on `DihedralGroup 6`) and symmetric-group counterexamples showing that neither normality nor commutativity of `A` can be omitted.

**Main declarations**

- `FDRep.finrank_dvd_index_of_le_scalarCenter`, `Representation.finrank_dvd_index_of_le_scalarCenter`, `Representation.characterDegree_dvd_index_scalarCenter`, `Representation.characterDegree_dvd_index_of_le_scalarCenter`, `Representation.characterDegree_dvd_index_center`: divisibility of irreducible dimensions and character-table row degrees by indices of subgroups of the scalar-action center and `Z(G)`.
- `FDRep.sq_finrank_le_index_scalarCenter`, `FDRep.sq_finrank_le_index_center`, `Representation.sq_finrank_le_index_scalarCenter`, `Representation.sq_finrank_le_index_center`, `Representation.sq_characterDegree_le_index_scalarCenter`, `Representation.sq_characterDegree_le_index_center`, `Representation.sq_characterDegree_eq_index_scalarCenter_iff`: squared degree upper bounds and complex vanishing characterization of equality `d_i ^ 2 = [G : Z(ρ_i)]`.
- `FDRep.subgroupOf_le_scalarCenter_of_liesOver_inertia`, `FDRep.finrank_dvd_index_of_isMulCommutative`, `Representation.finrank_dvd_index_of_isMulCommutative`, `Representation.characterDegree_dvd_index_of_isMulCommutative`, `Representation.characterDegree_le_index_of_isMulCommutative`: Clifford inertia scalar-center containment and Itô's theorem for bundled representations, unbundled representations, and character-table degrees.
- `Representation.characterDegree_dihedralGroup_dvd_two`, `Representation.dihedralGroup_six_characterDegree_sharpness`, `Representation.not_finrank_standardRepresentation_dvd_index_closure_swap`, `Representation.not_finrank_standardRepresentation_dvd_index_top`: dihedral degree bound, strict improvement over Burnside and Schur bounds on `DihedralGroup 6`, and sharpness of the normality and commutativity hypotheses on `Equiv.Perm (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Schur's index divisibility, squared degree bound and central-type vanishing criterion χ(1)² = [G : Z(χ)] iff χ vanishes outside Z(χ), and Itô's (1951) theorem on abelian normal subgroups (with non-normal sharpness counterexample). (9 declarations; Itô 1951; Isaacs 1976; Huppert 1998)

**Sources**: [Itô 1951](https://doi.org/10.1017/s0027763000012162), *On the Degrees of Irreducible Representations of a Finite Group*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Huppert 1998](https://doi.org/10.1515/9783110809237), *Character Theory of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Abelianization Characters, Degree-One Character Rows, and Derived-Subgroup Recovery

`PaperLib.RepresentationTheory.CharacterTable.LinearDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/LinearDegree.lean) · 39 public theorems · 4 definitions · 722 lines

Linear (one-dimensional) representations of a group `G` factor through its abelianization `Abelianization G = G ⧸ commutator G`. Over an algebraically closed field `k` in which `|G|` is invertible, this factorization identifies the degree-one rows of the character table `TauCeti.characterTable k G` with the multiplicative character group of `G` (and hence with the dual group of `Abelianization G`), determines their exact count `|Abelianization G| = (commutator G).index`, characterizes abelian and perfect finite groups directly from character degrees, and over `ℂ` recovers the derived subgroup `commutator G` as the common kernel and unit locus of the degree-one rows.

**Main declarations**

- `Abelianization.monoidHomMulEquiv`: the multiplicative equivalence `(Abelianization G →* M) ≃* (G →* M)` given by inflation along `Abelianization.of` for any group `G` and commutative monoid `M`, together with `Abelianization.commutator_le_ker_of_commMonoid`.
- `TauCeti.linearDegreeRows`: the finite set of row indices `i : Fin (Nat.card (ConjClasses G))` of `TauCeti.characterTable k G` having degree `TauCeti.characterDegree k i = 1`.
- `Representation.existsUnique_equiv_ofLinearCharacter_of_finrank_eq_one`, `Representation.finrank_eq_one_iff_exists_equiv_ofLinearCharacter`, `Representation.finrank_eq_one_iff_isIrreducible_and_exists_equiv_ofLinearCharacter`, `Representation.commutator_le_ker_of_finrank_eq_one`: classification and commutator-kernel containment for one-dimensional group representations over an arbitrary field.
- `TauCeti.linearCharEquivLinearDegreeRows`, `TauCeti.abelianizationCharEquivLinearDegreeRows`: the bijections `(G →* kˣ) ≃ TauCeti.linearDegreeRows k G` and `(Abelianization G →* kˣ) ≃ TauCeti.linearDegreeRows k G` matching trace characters with multiplicative characters.
- `TauCeti.characterDegree_eq_one_of_isMulCommutative`, `TauCeti.card_linearDegreeRows_eq_card_monoidHom`, `TauCeti.card_monoidHom_units_eq_card_abelianization`, `TauCeti.card_linearDegreeRows_eq_card_abelianization`, `TauCeti.card_linearDegreeRows_eq_index_commutator`: degree-one row enumeration formulas `|ℒ_k(G)| = |Hom(G, kˣ)| = |Gᵃᵇ| = [G : [G, G]]`.
- `TauCeti.isMulCommutative_characterTable_tfae`, `TauCeti.isMulCommutative_iff_forall_characterDegree_eq_one`, `TauCeti.isMulCommutative_iff_linearDegreeRows_eq_univ`, `TauCeti.isMulCommutative_iff_card_conjClasses_eq_card`, `TauCeti.commutator_eq_top_iff_card_linearDegreeRows_eq_one`: character-table characterizations of abelian and perfect finite groups.
- `TauCeti.iInf_ker_linearDegreeRows`, `TauCeti.coe_commutator_eq_setOf_linearDegreeRows`, `TauCeti.mem_commutator_iff_forall_linearDegreeRows`, `TauCeti.mem_commutator_iff_forall_characterTable_linearDegreeRows`: recovery of `commutator G` from the degree-one rows of `TauCeti.characterTable ℂ G`.
- `TauCeti.card_conjClasses_dihedralGroup_four`, `TauCeti.card_linearDegreeRows_dihedralGroup_four`, `TauCeti.dihedralGroup_four_linearDegreeRows_strict_bounds`: non-vacuity and strict separation witnesses on `DihedralGroup 4` (`1 < |ℒ_ℂ(D₄)| = 4 < 5 = |Cl(D₄)|`).

**Literature-linked results**

- *theorem, exact match* — Degree-one character count |G/[G, G]|, abelianity and perfectness criteria from character degrees, and recovery of the derived subgroup [G, G] as the common kernel of linear characters. (6 declarations; Isaacs 1976; Serre 1977; James & Liebeck 2001)

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [James & Liebeck 2001](https://doi.org/10.1017/cbo9780511814532), *Representations and Characters of Groups*


### Prime-Power Character Vanishing and Clifford–Determinant $p$-Group Extensions

`PaperLib.RepresentationTheory.CharacterTable.PGroupExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/PGroupExtension.lean) · 13 public theorems · 1 definitions · 756 lines

This module develops prime-power character-vanishing degree divisibility, normal-subgroup coset character-sum vanishing, and Isaacs's canonical Clifford–determinant extension of invariant simple representations across finite $p$-group quotients, all proved under standard Lean axioms:

1. **Prime-power character vanishing and degree divisibility**: if $g^{p^k} = 1$ for a prime $p$ (in particular, if $g$ is a $p$-element) and a finite-dimensional complex representation $\rho$ has $\chi_\rho(g) = 0$, then $p \mid \dim_{\mathbb{C}} V$, proved by expressing $\chi_\rho(g)$ as a sum of $p^k$-th roots of unity and evaluating $\Phi_{p^k}(1) = p$ in $\mathbb{Z}$.
2. **Normal-subgroup coset character-sum vanishing**: if $N \trianglelefteq G$ is a finite normal subgroup not contained in the kernel of a finite-dimensional irreducible representation $\rho$, then $\sum_{n \in N} \chi_\rho(x n) = 0$ for every $x \in G$; in characteristic zero, if $x n$ is conjugate to $x$ for every $n \in N$, then $\chi_\rho(x) = 0$.
3. **Canonical Clifford–determinant extension across $p$-group quotients**: if $H / L$ is a finite $p$-group and $A$ is a simple complex representation of $L$ with full inertia in $H$, $p \nmid \dim_{\mathbb{C}} A$, and $p \nmid \mathrm{ord}(\det_A)$, then $A$ admits a unique extension to $H$ (on the nose on the underlying carrier, and up to isomorphism in `FDRep ℂ H`) whose determinant character has order prime to $p$.
4. **Domain-authentic witness on $\mathrm{Sym}(3)$**: the unique degree-$2$ complex irreducible character of $\mathrm{Sym}(3)$ vanishes at the $2$-element transposition $(0\;1)$ via the coset $(0\;1) A_3$, witnessing prime-power character-vanishing degree divisibility ($2 \mid 2$).

**Main declarations**

- `Representation.dvd_finrank_of_pow_prime_pow_eq_one_of_character_eq_zero`, `Representation.dvd_finrank_of_isPrimePowerElement_of_character_eq_zero`, `FDRep.dvd_finrank_of_pow_prime_pow_eq_one_of_character_eq_zero`, `FDRep.dvd_finrank_of_isPrimePowerElement_of_character_eq_zero`, `Group.dvd_characterDegree_of_isPrimePowerElement_of_irreducibleCharacter_eq_zero`.
- `Representation.sum_character_mul_normal_eq_zero_of_not_le_ker`, `FDRep.sum_character_mul_normal_eq_zero_of_not_le_ker`, `Representation.character_eq_zero_of_forall_mem_isConj_mul_of_not_le_ker`, `FDRep.character_eq_zero_of_forall_mem_isConj_mul_of_not_le_ker`.
- `Representation.existsUnique_extension_of_isPGroup_quotient`, `FDRep.exists_simple_extension_of_isPGroup_quotient`, `FDRep.nonempty_iso_of_extension_of_isPGroup_quotient`.
- `Group.exists_irreducibleCharacter_swap_eq_zero_perm_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Cyclotomic divisibility p ∣ χ(1) when χ vanishes on a p-element, coset character-sum vanishing modulo N ⊴ G, and Isaacs's canonical determinantal extension across finite p-group quotients. (7 declarations; Isaacs 1976; Gallagher 1970; Navarro 2018)

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Gallagher 1970](https://doi.org/10.1007/bf01113339), *The number of conjugacy classes in a finite group*; [Navarro 2018](https://doi.org/10.1017/9781108552790), *Character Theory and the McKay Conjecture*; [Huppert 1998](https://doi.org/10.1515/9783110809237), *Character Theory of Finite Groups*


### Commuting Probability via Irreducible Characters and Rational Cyclic Class Functions

`PaperLib.RepresentationTheory.CharacterTable.RationalCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/RationalCharacter.lean) · 17 public theorems · 3 definitions · 503 lines

Let $G$ be a finite group. Combining the conjugacy-class formula $\mathrm{Pr}_{\mathrm{comm}}(G) = |\mathrm{Cl}(G)| / |G|$ with the fundamental equality $|\mathrm{Irr}_k(G)| = |\mathrm{Cl}(G)|$ over any algebraically closed field $k$ in which $|G| \cdot 1_k$ is invertible gives the representation-theoretic commuting-probability identity \[ \mathrm{Pr}_{\mathrm{comm}}(G) = \frac{|\mathrm{Irr}_k(G)|}{|G|}. \]

**Main declarations**

- `TauCeti.commProb_eq_card_irreducibleCharacters_div`: for any finite group $G$ and algebraically closed field $k$ with $|G| \cdot 1_k$ invertible, $\mathrm{Pr}_{\mathrm{comm}}(G) = |\mathrm{Irr}_k(G)| / |G|$.
- `TauCeti.ClassFunction.IsZPowersInvariant`: predicate asserting that a class function takes equal values on elements generating the same cyclic subgroup, with `TauCeti.ClassFunction.isZPowersInvariant_iff` and `TauCeti.ClassFunction.IsZPowersInvariant.apply_pow_of_coprime`.
- `TauCeti.ClassFunction.finsum_mul_character_inv_mem_range_algebraMap_rat_of_isZPowersInvariant` and `TauCeti.ClassFunction.characterPairing_ofCharacter_mem_rat_of_isZPowersInvariant`: Artin--Galois rationality of character sums and pairings against rational cyclic-subgroup invariant complex class functions.
- `TauCeti.ClassFunction.mem_span_rat_irreducibleCharacters_of_isZPowersInvariant`: every rational cyclic-subgroup invariant complex class function belongs to the $\mathbb{Q}$-span of the complex irreducible characters of $G$.
- `TauCeti.ClassFunction.exists_int_finsum_mul_character_inv_of_isZPowersInvariant`, `TauCeti.ClassFunction.card_mul_characterPairing_ofCharacter_mem_int_of_isZPowersInvariant`, and `TauCeti.ClassFunction.exists_int_card_mul_characterPairing_of_isZPowersInvariant`: integrality of unnormalized character pairings against integer-valued cyclic-subgroup invariant complex class functions.
- `TauCeti.ClassFunction.orderClassFunc`: the element-order class function $g \mapsto \mathrm{ord}(g)$ in $\mathrm{Cl}_{\mathbb{C}}(G)$, with `orderClassFunc_def`, `orderClassFunc_apply`, `orderClassFunc_isZPowersInvariant`, `orderClassFunc_mem_range_algebraMap_rat`, `orderClassFunc_mem_range_algebraMap_int`, and the positive witnesses `orderClassFunc_dihedral_three_mem_span_rat` and `orderClassFunc_dihedral_three_r_one_ne_one`.
- `exists_irreducibleCharacter_not_isZPowersInvariant_multiplicative_zmod_three`: negative separation witness showing that an irreducible complex character of $\mathrm{Multiplicative}(\mathbb{Z}/3\mathbb{Z})$ fails `IsZPowersInvariant`.

**Literature-linked results**

- *theorem, exact match* — Commuting probability as |Irr(G)|/|G| and rationality/integrality of character pairings for rational cyclic-subgroup-invariant class functions. (6 declarations; Isaacs 1976; Serre 1977; Gustafson 1973; Artin 1931)

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Gustafson 1973](https://doi.org/10.1080/00029890.1973.11993437), *What is the Probability that Two Group Elements Commute?*; [Artin 1931](https://doi.org/10.1515/crll.1931.164.1), *Die gruppentheoretische Struktur der Diskriminanten algebraischer Zahlkörper.*


### Thompson's Character-Degree Normal $p$-Complement Theorem

`PaperLib.RepresentationTheory.CharacterTable.Thompson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/Thompson.lean) · 4 public theorems · 1 definitions · 813 lines

This module proves John G. Thompson's 1970 character-degree criterion for normal $p$-complements in finite groups, its normal-subgroup specialization, and domain-authentic witnesses on $\mathrm{Sym}(3)$, all under standard Lean axioms:

1. **Thompson's character-degree normal $p$-complement theorem**: if $G$ is a finite group, $p$ is prime, and $p \mid \chi(1)$ for every nonlinear irreducible complex character $\chi$ of $G$, then $G$ is $p$-nilpotent (`Group.IsPNilpotent p G`).
2. **Normal-subgroup specialization**: if $N \trianglelefteq G$ is a normal subgroup of a finite group $G$ and $p \mid \chi(1)$ for every irreducible complex character $\chi$ of $G$ satisfying $N \not\le \ker(\chi)$, then $N$ is $p$-nilpotent.
3. **Domain-authentic witnesses on $\mathrm{Sym}(3)$**: positive non-abelian $2$-nilpotency witness at $p = 2$, and prime-sharpness counterexample at $p = 3$.

**Main declarations**

- `Group.isPNilpotent_of_forall_irreducible_dvd_characterDegree`: Thompson's character-degree normal $p$-complement theorem.
- `Subgroup.isPNilpotent_of_forall_irreducible_not_le_ker_dvd_characterDegree`: normal-subgroup specialization of Thompson's theorem via $H = N P$ ($P \in \mathrm{Syl}_p(G)$).
- `Group.isPNilpotent_two_perm_fin_three_thompson_witness`, `Group.not_isPNilpotent_three_perm_fin_three_thompson_sharpness`: positive non-abelian witness and prime-sharpness counterexample on `Equiv.Perm (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Thompson's (1970) theorem and its normal-subgroup refinement characterizing p-nilpotency via p-divisibility of nonlinear irreducible character degrees, with positive (p = 2) and sharpness (p = 3) witnesses on S₃. (4 declarations; Thompson 1970; Isaacs 1976; Navarro 2018)

**Sources**: [Thompson 1970](https://doi.org/10.1016/0021-8693(70)90116-x), *Normal p-complements and irreducible characters*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Navarro 2018](https://doi.org/10.1017/9781108552790), *Character Theory and the McKay Conjecture*; [Huppert 1998](https://doi.org/10.1515/9783110809237), *Character Theory of Finite Groups*


### Vanishing Elements, Rational Elements, and Class-Sum Units

`PaperLib.RepresentationTheory.CharacterTable.VanishingElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/CharacterTable/VanishingElement.lean) · 57 public theorems · 4 definitions · 1,001 lines

Let $G$ be a group and $k$ a field. Writing $\mathrm{Irr}_k(G)$ (`TauCeti.irreducibleCharacters k G`) for the characters of finite-dimensional irreducible $k$-linear representations of $G$, an element $x \in G$ is **vanishing** over $k$ (`CharacterTheory.IsVanishingElement k x`) if $\chi(x) = 0$ for some $\chi \in \mathrm{Irr}_k(G)$, **non-vanishing** over $k$ (`CharacterTheory.IsNonVanishingElement k x`) if $\chi(x) \ne 0$ for all $\chi \in \mathrm{Irr}_k(G)$, and **rational** (`CharacterTheory.IsRationalElement x`) if $x$ is conjugate in $G$ to $x^i$ for every $i \in \mathbb{Z}$ coprime to $\mathrm{ord}(x)$.

**Main declarations**

- `CharacterTheory.IsVanishingElement`, `CharacterTheory.IsNonVanishingElement`, `CharacterTheory.not_isVanishingElement_iff_isNonVanishingElement`, `CharacterTheory.IsNonVanishingElement.character_ne_zero`, `CharacterTheory.isNonVanishingElement_iff_forall_isIrreducible`, `CharacterTheory.isVanishingElement_iff_exists_irreducibleCharacter`, `CharacterTheory.isNonVanishingElement_iff_forall_irreducibleCharacter`, `CharacterTheory.isNonVanishingElement_iff_forall_characterTable`, `CharacterTheory.isNonVanishingElement_one`, `CharacterTheory.isNonVanishingElement_one_of_isAlgClosed`, `CharacterTheory.isNonVanishingElement_of_mem_center`, `IsConj.isVanishingElement_iff`, `MulEquiv.isVanishingElement_iff`: vanishing and non-vanishing elements and basic API.
- `Representation.exists_character_eq_zero_of_one_lt_finrank`, `Representation.forall_character_ne_zero_iff_finrank_eq_one`, `CharacterTheory.exists_irreducibleCharacter_eq_zero_of_one_lt_characterDegree`, `CharacterTheory.forall_irreducibleCharacter_ne_zero_iff_characterDegree_eq_one`: Burnside's classical row-vanishing theorem and degree-one characterization of nowhere-zero rows.
- `CharacterTheory.isNonVanishingElement_iff_isUnit_classSumCenter`, `CharacterTheory.isNonVanishingElement_iff_isUnit_classSum`, `CharacterTheory.isNonVanishingElement_complex_iff_isUnit_classSum`: Gr\"uninger's class-sum unit theorem.
- `CharacterTheory.IsRationalElement`, `CharacterTheory.isRationalElement_iff_gcd_eq_one`, `CharacterTheory.isRationalElement_iff_nat_coprime`, `CharacterTheory.isRationalElement_iff_zpowers_eq`, `CharacterTheory.isRationalElement_one`, `CharacterTheory.isRationalElement_of_sq_eq_one`, `CharacterTheory.IsRationalElement.isConj_inv`, `CharacterTheory.IsRationalElement.isRealClass_mk`, `CharacterTheory.IsRationalElement.character_mem_range_int`, `CharacterTheory.IsRationalElement.one_le_norm_irreducibleCharacter`, `CharacterTheory.isRationalElement_iff_forall_irreducibleCharacter_mem_rat`, `CharacterTheory.isRationalElement_iff_forall_irreducibleCharacter_mem_int`: rational elements and cyclotomic character integrality.
- `CharacterTheory.isRationalElement_perm_fin_four`, `CharacterTheory.notMem_center_doubleTransposition_perm_fin_four`, `CharacterTheory.isNonVanishingElement_doubleTransposition_perm_fin_four`, `CharacterTheory.isUnit_classSum_doubleTransposition_perm_fin_four`, `CharacterTheory.isVanishingElement_threeCycle_perm_fin_four`: separation witnesses in $S_4$.

**Literature-linked results**

- *theorem, exact match* — Characterization of rational elements as those on which all complex irreducible characters take integer values, Burnside-type norm lower bound |χ(x)| ≥ 1 on non-vanishing rational elements, and S₄ class-sum unit witness. (8 declarations; Isaacs, Navarro & Wolf 1999; Burnside 1904; Isaacs 1976; Navarro 2018)

**Sources**: [Isaacs, Navarro & Wolf 1999](https://doi.org/10.1006/jabr.1999.8007), *Finite Group Elements where No Irreducible Character Vanishes*; [Burnside 1904](https://doi.org/10.1112/plms/s2-1.1.112), *On an Arithmetical Theorem Connected with Roots of Unity, and its Application to Group-Characteristics**; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Navarro 2018](https://doi.org/10.1017/9781108552790), *Character Theory and the McKay Conjecture*


