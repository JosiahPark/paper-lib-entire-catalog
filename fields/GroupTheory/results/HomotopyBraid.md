# Homotopy Braid

Area `PaperLib.GroupTheory.HomotopyBraid` of DeepMind's PaperLib: 7 modules, 407 public theorems, 152 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArrowCalculus` | 104 | Homotopy Arrow Calculus for Homotopy Welded Braids |
| `HomotopyBraidGroup` | 62 | Homotopy Braid Groups, Habegger–Lin Combing, Faithfulness, and Strand Deletion |
| `HomotopyWeldedBraid` | 68 | Homotopy Welded Braid Groups, Faithfulness of the Artin Representation, and Classical Embedding |
| `ReducedFreeGroup` | 39 | Milnor's Reduced Free Groups |
| `ReducedMagnus` | 45 | The Reduced Magnus Algebra and Milnor's Injectivity Theorem |
| `StrandDeletion` | 25 | Pure-Braid Torsion-Freeness, Graff–Artin Representation, and General Strand Deletion |
| `WeldedBraid` | 64 | Welded Braid Groups, Pure Welded Generators, and the Welded Artin Representation |

### Homotopy Arrow Calculus for Homotopy Welded Braids

`PaperLib.GroupTheory.HomotopyBraid.ArrowCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/HomotopyBraid/ArrowCalculus.lean) · 104 public theorems · 33 definitions · 1,491 lines

Flags: 1 formalization caveat

This module formalizes Meilhan–Yasuhara's homotopy arrow calculus in the $n$-strand homotopy welded braid group $hWB_n$ (`HomotopyWeldedBraidGroup n`) under standard Lean axioms. Oriented uni-trivalent $w$-trees (`WTree n`) with edge twists and endpoint attachment sides (`AttachSide`) act on `hWB_n` via the iterated commutator expanding rule (`WTreeBranch.surgery`, `WTree.surgery`, `WTree.surgeryProd`, `WTree.surgeryOn`). We prove arrow isotopy invariance, vanishing of repeated $w$-trees (and of all $w$-trees of degree $\ge n$), all four local endpoint manipulations (head/tail reversal, tails exchange, heads exchange, and head/tail exchange), the head-support Artin action, virtual permutation conjugation, pure generation by $w$-arrows, and head-sorting factorization.

**Main declarations**

- `AttachSide`, `AttachSide.flip`, `WTreeBranch`, `WTree`, `WTree.arrow`, `WTreeBranch.numTrivalent`, `WTree.degree`, `WTreeBranch.tails`, `WTree.tails`, `WTree.endpoints`, `WTree.IsRepeated`, `WTree.isRepeated_of_le_degree`: combinatorial $w$-tree carriers, degree, endpoints, and repeatedness.
- `WTreeBranch.surgery`, `WTree.surgery`, `WTree.surgeryProd`, `WTree.surgeryOn`, `WTree.surgeryProdOn`, `WTree.surgery_mem_headSubgroup`, `WTree.surgery_mem_pureSubgroup`, `WTree.surgeryProd_mem_headRangeSubgroup`: expanding rule and surgery in $hWB_n$.
- `WTreeBranch.ArrowIso`, `WTree.ArrowIso`, `WTree.surgery_eq_of_arrowIso`, `WTree.surgeryOn_eq_of_arrowIso`: arrow isotopy equivalence and surgery invariance.
- `WTree.surgery_eq_one_of_isRepeated`, `WTree.surgeryOn_eq_self_of_isRepeated`, `WTree.surgery_eq_one_of_le_degree`: vanishing of repeated $w$-trees.
- `WTree.flip`, `WTree.surgery_flip`, `WTree.reverseHead`, `WTree.surgery_reverseHead`, `WTreeBranch.reverseTails`, `WTree.reverseTailSides`, `WTree.surgery_reverseTailSides`, `WTree.tails_exchange`, `WTree.heads_exchange`, `WTree.head_tail_exchange`: local endpoint manipulations up to welded link-homotopy.
- `WTree.artinRep_surgery_of_ne_head`, `WTree.artinRep_surgeryProd_of_forall_ne_head`, `WTree.mapPerm`, `WTree.ofPerm_conj_surgery`, `WTree.lambda_conj_surgery`, `WTree.lambda_conj_surgeryProd`, `WTree.exists_arrowProd_of_mem_headSubgroup`, `WTree.exists_arrowProd_of_mem_pureSubgroup`, `WTree.exists_head_split_surgeryProd`: Artin action, permutation conjugation, pure generation, and head-sorting factorization.
- `WTree.nontrivialDegTwoThree`, `WTree.surgery_nontrivialDegTwoThree_ne_one`, `WTree.repeatedDegTwoThree`, `WTree.surgery_repeatedDegTwoThree`: non-vacuity witnesses.

**Sources**: [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Meilhan & Yasuhara 2019](https://doi.org/10.2140/agt.2019.19.397), *Arrow calculus for welded and classical links*; [Darné 2024](https://doi.org/10.2140/agt.2024.24.1277), *Milnor invariants of braids and welded braids up to homotopy*


### Homotopy Braid Groups, Habegger–Lin Combing, Faithfulness, and Strand Deletion

`PaperLib.GroupTheory.HomotopyBraid.HomotopyBraidGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/HomotopyBraid/HomotopyBraidGroup.lean) · 62 public theorems · 22 definitions · 1,382 lines

