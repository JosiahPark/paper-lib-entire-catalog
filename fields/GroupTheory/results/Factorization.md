# Factorization

Area `PaperLib.GroupTheory.Factorization` of DeepMind's PaperLib: 8 modules, 486 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 79 | Subgroup Permutability, Group Factorizations, and Coset-Fiber Decompositions |
| `CentralProduct` | 60 | Internal Central Products of Subgroups and Equivalence with External Central Products |
| `Factorizer` | 71 | Normal-Subgroup Factorizers, Core-Closure Reductions, and Subfactor Laws |
| `Hall` | 42 | Hall $\pi$-Subgroups in Factorized and Trifactorized Groups |
| `Ito` | 28 | Commutator Calculus and Itô's Theorem on Products of Abelian Subgroups |
| `Subset` | 82 | Exact Tuple Factorizations of Monoids and Groups by Subsets |
| `TripleFactorization` | 7 | Nilpotency of Finite Triple-Factorized Groups by Abelian Subgroups |
| `ZappaSzep` | 117 | Matched Pairs of Groups and Zappa–Szép Knit Products |

### Subgroup Permutability, Group Factorizations, and Coset-Fiber Decompositions

`PaperLib.GroupTheory.Factorization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Factorization/Basic.lean) · 79 public theorems · 8 definitions · 980 lines

This module develops Frobenius subgroup permutability, global and local group factorizations (`G = A B` and `H = A B`), coset-space bijections and transitive subgroup actions, intersection-torsor multiplication fibers, cardinal and subgroup-index product formulas, Dedekind intermediate subgroup restrictions, homomorphism functoriality, and domain-authentic witnesses on `ℤ`, `DihedralGroup 4`, and `Equiv.Perm (Fin 3)`. Every structural construction carries `@[to_additive]` and avoids ambient finiteness assumptions.

**Main declarations**

- **Frobenius subgroup permutability**: `Subgroup.inv_mul_coe`, `Subgroup.commute_coe_iff_subset`, `Subgroup.coe_sup_eq_mul_iff_commute`, `Subgroup.exists_subgroup_coe_eq_mul_iff_commute`, `Subgroup.mul_self_coe_eq_iff_commute`, `Subgroup.commute_coe_tfae`, `Subgroup.commute_coe_of_le_normalizer_right`, `Subgroup.commute_coe_of_le_normalizer_left`.
- **Global and local factorizations**: `Subgroup.IsFactorization`, `AddSubgroup.IsFactorization`, `Subgroup.isFactorization_iff`, `Subgroup.isFactorization_iff_exists_mul_eq`, `Subgroup.IsFactorization.symm`, `Subgroup.IsFactorization.commute_coe`, `Subgroup.IsFactorization.sup_eq_top`, `Subgroup.IsFactorization.codisjoint`, `Subgroup.IsLocalFactorization`, `AddSubgroup.IsLocalFactorization`, `Subgroup.isLocalFactorization_iff`, `Subgroup.IsLocalFactorization.symm`, `Subgroup.IsLocalFactorization.commute_coe`, `Subgroup.IsLocalFactorization.sup_eq`, `Subgroup.isLocalFactorization_iff_isFactorization_subgroupOf`.
- **Exactness bridges**: `Subgroup.mul_injective_iff_disjoint`, `Subgroup.IsComplement'.isFactorization`, `Subgroup.isComplement'_iff_isFactorization_and_disjoint`, `Subgroup.IsLocalComplement.isLocalFactorization_of_commute`, `Subgroup.IsLocalComplement.isLocalFactorization`, `Subgroup.isLocalComplement_iff_isLocalFactorization_and_disjoint_of_commute`, `Subgroup.isLocalComplement_iff_isLocalFactorization_and_disjoint`.
- **Coset bijections, fiber torsors, and cardinal/index laws**: `Subgroup.quotientInfToQuotient`, `Subgroup.quotientInfToQuotient_def`, `Subgroup.quotientInfToQuotient_mk`, `Subgroup.quotientInfToQuotient_injective`, `Subgroup.surjective_quotientInfToQuotient_iff`, `Subgroup.bijective_quotientInfToQuotient_iff`, `Subgroup.isPretransitive_quotient_iff_isFactorization`, `Subgroup.isFactorization_tfae`, `Subgroup.IsFactorization.quotientInfEquiv`, `Subgroup.mulFiberEquiv`, `Subgroup.mulFiberEquiv_def`, `Subgroup.IsFactorization.prodEquiv`, `Subgroup.IsFactorization.fst_mul_snd_prodEquiv`, `Subgroup.IsFactorization.finite_iff`, `Subgroup.IsFactorization.cardinal_mk_mul_inf`, `Subgroup.IsFactorization.card_mul_card_inf`, `Subgroup.IsFactorization.index_right_eq_relIndex`, `Subgroup.IsFactorization.index_left_eq_relIndex`, `Subgroup.IsLocalFactorization.cardinal_mk_mul_inf`, `Subgroup.IsLocalFactorization.card_mul_card_inf`.
- **Dedekind restriction and functoriality**: `Subgroup.IsFactorization.isLocalFactorization_inf_right`, `Subgroup.IsFactorization.isLocalFactorization_inf_left`, `Subgroup.IsLocalFactorization.restrict_right`, `Subgroup.IsLocalFactorization.restrict_left`, `Subgroup.IsFactorization.map_of_surjective`, `Subgroup.IsFactorization.quotient`, `Subgroup.IsFactorization.of_map_of_ker_le_left`, `Subgroup.IsFactorization.of_map_of_ker_le_right`, `Subgroup.isFactorization_map_iff_of_surjective_of_ker_le_left`, `Subgroup.isFactorization_map_iff_of_surjective_of_ker_le_right`, `Subgroup.IsFactorization.comap_of_surjective`, `Subgroup.isFactorization_map_mulEquiv_iff`.
- **Domain-authentic witnesses**: `AddSubgroup.int_zmultiples_two_three_isFactorization_witness`, `Subgroup.dihedralGroup_four_isFactorization_not_disjoint_witness`, `Subgroup.perm_fin_three_swap_not_commute_and_not_isFactorization_witness`.

**Sources**: [Amberg, Franciosi & de Giovanni 1993](https://doi.org/10.1093/oso/9780198535751.001.0001), *Products of Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*


### Internal Central Products of Subgroups and Equivalence with External Central Products

`PaperLib.GroupTheory.Factorization.CentralProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Factorization/CentralProduct.lean) · 60 public theorems · 6 definitions · 834 lines