This module defines the $n$-strand homotopy braid group $hB_n$ (`HomotopyBraidGroup n`) via Goldsmith's link-homotopy presentation as a quotient of `TauCeti.BraidGroup n`, constructs the strand-permutation homomorphism and pure homotopy braid group $hPB_n$, proves in Lean with standard axioms that the homotopy Artin representation `HomotopyBraidGroup.artinRep : HomotopyBraidGroup n →* MulAut (ReducedFreeGroup n)` is well-defined and injective, establishes the Habegger–Lin combing isomorphism for $hPB_n$, proves that $hPB_n$ is torsion-free, and descends general strand deletion to $hB_n$.

**Main declarations**

- `HomotopyBraidGroup.castLeHom`, `HomotopyBraidGroup.graffPureLastGen`, `HomotopyBraidGroup.graffPureLastHom`: iterated braid strand inclusion and Graff-convention last-strand pure braid generators.
- `HomotopyBraidGroup.relSet`, `HomotopyBraidGroup.relNormal`, `HomotopyBraidGroup`, `HomotopyBraidGroup.mk`, `HomotopyBraidGroup.sigma`, `HomotopyBraidGroup.subsingleton_zero`, `HomotopyBraidGroup.subsingleton_one`, `HomotopyBraidGroup.hom_ext`, `HomotopyBraidGroup.induction_on`: Goldsmith's link-homotopy quotient presentation of $hB_n$.
- `HomotopyBraidGroup.relNormal_le_pureSubgroup`, `HomotopyBraidGroup.ker_mk_le_pureSubgroup`, `HomotopyBraidGroup.permHom`, `HomotopyBraidGroup.pureSubgroup`: strand-permutation homomorphism and pure homotopy braid group $hPB_n$.
- `HomotopyBraidGroup.braidToRFArtin`, `HomotopyBraidGroup.relNormal_le_ker_braidToRFArtin`, `HomotopyBraidGroup.artinRep`, `HomotopyBraidGroup.artinRep_orderedGenProd`, `HomotopyBraidGroup.exists_conj_artinRep_of`: homotopy Artin representation on `ReducedFreeGroup n` and its invariance properties.
- `HomotopyBraidGroup.castSuccHom`, `HomotopyBraidGroup.pureLastHom`, `HomotopyBraidGroup.artinRep_pureLastHom_last`, `HomotopyBraidGroup.killLast_artinRep_pureLastHom`, `HomotopyBraidGroup.killLast_artinRep_castSuccHom`, `HomotopyBraidGroup.artinRep_injective`, `HomotopyBraidGroup.pureArtinRep`, `HomotopyBraidGroup.pureBraidCombingEquiv`, `HomotopyBraidGroup.isMulTorsionFree_pureSubgroup`: Habegger–Lin combing, faithfulness of `artinRep`, and torsion-freeness of $hPB_n$.
- `HomotopyBraidGroup.strandStab`, `HomotopyBraidGroup.projReduced`, `HomotopyBraidGroup.forgetStrand`, `HomotopyBraidGroup.permHom_forgetStrand`: homotopy strand stabilizers and general strand-deletion homomorphisms.
- `HomotopyBraidGroup.sigma_zero_ne_one_two`, `HomotopyBraidGroup.sigma_zero_sq_ne_one_two`, `HomotopyBraidGroup.not_commute_sigma_three`: non-vacuity witnesses.

**Sources**: [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Goldsmith 1974](https://doi.org/10.1007/bfb0064014), *Homotopy of Braids — In answer to a question of E. Artin*; [Habegger & Lin 1990](https://doi.org/10.1090/s0894-0347-1990-1026062-0), *The Classification of Links up to Link-Homotopy*; [Milnor 1954](https://doi.org/10.2307/1969685), *Link Groups*


### Homotopy Welded Braid Groups, Faithfulness of the Artin Representation, and Classical Embedding

`PaperLib.GroupTheory.HomotopyBraid.HomotopyWeldedBraid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/HomotopyBraid/HomotopyWeldedBraid.lean) · 68 public theorems · 18 definitions · 1,195 lines

This module defines the $n$-strand homotopy welded braid group $hWB_n$ (`HomotopyWeldedBraidGroup n`) as the quotient of `WeldedBraidGroup n` by the self-virtualization relations of Audoux–Bellingeri–Meilhan–Wagner, descends the strand-permutation homomorphism and pure subgroup $hWPB_n$, proves under standard Lean axioms that the homotopy welded Artin representation `HomotopyWeldedBraidGroup.artinRep : HomotopyWeldedBraidGroup n →* MulAut (ReducedFreeGroup n)` is well-defined and injective, establishes the head-subgroup sorting factorization and Graff's fixed-point obstruction for the cyclic virtual braid $\lambda_n$, and constructs the injective embedding `HomotopyWeldedBraidGroup.ofHomotopyBraid : HomotopyBraidGroup n →* HomotopyWeldedBraidGroup n`.

**Main declarations**

- `HomotopyWeldedBraidGroup.relSet`, `HomotopyWeldedBraidGroup.relNormal`, `HomotopyWeldedBraidGroup`, `HomotopyWeldedBraidGroup.mk`, `HomotopyWeldedBraidGroup.sigma`, `HomotopyWeldedBraidGroup.rho`, `HomotopyWeldedBraidGroup.chi`, `HomotopyWeldedBraidGroup.ofPerm`, `HomotopyWeldedBraidGroup.lambda`, `HomotopyWeldedBraidGroup.subsingleton_zero`, `HomotopyWeldedBraidGroup.subsingleton_one`: self-virtualization presentation and generators of $hWB_n$.
- `HomotopyWeldedBraidGroup.relNormal_le_pureSubgroup`, `HomotopyWeldedBraidGroup.permHom`, `HomotopyWeldedBraidGroup.pureSubgroup`, `HomotopyWeldedBraidGroup.pureSubgroup_eq_closure_chi`, `HomotopyWeldedBraidGroup.ofPerm_mul_chi_mul_ofPerm_inv`, `HomotopyWeldedBraidGroup.lambda_mul_chi_mul_lambda_inv`, `HomotopyWeldedBraidGroup.lambda_pow_self`, `HomotopyWeldedBraidGroup.orderOf_lambda`, `HomotopyWeldedBraidGroup.commute_chi_of_disjoint`, `HomotopyWeldedBraidGroup.commute_chi_same_tail`, `HomotopyWeldedBraidGroup.commute_chi_mul_chi`, `HomotopyWeldedBraidGroup.commute_chi_conj_chi`, `HomotopyWeldedBraidGroup.commute_chi_conj_chi_symm`: permutation homomorphism, pure subgroup, cyclic virtual braid order, descended McCool relations, and self-virtualization commutation laws.
- `HomotopyWeldedBraidGroup.relNormal_le_ker_weldedArtinRep`, `HomotopyWeldedBraidGroup.artinRep`, `HomotopyWeldedBraidGroup.artinRep_chi`, `HomotopyWeldedBraidGroup.artinRep_lambda`, `HomotopyWeldedBraidGroup.exists_conj_artinRep_of`, `HomotopyWeldedBraidGroup.topDegSum_magnusHom_artinRep`, `HomotopyWeldedBraidGroup.artinRep_lambda_ne_self_of_two_le`: homotopy welded Artin representation, top-degree Magnus invariance, and Graff's fixed-point obstruction.
- `HomotopyWeldedBraidGroup.headSubgroup`, `HomotopyWeldedBraidGroup.headRangeSubgroup`, `HomotopyWeldedBraidGroup.artinRep_of_mem_headSubgroup_ne`, `HomotopyWeldedBraidGroup.artinRep_injective_on_headSubgroup`, `HomotopyWeldedBraidGroup.headSubgroup_mul_comm_set`, `HomotopyWeldedBraidGroup.exists_headSubgroup_split`, `HomotopyWeldedBraidGroup.artinRep_injective`: head subgroups, head-sorting factorization, and (under standard Lean axioms) faithfulness of `artinRep`.
- `HomotopyWeldedBraidGroup.ofHomotopyBraid`, `HomotopyWeldedBraidGroup.ofHomotopyBraid_injective`, `HomotopyWeldedBraidGroup.artinRep_orderedGenProd_of_mem_range_ofHomotopyBraid`: injective classical-to-welded embedding $hB_n \hookrightarrow hWB_n$ and boundary monodromy invariance.
- `HomotopyWeldedBraidGroup.sigma_ne_rho_three`, `HomotopyWeldedBraidGroup.chi_ne_one_three`, `HomotopyWeldedBraidGroup.orderOf_lambda_three`: non-vacuity witnesses.

**Sources**: [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Meilhan & Yasuhara 2019](https://doi.org/10.2140/agt.2019.19.397), *Arrow calculus for welded and classical links*; [Darné 2024](https://doi.org/10.2140/agt.2024.24.1277), *Milnor invariants of braids and welded braids up to homotopy*; [Damiani 2016](https://doi.org/10.1016/j.exmath.2016.12.003), *A journey through loop braid groups*


### Milnor's Reduced Free Groups

`PaperLib.GroupTheory.HomotopyBraid.ReducedFreeGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/HomotopyBraid/ReducedFreeGroup.lean) · 39 public theorems · 13 definitions · 504 lines