This module develops the theory of **internal central products** of subgroups (`G = H ∘ K` and local central products `S = H ∘ K`), without any ambient finiteness assumptions, and bridges the internal theory to `Group.CentralProduct` from `PaperLib.GroupTheory.PGroup.Extraspecial`.

**Main declarations**

- **Definitions and bridges**: `Subgroup.IsInternalCentralProduct`, `Subgroup.isInternalCentralProduct_def`, `Subgroup.isInternalCentralProduct_iff`, `Subgroup.isInternalCentralProduct_iff_exists_mul_eq_and_commute`, `Subgroup.isInternalCentralProduct_iff_sup_eq_top_and_commute`, `Subgroup.IsInternalCentralProduct.isFactorization`, `Subgroup.IsInternalCentralProduct.symm`, `Subgroup.isInternalCentralProduct_comm`, `Subgroup.IsInternalCentralProduct.of_commutator_eq_bot`, `Subgroup.IsInternalCentralProduct.of_sup_eq_top_of_commutator_eq_bot`, `Subgroup.IsInternalCentralProduct.of_sup_eq_top_of_commute`, `Subgroup.bot_isInternalCentralProduct_iff`, `Subgroup.isInternalCentralProduct_bot_iff`, `Subgroup.top_isInternalCentralProduct_iff`, `Subgroup.isInternalCentralProduct_top_iff`, `Subgroup.IsInternalLocalCentralProduct`, `Subgroup.isInternalLocalCentralProduct_def`, `Subgroup.isInternalLocalCentralProduct_iff`, `Subgroup.IsInternalLocalCentralProduct.isLocalFactorization`, `Subgroup.IsInternalLocalCentralProduct.symm`, `Subgroup.isInternalLocalCentralProduct_comm`, `Subgroup.IsInternalLocalCentralProduct.of_commutator_eq_bot`, `Subgroup.isInternalLocalCentralProduct_top_iff`, `Subgroup.isInternalLocalCentralProduct_iff_isInternalCentralProduct_subgroupOf`, `Subgroup.IsInternalLocalCentralProduct.isInternalCentralProduct_subgroupOf`, `Subgroup.isInternalLocalCentralProduct_iff_sup_eq_and_commute`.
- **Structure theory and center decomposition**: `Subgroup.IsInternalCentralProduct.commute_of_mem`, `Subgroup.IsInternalLocalCentralProduct.commute_of_mem`, `Subgroup.IsInternalCentralProduct.normal_left`, `Subgroup.IsInternalCentralProduct.normal_right`, `Subgroup.IsInternalLocalCentralProduct.normal_left_subgroupOf`, `Subgroup.IsInternalLocalCentralProduct.normal_right_subgroupOf`, `Subgroup.IsInternalCentralProduct.inf_subgroupOf_left_le_center`, `Subgroup.IsInternalCentralProduct.inf_subgroupOf_right_le_center`, `Subgroup.IsInternalCentralProduct.inf_le_center_left`, `Subgroup.IsInternalCentralProduct.inf_le_center_right`, `Subgroup.IsInternalCentralProduct.inf_le_center`, `Subgroup.IsInternalCentralProduct.map_subtype_center_left`, `Subgroup.IsInternalCentralProduct.map_subtype_center_right`, `Subgroup.IsInternalCentralProduct.isInternalLocalCentralProduct_center`, `Subgroup.IsInternalCentralProduct.isLocalFactorization_center`, `Subgroup.IsInternalCentralProduct.center_eq_sup_center_factors`, `Subgroup.IsInternalCentralProduct.isMulCommutative`, `Subgroup.IsInternalCentralProduct.map_of_surjective`, `Subgroup.IsInternalCentralProduct.quotient`, `Subgroup.isInternalCentralProduct_map_mulEquiv_iff`, `Subgroup.IsInternalCentralProduct.cardinal_mk_mul_inf`, `Subgroup.IsInternalCentralProduct.natCard_mul_inf`.
- **External vs. internal central product equivalence**: `Group.CentralProduct.isInternalCentralProduct_inl_range_inr_range`, `Subgroup.centralOverlapEquiv`, `Subgroup.centralOverlapEquiv_def`, `Subgroup.coe_centralOverlapEquiv`, `Subgroup.coe_centralOverlapEquiv_symm`, `Subgroup.IsInternalCentralProduct.mulEquivCentralProduct`, `Subgroup.IsInternalCentralProduct.mulEquivCentralProduct_symm_mkHom`, `Subgroup.IsInternalCentralProduct.mulEquivCentralProduct_symm_inl`, `Subgroup.IsInternalCentralProduct.mulEquivCentralProduct_symm_inr`, `Subgroup.IsInternalCentralProduct.mulEquivCentralProduct_coe_left`, `Subgroup.IsInternalCentralProduct.mulEquivCentralProduct_coe_right`, `Subgroup.IsInternalCentralProduct.mulEquivCentralProduct_map_left`, `Subgroup.IsInternalCentralProduct.mulEquivCentralProduct_map_right`.
- **Domain-authentic witnesses and sharpness**: `Group.CentralProduct.dihedralGroup_four_centralProduct_witness`, `Subgroup.dihedralGroup_four_isFactorization_not_internalCentralProduct_witness`, `Subgroup.dihedralGroup_four_commuting_not_internalCentralProduct_witness`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Aschbacher 2000](https://doi.org/10.1017/cbo9781139175319), *Finite Group Theory*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Normal-Subgroup Factorizers, Core-Closure Reductions, and Subfactor Laws

`PaperLib.GroupTheory.Factorization.Factorizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Factorization/Factorizer.lean) · 71 public theorems · 5 definitions · 868 lines

Given subgroups `A, B, N ≤ G`, Wielandt's *factorizer* `Subgroup.factorizer A B N = (A ⊔ N) ⊓ (B ⊔ N)` is the smallest overgroup of `N` cut out by the joins of `N` with the two factors, accompanied by the canonical factor projections `Subgroup.leftFactorizerFactor A B N = A ⊓ (B ⊔ N)` ($A^*$) and `Subgroup.rightFactorizerFactor A B N = B ⊓ (A ⊔ N)` ($B^*$).

**Main declarations**

- **Factorizer and canonical factor projections**: `Subgroup.factorizer`, `AddSubgroup.factorizer`, `Subgroup.factorizer_def`, `Subgroup.leftFactorizerFactor`, `AddSubgroup.leftFactorizerFactor`, `Subgroup.leftFactorizerFactor_def`, `Subgroup.rightFactorizerFactor`, `AddSubgroup.rightFactorizerFactor`, `Subgroup.rightFactorizerFactor_def`, `Subgroup.mem_factorizer_iff`, `Subgroup.mem_leftFactorizerFactor_iff`, `Subgroup.mem_rightFactorizerFactor_iff`, `Subgroup.le_factorizer`, `Subgroup.inf_le_factorizer`, `Subgroup.leftFactorizerFactor_le_left`, `Subgroup.rightFactorizerFactor_le_right`, `Subgroup.leftFactorizerFactor_le_factorizer`, `Subgroup.rightFactorizerFactor_le_factorizer`, `Subgroup.factorizer_comm`, `Subgroup.leftFactorizerFactor_swap`, `Subgroup.rightFactorizerFactor_swap`, `Subgroup.factorizer_mono`, `Subgroup.leftFactorizerFactor_mono`, `Subgroup.rightFactorizerFactor_mono`, `Subgroup.leftFactorizerFactor_inf_rightFactorizerFactor`, `Subgroup.sup_factorizer_left`, `Subgroup.sup_factorizer_right`, `Subgroup.factorizer_idem`, `Subgroup.coe_factorizer_of_normal`, `Subgroup.coe_leftFactorizerFactor_of_normal`, `Subgroup.coe_rightFactorizerFactor_of_normal`.
- **Wielandt triple factorization**: `Subgroup.factorizer_eq_leftFactorizerFactor_sup`, `Subgroup.factorizer_eq_rightFactorizerFactor_sup`, `Subgroup.isLocalFactorization_leftFactorizerFactor_normal`, `Subgroup.isLocalFactorization_rightFactorizerFactor_normal`, `Subgroup.IsFactorization.coe_le_mul_factorizerFactors`, `Subgroup.IsFactorization.isLocalFactorization_factorizer`, `Subgroup.IsFactorization.coe_factorizer_eq_mul_factorizerFactors`, `Subgroup.IsFactorization.factorizer_eq_sup_factorizerFactors`, `Subgroup.IsComplement'.isLocalFactorization_factorizer`, `Subgroup.IsComplement'.isLocalComplement_factorizer`.
- **Characterization of factorized normal subgroups**: `Subgroup.IsFactorization.factorizer_eq_self_iff`, `Subgroup.IsComplement'.factorizer_eq_self_iff`, `Subgroup.IsComplement'.isLocalComplement_inf_of_factorizer_eq_self`, `Subgroup.IsComplement'.factorizer_eq_self_iff_isLocalComplement_and_commute`.
- **Normal core, normal closure, and subfactor reductions**: `Subgroup.IsFactorization.mem_normalCore_left_iff`, `Subgroup.IsFactorization.mem_normalCore_right_iff`, `Subgroup.IsFactorization.normalCore_left_eq_iInf_conj`, `Subgroup.IsFactorization.normalCore_right_eq_iInf_conj`, `Subgroup.IsFactorization.normalClosure_left_eq_iSup_conj`, `Subgroup.IsFactorization.normalClosure_right_eq_iSup_conj`, `Subgroup.IsFactorization.normalClosure_left_eq_sup_commutator`, `Subgroup.IsFactorization.normalClosure_right_eq_sup_commutator`, `Subgroup.IsFactorization.isLocalFactorization_of_le_left`, `Subgroup.IsFactorization.isLocalFactorization_of_le_right`.
- **Domain-authentic witnesses**: `AddSubgroup.int_zmultiples_two_three_factorizer_witness`, `Subgroup.dihedralGroup_four_factorizer_witness`.

**Sources**: [Amberg, Franciosi & de Giovanni 1993](https://doi.org/10.1093/oso/9780198535751.001.0001), *Products of Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Wielandt 1958](https://doi.org/10.1215/ijm/1255448333), *Über Produkte von nilpotenten Gruppen*; [Kegel 1961](https://doi.org/10.1007/bf01650529), *Produkte nilpotenter Gruppen*


### Hall $\pi$-Subgroups in Factorized and Trifactorized Groups

`PaperLib.GroupTheory.Factorization.Hall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Factorization/Hall.lean) · 42 public theorems · 5 definitions · 838 lines

Flags: 1 formalization caveat

This module develops the interaction between Hall $\pi$-subgroups and group factorizations, culminating in Huppert's theorem (VI.4.6) on local factorizations of Hall $\pi$-subgroups in factorized finite groups and trifactorizations (`G = K C = K D = D C`).

**Main declarations**

- **$\pi$-part arithmetic and Hall bridge**: `Nat.piPart`, `Nat.piPart_def`, `Nat.piPart_one`, `Nat.piPart_zero`, `Nat.piPart_pos`, `Nat.piPart_dvd`, `Nat.piPart_mul`, `Nat.dvd_piPart_of_dvd_of_prime_dvd`, `Nat.piPart_le_of_dvd_of_prime_dvd`, `Subgroup.IsHallPiSubgroup.natCard_eq_piPart`.
- **Normal-subgroup Hall intersection & local factorization arithmetic**: `Subgroup.IsHallPiSubgroup.inf_normal_subgroupOf`, `Subgroup.natCard_mul_coe_mul_inf`, `Subgroup.IsFactorization.isLocalFactorization_of_natCard_eq_piPart`, `Subgroup.IsFactorization.isLocalFactorization_of_isHallPiSubgroup`.
- **Trifactorizations**: `Subgroup.IsTrifactorization`, `Subgroup.isTrifactorization_def`, `Subgroup.isTrifactorization_iff`, `Subgroup.IsTrifactorization.kc`, `Subgroup.IsTrifactorization.kd`, `Subgroup.IsTrifactorization.dc`, `Subgroup.IsTrifactorization.ck`, `Subgroup.IsTrifactorization.dk`, `Subgroup.IsTrifactorization.cd`, `Subgroup.isTrifactorization_map_mulEquiv_iff`, `Subgroup.IsLocalTrifactorization`, `Subgroup.isLocalTrifactorization_def`, `Subgroup.isLocalTrifactorization_iff`, `Subgroup.isLocalTrifactorization_top_iff`, `Subgroup.isLocalTrifactorization_iff_isTrifactorization_subgroupOf`, `Subgroup.IsLocalTrifactorization.isTrifactorization_subgroupOf`, `Group.IsTrifactorised`, `Group.isTrifactorised_def`, `Group.isTrifactorised_iff`, `MulEquiv.isTrifactorised_congr`.
- **Huppert VI.4.6**: `Subgroup.IsFactorization.exists_isHallPiSubgroup_isLocalFactorization`, `Subgroup.IsTrifactorization.exists_isHallPiSubgroup_isLocalTrifactorization`.
- **Domain-authentic witnesses**: `Subgroup.dihedralEightPermFour`, `Subgroup.dihedralEightPermFour_def`, `Subgroup.natCard_dihedralEightPermFour`, `Subgroup.perm_fin_four_trifactorization_witness`, `Subgroup.perm_fin_three_hall_factorization_witness`.

**Sources**: [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Amberg, Franciosi & de Giovanni 1993](https://doi.org/10.1093/oso/9780198535751.001.0001), *Products of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Kegel 1965](https://doi.org/10.1007/bf01109929), *Zur Struktur mehrfach faktorisierter endlicher Gruppen*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Commutator Calculus and Itô's Theorem on Products of Abelian Subgroups

`PaperLib.GroupTheory.Factorization.Ito` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Factorization/Ito.lean) · 28 public theorems · 0 definitions · 555 lines

This module develops commutator calculus, centralizer and center decompositions, and Itô's theorem (1955) for groups factorized as a product of two subgroups (`G = A B` and local factorizations `H = A B`), without any finiteness hypotheses:

1. **Normality of mutual commutators and derived subgroup decomposition**: for any global factorization `G = A B`, the mutual commutator subgroup `⁅A, B⁆` is normal in `G` and the derived subgroup decomposes as `_root_.commutator G = ⁅A, A⁆ ⊔ ⁅B, B⁆ ⊔ ⁅A, B⁆` (collapsing to `_root_.commutator G = ⁅A, B⁆` when `A` and `B` are abelian), together with local counterparts for `H = A B`.
2. **Center containment and local factorization of the center**: centralizer trace identities `centralizer A ⊓ B = center G ⊓ B` and `A ⊓ centralizer B = A ⊓ center G`, central containment `A ⊓ B ≤ center G`, local factorization of `center G` by `(A ⊓ center G, B ⊓ center G)`, fixed factorizer `(A ⊔ center G) ⊓ (B ⊔ center G) = center G`, and Itô's normal-core non-triviality criterion when `center G ≠ ⊥`.
3. **Itô's cross-commutator conjugation identities and metabelianity theorem**: elementwise conjugation formulas reducing shifted cross-commutators, pairwise commutativity of generators `⁅a₁, b₁⁆` and `⁅a₂, b₂⁆`, commutativity of `⁅A, B⁆` and `_root_.commutator G`, vanishing of the second derived subgroup `Subgroup.derivedSeries G 2 = ⊥`, and `Group.IsSolvable G`, in both global and local forms.
4. **Examples and sharpness**: a non-abelian centerless metabelian product of two cyclic subgroups in `Equiv.Perm (Fin 3)`, and a sharpness example in `Equiv.Perm (Fin 4)` factorized by a metabelian subgroup and a cyclic subgroup whose derived subgroup is non-abelian (`Subgroup.derivedSeries (Equiv.Perm (Fin 4)) 2 ≠ ⊥`).

**Main declarations**

- **Commutator normality and derived decomposition**: `Subgroup.IsFactorization.normal_commutator`, `Subgroup.IsFactorization.commutator_eq_sup`, `Subgroup.IsFactorization.commutator_eq_commutator_factors`, `Subgroup.IsLocalFactorization.normal_commutator_subgroupOf`, `Subgroup.IsLocalFactorization.commutator_subgroup_eq_sup`, `Subgroup.IsLocalFactorization.commutator_subgroup_eq_commutator_factors`.
- **Centralizer traces, center factorization, and normal cores**: `Subgroup.IsFactorization.centralizer_left_inf_right`, `Subgroup.IsFactorization.left_inf_centralizer_right`, `Subgroup.IsFactorization.inf_le_center`, `Subgroup.IsFactorization.isLocalFactorization_center`, `Subgroup.IsFactorization.center_eq_sup_inf_center`, `Subgroup.IsFactorization.factorizer_center`, `Subgroup.IsFactorization.sup_center_inf_sup_center`, `Subgroup.IsFactorization.normalCore_ne_bot_of_center_ne_bot`.
- **Itô's conjugation identities and metabelianity theorem**: `Subgroup.conj_commutatorElement_of_inv_mul_eq_swap`, `Subgroup.conj_commutatorElement_of_inv_mul_eq_prod`, `Subgroup.IsFactorization.commute_commutatorElement`, `Subgroup.IsFactorization.isMulCommutative_commutator_factors`, `Subgroup.IsFactorization.commutator_factors_commutator_eq_bot`, `Subgroup.IsFactorization.isMulCommutative_commutator`, `Subgroup.IsFactorization.derivedSeries_two_eq_bot`, `Subgroup.IsFactorization.isSolvable`, `Subgroup.IsLocalFactorization.isMulCommutative_commutator_factors`, `Subgroup.IsLocalFactorization.commutator_factors_commutator_eq_bot`, `Subgroup.IsLocalFactorization.isMulCommutative_commutator_subgroup`, `Subgroup.IsLocalFactorization.isMulCommutative_commutator`, `Subgroup.IsLocalFactorization.derivedSeries_two_eq_bot`, `Subgroup.IsLocalFactorization.isSolvable`.

**Sources**: [Amberg, Franciosi & de Giovanni 1993](https://doi.org/10.1093/oso/9780198535751.001.0001), *Products of Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Exact Tuple Factorizations of Monoids and Groups by Subsets

`PaperLib.GroupTheory.Factorization.Subset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Factorization/Subset.lean) · 82 public theorems · 13 definitions · 1,024 lines

This module develops exact ordered `k`-fold subset factorizations of monoids and groups, outer translation invariance and identity normalization (Sands–Szabó and Bergman), and Bergman's difference-closure subgroup identities and order-divisibility obstructions:

1. **Ordered tuple multiplication and exact `k`-fold subset factorizations**: `Set.tupleMulMap`, `Set.IsTupleFactorization`, range `(List.ofFn A).prod`, cardinality product formulas, finite characterization, isomorphism transport, `k = 1` and `k = 2` (`Subgroup.IsComplement`) bridges, head/tail binary complement splittings, and interior-product collision obstructions.
2. **Outer translation invariance and identity normalization**: `Set.tupleLeftTranslate`, `Set.tupleRightTranslate`, `Set.tupleOuterTranslate`, cardinality preservation, factorization invariance, and identity normalization (`1 ∈ A' 0` and `1 ∈ A' (k - 1)` for `0 < k`).
3. **Bergman's difference-closure identities and order divisibility**: difference-closure subgroup identities, unconditional isomorphism `Subgroup.closureInvMulEquivClosureMulInv`, constructive binary complement fiber bijections, and finite-group divisibility of `Nat.card S` into `Nat.card ↥(Subgroup.closure (S⁻¹ * S))` (including `2 ∣ orderOf a` for `{1, a}`).
4. **Domain-authentic witnesses**: an explicit non-subgroup `3`-fold subset factorization of `DihedralGroup 4` (`8 = 2 * 2 * 2`) and a `4`-element subset of `DihedralGroup 6` (`4 ∣ 12`) obstructed by `Nat.card ↥(Subgroup.closure (S⁻¹ * S)) = 6`.

**Main declarations**

- **Ordered tuple factorizations**: `Set.tupleMulMap`, `Set.tupleAddMap`, `Set.range_tupleMulMap`, `Set.surjective_tupleMulMap_iff`, `Set.IsTupleFactorization`, `Set.IsAddTupleFactorization`, `Set.IsTupleFactorization.equiv`, `Set.IsTupleFactorization.prod_eq_univ`, `Set.IsTupleFactorization.nonempty`, `Set.IsTupleFactorization.card_prod_eq`, `Set.IsTupleFactorization.finset_prod_card_eq`, `Set.isTupleFactorization_iff_prod_eq_univ_and_card_eq`, `Set.isTupleFactorization_one_iff`, `Set.isTupleFactorization_two_iff_isComplement`, `Set.IsTupleFactorization.isComplement_first`, `Set.IsTupleFactorization.isComplement_last`, `Set.tupleInteriorProd`, `Set.prod_ofFn_eq_first_mul_tupleInteriorProd_mul_last`, `Set.not_injective_tupleMulMap_of_mul_interior_mul_eq`, `Set.not_isTupleFactorization_of_mul_interior_mul_eq`, `Set.IsTupleFactorization.image_mulEquiv`, `Set.isTupleFactorization_image_mulEquiv_iff`.
- **Outer translations and normalization**: `Set.tupleLeftTranslate`, `Set.tupleRightTranslate`, `Set.tupleOuterTranslate`, `Set.isTupleFactorization_tupleLeftTranslate_iff`, `Set.isTupleFactorization_tupleRightTranslate_iff`, `Set.isTupleFactorization_tupleOuterTranslate_iff`, `Set.IsTupleFactorization.exists_one_mem_first_and_last`, `Set.IsTupleFactorization.exists_one_mem_first_and_last_of_card_eq`.
- **Bergman difference-closure and divisibility**: `Subgroup.closure_inv_mul_self_eq`, `Subgroup.closure_mul_inv_self_eq`, `Subgroup.closure_inv_mul_pair_one`, `Subgroup.closure_mul_inv_pair_one`, `Subgroup.map_conj_closure_inv_mul_self`, `Subgroup.closureInvMulEquivClosureMulInv`, `Subgroup.card_closure_inv_mul_eq_card_closure_mul_inv`, `Subgroup.IsComplement.closureMulInvEquiv`, `Subgroup.IsComplement.closureInvMulEquiv`, `Subgroup.IsComplement.card_left_dvd_card_closure_mul_inv`, `Subgroup.IsComplement.card_left_dvd_card_closure_inv_mul`, `Subgroup.IsComplement.card_right_dvd_card_closure_inv_mul`, `Subgroup.IsComplement.card_right_dvd_card_closure_mul_inv`, `Set.IsTupleFactorization.card_first_dvd_card_closure_inv_mul`, `Set.IsTupleFactorization.card_first_dvd_card_closure_mul_inv`, `Set.IsTupleFactorization.card_last_dvd_card_closure_inv_mul`, `Set.IsTupleFactorization.card_last_dvd_card_closure_mul_inv`, `Set.IsTupleFactorization.two_dvd_orderOf_of_first_eq_pair`, `Set.IsTupleFactorization.two_dvd_orderOf_of_last_eq_pair`.
- **Domain-authentic witnesses**: `Set.dihedralGroup_four_three_tupleFactorization_witness`, `Set.dihedralGroup_six_four_subset_not_complement_witness`.

**Sources**: [Szabó & Sands 2009](https://doi.org/10.1201/9781420090475), *Factoring Groups into Subsets*; [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*


### Nilpotency of Finite Triple-Factorized Groups by Abelian Subgroups

`PaperLib.GroupTheory.Factorization.TripleFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Factorization/TripleFactorization.lean) · 7 public theorems · 9 definitions · 698 lines

This module proves the triple-factorization nilpotency theorem of Kegel and Amberg, Franciosi, and de Giovanni (*Products of Groups*, 1992): every finite group `G` admitting a triple factorization `G = A B = A N = B N` by three abelian subgroups `A, B, N ≤ G` with `N ◁ G` is nilpotent (`Group.IsNilpotent G`), together with its local subgroup form, Wielandt factorizer specializations (in particular nilpotency of the commutator factorizer `factorizer A B (_root_.commutator G)` via Itô's theorem), a non-abelian finite example on `DihedralGroup 4`, and an explicit infinite centerless counterexample showing that the finiteness hypothesis is necessary.

**Main declarations**

- **Global and local triple-factorization nilpotency**: `Subgroup.IsFactorization.isNilpotent_of_normal_of_isMulCommutative`, `Subgroup.IsLocalFactorization.isNilpotent_of_normal_subgroupOf_of_isMulCommutative`, `Subgroup.IsLocalFactorization.isNilpotent_of_normal_of_isMulCommutative`.
- **Wielandt factorizer specializations**: `Subgroup.IsFactorization.isNilpotent_factorizer_of_isMulCommutative`, `Subgroup.IsFactorization.isNilpotent_factorizer_commutator`.
- **Examples and sharpness of finiteness**: `Subgroup.dihedralGroup_four_tripleFactorization_abelian_not_isMulCommutative`, `Subgroup.exists_infinite_tripleFactorization_abelian_not_isNilpotent`.

**Sources**: [Amberg, Franciosi & de Giovanni 1993](https://doi.org/10.1093/oso/9780198535751.001.0001), *Products of Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Kegel 1965](https://doi.org/10.1007/bf01109929), *Zur Struktur mehrfach faktorisierter endlicher Gruppen*; [Kegel 1961](https://doi.org/10.1007/bf01650529), *Produkte nilpotenter Gruppen*


### Matched Pairs of Groups and Zappa–Szép Knit Products

`PaperLib.GroupTheory.Factorization.ZappaSzep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Factorization/ZappaSzep.lean) · 117 public theorems · 18 definitions · 1,034 lines

Given two groups $H$ and $K$, a **matched pair of groups** (`MatchedPair H K`) consists of a left set-theoretic action $\triangleright : K \to H \to H$ (`MatchedPair.actLeft`) and a right set-theoretic action $\triangleleft : K \to H \to K$ (`MatchedPair.actRight`) satisfying the mutual Zappa–Szép compatibility cocycle laws $k \triangleright (h_1 h_2) = (k \triangleright h_1)\bigl((k \triangleleft h_1) \triangleright h_2\bigr),$ $(k_1 k_2) \triangleleft h = \bigl(k_1 \triangleleft (k_2 \triangleright h)\bigr)(k_2 \triangleleft h).$

**Main declarations**

- `MatchedPair`: bundled mutual actions $(H, K, \triangleright, \triangleleft)$ with identity, cancellation, bijection, and inverse-twist APIs (`MatchedPair.actLeft_one`, `MatchedPair.one_actRight`, `MatchedPair.actLeft_bijective`, `MatchedPair.actRight_bijective`, `MatchedPair.inv_actLeft`, `MatchedPair.inv_actRight`).
- `MatchedPair.trivial`, `MatchedPair.ofSemidirect`: canonical matched pairs for direct and semidirect products, with `MatchedPair.exists_eq_ofSemidirect_iff`.
- `ZappaSzepProduct`: external Zappa–Szép knit product, its constructive `Group` instance, cardinalities (`ZappaSzepProduct.card_eq`, `ZappaSzepProduct.card_fintype`), factor embeddings (`ZappaSzepProduct.inl`, `ZappaSzepProduct.inr`), exact complementation (`ZappaSzepProduct.isComplement'_range_inl_range_inr`, `ZappaSzepProduct.isFactorization_range_inl_range_inr`), and normality criteria (`ZappaSzepProduct.normal_range_inl_iff`, `ZappaSzepProduct.normal_range_inr_iff`, `ZappaSzepProduct.normal_range_inl_and_inr_iff_eq_trivial`).
- `ZappaSzepProduct.lift`, `ZappaSzepProduct.liftEquiv`, `ZappaSzepProduct.hom_ext`: universal mapping property with respect to cross-commuting pairs of homomorphisms.
- `ZappaSzepProduct.mulEquivSemidirectProduct`, `ZappaSzepProduct.mulEquivProd`: canonical multiplicative equivalences with `H ⋊[φ] K` and `H × K`.
- `Subgroup.IsComplement'.matchedPair`, `Subgroup.IsComplement'.zappaSzepMulEquiv`: internal Zappa–Szép structure theorem reconstructing $G$ from complementary subgroups $H, K \le G$.
- `ZappaSzepProduct.permFinFourCycle`, `ZappaSzepProduct.stabThree`, `ZappaSzepProduct.cycleFourSubgroup`, `ZappaSzepProduct.isComplement'_stabThree_cycleFourSubgroup`, `ZappaSzepProduct.not_normal_stabThree`, `ZappaSzepProduct.not_normal_cycleFourSubgroup`, `ZappaSzepProduct.exists_nonnormal_zappaSzepProduct`, `ZappaSzepProduct.exists_normal_zappaSzepProduct`: non-semidirect exact factorization of `Equiv.Perm (Fin 4)` and complementary nontrivial normality witnesses.

**Sources**: [Amberg, Franciosi & de Giovanni 1993](https://doi.org/10.1093/oso/9780198535751.001.0001), *Products of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Takeuchi 1981](https://doi.org/10.1080/00927878108822621), *Matched pairs of groups and bismash products of Hopf algebras*; [Brin 2005](https://doi.org/10.1081/agb-200047404), *On the Zappa-Szép Product*; [Szép 1949](https://doi.org/10.1007/bf02568046), *Über die als Produkt zweier Untergruppen darstellbaren endlichen Gruppen*