This module defines Milnor's reduced free group $\mathcal{R}F_n$ on $n$ generators as the quotient of the free group $\mathrm{FreeGroup}(\mathrm{Fin}\;n)$ by the normal closure of the commutators $[w x_i w^{-1}, x_i]$ asserting that every generator commutes with all of its conjugates. It develops the universal property, functorial maps, symmetric-group automorphisms, last-generator projection and its abelian kernel, ordered generator products, and descent of basis-conjugating automorphisms of $\mathrm{FreeGroup}(\mathrm{Fin}\;n)$.

**Main declarations**

- `ReducedFreeGroup.relSet`, `ReducedFreeGroup.relNormal`, `ReducedFreeGroup`: Milnor's defining relator set, its normal closure, and the reduced free group quotient on `Fin n`.
- `ReducedFreeGroup.mk`, `ReducedFreeGroup.of`, `ReducedFreeGroup.subsingleton_zero`: canonical quotient homomorphism, standard generators, and triviality on zero generators.
- `ReducedFreeGroup.commute_conj_of`, `ReducedFreeGroup.commute_conj_of_conj_of`, `ReducedFreeGroup.commute_of_mem_normalClosure_of`: commutation of conjugates of each generator and commutativity of the normal closure of a single generator.
- `ReducedFreeGroup.lift`, `ReducedFreeGroup.hom_ext`, `ReducedFreeGroup.map`, `ReducedFreeGroup.permAut`, `ReducedFreeGroup.permAutHom`: universal property, extensionality, functorial maps, and permutation automorphisms.
- `ReducedFreeGroup.castSucc`, `ReducedFreeGroup.killLast`, `ReducedFreeGroup.ker_killLast_eq_normalClosure`, `ReducedFreeGroup.commute_of_mem_ker_killLast`, `ReducedFreeGroup.eq_mul_castSucc_killLast`: inclusion and projection along `n → n + 1`, identification and commutativity of `ker (killLast n)`, and semidirect-style factorization.
- `ReducedFreeGroup.orderedGenProd`, `ReducedFreeGroup.descendBasisConjAut`: ordered product of generators and descent of basis-conjugating free-group automorphisms.

**Sources**: [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Milnor 1954](https://doi.org/10.2307/1969685), *Link Groups*; [Habegger & Lin 1990](https://doi.org/10.1090/s0894-0347-1990-1026062-0), *The Classification of Links up to Link-Homotopy*


### The Reduced Magnus Algebra and Milnor's Injectivity Theorem

`PaperLib.GroupTheory.HomotopyBraid.ReducedMagnus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/HomotopyBraid/ReducedMagnus.lean) · 45 public theorems · 26 definitions · 1,202 lines

Flags: 2 formalization caveats

This module constructs Milnor's reduced Magnus algebra $\mathcal{A}_n$ over $\mathbb{Z}$ on duplicate-free words `NodupeWord n`, defines `ReducedFreeGroup.magnusHom`, and proves in Lean with standard axioms:

1. `ReducedFreeGroup.magnusHom_injective` (Milnor's Injectivity Theorem).
2. `ReducedFreeGroup.isMulTorsionFree`, `ReducedFreeGroup.conj_of_last_eq_self_iff`, `ReducedFreeGroup.conj_of_eq_self_of_mem_closure_ne`, and non-vacuity witnesses.
3. `ReducedMagnusAlg.topDegSum`, `ReducedMagnusAlg.permAlgAut`, `ReducedMagnusAlg.dvd_topDegSum_of_permAlgAut_eq`, `ReducedFreeGroup.graffArtinAut`, and `ReducedMagnusAlg.artinAlgEnd` preserving `topDegSum`.

**Main declarations**

- `NodupeWord`, `ReducedMagnusAlg`, `ReducedMagnusAlg.basis`, `ReducedMagnusAlg.var`, `ReducedMagnusAlg.HasLetter`, `ReducedMagnusAlg.mul_eq_zero_of_hasLetter`, `ReducedMagnusAlg.var_mul_var_self`, `ReducedMagnusAlg.genUnit`, `ReducedMagnusAlg.constTerm`, `ReducedFreeGroup.magnusHom`, `ReducedFreeGroup.magnusHom_of`, `ReducedFreeGroup.constTerm_magnusHom`, `ReducedFreeGroup.magnusHom_injective`, `ReducedFreeGroup.isMulTorsionFree`, `ReducedFreeGroup.conj_of_last_eq_self_iff`, `ReducedFreeGroup.conj_of_eq_self_of_mem_closure_ne`, `ReducedFreeGroup.of_ne_one`, `ReducedFreeGroup.not_commute_of_two`, `ReducedMagnusAlg.permWord`, `ReducedMagnusAlg.topDegSum`, `ReducedMagnusAlg.topDegSum_magnusHom_orderedGenProd`, `ReducedMagnusAlg.permAlgAut`, `ReducedMagnusAlg.magnusHom_permAut`, `ReducedMagnusAlg.topDegSum_permAlgAut`, `ReducedMagnusAlg.dvd_topDegSum_of_permAlgAut_eq`, `ReducedFreeGroup.graffArtinAut`, `ReducedMagnusAlg.artinAlgEnd`, `ReducedMagnusAlg.topDegSum_artinAlgEnd`, `ReducedMagnusAlg.artinAlgEnd_magnusHom`.

**Sources**: [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Milnor 1954](https://doi.org/10.2307/1969685), *Link Groups*; [Darné 2024](https://doi.org/10.2140/agt.2024.24.1277), *Milnor invariants of braids and welded braids up to homotopy*


### Pure-Braid Torsion-Freeness, Graff–Artin Representation, and General Strand Deletion

`PaperLib.GroupTheory.HomotopyBraid.StrandDeletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/HomotopyBraid/StrandDeletion.lean) · 25 public theorems · 15 definitions · 979 lines

This module develops three foundational tools for braid and homotopy-braid groups:

1. **Torsion-freeness of pure braid groups (`isMulTorsionFree_pureSubgroup`)**: every pure braid group `TauCeti.BraidGroup.pureSubgroup n` is torsion-free (`IsMulTorsionFree`), proved by induction on `n` across the Markov–Artin combing isomorphism `TauCeti.BraidGroup.pureBraidCombingEquiv` and Mathlib's torsion-freeness of free groups.
2. **Mirror involution and the Graff–Artin representation (`mirrorAut`, `graffArtinRep`)**: the crossing-inverting automorphism `mirrorAut n : BraidGroup n ≃* BraidGroup n` (`σ_i ↦ σ_i⁻¹`) preserves `permHom n`, and composing with `artinRep n` yields `graffArtinRep n`, which sends `x_i ↦ x_{i+1}`, `x_{i+1} ↦ x_{i+1}⁻¹ x_i x_{i+1}`, fixes `orderedGenProd n`, is injective, and conjugates each `x_k` to `x_{permHom n b k}`.
3. **General strand-deletion homomorphism (`strandStab`, `forgetStrand`, `projFree`)**: for any subset `S : Finset (Fin n)` of strands, the stabilizer `strandStab S ≤ BraidGroup n` admits a groupoid-cocycle strand-deletion homomorphism `forgetStrand S : strandStab S →* BraidGroup S.card` intertwining `graffArtinRep` with the free-group projection `projFree S` and restricting `permHom` along `S.orderEmbOfFin rfl`.

**Main declarations**

- `TauCeti.BraidGroup.isMulTorsionFree_pureSubgroup`: torsion-freeness of `pureSubgroup n`.
- `TauCeti.BraidGroup.mirrorAut`, `TauCeti.BraidGroup.mirrorAut_sigma`, `TauCeti.BraidGroup.mirrorAut_involutive`, `TauCeti.BraidGroup.permHom_mirrorAut`: crossing-inverting automorphism of `BraidGroup n` and its permutation invariance.
- `TauCeti.BraidGroup.graffArtinRep`, `TauCeti.BraidGroup.graffArtinRep_sigma_strand`, `TauCeti.BraidGroup.graffArtinRep_sigma_strandSucc`, `TauCeti.BraidGroup.graffArtinRep_sigma_of_ne`, `TauCeti.BraidGroup.graffArtinRep_orderedGenProd`, `TauCeti.BraidGroup.graffArtinRep_injective`, `TauCeti.BraidGroup.exists_conj_graffArtinRep_of`: Graff–Artin free-group representation, monodromy invariance, faithfulness, and conjugacy.
- `TauCeti.BraidGroup.strandStab`, `TauCeti.BraidGroup.forgetStrand`, `TauCeti.BraidGroup.projFree`, `TauCeti.BraidGroup.projFree_graffArtinRep_forgetStrand`, `TauCeti.BraidGroup.permHom_forgetStrand`, `TauCeti.BraidGroup.forgetStrand_mem_pureSubgroup`, `TauCeti.BraidGroup.forgetStrand_three_zero_two_braid`: strand-stabilizer subgroup, general strand deletion, free-group intertwining, permutation restriction, and non-vacuity witness.

**Sources**: [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Goldsmith 1974](https://doi.org/10.1007/bfb0064014), *Homotopy of Braids — In answer to a question of E. Artin*


### Welded Braid Groups, Pure Welded Generators, and the Welded Artin Representation

`PaperLib.GroupTheory.HomotopyBraid.WeldedBraid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/HomotopyBraid/WeldedBraid.lean) · 64 public theorems · 25 definitions · 1,498 lines

This module defines the $n$-strand welded braid group $WB_n$ by its presentation in Graff's generator convention (classical crossings $\sigma_i$ and virtual crossings $\rho_i$ subject to the classical braid, virtual symmetric, mixed, and over-commute relations), establishes its split semidirect structure $WB_n \cong WPB_n \rtimes \mathfrak{S}_n$, develops the pure welded (McCool) generators $\chi_{i,j}$ with their permutation conjugation law and McCool relations, constructs the welded Artin representation $WB_n \to \mathrm{Aut}(\mathcal{R}F_n)$ and its intertwined Magnus algebra representation $WB_n \to \mathrm{Aut}_{\mathrm{Ring}}(\mathcal{A}_n)$ preserving `topDegSum` and `HasLetter`, and studies the cyclic virtual braid $\lambda_n = \rho_0 \cdots \rho_{n-2}$ of exact order $n$.

**Main declarations**

- `WeldedBraidGen`, `WeldedBraidGroup.relSet`, `WeldedBraidGroup.relNormal`, `WeldedBraidGroup`, `WeldedBraidGroup.mk`, `WeldedBraidGroup.sigma`, `WeldedBraidGroup.rho`, `WeldedBraidGroup.lift`, `WeldedBraidGroup.hom_ext`, `WeldedBraidGroup.gen_induction_on`, `WeldedBraidGroup.sigma_mul_sigma_comm`, `WeldedBraidGroup.sigma_braid`, `WeldedBraidGroup.rho_mul_self`, `WeldedBraidGroup.rho_inv`, `WeldedBraidGroup.rho_mul_rho_comm`, `WeldedBraidGroup.rho_braid`, `WeldedBraidGroup.sigma_mul_rho_comm`, `WeldedBraidGroup.mixed_rel`, `WeldedBraidGroup.oc_rel`, `WeldedBraidGroup.subsingleton_zero`, `WeldedBraidGroup.subsingleton_one`, `WeldedBraidGroup.ofBraid`, `WeldedBraidGroup.permHom`, `WeldedBraidGroup.ofPerm`, `WeldedBraidGroup.pureSubgroup`, `WeldedBraidGroup.chi`, `WeldedBraidGroup.chi_mem_pureSubgroup`, `WeldedBraidGroup.chi_adjacent_lt`, `WeldedBraidGroup.chi_adjacent_gt`, `WeldedBraidGroup.ofPerm_mul_chi_mul_ofPerm_inv`, `WeldedBraidGroup.rho_mul_chi_mul_rho`, `WeldedBraidGroup.commute_chi_of_disjoint`, `WeldedBraidGroup.commute_chi_same_tail`, `WeldedBraidGroup.commute_chi_mul_chi`, `WeldedBraidGroup.pureSubgroup_eq_closure_chi`, `WeldedBraidGroup.artinRep`, `WeldedBraidGroup.artinRep_chi`, `WeldedBraidGroup.exists_conj_artinRep_of`, `WeldedBraidGroup.artinRep_ofBraid_mk`, `WeldedBraidGroup.artinRep_ofBraid_orderedGenProd`, `WeldedBraidGroup.magnusAut`, `WeldedBraidGroup.magnusAut_magnusHom`, `WeldedBraidGroup.topDegSum_magnusAut`, `WeldedBraidGroup.topDegSum_magnusHom_artinRep`, `WeldedBraidGroup.hasLetter_magnusAut`, `WeldedBraidGroup.hasLetter_magnusAut_of_mem_pureSubgroup`, `WeldedBraidGroup.lambda`, `WeldedBraidGroup.permHom_lambda`, `WeldedBraidGroup.lambda_pow_self`, `WeldedBraidGroup.orderOf_lambda`, `WeldedBraidGroup.sigma_ne_rho_three`, `WeldedBraidGroup.chi_ne_one_three`.

**Sources**: [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Fenn, Rimányi & Rourke 1997](https://doi.org/10.1016/0040-9383(95)00072-0), *The braid-permutation group*; [Damiani 2016](https://doi.org/10.1016/j.exmath.2016.12.003), *A journey through loop braid groups*; [Meilhan & Yasuhara 2019](https://doi.org/10.2140/agt.2019.19.397), *Arrow calculus for welded and classical links*


